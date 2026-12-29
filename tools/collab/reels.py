"""SSB Stay x SSB Arena: stages, cameras, acting and sound for the 10 collab reels -> reels/<name>/reel.yaml
  python tools/collab/reels.py [reel ...]
"@n" in shot / face / hands / gaze / cue / sfx / over = phrase n of the line (1 = first, 2.5 = middle of the second, last + 1 = end of the line, + 0.4 more = 0.4 s later).
Phrase times come from tools/collab/align.json (align_lines.py); without it they are estimated from the text."""
import json, math, os, re, sys, yaml
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from scripts import R, VOICES
AL = json.load(open(os.path.join(HERE, "align.json"))) if os.path.exists(os.path.join(HERE, "align.json")) else {}

# ---------------- camera and light ----------------
def cam(x, z, size="mid", yaw=0, pitch=4, y=None, sit=0, fov=45, push=0.09, drift=2.5):
    """size = close | mid | full | wide or the visible height in metres; the target is the person at (x, z)"""
    H, ty = {"close": (1.25, 1.24), "mid": (1.75, 1.13), "full": (2.6, 1.12), "wide": (3.6, 1.45)}.get(size, (size, 1.2)); ty = (y if y is not None else ty - (0.2 if sit else 0)); d = H / 2 / math.tan(math.radians(fov) / 2); out = []
    for k, q in ((1 + push, -drift), (1 - push, drift)):
        a, p = math.radians(yaw + q), math.radians(pitch); out.append([[round(x + d * k * math.sin(a) * math.cos(p), 3), round(ty + d * k * math.sin(p), 3), round(z + d * k * math.cos(a) * math.cos(p), 3)], [x, ty, z], fov])
    return out
def rig(x=0, z=0, k=34, back=0, warm="#ffb46a", cool="#9fc4ff", f=2.4, y=2.9, r=1):
    s = -1 if back else 1
    return {"key": [x + 0.6 * s, y, z + 3.0 * s, x, 1.05, z, k], "r1": [x + 1.7 * s, 2.7, z - 1.9 * s, x, 1.2, z, 24 * r, warm], "r2": [x - 1.7 * s, 2.7, z - 1.9 * s, x, 1.2, z, 22 * r, cool], "fill": [x, 2.0, z + 2.4 * s, f]}
def who(x, z, ry=0, f="calm", h="idle", **k): return {"at": [x, z], "ry": ry, "f": f, "h": h, **k}
def stage(set_, w, r=None, light=None, **k): return {"set": set_, "who": w, "rig": r or rig(), **({"light": light} if light else {}), **k}

# ---------------- the cast ----------------
FORMAL = lambda s, b, d, sh, tie, td, **k: {"seed": s, "body": b, "bodyD": d, "shirt": sh, "cuff": b, "tie": tie, "tieD": td, "res": 1900, **k}
CAST = {
 "io": {"seed": 1, "suit": True, "body": "#26376a", "bodyD": "#172247", "lapel": "#1c2a55", "tie": "#c5283a", "tieD": "#8f1626", "hairStyle": "side", "hair": "#8d8a8c", "hairD": "#5f5c62", "brow": "#3b3438", "moustache": "#4a4448", "glasses": "#2a2226", "wide": 1.12, "res": 2100},
 "io2": {"seed": 5, "suit": True, "body": "#3f4a3a", "bodyD": "#232b20", "lapel": "#2f3a2c", "tie": "#e0a03a", "tieD": "#a86f18", "hairStyle": "side", "hair": "#2d2522", "hairD": "#15100e", "moustache": "#1f1815", "wide": 1.14, "res": 2100},
 "io3": {"seed": 8, "suit": True, "body": "#5a2438", "bodyD": "#371322", "lapel": "#451a2a", "tie": "#2f6fc0", "tieD": "#1b4a88", "hairStyle": "bald", "hair": "#b8b2b0", "hairD": "#8a8480", "brow": "#6a6462", "moustache": "#8a8480", "glasses": "#2a2226", "wide": 1.15, "res": 2100},
 "ravi": FORMAL(4, "#8fc4f0", "#5a93cc", "#bfe0fa", "#22336b", "#141f48", hairStyle="quiff"),
 "papaA": {"seed": 21, "top": "openshirt", "body": "#d8b56a", "bodyD": "#a5823c", "trim": "#e6c987", "inner": "#fffdf6", "cuff": "#d8b56a", "hairStyle": "side", "hair": "#8a8684", "hairD": "#5f5b5a", "brow": "#4a4644", "moustache": "#6a6462", "stubble": True, "wide": 1.08, "res": 1900},
 "raviC": {"seed": 4, "top": "jacket", "body": "#2f8f9a", "bodyD": "#1c626b", "trim": "#17505a", "inner": "#fffaf0", "cuff": "#2f8f9a", "hairStyle": "quiff", "res": 1900},
 "dev": {"seed": 12, "top": "jacket", "body": "#e0602c", "bodyD": "#a53f16", "trim": "#8a3210", "inner": "#fff3da", "cuff": "#e0602c", "hairStyle": "spike", "hair": "#2a1f1c", "hairD": "#120c0a", "res": 2100},
 "kab": {"seed": 14, "top": "jacket", "body": "#2a2433", "bodyD": "#15111c", "trim": "#4a4058", "inner": "#e0243a", "chain": True, "cuff": "#2a2433", "hairStyle": "quiff", "hair": "#2a1f1c", "wide": 1.06, "res": 1900},
 "man": {"seed": 16, "top": "openshirt", "body": "#4f9a6a", "bodyD": "#2f6b46", "trim": "#79c294", "checks": "#e8ffe8", "cuff": "#4f9a6a", "hairStyle": "side", "hair": "#2a1d1a", "res": 1900},
 "b1": {"seed": 22, "top": "tee", "body": "#ffb52e", "bodyD": "#c98414", "trim": "#c98414", "cuff": "#ffb52e", "hairStyle": "spike", "glasses": "#2a2226", "wide": 0.94, "res": 1500},
 "b2": {"seed": 24, "top": "sweater", "body": "#7a4fb8", "bodyD": "#4e2f80", "cuff": "#7a4fb8", "hairStyle": "side", "hair": "#4a2c1c", "hairD": "#2c180e", "wide": 1.1, "res": 1300},
 "b3": {"seed": 26, "top": "tee", "body": "#2f6fc0", "bodyD": "#1c4682", "stripes": "#f3f0ea", "trim": "#1c4682", "cuff": "#2f6fc0", "hairStyle": "quiff", "hair": "#1c1614", "res": 1300},
 "b4": {"seed": 28, "top": "openshirt", "body": "#e0607a", "bodyD": "#a83a54", "trim": "#f59ab0", "cuff": "#e0607a", "hairStyle": "side", "stubble": True, "wide": 1.05, "res": 1300},
 "harp": {"seed": 30, "top": "sweater", "body": "#c8562f", "bodyD": "#8a3416", "cuff": "#c8562f", "hairStyle": "side", "hat": "turban", "hatC": "#f0a02c", "beard": "#1f1512", "wide": 1.1, "res": 1700},
 "gto": {"seed": 32, "top": "uniform", "body": "#6f7f4a", "bodyD": "#48552c", "badge": "GTO", "cuff": "#6f7f4a", "hairStyle": "side", "hat": "beret", "hatC": "#5a1f2a", "moustache": "#17121a", "wide": 1.15, "scale": 1.05, "res": 1700},
 "offr": {"seed": 34, "top": "uniform", "body": "#c9a766", "bodyD": "#9a7a3e", "badge": "SSB", "cuff": "#c9a766", "hairStyle": "side", "hat": "beret", "hatC": "#1c2c5a", "moustache": "#4a4448", "wide": 1.14, "scale": 1.05, "res": 1900},
 "neha": {"seed": 36, "top": "jacket", "body": "#1f8f86", "bodyD": "#115a54", "trim": "#0d4843", "inner": "#fff3da", "cuff": "#1f8f86", "hairStyle": "long", "hair": "#3a2020", "hairD": "#1f0f10", "lashes": True, "wide": 0.92, "scale": 0.95, "res": 2000},
 "papa5": {"seed": 38, "top": "sweater", "body": "#8a2f3a", "bodyD": "#571a24", "shirt": "#fbf3df", "cuff": "#8a2f3a", "hairStyle": "side", "hair": "#a8a4a2", "hairD": "#7a7674", "brow": "#5a5654", "moustache": "#8a8684", "glasses": "#2a2226", "wide": 1.12, "res": 2100},
 "arv": {"seed": 40, "top": "tee", "body": "#2f6fc0", "bodyD": "#1c4682", "trim": "#ffc83a", "print": "NCC", "printC": "#ffe08a", "cuff": "#2f6fc0", "hairStyle": "side", "hair": "#2a1d1a", "res": 1900},
 "arj": {"seed": 42, "top": "jacket", "body": "#d8432f", "bodyD": "#962818", "trim": "#7a1e10", "inner": "#fff6e0", "cuff": "#d8432f", "hairStyle": "quiff", "hair": "#2a1d1a", "res": 1900},
 "dada": {"seed": 44, "top": "sweater", "body": "#e6dcc6", "bodyD": "#b5a78a", "shirt": "#ffffff", "cuff": "#e6dcc6", "hairStyle": "bald", "hair": "#efece8", "hairD": "#c8c4c0", "brow": "#b8b4b0", "moustache": "#e6e2de", "glasses": "#2a2226", "wide": 1.04, "scale": 0.95, "res": 1900},
 "sam": FORMAL(46, "#f3e6c8", "#c8b48a", "#fff6e0", "#7a1f2a", "#4e0f18", hairStyle="spike", hair="#2a1f1c", glasses="#2a2226"),
 "samC": {"seed": 46, "top": "tee", "body": "#e0a02c", "bodyD": "#a87010", "trim": "#a87010", "cuff": "#e0a02c", "hairStyle": "spike", "hair": "#2a1f1c", "glasses": "#2a2226", "phones": "#e0243a", "res": 1900},
 "nik": FORMAL(48, "#b6e0c0", "#7ab48a", "#d8f2de", "#24482c", "#122a18", hairStyle="side", hair="#3a2418", hairD="#1f120c"),
 "nikC": {"seed": 48, "top": "sweater", "body": "#3f8f6a", "bodyD": "#235f44", "cuff": "#3f8f6a", "hairStyle": "side", "hair": "#3a2418", "hairD": "#1f120c", "res": 1500},
 "ek": {"seed": 50, "top": "jacket", "body": "#d8432f", "bodyD": "#962818", "trim": "#7a1e10", "inner": "#fff6e0", "cuff": "#d8432f", "hairStyle": "spike", "hair": "#2a1f1c", "hairD": "#120c0a", "res": 1900},
 "do": {"seed": 52, "top": "jacket", "body": "#2f7fb4", "bodyD": "#1b4f7a", "trim": "#143c5e", "inner": "#fff6e0", "cuff": "#2f7fb4", "hairStyle": "side", "hair": "#33211b", "res": 1900},
 "ekF": FORMAL(50, "#f0b0a4", "#c87a6c", "#fad4cc", "#7a1e10", "#4e1008", hairStyle="spike", hair="#2a1f1c", hairD="#120c0a", bib="11"),
 "doF": FORMAL(52, "#9ccdf0", "#649ccc", "#c8e4f8", "#1b4f7a", "#0f2f4a", hairStyle="side", hair="#33211b", bib="12"),
 "rah": {"seed": 54, "top": "jacket", "body": "#4a6fa8", "bodyD": "#2c4772", "trim": "#223a5e", "inner": "#ffe9c0", "cuff": "#4a6fa8", "hairStyle": "quiff", "hair": "#33211b", "res": 2000},
 "rahF": FORMAL(54, "#c6d4ee", "#8fa4cc", "#e2eafa", "#2c4772", "#182a48", hairStyle="quiff", hair="#33211b"),
 "papa9": {"seed": 56, "top": "openshirt", "body": "#f0e6d0", "bodyD": "#c2b088", "trim": "#fff6e4", "inner": "#ffffff", "cuff": "#f0e6d0", "hairStyle": "bald", "hair": "#6a6462", "hairD": "#4a4442", "brow": "#3a3432", "moustache": "#4a4442", "wide": 1.12, "res": 2000},
 "vik": {"seed": 58, "top": "jacket", "body": "#5d7440", "bodyD": "#39491f", "trim": "#2f3d1a", "inner": "#fff3da", "cuff": "#5d7440", "hairStyle": "side", "hair": "#241815", "stubble": True, "wide": 1.04, "res": 2000},
 "vikF": FORMAL(58, "#dfe8f4", "#a4b4cc", "#f4f8fd", "#39491f", "#222d10", hairStyle="side", hair="#241815", stubble=True, wide=1.04, bib="19"),
 "dst": {"seed": 60, "top": "tee", "body": "#e0607a", "bodyD": "#a83a54", "trim": "#ffd0da", "cuff": "#e0607a", "hairStyle": "spike", "hair": "#4a2c1c", "hairD": "#2c180e", "res": 1800},
 "dstF": FORMAL(60, "#f6cfd8", "#cc93a2", "#fde8ed", "#a83a54", "#6e2034", hairStyle="spike", hair="#4a2c1c", hairD="#2c180e", bib="13"),
 "f1": FORMAL(62, "#c8e2b4", "#92b478", "#e2f2d4", "#24482c", "#122a18", hairStyle="side", glasses="#2a2226", res=1300, bib="9"), "f2": FORMAL(64, "#f8dc9c", "#cca458", "#ffefc8", "#7a4a12", "#4c2c08", hairStyle="quiff", res=1300, bib="21"), "f3": FORMAL(66, "#cbbcf0", "#9884c8", "#e4daf9", "#3a2560", "#22123e", hairStyle="spike", res=1300, bib="7"),
 "manF": FORMAL(16, "#a8dcb8", "#6cac80", "#ccf0d6", "#2f6b46", "#1a4029", hairStyle="side", bib="5"), "kabF": FORMAL(14, "#f0a8a8", "#c46c6c", "#fad0d0", "#2a2433", "#15111c", hairStyle="quiff", bib="1", wide=1.06),
}
PHONE_RIG = {"key": [0.4, 3.0, 3.6, 0.6, 1.0, 0.3, 40], "r1": [-2.2, 2.9, -0.9, 0.5, 1.2, 0, 22, "#ffd08a"], "r2": [2.2, 2.9, -0.9, 0.5, 1.2, 0, 22, "#a8f0e4"], "fill": [0.6, 1.8, 2.0, 2.0]}
def end(id_): # the SSB Arena phone, the hero of the reel behind it
    return {"end": {"set": "study", "phone": True, "rig": PHONE_RIG, "who": {id_: who(0.62, -0.2, 0, "confident", "lap", g="lens", sit=1)}}}, {"end": ["end", [[0.68, 1.13, 1.6], [0.62, 1.05, 0.5], 41], [[0.65, 1.11, 1.5], [0.62, 1.045, 0.5], 41]]}
