import os, sys, yaml
sys.argv = [sys.argv[0], sys.argv[1]]
OUT = sys.argv[1]
CTA = "इन सब की practice एक जगह चाहिए? Comment करो PRO।"
CTA_IO = "IO जैसे cross-questions की practice करनी है? Comment करो PRO।"
CTA_L = "Lecturette और interview की practice करनी है? Comment करो PRO।"
TAGS = "#ssb #ssbinterview #nda #cds #afcat #defenceaspirants #ssbpreparation #ssbarena"
def L(say, shot, **kw):
    d = {}
    if "who" in kw: d["who"] = kw.pop("who")
    d["say"] = say; d["shot"] = shot; d.update(kw); return d
def end(c=CTA): return L(c, "end_screen", mood="happy")
HERO = {"look": "calm", "bib": 14, "voice": "Achird"}
CONF = {"hero": HERO, "pres": {"voice": "Alnilam"}, "psych": {"voice": "Kore"}, "io": {"voice": "Charon"}, "gto": {"voice": "Orus"}}
HOME = {"hero": HERO, "mom": {"voice": "Sulafat"}, "dad": {"voice": "Iapetus"}}
IOC = {"hero": HERO, "io": {"voice": "Charon"}}
GC = {"c7": {"seat": 1, "look": "loud", "bib": 7, "voice": "Puck"}, "c12": {"seat": 2, "look": "shy", "bib": 12, "voice": "Achird"}, "c4": {"seat": 5, "look": "calm", "bib": 4, "voice": "Achird"}, "gto": {"voice": "Orus"}}
LC = {"hero": HERO, "c7": {"seat": 2, "look": "loud", "bib": 7}, "c12": {"seat": 1, "look": "shy", "bib": 12}}
TXR = {"stampOut": "NOT RECOMMENDED", "stampIn": "RECOMMENDED", "endWord": "PRO"}
R = []
def reel(name, title, cover, cap, lines, cast, texts=None):
    t = dict(TXR); t.update(texts or {})
    R.append((name, {"title": title, "voice": "Sadaltager", "tempo": 1.1, "music": "ppdt", "cast": cast, "texts": t, "cover": cover,
        "caption": cap.strip() + "\n\n💬 Comment karo \"PRO\", practice ka link DM mein 📩\n📌 Save karo, SSB se pehle kaam aayega.\n\n" + TAGS + "\n", "lines": lines}))

# ---------- DAY 5 CONFERENCE ----------
reel("conf-agar-reject", "Conference: agar recommend nahi hue toh?",
 {"top": "SSB DAY 5, CONFERENCE:", "big": "AGAR REJECT|HUE TOH?", "sub": "90 second ka asli test"},
 "Day 5 conference mein President ne bas ek sawal poocha. Tumhara jawab kya hota? 👇",
 [L("पाँच दिन की मेहनत… और फैसला सिर्फ नब्बे second की conference में।", ["conf_door", "conf_wide"], mood="tense", act={"hero": "enter"}),
  L("पूरा board सामने। बीच में President।", ["conf_board"], mood="tense"),
  L("अगर इस बार recommend नहीं हुए, तो क्या करोगे?", ["bface pres"], who="pres", mood="tense"),
  L("Sir… पता नहीं sir। शायद कोई और job देखूँगा।", ["conf_hero"], who="hero", mood="shock", act={"hero": "scared"}, stamp={"hero": "out"}),
  L("ये जवाब board को बता देता है कि ये सपना कितना कमज़ोर है।", ["conf_back"], mood="sad"),
  L("Board हार नहीं, आपका इरादा देखता है।", ["bface psych"], mood="calm"),
  L("Sir, जो कमी रह गई उस पे काम करूँगा, और अगली बार और बेहतर होकर आऊँगा।", ["conf_hero"], who="hero", mood="hope", act={"hero": "happy"}),
  L("President ने सिर हिलाया। Conference खत्म।", ["bface pres", "conf_wide"], mood="happy", act={"pres": "nod"}, stamp={"hero": "in"}),
  end()], CONF)

