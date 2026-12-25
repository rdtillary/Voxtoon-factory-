"""Batch 8 (25 Dec 2026): NEW-LOOK reels (rd's 15% slot) in the rebuilt pro sets (engine/web/pro_sets.js), which rd OKed on 25 Dec 2026:
  station = Prayagraj platform at dusk (senior + candidate)   home = dining table (papa + son)   conf = Day 5 conference (President + candidate)
Automatic (no manual flag). python tools/batches/batch8_gen.py reels"""
import os, sys, yaml
OUT = sys.argv[1]; R = []
TAGS = "#ssb #ssbinterview #nda #cds #afcat #defenceaspirants #ssbpreparation #ssbarena"
APP = {"q1": "Apne baare mein batao", "a1": "Sir...", "q2": "Aur?", "free": "FREE", "freeL": "Pehla interview", "price": "₹99", "priceL": "Unlimited / month", "end1": "COMMENT KARO", "end2": "PRO", "end3": "Link DM mein"}
SETS = {
    "station": {"cast": {"io": {"voice": "Iapetus"}, "hero": {"voice": "Achird"}},
                "look": {"io": {"suit": False, "top": "jacket", "body": "#5d7440", "bodyD": "#39491f", "trim": "#2f3d1a", "inner": "#1b2440", "print": "SSB", "print2": "ARENA", "printC": "#ffc83a", "cuff": "#5d7440", "hairStyle": "side", "hair": "#4a3024", "hairD": "#2a1810", "moustache": "", "glasses": "", "wide": 1.0},
                         "hero": {"top": "openshirt", "body": "#3b8fd0", "bodyD": "#215f92", "trim": "#5cb0ec", "checks": "#e8f2ff", "cuff": "#3b8fd0", "hairStyle": "spike", "wide": 0.95}}},
    "home": {"cast": {"io": {"voice": "Iapetus"}, "hero": {"voice": "Achird"}},
             "look": {"io": {"suit": False, "top": "sweater", "body": "#7a4a3a", "bodyD": "#4e2a1e", "cuff": "#7a4a3a", "hairStyle": "side", "hair": "#a8a29e", "hairD": "#77716d", "brow": "#5a5450", "moustache": "#3a3430", "glasses": "#2a2226", "wide": 1.14},
                      "hero": {"top": "tee", "body": "#e0a020", "bodyD": "#a87410", "trim": "#a87410", "print": "NDA", "printC": "#5a3a08", "cuff": "#e0a020", "hairStyle": "quiff", "wide": 0.95}}},
    "conf": {"cast": {"io": {"voice": "Alnilam"}, "hero": {"voice": "Achird"}}, "look": {"io": {}, "hero": {}}},
}


def L(who, say, shot, cap, mood="calm", io=None, hero=None, hio=None, hhero=None, gio=None, ghero=None, gap=0.35, maxgap=0.3, **kw):
    d = {} if who == "n" else {"who": who}
    d.update(say=say, shot=shot, mood=mood, cap=cap, gap=gap, maxgap=maxgap)
    for k, a, b in (("face", io, hero), ("hands", hio, hhero), ("gaze", gio, ghero)):
        v = {x: y for x, y in (("io", a), ("hero", b)) if y}
        if v: d[k] = v
    d.update(kw); return d


def ask(cta, cap, at="0.45"):
    return L("n", cta, "iop_phone", cap, "happy", io="calm", cue=f"end@{at}", sfx="sparkle@0.5:-7")


def rows3(say, caps, rows_at=(0.15, 0.45, 0.75)):
    cap = " | ".join(f"*{c}@{a}" if i else f"*{c}@{a}" for i, (c, a) in enumerate(zip(caps, rows_at)))
    return L("n", say, "iop_board", cap, "hope", cue=", ".join(f"row{i + 1}@{a}" for i, a in enumerate(rows_at)), sfx=", ".join(f"ding@{a}:-10" for a in rows_at), gap=0.45)


def reel(name, s, kind, title, lines, caption, board, end, big, top, extra=None):
    S = SETS[s]; a = dict(APP); a.update(end)
    t = {"set": s, "app": a, "look": S["look"], "boardTitle": board[0], "boardSub": board[1], "roll": [[r, ""] for r in board[2]], "rollHide": True}; t.update(extra or {})
    R.append((name, {"title": title, "type": kind, "mix": "newlook", "look": s, "voice": "Sadaltager", "tempo": 1.1, "hold": 1.6, "cast": S["cast"],
                     "cover": {"frame": 60, "top": top, "big": big, "sub": "SSB ARENA"}, "caption": caption.strip() + "\n\n" + TAGS, "texts": {"iop": t}, "lines": lines}))


