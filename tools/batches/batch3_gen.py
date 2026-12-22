"""Batch 3 (22 Dec 2026): 10 reels in the 2D-characters-in-3D-IO-room style, each built on one viral reel of the SSB niche.
python tools/batches/batch3_gen.py reels        -> reels/v2d-*/reel.yaml (manual: true, started by hand once the voices are checked)
python tools/batches/batch3_gen.py voice_jobs   -> voice only"""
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


def reel(name, title, lines, caption, app=None, end=None, board=None, piq=None, hero="blue", io="navy", wall="teal", big=None, top=None, ref="", frame=60, voice="Achird"):
    a = dict(APP); a.update(dict(zip(("q1", "a1", "q2"), app or ("Apne baare mein batao", "Sir...", "Aur?")))); a.update(end or {})
    t = {"app": a, "look": {"wall": WALL[wall][0], "curtain": WALL[wall][1], "hero": HEROES[hero], "io": IOS[io]}}
    if board: t["boardTitle"], t["boardSub"], t["roll"] = board
    if piq: t["piq"] = piq
    R.append((name, {"title": title, "manual": True, "voice": "Sadaltager", "tempo": 1.08, "hold": 1.6, "cast": {"io": {"voice": "Charon"}, "hero": {"voice": voice}},
                     "cover": {"frame": frame, "top": top, "big": big, "sub": "SSB ARENA"}, "caption": caption + "\n\n" + TAGS, "texts": {"iop": t}, "lines": lines}, ref))


# 1. Warriors Defence Academy Short "Eye Opener Interview of Recommended Candidate" (687K): an honest candidate turns a weak point around
reel("v2d-58-percent", "IO: 12th mein sirf 58%?", [
    L("io", "बारहवीं में सिर्फ अट्ठावन percent?", "iop_io", "12th mein sirf *58%?", io="stern, doubt@0.6", hero="neutral", hio="pen", hhero="lap", gap=0.5),
    L("hero", "जी sir. साल भर cricket खेला। गलती मेरी थी।", "iop_hero", "Ji sir. Saal bhar cricket khela. *Galti *meri *thi", hero="nervous, resolve@0.6", hhero="fidget, lap@0.6", gap=0.5),
    L("io", "कोई बहाना नहीं?", "iop_io_ecu", "!Koi *BAHANA nahi?", "tense", io="doubt@-0.2", gio="lens@-0.4", sfx="low_boom@0.1:-5", gap=0.6),
    L("hero", "नहीं sir. उसके बाद रोज़ पाँच घंटे पढ़ा। Graduation में चौहत्तर percent.", "iop_hero", "Nahi sir. Roz *5 *ghante padha. Graduation mein *74%", hero="resolve, confident@0.7", hhero="open@0.3, lap@1", gap=0.5),
    L("io", "पर मेरे सामने तो अट्ठावन वाला लड़का बैठा है।", "iop_over_hero", "Par mere saamne toh *58 *wala ladka baitha hai", "tense", io="cold@-0.1", hio="steeple@-0.3", sfx="heartbeat@0.5:-6, heartbeat@1:-6", gap=0.7),
    L("hero", "नहीं sir. आपके सामने वो लड़का है, जो अट्ठावन से चौहत्तर पहुँचा।", "iop_hero_ecu", "Nahi sir. Aapke saamne wo ladka hai jo *58 *se *74 pahuncha", "hope", hero="resolve, confident@0.5", ghero="no", gap=0.7),
    L("n", "और IO मुस्कुरा दिया।", "iop_io_ecu", "Aur IO *muskura *diya", "hope", io="cold, knowing@0.4", hio="desk", sfx="sparkle@0.6:-9", gap=0.4),
    L("n", "कम marks से कोई reject नहीं होता। बहानों से होता है।", "iop_wide", "Kam marks se koi reject nahi hota. *BAHANON *se hota hai", io="calm", hero="relief", gap=0.35),
    L("n", "याद रखो। गलती मानो। क्या बदला, बताओ। और proof दो।", "iop_board", "Galti maano@0.2 | Kya *badla, batao@0.45 | Aur *proof do@0.78", "hope", cue="row1@0.2, row2@0.45, row3@0.78", sfx="ding@0.2:-10, ding@0.45:-10, ding@0.78:-8", gap=0.4),
    L("n", "तुम्हारा weak point क्या है? Practice करनी है, तो comment करो PRO।", "iop_phone", "Tumhara *weak *point kya hai? | Comment karo *PRO@0.7", "happy", io="calm", cue="end@0.62", sfx="sparkle@0.7:-7, thunk@0.75:-6"),
], "12th mein 58%... aur IO ne wahi pakad liya. 😳\n\nKam marks reject nahi karwate, bahane karwate hain.\n📌 Formula: galti maano, kya badla batao, proof do.\n\nTumhara weak point kya hai? Comment karo 👇\nAI IO se practice karni hai toh PRO likho, link DM mein.",
     board=("KAMZORI KA JAWAB", "3 STEPS", [["Galti maano", ""], ["Kya badla batao", ""], ["Proof do", ""], ["Bahana mat do", "✗"], ["Rona mat", "✗"]]), hero="cream", io="olive", wall="blue", big="58%?", top="IO NE MARKSHEET PAKAD LI", ref="WDA Eye Opener Interview, 687K")

