import os, yaml, sys
OUT = sys.argv[1]
CTA_IO = "IO जैसे cross-questions की practice करनी है? Comment करो PRO।"
CTA = "इन सब की practice एक जगह चाहिए? Comment करो PRO।"
TAGS = "#ssb #ssbinterview #nda #cds #afcat #defenceaspirants #ssbpreparation #ssbarena"

def L(say, shot, **kw):
    d = {}
    if "who" in kw: d["who"] = kw.pop("who")
    d["say"] = say
    if "tags" in kw: d["tags"] = kw.pop("tags")
    d["shot"] = shot
    d.update(kw)
    return d

def end(cta=CTA):
    return L(cta, "end_screen", tags="[energetic] [friendly]", mood="happy")

IOCAST = {"hero": {"look": "calm", "bib": 14, "voice": "Achird"}, "io": {"voice": "Charon"}}
IOTX = {"stampOut": "NOT RECOMMENDED", "stampIn": "RECOMMENDED", "endWord": "PRO", "endLines": ["AI Interview • PIQ", "IO cross-questions", "sab ek jagah"]}
GCAST = {"c7": {"seat": 1, "look": "loud", "bib": 7, "voice": "Puck"}, "c12": {"seat": 2, "look": "shy", "bib": 12, "voice": "Achird"},
         "c4": {"seat": 5, "look": "calm", "bib": 4, "voice": "Achird"}, "gto": {"voice": "Orus"}}
GTX = {"stampOut": "NOT RECOMMENDED", "stampIn": "RECOMMENDED", "endWord": "PRO"}
HCAST = {"c7": {"seat": 2, "look": "loud", "bib": 7, "voice": "Puck"}, "c12": {"seat": 1, "look": "shy", "bib": 12, "voice": "Achird"}, "c4": {"seat": 6, "look": "calm", "bib": 4, "voice": "Achird"}}

R = []
def reel(name, title, cover, caption, lines, cast=IOCAST, texts=IOTX, tempo=1.1):
    R.append((name, {"title": title, "voice": "Sadaltager", "tempo": tempo, "music": "ppdt", "cast": cast, "texts": texts, "cover": cover,
                     "caption": caption.strip() + "\n\n💬 Comment karo \"PRO\", practice ka link DM mein 📩\n📌 Save karo, SSB se pehle kaam aayega.\n\n" + TAGS + "\n", "lines": lines}))

# ===================== IO ROOM =====================
reel("io-3-second-chuppi", "IO ka sawal: 3 weakness",
     {"top": "IO ROOM, SSB DAY 3:", "big": "3 SECOND KI|CHUPPI", "sub": "aur SSB khatam?"},
     "IO ne bas itna poocha: apni 3 weakness batao. Aur candidate chup. 3 second. Tum kya bolte? 👇",
     [L("IO ने बस इतना पूछा… और candidate का SSB वहीं खत्म हो गया।", ["face io", "io_wide"], tags="[ominous] [hushed]", mood="tense"),
      L("अपनी तीन weakness बताओ।", ["face io"], who="io", tags="[calm] [firm]", mood="tense", act={"io": "write"}),
      L("एक… दो… तीन second। कमरे में सिर्फ पंखे की आवाज़।", ["face hero", "io_lamp"], tags="[slow] [suspenseful]", mood="tense", act={"hero": "scared"}),
      L("Sir… मैं… perfectionist हूँ।", ["face hero"], who="hero", tags="[nervous] [hesitant]", mood="tense", act={"hero": "scared"}),
      L("IO ने pen रख दिया। ये जवाब वो दिन में बीस बार सुनता है।", ["io_over"], tags="[dry]", mood="sad", act={"io": "unimpressed"}, stamp={"hero": "out"}),
      L("गलती weakness में नहीं थी। गलती थी, अपने आप को कभी ईमानदारी से देखा ही नहीं।", ["io_side"], tags="[serious]", mood="sad"),
      L("सही तरीका: एक असली weakness, और उस पे आप अभी क्या कर रहे हो।", ["io_cand"], tags="[confident]", mood="hope"),
      L("Sir, मैं जल्दी nervous हो जाता हूँ, इसलिए college में हर हफ्ते debate में खुद का नाम लिखवाता हूँ।", ["face hero"], who="hero", tags="[honest] [steady]", mood="hope", act={"hero": "happy"}),
      L("ये जवाब IO को बताता है: ये लड़का खुद को जानता है।", ["face io"], tags="[warm]", mood="happy", act={"io": "nod"}, stamp={"hero": "in"}),
      end(CTA_IO)])