# ================= STATION =================
reel("nl8-station-raat", "station", "story", "SSB se pehle wali raat",
 [L("hero", "Bhaiya, कल reporting है... और मुझे नींद नहीं आ रही।", "iop_hero", "Kal *reporting hai... | *neend nahi aa rahi@0.55", "tense", hero="nervous", hhero="fidget"),
  L("io", "पहली बार जा रहे हो?", "iop_io", "Pehli baar ja rahe ho?", io="knowing", hio="desk"),
  L("hero", "हाँ। अगर screening में ही बाहर हो गया तो?", "iop_hero_ecu", "Agar *screening mein hi | *bahar ho gaya toh?@0.4", "tense", hero="scared", hhero="collar", sfx="heartbeat@0.2:-6, heartbeat@0.6:-6"),
  L("io", "डर मुझे भी लगा था। मेरा चौथा attempt था।", "iop_io_ecu", "Darr mujhe bhi laga tha | Mera *4th *attempt tha@0.5", "tense", io="calm", gio="lens@0.4", music="stop", sfx="low_boom@0.5:-5"),
  L("hero", "चौथा? और फिर भी recommend?", "iop_hero", "*4th? | Aur phir bhi *recommend?@0.45", "happy", hero="startled, happy@0.5", hhero="open"),
  L("io", "क्योंकि इस बार मैं बस खुद था। Copy नहीं, ratta नहीं।", "iop_io", "Is baar main *bas *khud tha | Copy nahi, *ratta *nahi@0.55", "hope", io="confident", hio="open"),
  rows3("तो आज रात तीन काम: documents check, PIQ copy एक बार पढ़ो, और सो जाओ।", ["Documents check", "PIQ copy padho", "So jao"]),
  ask("तुम किस SSB centre जा रहे हो? Comment करो।", "Kaunsa *centre? Comment karo 👇")],
 "SSB se pehle wali raat. Station, bheed, aur dil mein darr. 🚉\n\nDarr sabko lagta hai. Fark ye hai, kaun phir bhi train pakadta hai.\nAaj raat 3 kaam: documents check, PIQ copy padho, so jao.\n\nTum kis SSB centre ja rahe ho? Comment karo 👇",
 ("AAJ RAAT", "3 KAAM", ["Documents check", "PIQ copy padho", "So jao"]), {"end2": "CENTRE?", "end3": "Comment karo"}, "SSB SE PEHLE|KI RAAT", "STATION PE:")

reel("nl8-station-teen-bag", "station", "comedy", "SSB ke liye 3 suitcase",
 [L("n", "SSB के लिए निकला candidate। Station पे पूरा घर साथ।", "iop_wide", "SSB ke liye nikla | *Poora *ghar saath@0.5", "chaos"),
  L("io", "भाई, ये तीन bag? SSB जा रहे हो या शादी में?", "iop_io", "*3 *bag? | SSB ya *shaadi?@0.5", "chaos", io="doubt, laugh@0.6", hio="open"),
  L("hero", "Bhaiya, mummy ने कहा, पाँच दिन हैं, सब रख ले। अचार भी।", "iop_hero", "Mummy ne kaha *sab *rakh *le | *Achaar bhi@0.65", "happy", hero="nervous, happy@0.6", hhero="open", sfx="paper_slap@0.7:-8"),
  L("io", "GTO ground पे अचार ले के भागोगे?", "iop_io_ecu", "GTO ground pe | *achaar le ke bhagoge?@0.4", "chaos", io="unimpressed, laugh@0.7"),
  L("hero", "तो क्या ले जाऊँ?", "iop_hero", "Toh kya le jaun?", "calm", hero="doubtself", hhero="lap"),
  L("io", "एक bag काफ़ी है। सुन, पाँच चीज़ें।", "iop_io", "*Ek *bag kaafi hai | *5 cheezein@0.55", "hope", io="confident", hio="steeple"),
  L("n", "Call letter, admit card, दस photos, formals, और sports shoes।", "iop_board", "*Call letter@0.1 | *Admit card@0.3 | *10 photos@0.5 | *Formals@0.68 | *Sports shoes@0.85", "hope",
    cue="row1@0.1, row2@0.3, row3@0.5, row4@0.68, row5@0.85", sfx="ding@0.1:-10, ding@0.3:-10, ding@0.5:-10, ding@0.68:-10, ding@0.85:-8", gap=0.45),
  ask("उस दोस्त को tag करो जो पूरा घर ले के जाएगा।", "Us dost ko *tag karo 👇")],
 "SSB ke liye 3 suitcase... aur achaar bhi 😂\n\nEk bag kaafi hai. Save karo 📌\n1. Call letter\n2. Admit card\n3. 10 photos\n4. Formals\n5. Sports shoes\n\nUs dost ko tag karo jo poora ghar le ke jayega 👇",
 ("SSB BAG", "SIRF 5 CHEEZEIN", ["Call letter", "Admit card", "10 photos", "Formals + tie", "Sports shoes"]), {"end1": "TAG KARO", "end2": "@dost", "end3": "Poora ghar saath"}, "3 SUITCASE|SSB KE LIYE?", "STATION PE:")