# 2. @ssb.arena "SSB DAY 1" animation (381K): the five days from the inside
reel("v2d-5-din", "SSB ke 5 din: sabse mushkil kaunsa?", [
    L("io", "SSB के पाँच दिन। सबसे मुश्किल कौन सा?", "iop_io", "SSB ke *5 *DIN. Sabse mushkil kaunsa?", io="stern, ask@0.5", hero="neutral", hio="steeple", hhero="lap", gap=0.5),
    L("hero", "Sir... interview वाला?", "iop_hero", "Sir... *interview wala?", hero="nervous, doubtself@0.6", hhero="fidget", gap=0.45),
    L("io", "गलत।", "iop_io_ecu", "!*GALAT", "tense", io="cold@-0.3, knowing@1.1", gio="lens@-0.4", sfx="low_boom@0:-3", gap=0.6),
    L("n", "Day one. Screening. अक्सर आधे से ज़्यादा लड़के, इसी शाम घर।", "iop_board", "*DAY *1. Screening | Aksar *aadhe *se *zyada ladke isi shaam ghar@0.38", "tense", cue="row1@0.05", sfx="thunk@0.05:-6", gap=0.3),
    L("n", "Day two. Psych. पंद्रह second में एक word, एक sentence।", "iop_board", "*DAY *2. Psych | *15 *second, ek word, ek sentence@0.38", "tense", cue="row2@0.05", sfx="thunk@0.05:-6, clock_tick@0.5:-9, clock_tock@0.65:-9, clock_tick@0.8:-9", gap=0.3),
    L("n", "फिर GTO के tasks, और उसी बीच तुम्हारा interview।", "iop_board", "Phir *GTO tasks, aur usi beech tumhara *interview", cue="row3@0.1, row4@0.6", sfx="thunk@0.1:-6, thunk@0.6:-6", gap=0.3),
    L("n", "Day five. Conference. सारे officers सामने, और कुर्सी पर अकेले तुम।", "iop_board", "*DAY *5. Conference | Saare officers saamne, aur *akele *tum@0.42", "tense", cue="row5@0.05", sfx="thunk@0.05:-6, heartbeat@0.6:-6, heartbeat@0.9:-6", gap=0.5),
    L("hero", "तो sir... सबसे मुश्किल कौन सा?", "iop_hero", "Toh sir... sabse *mushkil kaunsa?", hero="nervous", hhero="fidget", gap=0.6),
    L("io", "वो... जो तुम वहाँ पहली बार दोगे।", "iop_io_ecu", "Wo... jo tum wahan *PEHLI *BAAR doge", "tense", io="knowing@-0.2, cold@0.8", gio="lens@-0.3", sfx="low_boom@0.9:-5", gap=0.7),
    L("n", "तुम्हें किस दिन से डर लगता है? एक से पाँच, number comment करो।", "iop_phone", "Tumhe kis din se *darr lagta hai? | *1 *se *5, number comment karo@0.5", "happy", io="calm", cue="end@0.5", sfx="sparkle@0.55:-7"),
], "SSB ke 5 din: sabse mushkil kaunsa? 🇮🇳\n\nDay 1 Screening\nDay 2 Psych\nDay 3-4 GTO + Interview\nDay 5 Conference\n\n📌 Save kar lo. Tumhe kis din se darr lagta hai? 1 se 5, number comment karo 👇",
     end={"end2": "1 se 5", "end3": "Kaunsa din sabse mushkil?"}, board=("SSB KE 5 DIN", "KAUNSA MUSHKIL?", [["Screening", "D1"], ["Psych test", "D2"], ["GTO tasks", "D3"], ["GTO + interview", "D4"], ["Conference", "D5"]]), hero="white", io="navy", wall="teal", big="5 DIN", top="SABSE MUSHKIL DIN KAUNSA?", ref="ssb.arena SSB DAY 1, 381K")

