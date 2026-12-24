#!/bin/bash
# apt.sh PACKAGE...: installs Ubuntu packages and never hangs: a slow mirror is cut off and tried again; ffmpeg has a second source on GitHub
O="-qq -o Acquire::http::Timeout=20 -o Acquire::https::Timeout=20 -o Acquire::Retries=2 -o DPkg::Lock::Timeout=60"
for i in 1 2 3 4 5; do
  sudo timeout -k 5 150 apt-get $O update; sudo DEBIAN_FRONTEND=noninteractive timeout -k 5 240 apt-get $O install -y "$@" && exit 0
  echo "packages: try $i failed"; sudo timeout 60 dpkg --configure -a
  if [ "$*" = ffmpeg ]; then
    curl -sfL -m 240 https://github.com/BtbN/FFmpeg-Builds/releases/download/latest/ffmpeg-master-latest-linux64-gpl.tar.xz | sudo tar xJ -C /usr/local/bin --strip-components=2 --wildcards '*/bin/ffmpeg' '*/bin/ffprobe' && ffprobe -version >/dev/null && exit 0
  fi
  sleep $((i*10))
done
exit 1
