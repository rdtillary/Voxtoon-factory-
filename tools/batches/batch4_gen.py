"""Batch 4 (25 Dec 2026): 14 reels of mixed TYPES (comedy, test, info, myth, drama, story), 2D-in-3D IO room style.
python tools/batches/batch4_gen.py reels        -> reels/v2d-*/reel.yaml (automatic (rd approved the types on 25 Dec 2026))
python tools/batches/batch4_gen.py voice_jobs   -> voice only"""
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



def ask(cta, cap, at="0.4", end2="", end3=""):
    """Comment-an-answer ending (no sales pitch)."""
    return L("n", cta, "iop_phone", cap, "happy", io="calm", cue=f"end@{at}", sfx="sparkle@0.45:-7")


# ---------- COMEDY (shape of the 1M+ SSB Shorts: relatable aspirant habits, a deadpan IO, a lesson at the end) ----------
reel("c4-jai-hind-auto", "comedy", "Jai Hind auto mode", [
    L("io", "बैठो। चाय लोगे?", "iop_io", "Baitho. *Chai loge?", io="calm, knowing@0.5", hero="nervous", hio="open", hhero="lap", gap=0.4),
    L("hero", "जय हिंद sir!", "iop_hero", "!*JAI *HIND sir!", "happy", hero="confident", hhero="fist", sfx="table_slam@0.1:-8", gap=0.45),
    L("io", "चाय... या जय हिंद?", "iop_io_ecu", "Chai... ya *JAI *HIND?", io="doubt", gio="lens@-0.3", gap=0.5),
    L("hero", "जय हिंद sir... मतलब, हाँ sir!", "iop_hero_ecu", "Jai Hind sir... *matlab haan sir!", hero="startled, panic@0.4", hhero="collar", gap=0.45),
    L("io", "घर से कौन आया है?", "iop_io", "Ghar se *kaun aaya hai?", io="knowing", hio="pen", gap=0.4),
    L("hero", "जय हिंद... पापा sir!", "iop_hero", "*Jai *Hind... papa sir!", hero="nervous, doubtself@0.5", hhero="fidget", gap=0.5),
    L("io", "बेटा, ये interview है, parade नहीं।", "iop_io_ecu", "Beta, ye *interview hai, *parade nahi", "happy", io="laugh", gio="lens@-0.2", sfx="sparkle@0.6:-10", gap=0.5),
    L("n", "Josh अच्छा है। पर IO को robot नहीं, तुम चाहिए।", "iop_wide", "*Josh accha hai. Par IO ko *robot nahi, *tum chahiye", io="happy", hero="relief", gap=0.35),
    L("n", "Normal बात करो, जैसे बड़े भाई से करते हो।", "iop_board", "Normal baat karo@0.1 | Jaise *bade *bhai se@0.5", "hope", cue="row1@0.1, row2@0.5", sfx="ding@0.1:-10, ding@0.5:-9", gap=0.4),
    ask("उस दोस्त को tag करो, जो mirror के सामने जय हिंद practice करता है।", "Us *dost ko tag karo jo mirror ke saamne *Jai *Hind practice karta hai", "0.55"),
], "Interview mein \"Jai Hind\" auto mode on 😂🫡\n\nJosh achha hai, par IO ko robot nahi, TUM chahiye. Normal baat karo, jaise bade bhai se karte ho.\n\nUs dost ko tag karo jo mirror ke saamne Jai Hind practice karta hai 👇",
     app=("Chai loge?", "JAI HIND SIR!", "Chai ya Jai Hind?"), end={"end1": "TAG KARO", "end2": "@dost", "end3": "Jai Hind wala"},
     board=("IO KO KYA CHAHIYE", "ROBOT NAHI", [["Normal baat", ""], ["Bade bhai jaisi", ""]]), hero="mint", io="navy", wall="plum", big="JAI HIND", top="CHAI LOGE?", ref="Anurag Thakur 'Stamping + JAI HIND on AUTO MODE', 6.7M")

reel("c4-pubg-leader", "comedy", "Sir, main leader type hoon", [
    L("io", "PIQ में लिखा है, leadership. कोई example?", "iop_io", "PIQ mein likha hai *LEADERSHIP. Koi example?", io="stern, ask@0.6", hero="confident", gio="file, no@0.6", hio="pen", hhero="lap", gap=0.4),
    L("hero", "Sir, मैं चार लोगों की squad lead करता हूँ।", "iop_hero", "Sir, main *4 *logon ki squad lead karta hoon", "happy", hero="confident", hhero="open", gap=0.4),
    L("io", "अच्छा? कौन सी squad?", "iop_io", "Accha? *Kaunsi squad?", io="ask", hio="steeple", gap=0.4),
    L("hero", "Sir... BGMI वाली।", "iop_hero_ecu", "Sir... *BGMI wali", hero="nervous, doubtself@0.5", hhero="collar", gap=0.5),
    L("io", "और result?", "iop_io_ecu", "!Aur *RESULT?", io="cold", gio="lens@-0.3", music="stop", sfx="low_boom@0.1:-4", gap=0.6),
    L("hero", "Chicken dinner, sir!", "iop_hero", "!*CHICKEN *DINNER sir!", "happy", hero="confident@-0.1, happy@0.4", hhero="fist", sfx="sparkle@0.4:-8", gap=0.5),
    L("io", "बढ़िया। अब असली ज़िंदगी का एक example दो।", "iop_io", "Badhiya. Ab *asli zindagi ka ek example do", "tense", io="laugh, knowing@0.5", hio="desk", gap=0.6),
    L("hero", "असली... ज़िंदगी...?", "iop_hero_ecu", "*Asli... zindagi...?", "tense", hero="startled, panic@0.5", hhero="fidget", sfx="heartbeat@0.2:-6, heartbeat@0.7:-6", gap=0.5),
    L("n", "PIQ में जो भी quality लिखो, उसका एक असली किस्सा तैयार रखो। कब, कहाँ, नतीजा क्या।", "iop_board", "Har quality ka *1 *asli kissa | *Kab@0.6 | *Kahan@0.72 | *Nateeja@0.85", "hope", cue="row1@0.6, row2@0.72, row3@0.85", sfx="ding@0.6:-10, ding@0.72:-10, ding@0.85:-8", gap=0.4),
    ask("सच बताओ, तुम्हारी squad का नाम क्या है? Comment करो।", "Sach batao, tumhari *squad ka naam? Comment karo 👇", "0.5"),
], "\"Sir main leader type hoon\" 😎 ... BGMI squad ka 😂\n\nPIQ mein jo bhi quality likho, uska ek ASLI kissa ready rakho: kab, kahan, nateeja kya.\n\nSach batao, tumhari squad ka naam kya hai? 👇",
     app=("Leadership example?", "BGMI squad, sir!", "Asli zindagi ka?"), end={"end1": "COMMENT KARO", "end2": "SQUAD", "end3": "Squad ka naam"},
     board=("PIQ RULE", "HAR QUALITY KA PROOF", [["Kab?", ""], ["Kahan?", ""], ["Nateeja?", ""]]), hero="blue", io="grey", wall="rust", big="LEADER?", top="SIR, MAIN LEADER TYPE HOON", ref="Anurag Thakur 'Next BABA SSBWALA' + aspirant-comedy Shorts, 800K-6.7M")

