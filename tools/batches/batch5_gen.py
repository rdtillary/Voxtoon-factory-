"""Batch 5 (25 Dec 2026): templated test / info / myth reels built from data tables (WAT, SRT, OIR, myths, SSB test facts). Same IO-room style as batch 4.
python tools/batches/batch5_gen.py reels        -> reels/v2d-*/reel.yaml (automatic (rd approved the types on 25 Dec 2026))
python tools/batches/batch5_gen.py voice_jobs   -> voice only"""
import os, sys, yaml
OUT = sys.argv[1]; R = []
TAGS = "#ssb #ssbinterview #nda #cds #afcat #defenceaspirants #ssbpreparation #ssbarena"
HEROES = {
    "blue": {},
    "white": {"body": "#f3f1ec", "bodyD": "#c9c6d6", "shirt": "#ffffff", "cuff": "#f3f1ec", "tie": "#8f1f35", "tieD": "#5a0f20", "hair": "#2a2024", "hairD": "#120c10", "hairStyle": "side"},
    "mint": {"body": "#8fd6b4", "bodyD": "#5aa685", "shirt": "#b9ecd4", "cuff": "#8fd6b4", "tie": "#5a2a6e", "tieD": "#381546"},
    "lilac": {"body": "#b9a6ea", "bodyD": "#8a74c6", "shirt": "#d6caf6", "cuff": "#b9a6ea", "tie": "#25305e", "tieD": "#141c40", "hair": "#4a2c1c", "hairD": "#2c180e", "glasses": "#2a2226"},
    "cream": {"body": "#f4d79a", "bodyD": "#cfa862", "shirt": "#fbe9c2", "cuff": "#f4d79a", "tie": "#1f5a4a", "tieD": "#0f3a2e"},
    "girl": {"body": "#f1a9b4", "bodyD": "#c9727f", "shirt": "#fbd0d6", "cuff": "#f1a9b4", "tie": "#2b2f5a", "tieD": "#171a38", "hair": "#2f1d1a", "hairD": "#170d0b", "hairStyle": "bun"},
}
IOS = {"navy": {}, "olive": {"body": "#5a6b3a", "bodyD": "#37441f", "lapel": "#45532b", "tie": "#7a1f2a", "tieD": "#4e0f18"}, "maroon": {"body": "#6d2436", "bodyD": "#431220", "lapel": "#531a2a", "tie": "#d9a441", "tieD": "#a8741f", "hair": "#3a3236", "hairD": "#1f191d", "moustache": "#2a2226"},
       "grey": {"body": "#5d6478", "bodyD": "#3b4154", "lapel": "#474d60", "tie": "#1f6a8a", "tieD": "#0f4560"}}
WALL = {"teal": ("#2f7f78", "#9c1f33"), "blue": ("#2f5f9c", "#a3282f"), "plum": ("#6a4380", "#1f6a5a"), "olive": ("#7c8a3c", "#8a2430"), "rust": ("#b0553a", "#1f4f7a")}
APP = {"q1": "", "a1": "", "q2": "", "free": "FREE", "freeL": "Pehla interview", "price": "₹99", "priceL": "Unlimited / month", "end1": "COMMENT KARO", "end2": "PRO", "end3": "Link DM mein"}


def L(who, say, shot, cap, mood="calm", io=None, hero=None, hio=None, hhero=None, gio=None, ghero=None, gap=0.35, maxgap=0.3, **kw):
    d = {} if who == "n" else {"who": who}
    d.update(say=say, shot=shot, mood=mood, cap=cap, gap=gap, maxgap=maxgap)
    for k, a, b in (("face", io, hero), ("hands", hio, hhero), ("gaze", gio, ghero)):
        v = {x: y for x, y in (("io", a), ("hero", b)) if y}
        if v: d[k] = v
    d.update(kw); return d


def pro(say="Comment करो PRO!", cap="Comment karo *PRO", at="0.25"):
    return L("n", say, "iop_phone", cap, "happy", io="calm", cue=f"end@{at}", sfx="sparkle@0.4:-7, thunk@0.5:-6")


def pitch():
    return L("n", "SSB Arena का AI IO भी यही करता है। पहला interview free।", "iop_phone", "*SSB *Arena ka AI IO bhi yahi karta hai | Pehla interview *FREE@0.62", "happy", io="calm", cue="app1@0.1, app2@0.35, app3@0.65", sfx="ding@0.1:-14, ding@0.35:-12, ding@0.65:-9", gap=0.25)


