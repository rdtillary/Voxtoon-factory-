"""Batch 6 (25 Dec 2026): templated IO-trap drama, comedy and story reels from data tables. Same IO-room style as batch 4.
python tools/batches/batch6_gen.py reels        -> reels/v2d-*/reel.yaml (automatic (rd approved the types on 25 Dec 2026))
python tools/batches/batch6_gen.py voice_jobs   -> voice only"""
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
LOOKS = itertools.cycle([("white", "olive", "rust"), ("lilac", "navy", "teal"), ("cream", "maroon", "plum"), ("mint", "grey", "blue"), ("blue", "olive", "olive"), ("girl", "maroon", "teal"), ("cream", "navy", "rust"), ("white", "grey", "plum")])


def ask(cta, cap, at="0.45"):
    return L("n", cta, "iop_phone", cap, "happy", io="calm", cue=f"end@{at}", sfx="sparkle@0.5:-7")


def look():
    h, i, w = next(LOOKS); return dict(hero=h, io=i, wall=w)


PIQ_BASE = ["Chest No: {n}", "Education: {edu}", "NCC: {ncc}", "Hobby: {hob}", "Sports: {sp}", "Attempt: 1st", "Strength: {st}"]

# ---------- DRAMA: IO cross-question trap on one PIQ claim ----------
TRAP = [
    # slug, title, q1 (hi, cap), claim (hi, cap), q2 (hi, cap), a2 (hi, cap), killer (hi, cap), stuck (hi, cap), jab (hi, cap), lesson rows (3) + spoken, answer for caption, piq fields, big
    ("ncc-motto", "NCC C certificate... aur motto?", ("NCC में C certificate है?", "NCC mein *C *certificate?"), ("जी sir! दो camp किए हैं।", "Ji sir! *2 *camp kiye"), ("कौन से camp?", "Kaunse camp?"), ("Sir, CATC और एक trekking camp।", "*CATC aur trekking camp"),
     ("NCC का motto क्या है?", "NCC ka *MOTTO?"), ("Sir... वो... discipline... कुछ...", "Sir... wo... *discipline... kuch..."), ("तीन साल NCC, और motto नहीं पता?", "*3 *saal NCC... motto nahi pata?"),
     (["Jo likha, uska basic", "Naam, saal, motto", "Ek kissa ready"], "PIQ में जो लिखा, उसका basic याद रखो। नाम, साल, और एक किस्सा।"), "NCC ka motto: Unity and Discipline (Ekta aur Anushasan)", dict(n=12, edu="B.Sc", ncc="C certificate", hob="Trekking", sp="Football", st="Discipline"), "NCC"),
    ("cricket-lbw", "Hobby cricket... LBW rule?", ("Sports में cricket लिखा है। कौन सी position?", "Cricket. *Kaunsi position?"), ("Sir, opening batsman! School team का।", "Sir, *opening batsman!"), ("सबसे बड़ा score?", "Sabse bada score?"), ("Sir, अड़सठ run।", "Sir, *68 run"),
     ("LBW कब नहीं होता?", "*LBW kab *NAHI hota?"), ("Sir... जब... ball... wide हो?", "Sir... jab ball... *wide ho?"), ("Opening batsman, और LBW नहीं पता?", "Opener... aur *LBW nahi pata?"),
     (["Khel ke rules", "Apna role", "Ek match ka kissa"], "जो खेल लिखो, उसके rules, अपना role, और एक match का किस्सा तैयार रखो।"), "LBW nahi hota jab ball leg stump ke bahar pitch ho (aur kuch aur cases)", dict(n=19, edu="B.Com", ncc="None", hob="Music", sp="Cricket", st="Team player"), "LBW?"),
    ("newspaper-headline", "Roz newspaper... aaj ki headline?", ("Newspaper पढ़ते हो?", "Newspaper *padhte ho?"), ("Sir, रोज़! एक घंटा।", "Sir, *roz! Ek ghanta"), ("कौन सा newspaper?", "Kaunsa newspaper?"), ("Sir, The Hindu।", "Sir, *The *Hindu"),
     ("आज की headline?", "*AAJ ki headline?"), ("Sir... आज... आज सुबह जल्दी निकला था...", "Sir... aaj... *jaldi nikla tha..."), ("रोज़ एक घंटा... और आज की नहीं पता?", "Roz *1 *ghanta... aaj ki nahi?"),
     (["Aaj ki 3 khabar", "1 defence news", "Apni raay"], "Interview के दिन तीन खबरें, एक defence news, और उन पर अपनी राय तैयार रखो।"), "Roz 15 cards: SSB Arena Current Affairs", dict(n=23, edu="B.A.", ncc="B certificate", hob="Reading newspaper", sp="Badminton", st="Awareness"), "HEADLINE?"),
    ("time-management", "Strength: time management?", ("Strength, time management। पक्का?", "Strength: *TIME *MANAGEMENT?"), ("जी sir! हर काम समय पे।", "Ji sir! *Har *kaam samay pe"), ("रोज़ कितने बजे उठते हो?", "Roz *kitne *baje uthte ho?"), ("Sir, पाँच बजे।", "Sir, *5 *baje"),
     ("आज कितने बजे उठे?", "*AAJ kitne baje uthe?"), ("Sir... आज... reporting के लिए... साढ़े सात?", "Sir... aaj... *saadhe *saat?"), ("Interview वाले दिन ही strength सो गई?", "Interview ke din *strength *so gayi?"),
     (["Strength = aadat", "Roz ka proof", "Ek kissa"], "Strength वो लिखो जो रोज़ की आदत है, और जिसका सबूत दे सको।"), "Strength = jo roz dikhe", dict(n=31, edu="B.Tech", ncc="None", hob="Running", sp="Athletics", st="Time management"), "5 BAJE?"),
    ("hometown-problem", "Apne shehar ki ek problem?", ("Hometown, जयपुर। वहाँ की एक problem बताओ।", "Hometown *Jaipur. Ek *problem?"), ("Sir... traffic?", "Sir... *traffic?"), ("और उसका solution?", "Aur *solution?"), ("Sir... लोग... rules follow करें?", "Sir... log *rules follow karein?"),
     ("तुमने खुद क्या किया?", "*TUMNE khud kya kiya?"), ("Sir... मैंने... मतलब...", "Sir... maine... *matlab..."), ("Problem सबको पता है। Officer वो, जो कुछ करे।", "Problem sabko pata. *Officer *wo, jo kuch kare"),
     (["Shehar ke 3 facts", "1 problem", "Tumhara 1 kadam"], "अपने शहर के तीन facts, एक problem, और उस पर तुमने जो एक कदम उठाया, वो तैयार रखो।"), "Problem + tumhara apna kadam", dict(n=8, edu="B.Sc", ncc="A certificate", hob="Cycling", sp="Volleyball", st="Social work"), "JAIPUR?"),
    ("why-army", "Army hi kyun? 'Uniform pasand'", ("Army ही क्यों?", "Army *hi *kyun?"), ("Sir, uniform बहुत पसंद है!", "Sir, *uniform pasand hai!"), ("और?", "Aur?"), ("Sir... respect भी मिलता है।", "Sir... *respect bhi"),
     ("Uniform तो police की भी होती है। Respect doctor को भी मिलता है।", "Uniform *police ki bhi... respect *doctor ko bhi"), ("Sir... मतलब...", "Sir... *matlab..."), ("तो Army क्यों?", "Toh *ARMY *KYUN?"),
     (["Apna kissa", "Fauj ki zindagi", "Tum kya doge"], "अपना एक किस्सा जो तुम्हें यहाँ लाया, फ़ौज की ज़िंदगी की समझ, और तुम क्या दोगे, ये बताओ।"), "Apna kissa + fauj ki samajh + tum kya doge", dict(n=17, edu="B.A.", ncc="B certificate", hob="Reading", sp="Kabaddi", st="Courage"), "ARMY KYUN?"),
    ("role-model-galti", "Role model papa... unki ek galti?", ("Role model कौन है?", "Role model *kaun?"), ("मेरे papa, sir!", "Mere *papa, sir!"), ("उनकी तीन खूबियाँ?", "Unki *3 *khoobiyan?"), ("Sir, मेहनती, ईमानदार, और शांत।", "Mehnati, imaandaar, *shaant"),
     ("और उनकी एक गलती, जो तुम नहीं दोहराओगे?", "Aur unki *EK *GALTI?"), ("Sir... papa में... कोई गलती नहीं...", "Sir... papa mein... *koi *galti nahi..."), ("कोई perfect नहीं होता। सच बताओ।", "Koi *perfect nahi hota"),
     (["3 khoobiyan", "1 galti, izzat se", "Tum kya seekhe"], "Role model की तीन खूबियाँ, एक गलती इज़्ज़त से, और तुमने क्या सीखा, तैयार रखो।"), "3 khoobiyan + 1 galti + seekh", dict(n=26, edu="B.Sc Agri", ncc="None", hob="Farming", sp="Kho-kho", st="Hard work"), "GALTI?"),
    ("physics-newton", "Physics padhi... daily life mein Newton?", ("Graduation में physics?", "Graduation mein *physics?"), ("जी sir! First division।", "Ji sir! *First *division"), ("Favourite topic?", "Favourite topic?"), ("Sir, Newton के laws!", "Sir, *Newton ke laws!"),
     ("Third law, अपनी ज़िंदगी से एक example?", "Third law... *zindagi se example?"), ("Sir... हर action का... एक... reaction...", "Sir... har action ka... *reaction..."), ("Definition सबको याद है। Example दो।", "Definition nahi... *EXAMPLE"),
     (["Subject ke 3 topic", "Har ek ka example", "Aaj kahan kaam aaya"], "अपने subject के तीन main topic, हर एक का ज़िंदगी से example, तैयार रखो।"), "Third law: boat se jump karo, boat peeche jaati hai", dict(n=14, edu="B.Sc Physics", ncc="None", hob="Chess", sp="Table tennis", st="Logic"), "NEWTON?"),
    ("history-1971", "Favourite subject history... 1971?", ("Favourite subject, history?", "Favourite subject *history?"), ("जी sir! खासकर wars।", "Ji sir! *Khaaskar *wars"), ("1971 की जंग किसने जीती?", "*1971 kisne jeeti?"), ("भारत ने sir! बांग्लादेश बना।", "*Bharat ne! Bangladesh bana"),
     ("जंग किस तारीख को खत्म हुई?", "Jung *KIS *TAAREEKH ko khatam?"), ("Sir... दिसंबर में... शायद...", "Sir... *December mein... shayad..."), ("और तुम्हारा favourite subject है।", "Aur *favourite subject hai"),
     (["Ek date", "Ek naam", "Ek wajah"], "Favourite subject का हर बड़ा event: एक तारीख, एक नाम, और एक वजह याद रखो।"), "16 December 1971: Vijay Diwas (93,000 soldiers ne surrender kiya)", dict(n=9, edu="B.A. History", ncc="B certificate", hob="Reading", sp="Hockey", st="Memory"), "1971?"),
    ("school-captain", "School captain... ek galat faisla?", ("School captain रहे हो?", "School *captain?"), ("जी sir! दो साल।", "Ji sir! *2 *saal"), ("सबसे अच्छा फ़ैसला?", "Sabse accha faisla?"), ("Sir, sports day पूरा मैंने organise किया।", "*Sports *day organise kiya"),
     ("और एक गलत फ़ैसला?", "Aur *EK *GALAT faisla?"), ("Sir... गलत... कोई नहीं...", "Sir... galat... *koi *nahi..."), ("दो साल captain, और एक भी गलती नहीं?", "*2 *saal, *0 *galti?"),
     (["1 galti", "Kya seekha", "Ab kya alag"], "Leader की एक गलती, उससे क्या सीखा, और अब क्या अलग करते हो। यही असली leadership है।"), "Galti maanna = leadership", dict(n=5, edu="Class 12", ncc="A certificate", hob="Debate", sp="Basketball", st="Leadership"), "GALTI?"),
]
for s, title, (q1, q1c), (cl, clc), (q2, q2c), (a2, a2c), (k, kc), (st, stc), (jb, jbc), (rows, lsay), capans, piq, big in TRAP:
    reel(f"d6-{s}", "drama", title, [
        L("io", q1, "iop_io", q1c, io="calm, ask@0.5", hero="confident", gio="file, no@0.6", hio="pen", hhero="lap", gap=0.4),
        L("hero", cl, "iop_hero", clc, "happy", hero="confident", hhero="fist", gap=0.4),
        L("io", q2, "iop_io", q2c, io="ask", hio="steeple", gap=0.4),
        L("hero", a2, "iop_hero", a2c, "happy", hero="confident", hhero="open", gap=0.4),
        L("io", k, "iop_io_ecu", "!" + kc, "tense", io="cold@-0.2", gio="lens@-0.3", music="stop", sfx="low_boom@0.1:-3", gap=0.7),
        L("hero", st, "iop_hero_ecu", stc, "tense", hero="startled@-0.1, panic@0.5", hhero="collar", sfx="heartbeat@0.1:-5, heartbeat@0.5:-5, heartbeat@0.9:-5", gap=0.5),
        L("io", jb, "iop_io_ecu", jbc, "tense", io="unimpressed, letdown@0.6", gap=0.6),
        L("n", lsay, "iop_board", f"*{rows[0]}@0.15 | *{rows[1]}@0.45 | *{rows[2]}@0.75", "hope", cue="row1@0.15, row2@0.45, row3@0.75", sfx="ding@0.15:-10, ding@0.45:-10, ding@0.75:-8", gap=0.45),
        ask("तुम्हारे PIQ की कौन सी line पे IO पकड़ेगा? Comment करो।", "PIQ ki *kaunsi *line pe IO pakdega? 👇"),
    ], f"{title} 😳\n\nPIQ mein jo likha, uska basic yaad rakho:\n1. {rows[0]}\n2. {rows[1]}\n3. {rows[2]}\n\n(Jawab: {capans})\n\nTumhare PIQ ki kaunsi line pe IO pakdega? Comment karo 👇",
        app=(q1c.replace("*", "")[:20], clc.replace("*", "")[:18], kc.replace("*", "")[:20]), end={"end1": "COMMENT KARO", "end2": "PIQ LINE", "end3": "IO kahan pakdega?"},
        board=("PIQ RULE", "IO KA TRAP", [[r, ""] for r in rows]), piq=[x.format(**piq) for x in PIQ_BASE], big=big, top="IO NE PAKDA", ref="IO-trap template (ssb.arena IO ka Trap 42K + WDA trap Shorts)", **look())