reel("c4-hobby-sona", "comedy", "Hobby: sona", [
    L("io", "Hobby क्या है?", "iop_io", "*Hobby kya hai?", io="calm, ask@0.5", hero="neutral", hio="pen", hhero="lap", gap=0.4),
    L("hero", "Sir... सोना।", "iop_hero", "Sir... *SONA", hero="nervous, relief@0.6", hhero="lap", gap=0.6),
    L("io", "सोना?", "iop_io_ecu", "!*SONA?", io="doubt, unimpressed@0.5", gio="lens@-0.3", sfx="low_boom@0.1:-5", gap=0.6),
    L("hero", "जी sir। सच बोल रहा हूँ, बाकी सब तो PIQ में झूठ लिखते हैं।", "iop_hero", "Ji sir. *Sach bol raha hoon. Baaki sab PIQ mein *jhooth likhte hain", "happy", hero="confident", hhero="open", gap=0.45),
    L("io", "कभी किसी वजह से नींद टूटी?", "iop_io", "Kabhi kisi wajah se *neend tooti?", io="knowing", hio="steeple", gap=0.5),
    L("hero", "हाँ sir। रात दो बजे दोस्त का accident हुआ। उसे hospital ले गया, सुबह तक वहीं रुका।", "iop_hero_ecu", "Haan sir. Raat *2 *baje dost ka accident. Hospital le gaya, *subah *tak ruka", "hope", hero="resolve", ghero="no", gap=0.6),
    L("io", "तो असली hobby सोना नहीं... ज़िम्मेदारी है।", "iop_io_ecu", "Toh asli hobby sona nahi... *ZIMMEDARI hai", "hope", io="knowing, happy@0.6", sfx="sparkle@0.6:-9", gap=0.5),
    L("n", "IO hobby से हँसाने वाला नहीं ढूँढता। Hobby के पीछे का इंसान ढूँढता है।", "iop_wide", "IO hobby ke *peeche ka insaan dhoondhta hai", io="calm", hero="relief", gap=0.4),
    ask("तुम्हारी असली hobby क्या है? सच-सच comment करो।", "Tumhari *asli hobby? Sach-sach comment karo 😴👇", "0.5"),
], "PIQ mein hobby: SONA 😴 ... aur phir IO ne ek sawal se pura game palat diya.\n\nIO hobby ke peeche ka insaan dhoondhta hai. Sach bolo, aur uska ek asli kissa ready rakho.\n\nTumhari asli hobby kya hai? Sach-sach comment karo 👇",
     app=("Hobby kya hai?", "Sona, sir.", "Neend kabhi tooti?"), end={"end1": "COMMENT KARO", "end2": "HOBBY", "end3": "Sach-sach batao"},
     piq=["Chest No: 21", "Education: B.A.", "NCC: None", "Hobby: Sleeping", "Sports: Volleyball", "Attempt: 2nd", "Responsibility: None"], hero="cream", io="maroon", wall="blue", big="HOBBY: SONA", top="IO BHI HAS PADA", ref="aspirant-comedy SSB Shorts (Olive soul 17M, Anurag Thakur 4.9M)")

