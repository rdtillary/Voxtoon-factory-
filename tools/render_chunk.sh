#!/bin/bash
# render_chunk.sh <work dir> <first frame> <last frame>: renders the range with one Chromium per CPU core,
# then encodes it to seg.mp4 (near-lossless) for the finish job.
set -e
W="$1"; A="$2"; B="$3"
cd "$W"
P=${PROCS:-$(nproc)}; N=$((B - A + 1)); STEP=$(( (N + P - 1) / P ))
pids=()
for ((i = 0; i < P; i++)); do
  a=$((A + i * STEP)); b=$((a + STEP - 1)); [ $b -gt $B ] && b=$B; [ $a -gt $B ] && break
  (set -o pipefail; RESUME=1 node render.mjs frames "$a-$b" 2>&1 | sed -u "s/^/[p$i] /" | tee "render_$i.log") & pids+=($!)
done
fail=0; for p in "${pids[@]}"; do wait $p || fail=1; done
[ $fail = 0 ] || { cat render_*.log | grep -i error | head -20; exit 1; }
for ((f = A; f <= B; f++)); do [ -s "frames/f$(printf %04d $f).jpg" ] || { echo "missing frame $f"; exit 1; }; done
ffmpeg -v error -y -framerate 30 -start_number "$A" -i frames/f%04d.jpg -frames:v "$N" \
  -vf "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p" -c:v libx264 -preset medium -crf 14 -g 30 \
  -colorspace bt709 -color_primaries bt709 -color_trc bt709 -color_range tv seg.mp4
echo "segment $A-$B ok ($N frames)"