SEAT = 0.06 # how much higher a bed is than a chair
DORM = lambda w, x=0, z=1.2, light="in", sky="night", **k: stage("dorm", w, k.pop("r", None) or rig(x, z, 36), light, sky=sky, **k)
SIGN = [[[0.12, 1.75, 1.2], [0, 1.8, -4.5], 44], [[0.0, 1.85, 0.15], [0, 1.9, -4.5], 44]] # push in on the SSB STAY board
STAYX = [[[0.7, 1.35, 5.6], [0.05, 2.0, -2.0], 48], [[0.2, 1.4, 4.4], [0.0, 2.05, -2.0], 47]] # the building from the street
C = {} # the reels

# ================= 1. Papa kya karte hain =================
def office(io, hero, **q):
    a = who(0, -0.55, 0, "ask", "desk", sit=1); b = who(0, 1.78, 180, "nervous", "clasp", sit=1)
    return {"io": stage("office", {io: a, hero: {**b, "h": "lap"}}, rig(0, -0.4, 34), "in", cut=1), "hr": stage("office", {hero: b}, rig(0, 1.8, 34, back=1), "in", cut=1)}
OFF = {"io": ["io", *cam(0, -0.5, "close", 6, 5, y=1.1)], "iom": ["io", *cam(0, -0.4, 1.7, -14, 6, y=1.12)], "ots": ["io", *cam(-0.05, 0.3, 2.7, 24, 11, y=1.08)], "hr": ["hr", *cam(0, 1.78, "close", 186, 3, y=1.08)], "hrc": ["hr", *cam(0, 1.78, 0.92, 174, 2, y=1.17, push=0.13)], "hrm": ["hr", *cam(0, 1.78, 1.75, 196, 6, y=1.05)]}
e, ec = end("ravi")
C["ssbstay-01-papa"] = dict(title="IO: Papa kya karte hain? (SSB Stay)", key="PRO", cover=("IO KA SAWAAL", "PAPA KYA|KARTE HAIN?", "Aur usne jhooth bol diya", 1.4),
 story=dict(drill="AI INTERVIEW", srt="Papa kya karte hain?", typed="Sir, auto chalate hain", papers={"piq": {"title": "PIQ", "lines": ["Naam: Ravi", "Pita ka kaam:", "Auto driver", "Attempt: 1st"], "head": "#0f766e", "stamp": "SACH", "good": 1, "stampY": 0.82}}),
 stages={**office("io", "ravi"), **e, "stay": stage("stay", {"papaA": who(-0.42, 1.0, 14, "warm", "carry", from_=[-1.7, 1.5], walk=46, hold=["case", 0, 0]), "raviC": who(0.42, 0.9, -12, "happy", "idle", from_=[-0.8, 1.6], walk=46, pack="#e0602c")}, rig(0, 0.9, 40), "night", sky="night"),
   "bye": stage("stay", {"papaA": who(-0.3, 0.2, 38, "warm", "shoulderL"), "raviC": who(0.36, 0.15, -30, "moved", "idle", pack="#e0602c")}, rig(0, 0.2, 40), "night", sky="night", cut=1), "sleep": DORM({"raviC": who(1.02, 1.3, 0, "sleep", "idle", y=0.42, rz=-90)}, 1.4, 1.3, "dim", dark=1, props={"covers": [4]}), "piq": stage("desk", {}, rig(0, 0, 40), "in", paper="piq")},
 shots={**OFF, **ec, "stay": ["stay", *cam(0, 0.6, 4.2, 6, 1, y=1.75, push=0.12)], "bye": ["bye", *cam(0.03, 0.2, 2.1, -4, 2, y=1.2)], "sleep": ["sleep", *cam(2.05, 1.3, 2.1, 6, 20, y=0.8)], "piq": ["piq", *cam(0, 0.0, 2.25, 0, 64, y=0.02, drift=1)]},
 lines=[dict(shot="io", face={"io": "ask, stern@1.6"}, hands={"io": "desk, ask@1.3"}, gaze={"io": "lens"}, sfx="low_boom@1:-9"),
  dict(shot="hrc", face={"ravi": "startled, nervous@1.6, doubtself@2.4"}, gaze={"ravi": "lens, away@2.3"}, sfx="heartbeat@1.2:-9, heartbeat@2.4:-8", mood="tense"),
  dict(shot="hr", face={"ravi": "nervous"}, hands={"ravi": "both"}, gaze={"ravi": "away, lens@1.6"}),
  dict(shot="iom", face={"io": "doubt"}, hands={"io": "chin"}, gaze={"io": "lens"}),
  dict(shot="hrc", face={"ravi": "doubtself"}, gaze={"ravi": "down, lens@1.5"}, hands={"ravi": "clasp"}),
  dict(shot="io", face={"io": "cold"}, hands={"io": "desk"}, gaze={"io": "lens"}, sfx="clock_tick@2.35:-8, clock_tock@2.75:-8, heartbeat@2.95:-7"),
  dict(shot="hrc", face={"ravi": "panic, crushed@1.5"}, gaze={"ravi": "lens, down@1.6"}, sfx="low_boom@2:-5", mood="sad"),
  dict(shot="ots@1, stay@2, bye@3.5, stay2@4, sleep@6", face={"io": "letdown"}, cue="", sfx="birds@2:-24", mood="hope"),
  dict(shot="iom", face={"io": "warm"}, hands={"io": "both"}, gaze={"io": "lens"}, mood="calm"),
  dict(shot="hr@1, hrc@2", face={"ravi": "sad, tears@2"}, hands={"ravi": "clasp, heart@2"}, gaze={"ravi": "down, lens@1.5"}, mood="sad"),
  dict(shot="io", face={"io": "resolve, stern@2"}, hands={"io": "one, desk@2.7"}, gaze={"io": "lens"}, sfx="low_boom@2:-4", mood="hope"),
  dict(shot="piq@1, hrm@3", face={"ravi": "resolve, confident@3"}, hands={"ravi": "lap"}, gaze={"ravi": "lens"}, cue="piq1@0.7, piq2@1, piq3@1.7, piq4@2.2, piqS@2.7", sfx="pen_scratch@1.6:-8, stamp@2.7:-4", mood="hope"),
  dict(shot="end", cue="app1@1, end@3")],
 caption="""IO ne pucha: "Papa kya karte hain?" Aur usne jhooth bol diya. 💔

PIQ mein papa ka jo kaam hai, wahi likho. IO kaam nahi, sachchai dekhte hain.

SSB se pehle rukna hai? @ssbstay.in: SSB candidates ke liye bahut affordable dormitory, Jalandhar, Prayagraj aur Bhopal mein.

Interview ki practice chahiye? Comment karo PRO, link DM mein 📩

Apne papa ko tag karo jinki wajah se tum yahan tak pahunche ho ❤️""")
C["ssbstay-01-papa"]["shots"]["stay2"] = ["bye", *STAYX]