reel("io-papa-ka-sapna", "Army kyun? Papa ka sapna",
     {"top": "IO KA SAWAL:", "big": "ARMY|KYUN?", "sub": "ye jawab mat dena"},
     "Army kyun? 'Papa ka sapna hai sir.' IO ka next sawal sunke candidate hil gaya. 👇 Tumhara jawab kya hai?",
     [L("ये एक जवाब हर साल हज़ारों लड़कों को घर भेज देता है।", ["io_wide", "face io"], tags="[ominous] [serious]", mood="tense"),
      L("Army ही क्यों join करनी है?", ["face io"], who="io", tags="[calm] [curious]", mood="calm"),
      L("Sir, ये मेरे papa का सपना है।", ["face hero"], who="hero", tags="[proud] [innocent]", mood="calm", act={"hero": "smile"}),
      L("अच्छा। और तुम्हारा सपना क्या है?", ["face io"], who="io", tags="[softly] [piercing]", mood="tense", act={"io": "squint"}),
      L("बस। यहीं पूरा interview पलट गया।", ["io_over", "io_lamp"], tags="[dramatic] [hushed]", mood="shock", act={"hero": "shock"}, stamp={"hero": "out"}),
      L("Board को officer चाहिए जो खुद चुने, किसी और का सपना ढोने वाला नहीं।", ["io_side"], tags="[serious]", mood="sad"),
      L("सही जवाब में तीन चीज़ें होती हैं: आपकी अपनी कहानी, एक असली moment, और उसके बाद आपने क्या किया।", ["io_cand"], tags="[confident] [clear]", mood="hope"),
      L("Sir, NCC camp में पहली बार किसी ने मुझ पे पूरी टीम छोड़ी। उस दिन समझ आया, मुझे यही ज़िम्मेदारी चाहिए।", ["face hero"], who="hero", tags="[sincere]", mood="hope", act={"hero": "happy"}),
      L("अब IO सुन रहा है।", ["face io"], tags="[warm]", mood="happy", act={"io": "nod"}, stamp={"hero": "in"}),
      end(CTA_IO)])

reel("io-rapid-fire", "IO ke 12 sawal ek saans mein",
     {"top": "IO ROOM:", "big": "12 SAWAL|1 SAANS", "sub": "5ve pe sab atakte hain"},
     "IO ek saans mein 12 sawal poochta hai. Kitne yaad rakh paoge? 👇 Trick end mein hai.",
     [L("आई-ओ एक साँस में बारह सवाल पूछता है… और ज़्यादातर लड़के पाँचवें पे अटक जाते हैं।", ["face io", "io_wide"], tags="[fast] [suspenseful]", mood="tense"),
      L("School, college, दोस्त, teachers, sports, family, और इन सब में तुम्हारी सबसे बड़ी गलती क्या थी?", ["face io"], who="io", tags="[very fast] [firm]", mood="chaos", act={"io": "talk"}),
      L("Candidate ने school से शुरू किया… और family तक आते आते भूल गया कि सवाल क्या था।", ["face hero", "io_over"], tags="[amused] [quick]", mood="tense", act={"hero": "scared"}),
      L("Sir… sorry, आखिरी सवाल क्या था?", ["face hero"], who="hero", tags="[nervous]", mood="tense", act={"hero": "scared"}, stamp={"hero": "out"}),
      L("IO याददाश्त नहीं देख रहा। वो देख रहा है कि pressure में आपका दिमाग order में चलता है या नहीं।", ["io_side"], tags="[serious]", mood="sad"),
      L("Trick: सवाल सुनते हुए उँगलियों पे गिनो, और जवाब उसी order में दो।", ["io_cand", "face hero"], tags="[confident] [clear]", mood="hope", act={"hero": "nod"}),
      L("और अगर एक छूट जाए? बोलो, sir, एक सवाल दोबारा बताएंगे? ये गलती नहीं, honesty है।", ["face io"], tags="[warm]", mood="happy", act={"io": "smile"}, stamp={"hero": "in"}),
      end(CTA_IO)])

reel("io-girlfriend-sawal", "IO: girlfriend hai?",
     {"top": "IO NE POOCHA:", "big": "GIRLFRIEND|HAI?", "sub": "jhooth bola toh..."},
     "IO ne poocha: girlfriend hai? Candidate ne turant bola 'No sir'. Phir kya hua? 👇",
     [L("आई-ओ ने पूछा, girlfriend है? और candidate ने वो किया जो ज़्यादातर लड़के करते हैं।", ["face io", "io_wide"], tags="[playful] [suspenseful]", mood="tense"),
      L("कोई ख़ास दोस्त? Girlfriend?", ["face io"], who="io", tags="[casual] [slight smile]", mood="calm", act={"io": "smile"}),
      L("No sir! बिलकुल नहीं sir।", ["face hero"], who="hero", tags="[too quick] [nervous]", mood="tense", act={"hero": "scared"}),
      L("दो मिनट बाद, IO: weekend पे कहाँ जाते हो? किसके साथ? और कहानी खुद खुल गई।", ["io_over", "face hero"], tags="[amused]", mood="shock", act={"hero": "shock"}, stamp={"hero": "out"}),
      L("Girlfriend होना कोई problem नहीं है। झूठ बोलना है।", ["io_side"], tags="[serious] [firm]", mood="sad"),
      L("IO ये देखता है कि आप relationships को कितनी maturity से handle करते हो।", ["io_cand"], tags="[calm]", mood="calm"),
      L("Yes sir, college की दोस्त है। दोनों अपनी तैयारी पे focus करते हैं, वो भी exam दे रही है।", ["face hero"], who="hero", tags="[honest] [relaxed]", mood="hope", act={"hero": "happy"}),
      L("सीधा, सच, और बात खत्म।", ["face io"], tags="[warm]", mood="happy", act={"io": "nod"}, stamp={"hero": "in"}),
      end(CTA_IO)])