# ---------- TEST (viewer answers in the comments: the comment count is what pushes these) ----------
reel("t4-srt-train-bag", "test", "SRT: 7 second, train mein bag gaya", [
    L("io", "तुम्हारे पास सात second हैं।", "iop_io_ecu", "Tumhare paas *7 *SECOND hain", "tense", io="stern", gio="lens@-0.2", sfx="clock_tick@0.3:-8, clock_tock@0.6:-8", gap=0.4),
    L("n", "Train में आँख खुली। Bag गायब। उसी में ID, पैसे और SSB का call letter।", "iop_board", "Train mein aankh khuli. *BAG *GAYAB | ID, paise aur *call *letter usi mein@0.5", "tense", cue="row1@0.1, row2@0.55", sfx="thunk@0.1:-6, heartbeat@0.7:-6", gap=0.4),
    L("io", "क्या करोगे? Pause करो, और सोचो।", "iop_lens", "Kya karoge? *PAUSE karo, socho", "tense", io="knowing", gio="lens", sfx="clock_tick@0.2:-8, clock_tock@0.4:-8, clock_tick@0.6:-8, clock_tock@0.8:-8", gap=1.2),
    L("hero", "Sir, मैं रोने लगूँगा... फिर घर वापस।", "iop_hero", "Sir, main ro dunga... *phir *ghar *wapas", hero="crushed", hhero="lap", gap=0.45),
    L("io", "Reject.", "iop_io_ecu", "!*REJECT", io="cold", sfx="low_boom@0:-3", music="stop", gap=0.6),
    L("n", "अच्छा जवाब: TTE और RPF को बताया, FIR कराई, board को phone करके बताया, और समय पर पहुँचा।", "iop_board", "TTE + RPF ko bataya@0.1 | *FIR karayi@0.35 | Board ko *phone@0.55 | *Time *par pahuncha@0.8", "hope", cue="row3@0.1, row4@0.35, row5@0.55", sfx="ding@0.1:-10, ding@0.35:-10, ding@0.55:-10, sparkle@0.8:-8", gap=0.4),
    L("io", "SRT में मैं हीरो नहीं ढूँढता। Practical आदमी ढूँढता हूँ।", "iop_io", "SRT mein main *hero nahi... *practical aadmi dhoondhta hoon", io="knowing", hio="steeple", gap=0.4),
    ask("तुम क्या करते? अपना जवाब comment करो, सबसे अच्छा pin होगा।", "Tum kya karte? Apna *jawab comment karo | Best wala *PIN@0.6", "0.45"),
], "SRT: train mein aankh khuli, bag gayab. Usi mein ID, paise aur SSB ka call letter. 7 second. Kya karoge? ⏱️\n\nApna jawab comment karo, sabse achha wala pin hoga 📌\n\n(Practical, short, aur kaam poora: yahi SRT hai.)",
     app=("Bag gayab!", "Main ro dunga...", "REJECT"), end={"end1": "COMMENT KARO", "end2": "JAWAB", "end3": "Best = PIN"},
     board=("SRT: 7 SECOND", "TRAIN MEIN", [["Bag gayab", ""], ["ID + call letter", ""], ["TTE + RPF", ""], ["FIR", ""], ["Board ko phone", ""]]), hero="white", io="olive", wall="teal", big="7 SECOND", top="TRAIN MEIN BAG GAYAB", ref="ssb.arena 'Same sawal do jawab' + SRT test Shorts")

reel("t4-oir-series", "test", "OIR: 10 second mein batao", [
    L("io", "दस second। Series पूरी करो।", "iop_io_ecu", "*10 *SECOND. Series poori karo", "tense", io="stern", gio="lens@-0.2", gap=0.3),
    L("n", "दो, छह, बारह, बीस... अगला?", "iop_board", "*2 · 6 · 12 · 20 · ?", "tense", cue="row1@0.05", sfx="thunk@0.05:-6, clock_tick@0.3:-8, clock_tock@0.5:-8, clock_tick@0.7:-8, clock_tock@0.9:-8", gap=1.4),
    L("hero", "अट्ठाईस sir!", "iop_hero", "!*28 sir!", hero="confident", hhero="fist", gap=0.4),
    L("io", "पक्का?", "iop_io_ecu", "!*PAKKA?", io="doubt", gio="lens@-0.3", music="stop", sfx="low_boom@0.1:-4", gap=0.6),
    L("hero", "जी... मतलब... नहीं पता sir।", "iop_hero_ecu", "Ji... matlab... *nahi *pata sir", "tense", hero="panic", hhero="collar", sfx="heartbeat@0.2:-6", gap=0.5),
    L("n", "देखो। फ़र्क है चार, छह, आठ। अगला फ़र्क दस। तो जवाब, तीस।", "iop_board", "Farq: *4, 6, 8@0.1 | Agla farq *10@0.5 | Jawab: *30@0.8", "hope", cue="row2@0.1, row3@0.5, row4@0.8", sfx="ding@0.1:-10, ding@0.5:-10, sparkle@0.8:-7", gap=0.4),
    L("n", "OIR में speed से पहले, pattern देखना सीखो। Screening यहीं से शुरू होती है।", "iop_wide", "Speed se pehle *pattern dekhna seekho", io="calm", hero="relief", gap=0.35),
    ask("Next: तीन, पाँच, नौ, सत्रह... अगला क्या? Comment करो।", "Next: *3 · 5 · 9 · 17 · ? | Comment karo 👇@0.55", "0.5"),
], "OIR: 2, 6, 12, 20, ? ⏱️ 10 second\n\nJawab 30 (farq 4, 6, 8, 10).\n\nAb tumhari baari: 3, 5, 9, 17, ? Comment karo 👇\n📌 Save karo, screening se pehle kaam aayega.",
     app=("2, 6, 12, 20, ?", "28 sir!", "Pakka?"), end={"end1": "COMMENT KARO", "end2": "3·5·9·17·?", "end3": "Agla number"},
     board=("OIR: 10 SECOND", "SERIES", [["2 · 6 · 12 · 20 · ?", ""], ["Farq 4, 6, 8", ""], ["Agla farq 10", ""], ["Jawab", "30"]]), hero="lilac", io="navy", wall="olive", big="2·6·12·20·?", top="10 SECOND MEIN BATAO", ref="ssb.arena 'OIR: ek sawal pe atakna' (lowest-skip trials) + quiz Shorts")

