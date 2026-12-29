#!/bin/bash
# voice takes -> joined voice -> phrase times -> final reel.yaml -> work/<reel> ready to render.   prep.sh MODEL_DIR reel ...
set -e; M=$1; shift
for r in "$@"; do mkdir -p work/$r; done; python3 tools/collab/level.py "$@"
python3 tools/collab/reels.py "$@" >/dev/null
for r in "$@"; do python3 tools/build.py tts reels/$r work/$r >/dev/null; python3 tools/build.py voice reels/$r work/$r >/dev/null; done
python3 tools/collab/align_lines.py $M "$@"; python3 tools/collab/reels.py "$@" >/dev/null
for r in "$@"; do python3 tools/build.py story reels/$r work/$r; [ -e work/$r/web/node_modules ] || ln -s /tmp/nm/node_modules work/$r/web/node_modules; done
