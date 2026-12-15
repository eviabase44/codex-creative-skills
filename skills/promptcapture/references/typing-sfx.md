# Keyboard recording

Supply a licensed keyboard recording with --audio. A reference option is [Quick Soft Typing](https://artlist.io/sfx/track/qwerty---computer-keyboard-quick-soft-typing-/109820). The public package contains no audio. Never use an audition preview or synthetic clicks.

Use natural bursts only during measured typing intervals. Keep pauses, code rendering and loading quiet. Honor requests for silence. For example, a JSON file containing [[0,1.28],[6.75,8.1]] specifies two windows in seconds. Recompute them for every edit.

    node scripts/mix-typing.mjs --input silent.mp4 --output final.mp4 --windows windows.json --audio keyboard.m4a

Inspect start and stop boundaries and the final AAC mix.
