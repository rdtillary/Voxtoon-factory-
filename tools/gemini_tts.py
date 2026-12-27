"""Gemini (Google AI Studio) TTS for voxtoon reels.

Usage:
  python gemini_tts.py lines.json out_dir [--only L03,L05b] [--model gemini-3.8-flash-tts]

lines.json = [{"id": "L01", "text": "...", "voice": "Sadaltager", "style": "ominous, slow, suspense"}, ...]
Writes out_dir/<id>.wav (24 kHz mono 16-bit, silence trimmed at both ends).

Keys: read from the Windows user env var GEMINI_API_KEYS (comma separated), tried in order; on a
quota / rate / 5xx error it moves to the next key. Keys are never printed or written anywhere.
"""
import base64, json, os, sys, time, urllib.request, urllib.error, wave
import numpy as np

MODEL = "gemini-3.8-flash-tts"
BASE_STYLE = "INDIAN MAN, Hindi-English (Hinglish) narrator for an Instagram reel about the SSB interview"


def keys():
    v = os.environ.get("GEMINI_API_KEYS", "")
    if not v:
        try:
            import winreg
            with winreg.OpenKey(winreg.HKEY_CURRENT_USER, "Environment") as k:
                v = winreg.QueryValueEx(k, "GEMINI_API_KEYS")[0]
        except Exception:
            v = os.environ.get("GEMINI_API_KEY", "")
    return [x.strip() for x in v.split(",") if x.strip()]


def prompt(line):
    # gemini-3.8-flash-tts READS ALOUD any direction placed in the user text (even "Say X: ...").
    # So the user text is ONLY the line; the delivery goes in systemInstruction (see synth()).
    # systemInstruction is refused (HTTP 400) by the TTS models. Emotion goes in as inline
    # audio tags: line["tags"] like "[ominous] [hushed]" and [pause]/[shouting] inside the text.
    return f"{line.get('tags', '')} {line['text']}".strip()


def synth(line, model, ks, state):
    body = {
        "contents": [{"parts": [{"text": prompt(line)}]}],
        "generationConfig": {
            "responseModalities": ["AUDIO"],
            "speechConfig": {"voiceConfig": {"prebuiltVoiceConfig": {"voiceName": line.get("voice", "Sadaltager")}}},
        },
    }
    data = json.dumps(body).encode()
    url = f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent"
    tries = 0
    while tries < len(ks) * 3:
        k = ks[state["i"] % len(ks)]
        req = urllib.request.Request(url, data=data, headers={"x-goog-api-key": k, "content-type": "application/json"})
        try:
            d = json.load(urllib.request.urlopen(req, timeout=180))
            part = d["candidates"][0]["content"]["parts"][0]["inlineData"]
            pcm = np.frombuffer(base64.b64decode(part["data"]), dtype=np.int16)
            return pcm
        except urllib.error.HTTPError as e:
            code = e.code
            msg = e.read().decode("utf8", "ignore")[:200]
            print(f"  key #{state['i'] % len(ks) + 1}: HTTP {code} {msg.splitlines()[0] if msg else ''}", flush=True)
            if code in (429, 403, 500, 502, 503, 504):
                state["i"] += 1
                tries += 1
                time.sleep(5)
                continue
            raise
        except (KeyError, IndexError) as e:
            print("  bad response, retrying", flush=True)
            tries += 1
            time.sleep(2)
    raise RuntimeError("all keys failed")


def trim(pcm, thr=350, pad=int(24000 * 0.04)):
    a = np.abs(pcm.astype(np.int32))
    idx = np.where(a > thr)[0]
    if not len(idx):
        return pcm
    return pcm[max(0, idx[0] - pad): min(len(pcm), idx[-1] + pad)]


def write(path, pcm, sr=24000):
    with wave.open(path, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes(pcm.astype(np.int16).tobytes())


if __name__ == "__main__":
    lines = json.load(open(sys.argv[1], encoding="utf-8-sig"))
    out = sys.argv[2]
    os.makedirs(out, exist_ok=True)
    only = None
    model = MODEL
    if "--only" in sys.argv:
        only = set(sys.argv[sys.argv.index("--only") + 1].split(","))
    if "--model" in sys.argv:
        model = sys.argv[sys.argv.index("--model") + 1]
    ks = keys()
    if not ks:
        sys.exit("no GEMINI_API_KEYS")
    state = {"i": 0}
    for ln in lines:
        if only and ln["id"] not in only:
            continue
        if os.environ.get("SKIP_DONE") and os.path.exists(os.path.join(out, ln["id"] + ".wav")):
            continue
        print(f"{ln['id']} ({ln.get('voice', 'Sadaltager')}) ...", flush=True)
        pcm = trim(synth(ln, model, ks, state))
        write(os.path.join(out, ln["id"] + ".wav"), pcm)
        print(f"  {len(pcm) / 24000:.2f} s", flush=True)