reel("io-piq-maths", "PIQ mein likha, IO ne pakda",
     {"top": "PIQ FORM KI GALTI:", "big": "IO NE|PAKAD LIYA", "sub": "ek line, poora interview"},
     "PIQ ki ek line pe poora interview ghoom gaya. Tumhare PIQ mein aisi line hai? 👇",
     [L("PIQ form की एक line… और आई-ओ ने पूरा interview उसी पे घुमा दिया।", ["io_piq"], tags="[ominous] [hushed]", mood="tense", piq=2),
      L("तुमने लिखा है, Sports: Cricket। किस level तक खेले?", ["face io"], who="io", tags="[calm] [curious]", mood="calm"),
      L("Sir, school team में… captain था।", ["face hero"], who="hero", tags="[proud] [slightly unsure]", mood="calm"),
      L("Captain? Team का नाम? Last match का score? Opening कौन करता था?", ["face io", "io_over"], who="io", tags="[fast] [piercing]", mood="chaos", act={"io": "point"}),
      L("Sir… वो… एक दो match ही खेले थे।", ["face hero"], who="hero", tags="[nervous] [quiet]", mood="shock", act={"hero": "scared"}, stamp={"hero": "out"}),
      L("PIQ में लिखी हर line, IO के हाथ में एक सवाल है।", ["io_piq"], tags="[serious]", mood="sad"),
      L("Rule simple है: जो लिखा है, उसकी पूरी कहानी तैयार रखो। और जो नहीं किया, वो मत लिखो।", ["io_cand"], tags="[confident] [clear]", mood="hope"),
      L("Mohalle में खेलता था sir, team में नहीं था। पर हर Sunday का match मैं ही organise करता था।", ["face hero"], who="hero", tags="[honest] [smile]", mood="hope", act={"hero": "happy"}),
      L("छोटा सच, बड़े झूठ से ज़्यादा strong है।", ["face io"], tags="[warm]", mood="happy", act={"io": "nod"}, stamp={"hero": "in"}),
      end(CTA_IO)],
     texts={**IOTX, "piq": ["Hobbies: Reading", "Sports: Cricket (Captain)", "NCC: A certificate", "Attempts: 1", "Strength: Leadership"]})

reel("io-newspaper", "Aaj ka newspaper padha?",
     {"top": "IO KA TRAP:", "big": "AAJ KA|NEWSPAPER?", "sub": "'Yes sir' bola toh..."},
     "'Aaj ka newspaper padha?' 'Yes sir.' 'Front page pe kya tha?' 😶 Tum kya bolte? 👇",
     [L("दो second का सवाल… जिसमें सबसे confident लड़के भी फँस जाते हैं।", ["io_wide", "face io"], tags="[suspenseful]", mood="tense"),
      L("आज का newspaper पढ़ा?", ["face io"], who="io", tags="[casual]", mood="calm"),
      L("Yes sir, रोज़ पढ़ता हूँ।", ["face hero"], who="hero", tags="[confident]", mood="calm", act={"hero": "smile"}),
      L("अच्छा। आज front page पे क्या था?", ["face io"], who="io", tags="[softly] [piercing]", mood="tense", act={"io": "squint"}),
      L("और candidate की आँखें दीवार की घड़ी पे जम गईं।", ["face hero", "io_lamp"], tags="[dramatic] [slow]", mood="shock", act={"hero": "shock"}, stamp={"hero": "out"}),
      L("IO को news नहीं चाहिए थी। वो check कर रहा था कि आप 'Yes sir' आदत से बोलते हो या सच में।", ["io_side"], tags="[serious]", mood="sad"),
      L("Fix: आज सुबह की दो headlines याद करके जाओ, और अगर नहीं पढ़ा, तो सीधा बोलो।", ["io_cand"], tags="[confident] [clear]", mood="hope"),
      L("Sir, आज नहीं पढ़ पाया, पर कल की एक बड़ी खबर बता सकता हूँ।", ["face hero"], who="hero", tags="[honest] [steady]", mood="hope", act={"hero": "happy"}),
      L("Honesty plus तैयारी। IO को यही चाहिए।", ["face io"], tags="[warm]", mood="happy", act={"io": "nod"}, stamp={"hero": "in"}),
      end(CTA_IO)])

