"""Spell the English words of a line in Devanagari before it goes to Gemini TTS, so every line keeps the same Indian accent.
Gemini reads a Latin-script word (and above all an all-English line) with an English accent; written in Devanagari it reads it the Hindi way.
Captions are untouched (they come from `cap`). Words: tools/hinglish.json (add new ones there); an unknown all-caps word or a single letter
is spelled letter by letter; any other unknown word stays as it is and is listed by `python tools/hinglish.py reels`.
Set TTS_LATIN=1 to turn this off."""
import json, os, re, sys
D = json.load(open(os.path.join(os.path.dirname(__file__), "hinglish.json"), encoding="utf-8"))
LET = dict(zip("ABCDEFGHIJKLMNOPQRSTUVWXYZ", "ए बी सी डी ई एफ़ जी एच आई जे के एल एम एन ओ पी क्यू आर एस टी यू वी डब्ल्यू एक्स वाई ज़ेड".split()))
TOK = re.compile(r"[A-Za-z]+(?:'[A-Za-z]+)?")
missing = set()


def word(w):
    k = w.lower()
    if k in D: return D[k]
    if (w.isupper() and len(w) <= 5) or len(w) == 1: return "-".join(LET[c] for c in w.upper())
    if "'" in k and k.split("'")[0] in D: return D[k.split("'")[0]]
    missing.add(k); return w


def deva(text):
    if os.environ.get("TTS_LATIN") == "1": return text
    return TOK.sub(lambda m: word(m.group(0)), text)


if __name__ == "__main__":
    import glob, yaml
    for f in sorted(glob.glob(os.path.join(sys.argv[1] if len(sys.argv) > 1 else "reels", "*", "reel.yaml"))):
        for l in yaml.safe_load(open(f, encoding="utf-8")).get("lines", []): deva(str(l.get("say", "")))
    print("unknown words:", " ".join(sorted(missing)) or "none")