# 3. @ssb.arena "The Interview: SSB day 3" (304K): a full interview scene with a turn
reel("v2d-friendly-io", "IO friendly tha... wahi trap tha", [
    L("io", "अरे relax. घर जैसा समझो।", "iop_io", "Arey *relax. Ghar jaisa samjho", io="knowing", hero="nervous, relief@0.8", hio="open", hhero="lap", gap=0.4),
    L("io", "College में bunk मारते थे?", "iop_io_ecu", "College mein *BUNK maarte the?", io="knowing", gap=0.4),
    L("hero", "हाँ sir! हर हफ्ते! Attendance तो दोस्त लगा देता था!", "iop_hero", "Haan sir! *Har *hafte! Attendance toh *dost laga deta tha!", "happy", hero="confident", hhero="open, lap@1", gap=0.6, maxgap=0.2),
    L("io", "अच्छा... मतलब, दोस्त से झूठ बुलवाया।", "iop_io_ecu", "Achha... matlab dost se *JHOOTH *bulwaya", "tense", io="knowing, cold@0.35", gio="lens@-0.3", music="stop", sfx="low_boom@0.4:-3", gap=0.7),
    L("hero", "नहीं sir... वो... मतलब...", "iop_hero_ecu", "Nahi sir... wo... *matlab...", "tense", hero="startled@-0.1, panic@0.5", hhero="fidget", sfx="heartbeat@0.1:-5, heartbeat@0.5:-5, heartbeat@0.9:-5", gap=0.5),
    L("n", "IO friendly था। और वही trap था।", "iop_io_desk", "IO *friendly tha. Aur wahi *TRAP tha", "shock", io="unimpressed", hero="crushed", hio="desk", cue="file@0.6", sfx="paper_slap@0.8:0, thunk@0.82:-3", gap=0.5),
    L("n", "सही जवाब सुनो।", "iop_wide", "*Sahi *jawab suno", "hope", hero="neutral", io="calm", sfx="ding@0.5:-8", gap=0.3),
    L("hero", "Sir, first year में मारे थे। Attendance short हुई, तब समझ आया। उसके बाद नहीं।", "iop_hero", "Sir, first year mein maare the. Attendance short hui, tab *samajh *aaya. Uske baad *nahi", "hope", hero="resolve, confident@0.7", hhero="lap", gap=0.45),
    L("n", "सच बोलो। पर गलती पर गर्व मत करो।", "iop_io", "*SACH bolo. Par galti par *garv mat karo", io="calm, knowing@0.8", hio="desk", gap=0.35),
    pitch(),
    pro("ये trap झेलना है? Comment करो PRO!", "Ye trap jhelna hai? Comment karo *PRO", "0.5"),
], "IO jitna friendly, trap utna bada. 😶\n\n\"College mein bunk maarte the?\" Ek hasi mein candidate ne sab bol diya.\n📌 Rule: sach bolo, par galti par garv mat karo. Batao kya seekha.\n\nComment karo PRO, link DM mein 📩",
     app=("Relax. Bunk maarte the?", "Haan sir, har hafte!", "Proxy kisne lagayi?"), hero="mint", io="grey", wall="plum", big="TRAP", top="IO FRIENDLY THA... WAHI THA", ref="ssb.arena The Interview, 304K")

# 4. @ssb.arena Lalit "Day 1/30" (253K): transformation
reel("v2d-day1-day30", "Day 1 vs Day 30: apne baare mein batao", [
    L("n", "Day one.", "iop_wide", "!*DAY *1", io="stern", hero="nervous", hio="desk", hhero="fidget", sfx="thunk@0.2:-4", gap=0.3),
    L("io", "अपने बारे में बताओ।", "iop_io", "*Apne *baare mein batao", io="ask", gap=0.45),
    L("hero", "Sir... मेरा नाम... वो... मैं... hobby cricket...", "iop_hero_ecu", "Sir... mera naam... wo... main... *hobby *cricket...", "tense", hero="startled, panic@0.35, nervous@0.9", hhero="fidget", ghero="away", sfx="heartbeat@0.2:-5, heartbeat@0.5:-5, heartbeat@0.8:-5", gap=0.5),
    L("io", "बस? इतना ही जानते हो खुद को?", "iop_io_ecu", "Bas? Itna hi jaante ho *KHUD *KO?", "tense", io="unimpressed, letdown@0.7", gio="lens@-0.3", sfx="low_boom@0.8:-5", gap=0.6),
    L("n", "Day thirty. वही कमरा। वही सवाल।", "iop_wide", "!*DAY *30 | Wahi kamra. *Wahi *sawal@0.4", "hope", hero="neutral", io="stern", hhero="lap", sfx="whoosh_long@0:-8, thunk@0.15:-4", gap=0.35),
    L("io", "अपने बारे में बताओ।", "iop_io", "*Apne *baare mein batao", io="ask", gap=0.4),
    L("hero", "Sir, मैं रोहन। Football team का captain। हारने से नहीं डरता, कोशिश छोड़ने से डरता हूँ।", "iop_hero", "Sir, main Rohan. Football team ka *captain. Haarne se nahi darta, *koshish *chhodne se darta hoon", "hope", hero="confident, resolve@0.6", hhero="open@0.1, lap@0.9", gap=0.6),
    L("n", "बदला क्या? रोज़ एक सवाल। ज़ोर से बोलकर। Record करके।", "iop_board", "Badla kya? | *Roz ek sawal@0.25 | *Zor se bolkar@0.5 | *Record karke@0.76", "hope", io="knowing", cue="row1@0.25, row2@0.5, row3@0.76", sfx="ding@0.25:-10, ding@0.5:-10, ding@0.76:-8", gap=0.45),
    L("n", "तुम्हारा Day one आज है। Comment में लिखो, Day one।", "iop_phone", "Tumhara Day 1 *AAJ hai | Comment mein likho *DAY *1@0.5", "happy", io="calm", cue="end@0.5", sfx="sparkle@0.55:-7, thunk@0.6:-6"),
], "Day 1 vs Day 30. Wahi kamra, wahi sawal, alag jawab. 🔥\n\n📌 Roz ek sawal, zor se bolkar, record karke.\n\nAaj tumhara Day 1 hai? Comment mein likho DAY 1 👇",
     end={"end2": "DAY 1", "end3": "Aaj se shuru"}, board=("30 DIN KA RULE", "ROZ 10 MINUTE", [["Roz ek sawal", ""], ["Zor se bolkar", ""], ["Record karke", ""], ["Khud suno", ""], ["Kal behtar", ""]]), hero="blue", io="maroon", wall="olive", big="DAY 30", top="WAHI LADKA, WAHI SAWAL", ref="ssb.arena Lalit Day 1/30, 253K")