reel("t4-wat-maut", "test", "WAT: word aaya MAUT", [
    L("io", "पंद्रह second। एक word। पहला sentence जो दिमाग में आए।", "iop_io", "*15 *SECOND. Ek word. *Pehla sentence", "tense", io="stern", hio="pen", hero="nervous", hhero="lap", gap=0.4),
    L("n", "Word है... मौत।", "iop_board", "Word: *MAUT", "tense", cue="row1@0.1", sfx="low_boom@0.1:-3, clock_tick@0.5:-8, clock_tock@0.7:-8, clock_tick@0.9:-8", music="stop", gap=1.4),
    L("hero", "मौत से सब डरते हैं।", "iop_hero", "Maut se *sab *darte hain", hero="nervous", hhero="fidget", gap=0.45),
    L("io", "Psych को क्या दिखा? डर।", "iop_io_ecu", "Psych ko kya dikha? *DARR", io="cold", gio="lens@-0.3", sfx="heartbeat@0.3:-6", gap=0.6),
    L("n", "अब ये पढ़ो। फ़ौजी मौत से नहीं, फ़र्ज़ छोड़ने से डरता है।", "iop_board", "Fauji maut se nahi | *Farz *chhodne se darta hai@0.4", "hope", cue="row2@0.1, row3@0.4", sfx="ding@0.1:-10, sparkle@0.45:-8", gap=0.5),
    L("io", "यही फ़र्क है। Word वही, सोच अलग।", "iop_io", "Word *wahi, soch *alag", io="knowing", hio="steeple", gap=0.4),
    L("n", "WAT में ना उपदेश लिखो, ना डर। अपनी सोच लिखो, जो काम की हो।", "iop_wide", "Na *updesh, na *darr. Kaam ki *soch", io="calm", hero="resolve", gap=0.35),
    ask("Word है: मौत। तुम्हारा पहला sentence? Comment करो।", "Word: *MAUT | Tumhara pehla *sentence? 👇@0.4", "0.45"),
], "WAT: word aaya MAUT. 15 second. Pehla sentence? ⏱️\n\n❌ \"Maut se sab darte hain\"\n✅ \"Fauji maut se nahi, farz chhodne se darta hai\"\n\nTumhara sentence comment karo 👇 Best wale pin honge 📌",
     app=("Word: MAUT", "Sab darte hain", "Psych: DARR"), end={"end1": "COMMENT KARO", "end2": "SENTENCE", "end3": "Word: MAUT"},
     board=("WAT: 15 SECOND", "WORD", [["MAUT", ""], ["Fauji: maut se nahi", ""], ["Farz chhodne se darr", ""]]), hero="girl", io="grey", wall="plum", big="MAUT", top="15 SECOND, PEHLA SENTENCE?", ref="ssb.arena WAT 15-second test idea + psych test Shorts")

# ---------- INFO (save-worthy; the NDA date reel and 'Chintu' got the most saves) ----------
reel("i4-ssb-bag-list", "info", "SSB jaane se pehle bag mein kya?", [
    L("io", "Call letter लाए हो?", "iop_io_ecu", "*Call *letter laaye ho?", "tense", io="stern", gio="lens@-0.2", hero="startled", gap=0.4),
    L("hero", "Sir... वो तो घर पे printer में रह गया।", "iop_hero_ecu", "Sir... wo toh *printer mein reh gaya", "tense", hero="panic", hhero="collar", sfx="heartbeat@0.2:-6, heartbeat@0.6:-6", music="stop", gap=0.6),
    L("n", "ऐसी गलती से पाँच दिन शुरू होने से पहले ही खत्म हो सकते हैं। Save करो ये list।", "iop_wide", "Aisi galti, aur 5 din *shuru hone se pehle khatam | *SAVE karo@0.7", io="unimpressed", hero="crushed", gap=0.35),
    L("n", "एक। Call letter, और उसमें माँगे गए सारे papers।", "iop_board", "*1. Call letter + maange gaye papers", "hope", cue="row1@0.05", sfx="ding@0.05:-9", gap=0.3),
    L("n", "दो। Original marksheets, और उनकी photocopies।", "iop_board", "*2. Original marksheets + photocopies", "hope", cue="row2@0.05", sfx="ding@0.05:-9", gap=0.3),
    L("n", "तीन। Photo ID, और passport size photos।", "iop_board", "*3. Photo ID + passport photos", "hope", cue="row3@0.05", sfx="ding@0.05:-9", gap=0.3),
    L("n", "चार। Sports shoes और track suit, GTO के लिए।", "iop_board", "*4. Sports shoes + track suit (GTO)", "hope", cue="row4@0.05", sfx="ding@0.05:-9", gap=0.3),
    L("n", "पाँच। एक formal dress, interview और conference के लिए।", "iop_board", "*5. Formal dress (interview + conference)", "hope", cue="row5@0.05", sfx="ding@0.05:-9", gap=0.4),
    L("io", "और सबसे ज़रूरी... अपना असली रूप। वो घर मत छोड़ना।", "iop_io", "Aur sabse zaroori... *apna *asli *roop", "hope", io="knowing, happy@0.6", hio="open", gap=0.4),
    ask("SSB जा रहे दोस्त को भेजो। और बताओ, तुम्हारा SSB कब है?", "SSB ja rahe *dost ko bhejo | Tumhara SSB *kab hai? 👇@0.55", "0.5"),
], "SSB jaane se pehle bag mein kya? 🎒 Save karo 📌\n\n1. Call letter + usme maange gaye saare papers\n2. Original marksheets + photocopies\n3. Photo ID + passport size photos\n4. Sports shoes + track suit (GTO)\n5. Formal dress (interview + conference)\n\nCall letter ki list hi final hai, use zaroor padho.\nSSB jaa rahe dost ko bhejo 👇",
     app=("Call letter?", "Printer mein...", "5 din khatam?"), end={"end1": "COMMENT KARO", "end2": "SSB DATE", "end3": "Kab hai tumhara?"},
     board=("SSB BAG LIST", "SAVE KARO", [["Call letter + papers", ""], ["Marksheets + copies", ""], ["ID + photos", ""], ["Shoes + track suit", ""], ["Formal dress", ""]]), hero="blue", io="olive", wall="teal", big="BAG LIST", top="CALL LETTER BHOOL GAYA?", ref="ssb.arena NDA 2 2027 date reel (most saves) + checklist Shorts")