# ================= 2. Wallet gayab =================
e, ec = end("dev"); DEV = lambda f="panic", h="flail", **k: who(0.05, 1.2, 0, f, h, g="lens", pack="#2f6fc0", **k)
C["ssbstay-02-wallet"] = dict(title="Wallet gayab, kal SSB hai: SRT (SSB Stay)", key="SRT", cover=("KAL SUBAH SSB HAI", "WALLET|GAYAB!", "Tum kya karoge? 30 second", 0.9),
 story=dict(boardHi="भोपाल जं.", board="BHOPAL JN", srt="Station par utre. Wallet gayab. Kal subah SSB hai. Usne...", typed="Report ki, card block...", hall1="SRT", papers={"weak": {"title": "JAWAB 1", "lines": ["Wallet gayab,", "ghabra gaya,", "papa ko call kiya."], "stamp": "ADHOORA", "head": "#8a1f34", "stampY": 0.8, "px": 118}, "strong": {"title": "JAWAB 2", "lines": [["Police mein report", "ok"], ["Card block", "ok"], ["UPI se auto", "ok"], ["Time par dormitory", "ok"]], "head": "#0f766e", "px": 104}}),
 stages={**e, "stn": stage("station", {"dev": DEV("startled", "surrender"), "b2": who(-1.05, -0.35, 30, "calm", "carry", hold="case"), "tte": who(1.25, -0.5, -30, "stern", "write")}, rig(0.05, 1.1, 40), "dusk"), "hall": {"set": "hall", "rig": {"key": [0.6, 3.9, 4.6, 0, 1.2, 1.0, 54], "r1": [-3, 3.8, -3, 0, 1.0, 0, 40, "#ffcf94"], "r2": [3, 3.8, -6, 0, 1.0, -4, 40, "#bcd8ff"], "fill": [0, 3.4, -5, 9]}, "who": {}},
   "think": stage("station", {"dev": DEV("doubt", "chin")}, rig(0.05, 1.1, 40), "dusk"), "weak": stage("desk", {}, rig(0, 0, 40), "in", paper="weak"), "strong": stage("desk", {}, rig(0, 0, 40), "in", paper="strong"), "call": stage("station", {"dev": DEV("panic", "phone", hold="phone")}, rig(0.05, 1.1, 40), "dusk"),
   "rpf": stage("station", {"dev": who(0.42, 0.9, -28, "resolve", "both", pack="#2f6fc0"), "rpf1": who(-0.4, 0.8, 30, "calm", "write")}, rig(0, 0.9, 40), "dusk"), "auto": stage("stay", {"dev": who(-0.15, 1.0, 20, "relief", "wave", pack="#2f6fc0")}, rig(0.4, 0.8, 42), "night", sky="night"),
   "dorm": DORM({"dev": who(-0.78, 1.32, 34, "relief", "thumb", sit=1, y=SEAT), "b2": who(0.85, -0.42, -40, "happy", "wave", sit=1, y=SEAT), "b3": who(-0.85, -2.2, 40, "calm", "read", hold="copy", sit=1, y=SEAT)}, 0, 1.2), "two": stage("station", {"dev": DEV("confident", "folded")}, rig(0.05, 1.1, 40), "dusk")},
 shots={**ec, "wide": ["stn", [[0.3, 1.5, 4.9], [0.08, 1.7, -0.3], 56], [[0.12, 1.4, 3.5], [0.06, 1.52, 0.2], 54]], "face": ["stn", *cam(0.05, 1.2, "close", 6, 2, push=0.12)], "hall": ["hall", [[1.1, 3.1, 2.6], [0, 1.5, -6], 62], [[0.5, 2.6, 0.6], [0, 1.75, -7], 60]], "clock": ["hall", [[0.2, 2.5, -4.2], [0, 2.3, -11.8], 40], [[0, 2.6, -5.9], [0, 2.35, -11.8], 40]], "think": ["think", *cam(0.05, 1.2, "mid", -8, 2, push=0.14)], "weak": ["weak", *cam(0, 0, 2.25, 0, 64, y=0.02, drift=1)], "call": ["call", *cam(0.05, 1.2, "close", 8, 2)], "strong": ["strong", *cam(0, 0, 2.25, 0, 64, y=0.02, drift=1)], "rpf": ["rpf", *cam(0, 0.85, 2.3, 2, 3)], "auto": ["auto", *cam(0.35, 0.6, 3.8, 6, 2, y=1.55)], "dorm": ["dorm", *cam(-0.42, 1.2, 2.55, -6, 6, y=1.15)], "sign": ["dorm", *SIGN], "two": ["two", *cam(0.05, 1.2, "mid", -6, 2)]},
 capY={"hall": 1440, "clock": 1590},
 lines=[dict(shot="face@1, wide@2, face@4", face={"dev": "startled, panic@1.4, nervous@3, scared@4"}, hands={"dev": "surrender, head@2, both@4"}, sfx="low_boom@1:-3, murmur_m1@1:-22, heartbeat@4:-8", mood="tense"),
  dict(shot="hall@1, clock@5", cue="sixty@2.6, thirty@3, count@5", sfx="thunk@2.6:-7, thunk@3:-7, low_boom@5:-5", mood="tense"),
  dict(shot="think", over=[dict(kind="ring", x=880, y=420, **{"from": 2.3, "to": "3+2.4"}, n=30, long=1)], sfx=", ".join(f"clock_{'tick' if i % 2 == 0 else 'tock'}@3+{.05 + i * .3:.2f}:-7" for i in range(8)) + ", ding@3+2.4:-8", mood="tense"),
  dict(shot="weak@1, call@2.5, weak2@3", cue="weak1@1.2, weak2@2, weak3@2.4, weakS@4", sfx="pen_scratch@1.3:-9, pen_scratch@2:-9, stamp@4:-4", mood="tense"),
  dict(shot="strong@1, rpf@2, strong@3, auto@4.2, strong@5.3", cue="strong1@2.7, strong2@3.3, strong3@4.1, strong4@5.4", sfx="ding@2:-12, pen_scratch@3.2:-9, ding@4:-12, ding@5.6:-9", mood="hope"),
  dict(shot="dorm@1, sign@3", face={"dev": "relief, happy@3"}, mood="hope", sfx="sparkle@3:-12"),
  dict(shot="weak@2, strong@3, two@3.6", face={"dev": "knowing"}, hands={"dev": "one"}, sfx="stamp@2.4:-6, ding@3.3:-8", mood="hope"),
  dict(shot="two@1, end@3", face={"dev": "confident"}, hands={"dev": "point"}, cue="app1@2.5, end@3.7", sfx="ding@3.6:-9")],
 caption="""Shaam ke 7 baje. SSB wale sheher ke station par utre. Jeb mein haath daala... wallet gayab. ⏱️

30 second. Tum kya karte? Apna answer likho 👇 (saath mein SRT likho, practice link DM mein)

✅ Achha SRT answer = problem nahi, SOLUTION.

Rukne ki jagah pehle se pata ho toh aadhi tension khatam: @ssbstay.in, SSB candidates ke liye bahut affordable dormitory, Jalandhar, Prayagraj aur Bhopal mein.""")
C["ssbstay-02-wallet"]["shots"]["weak2"] = C["ssbstay-02-wallet"]["shots"]["weak"]

# ================= 3. Ek dormitory, 8 ladke =================
e, ec = end("man")
EIGHT = {"kab": who(-0.78, 3.05, 40, "confident", "both", sit=1, y=SEAT), "man": who(-0.8, -0.45, 38, "calm", "read", hold="copy", sit=1, y=SEAT), "b1": who(0.8, 1.3, -38, "nervous", "clasp", sit=1, y=SEAT), "b2": who(0.8, 3.05, -40, "calm", "clasp", sit=1, y=SEAT), "b3": who(-0.8, 1.3, 40, "calm", "lap", sit=1, y=SEAT), "b4": who(0.8, -0.45, -38, "calm", "idle", sit=1, y=SEAT), "harp": who(-0.8, -2.2, 38, "happy", "tea", hold="cup", sit=1, y=SEAT), "nikC": who(0.8, -2.2, -38, "calm", "lap", sit=1, y=SEAT)}
GR = lambda kf, kh, mf, mh, **k: stage("ground", {"kabF": who(-0.5, -0.1, 14, kf, kh, bib=1), "manF": who(0.42, -0.05, -10, mf, mh, bib=1), "f1": who(-1.05, -0.95, 22, "doubt", "folded", bib=1), "f2": who(0.0, -1.0, 0, "unimpressed", "hips", bib=1), "f3": who(0.98, -0.95, -20, "calm", "idle", bib=1), "gto": who(1.45, -1.7, -20, "stern", "write", hold=["file", 0, 0])}, rig(0, 0, 46), "day", sky="day", **k)
C["ssbstay-03-aath-ladke"] = dict(title="8 ladke, recommend sirf ek (SSB Stay)", key="PRO", cover=("EK RAAT PEHLE KI BAAT", "8 LADKE|1 RECOMMEND", "Aur wo nahi jis pe shart lagi thi", 1.2),
 story=dict(drill="AI INTERVIEW", srt="Group mein tumhara role kya tha?", typed="Sir, sabko saath liya", num="5"),
 stages={**e, "room": DORM(EIGHT, 0, 1.6), "kab": DORM({**EIGHT, "kab": who(-0.55, 2.6, 24, "confident", "order"), "b1": {**EIGHT["b1"], "f": "nervous"}, "b2": {**EIGHT["b2"], "f": "unimpressed", "h": "folded"}}, -0.3, 2.4, cut=1), "man": DORM({"man": who(-0.8, -0.42, 34, "calm", "read", hold="copy", sit=1, y=SEAT), "b1": EIGHT["b1"], "harp": EIGHT["harp"], "nikC": EIGHT["nikC"]}, -0.5, -0.3, cut=1),
   "help": DORM({"b1": who(0.78, 1.3, -30, "doubtself", "clasp", sit=1, y=SEAT), "man": who(0.06, 1.42, 34, "warm", "shoulderL", from_=[-0.5, 0.1], walk=30)}, 0.35, 1.35, "dim", cut=1), "g1": GR("angry", "order", "calm", "idle"), "g2": GR("startled", "idle", "warm", "open", cut=1), "g3": stage("ground", {"manF": who(0.0, -0.1, 0, "happy", "one", bib=1), "kabF": who(-0.62, -0.25, 24, "warm", "clap", bib=1), "f1": who(-0.95, -0.95, 20, "happy", "thumb", bib=1), "f2": who(0.35, -1.0, -8, "happy", "clap", bib=1), "f3": who(0.72, -0.3, -24, "laugh", "fists", bib=1), "gto": who(1.3, -1.8, -20, "knowing", "write", hold=["file", 0, 0])}, rig(0, 0, 46), "day", sky="day", cut=1),
   "conf": stage("conf", {"manF": who(-0.18, 0.1, 4, "startled", "idle", bib=1), "kabF": who(-0.78, -0.25, 12, "nervous", "clasp", bib=1), "f2": who(0.45, -0.3, -6, "nervous", "clasp", bib=1), "f1": who(-1.2, -0.95, 14, "nervous", "clasp", bib=1), "f3": who(0.15, -1.0, 0, "nervous", "clasp", bib=1)}, rig(0, 0, 42), "in", props={"num": "5"})},
 shots={**ec, "room": ["room", [[0.05, 2.35, 5.2], [0, 1.0, 0.2], 60], [[0.0, 2.0, 4.6], [0, 1.1, -0.6], 58]], "kab1": ["room", *cam(-0.7, 3.0, 1.35, 16, 4, y=1.02)], "sign": ["room", *SIGN], "kab2": ["kab", *cam(-0.45, 2.5, 1.7, 4, 3, y=1.2)], "man": ["man", *cam(-0.72, -0.4, 1.4, 16, 5, y=0.98)], "help": ["help", *cam(0.4, 1.38, 2.3, -4, 4, y=1.12)], "g1": ["g1", *cam(0, -0.4, 2.9, 0, 5, y=1.25)], "g1k": ["g1", *cam(-0.5, -0.1, "close", 6, 1, y=1.3)], "g1o": ["g1", *cam(-0.35, -0.8, 1.5, 4, 3, y=1.3)], "g2": ["g2", *cam(0.0, -0.1, 2.3, -4, 2, y=1.22)], "g3": ["g3", *cam(0, -0.4, 2.4, 2, 4, y=1.22)], "conf": ["conf", *cam(0.05, -0.2, 2.9, 0, 3, y=1.38)], "confm": ["conf", *cam(-0.18, 0.1, "close", 4, 1, y=1.32)], "last": ["help", *cam(0.42, 1.38, 2.5, 6, 8, y=1.1)]},
 lines=[dict(shot="room", face={"kab": "confident, laugh@3"}, sfx="low_boom@2:-5", over=[dict(kind="ring", **{"from": 9, "to": 9})][:0], mood="tense"),
  dict(shot="sign@1, room@4", mood="hope", sfx="sparkle@2:-13"),
  dict(shot="kab1@1, kab2@2", face={"kab": "confident, knowing@2"}, over=[dict(kind="tag", t="BED 1", y=1080, **{"from": 1, "to": 3})], sfx="thunk@1:-9", mood="calm"),
  dict(shot="kab2", face={"kab": "heroic"}, hands={"kab": "order"}, gaze={"kab": "lens"}, mood="calm"),
  dict(shot="man@1, help@3", face={"man": "calm, warm@4", "b1": "doubtself"}, over=[dict(kind="tag", t="BED 5", y=1080, **{"from": 1, "to": 2.8})], sfx="thunk@1:-9, heartbeat@3.3:-10", mood="hope"),
  dict(shot="help", face={"man": "warm", "b1": "doubtself, relief@2.2"}, mood="hope"),
  dict(shot="g1@1, g1k@2, g1o@3, g2@4", face={"kabF": "angry, rage@2.3, startled@4", "manF": "calm, warm@4"}, sfx="birds@1:-22", mood="tense"),
  dict(shot="g2", face={"manF": "warm, happy@2", "kabF": "doubt, relief@2"}, hands={"manF": "open"}, mood="hope"),
  dict(shot="g3@1, conf@2, confm@4", face={"manF": "happy, startled@2, moved@4.3"}, sfx="heartbeat@2:-7, heartbeat@2.6:-7, heartbeat@3.4:-6, low_boom@4:-3, sparkle@4.2:-9", mood="hope"),
  dict(shot="last@1, man@2, help@3", face={"man": "warm"}, mood="hope"),
  dict(shot="end", cue="app1@1, end@2")],
 caption="""Us raat dormitory mein 8 ladke the. Recommend sirf ek hua. 👀

Officer wali quality gate ke andar jaakar ON nahi hoti. Wo tab bhi dikhti hai jab koi dekh nahi raha hota.

Tum Bed 1 ho ya Bed 5? Sach bolna 👇

SSB se pehle ruko: @ssbstay.in, SSB candidates ke liye bahut affordable dormitory, Jalandhar, Prayagraj aur Bhopal mein.

Taiyari ke liye comment karo PRO 📩 (Kahani aur characters kaalpanik hain)""")