# 5. @ssb.arena PPDT "7, 12 ya 4?" (148K, 1,022 comments): the viewer picks an answer
reel("v2d-a-b-ya-c", "A, B ya C: officer kaun?", [
    L("io", "Team का एक लड़का काम नहीं कर रहा। तुम क्या करोगे?", "iop_io", "Team ka ek ladka *kaam *nahi kar raha. Tum kya karoge?", io="stern, ask@0.6", hero="neutral", hio="pen", hhero="lap", gap=0.45),
    L("n", "तीन जवाब। Officer कौन सा है, तुम बताओ।", "iop_wide", "*3 *jawab. Officer kaunsa hai, *tum batao", hero="neutral", gap=0.35),
    L("hero", "A. Sir, मैं senior से उसकी शिकायत करूँगा।", "iop_hero", "!*A | Senior se *shikayat karunga@0.22", hero="stern", hhero="open, lap@1", sfx="thunk@0:-6", gap=0.35),
    L("hero", "B. Sir, उसका काम भी मैं कर दूँगा।", "iop_hero", "!*B | Uska kaam bhi *main kar dunga@0.22", hero="confident", hhero="fist, lap@1", sfx="thunk@0:-6", gap=0.35),
    L("hero", "C. Sir, पहले पूछूँगा दिक्कत क्या है। फिर उसे वो काम दूँगा, जो उससे होगा।", "iop_hero_ecu", "!*C | Pehle poochunga *dikkat kya hai, phir wo kaam dunga jo *usse *hoga@0.14", hero="calm, resolve@0.5", hhero="open@0.3, lap@1", sfx="thunk@0:-6", gap=0.4),
    L("io", "सोच लो। तीन... दो... एक।", "iop_io_ecu", "Soch lo... | !*3@0.4 | !*2@0.65 | !*1@0.9", "tense", io="doubt, cold@0.5", gio="lens@-0.3", sfx="clock_tick@0.4:-5, clock_tock@0.65:-5, clock_tick@0.9:-5", gap=0.6),
    L("n", "A में शिकायत है, हल नहीं। B hero है, leader नहीं।", "iop_board", "A mein *shikayat hai, hal nahi | B *hero hai, *leader nahi@0.52", cue="row1@0.05, row2@0.52", sfx="thunk@0.05:-8, thunk@0.52:-8", gap=0.35),
    L("n", "C ने team को साथ लिया। Board यही ढूँढता है।", "iop_board", "*C ne team ko *saath liya | Board *yahi dhoondhta hai@0.55", "hope", cue="row3@0.05", sfx="ding@0.1:-6, sparkle@0.2:-9", gap=0.45),
    L("n", "सच बताना, तुम्हारा जवाब क्या था? A, B, या C?", "iop_lens", "Sach batana, tumhara jawab kya tha? *A, *B, ya *C?", "tense", io="knowing", gio="lens@-0.3", hio="desk", gap=0.3),
    pro("ऐसे सवालों की practice चाहिए? Comment करो PRO!", "Aise sawalon ki practice? Comment karo *PRO", "0.6"),
], "Team ka ek ladka kaam nahi kar raha. Tum kya karoge? 🤔\n\nA. Shikayat\nB. Uska kaam khud\nC. Dikkat poochna, kaam baantna\n\nSach batana, video rukne se pehle tumhara jawab kya tha? A, B ya C 👇",
     board=("OFFICER KAUN?", "A, B YA C", [["Shikayat", "A"], ["Akela hero", "B"], ["Team ko saath", "C"], ["Chup rehna", "✗"], ["Gussa karna", "✗"]]), hero="lilac", io="navy", wall="rust", big="A, B, C?", top="INMEIN SE OFFICER KAUN?", ref="ssb.arena PPDT 7, 12 ya 4, 148K")