reel("conf-gto-report", "Conference: GTO ki report",
 {"top": "DAY 5 BOARD:", "big": "GTO NE|SAB BATA DIYA", "sub": "ab kya bologe?"},
 "Conference mein President ne GTO ki report padhi: 'tumne group ko dominate kiya'. Defend karoge ya maanoge? 👇",
 [L("Conference में President ने GTO की report उठाई… और candidate का चेहरा उतर गया।", ["conf_wide", "bface pres"], mood="tense"),
  L("GTO कहते हैं, group task में तुमने किसी की नहीं सुनी। क्या कहोगे?", ["bface pres"], who="pres", mood="tense"),
  L("नहीं sir, बाकी सब गलत plan दे रहे थे, इसलिए मुझे ही करना पड़ा।", ["conf_hero"], who="hero", mood="chaos", act={"hero": "angry"}),
  L("Board के सामने board की ही बात काट दी।", ["bface gto", "conf_back"], mood="shock", act={"gto": "unimpressed"}, stamp={"hero": "out"}),
  L("Day 5 पे बहस नहीं, honesty जीतती है।", ["conf_board"], mood="sad"),
  L("Sir, सही है। उस दिन मैं जल्दी में था। अब सबकी बात सुनकर plan बनाने की practice कर रहा हूँ।", ["conf_hero"], who="hero", mood="hope", act={"hero": "happy"}),
  L("गलती मानना भी एक officer like quality है।", ["bface pres"], mood="happy", act={"pres": "smile"}, stamp={"hero": "in"}),
  end()], CONF)

reel("conf-10-second", "Result ke 10 second",
 {"top": "DAY 5, RESULT:", "big": "CHEST NO. 14…", "sub": "SSB ke sabse lambe 10 second"},
 "Result announce hone se pehle ke ye 10 second... SSB ke sabse lambe 10 second hote hain. Tum kis number pe the? 👇",
 [L("SSB के सबसे लंबे दस second… जब chest numbers पढ़े जाते हैं।", ["conf_wide", "conf_hero"], mood="tense"),
  L("पाँच दिन… OIR, PPDT, psych, GTO, interview… सब एक पल में।", ["conf_board"], mood="tense"),
  L("Recommended candidates हैं… chest number चौदह…", ["bface pres"], who="pres", mood="shock"),
  L("और उस पल candidate को याद आया… वो हर सुबह की practice।", ["conf_hero"], mood="hope", act={"hero": "wet"}, stamp={"hero": "in"}),
  L("Recommend होने वाले lucky नहीं होते। वो रोज़ थोड़ा थोड़ा तैयार होते हैं।", ["conf_back"], mood="happy"),
  L("Mock interview, WAT, SRT, PPDT, रोज़ बीस मिनट।", ["bface psych"], mood="hope", act={"psych": "smile"}),
  end()], CONF)

reel("conf-psych-wat", "Psych ne WAT padha",
 {"top": "DAY 5:", "big": "PSYCH NE|WAT PADHA", "sub": "ek word, poora sach"},
 "Conference mein psychologist ne tumhara ek WAT sentence padh ke sunaya. Sharminda hoge ya proud? 👇",
 [L("Conference में psychologist ने candidate का एक WAT sentence सबके सामने पढ़ दिया।", ["bface psych", "conf_wide"], mood="tense"),
  L("Word था, Failure। तुमने लिखा, Failure मेरी ज़िन्दगी का हिस्सा है। ऐसा क्यों?", ["bface psych"], who="psych", mood="tense"),
  L("Sir… वो… जल्दी में लिख दिया था।", ["conf_hero"], who="hero", mood="shock", act={"hero": "scared"}, stamp={"hero": "out"}),
  L("WAT में लिखा हर शब्द, आपके दिमाग की असली तस्वीर है। Board उसे पढ़ता है।", ["conf_back"], mood="sad"),
  L("Failure पे positive sentence: Failure सिखाता है कि अगली कोशिश कैसे बेहतर करनी है।", ["conf_board"], mood="hope"),
  L("ये आदत exam में नहीं बनती। रोज़ practice से बनती है।", ["bface pres"], mood="happy", act={"pres": "nod"}, stamp={"hero": "in"}),
  end()], CONF)