reel("io-dost-ki-kamiyan", "Best friend ki 3 kamiyan",
     {"top": "IO NE POOCHA:", "big": "DOST KI|3 KAMIYAN", "sub": "dono jawab galat"},
     "IO: apne best friend ki 3 kamiyan batao. Ek ne burai ki, ek ne kaha koi kami nahi. Dono out. Kyun? 👇",
     [L("आई-ओ का ये सवाल दोस्ती नहीं, आपकी नीयत पकड़ता है।", ["face io", "io_wide"], tags="[ominous]", mood="tense"),
      L("अपने best friend की तीन कमियाँ बताओ।", ["face io"], who="io", tags="[calm] [firm]", mood="calm", act={"io": "write"}),
      L("Sir, वो lazy है, झूठ बोलता है, और पैसे वापस नहीं करता।", ["face hero"], who="hero", tags="[eager] [slightly mocking]", mood="tense", act={"hero": "talk"}),
      L("जिस दोस्त की इतनी बुराई… उस पे IO भरोसा करे, या आप पे?", ["io_over"], tags="[dry]", mood="shock", act={"io": "unimpressed"}, stamp={"hero": "out"}),
      L("और 'sir, उसमें कोई कमी नहीं', ये भी out। मतलब आप लोगों को ध्यान से देखते ही नहीं।", ["io_side"], tags="[serious]", mood="sad"),
      L("सही तरीका: कमी, पर इज़्ज़त के साथ, और साथ में उसकी एक खूबी।", ["io_cand"], tags="[confident] [clear]", mood="hope"),
      L("Sir, वो planning में कमज़ोर है, पर मुश्किल में सबसे पहले वही पहुँचता है।", ["face hero"], who="hero", tags="[warm] [sincere]", mood="hope", act={"hero": "happy"}),
      L("Balanced नज़र, यही officer की नज़र है।", ["face io"], tags="[warm]", mood="happy", act={"io": "nod"}, stamp={"hero": "in"}),
      end(CTA_IO)])

reel("io-pehle-5-second", "IO room ke pehle 5 second",
     {"top": "IO ROOM MEIN", "big": "PEHLE 5|SECOND", "sub": "yahin faisla shuru"},
     "Interview ka pehla sawal aane se pehle hi IO bahut kuch note kar chuka hota hai. Pehle 5 second mein kya dikhta hai? 👇",
     [L("आई-ओ के पहले सवाल से पहले ही… पहले पाँच second में आपका interview शुरू हो चुका होता है।", ["io_door", "io_wide"], tags="[suspenseful] [hushed]", mood="tense", act={"hero": "enter"}),
      L("Candidate अंदर आया, बिना पूछे बैठ गया, और नज़रें सीधा फर्श पे।", ["io_wide", "face hero"], tags="[dry]", mood="tense", act={"hero": "nervous"}),
      L("IO ने अभी कुछ नहीं पूछा… पर file पे पहली line लिख दी।", ["face io", "io_piq"], tags="[ominous]", mood="shock", act={"io": "write"}, stamp={"hero": "out"}),
      L("ये तीन चीज़ें IO पहले देखता है: आप कैसे अंदर आते हो, कैसे wish करते हो, और नज़र मिलाते हो या नहीं।", ["io_side"], tags="[serious] [clear]", mood="calm"),
      L("Fix: दरवाज़े पे permission, शांत चाल, Good morning sir, और बैठने से पहले उनके इशारे का इंतज़ार।", ["io_cand"], tags="[confident]", mood="hope"),
      L("Good morning sir।", ["face hero"], who="hero", tags="[calm] [confident]", mood="hope", act={"hero": "happy"}),
      L("Please, बैठो।", ["face io"], who="io", tags="[warm]", mood="happy", act={"io": "smile"}, stamp={"hero": "in"}),
      L("पहली impression दोबारा नहीं मिलती।", ["io_wide"], tags="[firm]", mood="happy"),
      end(CTA_IO)])

reel("io-rafale-bluff", "IO ke saamne bluff",
     {"top": "IO KE SAAMNE", "big": "BLUFF|MAT KARNA", "sub": "'I don't know' galat nahi"},
     "IO ne ek defence ka sawal poocha. Candidate ne guess maara. Phir IO ne agla sawal poocha... 👇 'I don't know sir' bolna galat hai?",
     [L("‘I don’t know sir’ बोलना गलत है? इस candidate ने भी यही सोचा था।", ["face hero", "io_wide"], tags="[curious] [suspenseful]", mood="tense"),
      L("Rafale में कौन सा engine है?", ["face io"], who="io", tags="[calm] [testing]", mood="calm"),
      L("Sir… Rolls Royce का… शायद।", ["face hero"], who="hero", tags="[unsure] [bluffing]", mood="tense", act={"hero": "scared"}),
      L("अच्छा? Thrust कितना है? Kaun सा version?", ["face io"], who="io", tags="[fast] [piercing]", mood="chaos", act={"io": "point"}),
      L("एक guess ने तीन सवाल और खोल दिए। और हर एक पे candidate और नीचे गिरा।", ["io_over"], tags="[dramatic]", mood="shock", act={"hero": "shock"}, stamp={"hero": "out"}),
      L("IO आपकी knowledge नहीं, आपकी integrity नाप रहा था।", ["io_side"], tags="[serious]", mood="sad"),
      L("Sir, ये मुझे ठीक से नहीं पता। आज ही पढ़ूँगा।", ["face hero"], who="hero", tags="[honest] [calm]", mood="hope", act={"hero": "happy"}),
      L("एक line। और IO अगले topic पे चला गया, आपकी इज़्ज़त के साथ।", ["face io"], tags="[warm]", mood="happy", act={"io": "nod"}, stamp={"hero": "in"}),
      end(CTA_IO)])

