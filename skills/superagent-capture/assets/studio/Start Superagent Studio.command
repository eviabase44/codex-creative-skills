#!/bin/zsh
set -e
cd "${0:A:h}"
studio_python="${SUPERAGENT_PYTHON:-/usr/bin/python3}"
"$studio_python" -c 'import PIL, numpy' || { print 'Install requirements.txt into your Python environment and set SUPERAGENT_PYTHON.'; exit 1; }
command -v ffmpeg >/dev/null || { print 'FFmpeg is required on PATH.'; exit 1; }
print 'Open http://127.0.0.1:4187 after preparation finishes. Keep this terminal open.'
exec "$studio_python" scripts/server.py 4187