reel("conf-sawal-hai", "Board se koi sawal?",
 {"top": "CONFERENCE KA END:", "big": "KOI SAWAL|HAI?", "sub": "ye mat poochna"},
 "President ne poocha: 'Board se kuch poochna hai?' Candidate ne jo poocha, board hans pada. 👇",
 [L("Conference के आख़िर में President ने पूछा… और candidate ने गलत सवाल पूछ लिया।", ["conf_wide", "bface pres"], mood="tense"),
  L("कुछ पूछना चाहते हो board से?", ["bface pres"], who="pres", mood="calm", act={"pres": "smile"}),
  L("Sir… result कब आएगा? और मेरा हुआ या नहीं?", ["conf_hero"], who="hero", mood="shock", act={"hero": "nervous"}),
  L("Board के चेहरे पे हल्की मुस्कान। पर file में ये बात चली गई।", ["conf_board", "bface psych"], mood="sad", act={"psych": "unimpressed"}, stamp={"hero": "out"}),
  L("Result का सवाल बेचैनी दिखाता है। सवाल न हो, तो No sir, thank you, बिलकुल ठीक है।", ["conf_back"], mood="calm"),
  L("No sir। Thank you for the opportunity।", ["conf_hero"], who="hero", mood="hope", act={"hero": "smile"}),
  L("शांत, confident, और बात खत्म।", ["bface pres"], mood="happy", act={"pres": "nod"}, stamp={"hero": "in"}),
  end()], CONF)

reel("conf-rata-jawab", "Rata hua jawab pakda gaya",
 {"top": "DAY 5 BOARD:", "big": "RATA HUA|JAWAB", "sub": "board ko sab pata hai"},
 "Interview, conference, sab mein same rata hua jawab. Board ne kaise pakda? 👇",
 [L("Interview में भी यही line, conference में भी यही line… और board ने पकड़ लिया।", ["conf_wide", "bface io"], mood="tense"),
  L("Army क्यों? एक line में।", ["bface pres"], who="pres", mood="calm"),
  L("Sir, I want to serve my nation with honour, courage and…", ["conf_hero"], who="hero", mood="tense", act={"hero": "talk"}),
  L("यही शब्द। Same order में। IO ने file देखी, फिर President को।", ["bface io"], mood="shock", act={"io": "unimpressed"}, stamp={"hero": "out"}),
  L("रटे हुए जवाब सुनने में अच्छे लगते हैं। पर board को इंसान चाहिए, tape recorder नहीं।", ["conf_back"], mood="sad"),
  L("Sir, NCC camp की वो सुबह, जब पहली बार किसी ने मुझे सलाम किया, बस तभी तय कर लिया था।", ["conf_hero"], who="hero", mood="hope", act={"hero": "happy"}),
  L("अपनी कहानी, अपने शब्दों में।", ["bface pres"], mood="happy", act={"pres": "smile"}, stamp={"hero": "in"}),
  end()], CONF)

# ---------- HOME ----------
reel("home-call-up-letter", "Call up letter aaya",
 {"top": "GHAR PE:", "big": "CALL UP|LETTER AAYA", "sub": "papa ne kya kaha?"},
 "Call up letter aaya. Mummy khush, papa chup. Phir papa ne ek line boli jo har aspirant ko sunni chahiye 👇",
 [L("Call up letter आया… और घर में दो तरह के चेहरे।", ["home_wide", "home_letter"], mood="tense", act={"hero": "enter", "mom": "beam"}),
  L("मेरा बेटा फ़ौजी बनेगा!", ["hface mom"], who="mom", mood="happy", act={"mom": "happy"}),
  L("पहले selection तो हो जाए। सुना है सौ में से गिने चुने होते हैं।", ["hface dad"], who="dad", mood="tense", act={"dad": "unimpressed"}),
  L("Candidate चुप। Calendar पे तारीख, सिर्फ चालीस दिन दूर।", ["home_cal", "hface hero"], mood="sad", act={"hero": "worried"}),
  L("Papa, सौ में से गिने चुने वही होते हैं, जो रोज़ तैयारी करते हैं। मैं आज से रोज़ करूँगा।", ["hface hero"], who="hero", mood="hope", act={"hero": "smile"}),
  L("तो फिर आज से। मैं रोज़ पूछूँगा।", ["hface dad"], who="dad", mood="happy", act={"dad": "smile"}),
  L("चालीस दिन काफी हैं। अगर हर दिन गिना जाए।", ["home_wide"], mood="happy"),
  end()], HOME)

