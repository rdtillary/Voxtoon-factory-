#!/bin/bash
# Voice for a reel. Each Gemini voice model has its own daily limit, so try the usual one first, then the others these keys can use.
# tts_any_model.sh <reel dir> <work dir>
first=gemini-3.8-flash-tts
others=$(python3 - <<'PY'
import json, os, urllib.request
for k in [x.strip() for x in os.environ.get("GEMINI_API_KEYS", "").split(",") if x.strip()]:
    try:
        r = urllib.request.Request("https://generativelanguage.googleapis.com/v1beta/models?pageSize=1000", headers={"x-goog-api-key": k})
        n = [m["name"].split("/")[-1] for m in json.load(urllib.request.urlopen(r, timeout=30))["models"]]
        print("\n".join(sorted((x for x in n if "tts" in x and x != "gemini-3.8-flash-tts"), reverse=True))); break
    except Exception: pass
PY
)
echo "voice models: $first" $others
for m in $first $others; do
  echo "== $m"; TTS_MODEL=$m python tools/build.py tts "$1" "$2" && exit 0
done
exit 75