reel("i4-olq-4-factors", "info", "15 OLQ, sirf 4 group", [
    L("io", "पंद्रह OLQ के नाम याद हैं?", "iop_io", "*15 *OLQ ke naam yaad hain?", io="stern, ask@0.6", hero="nervous", hio="pen", hhero="lap", gap=0.4),
    L("hero", "Sir... leadership... और... courage?", "iop_hero", "Sir... leadership... aur... *courage?", hero="doubtself", hhero="fidget", gap=0.5),
    L("io", "रटो मत। चार group में समझो।", "iop_io_ecu", "Rato mat. *4 *GROUP mein samjho", io="knowing", gio="lens@-0.3", sfx="thunk@0.5:-6", gap=0.45),
    L("n", "एक। सोच। Planning और organising। दिमाग कैसे चलता है।", "iop_board", "*1. Planning & organising | Dimaag kaise chalta hai@0.5", "hope", cue="row1@0.05", sfx="ding@0.05:-9", gap=0.3),
    L("n", "दो। लोगों के साथ। Social adjustment।", "iop_board", "*2. Social adjustment | Logon ke saath@0.5", "hope", cue="row2@0.05", sfx="ding@0.05:-9", gap=0.3),
    L("n", "तीन। लोगों पर असर। Social effectiveness।", "iop_board", "*3. Social effectiveness | Logon par asar@0.5", "hope", cue="row3@0.05", sfx="ding@0.05:-9", gap=0.3),
    L("n", "चार। Dynamic। फ़ैसला, हिम्मत, stamina।", "iop_board", "*4. Dynamic | Faisla, himmat, stamina@0.4", "hope", cue="row4@0.05", sfx="ding@0.05:-9", gap=0.45),
    L("io", "हर test इन्हीं चार को देखता है। Psych, GTO, और मैं भी।", "iop_io", "Har test inhi *4 ko dekhta hai", io="knowing", hio="steeple", gap=0.4),
    ask("तुम्हारा सबसे कमज़ोर group कौन सा? एक से चार, comment करो।", "Tumhara *kamzor group? *1 *se *4, comment karo 👇", "0.5"),
], "15 OLQ ratne ki zaroorat nahi. 4 group mein samjho 📌\n\n1. Planning & organising (dimaag kaise chalta hai)\n2. Social adjustment (logon ke saath)\n3. Social effectiveness (logon par asar)\n4. Dynamic (faisla, himmat, stamina)\n\nPsych, GTO aur IO, teeno inhi ko dekhte hain.\nTumhara kamzor group? 1 se 4 comment karo 👇",
     app=("15 OLQ yaad?", "Leadership...?", "4 group samjho"), end={"end1": "COMMENT KARO", "end2": "1 se 4", "end3": "Kamzor group?"},
     board=("15 OLQ = 4 GROUP", "SAVE KARO", [["Planning, organising", ""], ["Social adjustment", ""], ["Social effectiveness", ""], ["Dynamic", ""]]), hero="mint", io="maroon", wall="blue", big="4 GROUP", top="15 OLQ RATNE KI ZAROORAT NAHI", ref="ssb.arena '5 din' info reels + SSBCrack tips (1.2M)")

reel("i4-rapid-fire", "info", "Rapid fire: 8 sawal, ek saans", [
    L("io", "School, college, दोस्त, teachers, घर, ज़िम्मेदारी, खेल, और future। सब बताओ।", "iop_io_ecu", "School, college, dost, teachers, ghar, zimmedari, khel, *future. *SAB *BATAO", "tense", io="stern", gio="lens@-0.2", sfx="whoosh_long@0:-10", gap=0.5),
    L("hero", "Sir... पहला सवाल क्या था?", "iop_hero_ecu", "Sir... *pehla sawal kya tha?", "tense", hero="dizzy", hhero="collar", music="stop", sfx="low_boom@0.2:-4", gap=0.6),
    L("n", "Rapid fire में IO memory नहीं, तुम्हारा दिमाग का order देखता है।", "iop_wide", "IO memory nahi, dimaag ka *ORDER dekhta hai", io="knowing", hero="crushed", gap=0.35),
    L("n", "Trick एक। सवाल सुनते हुए, उँगलियों पे गिनो।", "iop_board", "*1. Ungliyon pe gino", "hope", cue="row1@0.05", sfx="ding@0.05:-9", gap=0.3),
    L("n", "Trick दो। उसी order में जवाब दो।", "iop_board", "*2. Usi *order mein jawab", "hope", cue="row2@0.05", sfx="ding@0.05:-9", gap=0.3),
    L("n", "Trick तीन। हर जवाब दो-तीन line। लंबी कहानी नहीं।", "iop_board", "*3. Har jawab *2-3 *line", "hope", cue="row3@0.05", sfx="ding@0.05:-9", gap=0.3),
    L("n", "और कोई सवाल छूट जाए, तो खुद बोलो, sir, एक सवाल रह गया।", "iop_board", "Chhoot jaaye? Bolo: *\"Sir, ek sawal reh gaya\"", "hope", cue="row4@0.05", sfx="sparkle@0.5:-8", gap=0.45),
    L("io", "ईमानदारी, याद रखने से बड़ी चीज़ है।", "iop_io", "*Imaandaari, yaad rakhne se badi cheez hai", "hope", io="knowing, happy@0.5", hio="open", gap=0.4),
    pro("Rapid fire की practice, AI IO के साथ? Comment करो PRO!", "Rapid fire practice *AI *IO ke saath? *PRO", "0.6"),
], "Rapid fire: 8 sawal, ek saans 😵\n\n1. Sunte hue ungliyon pe gino\n2. Usi order mein jawab do\n3. Har jawab 2-3 line\n4. Chhoot jaaye toh khud bolo: \"Sir, ek sawal reh gaya\"\n\n📌 Save karo. Practice ke liye comment karo PRO, link DM mein.",
     app=("8 sawal!", "Pehla kya tha?", "Order dekho"), board=("RAPID FIRE", "4 TRICKS", [["Ungliyon pe gino", ""], ["Usi order mein", ""], ["2-3 line", ""], ["\"Ek sawal reh gaya\"", ""]]),
     hero="white", io="navy", wall="rust", big="8 SAWAL", top="IO KA RAPID FIRE", ref="Warriors Defence Academy interview Shorts (431K) + Centurion 'Mock Interview Secrets' 2.8M")