reel("home-screened-out-wapas", "Screened out, ghar wapas",
 {"top": "SCREENED OUT KE BAAD:", "big": "GHAR KI|CHUPPI", "sub": "papa ne kya kaha"},
 "Screening mein out hoke ghar aaye. Sabse mushkil pal wahi hota hai. Papa ka ek jawab sab badal deta hai 👇",
 [L("Screening में out होकर घर लौटना… SSB का सबसे भारी सफ़र।", ["home_wide", "home_door"], mood="sad", act={"hero": "enter"}),
  L("Mummy ने कुछ नहीं पूछा। बस पानी का glass रख दिया।", ["hface mom"], mood="sad", act={"mom": "sad"}),
  L("Papa, मुझसे नहीं होगा।", ["hface hero"], who="hero", mood="sad", act={"hero": "cry"}),
  L("एक बार गिरने से कोई हारता नहीं। ये बता, गलती कहाँ हुई?", ["hface dad"], who="dad", mood="hope"),
  L("और यहीं से असली तैयारी शुरू हुई। Rejection का कारण लिखा, और उसी पे काम।", ["home_sofa", "home_cal"], mood="hope"),
  L("Screening में ज़्यादातर गलतियाँ PPDT और OIR की practice से ठीक होती हैं।", ["home_wide"], mood="happy", act={"hero": "smile"}),
  end()], HOME)

reel("home-papa-5-din", "Papa: SSB mein 5 din kya?",
 {"top": "PAPA NE POOCHA:", "big": "5 DIN MEIN|KYA HOTA HAI?", "sub": "30 second mein samjho"},
 "Papa ne poocha: SSB mein 5 din kya karte ho? Ye reel save karo, ghar walon ko bhi dikhao 👇",
 [L("Papa ने पूछा, SSB में पाँच दिन क्या करते हो? और candidate ने तीस second में समझा दिया।", ["home_wide", "hface dad"], mood="calm"),
  L("पाँच दिन क्या करते हो वहाँ?", ["hface dad"], who="dad", mood="calm", act={"dad": "squint"}),
  L("Day one screening: OIR और PPDT। Day two psychology: TAT, WAT, SRT और SD।", ["hface hero"], who="hero", mood="calm", act={"hero": "talk"}),
  L("Day three और four, GTO ground के tasks, और बीच में IO का interview।", ["hface hero", "home_sofa"], who="hero", mood="hope", act={"hero": "talk"}),
  L("और Day five, conference। पूरा board मिलकर फैसला करता है।", ["hface hero"], who="hero", mood="hope"),
  L("मतलब पढ़ाई नहीं, इंसान परखते हैं।", ["hface mom"], who="mom", mood="happy", act={"mom": "smile"}),
  L("बिलकुल। और इंसान बनने की practice रोज़ होती है।", ["home_wide"], mood="happy"),
  end()], HOME)