reel("nl8-station-senior-raaz", "station", "myth", "Recommended senior ka raaz",
 [L("hero", "Bhaiya, आप recommend हुए। कोई secret बताओ ना।", "iop_hero", "Aap recommend hue | Koi *secret batao@0.5", "happy", hero="happy", hhero="open"),
  L("io", "Secret? अच्छा सुनो। मैंने कोई answer रटा नहीं था।", "iop_io", "*Secret? | Koi answer *rata *nahi tha@0.45", "calm", io="knowing", hio="desk"),
  L("hero", "पर coaching वाले तो कहते हैं, OLQ वाले words डालो।", "iop_hero", "Coaching wale kehte hain | *OLQ *words dalo@0.5", "tense", hero="doubt", hhero="fidget"),
  L("io", "Psych चार test में, और GTO पाँच दिन देखता है। रटा हुआ, तीसरे दिन टूट जाता है।", "iop_io_ecu", "Psych + GTO *5 *din dekhte hain | Rata hua *3rd *din *toot jaata hai@0.55", "tense", io="cold", gio="lens@0.3", music="stop", sfx="low_boom@0.55:-5"),
  L("hero", "तो फिर तैयारी क्या करूँ?", "iop_hero_ecu", "Toh taiyari kya karun?", "calm", hero="doubtself", hhero="lap"),
  rows3("रोज़ की ज़िंदगी में: ज़िम्मेदारी लो, दूसरों की मदद करो, और फ़ैसले खुद लो।", ["Zimmedari lo", "Madad karo", "Faisle khud lo"]),
  ask("Coaching वाला सबसे बड़ा myth कौन सा सुना? Comment करो।", "Sabse bada *myth? Comment karo 👇")],
 "Recommended senior ka raaz: kuch rata nahi tha. 🤫\n\nPsych aur GTO 5 din dekhte hain. Rata hua 3rd din toot jaata hai.\nRoz: zimmedari lo, madad karo, faisle khud lo.\n\nCoaching wala sabse bada myth kaunsa suna? Comment karo 👇",
 ("ASLI TAIYARI", "ROZ KI ZINDAGI", ["Zimmedari lo", "Madad karo", "Faisle khud lo"]), {"end2": "MYTH?", "end3": "Comment karo"}, "RECOMMENDED|KA RAAZ", "SENIOR NE BATAYA:")