# ================= 4. Bag check =================
e, ec = end("arj"); BAGC = [[[0.12, 3.6, 2.4], [0.03, 0.0, 0.12], 45], [[0.05, 3.5, 2.25], [0.04, 0.0, 0.14], 45]]
BZ = lambda x, z, d=1.2: [[[x + 0.05, d, z + 0.86], [x, 0.05, z + 0.02], 45], [[x, d - 0.1, z + 0.76], [x, 0.05, z + 0.02], 45]]
C["ssbstay-04-bag-check"] = dict(title="SSB bag check list (SSB Stay)", key="PRO", cover=("SAVE KAR LO", "SSB BAG|7 CHEEZEIN", "Ek bhi chhooti toh problem", 9),
 story=dict(drill="AI INTERVIEW", srt="Apne baare mein batao", typed="Sir, mera naam Arjun...", papers={"cl": {"title": "CALL LETTER", "lines": ["Reporting date", "Documents ki list", "Photos kitni", "Kya saath laana hai"], "stamp": "2 BAAR PADHO", "good": 1, "stampY": 0.86, "nopen": 1}}),
 stages={**e, "gate": stage("gate", {"arj": who(0.1, 0.9, 0, "confident", "carry", hold="case", pack="#2f6fc0", g="lens"), "f1": who(-0.75, -0.6, 14, "calm", "read", hold="file"), "f2": who(0.85, -0.7, -16, "calm", "read", hold="file"), "offr": who(-1.35, -1.5, 25, "stern", "write", hold=["file", 0, 0])}, rig(0, 0.8, 44), "dawn", sky="dawn", props={"open": 1, "report": 1}), "bag": stage("bag", {}, {"key": [0.6, 3.4, 1.6, 0, 0, 0.1, 27], "r1": [-2.2, 2.4, -1.0, 0, 0, 0, 10, "#ffd08a"], "r2": [2.2, 2.4, -1.0, 0, 0, 0, 10, "#bcd8ff"], "fill": [0, 2.4, 1.4, 1.6]}, "in"), "dorm": DORM({"arj": who(-0.78, 1.32, 30, "resolve", "read", hold="roll", sit=1, y=SEAT), "b2": who(0.85, -0.42, -40, "calm", "tea", hold="cup", sit=1, y=SEAT), "b3": who(-0.85, -2.2, 40, "calm", "lap", sit=1, y=SEAT)}, 0, 1.2), "cl": stage("desk", {}, rig(0, 0, 40), "in", paper="cl")},
 shots={**ec, "gate": ["gate", *cam(0.05, 0.5, 3.6, 5, 1, y=1.55, push=0.13)], "face": ["gate", *cam(0.1, 0.9, "close", -5, 1, y=1.32, push=0.14)], "bag": ["bag", *BAGC], "b12": ["bag", *BZ(-0.27, -0.28, 1.75)], "b3": ["bag", *BZ(0.56, -0.36, 1.2)], "b4": ["bag", *BZ(-0.54, 0.4, 1.25)], "b5": ["bag", *BZ(0.08, 0.42, 1.1)], "b6": ["bag", *BZ(0.6, 0.2, 1.1)], "b7": ["bag", *BZ(0.62, 0.6, 1.3)], "dorm": ["dorm", *cam(-0.5, 1.25, 2.4, -4, 6, y=1.1)], "sign": ["dorm", *SIGN], "cl": ["cl", *cam(0, 0, 2.25, 0, 64, y=0.02, drift=1)]},
 capY={"bag": 1500, "b12": 1450, "b3": 1450, "b4": 1450, "b5": 1450, "b6": 1450, "b7": 1450},
 lines=[dict(shot="gate@1, face@2", face={"arj": "confident, startled@2, panic@3"}, sfx="birds@1:-20, low_boom@3:-4", mood="tense"),
  dict(shot="bag", sfx="ding@1.5:-9", mood="calm"),
  dict(shot="b12@1", cue="i1@2, i2@4", sfx="thunk@2.4:-5, thunk@4.3:-5", mood="calm"),
  dict(shot="b3@1, b4@4", cue="i3@2, i4@5", sfx="thunk@2.4:-5, thunk@5.3:-5", mood="calm"),
  dict(shot="b5@1, b6@3", cue="i5@2, i6@4", sfx="thunk@2.4:-5, thunk@4.4:-5", mood="calm"),
  dict(shot="b7@1, bag@2.75", cue="i7@2", sfx="thunk@2.3:-5, sparkle@3:-10", mood="hope"),
  dict(shot="bag@1, dorm@2, sign@3.4", face={"arj": "resolve, confident@3"}, mood="hope", sfx="sparkle@3.5:-13"),
  dict(shot="cl", cue="cl1@1, cl2@1.6, cl3@2, cl4@2.5, clS@3", sfx="paper_flutter@1:-8, stamp@3:-4", mood="calm"),
  dict(shot="bag@1, end@2", cue="app1@2, end@3", sfx="ding@1.5:-9")],
 caption="""SSB bag check: 7 cheezein 📌 Save kar lo, aur us dost ko bhejo jiska SSB aane wala hai.

1️⃣ Call letter, print nikaalkar
2️⃣ Saare original certificates + photocopy
3️⃣ Passport size photos, thodi zyada
4️⃣ Formal kapde + polish kiye joote
5️⃣ GTO: sports kit + sports shoes
6️⃣ PIQ ki details ek kaagaz par
7️⃣ 2 pen, ek taala, roz ki dawai

⚠️ Final list hamesha tumhare call letter wali hai.

SSB se ek raat pehle ruko: @ssbstay.in, SSB candidates ke liye bahut affordable dormitory, Jalandhar, Prayagraj aur Bhopal mein.

Dimaag ki taiyari? Comment karo PRO 📩""")

# ================= 5. Papa ne mana kar diya =================
e, ec = end("arv"); HOME = lambda w, x=0, z=0, light="in", sky="night", **k: stage("home", w, rig(x, z, 34), light, sky=sky, **k)
C["ssbstay-05-papa-ne-mana"] = dict(title="Papa ne mana kar diya (SSB Stay)", key="PRO", cover=("PAPA NE CALL LETTER RAKH DIYA", "NAHI JAANA|SSB!", "Phir almari se jo nikla...", 1.6),
 story=dict(drill="AI INTERVIEW", srt="Papa ne kaise support kiya?", typed="Sir, unhone kaha: tu ja", papers={"his": {"title": "HISAAB", "lines": ["Train: sleeper class", "Khaana: ghar ka dabba", "Rukna: SSB Stay", "Affordable dormitory"], "head": "#1f49c0", "px": 100}, "old": {"title": "CALL LETTER", "old": 1, "head": "#7a4a1c", "ink": "#4a2a10", "lines": ["SSB INTERVIEW", "Saal: 2001", "Naam: Suresh Kumar", "Reporting: 8:00 AM"], "nopen": 1, "px": 104}}),
 stages={**e, "no": HOME({"papa5": who(-0.36, -0.15, 14, "angry", "read", hold="letter"), "arv": who(0.55, -0.35, -26, "sad", "clasp")}, 0, 0), "table": HOME({"papa5": who(-0.36, -0.15, 14, "stern", "folded"), "arv": who(0.55, -0.35, -26, "sad", "idle")}, 0, 0, cut=1, props={"letter": 1}), "write": HOME({"arv": who(0.0, 0.1, 0, "resolve", "scribble", sit=1, g="down")}, 0, 0.1, "dim", props={"hisab": 1}), "his": stage("desk", {}, rig(0, 0, 40), "in", paper="his"),
   "dorm": DORM({"arv": who(-0.78, 1.32, 34, "happy", "thumb", sit=1, y=SEAT, pack=0), "b2": who(0.85, -0.42, -40, "happy", "wave", sit=1, y=SEAT), "harp": who(-0.85, -2.2, 40, "happy", "tea", hold="cup", sit=1, y=SEAT), "b3": who(0.85, 1.3, -40, "calm", "read", hold="copy", sit=1, y=SEAT)}, 0, 1.2), "tea": HOME({"papa5": who(0.0, 0.05, 0, "calm", "read", hold="list", sit=1, g="down")}, 0, 0, "dawn", "dawn", props={"tea": 1, "hisab": 0}), "alm": HOME({"papa5": who(0.75, -0.75, 150, "sad", "give")}, 0.9, -0.9, "dawn", "dawn", props={"alm": [0, 1, "alm", 26], "tea": 1}),
   "env": HOME({"papa5": who(0.1, -0.1, 0, "moved", "read", hold="old", g="down")}, 0.1, 0, "dawn", "dawn", props={"tea": 1}), "old": stage("desk", {}, rig(0, 0, 38), "in", paper="old"), "two": HOME({"papa5": who(-0.32, -0.1, 22, "tears", "read", hold="old"), "arv": who(0.46, -0.15, -30, "startled", "idle")}, 0, 0, "dawn", "dawn", cut=1, props={"tea": 1}), "go": HOME({"papa5": who(-0.3, -0.1, 26, "moved", "shoulderL"), "arv": who(0.34, -0.12, -24, "tears", "heart", pack="#e0602c")}, 0, 0, "dawn", "dawn", cut=1), "out": stage("gate", {"arv": who(0.12, 0.4, 0, "resolve", "carry", hold="case", pack="#e0602c", from_=[0.5, 2.6], walk=60)}, rig(0.1, 0.5, 44), "dawn", sky="dawn", props={"open": 1, "report": 1})},
 shots={**ec, "no": ["no", *cam(-0.2, -0.15, 1.6, 4, 2, y=1.25)], "noc": ["no", *cam(-0.36, -0.15, 1.05, 10, 0, y=1.42)], "arvc": ["table", *cam(0.55, -0.35, "close", -18, 1, y=1.32)], "table": ["table", *cam(0.08, 0.2, 2.5, 2, 13, y=1.08)], "write": ["write", *cam(0, 0.2, 1.75, -6, 12, y=1.0)], "his": ["his", *cam(0, 0, 2.25, 0, 64, y=0.02, drift=1)], "dorm": ["dorm", *cam(-0.42, 1.2, 2.55, -6, 6, y=1.15)], "sign": ["dorm", *SIGN], "tea": ["tea", *cam(0.0, 0.1, 1.7, 4, 9, y=1.02)], "alm": ["alm", *cam(1.05, -0.9, 2.6, -10, 4, y=1.22)], "env": ["env", *cam(0.1, -0.1, 1.35, -4, 3, y=1.22)], "old": ["old", *cam(0, 0, 2.25, 0, 64, y=0.02, drift=1, push=0.13)], "papac": ["two", *cam(-0.32, -0.1, 1.05, 10, 0, y=1.42, push=0.12)], "two": ["two", *cam(0.07, -0.12, 2.2, 0, 2, y=1.25)], "go": ["go", *cam(0.02, -0.1, 2.1, 0, 2, y=1.25, push=0.12)], "out": ["out", *cam(0.1, 0.2, 3.3, 4, 1, y=1.5)], "outc": ["out", *cam(0.12, 0.4, "mid", -6, 1)]},
 capY={"papac": 1520},
 lines=[dict(shot="no@1, noc@3", face={"papa5": "doubt, unimpressed@2, angry@3", "arv": "nervous, sad@3"}, hands={"papa5": "read, wag@3"}, gaze={"papa5": "no, lens@3"}, sfx="low_boom@3:-3", mood="tense"),
  dict(shot="table@1, arvc@2, write@3", face={"arv": "sad, resolve@2.5"}, sfx="paper_slap@1.5:-6, pen_scratch@3.2:-9, pen_scratch@3.7:-9", mood="sad"),
  dict(shot="his@1, sign@4, dorm@5.5", cue="his1@1, his2@2, his3@3.6, his4@4", sfx="pen_scratch@1.2:-9, pen_scratch@2.2:-9, sparkle@4.3:-13", mood="hope"),
  dict(shot="tea@1, alm@3", face={"papa5": "calm, startled@2, sad@2.5"}, cue="alm@3.35", sfx="birds@1:-22, thunk@3.3:-14", mood="sad"),
  dict(shot="env@1, old@2, papac@4", face={"papa5": "sad, tears@3"}, cue="old1@2, old2@2.7, old3@3.3, old4@3.8", sfx="paper_flutter@1.3:-8, low_boom@4:-4", mood="sad"),
  dict(shot="papac@1, two@2.4", face={"papa5": "tears", "arv": "startled, tears@2.4"}, gaze={"papa5": "down, lens@2"}, mood="sad"),
  dict(shot="go", face={"papa5": "moved, warm@2", "arv": "tears, moved@3"}, sfx="heartbeat@1:-10, sparkle@3:-11", mood="hope"),
  dict(shot="out@1, outc@3", face={"arv": "resolve, confident@3"}, sfx="birds@1:-20", mood="hope"),
  dict(shot="go2@1, end@2", face={"papa5": "warm", "arv": "happy"}, cue="app1@2, end@3", mood="hope")],
 caption="""Papa ne call letter mez par rakh diya: "Nahi jaana SSB." Phir almari se ek purana lifafa nikla... 💔

Kabhi kabhi papa mana nahi karte. Wo bas darte hain.

Kharche ka hisaab aise banao: train sleeper, ghar ka dabba, aur rukne ke liye @ssbstay.in, SSB candidates ke liye bahut affordable dormitory, Jalandhar, Prayagraj aur Bhopal mein.

Ye reel apne papa ko bhejo ❤️ Taiyari ke liye comment karo PRO 📩

(Kahani aur characters kaalpanik hain)""")
C["ssbstay-05-papa-ne-mana"]["shots"]["go2"] = C["ssbstay-05-papa-ne-mana"]["shots"]["go"]