def reel(name, kind, title, lines, caption, app=None, end=None, board=None, piq=None, hero="blue", io="navy", wall="teal", big=None, top=None, ref="", frame=60, voice="Achird"):
    a = dict(APP); a.update(dict(zip(("q1", "a1", "q2"), app or ("Apne baare mein batao", "Sir...", "Aur?")))); a.update(end or {})
    t = {"app": a, "look": {"wall": WALL[wall][0], "curtain": WALL[wall][1], "hero": HEROES[hero], "io": IOS[io]}}
    if board: t["boardTitle"], t["boardSub"], t["roll"] = board; t["rollHide"] = True  # rows stay blank until their cue (no spoilers)
    if piq: t["piq"] = piq
    R.append((name, {"title": title, "type": kind, "mix": "newhook" if kind in ("comedy", "myth") else "proven", "voice": "Sadaltager", "tempo": 1.08, "hold": 1.6, "cast": {"io": {"voice": "Charon"}, "hero": {"voice": voice}},
                     "cover": {"frame": frame, "top": top, "big": big, "sub": "SSB ARENA"}, "caption": caption + "\n\n" + TAGS, "texts": {"iop": t}, "lines": lines}, ref))



import itertools
LOOKS = itertools.cycle([("cream", "olive", "blue"), ("mint", "navy", "rust"), ("lilac", "maroon", "teal"), ("white", "grey", "plum"), ("girl", "navy", "olive"), ("blue", "olive", "plum"), ("cream", "grey", "teal"), ("mint", "maroon", "blue")])


def ask(cta, cap, at="0.45"):
    return L("n", cta, "iop_phone", cap, "happy", io="calm", cue=f"end@{at}", sfx="sparkle@0.5:-7")


def look():
    h, i, w = next(LOOKS); return dict(hero=h, io=i, wall=w)


# ---------- TEST: WAT (word, weak sentence, what psych sees, strong sentence in two board rows) ----------
WAT = [
    # slug, WORD (caps, roman), word spoken, weak (hi), weak (cap), psych sees (hi), (cap), strong 1 (hi), strong 2 (hi), row1, row2
    ("fail", "FAIL", "फ़ेल", "फ़ेल होना सबसे बुरा है।", "Fail hona *sabse *bura hai", "हार का डर", "*HAAR *KA *DARR", "फ़ेल होकर ही", "मैंने तैयारी का तरीका बदला।", "Fail hokar hi", "Tareeka badla"),
    ("akela", "AKELA", "अकेला", "अकेले रहना मुझे अच्छा नहीं लगता।", "Akele rehna *accha *nahi lagta", "दूसरों पर निर्भर", "*DOOSRON *PAR *NIRBHAR", "अकेले मोर्चे पर भी", "मैं काम पूरा करता हूँ।", "Akele morche par bhi", "Kaam poora karta"),
    ("gussa", "GUSSA", "गुस्सा", "मुझे बहुत जल्दी गुस्सा आता है।", "Mujhe *jaldi *gussa aata hai", "खुद पर काबू नहीं", "*KAABU *NAHI", "गुस्से को मैं", "मेहनत में बदल देता हूँ।", "Gusse ko main", "Mehnat mein badalta"),
    ("andhera", "ANDHERA", "अँधेरा", "अँधेरे से मुझे डर लगता है।", "Andhere se *darr lagta hai", "डर", "*DARR", "अँधेरे में टॉर्च लेकर", "मैंने रास्ता ढूँढा।", "Torch lekar", "Raasta dhoondha"),
    ("paisa", "PAISA", "पैसा", "पैसा ही सब कुछ है।", "Paisa hi *sab *kuch hai", "लालच", "*LAALCH", "पैसे से ज़्यादा", "भरोसा कमाना ज़रूरी है।", "Paise se zyada", "Bharosa kamana"),
    ("bimari", "BIMARI", "बीमारी", "बीमारी में इंसान कमज़ोर हो जाता है।", "Bimari mein insaan *kamzor", "हिम्मत की कमी", "*HIMMAT *KI *KAMI", "बीमार दोस्त के लिए", "मैंने रात भर दवा लाई।", "Beemar dost ke liye", "Raat bhar dawa laaya"),
]
for s, W, wsp, bad, badc, flaw, flawc, g1, g2, r1, r2 in WAT:
    reel(f"t5-wat-{s}", "test", f"WAT: word aaya {W}", [
        L("io", "पंद्रह second। एक word। पहला sentence जो दिमाग में आए।", "iop_io", "*15 *SECOND. Ek word. *Pehla sentence", "tense", io="stern", hio="pen", hero="nervous", hhero="lap", gap=0.4),
        L("n", f"Word है... {wsp}।", "iop_board", f"Word: *{W}", "tense", cue="row1@0.1", sfx="low_boom@0.1:-3, clock_tick@0.5:-8, clock_tock@0.7:-8, clock_tick@0.9:-8", music="stop", gap=1.3),
        L("hero", bad, "iop_hero", badc, hero="nervous", hhero="fidget", gap=0.45),
        L("io", f"Psych को क्या दिखा? {flaw}।", "iop_io_ecu", f"Psych ko kya dikha? {flawc}", io="cold", gio="lens@-0.3", sfx="heartbeat@0.3:-6", gap=0.6),
        L("n", f"अब ये पढ़ो। {g1}, {g2}", "iop_board", f"{r1}@0.1 | *{r2}@0.5", "hope", cue="row2@0.1, row3@0.5", sfx="ding@0.1:-10, sparkle@0.55:-8", gap=0.5),
        L("io", "Word वही। सोच अलग।", "iop_io", "Word *wahi, soch *alag", io="knowing", hio="steeple", gap=0.4),
        L("n", "WAT में ना उपदेश, ना डर। ऐसी सोच लिखो, जिसमें तुम कुछ करते दिखो।", "iop_wide", "Na *updesh, na *darr. Tum kuch *karte dikho", io="calm", hero="resolve", gap=0.35),
        ask(f"Word है {wsp}। तुम्हारा पहला sentence? Comment करो।", f"Word: *{W} | Tumhara pehla *sentence? 👇@0.4"),
    ], f"WAT: word aaya {W}. 15 second. Pehla sentence? ⏱️\n\n❌ \"{badc.replace('*', '')}\"\n✅ \"{r1} {r2.lower()}\"\n\nTumhara sentence comment karo 👇 Best wale pin honge 📌",
        app=(f"Word: {W}", "Pehla sentence?", f"Psych: {flawc.replace('*', '')[:18]}"), end={"end1": "COMMENT KARO", "end2": "SENTENCE", "end3": f"Word: {W}"},
        board=("WAT: 15 SECOND", "WORD", [[W, ""], [r1, ""], [r2, ""]]), big=W, top="15 SECOND, PEHLA SENTENCE?", ref="WAT test template (t4-wat-maut shape)", **look())