# ================= HOME =================
reel("nl8-home-call-letter", "home", "story", "Call letter aaya, papa chup",
 [L("hero", "Papa! SSB का call letter आया है! Bhopal, अगले महीने!", "iop_hero", "Papa! *Call *letter aaya! | *Bhopal@0.6", "happy", hero="happy", hhero="open", sfx="sparkle@0.3:-8"),
  L("n", "और papa... कुछ नहीं बोले। बस चश्मा उतारा।", "iop_io", "Aur papa... | *kuch *nahi bole@0.45", "sad", io="calm, letdown@0.5", gio="file@0.3", music="stop"),
  L("hero", "Papa? आप खुश नहीं हो?", "iop_hero_ecu", "Papa? | Aap *khush *nahi ho?@0.45", "sad", hero="doubtself", hhero="lap"),
  L("io", "उन्नीस सौ नवासी में, मुझे भी आया था। मैं जा नहीं पाया।", "iop_io_ecu", "1989 mein *mujhe *bhi aaya tha | Main *ja *nahi paaya@0.55", "sad", io="crushed, calm@0.7", gio="lens@0.5", sfx="clock_tick@0.1:-12, clock_tock@0.4:-12"),
  L("io", "घर की ज़िम्मेदारी थी। आज वो letter, तेरे हाथ में है।", "iop_io", "Ghar ki *zimmedari thi | Aaj wo letter *tere *haath *mein@0.5", "hope", io="calm, happy@0.6", hio="open"),
  L("hero", "Papa... मैं आपका letter पूरा करके आऊँगा।", "iop_hero_ecu", "Papa... | Aapka letter *poora *karke *aaunga@0.35", "hope", hero="resolve", hhero="fist"),
  rows3("अगले तीस दिन: रोज़ दौड़, रोज़ newspaper, और हफ़्ते में दो mock interview।", ["Roz daud", "Roz newspaper", "2 mock / hafta"]),
  ask("तुम्हें call letter कब आया था? Comment करो।", "Call letter *kab aaya tha? 👇")],
 "Call letter aaya. Papa chup ho gaye. 🥹\n\n1989 mein unhe bhi aaya tha. Wo ja nahi paaye.\nAgle 30 din: roz daud, roz newspaper, 2 mock interview har hafte.\n\nTumhe call letter kab aaya tha? Comment karo 👇",
 ("SSB TAIYARI", "AGLE 30 DIN", ["Roz daud", "Roz newspaper", "2 mock / hafta"]), {"end2": "CALL LETTER", "end3": "Kab aaya tha?"}, "CALL LETTER|AAYA", "GHAR PE:")

reel("nl8-home-papa-mock", "home", "comedy", "Papa ne liya mock interview",
 [L("n", "Dinner की table। Papa ने कहा, आज मैं IO हूँ।", "iop_wide", "Dinner table | Papa: *aaj *main *IO *hoon@0.45", "chaos"),
  L("io", "Candidate, अपने बारे में बताओ।", "iop_io", "Candidate, *apne *baare mein batao", "calm", io="stern", hio="steeple", gio="lens@0.4"),
  L("hero", "Sir, मेरा नाम राहुल है, मैं...", "iop_hero", "Sir, mera naam *Rahul hai...", "calm", hero="confident", hhero="lap"),
  L("io", "नाम तो मैंने रखा है। आगे बोल।", "iop_io_ecu", "*Naam *toh *maine *rakha *hai | Aage bol@0.6", "chaos", io="unimpressed, laugh@0.7", sfx="table_slam@0.1:-9"),
  L("hero", "Papa, ये नहीं चलेगा!", "iop_hero", "Papa, *ye *nahi *chalega!", "chaos", hero="startled, laugh@0.5", hhero="open"),
  L("io", "IO भी यही करेगा। नाम, PIQ में लिखा है। उसे बताओ जो PIQ में नहीं है।", "iop_io", "IO bhi yahi karega | Batao jo *PIQ *mein *nahi@0.55", "hope", io="knowing", hio="open"),
  rows3("Self intro में तीन चीज़ें: अपना एक किस्सा, एक कमज़ोरी जिस पे काम किया, और army क्यों।", ["Ek kissa", "Ek kamzori + kaam", "Army kyun"]),
  ask("तुम्हारे घर में mock interview कौन लेता है? Tag करो।", "Ghar ka *IO kaun? *Tag karo 👇")],
 "Papa ne dinner pe mock interview liya 😂\n\n\"Naam toh maine rakha hai. Aage bol.\"\nIO bhi yahi karega. Self intro mein: ek kissa, ek kamzori jispe kaam kiya, army kyun.\n\nTumhare ghar mein IO kaun hai? Tag karo 👇",
 ("SELF INTRO", "PIQ SE AAGE", ["Ek kissa", "Kamzori + kaam", "Army kyun"]), {"end1": "TAG KARO", "end2": "GHAR KA IO", "end3": "Papa ya mummy?"}, "PAPA BANE|IO", "DINNER TABLE PE:")