# ---------- COMEDY: relatable aspirant habit, deadpan IO, one lesson ----------
COMEDY = [
    # slug, title, setup q (hi,cap), funny a (hi,cap), io deadpan (hi,cap), double down (hi,cap), punch (hi,cap), lesson (hi, cap), tag (hi,cap), big, top
    ("subah-4-baje", "Sir, main subah 4 baje uthta hoon", ("Routine बताओ।", "*Routine batao"), ("Sir, सुबह चार बजे उठता हूँ!", "Sir, subah *4 *BAJE uthta hoon!"), ("रोज़?", "*Roz?"), ("जी sir! चार बजे उठता हूँ, फिर... चार बजकर पाँच पे सो जाता हूँ।", "4 baje uthta... *4:05 *pe so jaata"), ("तो routine है, alarm बंद करना।", "Routine hai... *ALARM *BAND karna"), ("IO को वो बताओ जो सच में करते हो। छोटा सच, बड़े झूठ से भारी।", "*Chhota *sach > bada jhooth"), ("उस दोस्त को tag करो जिसका alarm पूरा hostel सुनता है।", "Us *dost ko tag karo jiska *alarm sab sunte"), "4 BAJE", "ROUTINE BATAO"),
    ("whatsapp-reading", "Hobby: reading... WhatsApp", ("Hobby, reading। आखिरी बार क्या पढ़ा?", "Reading. *Aakhri *baar kya?"), ("Sir... एक बहुत अच्छा message था।", "Sir... ek accha *message tha"), ("Message?", "*Message?"), ("जी sir, family group पे। Motivational था।", "Family group pe. *Motivational"), ("तो hobby reading नहीं, forwarding है।", "Hobby reading nahi... *FORWARDING"), ("Reading लिखो, तो एक किताब, उसका writer, और एक सीख तैयार रखो।", "Kitaab + *writer + *1 *seekh"), ("उस दोस्त को tag करो जो family group का सबसे बड़ा reader है।", "Family group ka *sabse *bada reader? Tag karo"), "READING?", "AAKHRI KITAAB?"),
    ("accent", "Interview mein British accent", ("अपने बारे में बताओ।", "Apne baare mein *batao"), ("Myself, sir, from Rohtak, I am vary passionate about the forces.", "*Myself... from Rohtak... *vary *passionate"), ("ये accent कहाँ से आया?", "Ye *accent kahan se aaya?"), ("Sir... YouTube से।", "Sir... *YouTube se"), ("भाई, Rohtak की हरियाणवी में बोल, वो ज़्यादा अच्छी लगेगी।", "Rohtak ki *Haryanvi mein bol"), ("Accent नहीं, साफ़ बात और अपनापन। जैसे हो, वैसे बोलो।", "Accent nahi... *saaf *baat"), ("उस दोस्त को tag करो जो interview के लिए accent practice कर रहा है।", "Accent wale *dost ko tag karo"), "ACCENT", "MYSELF... SIR"),
    ("tareef", "IO ki tareef = select?", ("कोई सवाल?", "Koi *sawal?"), ("Sir, आपकी tie बहुत अच्छी है!", "Sir, aapki *tie bahut acchi hai!"), ("और?", "*Aur?"), ("और sir, आपका office भी बहुत सुंदर है!", "Aur aapka *office bhi sundar!"), ("तारीफ़ OLQ में नहीं आती, बेटा।", "Taareef *OLQ mein nahi aati"), ("मक्खन नहीं, सच्चा सवाल पूछो। जैसे, officer की ज़िंदगी में सबसे मुश्किल क्या है?", "*Makkhan nahi, sacha sawal"), ("उस दोस्त को tag करो जो teacher का सबसे बड़ा chamcha था।", "Class ke *chamche ko tag karo"), "MAKKHAN", "IO KI TAREEF?"),
    ("copy-io", "IO jaise baitho, select pakka?", ("आराम से बैठो।", "Aaram se *baitho"), ("जी sir।", "Ji sir"), ("तुमने अभी अपना हाथ मेरे जैसा क्यों रखा?", "Haath *MERE *JAISA kyun?"), ("Sir, YouTube पे बताया था, IO को copy करो, connection बनता है।", "YouTube pe bataya... *copy *karo"), ("Connection नहीं बना। Comedy बन गई।", "Connection nahi... *COMEDY bani"), ("Trick नहीं, आराम। जैसे घर पे बड़ों से बात करते हो।", "*Trick nahi, *aaram"), ("उस दोस्त को tag करो जो हर YouTube trick try करता है।", "YouTube trick wale *dost ko tag karo"), "COPY", "IO KO COPY KARO?"),
    ("ghabrahat-paani", "Interview mein ghabrahat... paani", ("पानी पियो, घबराओ मत।", "Paani piyo, *ghabrao *mat"), ("जी sir!", "Ji sir!"), ("गिलास तो उठाओ।", "*Gilaas toh uthao"), ("Sir... हाथ काँप रहे हैं... आधा पानी tie पे...", "Haath kaanp rahe... *aadha *paani *tie pe"), ("ठीक है। अब tie भी शांत, तुम भी शांत हो जाओ।", "Ab *tie bhi shaant, *tum bhi"), ("घबराहट नॉर्मल है। गहरी साँस, धीरे बोलो, और गलती पे हँस दो।", "Gehri saans. *Dheere bolo. *Has do"), ("Interview में तुम्हारी सबसे बड़ी गड़बड़ क्या हुई? Comment करो।", "Tumhari *sabse badi gadbad? Comment karo"), "GHABRAHAT", "PAANI PIYO"),
]
for s, title, (q, qc), (a, ac), (d, dc), (dd, ddc), (p, pc), (ls, lsc), (tg, tgc), big, top in COMEDY:
    reel(f"c6-{s}", "comedy", title, [
        L("io", q, "iop_io", qc, io="calm, ask@0.5", hero="nervous", hio="open", hhero="lap", gap=0.4),
        L("hero", a, "iop_hero", ac, "happy", hero="confident", hhero="fist", sfx="table_slam@0.1:-9", gap=0.45),
        L("io", d, "iop_io_ecu", dc, io="doubt", gio="lens@-0.3", gap=0.5),
        L("hero", dd, "iop_hero_ecu", ddc, hero="nervous, doubtself@0.5", hhero="collar", gap=0.5),
        L("io", p, "iop_io_ecu", pc, "happy", io="laugh", gio="lens@-0.2", sfx="sparkle@0.6:-10", gap=0.5),
        L("n", ls, "iop_wide", lsc, io="happy", hero="relief", gap=0.4),
        ask(tg, tgc, "0.55"),
    ], f"{title} 😂\n\n{lsc.replace('*', '')}\n\n{tgc.replace('*', '')} 👇",
        app=(qc.replace("*", "")[:20], ac.replace("*", "")[:18], pc.replace("*", "")[:20]), end={"end1": "TAG KARO", "end2": "@dost", "end3": big.title()[:18]},
        big=big, top=top, ref="comedy template (Anurag Thakur 6.7M shape)", **look())