# ================= 6. PPDT =================
e, ec = end("arj"); PIC = {"arj": who(0.38, 0.35, -28, "calm", "carry", hold="case", pack="#8a8a8a"), "dada": who(-0.42, 0.2, 28, "calm", "clasp")}
G6 = lambda a, d, **k: stage("gate", {"arj": a, "dada": d}, rig(0, 0.3, 42), "night", sky="night", props={"open": 0, "bus": 1, **k.pop("props", {})}, **k)
C["ssbstay-06-ppdt"] = dict(title="Ye picture dekho: live PPDT (SSB Stay)", key="PPDT", cover=("LIVE PPDT TEST", "KYA DIKHA|TUMHE?", "Sirf 30 second", 1.0),
 story=dict(drill="PPDT DRILL", drill2="PPDT DRILL", srt="Picture dekho. Story likho. Hero kaun hai?", typed="Arjun ne madad ki..."),
 stages={**e, "pic": stage("gate", PIC, rig(0, 0.3, 40), "night", sky="night", grey=1, blur=15, props={"open": 0, "bus": 1}), "picq": stage("gate", PIC, rig(0, 0.3, 40), "night", sky="night", grey=1, blur=9, cut=1, props={"open": 0, "bus": 1}), "s1": G6(who(0.4, 0.35, -26, "doubtself", "head", pack="#2f6fc0"), who(-0.42, 0.2, 28, "warm", "open")), "s1b": G6(who(0.4, 0.35, -26, "happy", "clap", pack="#2f6fc0"), who(-0.42, 0.2, 10, "heroic", "power"), cut=1),
   "s2": G6(who(0.45, 0.4, -10, "resolve", "carry", hold="case", pack="#2f6fc0", from_=[1.5, 2.2], walk=40), who(-0.42, 0.1, 10, "sad", "clasp")), "s2b": G6(who(0.35, 0.35, -26, "resolve", "phone", hold="phone", pack="#2f6fc0"), who(-0.42, 0.2, 28, "relief", "clasp"), cut=1), "s2c": G6(who(0.45, 0.5, -34, "happy", "wave", pack="#2f6fc0"), who(-0.5, 0.35, 0, "happy", "wave"), cut=1, props={"auto": -1.75, "bus": 1}),
   "prep": DORM({"arj": who(-0.78, 1.32, 30, "resolve", "scribble", holdL=["copy", 0.02, 0.02], sit=1, y=SEAT, g="down"), "b2": who(0.85, -0.42, -40, "calm", "read", hold="copy", sit=1, y=SEAT), "b3": who(-0.85, -2.2, 40, "calm", "lap", sit=1, y=SEAT)}, 0, 1.2), "lost": stage("stay", {"b4": who(0.1, 1.3, 10, "tired", "carry", hold="case", pack="#7a4fb8", from_=[-1.6, 1.7], walk=60)}, rig(0, 1.2, 40), "night", sky="night"), "in": DORM({"arj": who(-0.78, 1.32, 34, "happy", "tea", hold="cup", sit=1, y=SEAT), "b2": who(0.85, -0.42, -40, "happy", "wave", sit=1, y=SEAT), "harp": who(0.85, 1.3, -40, "laugh", "tea", hold="cup", sit=1, y=SEAT), "b3": who(-0.85, -2.2, 40, "happy", "lap", sit=1, y=SEAT)}, 0, 1.2)},
 shots={**ec, "pic": ["pic", *cam(0, 0.0, 3.1, 0, 2, y=1.45, push=0.03, drift=0.6)], "picq": ["picq", *cam(0, 0.1, 2.6, 0, 2, y=1.35, push=0.06, drift=1)], "s1": ["s1", *cam(0, 0.25, 2.35, 4, 2, y=1.2)], "s1b": ["s1b", *cam(0, 0.25, 2.3, -6, 2, y=1.2)], "s1u": ["s1b", *cam(-0.42, 0.2, "close", 6, -2, y=1.28)], "s2": ["s2", *cam(0.05, 0.3, 2.5, 4, 3, y=1.25)], "s2b": ["s2b", *cam(0, 0.28, 2.3, -4, 2, y=1.2)], "s2c": ["s2c", *cam(-0.12, 0.8, 3.0, 2, 4, y=1.2)], "prep": ["prep", *cam(-0.55, 1.28, 1.85, 4, 7, y=1.0)], "lost": ["lost", *cam(0.05, 1.0, 3.6, 6, 2, y=1.55)], "in": ["in", *cam(0, 1.2, 3.7, 0, 8, y=1.25)], "sign": ["in", *SIGN], "last1": ["s1", *cam(0, 0.25, 2.35, 6, 2, y=1.2)], "last2": ["s2b", *cam(0, 0.28, 2.3, -4, 2, y=1.2)]},
 capY={"pic": 1560, "picq": 1500},
 lines=[dict(shot="pic", over=[dict(kind="ring", **{"from": 1.6, "to": "4+2.3"}, n=30, y=440, long=1)], sfx=", ".join(f"clock_{'tick' if i % 2 == 0 else 'tock'}@4+{.05 + i * .3:.2f}:-7" for i in range(8)), mood="tense"),
  dict(shot="picq", sfx="ding@1:-6, low_boom@1:-6", mood="tense"),
  dict(shot="s1@1, s1b@4", face={"dada": "warm, heroic@4", "arj": "doubtself, happy@4"}, over=[dict(kind="chip", t="STORY 1", y=350, **{"from": 1, "to": 5})], mood="calm"),
  dict(shot="s1u", face={"dada": "heroic"}, over=[dict(kind="stamp", t="HERO?", y=420, **{"from": 2, "to": 3}, long=0)], sfx="thunk@1:-10, stamp@2:-4", mood="shock"),
  dict(shot="picq@1, s2@2, s2b@4, s2c@5, prep@6", face={"dada": "sad, relief@4, happy@5"}, over=[dict(kind="chip", t="STORY 2", y=350, line="#34d399", **{"from": 1.5, "to": 6})], sfx="ding@4:-11, ding@5:-11, pen_scratch@6.4:-9", mood="hope"),
  dict(shot="lost@1, sign@5, in@6.6", face={"b4": "tired"}, sfx="sparkle@5:-12", mood="hope"),
  dict(shot="picq@1, last1@3, last2@4", face={"arj": "doubtself, resolve@4", "dada": "warm, relief@4"}, over=[dict(kind="stamp", t="MADAD MILI", c="#e0243a", y=420, px=84, **{"from": 3, "to": 4}), dict(kind="stamp", t="MADAD KI", c="#0f9d6a", y=420, px=96, **{"from": 4.2, "to": 5}, long=1)], sfx="stamp@3:-6, stamp@4.2:-4, sparkle@4.3:-10", mood="hope"),
  dict(shot="picq@1, end@3", cue="app1@2.5, app2@2.6, end@3.6", sfx="ding@3.5:-9")],
 caption="""Tumne kya dekha? Ek line mein likho 👇 (saath mein PPDT likho, practice link DM mein)

PPDT ka sabse common mistake: hero koi aur ban jaata hai. Tumhari story mein problem TUMHARA hero solve karta hai.

SSB se ek raat pehle rukne ki jagah mat dhoondna: @ssbstay.in, SSB candidates ke liye bahut affordable dormitory, Jalandhar, Prayagraj aur Bhopal mein.""")