reel("nl8-home-reject", "home", "story", "Reject hoke ghar aaya",
 [L("n", "Conference out। घर वापस। और dinner पे सन्नाटा।", "iop_wide", "Conference *out | Dinner pe *sannata@0.5", "sad", music="stop"),
  L("hero", "Papa, sorry। मैं फिर से...", "iop_hero_ecu", "Papa, *sorry | Main phir se...@0.4", "sad", hero="crushed", hhero="lap", gio="no"),
  L("io", "Sorry मत बोल। ये बता, पाँच दिन में क्या सीखा?", "iop_io", "*Sorry *mat *bol | *5 din mein kya seekha?@0.4", "calm", io="calm, ask@0.5", hio="steeple"),
  L("hero", "GTO में मैं बहुत चुप था। और interview में घबरा गया।", "iop_hero", "GTO mein *chup tha | Interview mein *ghabra gaya@0.5", "sad", hero="doubtself", hhero="fidget"),
  L("io", "तो दो चीज़ें मिल गईं। अगले attempt में यही ठीक करना है।", "iop_io_ecu", "*2 *cheezein mil gayi | Agla attempt: *yahi *theek *karna@0.5", "hope", io="confident", gio="lens@0.4", sfx="low_boom@0.1:-7"),
  rows3("Reject के बाद तीन काम: क्या गलत हुआ लिखो, एक कमज़ोरी पकड़ो, और रोज़ उस पे काम करो।", ["Galti likho", "Ek kamzori pakdo", "Roz kaam karo"]),
  ask("तुम्हारा कौन सा attempt चल रहा है? Comment करो।", "Kaunsa *attempt? Comment karo 👇")],
 "Reject hoke ghar aaya. Papa ne sirf ek sawaal poocha. 🥹\n\n\"5 din mein kya seekha?\"\nReject ke baad: galti likho, ek kamzori pakdo, roz uspe kaam karo.\n\nTumhara kaunsa attempt chal raha hai? Comment karo 👇",
 ("REJECT KE BAAD", "3 KAAM", ["Galti likho", "Ek kamzori pakdo", "Roz kaam karo"]), {"end2": "ATTEMPT?", "end3": "Comment karo"}, "REJECT HOKE|GHAR AAYA", "PAPA KA SAWAAL:")

# ================= CONF =================
reel("nl8-conf-piq-jhooth", "conf", "drama", "Conference: PIQ ka jhooth pakda",
 [L("io", "PIQ में लिखा है, state level football। कौन सा tournament?", "iop_io", "PIQ: *state *level football | Kaunsa *tournament?@0.55", "tense", io="stern", hio="pen", gio="file, no@0.6"),
  L("hero", "Sir... वो... school का था।", "iop_hero_ecu", "Sir... wo... | *school ka tha@0.5", "tense", hero="startled, panic@0.5", hhero="collar", sfx="heartbeat@0.2:-5, heartbeat@0.6:-5"),
  L("io", "GTO की report कहती है, तुम ठीक से दौड़ भी नहीं पाए।", "iop_io_ecu", "GTO report: *theek *se *daud *bhi nahi paaye@0.35", "tense", io="cold", gio="lens@0.3", music="stop", sfx="low_boom@0.3:-3", cue="file@0.85"),
  L("n", "एक बढ़ा-चढ़ाया sentence। और पाँच दिन की मेहनत पर सवाल।", "iop_wide", "*Ek *line ka jhooth | *5 din ki mehnat pe sawaal@0.45", "sad"),
  rows3("Board तीन जगह से मिलाता है: psych, GTO, और interview।", ["Psych", "GTO", "Interview"]),
  ask("तुम्हारे PIQ की सबसे strong line क्या है? Comment करो।", "PIQ ki *strong *line? 👇")],
 "Day 5 conference. President ne PIQ ki ek line padhi... aur sab khatam. 😳\n\nPIQ mein jo likho, sach likho. Board 3 jagah se milaan karta hai: psych, GTO, interview.\n\nTumhare PIQ ki sabse strong line kya hai? Comment karo 👇",
 ("BOARD MILAATA HAI", "3 JAGAH SE", ["Psych", "GTO", "Interview"]), {"end2": "PIQ LINE", "end3": "Sabse strong?"}, "PIQ MEIN|JHOOTH?", "DAY 5 CONFERENCE:", {"n1": "PRESIDENT"})