reel("home-mummy-ka-darr", "Mummy ka darr",
 {"top": "MUMMY NE KAHA:", "big": "ARMY MAT|JAANA", "sub": "tumhara jawab?"},
 "Mummy ne kaha: Army mein khatra hai, mat jaa. Tumhara jawab kya hota? Yahi jawab IO bhi sunna chahta hai 👇",
 [L("Mummy का एक सवाल… और उसका जवाब ही आपका IO interview का सबसे अच्छा जवाब है।", ["home_wide", "hface mom"], mood="tense"),
  L("Army में बहुत ख़तरा है बेटा। कोई और job कर ले।", ["hface mom"], who="mom", mood="sad", act={"mom": "worried"}),
  L("Candidate पहले चिढ़ गया। आप नहीं समझोगे mummy!", ["hface hero"], who="hero", mood="chaos", act={"hero": "angry"}),
  L("ग़ुस्सा जवाब नहीं है। डर को समझना जवाब है।", ["home_sofa"], mood="sad"),
  L("Mummy, ख़तरा है, पर training उससे बड़ी है। और मैं वो काम करना चाहता हूँ जिस पे आपको गर्व हो।", ["hface hero"], who="hero", mood="hope", act={"hero": "soft"}),
  L("Mummy ने कुछ नहीं कहा। बस आँखें भर आईं।", ["hface mom"], mood="happy", act={"mom": "wet"}),
  L("Family को convince करना, motivation का सबसे सच्चा test है।", ["home_wide"], mood="happy"),
  end(CTA_IO)], HOME)

# ---------- LECTURETTE ----------
reel("lect-topic-chuno", "Lecturette: topic kaise chunein",
 {"top": "LECTURETTE:", "big": "GALAT TOPIC|CHUNA", "sub": "3 minute ka jaal"},
 "Lecturette mein 4 topic milte hain. Sabse smart topic chuna aur 40 second mein khatam. Kaun sa chunoge? 👇",
 [L("चार topics, तीन minute की तैयारी… और ज़्यादातर लड़के पहले ही second में हार जाते हैं।", ["lect_board", "lect_wide"], mood="tense", lect=0),
  L("Candidate ने सबसे भारी topic उठाया, Agniveer, क्योंकि वो impressive लगा।", ["lect_board"], mood="tense", lect=2),
  L("Sir, Agniveer… एक scheme है… जो… बहुत अच्छी है…", ["lect_face"], who="hero", mood="shock", act={"hero": "nervous"}),
  L("चालीस second बाद, कहने को कुछ नहीं बचा।", ["lect_wide", "lect_face"], mood="sad", stamp={"hero": "out"}),
  L("Rule: वो topic चुनो जिस पे तीन minute बोल सको, जो smart लगे वो नहीं।", ["lect_board"], mood="hope", lect=3),
  L("My hero, मेरे दादाजी, जिन्होंने बासठ की लड़ाई देखी…", ["lect_face"], who="hero", mood="hope", act={"hero": "happy"}),
  L("अपनी कहानी पे आप कभी अटकते नहीं।", ["lect_wide"], mood="happy", stamp={"hero": "in"}),
  end(CTA_L)], LC, {"lectCards": ["Social media", "Agniveer", "My hero", "Climate"]})

reel("lect-pehli-line", "Lecturette ki pehli line",
 {"top": "LECTURETTE:", "big": "PEHLI LINE|BORING?", "sub": "group 5 second mein so gaya"},
 "Lecturette ki pehli line se hi group decide kar leta hai sunna hai ya nahi. Aisi line bolo 👇",
 [L("Lecturette की पहली line में ही group तय कर लेता है, सुनना है या नहीं।", ["lect_wide", "lect_face"], mood="tense"),
  L("Good morning everyone। आज मेरा topic है, Social media।", ["lect_face"], who="hero", mood="calm"),
  L("और GD वाले चेहरे… उबासी।", ["face c7", "face c12"], mood="sad", act={"c7": "unimpressed", "c12": "dazed"}, stamp={"hero": "out"}),
  L("Fix: शुरुआत एक सवाल या एक चौंकाने वाले fact से करो।", ["lect_board"], mood="hope", lect=1),
  L("आपने आज अपना phone कितनी बार unlock किया? सौ से ज़्यादा? यही है social media की ताक़त।", ["lect_face"], who="hero", mood="hope", act={"hero": "point"}),
  L("अब सबकी नज़र speaker पे।", ["face c7", "lect_wide"], mood="watch hero", act={"c7": "think", "c12": "smile"}, stamp={"hero": "in"}),
  end(CTA_L)], LC)

