#!/usr/bin/env python3
"""Extract a motion reference without resampling; retain its decoded timing."""
import argparse
import hashlib
from fractions import Fraction
import json
from pathlib import Path
import shutil
import subprocess
import sys


def run_json(args):
    result = subprocess.run(args, check=True, capture_output=True, text=True)
    return json.loads(result.stdout)


def number(value):
    try:
        return float(value)
    except (ValueError, TypeError):
        return None


def rate(value):
    try:
        return float(Fraction(value)) if value else 0
    except (ValueError, ZeroDivisionError):
        return 0


def contacts(frame_dir, frames, out, interval):
    try:
        from PIL import Image, ImageDraw, ImageOps
    except ImportError:
        return 'Pillow unavailable; contact sheets omitted.'
    picks, next_time = [], 0
    for row in frames:
        if row['time_seconds'] + 1e-8 >= next_time:
            picks.append(row)
            next_time = row['time_seconds'] + interval
    if picks[-1]['frame'] != frames[-1]['frame']:
        picks.append(frames[-1])
    page_size, cols, tw, th, label_h = 30, 5, 256, 164, 24
    for page_start in range(0, len(picks), page_size):
        chunk = picks[page_start:page_start + page_size]
        sheet = Image.new('RGB', (cols * tw, ((len(chunk) + cols - 1) // cols) * (th + label_h)), '#202020')
        draw = ImageDraw.Draw(sheet)
        for i, row in enumerate(chunk):
            with Image.open(frame_dir / row['file']) as im:
                thumb = ImageOps.contain(im.convert('RGB'), (tw, th))
            x, y = (i % cols) * tw, (i // cols) * (th + label_h)
            sheet.paste(thumb, (x + (tw - thumb.width) // 2, y + (th - thumb.height) // 2))
            draw.text((x + 8, y + th + 4), f"f{row['frame']:05d}  {row['time_seconds']:.3f}s", fill='white')
        sheet.save(out / f'contact-{page_start // page_size + 1:02d}.jpg', quality=92)
    return f'{len(picks)} overview frames selected.'


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('source', type=Path)
    parser.add_argument('--out', required=True, type=Path)
    parser.add_argument('--metadata-only', action='store_true')
    parser.add_argument('--contact-interval', type=float, default=0.4)
    args = parser.parse_args()
    source, out = args.source.expanduser().resolve(), args.out.expanduser().resolve()
    if not source.is_file():
        parser.error('Source must be an existing video or GIF file.')
    if args.contact_interval <= 0:
        parser.error('--contact-interval must be positive.')
    ffprobe, ffmpeg = shutil.which('ffprobe'), shutil.which('ffmpeg')
    if not ffprobe or (not args.metadata_only and not ffmpeg):
        parser.error('FFprobe and FFmpeg must be available on PATH.')
    out.mkdir(parents=True, exist_ok=True)
    if any(out.iterdir()):
        parser.error('Use a new empty output folder to avoid mixing reference analyses.')
    probe = run_json([ffprobe, '-v', 'error', '-show_streams', '-show_format', '-of', 'json', str(source)])
    video = next((s for s in probe.get('streams', []) if s.get('codec_type') == 'video'), None)
    if not video:
        parser.error('No video stream found.')
    raw = run_json([ffprobe, '-v', 'error', '-select_streams', 'v:0', '-show_frames', '-show_entries',
                    'frame=best_effort_timestamp_time,pts_time,pkt_duration_time,duration_time', '-of', 'json', str(source)])['frames']
    if not raw:
        parser.error('The reference has no decoded frames.')
    fps = rate(video.get('avg_frame_rate')) or rate(video.get('r_frame_rate'))
    fallback_duration = 1 / fps if fps else 1 / 24
    first_pts = number(raw[0].get('best_effort_timestamp_time', raw[0].get('pts_time'))) or 0
    frames, inferred = [], []
    for idx, item in enumerate(raw):
        pts = number(item.get('best_effort_timestamp_time', item.get('pts_time')))
        if pts is None:
            pts = first_pts if idx == 0 else frames[-1]['source_pts_seconds'] + frames[-1]['duration_seconds']
            inferred.append(idx + 1)
        duration = number(item.get('duration_time', item.get('pkt_duration_time')))
        if idx + 1 < len(raw):
            next_pts = number(raw[idx + 1].get('best_effort_timestamp_time', raw[idx + 1].get('pts_time')))
            if next_pts is not None and next_pts > pts:
                duration = next_pts - pts
        if duration is None or duration <= 0:
            duration = fallback_duration
        frames.append({'frame': idx + 1, 'file': f'{idx + 1:05d}.png', 'source_pts_seconds': pts,
                       'time_seconds': pts - first_pts, 'duration_seconds': duration})
    intervals = [round(f['duration_seconds'], 5) for f in frames[:-1]]
    variable = bool(intervals) and max(intervals) - min(intervals) > 0.0002
    with source.open('rb') as stream:
        source_sha256 = hashlib.file_digest(stream, 'sha256').hexdigest()
    summary = {'source': str(source), 'source_sha256': source_sha256,
               'width': video['width'], 'height': video['height'],
               'nominal_fps': fps or None, 'decoded_frames': len(frames), 'variable_frame_timing': variable,
               'timeline_duration_seconds': frames[-1]['time_seconds'] + frames[-1]['duration_seconds'],
               'video_stream_duration_seconds': number(video.get('duration')),
               'container_duration_seconds': number(probe.get('format', {}).get('duration')),
               'audio': [{'codec': s.get('codec_name'), 'duration_seconds': number(s.get('duration')),
                          'sample_rate': s.get('sample_rate'), 'channels': s.get('channels')}
                         for s in probe['streams'] if s.get('codec_type') == 'audio'],
               'inferred_timestamp_frames': inferred}
    (out / 'probe.json').write_text(json.dumps(probe, indent=2))
    (out / 'timing.json').write_text(json.dumps({'summary': summary, 'frames': frames}, indent=2))
    if not args.metadata_only:
        frame_dir = out / 'reference-frames'
        frame_dir.mkdir()
        subprocess.run([ffmpeg, '-v', 'error', '-nostdin', '-i', str(source), '-map', '0:v:0',
                        '-fps_mode', 'passthrough', '-start_number', '1', str(frame_dir / '%05d.png')], check=True)
        actual = len(list(frame_dir.glob('*.png')))
        if actual != len(frames):
            raise RuntimeError(f'Decoded/extracted frame mismatch: {len(frames)} vs {actual}')
        summary['contact_sheet_status'] = contacts(frame_dir, frames, out, args.contact_interval)
    (out / 'summary.json').write_text(json.dumps(summary, indent=2))
    print(json.dumps(summary, indent=2))


if __name__ == '__main__':
    try:
        main()
    except (subprocess.CalledProcessError, RuntimeError) as error:
        print(f'Copycat analysis failed: {error}', file=sys.stderr)
        sys.exit(1)