reel("nl8-conf-aakhri-sawal", "conf", "drama", "Conference ka aakhri sawaal",
 [L("n", "Day five. Conference। सिर्फ़ दो minute। और President का आख़िरी सवाल।", "iop_wide", "Day 5 | Sirf *2 *minute@0.35 | *Aakhri sawaal@0.7", "tense"),
  L("io", "अगर आज recommend नहीं हुए, तो क्या करोगे?", "iop_io_ecu", "Agar aaj *recommend *nahi hue | toh?@0.6", "tense", io="cold", gio="lens@0.2", music="stop", sfx="low_boom@0.6:-3"),
  L("hero", "Sir... मैं... private job कर लूँगा।", "iop_hero", "Sir... *private *job kar lunga", "tense", hero="nervous, doubtself@0.5", hhero="fidget"),
  L("n", "गलत। Board ने सुना: पहली ठोकर पे, सपना छोड़ दिया।", "iop_io", "*Galat | Board ne suna: *sapna *chhod *diya@0.4", "sad", io="letdown"),
  L("hero", "Sir, मैं फिर आऊँगा। और जो कमी आज दिखी, उस पे काम करके आऊँगा।", "iop_hero_ecu", "Sir, *phir *aaunga | *Kami *pe *kaam karke@0.5", "hope", hero="resolve", hhero="fist", gio="no"),
  L("io", "अच्छा जवाब।", "iop_io", "*Accha *jawab", "hope", io="calm, happy@0.4", hio="steeple"),
  rows3("सही जवाब में तीन चीज़ें: goal वही, कमी मानो, और plan बताओ।", ["Goal wahi", "Kami maano", "Plan batao"]),
  ask("तुम क्या जवाब देते? Comment करो।", "Tum kya *jawab dete? 👇")],
 "Conference ka aakhri sawaal: \"Agar aaj recommend nahi hue toh?\" 😶\n\n❌ \"Private job kar lunga\"\n✅ \"Phir aaunga, jo kami dikhi uspe kaam karke\"\nGoal wahi, kami maano, plan batao.\n\nTum kya jawab dete? Comment karo 👇",
 ("SAHI JAWAB", "3 CHEEZEIN", ["Goal wahi", "Kami maano", "Plan batao"]), {"end2": "TUMHARA JAWAB", "end3": "Comment karo"}, "AAKHRI|SAWAAL", "DAY 5 CONFERENCE:")

reel("nl8-conf-2-minute", "conf", "info", "Conference ke 2 minute mein kya hota hai",
 [L("hero", "Sir, conference में क्या होता है? सिर्फ़ दो minute?", "iop_hero", "Conference mein kya hota hai? | Sirf *2 *minute?@0.55", "calm", hero="doubt", hhero="lap"),
  L("io", "Decision पाँच दिन में बन चुका होता है। Conference में हम बस पक्का करते हैं।", "iop_io", "Decision *5 *din mein ban chuka | Conference = *pakka *karna@0.55", "calm", io="knowing", hio="steeple"),
  L("io", "तीन सवाल लगभग हर बार: कैसा लगा, क्या सीखा, और अगर नहीं हुआ तो?", "iop_io_ecu", "*Kaisa laga? | *Kya seekha?@0.4 | *Agar nahi hua toh?@0.7", "tense", io="calm", gio="lens@0.2"),
  L("hero", "और गलती क्या होती है?", "iop_hero", "Aur *galti kya hoti hai?", "calm", hero="nervous", hhero="fidget"),
  L("io", "शिकायत। Group बुरा था, GTO ने देखा नहीं। Board ये सुनना नहीं चाहता।", "iop_io_ecu", "*Shikayat | Group bura tha, GTO ne dekha nahi@0.4", "tense", io="unimpressed", music="stop", sfx="low_boom@0.1:-5"),
  rows3("Conference में तीन चीज़ें: सीधे बैठो, छोटे जवाब, और शिकायत ज़ीरो।", ["Seedhe baitho", "Chhote jawab", "Shikayat zero"]),
  ask("Conference से पहले सबसे बड़ा डर क्या है? Comment करो।", "Sabse bada *darr? Comment karo 👇")],
 "Day 5 conference: sirf 2 minute. Decision pehle hi ban chuka hota hai. 📌 Save karo\n\n3 sawaal lagbhag har baar:\n1. Kaisa laga?\n2. Kya seekha?\n3. Agar nahi hua toh?\n❌ Galti: shikayat\n\nConference se pehle sabse bada darr kya hai? Comment karo 👇",
 ("CONFERENCE", "2 MINUTE RULES", ["Seedhe baitho", "Chhote jawab", "Shikayat zero"]), {"end2": "DARR?", "end3": "Comment karo"}, "CONFERENCE KE|2 MINUTE", "DAY 5:")

if __name__ == "__main__":
    for name, y in R:
        d = os.path.join(OUT, name); os.makedirs(d, exist_ok=True)
        with open(os.path.join(d, "reel.yaml"), "w", encoding="utf-8") as f:
            f.write(f"# New look: pro set '{y['look']}' (rd's 15% slot; rd OKed the sets 25 Dec 2026). Type: {y['type']}. Generated by tools/batches/batch8_gen.py\n"); yaml.safe_dump(y, f, allow_unicode=True, sort_keys=False, width=1000)
    print(len(R), "reels")
