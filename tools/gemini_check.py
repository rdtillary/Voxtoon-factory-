"""Check TTS takes with Gemini: transcript + rough word timings + delivery notes.
(faster-whisper hangs on this PC, so this replaces it.)

Usage: python gemini_check.py a.wav b.wav ...   -> prints JSON per file
"""
import base64, json, sys, time, urllib.request, urllib.error
sys.path.insert(0, __import__("os").path.dirname(__file__))
from gemini_tts import keys

MODEL = "gemini-flash-latest"
ASK = ("Transcribe this Hindi/Hinglish voice clip exactly (Devanagari for Hindi words, Latin for English words). "
       "Return ONLY JSON: {\"text\": str, \"extra_words\": str (anything spoken that is NOT part of the script line, e.g. stage directions), "
       "\"words\": [{\"w\": str, \"t\": seconds_start}], \"delivery\": str (one short phrase on emotion/tone)}")


def check(path, ks, st):
    b64 = base64.b64encode(open(path, "rb").read()).decode()
    body = {"contents": [{"parts": [{"text": ASK}, {"inlineData": {"mimeType": "audio/wav", "data": b64}}]}],
            "generationConfig": {"responseMimeType": "application/json", "temperature": 0}}
    for _ in range(len(ks) * 2):
        k = ks[st["i"] % len(ks)]
        req = urllib.request.Request(f"https://generativelanguage.googleapis.com/v1beta/models/{MODEL}:generateContent",
                                     data=json.dumps(body).encode(), headers={"x-goog-api-key": k, "content-type": "application/json"})
        try:
            d = json.load(urllib.request.urlopen(req, timeout=120))
            return json.loads(d["candidates"][0]["content"]["parts"][0]["text"])
        except (TimeoutError, ConnectionError, OSError) as e:
            if not isinstance(e, urllib.error.HTTPError):
                st["i"] += 1; time.sleep(2); continue
            if e.code in (404, 429, 403, 500, 503):
                st["i"] += 1; time.sleep(2); continue
            raise
        except urllib.error.HTTPError as e:
            if e.code in (404, 429, 403, 500, 503):
                st["i"] += 1; time.sleep(2); continue
            raise
    raise RuntimeError("all keys failed")


if __name__ == "__main__":
    ks, st = keys(), {"i": 0}
    for p in sys.argv[1:]:
        r = check(p, ks, st)
        print(p, json.dumps({k: r.get(k) for k in ("text", "extra_words", "delivery")}, ensure_ascii=False), flush=True)