reel("io-ek-crore", "1 crore mile toh Army?",
     {"top": "IO KA SAWAL:", "big": "1 CRORE|MILE TOH?", "sub": "Army join karoge?"},
     "IO: agar tumhe abhi 1 crore mil jaaye, tab bhi Army join karoge? Sach batao 👇",
     [L("आई-ओ ने एक सवाल में पूरी motivation तोल दी।", ["face io", "io_wide"], tags="[ominous] [hushed]", mood="tense"),
      L("अगर तुम्हें अभी एक करोड़ मिल जाएँ, तब भी Army join करोगे?", ["face io"], who="io", tags="[calm] [curious]", mood="calm", act={"io": "squint"}),
      L("Sir… पहले घर बनवाऊँगा, फिर सोचूँगा।", ["face hero"], who="hero", tags="[laughing] [casual]", mood="calm", act={"hero": "smile"}),
      L("हँसी में निकला सच, file में चला गया।", ["io_piq", "io_over"], tags="[dry]", mood="shock", act={"io": "write"}, stamp={"hero": "out"}),
      L("और फ़िल्मी जवाब, 'Sir, एक करोड़ ठुकरा दूँगा!' वो भी IO पकड़ लेता है।", ["io_side"], tags="[amused] [serious]", mood="sad"),
      L("सही जवाब ईमानदार होता है: पैसा ज़रूरी है, पर ये वजह नहीं।", ["io_cand"], tags="[confident]", mood="hope"),
      L("Sir, पैसा घर की मदद करेगा। पर जो वर्दी में मिलेगा, वो किसी cheque में नहीं मिलता।", ["face hero"], who="hero", tags="[sincere] [steady]", mood="hope", act={"hero": "happy"}),
      L("सच्चाई और clarity, एक साथ।", ["face io"], tags="[warm]", mood="happy", act={"io": "nod"}, stamp={"hero": "in"}),
      end(CTA_IO)])

# ===================== GTO GROUND =====================
reel("gto-akela-hero", "GTO: sabse zyada kaam, phir bhi out",
     {"top": "GTO GROUND:", "big": "AKELA HERO|OUT", "sub": "sabse zyada kaam kiya, phir bhi"},
     "Poore task mein sabse zyada kaam chest number 7 ne kiya. Phir bhi GTO ne cut kar diya. Kyun? 👇",
     [L("पूरे task में सबसे ज़्यादा पसीना इसी लड़के ने बहाया… और फिर भी जी-टी-ओ ने इसे काट दिया।", ["gto_wide", "gface c7"], tags="[ominous] [dramatic]", mood="tense"),
      L("Progressive group task। Planks, rope, drum, और बीच में red zone।", ["gto_pgt"], tags="[clear]", mood="calm"),
      L("हटो सब! मुझे पता है कैसे करना है!", ["gface c7"], who="c7", tags="[yelling] [bossy]", mood="chaos", act={"c7": "shout"}),
      L("Chest seven ने plank उठाया, idea किसी का नहीं सुना, और बाकी group बस खड़ा देखता रहा।", ["gto_group", "gface c12"], tags="[fast]", mood="chaos", act={"c12": "sad", "c4": "sad"}),
      L("जी-टी-ओ ने clipboard पे लिखा… और task पूरा होने से पहले ही।", ["gto_officer"], tags="[ominous]", mood="shock", act={"gto": "write"}, stamp={"c7": "out"}),
      L("जी-टी-ओ को मज़दूर नहीं चाहिए। leader चाहिए जो सबको काम में लगाए।", ["gface gto"], tags="[serious] [firm]", mood="sad"),
      L("Chest four, तुम्हारा idea अच्छा है, तुम rope पकड़ो, मैं drum संभालता हूँ।", ["gface c4"], who="c4", tags="[calm] [inclusive]", mood="hope", act={"c4": "point"}),
      L("Group साथ चला। और clipboard पे दूसरा नाम लिखा गया।", ["gto_group"], tags="[warm]", mood="happy", act={"c4": "happy"}, stamp={"c4": "in"}),
      end()], cast=GCAST, texts=GTX)

reel("gto-red-zone", "GTO: red zone chhua",
     {"top": "GTO KA TEST:", "big": "RED ZONE|CHHUA", "sub": "chhupaya ya bataya?"},
     "Red zone ko pair chhu gaya. Kisi ne nahi dekha... GTO ke alawa. Tum kya karte? 👇",
     [L("एक पैर red zone पे पड़ा… और किसी ने नहीं देखा। सिवाय एक इंसान के।", ["gto_pgt", "gto_officer"], tags="[suspenseful] [hushed]", mood="tense"),
      L("Red मतलब out of bounds। छुआ, तो पूरा structure फिर से।", ["gface gto"], who="gto", tags="[firm] [loud]", mood="calm"),
      L("Chest twelve का जूता red पे लगा। उसने चुपचाप पैर हटाया… और आगे बढ़ गया।", ["gface c12", "gto_group"], tags="[slow] [dramatic]", mood="tense", act={"c12": "scared"}),
      L("उसे लगा उसने बचा लिया।", ["gface c12"], tags="[dry]", mood="tense", act={"c12": "nervous"}),
      L("जी-टी-ओ के clipboard पे… एक शब्द: honesty, cross।", ["gto_officer"], tags="[ominous]", mood="shock", act={"gto": "write"}, stamp={"c12": "out"}),
      L("Task फिर से करना कोई हार नहीं। छुपाना है।", ["gface gto"], tags="[serious]", mood="sad"),
      L("Sir, मेरा पैर red पे लगा। हम वापस start करेंगे।", ["gface c4"], who="c4", tags="[honest] [loud] [calm]", mood="hope", act={"c4": "stand"}),
      L("Group पीछे गया। पर ये लड़का board की नज़र में आगे निकल गया।", ["gto_group"], tags="[warm] [inspiring]", mood="happy", act={"c4": "happy"}, stamp={"c4": "in"}),
      end()], cast=GCAST, texts=GTX)

