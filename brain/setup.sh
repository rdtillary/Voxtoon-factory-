#!/bin/bash
# setup.sh : puts the tools where they expect to be (/tmp/g tools, /tmp/g/r scripts, /tmp/w engine, /tmp/asr speech model).
# "voice" as first word = also the speech model; "render" = also browser and 3D animations. REPO = this repository.
set -e; REPO=$(cd "$(dirname "$0")/.." && pwd); H=/home/user/voxtoon-factory-
mkdir -p /tmp/g/r /tmp/w/shows /tmp/w/src /tmp/asr
if [ "$REPO" != "$H" ]; then sudo mkdir -p $H && sudo chown "$(id -u)" $H; ln -sfn "$REPO/audio" $H/audio; fi
mkdir -p $H/voice_jobs/ssb-5-galti/take2 $H/galti/reels $H/galti/jobs
cp "$REPO"/brain/voice/cta.wav $H/voice_jobs/ssb-5-galti/take2/L14.wav
cp "$REPO"/brain/tools/* /tmp/g/; cp "$REPO"/brain/examples/*.txt /tmp/g/r/; cp "$REPO"/brain/scripts/*.txt /tmp/g/r/ 2>/dev/null || true
cp -r "$REPO"/brain/engine/* /tmp/w/; cp "$REPO"/brain/tools/*.js /tmp/w/src/
for w in "$@"; do case $w in
voice) pip install -q numpy scipy soundfile onnxruntime pyyaml
  ls /tmp/asr/*300M*/model.int8.onnx >/dev/null 2>&1 || { f=sherpa-onnx-omnilingual-asr-1600-languages-300M-ctc-int8-2025-11-12; curl -sfL --retry 5 https://github.com/k2-fsa/sherpa-onnx/releases/download/asr-models/$f.tar.bz2 | tar xj -C /tmp/asr; } ;;
render) cd /tmp/w; mkdir -p a/anim
  while read -r n p; do [ -s a/anim/$n.fbx ] || echo "$n $p"; done < anims.txt | xargs -r -P 8 -n 2 sh -c 'curl -sf --retry 4 -o a/anim/$0.fbx "https://raw.githubusercontent.com/microsoft/Microsoft-Rocketbox/master/$1"'
  [ "$(ls a/anim | wc -l)" -ge "$(wc -l < anims.txt)" ]
  [ -d node_modules/three ] || { npm init -y >/dev/null; npm i --silent three@0.170 ${PW:-playwright@1.63.0}; } ;;
esac; done