reel("lect-time-khatam", "Lecturette: time khatam",
 {"top": "LECTURETTE:", "big": "TIME KHATAM,|POINT ADHURA", "sub": "3 minute ka structure"},
 "Lecturette mein 3 minute khatam aur conclusion bacha hi nahi? Ye structure yaad rakho 👇",
 [L("तीन minute खत्म… और speaker अभी भी अपने पहले point पे है।", ["lect_board", "lect_face"], mood="tense"),
  L("तो… climate change के बहुत से कारण हैं, जैसे… पहला…", ["lect_face"], who="hero", mood="tense", act={"hero": "talk"}),
  L("Time up!", ["face c7"], who="c7", mood="shock"),
  L("Conclusion कभी आया ही नहीं।", ["lect_wide"], mood="sad", stamp={"hero": "out"}),
  L("Structure: बीस second intro, तीन points पे दो दो minute नहीं, चालीस चालीस second, और आख़िरी बीस second conclusion।", ["lect_board"], mood="hope", lect=4),
  L("और timer पे नज़र रखो। Board को पूरा विचार चाहिए, अधूरा नहीं।", ["lect_face"], mood="happy", act={"hero": "smile"}, stamp={"hero": "in"}),
  end(CTA_L)], LC)

reel("lect-controversial", "Lecturette: controversial topic",
 {"top": "LECTURETTE:", "big": "EK TARAF|MAT JHUKO", "sub": "controversial topic ka rule"},
 "Lecturette mein controversial topic mila? Ek taraf jhuk gaye toh board kya sochta hai? 👇",
 [L("Controversial topic मिला… और candidate ने एक ही side पकड़ ली।", ["lect_board", "lect_face"], mood="tense", lect=2),
  L("ये scheme पूरी तरह गलत है! इससे कुछ फायदा नहीं!", ["lect_face"], who="hero", mood="chaos", act={"hero": "shout"}),
  L("ग़ुस्से वाला speech board को officer नहीं, activist लगता है।", ["lect_wide"], mood="shock", stamp={"hero": "out"}),
  L("Rule: दोनों पहलू, facts के साथ, और आख़िर में आपकी संतुलित राय।", ["lect_board"], mood="hope"),
  L("इसके फायदे हैं, कुछ चिंताएँ भी हैं। मेरी राय में सही बदलावों के साथ ये scheme काम कर सकती है।", ["lect_face"], who="hero", mood="hope", act={"hero": "nod"}),
  L("Balanced सोच, यही officer की पहचान है।", ["lect_wide"], mood="happy", stamp={"hero": "in"}),
  end(CTA_L)], LC, {"lectCards": ["Social media", "Agniveer", "My hero", "Climate"]})

# ---------- IO + GTO extras ----------
reel("io-ghar-ki-zimmedari", "IO: ghar mein tumhari zimmedari?",
 {"top": "IO KA SAWAL:", "big": "GHAR MEIN|KYA KARTE HO?", "sub": "'kuch nahi sir' = out?"},
 "IO: ghar mein tumhari kya zimmedari hai? 'Kuch nahi sir, padhai karta hoon'. Phir? 👇",
 [L("आई-ओ का ये छोटा सा सवाल… आपकी responsibility का पूरा हिसाब लगा लेता है।", ["face io", "io_wide"], mood="tense"),
  L("घर में तुम्हारी क्या ज़िम्मेदारी है?", ["face io"], who="io", mood="calm"),
  L("कुछ नहीं sir। Mummy सब करती हैं, मैं बस पढ़ाई करता हूँ।", ["face hero"], who="hero", mood="calm", act={"hero": "smile"}),
  L("IO ने लिखा: dependent।", ["io_piq", "io_over"], mood="shock", act={"io": "write"}, stamp={"hero": "out"}),
  L("Officer पचास जवानों की ज़िम्मेदारी लेता है। Board देखता है, शुरुआत घर से हुई या नहीं।", ["io_side"], mood="sad"),
  L("Sir, सुबह दूध और सब्ज़ी मैं लाता हूँ, और छोटी बहन को maths पढ़ाता हूँ।", ["face hero"], who="hero", mood="hope", act={"hero": "happy"}),
  L("छोटे काम, बड़ा संकेत।", ["face io"], mood="happy", act={"io": "nod"}, stamp={"hero": "in"}),
  end(CTA_IO)], IOC)