reel("gto-snake-race", "Snake race: ruka ya bhaga?",
     {"top": "SNAKE RACE:", "big": "RUKA YA|BHAGA?", "sub": "GTO ki asli nazar"},
     "Snake race mein ek saathi gir gaya. Aadhe group ne race dekhi, ek ne saathi. GTO ne kise note kiya? 👇",
     [L("Snake race में जीतने वाला group नहीं… GTO की नज़र में ये लड़का जीता।", ["gto_snake", "gto_wide"], tags="[suspenseful]", mood="tense"),
      L("Snake race: पूरा group एक भारी साँप उठाकर obstacles पार करता है।", ["gto_snake"], tags="[clear] [energetic]", mood="calm"),
      L("बीच में chest twelve गिर गया। और group… आगे भागता रहा।", ["gface c12", "gto_group"], tags="[dramatic] [fast]", mood="chaos", act={"c12": "cry", "c7": "shout"}),
      L("चलो चलो! time जा रहा है!", ["gface c7"], who="c7", tags="[yelling]", mood="chaos", act={"c7": "shout"}, stamp={"c7": "out"}),
      L("Chest four रुका। हाथ दिया। और फिर साथ चला।", ["gface c4"], tags="[warm] [slow]", mood="hope", act={"c4": "point"}),
      L("उठो, साथ चलते हैं। आख़िर में पूरा group ही finish line पार करेगा।", ["gface c4"], who="c4", tags="[kind] [firm]", mood="hope", act={"c4": "happy"}),
      L("Race के seconds board भूल जाता है। साथी को उठाने वाला हाथ याद रखता है।", ["gto_officer"], tags="[inspiring]", mood="happy", act={"gto": "write"}, stamp={"c4": "in"}),
      end()], cast=GCAST, texts=GTX)

reel("gto-command-task", "Command task: kamzor saathi",
     {"top": "COMMAND TASK:", "big": "KAMZOR|SAATHI MILA", "sub": "GTO ne jaan boojh ke diya"},
     "Command task mein GTO jaan boojh ke sabse kamzor saathi deta hai. Tum use kaise lead karoge? 👇",
     [L("Command task में जी-टी-ओ जानबूझकर आपको group का सबसे कमज़ोर लड़का देता है।", ["gface gto", "gto_wide"], tags="[ominous] [serious]", mood="tense"),
      L("Commander chest seven। Subordinate, chest twelve। पंद्रह मिनट।", ["gface gto"], who="gto", tags="[firm]", mood="calm"),
      L("तुमसे नहीं होगा, बस वहीं खड़े रहो, मैं करता हूँ!", ["gface c7"], who="c7", tags="[annoyed] [bossy]", mood="chaos", act={"c7": "shout", "c12": "sad"}),
      L("और यहीं commander, command भूल गया।", ["gto_officer"], tags="[dry]", mood="shock", act={"gto": "write"}, stamp={"c7": "out"}),
      L("GTO देख रहा था: आप कमज़ोर साथी से काम निकालते हो, या उसे side कर देते हो?", ["gto_pgt"], tags="[serious]", mood="sad"),
      L("Chest twelve, rope तुम पकड़ो, मैं plank दूँगा। तुम सबसे हल्के हो, उस पार तुम जाओगे।", ["gface c4"], who="c4", tags="[calm] [encouraging]", mood="hope", act={"c4": "point", "c12": "smile"}),
      L("कमज़ोर साथी में भी काम ढूँढना, यही officer like quality है।", ["gto_group"], tags="[inspiring]", mood="happy", act={"c4": "happy", "c12": "happy"}, stamp={"c4": "in"}),
      end()], cast=GCAST, texts=GTX)