# 6. Warriors Defence Academy Short "Aise fanste hain candidate SSB interview mein" (126K): one question, one trap
reel("v2d-jhooth-bolte-ho", "IO: jhooth bolte ho?", [
    L("io", "झूठ बोलते हो?", "iop_io_ecu", "!*JHOOTH bolte ho?", "tense", io="doubt", hero="neutral", gio="lens", hio="desk", hhero="lap", sfx="low_boom@0.2:-4", gap=0.5),
    L("hero", "नहीं sir! कभी नहीं!", "iop_hero", "Nahi sir! *KABHI *NAHI!", hero="startled, confident@0.4", hhero="open, lap@1", gap=0.45),
    L("io", "घर पर कभी पूछा, कहाँ थे? सच बताया था?", "iop_io", "Ghar par kabhi poocha, *kahan *the? Sach bataya tha?", io="stern, doubt@0.6", hio="steeple", gap=0.55),
    L("hero", "जी... library में था sir.", "iop_hero", "Ji... *library mein tha sir", "tense", hero="nervous", hhero="fidget", ghero="away", sfx="heartbeat@0.5:-6, heartbeat@1:-6", gap=0.5),
    L("io", "और असल में?", "iop_io_ecu", "!Aur *ASAL mein?", "tense", io="cold@-0.2", gio="lens@-0.3", sfx="clock_tick@0.2:-7, clock_tock@0.6:-7, clock_tick@1:-7", gap=0.8),
    L("hero", "...Cricket ground.", "iop_hero_ecu", "...*Cricket ground", "tense", hero="panic, crushed@0.8", hhero="collar", gap=0.5),
    L("n", "एक minute में दो झूठ। File बंद।", "iop_io_desk", "Ek minute mein *DO *JHOOTH. File *band", "shock", io="unimpressed, letdown@0.5", hero="crushed", hio="desk", cue="file@0.6", sfx="paper_slap@0.8:0, thunk@0.82:-3", gap=0.55),
    L("n", "सही जवाब क्या था?", "iop_wide", "*Sahi *jawab kya tha?", "hope", hero="neutral", io="calm", sfx="ding@0.6:-8", gap=0.3),
    L("hero", "Sir, छोटी बातों पर बोला है। पर जहाँ किसी का नुकसान हो, वहाँ नहीं।", "iop_hero", "Sir, chhoti baaton par *bola *hai. Par jahan kisi ka *nuksaan ho, wahan nahi", "hope", hero="resolve, confident@0.7", hhero="lap", gap=0.45),
    L("n", "IO perfect लड़का नहीं ढूँढता। सच्चा लड़का ढूँढता है।", "iop_io", "IO *perfect ladka nahi dhoondhta. *SACHCHA ladka dhoondhta hai", io="calm, knowing@0.7", hio="desk", gap=0.35),
    pro("तुम क्या जवाब देते? और practice के लिए, comment करो PRO!", "Tum kya jawab dete? | Practice ke liye comment karo *PRO@0.45", "0.6"),
], "IO ne bas ek sawal poocha: \"Jhooth bolte ho?\" 😳\n\n\"Kabhi nahi\" bolte hi trap band ho gaya.\n📌 IO perfect candidate nahi, sachcha candidate dhoondhta hai.\n\nTum kya jawab dete? Comment karo 👇 Practice ke liye PRO.",
     app=("Jhooth bolte ho?", "Kabhi nahi sir!", "Library mein the?"), hero="white", io="olive", wall="plum", big="JHOOTH?", top="IO KA SABSE SEEDHA TRAP", ref="WDA Aise fanste hain candidate, 126K")