# ---------- STORY: one memory that answers 'kyun?' ----------
STORY = [
    # slug, title, io q (hi,cap), memory 1 (hi,cap), memory 2 (hi,cap), io quiet (hi,cap), close (hi,cap), ask (hi,cap), big
    ("papa-chappal", "Papa ki tooti chappal", ("Officer क्यों बनना है?", "Officer *kyun?"), ("Sir, papa बीस साल एक ही चप्पल में काम पे गए। टूटती, तो सिल लेते।", "Papa *20 *saal ek hi chappal mein"), ("मेरे पहले salary से, उनके लिए जूते लेने हैं। और ऐसी नौकरी, जिस पर वो गर्व करें।", "Pehli salary se *unke *joote"), ("IO ने कुछ नहीं कहा। बस file बंद की।", "IO ne kuch nahi kaha... *file *band"), ("कभी-कभी सबसे सच्चा जवाब, सबसे छोटा होता है।", "Sabse *sacha jawab, sabse *chhota"), ("अपने papa के लिए एक ❤️ comment करो।", "Papa ke liye *❤️ comment karo"), "PAPA"),
    ("maa-tiffin", "Maa ka 4 baje wala tiffin", ("Discipline किससे सीखा?", "Discipline *kisse seekha?"), ("Sir, माँ से। बारह साल, सुबह चार बजे उठकर मेरा tiffin बनाया। एक दिन भी नहीं छोड़ा।", "Maa se. *12 *saal, subah *4 *baje tiffin"), ("बीमार थीं, तब भी। मैंने बोला आज canteen से खा लूँगा। वो नहीं मानीं।", "Beemaar thi, *tab *bhi"), ("IO चुप रहा। फिर बोला, उन्हें मेरा सलाम कहना।", "IO bola: *unhe *mera *salaam"), ("Discipline किताब से नहीं, घर से आता है।", "Discipline *ghar se aata hai"), ("अपनी माँ के लिए एक 🙏 comment करो।", "Maa ke liye *🙏 comment karo"), "MAA"),
    ("gaon-pehla", "Gaon ka pehla officer", ("तुम्हारे गाँव से कोई officer?", "Gaon se *koi officer?"), ("नहीं sir। मैं पहला बनना चाहता हूँ।", "Nahi sir. *Main *pehla banna chahta hoon"), ("गाँव के बच्चे सोचते हैं, ये बड़े शहर वालों का काम है। मुझे दिखाना है, गाँव से भी होता है।", "Dikhana hai, *gaon *se *bhi hota hai"), ("IO मुस्कुराया। बोला, मैं भी एक गाँव से हूँ।", "IO: *main *bhi *gaon se hoon"), ("Background नहीं, इरादा बड़ा होना चाहिए।", "Background nahi... *IRAADA"), ("तुम्हारे गाँव या शहर का नाम comment करो।", "Apne *gaon *ka *naam comment karo"), "PEHLA"),
    ("dost-jo-nahi-aaya", "Dost jo SSB nahi aa paya", ("ये tag पे नाम किसका लिखा है?", "Tag pe *naam kiska?"), ("Sir, मेरे दोस्त का। हम दोनों की तैयारी साथ थी।", "Mere *dost ka. Taiyari *saath thi"), ("Exam से पहले उसके papa गुज़र गए। घर संभालना पड़ा। बोला, तू जा, मेरा भी सपना ले जा।", "Bola: *tu *ja, *mera *sapna bhi le ja"), ("IO ने tag देखा, और धीरे से कहा, दोनों के लिए अच्छा करना।", "IO: *dono *ke *liye accha karna"), ("कुछ लोग अकेले नहीं, किसी का सपना लेकर आते हैं।", "Kisi ka *sapna lekar aate hain"), ("उस दोस्त को tag करो जिसके साथ तैयारी की।", "Taiyari wale *dost ko tag karo"), "DOST"),
]
for s, title, (q, qc), (m1, m1c), (m2, m2c), (iq, iqc), (cl, clc), (ak, akc), big in STORY:
    reel(f"s6-{s}", "story", title, [
        L("io", q, "iop_io", qc, io="calm, ask@0.5", hero="neutral", hio="pen", hhero="lap", gap=0.5),
        L("hero", m1, "iop_hero", m1c, "hope", hero="resolve", ghero="no", gap=0.6),
        L("hero", m2, "iop_hero_ecu", m2c, "hope", hero="resolve, confident@0.6", ghero="lens@0.5", gap=0.7),
        L("n", iq, "iop_io_ecu", iqc, "hope", io="knowing, happy@0.5", hio="desk", sfx="paper_slap@0.1:-8, sparkle@0.7:-9", gap=0.6),
        L("n", cl, "iop_wide", clc, io="happy", hero="relief", gap=0.4),
        ask(ak, akc, "0.5"),
    ], f"{title} 🥹\n\n{clc.replace('*', '')}\n\n{akc.replace('*', '')} 👇",
        app=(qc.replace("*", "")[:20], m1c.replace("*", "")[:18], iqc.replace("*", "")[:20]), end={"end1": "COMMENT KARO", "end2": big, "end3": "Hum saath hain"},
        big=big, top=title.upper()[:28], ref="story template ('Result ke 10 second' 31K shape)", **look())

for name, y, ref in R:
    d = os.path.join(OUT, name); os.makedirs(d, exist_ok=True)
    with open(os.path.join(d, "reel.yaml"), "w", encoding="utf-8") as f:
        f.write(f"# Built on: {ref}. Type: {y.get('type', '')}. Generated by tools/batches/batch6_gen.py\n"); yaml.safe_dump(y, f, allow_unicode=True, sort_keys=False, width=1000)
print(len(R), "reels,", sum(len(y["lines"]) for _, y, _ in R), "lines")