# ---------- TEST: SRT (situation, weak reaction, good 3-4 step reaction) ----------
SRT = [
    # slug, title, situation (hi), situation rows (2), weak (hi), weak cap, good (hi), good rows (3), cover big
    ("gaon-aag", "SRT: gaon mein aag", "रात को गाँव में एक घर में आग लगी। अंदर एक बूढ़ी अम्मा फँसी हैं।", ["Gaon mein aag", "Andar boodhi amma"], "Sir, मैं सबको आवाज़ दूँगा और fire brigade का wait करूँगा।", "Sab ko awaaz... aur *wait", "Fire brigade को call किया। गीला कपड़ा ओढ़कर अम्मा को निकाला। लोगों से बाल्टी की लाइन लगवाई।", ["Fire brigade call", "Geela kapda, amma out", "Baalti ki line"], "AAG!"),
    ("exam-bus", "SRT: exam aur bus kharab", "Exam का दिन। बस बीच रास्ते खराब। Exam एक घंटे में।", ["Exam: 1 ghante mein", "Bus kharab"], "Sir, मैं अगले साल दे दूँगा।", "Agle saal *de *dunga", "पास से bike वाले से lift माँगी, साथ वाले students को auto में भेजा, और समय पर पहुँचा।", ["Bike se lift", "Saathiyon ko auto", "Time par pahuncha"], "1 GHANTA"),
    ("dost-cheating", "SRT: dost cheating kar raha", "Exam hall में तुम्हारा best friend cheating कर रहा है।", ["Best friend", "Cheating kar raha"], "Sir, दोस्त है, मैं कुछ नहीं बोलूँगा।", "Dost hai, *kuch *nahi bolunga", "उसी वक्त इशारे से रोका। Exam के बाद समझाया। अगली बार साथ में पढ़ाई की।", ["Ishare se roka", "Baad mein samjhaya", "Saath padhai ki"], "DOST?"),
    ("accident-road", "SRT: road par accident", "Highway पर accident। आदमी घायल है, लोग video बना रहे हैं।", ["Highway accident", "Log video bana rahe"], "Sir, मैं भी police का wait करूँगा, पंगा कौन ले।", "*Panga kaun le", "एक सौ बारह पे call किया, खून रोका, लोगों को हटाया, और hospital पहुँचाया।", ["112 par call", "Khoon roka, bheed door", "Hospital pahunchaya"], "ACCIDENT"),
    ("team-captain", "SRT: captain ne team chhodi", "Final match से एक दिन पहले captain ने team छोड़ दी।", ["Final kal", "Captain gaya"], "Sir, match cancel करवा देंगे।", "Match *cancel karwa denge", "Team को इकट्ठा किया, सबसे बात करके नया captain चुना, और शाम को practice करवाई।", ["Team ikattha ki", "Naya captain chuna", "Shaam ko practice"], "FINAL KAL"),
    ("paise-chori", "SRT: hostel mein paise chori", "Hostel में तुम्हारे पैसे चोरी हुए, और सब शक रूममेट पर कर रहे हैं।", ["Paise chori", "Shak roommate par"], "Sir, मैं रूममेट से सीधा लड़ूँगा।", "Roommate se *ladunga", "बिना सबूत इल्ज़ाम नहीं लगाया। Warden को बताया, complaint लिखी, और आगे से पैसे locker में रखे।", ["Bina saboot nahi", "Warden ko bataya", "Aage se locker"], "CHORI"),
]
for s, title, sit, srows, bad, badc, good, grows, big in SRT:
    reel(f"t5-srt-{s}", "test", title, [
        L("io", "तुम्हारे पास सात second हैं।", "iop_io_ecu", "Tumhare paas *7 *SECOND hain", "tense", io="stern", gio="lens@-0.2", sfx="clock_tick@0.3:-8, clock_tock@0.6:-8", gap=0.4),
        L("n", sit, "iop_board", f"*{srows[0]} | {srows[1]}@0.5", "tense", cue="row1@0.1, row2@0.55", sfx="thunk@0.1:-6, heartbeat@0.7:-6", gap=0.4),
        L("io", "क्या करोगे? Pause करो, और सोचो।", "iop_lens", "Kya karoge? *PAUSE karo, socho", "tense", io="knowing", gio="lens", sfx="clock_tick@0.2:-8, clock_tock@0.4:-8, clock_tick@0.6:-8, clock_tock@0.8:-8", gap=1.2),
        L("hero", bad, "iop_hero", badc, hero="nervous", hhero="lap", gap=0.45),
        L("io", "Reject.", "iop_io_ecu", "!*REJECT", io="cold", sfx="low_boom@0:-3", music="stop", gap=0.6),
        L("n", f"अच्छा जवाब: {good}", "iop_board", f"*{grows[0]}@0.1 | *{grows[1]}@0.4 | *{grows[2]}@0.75", "hope", cue="row3@0.1, row4@0.4, row5@0.75", sfx="ding@0.1:-10, ding@0.4:-10, sparkle@0.75:-8", gap=0.4),
        L("io", "SRT में मैं हीरो नहीं ढूँढता। काम पूरा करने वाला ढूँढता हूँ।", "iop_io", "Hero nahi... *kaam *poora karne wala", io="knowing", hio="steeple", gap=0.4),
        ask("तुम क्या करते? अपना जवाब comment करो, सबसे अच्छा pin होगा।", "Tum kya karte? Apna *jawab comment karo | Best wala *PIN@0.6"),
    ], f"SRT: {srows[0]}, {srows[1].lower()}. 7 second. Kya karoge? ⏱️\n\n❌ \"{badc.replace('*', '')}\"\n✅ {grows[0]} → {grows[1]} → {grows[2]}\n\nApna jawab comment karo, sabse achha wala pin hoga 📌",
        app=(srows[0], badc.replace("*", "")[:20], "REJECT"), end={"end1": "COMMENT KARO", "end2": "JAWAB", "end3": "Best = PIN"},
        board=("SRT: 7 SECOND", "SITUATION", [[srows[0], ""], [srows[1], ""], [grows[0], ""], [grows[1], ""], [grows[2], ""]]), big=big, top="7 SECOND: KYA KAROGE?", ref="SRT test template (t4-srt-train-bag shape)", **look())