# ================= 7. Kal raat kahan ruke the =================
e, ec = end("nik"); CH = {"nikC": who(-0.72, 1.4, 36, "laugh", "tea", hold="cup", sit=1, y=SEAT), "harp": who(0.05, 0.75, 0, "happy", "give", hold="cup"), "b3": who(0.78, 1.35, -38, "happy", "lap", sit=1, y=SEAT), "b2": who(0.8, -0.42, -38, "laugh", "tea", hold="cup", sit=1, y=SEAT), "b1": who(-0.8, -0.42, 38, "happy", "clap", sit=1, y=SEAT)}
of7 = office("io2", "sam"); of7["nk"] = stage("office", {"nik": who(0, 1.78, 180, "confident", "lap", sit=1)}, rig(0, 1.8, 34, back=1), "in", cut=1); of7["io9"] = stage("office", {"io2": who(0, -0.55, 0, "knowing", "desk", sit=1), "nik": who(0, 1.78, 180, "confident", "lap", sit=1)}, rig(0, -0.4, 34), "in", cut=1)
C["ssbstay-07-kal-raat"] = dict(title="IO: Kal raat kahan ruke the? (SSB Stay)", key="PRO", cover=("IO KA SABSE AASAAN SAWAAL", "KAL RAAT|KAHAN RUKE?", "Aur candidate phans gaya", 0.9),
 story=dict(drill="AI INTERVIEW", srt="Kal raat kahan ruke the?", typed="Sir, SSB Stay mein", piqLines=["Naam: Sameer", "Shehar: Kanpur", "Hobby: Reading", "Attempt: 1st"]),
 stages={**of7, **e, "ear": DORM({"samC": who(-0.78, 1.32, 26, "calm", "read", hold="copy", sit=1, y=SEAT, g="down"), "harp": who(0.8, 1.3, -30, "laugh", "tea", hold="cup", sit=1, y=SEAT), "nikC": who(0.8, -0.42, -34, "laugh", "both", sit=1, y=SEAT), "b2": who(-0.8, -0.45, 36, "happy", "clap", sit=1, y=SEAT)}, 0, 1.2), "chai": DORM(CH, 0, 1.0), "plat": stage("ground", {"manF": who(0, -0.1, 0, "happy", "folded"), "f1": who(-0.7, -0.3, 10, "happy", "fists"), "f2": who(0.7, -0.3, -10, "laugh", "thumb"), "f3": who(-0.4, -1.0, 6, "confident", "folded"), "gto": who(0.45, -1.05, -6, "confident", "hips")}, rig(0, 0, 46), "day", sky="day")},
 shots={**OFF, **ec, "nk": ["nk", *cam(0, 1.78, "close", 186, 3, y=1.08)], "nkm": ["nk", *cam(0, 1.78, 1.6, 174, 4, y=1.05)], "io9": ["io9", *cam(0, -0.5, "close", 6, 5, y=1.1)], "ear": ["ear", *cam(-0.7, 1.3, 1.5, 10, 5, y=1.0)], "earw": ["ear", *cam(0, 1.2, 3.6, 0, 8, y=1.25)], "sign": ["ear", *SIGN], "chai": ["chai", *cam(-0.72, -0.4, 1.7, 10, 5, y=1.0)], "chaih": ["chai", *cam(0.05, 0.75, 1.5, -4, 3, y=1.25)], "chain": ["chai", *cam(-0.7, 1.35, 1.5, 14, 4, y=1.0)], "chai3": ["chai", *cam(0.72, 1.3, 1.6, -10, 4, y=1.02)], "plat": ["plat", *cam(0, -0.4, 3.0, 3, 3, y=1.3)]},
 lines=[dict(shot="io", face={"io2": "ask"}, hands={"io2": "desk, ask@1.4"}, gaze={"io2": "lens"}, sfx="low_boom@1:-9"),
  dict(shot="iom@1, hr@2", face={"io2": "knowing", "sam": "confident, nervous@2.5"}, gaze={"io2": "lens", "sam": "lens"}, hands={"io2": "chin", "sam": "lap"}, sfx="low_boom@2.3:-7", mood="tense"),
  dict(shot="hr@1, sign@1.5, hr@2.75", face={"sam": "confident"}, gaze={"sam": "lens"}, hands={"sam": "both"}, sfx="sparkle@1.6:-14", mood="calm"),
  dict(shot="io", face={"io2": "ask"}, hands={"io2": "scribble"}, gaze={"io2": "down, lens@1.5"}, mood="calm"),
  dict(shot="hr", face={"sam": "confident"}, gaze={"sam": "lens"}, hands={"sam": "one"}),
  dict(shot="io@1, iom@2", face={"io2": "knowing, doubt@2"}, hands={"io2": "desk, one@2"}, gaze={"io2": "lens"}, sfx="clock_tick@4+0.1:-7, clock_tock@4+0.45:-7, clock_tick@4+0.8:-6, heartbeat@4+1.0:-7", mood="tense"),
  dict(shot="hrc@1, ear@2", face={"sam": "panic, crushed@2"}, gaze={"sam": "away, down@2"}, hands={"sam": "clasp"}, mood="sad"),
  dict(shot="iom@1, io@3", face={"io2": "letdown, cold@3"}, hands={"io2": "folded"}, gaze={"io2": "lens"}, sfx="low_boom@3:-4", mood="tense"),
  dict(shot="ots@1, earw@3, plat@4", face={"io2": "stern"}, mood="hope"),
  dict(shot="nkm", face={"nik": "confident"}, mood="hope"),
  dict(shot="nk@1, chai3@1.3, chai@2, chaih@3", face={"nik": "happy", "harp": "happy, laugh@3"}, gaze={"nik": "lens"}, hands={"nik": "both"}, over=[dict(kind="tag", t="ROHIT", y=1080, **{"from": 1.3, "to": 1.98}), dict(kind="tag", t="IMRAN", y=1080, **{"from": 2, "to": 2.98}), dict(kind="tag", t="HARPREET", y=1080, **{"from": 3, "to": 4})], sfx="ding@1.3:-12, ding@2:-12, ding@3:-12", mood="happy"),
  dict(shot="io9@1, chai2@2", face={"io2": "warm, happy@1.5"}, gaze={"io2": "lens"}, hands={"io2": "thumb"}, mood="hope", sfx="sparkle@1:-10"),
  dict(shot="end", cue="app1@1, end@2")],
 caption="""IO ka sabse aasaan sawaal: "Kal raat kahan ruke the?" Aur candidate phans gaya. 😶

Sawaal rukne ki jagah ka tha hi nahi. IO dekh rahe the ki tum anjaan logon se ghulte milte ho ya nahi.

Apne hostel ya room ke 3 logon ke naam aur sheher likho. Bina soche 👇

SSB se ek raat pehle, naye doston ke saath: @ssbstay.in, SSB candidates ke liye bahut affordable dormitory, Jalandhar, Prayagraj aur Bhopal mein.

AI IO interview ke liye comment karo PRO 📩 (Kahani aur characters kaalpanik hain)""")
C["ssbstay-07-kal-raat"]["shots"]["chai2"] = ["chai", *cam(0, 1.0, 3.5, -3, 8, y=1.25)]

# ================= 8. Ek train, do ladke =================
e, ec = end("do"); SR = {"key": [0.2, 3.3, 3.4, 0, 1.0, -0.3, 30], "r1": [2.0, 3.0, 0.8, 0.8, 1.0, -0.4, 10, "#ffcf94"], "r2": [-2.0, 3.0, 0.8, -0.8, 1.0, -0.4, 24, "#9fb8ff"], "fill": [0, 2.0, 2.6, 2.4]}
HR = {"key": [0.7, 3.5, 4.6, 0, 1.1, 1.3, 46], "r1": [-2.4, 3.0, 0.2, -0.3, 1.2, 1.3, 26, "#ffcf94"], "r2": [2.4, 3.0, 0.2, 0.3, 1.2, 1.3, 26, "#bcd8ff"], "fill": [0, 2.2, 3.2, 2.6]}
HALL = lambda f, h, **k: {"set": "hall", "duel": True, "rig": HR, "who": {"ekF": who(-0.42, 1.12, 3, f, h, bib=1, sit=1), "doF": who(0.42, 1.12, -3, "resolve", "scribble", bib=1, sit=1, g="down")}, **k}
C["ssbstay-08-do-ladke"] = dict(title="Ek train, do ladke, ek raat (SSB Stay)", key="OIR", cover=("EK TRAIN, EK SSB", "EK RAAT NE|SAB BADLA", "Platform vs dormitory", 7.5),
 story=dict(boardHi="प्रयागराज जं.", board="PRAYAGRAJ JN", waitA="SSB DAY 1", waitB="SCREENING", drill="OIR TEST", drill2="PPDT DRILL", srt="2, 6, 12, 20, ?", typed="30"),
 stages={**e, "stn": stage("station", {"ek": who(-0.42, 1.0, 10, "confident", "carry", hold="case", pack="#7a1e10", from_=[-0.9, -1.0], walk=36), "do": who(0.42, 1.0, -10, "confident", "idle", pack="#143c5e", from_=[-0.3, -1.1], walk=36)}, rig(0, 1.0, 42), "dusk"), "say": stage("station", {"ek": who(-0.3, 1.0, 12, "knowing", "open", pack="#7a1e10", g="lens"), "do": who(0.5, 0.8, -28, "doubt", "folded", pack="#143c5e")}, rig(0, 1.0, 42), "dusk", cut=1), "stay": stage("stay", {"do": who(0.0, 0.7, 12, "happy", "wave", pack="#143c5e", from_=[-1.3, 1.6], walk=46)}, rig(0, 0.8, 42), "night", sky="night"),
   "n11": stage("split", {"ek": who(-0.72, -0.36, 6, "tired", "rub", sit=1, y=0.02), "do": who(0.42, -0.38, 0, "sleep", "idle", y=0.42, rz=-90)}, SR, "dim", sky="night", props={"clock": "11:00 PM", "pillow": 1, "cover": 1}), "m5": stage("split", {"ek": who(-0.72, 0.15, 6, "tired", "hips", pack="#7a1e10"), "do": who(0.72, 0.25, -6, "resolve", "read", hold="file")}, SR, "dawn", sky="dawn", props={"clock": "5:00 AM", "pillow": 1}),
   "oir": HALL("sleepy", "chin"), "ppdt": HALL("startled", "head", cut=1), "blank": HALL("doubtself", "head", cut=1), "lastn": stage("split", {"ek": who(-0.72, -0.36, 6, "sleepy", "clasp", sit=1, y=0.02), "do": who(0.72, 0.25, -6, "confident", "folded")}, SR, "in", sky="dawn", props={"clock": "SSB DAY 1", "pillow": 1})},
 shots={**ec, "stn": ["stn", [[0.25, 1.6, 4.6], [0.05, 1.68, -0.3], 58], [[0.05, 1.5, 3.7], [0.02, 1.5, 0.2], 56]], "two": ["say", *cam(0.08, 0.95, 2.4, 0, 2, y=1.2)], "say": ["say", *cam(-0.3, 1.0, "close", 6, 1, y=1.32)], "stay": ["stay", *cam(0, 0.4, 3.9, 5, 1, y=1.72)], "sign": ["stay", *STAYX], "n11": ["n11", *cam(0, -0.3, 3.6, 0, 3, y=1.72, push=0.05, drift=1)], "n11l": ["n11", *cam(-0.72, -0.36, 1.6, 4, 4, y=1.0)], "n11r": ["n11", *cam(1.35, -0.38, 1.9, -3, 14, y=0.85)], "m5": ["m5", *cam(0, 0.1, 3.6, 0, 3, y=1.72, push=0.05, drift=1)], "m5l": ["m5", *cam(-0.72, 0.15, 1.6, 4, 2, y=1.22)], "m5r": ["m5", *cam(0.74, 0.25, 1.6, -4, 2, y=1.22)], "oir": ["oir", [[0.1, 1.5, 4.25], [0, 1.5, 1.1], 52], [[0.02, 1.46, 3.85], [0, 1.52, 1.1], 52]], "oirl": ["oir", [[-0.28, 1.42, 2.95], [-0.36, 1.3, 1.1], 46], [[-0.3, 1.4, 2.65], [-0.35, 1.32, 1.1], 45]], "ppdt": ["ppdt", [[-0.2, 1.4, 3.3], [-0.2, 1.35, 1.1], 47], [[-0.25, 1.4, 3.0], [-0.24, 1.35, 1.1], 47]], "blank": ["blank", [[-0.28, 1.42, 2.8], [-0.36, 1.32, 1.1], 44], [[-0.3, 1.4, 2.5], [-0.36, 1.34, 1.1], 43]], "last": ["lastn", *cam(0, 0, 3.6, 0, 3, y=1.72, push=0.05, drift=1)], "lastr": ["lastn", *cam(0.72, 0.25, 1.6, -4, 2, y=1.22)], "bye": ["say", *cam(0.08, 0.95, 2.4, 3, 2, y=1.2)]},
 capY={"n11": 1500, "m5": 1500, "last": 1500, "oir": 1430},
 lines=[dict(shot="stn@1, two@3", face={"ek": "confident", "do": "confident"}, gaze={"ek": "lens", "do": "lens"}, sfx="train_horn@1:-14, low_boom@4:-5", over=[dict(kind="tag", t="PEHLA", x=250, y=1080, bg="#962818", **{"from": 3, "to": 4.95}), dict(kind="tag", t="DOOSRA", x=830, y=1080, bg="#1b4f7a", **{"from": 3.2, "to": 4.95})], mood="tense"),
  dict(shot="stn@1, say@3", face={"ek": "knowing"}, over=[dict(kind="chip", t="7:00 PM", y=360, **{"from": 1, "to": 3})], sfx="clock_tick@1:-8, clock_tock@1.5:-8", mood="calm"),
  dict(shot="say", face={"ek": "leer, laugh@2.6"}, hands={"ek": "open, hips@2"}, gaze={"ek": "lens"}, mood="calm"),
  dict(shot="stay@1, sign@2", face={"do": "happy"}, sfx="sparkle@2:-12", mood="hope"),
  dict(shot="n11@1, n11l@2, n11r@3", over=[dict(kind="chip", t="11:00 PM", y=360, **{"from": 2, "to": 4})], sfx="low_boom@1:-9", mood="calm"),
  dict(shot="m5@1, m5l@2, m5r@3", over=[dict(kind="chip", t="5:00 AM", y=360, **{"from": 2, "to": 4})], face={"ek": "tired", "do": "resolve, confident@3.5"}, sfx="birds@1:-18, ding@3:-12", mood="hope"),
  dict(shot="oir@1, oirl@2, ppdt@4, blank@7", face={"ekF": "tired, sleepy@2, sleep@2.6, startled@3, doubt@3.3, sleepy@3.8, startled@5, panic@6, doubtself@7"}, hands={"ekF": "chin, scribble@3, head@6"}, over=[dict(kind="chip", t="PPDT", y=360, **{"from": 4, "to": 5}), dict(kind="ring", n=30, x=860, y=900, **{"from": 5, "to": 6})], sfx="low_boom@6:-5, heartbeat@7:-8", mood="tense"),
  dict(shot="last", face={"ek": "sleepy", "do": "confident"}, mood="calm"),
  dict(shot="oirl@1, lastr@3", face={"ekF": "sad", "do": "resolve, confident@4"}, mood="hope", sfx="sparkle@4:-11"),
  dict(shot="bye@1, end@3", face={"ek": "nervous", "do": "knowing"}, cue="app1@2.6, end@3.6", sfx="ding@3.6:-9")],
 caption="""Ek hi train. Ek hi SSB. Ek raat ne sab badal diya. 🚆

Neend se koi recommend nahi hota. Par bina neend ke tum wo dikha hi nahi paoge jo tum ho.

Us dost ko tag karo jo bolta hai "platform pe so jaunga" 😅

SSB se pehle ruko: @ssbstay.in, SSB candidates ke liye bahut affordable dormitory, Jalandhar, Prayagraj aur Bhopal mein.

OIR ki practice ke liye comment karo OIR 📩 (Characters kaalpanik hain)""")

