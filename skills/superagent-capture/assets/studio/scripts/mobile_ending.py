"""Clean portrait Superagent end card. Also checks the encoded last 103 frames."""
import hashlib
import json
import subprocess
import sys
from functools import lru_cache
from pathlib import Path

import numpy as np
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
ASSET = ROOT / 'assets/superagent-ending-mobile-silent.mp4'
SHA256 = '1d406a2ceb59b6c556cb9428e3978b562dd51f5e9384953f0be7ae7dcfd48168'
FRAMES = 103


def enabled(b):
    return b.get('format', 'desktop') == 'portrait' and b.get('endingLayout', 'mobile_reflow') != 'legacy_fit'


def verify():
    if not ASSET.is_file():
        raise ValueError('Supply the matching authorized portrait master. See MEDIA.md.')
    if hashlib.sha256(ASSET.read_bytes()).hexdigest() != SHA256:
        raise ValueError('Expected the clean portrait master without the blue campaign table. Refresh this project from Superagent Capture.')
    return True


def provenance(n):
    if not isinstance(n, int) or not 0 <= n < FRAMES:
        raise ValueError('Ending frame out of range')
    src = 1385 + (n if n < 50 else min(102, n + 4))
    row = dict(sourceFrame=src, sourceSeconds=src/24, timebase='source-video',
               endingLayout='mobile_reflow', mobileAssetSha256=SHA256,
               campaignTableRemoved=24 <= n <= 48)
    if 24 <= n <= 48:
        row.update(cleanRect=[696, 1164, 894, 1276], backgroundFrame=23)
    if n >= 50:
        row.update(uniformScale=872/410, sourceCenter=[480,270], outputCenter=[540,960], extraHold=n >= 99)
    return row


@lru_cache(maxsize=3)
def _frame(n):
    raw = subprocess.check_output(['ffmpeg','-v','error','-i',str(ASSET),'-vf',
        f'select=eq(n\\,{n})','-frames:v','1','-f','rawvideo','-pix_fmt','rgb24','pipe:1'])
    return Image.frombytes('RGB',(1080,1920),raw)


def frame(n):
    provenance(n)
    verify()
    return _frame(n)


def _regions(path):
    streams = json.loads(subprocess.check_output(['ffprobe','-v','error','-show_entries',
        'stream=codec_type,width,height,nb_frames,r_frame_rate','-of','json',str(path)]))['streams']
    video = next(s for s in streams if s['codec_type'] == 'video')
    count = int(video.get('nb_frames', -1))
    if (video['width'],video['height'],video['r_frame_rate']) != (1080,1920,'24/1') or count < FRAMES:
        raise ValueError('Expected a 1080 × 1920, 24 fps MP4 with all 103 ending frames')
    if Path(path).resolve() == ASSET.resolve() and (count != FRAMES or len(streams) != 1):
        raise ValueError('The source card must be silent and exactly 103 frames')
    # Read the patch and its neighbours at native resolution. Read the row
    # separately so normal speech captions above the logo cannot affect it.
    def crop(start, stop, w, h, x, y):
        vf = f'trim=start_frame={count-FRAMES+start}:end_frame={count-FRAMES+stop},crop={w}:{h}:{x}:{y}'
        raw = subprocess.check_output(['ffmpeg','-nostdin','-v','error','-xerror','-threads','3',
            '-i',str(path),'-map','0:v:0','-an','-vf',vf,'-pix_fmt','gray',
            '-fps_mode','passthrough','-f','rawvideo','pipe:1'])
        return np.frombuffer(raw, dtype=np.uint8).reshape(stop-start,h,w)
    return crop(0,50,224,252,680,1164), crop(50,103,1080,240,0,840)


def _match(name, actual, reference):
    worst = 1.0
    for n, (a,b) in enumerate(zip(actual, reference)):
        x, y = a.astype(np.float32), b.astype(np.float32)
        x -= x.mean()
        y -= y.mean()
        score = float((x*y).sum() / max(1.0, float(np.sqrt((x*x).sum()*(y*y).sum()))))
        if score < .985:
            raise ValueError(f'{name} has changed at ending frame {n + (50 if name == "Shuffle" else 24)}')
        worst = min(worst, score)
    return round(worst,6)


@lru_cache(maxsize=1)
def _reference():
    return _regions(ASSET)


def verify_portrait_end(path):
    """Check the actual file, whether a silent insert or a finished ad with audio."""
    verify()
    ref, row = _reference()
    patch, shuffle = _regions(Path(path))
    area = patch[:, :112, 16:214]
    bad = np.flatnonzero((area.min(axis=(1,2)) < 225) | (area.std(axis=(1,2)) > 4))
    if bad.size:
        raise ValueError(f'Blue campaign table or stray content at ending frame {int(bad[0])}. Use the clean portrait master.')
    def neighbour(label, ys, xs):
        return _match(label, patch[24:49,ys,xs], ref[24:49,ys,xs])
    return dict(passed=True, assetSha256=SHA256, frames=FRAMES, clearedFrames=[24,48],
                minimumLuma=int(area.min()), collageFramesChecked=len(area),
                done=neighbour('Done',slice(112,144),slice(24,80)),
                mascot=neighbour('Orange mascot',slice(148,252),slice(8,110)),
                fixedShuffle=_match('Shuffle', shuffle, row))


if __name__ == '__main__':
    if len(sys.argv) != 2:
        raise SystemExit('Usage: python3 scripts/mobile_ending.py path/to/portrait.mp4')
    print(json.dumps(verify_portrait_end(Path(sys.argv[1]))))