# ---------- TEST: OIR (puzzle, wrong guess, rule, answer, a new puzzle for the comments) ----------
OIR = [
    # slug, puzzle (spoken), puzzle (board), wrong, rule (spoken), rule rows (2), answer, next puzzle (spoken), next (board), next answer
    ("series-3", "एक, चार, नौ, सोलह... अगला?", "1 · 4 · 9 · 16 · ?", "बीस sir!", "ये squares हैं। एक, दो, तीन, चार का square। अगला, पाँच का square।", ["1×1, 2×2, 3×3, 4×4", "Agla 5×5"], "25", "दो, छह, अठारह, चौवन... अगला?", "2 · 6 · 18 · 54 · ?", "162"),
    ("series-4", "तीन, छह, ग्यारह, अठारह... अगला?", "3 · 6 · 11 · 18 · ?", "पच्चीस sir!", "फ़र्क है तीन, पाँच, सात। अगला फ़र्क नौ।", ["Farq 3, 5, 7", "Agla farq 9"], "27", "पाँच, दस, बीस, पैंतीस... अगला?", "5 · 10 · 20 · 35 · ?", "55"),
    ("coding-1", "अगर CAT को लिखते हैं DBU, तो DOG को?", "CAT = DBU · DOG = ?", "DOH sir!", "हर letter एक आगे। D का E, O का P, G का H।", ["Har letter +1", "D→E O→P G→H"], "EPH", "अगर BOY को लिखते हैं CPZ, तो GIRL को?", "BOY = CPZ · GIRL = ?", "HJSM"),
    ("odd-one", "इनमें अलग कौन? दो, तीन, पाँच, नौ, ग्यारह।", "2 · 3 · 5 · 9 · 11", "दो sir, वो even है!", "बाकी सब prime हैं। नौ prime नहीं, तीन गुणा तीन।", ["Baaki sab prime", "9 = 3 × 3"], "9", "इनमें अलग कौन? आठ, सत्ताईस, चौंसठ, सौ, एक सौ पच्चीस।", "8 · 27 · 64 · 100 · 125", "100"),
    ("series-5", "छियानवे, अड़तालीस, चौबीस, बारह... अगला?", "96 · 48 · 24 · 12 · ?", "दस sir!", "हर बार आधा। बारह का आधा।", ["Har baar aadha", "12 ÷ 2"], "6", "दो, तीन, पाँच, आठ, तेरह... अगला?", "2 · 3 · 5 · 8 · 13 · ?", "21"),
    ("direction", "तुम North चले, फिर right, फिर right। अब मुँह किधर?", "N → Right → Right = ?", "East sir!", "North से right, East। East से right, South।", ["North → East", "East → South"], "SOUTH", "तुम East चले, फिर left, फिर left, फिर left। अब मुँह किधर?", "East → L → L → L = ?", "SOUTH"),
]
for s, q, qb, wrong, rule, rrows, ans, nq, nqb, nans in OIR:
    reel(f"t5-oir-{s}", "test", f"OIR: {qb}", [
        L("io", "दस second। जल्दी बताओ।", "iop_io_ecu", "*10 *SECOND. Jaldi batao", "tense", io="stern", gio="lens@-0.2", gap=0.3),
        L("n", q, "iop_board", f"*{qb}", "tense", cue="row1@0.05", sfx="thunk@0.05:-6, clock_tick@0.4:-8, clock_tock@0.6:-8, clock_tick@0.8:-8", gap=1.4),
        L("hero", wrong, "iop_hero", f"!*{wrong.replace(' sir!', '').replace('!', '')} sir!", hero="confident", hhero="fist", gap=0.4),
        L("io", "पक्का?", "iop_io_ecu", "!*PAKKA?", io="doubt", gio="lens@-0.3", music="stop", sfx="low_boom@0.1:-4", gap=0.6),
        L("hero", "जी... मतलब... नहीं पता sir।", "iop_hero_ecu", "Ji... matlab... *nahi *pata sir", "tense", hero="panic", hhero="collar", sfx="heartbeat@0.2:-6", gap=0.5),
        L("n", f"देखो। {rule} जवाब, {ans}।", "iop_board", f"{rrows[0]}@0.1 | {rrows[1]}@0.45 | Jawab: *{ans}@0.85", "hope", cue="row2@0.1, row3@0.45, row4@0.85", sfx="ding@0.1:-10, ding@0.45:-10, sparkle@0.85:-7", gap=0.4),
        L("n", "OIR में speed से पहले, pattern देखना सीखो। Screening यहीं से शुरू होती है।", "iop_wide", "Speed se pehle *pattern dekhna seekho", io="calm", hero="relief", gap=0.35),
        ask(f"अब तुम्हारी बारी। {nq} Comment करो।", f"Ab tumhari baari: *{nqb} | Comment karo 👇@0.6", "0.55"),
    ], f"OIR: {qb} ⏱️ 10 second\n\nJawab: {ans} ({rrows[0]}, {rrows[1]}).\n\nAb tumhari baari: {nqb} Comment karo 👇\n📌 Save karo, screening se pehle kaam aayega.\n.\n.\n.\n(Jawab: {nans})",
        app=(qb[:20], wrong.replace(" sir!", "").replace("!", ""), "Pakka?"), end={"end1": "COMMENT KARO", "end2": "JAWAB?", "end3": nqb[:18]},
        board=("OIR: 10 SECOND", "PATTERN", [[qb, ""], [rrows[0], ""], [rrows[1], ""], ["Jawab", ans]]), big=qb if len(qb) <= 16 else "OIR", top="10 SECOND MEIN BATAO", ref="OIR test template (t4-oir-series shape)", **look())