# ---------- MYTH vs FACT ----------
reel("m4-english-reject", "myth", "English nahi aati toh reject?", [
    L("hero", "Sir, मेरी English कमज़ोर है। मैं तो reject हो जाऊँगा ना?", "iop_hero", "Sir, meri *English kamzor hai. *Reject ho jaunga na?", hero="nervous", hhero="fidget", gap=0.45),
    L("io", "किसने कहा?", "iop_io_ecu", "!*KISNE kaha?", io="doubt", gio="lens@-0.2", sfx="thunk@0.1:-5", gap=0.5),
    L("n", "Myth। English नहीं तो SSB नहीं।", "iop_board", "MYTH ❌ | English nahi toh *SSB *nahi@0.3", "tense", cue="row1@0.05", sfx="low_boom@0.05:-4", gap=0.4),
    L("n", "Fact। Interview में हिंदी में भी बात कर सकते हो, बस पहले पूछ लो।", "iop_board", "FACT ✅ | Interview *Hindi mein bhi@0.3 | Bas *pehle *pooch lo@0.7", "hope", cue="row2@0.05, row3@0.7", sfx="ding@0.05:-8, ding@0.7:-9", gap=0.45),
    L("io", "मुझे grammar नहीं, तुम्हारी सोच समझनी है।", "iop_io", "Mujhe *grammar nahi, tumhari *soch samajhni hai", io="knowing", hio="open", gap=0.4),
    L("hero", "तो sir, मैं हिंदी में बोलूँ?", "iop_hero", "Toh sir, main *Hindi mein bolun?", "hope", hero="relief", hhero="lap", gap=0.4),
    L("io", "बोलो। और साफ़ बोलो।", "iop_io_ecu", "Bolo. Aur *SAAF bolo", "happy", io="happy", gio="lens@-0.2", sfx="sparkle@0.4:-8", gap=0.45),
    L("n", "पर written tests, जैसे OIR और कुछ psych, ज़्यादातर English में होते हैं। तो basic English पढ़ना ज़रूरी है।", "iop_wide", "Par OIR aur kuch tests *English mein | *Basic English padhna zaroori@0.6", io="calm", hero="resolve", gap=0.35),
    ask("ये उस दोस्त को भेजो जो English की वजह से SSB का form नहीं भरता।", "Us *dost ko bhejo jo *English ki wajah se form nahi bharta", "0.5"),
], "Myth ❌ English nahi toh SSB nahi\nFact ✅ Interview Hindi mein bhi ho sakta hai, bas IO se pehle pooch lo. IO ko grammar nahi, tumhari soch samajhni hai.\n\nPar OIR aur kuch written tests English mein hote hain, toh basic English padhna zaroori hai.\n\nUs dost ko bhejo jo English ke darr se form nahi bharta 👇",
     app=("English kamzor?", "Reject?", "Hindi bhi chalegi"), end={"end1": "SHARE KARO", "end2": "DOST KO", "end3": "English wala darr"},
     board=("MYTH vs FACT", "ENGLISH", [["English zaroori?", "❌"], ["Hindi bhi chalegi", "✅"], ["Pehle pooch lo", ""]]), hero="cream", io="olive", wall="plum", big="ENGLISH?", top="ENGLISH NAHI AATI = REJECT?", ref="Defence Pathshala 'SSB me reject kyu hote hain' 94K + myth-buster Shorts")

reel("m4-gd-zyada-bolo", "myth", "GD mein sabse zyada bolo?", [
    L("hero", "GD में सबसे ज़्यादा बोलूँगा, तो पक्का select।", "iop_hero", "GD mein *sabse *zyada bolunga, toh pakka select", "happy", hero="confident", hhero="fist", gap=0.4),
    L("io", "और सुनेगा कौन?", "iop_io_ecu", "!Aur *SUNEGA kaun?", io="cold", gio="lens@-0.2", music="stop", sfx="low_boom@0.1:-4", gap=0.6),
    L("n", "Myth। जो सबसे ज़्यादा बोले, वो leader।", "iop_board", "MYTH ❌ | Sabse zyada bolo = *leader@0.4", "tense", cue="row1@0.05", sfx="low_boom@0.05:-5", gap=0.35),
    L("n", "Fact। GTO देखता है, तुम्हारी बात पे group आगे बढ़ा या नहीं।", "iop_board", "FACT ✅ | Tumhari baat pe *group *aage badha?@0.3", "hope", cue="row2@0.05", sfx="ding@0.05:-8", gap=0.4),
    L("n", "तीन चीज़ें। सही समय पे entry। दूसरों की बात जोड़ो। और end में summary।", "iop_board", "Sahi time pe *entry@0.2 | Doosron ki baat *jodo@0.5 | End mein *summary@0.8", "hope", cue="row3@0.2, row4@0.5, row5@0.8", sfx="ding@0.2:-10, ding@0.5:-10, ding@0.8:-9", gap=0.45),
    L("io", "चिल्लाने वाला दिखता है। पर याद, समझाने वाला रहता है।", "iop_io", "Chillane wala *dikhta hai. Samjhane wala *yaad *rehta hai", io="knowing", hio="steeple", gap=0.4),
    L("hero", "तो sir, कम बोलूँ?", "iop_hero", "Toh sir, *kam bolun?", hero="doubtself", hhero="lap", gap=0.4),
    L("io", "कम नहीं। काम का बोलो।", "iop_io_ecu", "Kam nahi. *KAAM *KA bolo", "happy", io="happy", gio="lens@-0.2", sfx="sparkle@0.4:-8", gap=0.45),
    ask("तुम GD में कैसे हो? Fish market वाले, या silent? Comment करो।", "GD mein tum kaun? *Fish *market ya *silent? 👇", "0.5"),
], "Myth ❌ GD mein sabse zyada bolo = select\nFact ✅ GTO dekhta hai: tumhari baat pe group aage badha ya nahi\n\n1. Sahi time pe entry\n2. Doosron ki baat jodo\n3. End mein summary\n\nKam nahi, KAAM KA bolo 🎯\nTum GD mein kaun ho: fish market ya silent? 👇",
     app=("Sabse zyada bolunga", "Sunega kaun?", "Kaam ka bolo"), end={"end1": "COMMENT KARO", "end2": "GD MEIN TUM?", "end3": "Fish market/silent"},
     board=("MYTH vs FACT", "GD", [["Zyada bolo?", "❌"], ["Group aage badha?", "✅"], ["Sahi time entry", ""], ["Baat jodo", ""], ["Summary", ""]]), hero="lilac", io="grey", wall="olive", big="GD", top="ZYADA BOLO = SELECT?", ref="ssb.arena 'GD: sorry to interrupt' (20K, main page)")