# ================= 9. Screened out =================
e, ec = end("rah"); ROW = lambda rf, rh, **k: {"rahF": who(-0.05, 0.25, 4, rf, rh, bib="18"), "f1": who(-0.72, -0.1, 12, "happy", "fists", bib=1), "f2": who(0.62, -0.1, -10, "happy", "clap", bib=1), "f3": who(-0.35, -0.85, 6, "relief", "clasp", bib=1), "manF": who(0.35, -0.85, -6, "nervous", "clasp", bib=1), **k}
C["ssbstay-09-screened-out"] = dict(title="Screened out: papa ne bas itna pucha (SSB Stay)", key="PPDT", cover=("PAPA... NAHI HUA", "SCREENED|OUT", "Phir papa ne jo pucha", 1.8),
 story=dict(drill="PPDT DRILL", srt="Picture dekho. Story likho. Hero kaun hai?", typed="Hero ne plan banaya...", papers={"p1": {"title": "MERI PPDT STORY", "lines": ["Picture mein 3 log the", "Hero: 24 saal, engineer", "Usne plan banaya...", "Jo bhool gaya, wo bhi"], "px": 96}, "p2": {"title": "KHUD SE SACH", "lines": [["Kitni baar bola?", "no"], ["Kisi ki baat suni?", "no"], ["Agli baar: pehle suno", "ok"]], "head": "#8a1f34", "px": 98}, "p3": {"title": "AGLI ENTRY", "lines": [["Date dekh li", "ok"], ["Form bhar diya", "ok"], ["Practice: roz", "ok"]], "head": "#0f766e", "stamp": "PHIR SE!", "good": 1, "px": 110}}),
 stages={**e, "row": stage("gate", ROW("nervous", "clasp", offr=who(1.35, -0.9, -24, "stern", "read", hold="roll")), rig(0, 0.1, 44), "day", sky="day", props={"open": 0.4}), "out": stage("gate", {"rah": who(0.05, 1.5, 0, "sad", "carry", hold="case", pack="#2c4772", from_=[0.0, -2.0], walk=75, g="down"), "f1": who(-0.9, -2.7, 0, "happy", "clap"), "offr": who(1.3, -1.5, -24, "stern", "folded")}, rig(0.05, 0.9, 40), "dusk", sky="dusk", props={"open": 1}), "bed": DORM({"rah": who(-0.76, 1.32, 24, "sad", "phone", hold="phone", sit=1, y=SEAT), "b2": who(0.85, -0.42, -40, "sad", "lap", sit=1, y=SEAT), "nikC": who(-0.85, -2.2, 40, "calm", "read", hold="copy", sit=1, y=SEAT)}, -0.4, 1.2, "in"), "papa": stage("home", {"papa9": who(0.0, -0.1, 0, "warm", "phone", hold="phone", g="lens")}, rig(0, -0.1, 34), "in", sky="night", props={"tea": 1}), "bedc": DORM({"rah": who(-0.76, 1.32, 24, "tears", "phone", hold="phone", sit=1, y=SEAT)}, -0.4, 1.2, "in", cut=1),
   "trn": {"set": "train", "rig": {"key": [0.3, 2.62, 6.0, 0.4, 1.2, 3.0, 26], "r1": [1.3, 1.9, 1.7, 0.4, 1.4, 3.2, 24, "#ffb46a"], "r2": [-0.3, 2.5, 0.6, 0.4, 1.2, 3.2, 20, "#ffd9a8"], "fill": [0.3, 2.2, 4.6, 2.2]}, "who": {"rah": who(0.55, 3.2, -8, "resolve", "scribble", holdL=["copy", -0.04, 0.03, 0, 1.15], sit=1, y=0.12, g="down")}}, "p1": stage("desk", {}, rig(0, 0, 40), "in", paper="p1"), "p2": stage("desk", {}, rig(0, 0, 40), "in", paper="p2"), "p3": stage("desk", {}, rig(0, 0, 40), "in", paper="p3"),
   "back": stage("gate", ROW("resolve", "fists", offr=who(1.35, -0.9, -24, "calm", "read", hold="roll")), rig(0, 0.1, 46), "dawn", sky="dawn", props={"open": 1})},
 shots={**ec, "row": ["row", *cam(0.05, -0.2, 2.7, 3, 3, y=1.35)], "rowc": ["row", *cam(-0.05, 0.25, "close", 5, 1, y=1.32, push=0.14)], "out": ["out", *cam(0.05, 0.6, 3.2, 3, 2, y=1.5, push=0.1)], "outc": ["out", *cam(0.05, 1.5, "mid", -8, 1)], "sign": ["bed", *SIGN], "bed": ["bed", *cam(-0.55, 1.3, 2.0, 4, 6, y=1.08)], "bedc": ["bedc", *cam(-0.76, 1.32, 1.1, 14, 3, y=1.14, push=0.12)], "papa": ["papa", *cam(0, -0.1, "close", 5, 1, y=1.32)], "trn": ["trn", [[0.2, 1.42, 5.0], [0.55, 1.16, 3.2], 46], [[0.28, 1.4, 4.75], [0.55, 1.18, 3.2], 45]], "p1": ["p1", *cam(0, 0, 2.25, 0, 64, y=0.02, drift=1)], "p2": ["p2", *cam(0, 0, 2.25, 0, 64, y=0.02, drift=1)], "p3": ["p3", *cam(0, 0, 2.25, 0, 64, y=0.02, drift=1)], "back": ["back", *cam(0.05, -0.2, 2.7, -3, 3, y=1.35)], "backc": ["back", *cam(-0.05, 0.25, "close", -5, 1, y=1.32, push=0.13)], "trn2": ["trn", [[0.35, 1.4, 4.7], [0.55, 1.2, 3.2], 42], [[0.4, 1.4, 4.5], [0.55, 1.22, 3.2], 41]]},
 lines=[dict(shot="row@1, rowc@3", face={"rahF": "nervous, startled@3, crushed@4"}, gaze={"rahF": "no, lens@3"}, sfx="heartbeat@2:-7, heartbeat@2.6:-7, heartbeat@3.4:-6, low_boom@4:-3", mood="tense"),
  dict(shot="out", sfx="step@1:-10, step@1.5:-10, step@2:-10, step@2.4:-10", mood="sad"),
  dict(shot="sign@1, bed@2.7", sfx="ding@3.6:-14", mood="sad"),
  dict(shot="bedc", face={"rah": "sad, tears@2"}, gaze={"rah": "down, lens@2"}, mood="sad"),
  dict(shot="papa", face={"papa9": "warm"}, mood="sad"),
  dict(shot="bedc@1, papa@2", face={"rah": "startled, tears@1.6", "papa9": "warm"}, mood="hope"),
  dict(shot="trn", mood="hope", face={"rah": "resolve"}, over=[]),
  dict(shot="p1", cue="p11@1.6, p12@2.2, p13@2.5, p14@2.8", sfx="pen_scratch@1.7:-9, pen_scratch@2.4:-9", mood="hope"),
  dict(shot="p2@1, trn2@3.95", face={"rah": "doubt"}, gaze={"rah": "lens"}, hands={"rah": "chin"}, cue="p21@3, p22@4, p23@4.6", sfx="pen_scratch@3:-9, pen_scratch@4:-9", mood="hope"),
  dict(shot="p3", cue="p31@1.5, p32@2, p33@2.4, p3S@2.8", sfx="pen_scratch@1.6:-9, stamp@2.8:-4", mood="hope"),
  dict(shot="back@1, backc@3", face={"rahF": "resolve, startled@4, moved@4.5"}, hands={"rahF": "clasp, fists@4"}, sfx="birds@1:-20, sparkle@4:-8, low_boom@4:-6", mood="happy"),
  dict(shot="trn2@1, back2@3", face={"rahF": "happy", "rah": "resolve, confident@2"}, gaze={"rah": "lens", "rahF": "lens"}, hands={"rah": "scribble"}, mood="hope"),
  dict(shot="papa@1, end@2", cue="app1@2, app2@2.2, end@3", mood="hope")],
 caption=""""Papa... nahi hua." Papa ne bas itna pucha: "Khaana khaya?" ❤️

Screen out hone ke baad ye 3 kaam karo:
1️⃣ Apni PPDT story waisi ki waisi likh lo
2️⃣ Khud se sach bolo: kitna bola, kitna suna?
3️⃣ Usi hafte agli entry ki date nikaalo

Us dost ko bhejo jo abhi screen out hua hai. Use abhi iski zaroorat hai.

SSB ke liye rukna ho: @ssbstay.in, SSB candidates ke liye bahut affordable dormitory, Jalandhar, Prayagraj aur Bhopal mein.

PPDT practice ke liye comment karo PPDT 📩 (Kahani aur characters kaalpanik hain)""")
C["ssbstay-09-screened-out"]["shots"]["back2"] = ["back", *cam(-0.05, 0.1, 1.9, 4, 2, y=1.25)]