# 7. @ssb.arena "syllabus nahi, 5 din ka pressure test" (99K, 2,316 comments): the viewer feels the pressure
reel("v2d-10-second-test", "10 second mein 5 khoobiyan", [
    L("io", "दस second. अपनी पाँच खूबियाँ बताओ।", "iop_io", "*10 *SECOND. Apni *5 *khoobiyan batao", io="stern", hero="startled@0.6", gio="lens@0.2", hio="desk", hhero="lap", gap=0.3),
    L("n", "तुम भी बोलो। Time शुरू।", "iop_lens", "*Tum *bhi bolo. Time *SHURU", "tense", io="cold", gio="lens", sfx="ding@0.95:-4", gap=0.35),
    L("hero", "Honest... hardworking... उम्म... punctual...", "iop_hero", "*Honest... *hardworking... umm... *punctual...", "tense", hero="nervous, doubtself@0.5", hhero="fidget", ghero="away", sfx="clock_tick@0:-5, clock_tock@0.17:-5, clock_tick@0.34:-5, clock_tock@0.5:-5, clock_tick@0.67:-5, clock_tock@0.84:-5, clock_tick@1:-5", gap=0.45, maxgap=0.6),
    L("hero", "Honest...", "iop_hero_ecu", "!*HONEST...", "tense", hero="panic", hhero="collar", sfx="heartbeat@0:-4, heartbeat@1:-4, clock_tick@0.5:-4", gap=0.4),
    L("io", "Time up. Honest, दो बार बोला।", "iop_io_ecu", "!*TIME *UP | Honest *DO *BAAR bola@0.45", "shock", io="unimpressed", gio="lens@-0.2", sfx="table_slam@0:-6, low_boom@0.05:-5", gap=0.6),
    L("n", "SSB में syllabus नहीं होता। Pressure होता है।", "iop_wide", "SSB mein *syllabus nahi hota. *PRESSURE hota hai", hero="crushed", io="calm", gap=0.4),
    L("n", "जवाब तुम्हें पता थे। बस घड़ी के सामने कभी बोले नहीं।", "iop_hero", "Jawab tumhe *pata the. Bas *ghadi ke saamne kabhi bole nahi", hero="crushed, resolve@0.8", hhero="lap", ghero="no, lens@0.7", gap=0.4),
    L("io", "घर पर घड़ी लगाओ। फिर मेरे सामने आओ।", "iop_io_ecu", "Ghar par *ghadi lagao. Phir mere saamne aao", "hope", io="knowing", gio="lens", gap=0.45),
    L("n", "तुमसे कितनी निकलीं? पाँच में से number comment करो।", "iop_phone", "Tumse kitni nikli? | *5 mein se number *comment karo@0.4", "happy", io="calm", cue="end@0.45", sfx="sparkle@0.5:-7, thunk@0.55:-6"),
], "10 second. Apni 5 khoobiyan bolo. ⏱️\n\nSSB mein syllabus nahi, pressure hota hai. Jawab pata hote hain, ghadi ke saamne nikalte nahi.\n\nTumse kitni nikli? 5 mein se number comment karo 👇",
     end={"end2": "__/5", "end3": "Tumse kitni nikli?"}, hero="girl", voice="Kore", io="grey", wall="teal", big="10 SEC", top="5 KHOOBIYAN BATAO", ref="ssb.arena syllabus nahi pressure test, 99K")

# 8. @ssb.arena "SSB mein reject hone ka #1 reason" (82K, 1,023 comments): the reason, told by the IO himself
reel("v2d-reject-3-reason", "Reject hone ke 3 reason, IO se suno", [
    L("io", "मैं बताता हूँ, मैं किसको reject करता हूँ।", "iop_lens", "Main batata hoon, main kisko *REJECT karta hoon", "tense", io="cold", hero="neutral", gio="lens", hio="desk", hhero="lap", sfx="low_boom@0.8:-4", gap=0.5),
    L("io", "नंबर एक। जिसका जवाब रटा हुआ है।", "iop_io_ecu", "*NUMBER *1. Jiska jawab *rata hua hai", io="stern", gio="lens, no@1", sfx="thunk@0:-5", gap=0.3),
    L("hero", "Sir, my strengths are honesty, sincerity and punctuality.", "iop_hero", "My *strengths are honesty, sincerity and *punctuality", hero="confident", hhero="open, lap@1", gap=0.4, maxgap=0.1),
    L("io", "नंबर दो। जो PIQ में कुछ और लिखता है, मुँह से कुछ और बोलता है।", "iop_io", "*NUMBER *2. PIQ mein *kuch *aur, muh se *kuch *aur", io="doubt", hio="pen", sfx="thunk@0:-5", gap=0.35),
    L("hero", "Hobby? Reading... नहीं, gaming sir!", "iop_hero", "Hobby? *Reading... nahi, *GAMING sir!", hero="confident, startled@0.5, nervous@0.9", hhero="fidget", gap=0.4),
    L("io", "और नंबर तीन। जो एक cross-question में टूट जाए।", "iop_io_ecu", "Aur *NUMBER *3. Jo ek *cross-question mein *toot jaaye", "tense", io="cold", gio="lens@0.4", sfx="thunk@0:-5, heartbeat@0.7:-6, heartbeat@1:-6", gap=0.45),
    L("hero", "Sir... शायद आप सही कह रहे हैं।", "iop_hero_ecu", "Sir... *shayad *aap *sahi keh rahe hain", "tense", hero="crushed, doubtself@0.5", hhero="collar", gap=0.5),
    L("n", "देखा? तीनों में knowledge कहीं नहीं है।", "iop_board", "Dekha? Teeno mein *KNOWLEDGE kahin nahi hai", "hope", cue="row1@0.05, row2@0.25, row3@0.45", sfx="ding@0.05:-10, ding@0.25:-10, ding@0.45:-10", gap=0.4),
    L("n", "तीनों की practice, IO से पहले AI IO के साथ करो।", "iop_phone", "Teeno ki practice IO se pehle *AI *IO ke saath karo", "happy", io="calm", cue="app1@0.1, app2@0.4, app3@0.75", sfx="ding@0.1:-14, ding@0.4:-12, ding@0.75:-9", gap=0.25),
    pro("तुम किस number पर हो? और comment करो PRO!", "Tum kis number par ho? Comment karo *PRO", "0.55"),
], "IO kisko reject karta hai? Uske hi muh se suno. 😶\n\n1️⃣ Rata hua jawab\n2️⃣ PIQ kuch aur, muh se kuch aur\n3️⃣ Ek cross-question mein toot jaana\n\nTum kis number par atakte ho? Comment karo 👇 Aur PRO likho, link DM mein.",
     app=("Hobby?", "Reading... gaming!", "PIQ mein kya likha?"), board=("REJECT LIST", "IO KI DIARY", [["Rata hua jawab", "1"], ["PIQ se alag", "2"], ["Toot jaana", "3"], ["Kam knowledge", "✗"], ["Kam height", "✗"]]), hero="mint", io="maroon", wall="blue", big="REJECT", top="IO KHUD BATA RAHA HAI", ref="ssb.arena #1 reject reason, 82K")