# ---------- MYTH vs FACT ----------
MYTH = [
    # slug, title, hero says myth (hi), myth row, fact (hi), fact rows (2), io closing (hi/cap), share line (hi/cap), big
    ("coaching", "Coaching ke bina recommend nahi?", "Sir, coaching के बिना कोई recommend नहीं होता ना?", "Coaching zaroori", "हर साल बहुत से लोग बिना coaching recommend होते हैं। Board तुम्हें देखता है, तुम्हारी fees नहीं।", ["Bina coaching bhi", "Board tumhe dekhta"], ("Coaching रास्ता दिखा सकती है, चलना तुम्हें है।", "Raasta coaching, *chalna *tum"), ("उस दोस्त को भेजो जो coaching के पैसे की वजह से रुका है।", "Us *dost ko bhejo jo coaching ke paise se ruka hai"), "COACHING?"),
    ("repeater", "Repeater ko board pasand nahi?", "Sir, मेरा तीसरा attempt है। Board repeaters को पसंद नहीं करता ना?", "Repeater = reject", "Board इस बार का performance देखता है। बस बताओ, पिछली बार से क्या बदला।", ["Is baar ka record", "Kya badla, batao"], ("गिनती मायने नहीं रखती। बदलाव रखता है।", "Ginti nahi... *BADLAAV"), ("तुम्हारा कौन सा attempt है? Number comment करो।", "Tumhara *kaunsa attempt? Comment karo"), "REPEATER?"),
    ("ppdt-lambi", "PPDT mein lambi story = select?", "Sir, PPDT में जितनी लंबी story, उतने ज़्यादा marks ना?", "Lambi story = marks", "Story साफ़ हो। एक hero, एक काम, और अंत में नतीजा। लंबाई नहीं, action गिना जाता है।", ["Hero + kaam + nateeja", "Lambai nahi, action"], ("चार line की साफ़ story, दस line की उलझी story से बेहतर।", "*4 *line saaf > 10 line uljhi"), ("PPDT में तुम कितनी line लिखते हो? Comment करो।", "PPDT mein *kitni *line? Comment karo"), "PPDT"),
    ("jhooth", "Interview mein jhooth chalega?", "Sir, PIQ में थोड़ा बढ़ा-चढ़ाकर लिख दूँ, कौन check करेगा?", "Kaun check karega", "Psych, GTO और IO, तीनों अलग से देखते हैं, और conference में सब मिलाते हैं। एक झूठ, सब पर शक।", ["3 assessor, alag", "Conference milaan"], ("सच छोटा हो तो चलेगा। झूठ बड़ा हो तो भी नहीं।", "Chhota *sach > bada *jhooth"), ("ये उस दोस्त को भेजो जो PIQ में hobby बढ़ा-चढ़ाकर लिखता है।", "Us *dost ko bhejo jo PIQ mein hobby badhata hai"), "JHOOTH?"),
    ("gto-tez", "GTO mein sabse tez = select?", "Sir, GTO में सबसे तेज़ भागूँगा, सबसे ऊँचा कूदूँगा, तो पक्का select।", "Sabse tez = select", "GTO group में तुम्हारा योगदान देखता है। Idea, मदद, और team को साथ लेकर चलना। ताकत उसके बाद।", ["Group mein yogdaan", "Taakat uske baad"], ("अकेला तेज़ भागा, team पीछे छूटी। तो क्या जीता?", "Akela aage, *team *peeche?"), ("GTO में तुम्हारा favourite task? Comment करो।", "Favourite *GTO task? Comment karo"), "GTO"),
    ("ratta-psych", "Psych mein ratte hue sentences?", "Sir, मैंने साठ WAT के ready sentences रट लिए हैं।", "Ratta = safe", "रटे हुए जवाब एक जैसे दिखते हैं, और psych उन्हें पकड़ लेता है। अपनी सोच से लिखो, practice से speed लाओ।", ["Ratta pakda jaata hai", "Apni soch + practice"], ("मुझे किताब का जवाब नहीं, तुम्हारा जवाब चाहिए।", "Kitaab ka nahi, *tumhara jawab"), ("उस दोस्त को tag करो जिसके पास WAT की रटी list है।", "Us *dost ko tag karo jiske paas *ratta list hai"), "RATTA?"),
    ("sports-medal", "Medal nahi toh reject?", "Sir, मेरे पास कोई sports medal नहीं। मैं तो reject?", "Medal nahi = reject", "Board medal नहीं, रुचि और हिस्सेदारी देखता है। जो खेल खेलते हो, उसके rules और अपना role पता हो।", ["Medal nahi, ruchi", "Rules + apna role"], ("Medal वाला भी reject होता है, अगर खेल के बारे में पता ना हो।", "Medal bhi reject, agar *pata *nahi"), ("तुम कौन सा खेल खेलते हो? Comment करो।", "Tumhara *khel? Comment karo"), "MEDAL?"),
    ("conference-line", "Conference mein ek line se result?", "Sir, conference में एक धांसू line बोल दूँगा, result बदल जाएगा।", "1 line = result", "Conference तक तुम्हारा पाँच दिन का record बोल चुका होता है। वहाँ शांत रहो, सच बोलो, छोटा बोलो।", ["5 din ka record", "Shaant, sach, chhota"], ("Line से नहीं, पाँच दिन से recommend होते हैं।", "Line nahi... *5 *DIN"), ("Conference में तुम्हारा डर क्या है? Comment करो।", "Conference ka *darr? Comment karo"), "CONFERENCE"),
]
for s, title, myth, mrow, fact, frows, (cl, clc), (sh, shc), big in MYTH:
    reel(f"m5-{s}", "myth", title, [
        L("hero", myth, "iop_hero", f"{myth[:0]}*{mrow}?", hero="nervous", hhero="fidget", gap=0.45),
        L("io", "किसने कहा?", "iop_io_ecu", "!*KISNE kaha?", io="doubt", gio="lens@-0.2", sfx="thunk@0.1:-5", gap=0.5),
        L("n", f"Myth। {mrow.replace('=', 'मतलब')}।", "iop_board", f"MYTH ❌ | *{mrow}@0.3", "tense", cue="row1@0.05", sfx="low_boom@0.05:-4", gap=0.4),
        L("n", f"Fact। {fact}", "iop_board", f"FACT ✅ | *{frows[0]}@0.3 | *{frows[1]}@0.7", "hope", cue="row2@0.05, row3@0.7", sfx="ding@0.05:-8, ding@0.7:-9", gap=0.45),
        L("io", cl, "iop_io", clc, io="knowing", hio="open", gap=0.45),
        L("hero", "तो sir, अब क्या करूँ?", "iop_hero", "Toh sir, *ab *kya karun?", "hope", hero="relief", hhero="lap", gap=0.4),
        L("io", "आज से तैयारी, सही तरीके से।", "iop_io_ecu", "Aaj se taiyari, *sahi *tareeke se", "happy", io="happy", gio="lens@-0.2", sfx="sparkle@0.4:-8", gap=0.45),
        ask(sh, shc),
    ], f"Myth ❌ {mrow}\nFact ✅ {frows[0]}. {frows[1]}.\n\n{clc.replace('*', '')}\n\n{shc.replace('*', '')} 👇",
        app=(mrow[:20], "Kisne kaha?", frows[0][:20]), end={"end1": "COMMENT KARO", "end2": "SHARE", "end3": "Dost ko bhejo"},
        board=("MYTH vs FACT", big, [[mrow, "❌"], [frows[0], "✅"], [frows[1], ""]]), big=big, top="MYTH YA FACT?", ref="myth template (m4-english-reject shape)", **look())