# ================= 10. Chauthi baar =================
e, ec = end("vik"); LINE = lambda vf, vh, df, dh, **k: stage("conf", {"vikF": who(0.0, 0.1, 0, vf, vh, bib=1), "dstF": who(0.58, 0.0, -14, df, dh, bib=1), "f1": who(-0.6, 0.0, 10, "nervous", "clasp", bib=1), "f2": who(-0.3, -0.85, 6, "nervous", "clasp", bib=1), "f3": who(0.35, -0.85, -6, "nervous", "clasp", bib=1), **k.pop("w", {})}, rig(0, 0, 42), "in", **k)
of10 = office("io3", "vikF")
C["ssbstay-10-chauthi-baar"] = dict(title="Teen baar conference out, chauthi baar... (SSB Stay)", key="PRO", cover=("3 BAAR CONFERENCE OUT", "CHAUTHI|BAAR", "Is baar usne ek line likhi", 1.0),
 story=dict(drill="AI INTERVIEW", srt="Teen baar kyun nahi hua?", typed="Sir, main sunta kam tha", piqLines=["Naam: Vikram", "Umar: 24", "Pehle SSB: 3", "Attempt: 4th"], papers={"line": {"title": "MERI COPY", "lines": ["Jo hoon,", "wahi bolunga."], "px": 165, "head": "#39491f"}}),
 stages={**of10, **e, **{f"no{i}": stage("conf", {"vikF": who(0.0 + (i - 2) * 0.12, 0.2, [-8, 10, 0][i - 1], ["sad", "crushed", "tears"][i - 1], ["carry", "head", "idle"][i - 1], bib=0, **({"hold": "case"} if i == 1 else {}))}, rig(0, 0.1, 38), "in", grey=1, cut=1) for i in (1, 2, 3)}, "door": stage("conf", {"vikF": who(0.0, 0.3, 180, "resolve", "fists")}, rig(0, 0, 42), "in", props={"door": [0, 0.55, "door", 40]}, cut=1), "stay": stage("stay", {"vik": who(0.05, 0.9, 8, "confident", "carry", hold="case", pack="#2f3d1a", from_=[-1.5, 1.7], walk=50)}, rig(0, 0.9, 42), "night", sky="night"),
   "beds": DORM({"vik": who(-0.74, 1.32, 36, "calm", "lap", sit=1, y=SEAT), "dst": who(0.74, 1.32, -36, "ask", "open", sit=1, y=SEAT), "b2": who(0.85, -0.42, -40, "calm", "read", hold="copy", sit=1, y=SEAT), "nikC": who(-0.85, -2.2, 40, "calm", "lap", sit=1, y=SEAT)}, 0, 1.2, cut=1), "rat": stage("office", {"io3": who(0, -0.55, 0, "unimpressed", "folded", sit=1), "vikF": who(0, 1.78, 180, "panic", "both", sit=1)}, rig(0, 1.8, 34, back=1), "in", grey=1), "copy": stage("desk", {}, rig(0, 0, 40), "in", paper="line"),
   "line": LINE("nervous", "clasp", "nervous", "clasp"), "off": stage("conf", {"offr": who(0.1, -1.5, 0, "stern", "read", hold="roll", g="lens")}, rig(0.1, -1.4, 40), "in", cut=1, props={"num": "19"}), "hit": LINE("startled", "idle", "startled", "idle", cut=1), "joy": LINE("moved", "heart", "laugh", "clap", cut=1, props={"num": "19"})},
 shots={**OFF, **ec, "no1": ["no1", *cam(-0.05, 0.1, 2.4, 2, 2, y=1.35)], "no2": ["no2", *cam(0, 0.15, 1.8, -4, 2, y=1.28)], "no3": ["no3", *cam(0.05, 0.2, 1.3, 4, 1, y=1.34)], "door": ["door", *cam(0, -0.2, 3.1, 0, 3, y=1.5, push=0.12)], "stay": ["stay", *cam(0, 0.5, 3.9, 5, 1, y=1.72)], "sign": ["stay", *STAYX], "bed2": ["beds", *cam(0, 1.3, 3.2, 0, 7, y=1.2)], "bedd": ["beds", *cam(0.7, 1.32, 1.35, -16, 4, y=1.06)], "bedv": ["beds", *cam(-0.7, 1.32, 1.25, 16, 3, y=1.08, push=0.12)], "dsign": ["beds", *SIGN], "rat": ["rat", *cam(0, 1.78, "close", 186, 3, y=1.08)], "copy": ["copy", *cam(0, 0, 2.2, 0, 64, y=0.02, drift=1)], "line": ["line", *cam(0, -0.3, 2.6, 4, 3, y=1.3)], "linec": ["line", *cam(0, 0.1, "close", -5, 1, y=1.32, push=0.14)], "off": ["off", *cam(0.12, -1.5, 1.9, 2, 0, y=1.45)], "hitc": ["hit", *cam(0, 0.1, 1.0, 4, 1, y=1.42, push=0.13)], "hit2": ["hit", *cam(0.28, 0.05, 1.85, -2, 1, y=1.26)], "joy": ["joy", *cam(0.1, 0.0, 2.0, 2, 2, y=1.25)], "joyc": ["joy", *cam(0, 0.1, 1.15, 4, 1, y=1.36, push=0.13)]},
 lines=[dict(shot="no1@1, no2@1.34, no3@1.67, door@2", cue="door@3", over=[dict(kind="stamp", t=str(i), y=430, px=190, **{"from": a, "to": b}) for i, a, b in ((1, 1, 1.33), (2, 1.34, 1.66), (3, 1.67, 2))], sfx="stamp@1:-5, stamp@1.34:-4, stamp@1.67:-3, low_boom@2:-4, thunk@3.2:-14", mood="tense"),
  dict(shot="stay@1, sign@3, dsign@5", face={"vik": "confident"}, sfx="sparkle@3:-13", mood="hope"),
  dict(shot="bedd", face={"dst": "ask"}, hands={"dst": "open"}, mood="calm"),
  dict(shot="bed2@1, bedv@2", face={"vik": "calm, resolve@2, confident@3.5", "dst": "startled, warm@3"}, gaze={"vik": "no, lens@2"}, mood="hope"),
  dict(shot="rat", face={"vikF": "panic, nervous@2, doubtself@3"}, gaze={"vikF": "lens"}, sfx="low_boom@1:-10", mood="tense"),
  dict(shot="copy", cue="line1@2, line2@3", sfx="pen_scratch@2:-7, pen_scratch@3:-7", mood="hope"),
  dict(shot="io", face={"io3": "stern"}, hands={"io3": "desk"}, gaze={"io3": "lens"}, sfx="low_boom@1:-9", mood="tense"),
  dict(shot="hr@1, hrm@2, hrc@3", face={"vikF": "calm, sad@2, resolve@3"}, hands={"vikF": "lap, both@2, heart@3"}, gaze={"vikF": "lens"}, mood="hope"),
  dict(shot="line@1, linec@3", face={"vikF": "nervous, scared@3.4"}, gaze={"vikF": "no, lens@3"}, sfx="heartbeat@2:-7, heartbeat@2.5:-7, heartbeat@3:-6, heartbeat@3.4:-5, heartbeat@3.8:-4", mood="tense"),
  dict(shot="off", face={"offr": "stern"}, sfx="heartbeat@1.8:-6, low_boom@2:-2", mood="shock"),
  dict(shot="hitc@1, hit2@2", face={"vikF": "startled", "dstF": "startled, happy@2.4"}, hands={"dstF": "idle, nudge@2"}, mood="sad"),
  dict(shot="hit2", face={"dstF": "laugh", "vikF": "startled, moved@2.5"}, hands={"dstF": "nudge, clap@2.6"}, sfx="sparkle@2:-8", mood="happy"),
  dict(shot="joy@1, joyc@2", face={"vikF": "moved, tears@2, moved@3"}, gaze={"vikF": "no, lens@3"}, mood="happy"),
  dict(shot="joyc@1, end@3", cue="app1@2.6, end@3.6", gaze={"vikF": "lens"}, face={"vikF": "moved, confident@2"}, mood="hope")],
 caption="""3 baar conference out. Chauthi baar, wahi darwaza. 🚪

Pehle teen baar wo answers ratkar gaya tha. Chauthi baar usne copy mein sirf ek line likhi: "Jo hoon, wahi bolunga."

Kaunsa attempt hai tumhara? 1, 2, 3 ya usse zyada? Likho 👇

SSB se pehle ruko: @ssbstay.in, SSB candidates ke liye bahut affordable dormitory, Jalandhar, Prayagraj aur Bhopal mein.

Is baar taiyari alag karni hai? Comment karo PRO 📩 (Kahani aur characters kaalpanik hain)""")

# ---------------- writing the yaml ----------------
TAGS = "#ssb #ssbinterview #nda #cds #afcat #defenceaspirants #ssbpreparation #indianarmy #ssbstay #ssbarena #paidpartnership"
def phrase_at(reel, i):
    """start of every phrase as a part of the line (0..1) and the length of the line in seconds"""
    a = (AL.get(reel) or {}).get(f"L{i + 1:02d}")
    if a: return a["at"], a["sec"]
    ph = [len(p.strip()) + 2 for p in R[reel][i][1].split("|")]; S = sum(ph); return [sum(ph[:k]) / S for k in range(len(ph))], S * 0.075
def conv(reel, i, x):
    at, sec = phrase_at(reel, i); n = len(at); x = str(x); extra = 0
    if "+" in x: x, q = x.split("+"); extra = float(q)
    v = float(x) - 1
    if v >= n: return round(1 + (v - n) + extra / sec, 4) if not extra else round(1 + extra / sec, 4)
    k = int(v); b = at[k + 1] if k + 1 < n else 1; return round(at[k] + (b - at[k]) * (v - k) + extra / sec, 4)
def spec(reel, i, s, sfx=False):
    out = []
    for t in [q.strip() for q in s.split(",") if q.strip()]:
        n, _, at = t.partition("@"); db = ""
        if sfx: at, _, db = at.partition(":")
        out.append(f"{n}@{conv(reel, i, at or 1)}" + (f":{db}" if db else ""))
    return ", ".join(out)
def write(reel):
    c = C[reel]; L = R[reel]; assert len(L) == len(c["lines"]), (reel, len(L), len(c["lines"]))
    P = "cs_"; used = {w for st in c["stages"].values() for w in st["who"]}; st = json.loads(json.dumps(c["stages"]).replace('"from_"', '"from"')); lines = []; prev = None
    for i, ((w, say, cap, o), d) in enumerate(zip(L, c["lines"])):
        l = {"say": " ".join(x.strip() for x in say.split("|")), "who": {"io": next((x for x in ("io", "io2", "io3") if x in used), "io"), "papa": next((x for x in ("papa5", "papa9") if x in used), "papa"), "ravi": "ravi", "kabir": "kab", "manoj": "manF" if i > 6 else "man", "sameer": "sam", "nikhil": "nik", "ladka": "ek", "rahul": "rah", "vikram": "vikF" if i > 5 else "vik", "dost": "dstF" if i > 5 else "dst", "officer": "offr"}.get(w, w), "voice": VOICES[w]}
        sh = [q.strip().partition("@") for q in d["shot"].split(",")]; l["shot"] = [f"{P}{n}@{conv(reel, i, a or 1)}" for n, _, a in sh]; l["shot"][0] = l["shot"][0].split("@")[0] + "@0"
        air = []
        for n, _, a in sh: # a soft sound of moving air only where the camera whips to another place; clean cuts and pans stay silent
            s = c["shots"][n][0]; assert s in st, (reel, n, s)
            if prev and s != prev and not (st[s].get("cut") and st[s]["set"] == st[prev]["set"]): air.append((0 if not air and n == sh[0][0] and not lines else conv(reel, i, a or 1)))
            prev = s
        l["mood"] = d.get("mood", "calm")
        for k in ("face", "hands", "gaze"):
            if d.get(k): l[k] = {p: spec(reel, i, s) for p, s in d[k].items()}
        if d.get("cue"): l["cue"] = spec(reel, i, d["cue"])
        _, sec = phrase_at(reel, i); fx = [spec(reel, i, d["sfx"], True)] if d.get("sfx") else []; fx += [f"air@{round(a - 0.2 / sec, 4)}:-9" for a in air]
        if fx: l["sfx"] = ", ".join(fx)
        cp = [x.strip() for x in cap.split("|")]; at, _ = phrase_at(reel, i); l["cap"] = " | ".join(f"{re.sub(r'[*]([^*]+)[*]', lambda m: ' '.join('*' + q for q in m.group(1).split()), x)}@{round(a, 4)}" for x, a in zip(cp, at))
        ov = [{**x, "from": conv(reel, i, x["from"]), "to": conv(reel, i, x["to"])} for x in d.get("over") or []]
        if ov: l["over"] = ov
        for k in ("gap", "maxgap"):
            if k in o: l[k] = o[k]
        l.setdefault("maxgap", 0.2); l.setdefault("gap", 0.25); lines.append(l)
    top, big, sub, sec = c["cover"]; story = {**c["story"], "end2": c["key"], "end3": "Link seedha DM mein", "tagB": "SSB", "stages": st, "shots": {P + k: v for k, v in c["shots"].items()}, "capY": {P + "end": 1770, P + "sign": 1560, P + "dsign": 1560, **{P + k: 1480 for k, v in c["shots"].items() if c["stages"].get(v[0], {}).get("set") == "stay" and k != "bye"}, **{P + k: 1700 for k, v in c["shots"].items() if c["stages"].get(v[0], {}).get("set") == "desk"}, **{P + k: v for k, v in c.get("capY", {}).items()}}, "cast": {k: CAST[k] for k in sorted(used) if k in CAST}}
    y = {"title": c["title"], "manual": True, "type": "story", "voice": "Achird", "tempo": c.get("tempo", 1.17), "hold": 1.4, "paid": 0.4, "whoosh": "own", "cover": {"frame": round(sec * 30), "top": top, "big": big, "sub": sub}, "caption": c["caption"].strip() + "\n\n" + TAGS, "texts": {"story": story}, "lines": lines}
    os.makedirs(f"reels/{reel}", exist_ok=True); yaml.safe_dump(y, open(f"reels/{reel}/reel.yaml", "w", encoding="utf-8"), allow_unicode=True, sort_keys=False, width=100000)
    return len(lines)
if __name__ == "__main__":
    for r in sys.argv[1:] or C: print(r, write(r), "lines")