reel("io-free-time", "IO: free time mein kya?",
 {"top": "IO KA SAWAL:", "big": "FREE TIME|MEIN KYA?", "sub": "'phone' bola toh?"},
 "IO: free time mein kya karte ho? Sach bolo ya jhooth? Dono ka anjaam dekho 👇",
 [L("Free time का सवाल… जहाँ सबसे ज़्यादा झूठ बोले जाते हैं।", ["io_wide", "face io"], mood="tense"),
  L("Free time में क्या करते हो?", ["face io"], who="io", mood="calm"),
  L("Sir, books पढ़ता हूँ, और meditation करता हूँ।", ["face hero"], who="hero", mood="calm", act={"hero": "smile"}),
  L("कौन सी book? Last page पे क्या था? Meditation कब से?", ["face io"], who="io", mood="chaos", act={"io": "point"}),
  L("झूठ की कहानी तीसरे सवाल पे टूट गई।", ["io_over"], mood="shock", act={"hero": "shock"}, stamp={"hero": "out"}),
  L("Sir, सच कहूँ तो ज़्यादा time phone पे जाता है। इसलिए अब शाम को एक घंटा running रखा है।", ["face hero"], who="hero", mood="hope", act={"hero": "happy"}),
  L("सच, और सुधार का plan। IO को यही चाहिए।", ["face io"], mood="happy", act={"io": "nod"}, stamp={"hero": "in"}),
  end(CTA_IO)], IOC)

reel("io-dost-kitne", "IO: kitne dost hain?",
 {"top": "IO KA SAWAL:", "big": "KITNE DOST|HAIN?", "sub": "'bahut sir' galat hai"},
 "IO: tumhare kitne dost hain? 'Bahut sir, 200!' IO ka next sawal sab khol deta hai 👇",
 [L("Kitne दोस्त हैं? ये गिनती का नहीं, रिश्तों का सवाल है।", ["face io", "io_wide"], mood="tense"),
  L("तुम्हारे कितने दोस्त हैं?", ["face io"], who="io", mood="calm"),
  L("बहुत sir! दो सौ से ज़्यादा।", ["face hero"], who="hero", mood="calm", act={"hero": "beam"}),
  L("अच्छा। तीन close friends के नाम, और उनकी एक एक problem बताओ।", ["face io"], who="io", mood="tense", act={"io": "squint"}),
  L("और गिनती वहीं रुक गई।", ["face hero", "io_over"], mood="shock", act={"hero": "nervous"}, stamp={"hero": "out"}),
  L("Sir, पाँच close दोस्त हैं। रवि की job गई थी, तो हम सबने मिलकर उसकी interview तैयारी करवाई।", ["face hero"], who="hero", mood="hope", act={"hero": "happy"}),
  L("Numbers नहीं, गहराई।", ["face io"], mood="happy", act={"io": "nod"}, stamp={"hero": "in"}),
  end(CTA_IO)], IOC)