# 9. @ssb.arena "NDA 2 2027 target hai?" (55K, 1,876 saves): dates worth saving, as a scene
reel("v2d-nda2-2027", "NDA 2 2027: date yaad hai?", [
    L("io", "NDA two, twenty twenty seven. Exam कब है?", "iop_io", "*NDA *2 *2027. Exam *kab hai?", io="stern, ask@0.6", hero="neutral", hio="pen", hhero="lap", gap=0.4),
    L("hero", "Sir, अभी तो बहुत time है!", "iop_hero", "Sir, abhi toh *bahut *time hai!", "happy", hero="confident", hhero="open, lap@1", gap=0.45),
    L("io", "मैंने date पूछी थी।", "iop_io_ecu", "!Maine *DATE poochi thi", "tense", io="cold", gio="lens@-0.3", sfx="low_boom@0.3:-4", gap=0.55),
    L("hero", "वो... sir... September?", "iop_hero_ecu", "Wo... sir... *September?", "tense", hero="startled, panic@0.5", hhero="fidget", sfx="heartbeat@0.2:-6, heartbeat@0.7:-6", gap=0.45),
    L("n", "Save कर लो। Form खुलेगा, बारह मई। Last date, एक जून।", "iop_board", "*SAVE kar lo@0 | Form khulega *12 *MAY@0.25 | Last date *1 *JUNE@0.65", "hope", cue="row1@0.28, row2@0.68", sfx="ding@0.28:-8, ding@0.68:-8", gap=0.3),
    L("n", "Exam, उन्नीस सितंबर। Maths तीन सौ, GAT छह सौ। फिर SSB, नौ सौ।", "iop_board", "Exam *19 *SEPTEMBER@0 | *Maths 300, *GAT 600@0.35 | Phir *SSB *900@0.72", "hope", cue="row3@0.05, row4@0.4, row5@0.75", sfx="ding@0.05:-6, ding@0.4:-8, ding@0.75:-8", gap=0.45),
    L("io", "देखा? आधे number written के, और आधे मेरे पास।", "iop_io", "Dekha? *Aadhe number written ke, aur *aadhe *mere *paas", io="knowing", hio="steeple", gap=0.45),
    L("hero", "तो sir... आज से शुरू।", "iop_hero", "Toh sir... *AAJ *SE shuru", "hope", hero="nervous, resolve@0.5", hhero="fist", gap=0.4),
    L("n", "ये उस दोस्त को भेजो, जो बोलता है अभी बहुत time है।", "iop_wide", "Ye us *dost ko bhejo jo bolta hai abhi *bahut *time hai", io="calm", hero="resolve", gap=0.3),
    pro("SSB की practice आज से करनी है? Comment करो PRO!", "SSB ki practice *aaj *se? Comment karo *PRO", "0.6"),
], "NDA 2 2027 ki date yaad hai? 📌 Save kar lo.\n\n📅 Notification: 12 May 2027\n⏳ Last date: 1 June 2027\n📝 Exam: 19 September 2027\n📊 Maths 300 + GAT 600, phir SSB 900\n(UPSC calendar ke hisaab se, dates badal sakti hain. Official: upsc.gov.in)\n\nUs dost ko bhejo jo bolta hai \"abhi bahut time hai\" 😅",
     board=("NDA 2, 2027", "SAVE KAR LO", [["Form khulega", "12 MAY"], ["Last date", "1 JUN"], ["Exam", "19 SEP"], ["Maths + GAT", "900"], ["SSB", "900"]]), hero="cream", io="navy", wall="olive", big="NDA 2", top="DATE YAAD HAI?", ref="ssb.arena NDA 2 2027 target, 55K")