# ---------- INFO: how each SSB test works (save-worthy) ----------
INFO = [
    # slug, title, io hook (hi/cap), hero blank (hi), points [(hi, row)], io closing (hi/cap), ask (hi/cap), big, board title
    ("ppdt", "PPDT: 4 step, 1 picture", ("PPDT में कितने step होते हैं?", "PPDT mein *kitne *step?"), "Sir... picture देखो, story लिखो?", [("Picture, सिर्फ़ तीस second।", "Picture: 30 second"), ("एक minute में characters और mood note करो।", "1 min: characters"), ("चार minute में story।", "4 min: story"), ("फिर group में narration और discussion।", "Narration + GD")], ("Screening यहीं होती है। तैयारी आधी नहीं चलेगी।", "Screening *yahin hoti hai"), ("PPDT में तुम्हें सबसे मुश्किल क्या लगता है? Comment करो।", "PPDT mein sabse *mushkil? Comment karo"), "PPDT", "PPDT KE STEP"),
    ("tat", "TAT: 12 picture, 4 minute", ("TAT में कितनी picture आती हैं?", "TAT mein *kitni picture?"), "Sir... दस?", [("बारह picture। ग्यारह असली, एक blank।", "12 picture (1 blank)"), ("हर picture तीस second।", "30 second dekho"), ("हर story चार minute।", "4 min story"), ("Blank पे अपनी कहानी, अपनी सोच।", "Blank = apni kahani")], ("बारह story, बारह बार तुम्हारी सोच दिखती है।", "*12 *baar tumhari soch"), ("Blank picture पे तुम क्या लिखोगे? Comment करो।", "Blank picture par *kya likhoge?"), "TAT", "TAT KA FORMAT"),
    ("wat", "WAT: 60 word, 15 second", ("WAT में कितने word?", "WAT mein *kitne word?"), "Sir... बीस?", [("साठ word।", "60 word"), ("हर word पंद्रह second।", "15 second har word"), ("पहला ख्याल, एक sentence।", "Pehla khayal, 1 line"), ("छूट जाए, तो अगले पे बढ़ो।", "Chhoota? Aage badho")], ("पंद्रह minute में, साठ बार मैं तुम्हें पढ़ता हूँ।", "*60 *baar main tumhe padhta hoon"), ("WAT में तुम कितने word पूरे कर पाते हो? Comment करो।", "Kitne word *poore? Comment karo"), "WAT", "WAT KA FORMAT"),
    ("srt", "SRT: 60 situation, 30 minute", ("SRT में कितनी situations?", "SRT mein *kitni situation?"), "Sir... तीस?", [("साठ situations।", "60 situation"), ("तीस minute।", "30 minute"), ("हर जवाब छोटा, काम पूरा।", "Chhota, kaam poora"), ("ज़्यादा पूरी करो, पर जल्दबाज़ी में बेकार नहीं।", "Zyada + sahi")], ("आधे minute में फ़ैसला। यही असली test है।", "*30 *second mein faisla"), ("SRT में तुम कितनी पूरी करते हो? Comment करो।", "Kitni *poori karte ho? Comment karo"), "SRT", "SRT KA FORMAT"),
    ("sd", "SD: 5 paragraph, 15 minute", ("Self description में क्या लिखते हैं?", "Self description mein *kya?"), "Sir... अपने बारे में अच्छा-अच्छा?", [("माता-पिता तुम्हारे बारे में क्या सोचते हैं।", "Parents ki raay"), ("Teachers या boss क्या सोचते हैं।", "Teachers ki raay"), ("दोस्त क्या सोचते हैं।", "Doston ki raay"), ("तुम खुद, और क्या सुधारना है।", "Khud + kya sudhaarna")], ("सिर्फ़ तारीफ़ नहीं, कमज़ोरी भी। वही सच्चाई दिखाती है।", "Taareef + *kamzori bhi"), ("तुम्हारे दोस्त तुम्हें एक word में क्या कहेंगे? Comment करो।", "Dost tumhe *1 *word mein? Comment karo"), "SD", "SD KE 5 HISSE"),
    ("gto-tasks", "GTO ke 9 task", ("GTO में कितने task होते हैं?", "GTO mein *kitne task?"), "Sir... तीन चार?", [("Group discussion, और planning exercise।", "GD + GPE"), ("PGT, snake race, और HGT।", "PGT, snake race, HGT"), ("Lecturette, और individual obstacles।", "Lecturette + IO"), ("Command task, और final group task।", "Command task + FGT")], ("दो दिन, नौ task। हर task में team पहले।", "*2 *din, *9 *task, team pehle"), ("GTO का कौन सा task तुम्हें डराता है? Comment करो।", "Kaunsa task *darata hai? Comment karo"), "GTO", "GTO KE TASK"),
]
for s, title, (hq, hqc), blank, pts, (cl, clc), (ak, akc), big, btitle in INFO:
    ls = [L("io", hq, "iop_io_ecu", hqc, "tense", io="stern, ask@0.5", gio="lens@-0.2", hero="nervous", gap=0.4),
          L("hero", blank, "iop_hero", f"{blank.split('...')[0]}... *{blank.split('...')[-1].strip()}", hero="doubtself", hhero="fidget", gap=0.5),
          L("n", "Save करो। पूरा format, तीस second में।", "iop_wide", "*SAVE karo. Poora format *30 *second mein", io="knowing", hero="crushed", gap=0.3)]
    for k, (p, row) in enumerate(pts):
        ls.append(L("n", p, "iop_board", f"*{row}", "hope", cue=f"row{k + 1}@0.05", sfx="ding@0.05:-9", gap=0.3))
    ls += [L("io", cl, "iop_io", clc, io="knowing", hio="steeple", gap=0.4), ask(ak, akc)]
    reel(f"i5-{s}", "info", title, ls,
         f"{title} 📌 Save karo\n\n" + "\n".join(f"{k + 1}. {r}" for k, (_, r) in enumerate(pts)) + f"\n\n{clc.replace('*', '')}\n\n{akc.replace('*', '')} 👇",
         app=(hqc.replace("*", "")[:20], blank[:18], "Save karo"), end={"end1": "COMMENT KARO", "end2": big, "end3": "Save karo 📌"},
         board=(btitle, "SAVE KARO", [[r, ""] for _, r in pts]), big=big, top="FORMAT YAAD HAI?", ref="info template (i4-ssb-bag-list shape)", **look())

for name, y, ref in R:
    d = os.path.join(OUT, name); os.makedirs(d, exist_ok=True)
    if OUT.rstrip("/").endswith("voice_jobs"):
        y = {"voice": y["voice"], "cast": y["cast"], "lines": [{k: l[k] for k in ("who", "say") if k in l} for l in y["lines"]]}
    with open(os.path.join(d, "reel.yaml"), "w", encoding="utf-8") as f:
        f.write(f"# Built on: {ref}. Type: {y.get('type', '')}. Generated by tools/batches/batch5_gen.py\n"); yaml.safe_dump(y, f, allow_unicode=True, sort_keys=False, width=1000)
print(len(R), "reels,", sum(len(y["lines"]) for _, y, _ in R), "lines")
