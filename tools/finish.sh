#!/bin/bash
# finish.sh <reel dir> <work dir> <name>: joins the rendered segments, adds the mixed sound -> out/<name>.mp4 + cover + caption
set -e
R="$(cd "$1" && pwd)"; W="$(cd "$2" && pwd)"; NAME="$3"; HERE="$(cd "$(dirname "$0")/.." && pwd)"
cd "$W"
find segs -name seg.mp4 | sort -V | sed "s|^|file '$PWD/|; s|$|'|" > segs.txt
cat segs.txt
ffmpeg -v error -y -f concat -safe 0 -i segs.txt -i out/final_audio.wav -map 0:v:0 -map 1:a:0 \
  -vf "format=yuv420p" -c:v libx264 -preset medium -crf 17 -colorspace bt709 -color_primaries bt709 -color_trc bt709 -color_range tv \
  -c:a aac -b:a 256k -ar 48000 -movflags +faststart -shortest "out/$NAME.mp4"
# TR pilot takes at most 100 MB: re-encode to fit 95 MB if needed
size=$(stat -c %s "out/$NAME.mp4")
if [ "$size" -gt 95000000 ]; then
  dur=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "out/$NAME.mp4")
  kbps=$(python3 -c "print(int(95e6*8/1000/$dur) - 280)")
  echo "MP4 is $size bytes: re-encoding at ${kbps}k"
  ffmpeg -v error -y -i "out/$NAME.mp4" -c:v libx264 -preset medium -b:v ${kbps}k -maxrate ${kbps}k -bufsize $((kbps*2))k -pix_fmt yuv420p \
    -colorspace bt709 -color_primaries bt709 -color_trc bt709 -color_range tv -c:a aac -b:a 192k -ar 48000 -movflags +faststart "out/$NAME.small.mp4"
  mv "out/$NAME.small.mp4" "out/$NAME.mp4"
fi
ffprobe -v error -show_entries format=duration:stream=codec_name,width,height,nb_frames -of default=nw=1 "out/$NAME.mp4"
python3 "$HERE/engine/cover.py" "$R" "$W"
python3 - "$R" "$W" <<'PY'
import sys, yaml, os
y = yaml.safe_load(open(os.path.join(sys.argv[1], "reel.yaml"), encoding="utf-8"))
t = (y.get("caption") or "").strip() + ("\n\n---\nCredits (not for the caption):\n" + y["credits"].strip() if y.get("credits") else "")
open(os.path.join(sys.argv[2], "out", "caption.txt"), "w", encoding="utf-8").write(t + "\n")
PY