# ---------- DRAMA (IO scene with a turn; the 'Command task' and 'Result' reels did best on the main page) ----------
reel("d4-papa-kya-karte", "drama", "IO: papa kya karte hain?", [
    L("io", "पापा क्या करते हैं?", "iop_io", "*Papa kya karte hain?", io="calm, ask@0.5", hero="nervous", hio="pen", hhero="lap", gap=0.4),
    L("hero", "Sir... business है।", "iop_hero", "Sir... *business hai", hero="nervous, doubtself@0.5", ghero="no", hhero="fidget", gap=0.5),
    L("io", "कौन सा business?", "iop_io_ecu", "!*KAUNSA business?", io="doubt", gio="lens@-0.2", sfx="low_boom@0.1:-5", gap=0.6),
    L("hero", "Sir... वो... खेती है। गाँव में।", "iop_hero_ecu", "Sir... wo... *kheti hai. Gaon mein", "tense", hero="crushed", ghero="no", music="stop", sfx="heartbeat@0.3:-6, heartbeat@0.7:-6", gap=0.7),
    L("io", "तो पहले business क्यों बोला?", "iop_io", "Toh pehle *business kyun bola?", "tense", io="cold", hio="steeple", gap=0.6),
    L("hero", "Sir... शर्म आती थी। पर अब नहीं। उन्हीं की मेहनत से यहाँ बैठा हूँ।", "iop_hero_ecu", "Sir... sharam aati thi. *Ab nahi. Unki *mehnat se yahan baitha hoon", "hope", hero="resolve", ghero="lens@0.5", gap=0.7),
    L("io", "यही बात पहले बोलते, तो और अच्छा लगता।", "iop_io_ecu", "Yahi baat *pehle bolte, toh aur accha lagta", "hope", io="knowing, happy@0.6", sfx="sparkle@0.6:-9", gap=0.5),
    L("n", "IO झूठ एक second में पकड़ता है। और सच, उससे भी जल्दी इज़्ज़त कमाता है।", "iop_wide", "Jhooth *1 *second mein pakda jaata hai | Sach *izzat kamata hai@0.55", io="calm", hero="relief", gap=0.4),
    ask("अपने पापा के काम पे गर्व है? एक ❤️ comment करो।", "Papa ke kaam pe *garv hai? Ek *❤️ comment karo", "0.5"),
], "IO: \"Papa kya karte hain?\"\nMain: \"Sir... business.\" 😶\n\nIO jhooth ek second mein pakadta hai. Aur sach usse bhi jaldi izzat kamata hai.\n\nApne papa ke kaam pe garv hai? Ek ❤️ comment karo 👇",
     app=("Papa kya karte?", "Business... sir", "Kaunsa business?"), end={"end1": "COMMENT KARO", "end2": "❤️", "end3": "Papa pe garv"},
     piq=["Chest No: 33", "Father: Farmer", "Education: B.Sc Agri", "Hobby: Running", "Sports: Kho-kho", "Attempt: 1st", "Responsibility: Farm work"], hero="blue", io="maroon", wall="rust", big="PAPA?", top="IO NE PAKDA JHOOTH", ref="WDA 'Eye Opener Interview of Recommended Candidate' 431K")

reel("d4-dost-ya-mission", "drama", "Dost bachaoge ya mission?", [
    L("io", "Mission पे हो। Time दस minute। और तुम्हारा दोस्त घायल पड़ा है।", "iop_io_ecu", "Mission pe ho. *10 *minute. Aur *dost *ghayal", "tense", io="stern", gio="lens@-0.2", sfx="clock_tick@0.6:-8, clock_tock@0.8:-8", gap=0.5),
    L("io", "दोस्त या mission?", "iop_io_ecu", "!*DOST ya *MISSION?", "tense", io="cold", gio="lens", music="stop", sfx="low_boom@0.1:-3", gap=0.8),
    L("hero", "दोस्त sir! दोस्त को कभी नहीं छोड़ूँगा!", "iop_hero", "*DOST sir! Kabhi nahi chhodunga!", hero="confident", hhero="fist", gap=0.45),
    L("io", "और mission fail। सौ लोग खतरे में।", "iop_io", "Aur mission *fail. *100 *log khatre mein", "tense", io="cold", hio="steeple", sfx="heartbeat@0.3:-6, heartbeat@0.7:-6", gap=0.6),
    L("hero", "तो... mission?", "iop_hero_ecu", "Toh... *mission?", hero="panic", hhero="collar", gap=0.5),
    L("io", "और दोस्त को छोड़ दोगे?", "iop_io_ecu", "Aur dost ko *chhod doge?", io="doubt", gio="lens@-0.3", gap=0.6),
    L("n", "ये trap है। IO या-या नहीं, तीसरा रास्ता सुनना चाहता है।", "iop_wide", "Ye *trap hai. IO *teesra *raasta sunna chahta hai", io="knowing", hero="crushed", gap=0.35),
    L("n", "First aid दो। Radio पे location बताओ। एक साथी को दोस्त के पास छोड़ो। और mission पूरा करो।", "iop_board", "*First aid@0.05 | Radio pe *location@0.3 | Ek *saathi paas chhodo@0.55 | *Mission poora@0.8", "hope", cue="row1@0.05, row2@0.3, row3@0.55, row4@0.8", sfx="ding@0.05:-10, ding@0.3:-10, ding@0.55:-10, sparkle@0.8:-8", gap=0.45),
    L("io", "Officer चुनता नहीं। दोनों को संभालता है।", "iop_io", "Officer *chunta nahi. *Dono ko sambhalta hai", "hope", io="knowing, happy@0.5", hio="open", gap=0.4),
    ask("तुम्हारा जवाब क्या होता? Comment करो।", "Tumhara *jawab kya hota? Comment karo 👇", "0.4"),
], "IO: \"Dost ya mission?\" 😳\n\nYe trap hai. Officer chunta nahi, dono ko sambhalta hai:\n1. First aid\n2. Radio pe location\n3. Ek saathi dost ke paas\n4. Mission poora\n\nTumhara jawab kya hota? Comment karo 👇",
     app=("Dost ya mission?", "Dost, sir!", "Mission fail?"), end={"end1": "COMMENT KARO", "end2": "JAWAB", "end3": "Dost ya mission?"},
     board=("TEESRA RAASTA", "OFFICER JAISE", [["First aid", ""], ["Radio pe location", ""], ["Saathi paas chhodo", ""], ["Mission poora", ""]]), hero="mint", io="olive", wall="teal", big="DOST YA MISSION?", top="IO KA SABSE BADA TRAP", ref="ssb.arena 'Command task: kamzor saathi' (35K, main page) + WDA trap Shorts")

