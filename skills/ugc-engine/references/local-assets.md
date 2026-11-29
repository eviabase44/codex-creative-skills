# Local reusable production assets

The historical project assets below are not bundled. Resolve a user-supplied UGC project root before using these project-relative example paths. Verify paths before reuse; copy helpers into each run's workspace before adapting. Never overwrite accepted/historical files or rerun their original packagers in place.

## Brand and finishing

- Geist Medium: `<font-directory>/Geist-Medium.ttf`.
- Caption helper: `../scripts/caption_box.py` (installed with this skill). Visible glyphs centered with20px equal padding at720p,12px line gap and>=40px frame clearance. Scale by resolution.
- Original outro source: `work/test16-captions-outro/instagram-reference.mp4`, from https://www.instagram.com/p/Deo54hJIrgv/ . Original24fps source frames675–722 (exclusive723),28.125–30.125s,2s. Source audio is excluded. Source subtitle cleanup is documented in `outputs/ugc-captions-outro-step.md` and `work/test16-captions-outro/render.py`; reuse cleaned frames/mechanics rather than inventing a logo animation.
- Latest accepted caption mechanics: `work/test16-caption-center/render.py`; measured geometry and QA: `outputs/Test-16-Centered-captions/finishing-manifest.json`.
- CTA L-cut mechanics/audio example: `work/test16-outro-lcut/render.py` and `outputs/Test-16-Lcut/finishing-manifest.json`. Current PANTRY cut20.625s is only an example; choose each new cut from actual speech/performance.
- Current visual example: `outputs/Test-16-Centered-captions-review.html` and its three MP4s. Exact product click-through gap in that example is not permission to omit real app recordings in new videos.

## UI and sound

- PromptCapture skill: `~/.codex/skills/promptcapture/SKILL.md`; use its current renderer/take interface. PANTRY take: `outputs/Test-16-PromptCapture-v2.take.json`, for mechanics only; author a new first prompt for each app.
- Authorized Artlist typing example: `work/test16-artlist-sound/assets/laptop-typing.wav`,Artlist136926,SoundCrib Office Essentials. PromptCapture's current typing-SFX reference is authoritative for reuse.
- Steven Beddall example: `work/test16-beddall-sound/loosen-up.mp3`,Artlist93877. Source/cues in `outputs/Test-16-Beddall/sound-manifest.json`. Search/select for the new story; do not assume the cooking track fits every premise. Do not expose signed download URLs.
- Actual PANTRY recordings: `work/test15-product-flow/capture/`, for PANTRY only. New stories need their own real app journey.
- Story Prototype Library: `the separately supplied Story Prototype Library`,design reuse only until real behavior is verified.

## Local runtimes

- FFmpeg/FFprobe: `ffmpeg`, `ffprobe` on PATH. Verify the local build capabilities; the bundled caption helper uses Pillow frames.
- Python with Pillow/numpy: a user-managed Python environment with Pillow and numpy installed.
- ASR/skill-validation Python: a user-managed environment with the required ASR libraries/models; no runtime or model cache is bundled.
- Check available perception tools. ASR,DSP,full decode and sampled images are useful but do not establish full audible/lip-sync review. Prior sessions could not independently audition audio.