reel("gto-rope-chhoti", "GTO: rope chhoti pad gayi",
 {"top": "GTO TASK:", "big": "ROPE CHHOTI|PAD GAYI", "sub": "ab kya karoge?"},
 "Group task ke beech rope chhoti pad gayi. Aadha group ruk gaya. Ek ne kya kiya? 👇",
 [L("Task के बीच rope छोटी पड़ गई… और पूरा group रुक गया।", ["gto_pgt", "gto_group"], mood="tense"),
  L("Sir, rope छोटी है, ये task हो ही नहीं सकता!", ["gface c7"], who="c7", mood="chaos", act={"c7": "shout"}),
  L("GTO ने कुछ नहीं कहा। बस clipboard पे कुछ लिखा।", ["gto_officer"], mood="shock", act={"gto": "write"}, stamp={"c7": "out"}),
  L("GTO जानबूझकर कम सामान देता है। वो देखता है, आप हल ढूँढते हो या बहाना।", ["gface gto"], mood="sad"),
  L("Rope को plank से बाँधते हैं, plank पुल बनेगा, rope सिर्फ़ सहारा।", ["gface c4"], who="c4", mood="hope", act={"c4": "point"}),
  L("Group फिर चला। Resourcefulness, सबसे कीमती OLQ।", ["gto_group"], mood="happy", act={"c4": "happy"}, stamp={"c4": "in"}),
  end()], GC)

reel("gto-fgt-aakhri", "GTO: final group task",
 {"top": "GTO KA AAKHRI TASK:", "big": "LAST CHANCE|FGT", "sub": "thak gaye toh?"},
 "Final group task: 4 din ki thakaan, aakhri mauka. Yahan log haar maan lete hain. Tum? 👇",
 [L("चार दिन की थकान… और GTO का आख़िरी task। यहीं ज़्यादातर लड़के हार मान लेते हैं।", ["gto_wide", "gto_group"], mood="tense"),
  L("Final group task। पंद्रह मिनट। सबसे आख़िरी मौका।", ["gface gto"], who="gto", mood="tense"),
  L("Chest twelve बैठ गया। अब मुझसे नहीं होगा।", ["gface c12"], who="c12", mood="sad", act={"c12": "cry"}),
  L("आख़िरी task, आख़िरी impression।", ["gto_officer"], mood="shock", act={"gto": "write"}, stamp={"c12": "out"}),
  L("Chest four उसके पास गया। उठो, बस पंद्रह मिनट और, साथ में।", ["gface c4"], who="c4", mood="hope", act={"c4": "point"}),
  L("थकान सबको होती है। पर आख़िरी पल का जोश, board कभी नहीं भूलता।", ["gto_group"], mood="happy", act={"c4": "happy", "c12": "smile"}, stamp={"c4": "in"}),
  end()], GC)

reel("home-recommended-call", "Recommended! Ghar pe phone",
 {"top": "SSB DAY 5 KE BAAD:", "big": "MUMMY, HO|GAYA!", "sub": "ye pal tumhara bhi ho sakta hai"},
 "Recommended hone ke baad ghar pe pehla phone... Ye pal tumhare ghar bhi aa sakta hai. Comment karo PRO 👇",
 [L("SSB के बाद का वो एक phone call… जिसका हर घर इंतज़ार करता है।", ["home_wide", "hface mom"], mood="tense"),
  L("Mummy phone को घूर रही है। Papa newspaper पढ़ने का नाटक कर रहे हैं।", ["home_sofa", "hface dad"], mood="tense", act={"mom": "worried", "dad": "think"}),
  L("दरवाज़ा खुला। Bag नीचे। और बस इतना कहा…", ["home_door"], mood="tense", act={"hero": "enter"}),
  L("Mummy… recommended हो गया!", ["hface hero"], who="hero", mood="happy", act={"hero": "beam"}, stamp={"hero": "in"}),
  L("Mummy की आँखों में आँसू, papa ने पहली बार गले लगाया।", ["hface mom", "hface dad"], mood="happy", act={"mom": "wet", "dad": "smile"}),
  L("ये पल किस्मत से नहीं, रोज़ की छोटी practice से आता है।", ["home_wide"], mood="hope"),
  end()], HOME)

for name, d in R:
    os.makedirs(os.path.join(OUT, name), exist_ok=True)
    with open(os.path.join(OUT, name, "reel.yaml"), "w", encoding="utf-8") as f:
        f.write(f"# {d['title']} (factory batch 2, 21 Dec 2026)\n"); yaml.safe_dump(d, f, allow_unicode=True, sort_keys=False, width=1000)
print(len(R), "reels")