reel("gto-obstacles-darr", "Individual obstacles ka darr",
     {"top": "GTO OBSTACLES:", "big": "OBSTACLE|CHHOD DIYA?", "sub": "asli galti ye hai"},
     "Individual obstacles mein ek obstacle pe ruk gaye, peeche mude, chhod diya. Ye galti kitni badi hai? 👇",
     [L("Obstacle number five के सामने तीन second रुके… और पूरा GTO day हाथ से निकल गया।", ["gto_obstacles", "gface c12"], tags="[suspenseful] [dramatic]", mood="tense"),
      L("दस obstacles, तीन मिनट। हर एक के अलग points।", ["gto_obstacles"], tags="[clear] [fast]", mood="calm"),
      L("Chest twelve tiger leap के सामने पहुँचा… नीचे देखा… और वापस मुड़ गया।", ["gface c12"], tags="[slow] [tense]", mood="tense", act={"c12": "scared"}),
      L("Sir, ये छोड़ता हूँ।", ["gface c12"], who="c12", tags="[nervous] [quiet]", mood="shock", act={"c12": "sad"}, stamp={"c12": "out"}),
      L("Obstacle छोड़ना points खोना है। पर डर के बिना कोशिश किए मुड़ना, वो GTO के clipboard पे जाता है।", ["gto_officer"], tags="[serious]", mood="sad", act={"gto": "write"}),
      L("Chest four भी गिरा, पर उठा, दोबारा भागा, और number five पार किया।", ["gface c4", "gto_obstacles"], tags="[energetic] [inspiring]", mood="hope", act={"c4": "happy"}),
      L("GTO को perfect athlete नहीं, हार ना मानने वाला चाहिए।", ["gface gto"], tags="[warm]", mood="happy", stamp={"c4": "in"}),
      end()], cast=GCAST, texts=GTX)

reel("gto-chup-ladka", "GTO: chup ladka bhi jeeta",
     {"top": "GROUP TASK:", "big": "CHUP LADKA|JEET GAYA", "sub": "loud hona zaroori nahi"},
     "Poore group task mein wo sirf 3 baar bola. Phir bhi GTO ne usi ka naam likha. Kaise? 👇",
     [L("पूरे group task में ये लड़का सिर्फ तीन बार बोला… और जी-टी-ओ ने इसी का नाम लिखा।", ["gface c4", "gto_wide"], tags="[curious] [suspenseful]", mood="tense"),
      L("बाकी group में सब plan चिल्ला रहे थे। कोई किसी की नहीं सुन रहा था।", ["gto_group"], tags="[fast]", mood="chaos", act={"c7": "shout", "c12": "talk"}),
      L("मेरा plan best है! plank यहाँ रखो!", ["gface c7"], who="c7", tags="[yelling]", mood="chaos", act={"c7": "shout"}, stamp={"c7": "out"}),
      L("Chest four चुप रहा, सबको सुनता रहा… फिर सिर्फ एक बार बोला:", ["gface c4"], tags="[calm] [slow]", mood="hope"),
      L("दोनों के idea मिलाते हैं। drum बीच में, plank ऊपर।", ["gface c4"], who="c4", tags="[calm] [clear]", mood="hope", act={"c4": "point"}),
      L("और group उसी plan पे चल पड़ा। Loud आवाज़ नहीं, काम का idea जीतता है।", ["gto_pgt", "gto_officer"], tags="[inspiring]", mood="happy", act={"gto": "write", "c4": "happy"}, stamp={"c4": "in"}),
      end()], cast=GCAST, texts=GTX)

# ===================== HALL / STATION =====================
reel("oir-ek-sawal-atak", "OIR: ek sawal pe atakna",
     {"top": "SSB SCREENING:", "big": "OIR KI|SABSE BADI GALTI", "sub": "aadhe ladke yahin out"},
     "OIR mein ek sawal pe 2 minute laga diye? Yahi galti aadhe ladkon ko screening mein out karti hai. 👇",
     [L("SSB के पहले दिन, ओ-आई-आर में… एक galti आधे लड़कों को बाहर कर देती है।", ["station_board", "oir_desks"], tags="[ominous] [serious]", mood="tense"),
      L("पचास सवाल, बहुत कम time। और ये लड़का सवाल number seven पे अटका है।", ["oir_desks"], tags="[fast] [tense]", mood="tense"),
      L("दो मिनट… एक series… और बाकी सवाल अभी बाकी हैं।", ["oir_desks"], tags="[slow] [suspenseful]", mood="chaos"),
      L("Time up! Pen नीचे!", ["assessor"], who="assessor", tags="[loud] [firm]", mood="shock"),
      L("Last पंद्रह सवाल खाली। और उनमें आधे सबसे आसान थे।", ["oir_desks", "gd_top"], tags="[sad]", mood="sad"),
      L("Rule: तीस second में नहीं बना, तो छोड़ो, आगे बढ़ो, आखिर में लौटो।", ["blackboard"], tags="[confident] [clear]", mood="hope", board=2),
      L("OIR में ज़्यादा सवाल सही करना ज़रूरी है, एक सवाल जीतना नहीं।", ["gd_wide"], tags="[inspiring]", mood="happy"),
      end()], cast=HCAST, texts={"board": ["Atke toh|chhodo", "30 sec|rule"], "endWord": "PRO", "notice3": "OIR  ·  50 Qs"})