# 10. @ssb.arena "IO ka Trap Part 1" (42K, 600 comments): hobby on the PIQ, cross-questioned
reel("v2d-hobby-gym", "PIQ mein hobby: Gym", [
    L("io", "Hobby, gym. कितने साल से?", "iop_io", "Hobby: *GYM. Kitne saal se?", io="stern, ask@0.6", hero="confident", gio="file, no@0.6", hio="pen", hhero="lap", gap=0.35),
    L("hero", "दो साल sir! रोज़!", "iop_hero", "*2 *saal sir! Roz!", "happy", hero="confident", hhero="fist", gap=0.4),
    L("io", "Bench press में कौन सी muscle लगती है?", "iop_io", "*Bench *press mein kaunsi muscle lagti hai?", io="ask, doubt@0.7", hio="steeple", gap=0.4),
    L("hero", "Chest sir!", "iop_hero", "!*CHEST sir!", "happy", hero="confident", hhero="fist", gap=0.4),
    L("io", "उस muscle का नाम?", "iop_io_ecu", "!Us muscle ka *NAAM?", "tense", io="cold@-0.2", gio="lens@-0.3", music="stop", sfx="low_boom@0.2:-3", gap=0.7),
    L("hero", "Sir... chest... muscle?", "iop_hero_ecu", "Sir... *chest... *muscle?", "tense", hero="startled@-0.1, panic@0.5", hhero="collar", sfx="heartbeat@0.1:-5, heartbeat@0.5:-5, heartbeat@0.9:-5", gap=0.5),
    L("io", "दो साल... और नाम नहीं पता।", "iop_io_ecu", "Do saal... aur *naam *nahi pata", "tense", io="unimpressed, letdown@0.6", gap=0.6),
    L("n", "Hobby असली थी। तैयारी नहीं थी।", "iop_wide", "Hobby *asli thi. *Taiyari nahi thi", hero="crushed", io="calm", hio="desk", gap=0.4),
    L("n", "PIQ की हर hobby पर, तीन जवाब तैयार रखो। कब से। कैसे। और क्यों।", "iop_board", "PIQ ki har hobby par *3 *jawab | *Kab se@0.58 | *Kaise@0.75 | Aur *kyun@0.9", "hope", cue="row1@0.58, row2@0.75, row3@0.9", sfx="ding@0.58:-10, ding@0.75:-10, ding@0.9:-8", gap=0.45),
    L("n", "अपनी hobby comment करो। देखते हैं, IO क्या पूछेगा।", "iop_lens", "Apni *HOBBY comment karo. Dekhte hain IO kya *poochega", "tense", io="knowing", gio="lens", gap=0.3),
    pro("और practice के लिए, comment करो PRO!", "Aur practice ke liye *PRO", "0.5"),
], "PIQ mein hobby likhi: Gym. Teesre sawal par khatam. 😳\n\n(Bench press ki main muscle: Pectoralis major 💪)\n📌 Har hobby par 3 jawab ready rakho: kab se, kaise, kyun.\n\nApni hobby comment karo, batata hoon IO us par kya poochega 👇",
     app=("Hobby: Gym?", "2 saal se, sir!", "Muscle ka naam?"), board=("HOBBY KE 3 JAWAB", "PIQ RULE", [["Kab se?", ""], ["Kaise?", ""], ["Kyun?", ""], ["Kya seekha?", ""], ["Aage kya?", ""]]), piq=["Chest No: 14", "Education: B.Sc", "NCC: B certificate", "Hobby: Gym", "Sports: Kabaddi", "Attempt: 1st", "Responsibility: Monitor"], hero="lilac", io="olive", wall="rust", big="GYM", top="HOBBY LIKHI, IO NE PAKDA", ref="ssb.arena IO ka Trap Part 1, 42K")

for name, y, ref in R:
    d = os.path.join(OUT, name); os.makedirs(d, exist_ok=True)
    if OUT.rstrip("/").endswith("voice_jobs"):
        y = {"voice": y["voice"], "cast": y["cast"], "lines": [{k: l[k] for k in ("who", "say") if k in l} for l in y["lines"]]}
    with open(os.path.join(d, "reel.yaml"), "w", encoding="utf-8") as f:
        f.write(f"# Built on: {ref} views. Generated by tools/batches/batch3_gen.py\n"); yaml.safe_dump(y, f, allow_unicode=True, sort_keys=False, width=1000)
print(len(R), "reels,", sum(len(y["lines"]) for _, y, _ in R), "lines")