# ---------- STORY (feelings; 'Result ke 10 second' was a top main-page reel) ----------
reel("s4-chautha-attempt", "story", "Chautha attempt", [
    L("io", "ये तुम्हारा चौथा attempt है। अब भी क्यों आए?", "iop_io", "Ye tumhara *4th *attempt hai. Ab bhi *kyun aaye?", io="stern, ask@0.6", hero="nervous", gio="file, no@0.6", hio="pen", hhero="lap", gap=0.5),
    L("hero", "Sir, पहली बार डर था। दूसरी बार attitude। तीसरी बार, बस बहाने।", "iop_hero", "Pehli baar *darr. Doosri baar *attitude. Teesri baar *bahane", hero="resolve", hhero="lap", gap=0.5),
    L("io", "और इस बार?", "iop_io_ecu", "!Aur *IS *BAAR?", io="doubt", gio="lens@-0.2", music="stop", sfx="low_boom@0.1:-4", gap=0.7),
    L("hero", "इस बार sir, मैं वही हूँ जो हूँ। कुछ छुपाने को नहीं।", "iop_hero_ecu", "Is baar main *wahi *hoon jo hoon. Kuch *chhupane ko nahi", "hope", hero="resolve, confident@0.6", ghero="lens@0.5", gap=0.7),
    L("io", "Select ना हुए तो?", "iop_io", "Select *na hue toh?", "tense", io="cold", hio="steeple", sfx="heartbeat@0.3:-6", gap=0.6),
    L("hero", "तो पाँचवीं बार, sir। पर इस बार हार नहीं, सीख लेकर जाऊँगा।", "iop_hero_ecu", "Toh *5th baar sir. Haar nahi, *seekh lekar jaunga", "hope", hero="resolve", gap=0.6),
    L("n", "IO ने file बंद की। और पहली बार, मुस्कुराया।", "iop_io_ecu", "IO ne file band ki... aur pehli baar *muskuraya", "hope", io="knowing, happy@0.5", hio="desk", sfx="paper_slap@0.1:-8, sparkle@0.6:-9", gap=0.5),
    L("n", "Attempt की गिनती से कुछ नहीं होता। हर बार क्या बदला, वो मायने रखता है।", "iop_wide", "Ginti nahi... *har *baar kya badla, wo maayne rakhta hai", io="happy", hero="relief", gap=0.4),
    ask("तुम्हारा कौन सा attempt है? Number comment करो। हम साथ हैं।", "Tumhara *kaunsa attempt? Number comment karo 🇮🇳", "0.5"),
], "4th attempt. IO: \"Ab bhi kyun aaye?\" 🥹\n\nAttempt ki ginti se kuch nahi hota. Har baar kya badla, wo maayne rakhta hai.\n\nTumhara kaunsa attempt hai? Number comment karo. Hum saath hain 🇮🇳",
     app=("4th attempt?", "Is baar main wahi...", "Select na hue toh?"), end={"end1": "COMMENT KARO", "end2": "ATTEMPT NO.", "end3": "Hum saath hain"},
     piq=["Chest No: 7", "Education: B.Com", "Attempt: 4th", "Previous: CHD, CHD, CHD", "Hobby: Running", "Sports: Football", "Responsibility: Family shop"], hero="white", io="navy", wall="plum", big="4th ATTEMPT", top="IO: AB BHI KYUN AAYE?", ref="ssb.arena 'Result ke 10 second' (31K, main page) + Anurag Thakur 'SSB next time de dunga' 4.9M")

for name, y, ref in R:
    d = os.path.join(OUT, name); os.makedirs(d, exist_ok=True)
    if OUT.rstrip("/").endswith("voice_jobs"):
        y = {"voice": y["voice"], "cast": y["cast"], "lines": [{k: l[k] for k in ("who", "say") if k in l} for l in y["lines"]]}
    with open(os.path.join(d, "reel.yaml"), "w", encoding="utf-8") as f:
        f.write(f"# Built on: {ref}. Type: {y.get('type', '')}. Generated by tools/batches/batch4_gen.py\n"); yaml.safe_dump(y, f, allow_unicode=True, sort_keys=False, width=1000)
print(len(R), "reels,", sum(len(y["lines"]) for _, y, _ in R), "lines")