reel("ppdt-hero-mar-gaya", "PPDT: hero mar gaya",
     {"top": "PPDT STORY:", "big": "HERO MAR|GAYA", "sub": "aur candidate bhi out"},
     "PPDT story mein hero mar gaya, sab dukhi. Aur candidate screened out. Positive story kaise likhein? 👇",
     [L("PPDT की story में hero मर गया… और साथ में candidate का SSB भी।", ["ppdt_screen", "face c12"], tags="[dramatic] [hushed]", mood="sad", timer="start"),
      L("धुंधली picture, एक आदमी ज़मीन पे। चार मिनट।", ["ppdt_screen"], tags="[suspenseful]", mood="tense"),
      L("Chest twelve ने लिखा: accident हुआ, कोई मदद को नहीं आया, आदमी मर गया।", ["face c12"], tags="[slow] [sad]", mood="sad", act={"c12": "write"}),
      L("मेरी story में… hero बच नहीं पाया।", ["face c12"], who="c12", tags="[sad] [quiet]", mood="sad", act={"c12": "cry"}, stamp={"c12": "out"}),
      L("Board दुख नहीं, आपका नज़रिया पढ़ता है। Hero मुसीबत में क्या करता है?", ["assessor"], tags="[serious]", mood="calm"),
      L("Picture वही। Story: राहगीर ने first aid दी, लोगों को जोड़ा, ambulance बुलाई, जान बचाई।", ["face c4"], tags="[warm] [confident]", mood="hope", act={"c4": "write"}),
      L("Situation बुरी हो सकती है। आपका hero action लेता है।", ["blackboard"], tags="[inspiring]", mood="happy", board=2, stamp={"c4": "in"}),
      end()], cast=HCAST, texts={"board": ["Hero mar|gaya", "Hero ne|action liya"], "endWord": "PRO"})

reel("gd-sorry-to-interrupt", "GD: sorry to interrupt",
     {"top": "GD MEIN", "big": "'SORRY TO|INTERRUPT'", "sub": "ye line tumhe out karti hai?"},
     "GD mein 'sorry to interrupt' bolke kood pade? Board ise kaise dekhta hai? 👇",
     [L("GD में ये तीन शब्द बोलते ही… board की नज़र आप पे टिक जाती है, गलत वजह से।", ["gd_wide", "face c7"], tags="[ominous]", mood="tense"),
      L("Sorry to interrupt! पर मेरी बात सुनो!", ["face c7"], who="c7", tags="[loud] [pushy]", mood="chaos", act={"c7": "shout"}),
      L("दस मिनट में चौथी बार sorry… और चौथी बार किसी की बात काटी।", ["two c7 c12"], tags="[amused] [fast]", mood="chaos", act={"c12": "sad"}, stamp={"c7": "out"}),
      L("Sorry बोलने से interrupt जायज़ नहीं हो जाता।", ["assessor"], tags="[serious]", mood="sad"),
      L("Chest four ने wait किया, gap आया, और बोला:", ["face c4"], tags="[calm]", mood="hope"),
      L("बारह जो बोल रहा था, उसमें एक point जोड़ता हूँ।", ["face c4"], who="c4", tags="[calm] [clear]", mood="hope", act={"c4": "point", "c12": "smile"}),
      L("दूसरे की बात आगे बढ़ाना, यही GD का असली skill है।", ["turn c4"], tags="[inspiring]", mood="watch c4", act={"c4": "happy"}, stamp={"c4": "in"}),
      end()], cast=HCAST, texts={"board": ["Sorry to|interrupt", "Point|jodta hoon"], "endWord": "PRO"})

reel("ssb-station-sach", "SSB station ka sach",
     {"top": "SSB JUNCTION:", "big": "100 MEIN SE|KITNE?", "sub": "baaki kya galti karte hain"},
     "Is station pe har batch mein sau ladke utarte hain. Wapas jaate waqt kitne recommended hote hain? 👇",
     [L("इस station पे हर batch में सौ लड़के उतरते हैं… वापसी में ज़्यादातर के हाथ में सिर्फ ticket होता है।", ["station_board", "station_crowd", "ticket"], tags="[ominous] [slow]", mood="sad", stamp={"ticket": "out"}),
      L("Recommended? सौ में से गिने चुने।", ["station_clock"], tags="[serious] [hushed]", mood="sad"),
      L("और ज़्यादातर की गलती एक ही होती है: वो SSB को exam समझकर आते हैं।", ["station_crowd", "gate"], tags="[serious]", mood="tense"),
      L("रट्टे वाले answers, copy की हुई stories, और अंदर से कोई तैयारी नहीं।", ["oir_desks", "ppdt_screen"], tags="[fast]", mood="tense"),
      L("SSB पाँच दिन में आपकी असली personality देखता है। वो एक रात में नहीं बनती।", ["gd_wide"], tags="[sincere]", mood="calm"),
      L("Daily थोड़ी practice: WAT, SRT, PPDT, interview। यही फर्क बनाती है।", ["gd_top"], tags="[confident] [inspiring]", mood="hope"),
      end()], cast=HCAST, texts={"endWord": "PRO"})

for name, d in R:
    os.makedirs(os.path.join(OUT, name), exist_ok=True)
    with open(os.path.join(OUT, name, "reel.yaml"), "w", encoding="utf-8") as f:
        f.write(f"# {d['title']} (factory batch 1, 20 Dec 2026)\n")
        yaml.safe_dump(d, f, allow_unicode=True, sort_keys=False, width=1000)
print(len(R), "reels")
