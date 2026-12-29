"""SSB Stay x SSB Arena: the 10 collab scripts (only facts rd confirmed: dormitory, very affordable, SSB candidates, Jalandhar / Prayagraj / Bhopal).
One line = one voice take: (who, "say | in phrases", "caption | in the same phrases", {options}). gap = seconds of silence after the line."""
N, IO = "narrator", "io"
VOICES = {"narrator": "Achird", "io": "Charon", "papa": "Algenib", "ravi": "Puck", "kabir": "Fenrir", "manoj": "Umbriel", "sameer": "Zubenelgenubi", "nikhil": "Umbriel", "ladka": "Puck", "rahul": "Umbriel", "vikram": "Zubenelgenubi", "dost": "Puck", "officer": "Orus"}
R = {}
R["ssbstay-01-papa"] = [
 (IO, "पापा क्या करते हैं?", "*PAPA* kya karte hain?", {"gap": .25}),
 (N, "एक सीधा सवाल।| और candidate ने झूठ बोल दिया।", "Ek seedha sawaal| aur candidate ne *JHOOTH* bol diya", {}),
 ("ravi", "Sir... transport का business है।", "Sir... *transport* ka business hai", {"gap": .3}),
 (IO, "अच्छा?| कितनी गाड़ियाँ हैं?", "Achha?| *Kitni* gaadiyan hain?", {"gap": .3}),
 ("ravi", "Sir... एक।", "Sir... *ek*", {"gap": .3}),
 (IO, "कौनसी?", "*KAUNSI?*", {"gap": 1.1}),
 ("ravi", "Sir...| auto।", "Sir...| *AUTO*", {"gap": .55, "maxgap": .6}),
 (N, "और सबसे चुभने वाली बात?| वही पापा, पिछली रात,| उसका bag उठाकर, उसे SSB Stay तक छोड़ने आए थे।| SSB candidates के लिए dormitory,| बहुत ही affordable दाम में,| ताकि बेटा, SSB से पहले चैन से सो सके।", "Aur sabse chubhne wali baat?| Wahi papa, pichhli raat| uska *BAG* uthakar use *SSB STAY* tak chhodne aaye the| SSB candidates ke liye *dormitory*| bahut hi *AFFORDABLE* daam mein| taaki beta SSB se pehle *chain se* so sake", {"gap": .4}),
 (IO, "Auto चलाने में, शर्म कैसी?", "Auto chalane mein *sharam* kaisi?", {"gap": .4}),
 ("ravi", "Sir, शर्म नहीं थी।| डर था, कि आप मुझे छोटा समझेंगे।", "Sir, sharam nahi thi| *DARR* tha, ki aap mujhe *chhota* samjhenge", {"gap": .5, "maxgap": .35}),
 (IO, "पापा का काम, तुम्हें छोटा नहीं करता।| झूठ करता है।", "Papa ka kaam tumhe chhota nahi karta| *JHOOTH* karta hai", {"gap": .5, "maxgap": .4}),
 (N, "PIQ में पापा का जो काम है,| वही लिखो।| और सिर उठाकर बोलो।", "PIQ mein papa ka jo kaam hai| *WAHI* likho| Aur *sir uthakar* bolo", {"gap": .3}),
 (N, "SSB Arena का AI IO,| तुम्हारी PIQ पढ़कर, ऐसे ही cross question करता है।| Comment करो PRO,| link DM में भेज दूँगा।", "SSB Arena ka *AI IO*| tumhari PIQ padhkar aise hi *cross question* karta hai| Comment karo *PRO*| link *DM* mein bhej dunga", {}),
]
R["ssbstay-02-wallet"] = [
 (N, "Wallet गायब!| कल सुबह SSB है।| और तुम, एक अनजान शहर के station पर खड़े हो।| क्या करोगे?", "!*WALLET* GAYAB!| Kal subah *SSB* hai| aur tum ek anjaan sheher ke *station* par khade ho| *Kya karoge?*", {"gap": .3}),
 (N, "ये एक SRT है।| असली SSB में, ऐसी साठ situations आती हैं,| तीस minute में।| यानी हर एक पे,| सिर्फ तीस second।", "Ye ek *SRT* hai| Asli SSB mein aisi *60* situations aati hain| *30 MINUTE* mein| Yaani har ek pe| !Sirf *30 SECOND*", {"gap": .3}),
 (N, "सोचो,| time शुरू।", "Socho...| *TIME* shuru", {"gap": 2.6}),
 (N, "ज़्यादातर लोग लिखते हैं,| घबरा गया, और पापा को call किया।| बस।| Problem, वहीं की वहीं।", "Zyadatar log likhte hain| *ghabra gaya*, aur papa ko call kiya| Bas.| Problem *wahin ki wahin*", {"gap": .35}),
 (N, "अब दूसरा जवाब देखो।| Railway police में report की।| Bank को call करके, card block करवाया।| UPI से auto लिया,| और time पर, अपनी dormitory पहुँच गया।", "Ab *DOOSRA* jawab dekho| Railway police mein *report* ki| Bank ko call karke *card block* karwaya| *UPI* se auto liya| aur *time par* apni dormitory pahunch gaya", {"gap": .35}),
 (N, "और ये आखिरी line, तभी लिख पाओगे,| जब रुकने की जगह पहले से पता हो।| जैसे, SSB Stay।| SSB candidates के लिए dormitory,| बहुत ही affordable दाम में,| Jalandhar, Prayagraj और Bhopal में।", "Aur ye aakhri line tabhi likh paoge| jab *rukne ki jagah* pehle se pata ho| Jaise *SSB STAY*| SSB candidates ke liye *dormitory*| bahut hi *AFFORDABLE* daam mein| *Jalandhar, Prayagraj* aur *Bhopal* mein", {"gap": .35}),
 (N, "फर्क समझे?| पहले ने, problem बताई।| दूसरे ने, solve की।", "Farak samjhe?| Pehle ne problem *BATAYI*| Doosre ne *SOLVE* ki", {"gap": .35}),
 (N, "तुम क्या लिखते?| अपना answer comment करो,| और साथ में लिखो SRT।| SSB Arena पे, timer वाली practice का link,| DM में भेज दूँगा।", "*TUM* kya likhte?| Apna answer *comment* karo| aur saath mein likho *SRT*| SSB Arena pe *timer wali* practice ka link| *DM* mein bhej dunga", {}),
]
R["ssbstay-03-aath-ladke"] = [
 (N, "उस रात dormitory में, आठ लड़के थे।| Recommend, सिर्फ एक हुआ।| और वो नहीं, जिस पे सबने शर्त लगाई थी।", "Us raat dormitory mein *8 LADKE* the| Recommend sirf *EK* hua| Aur wo nahi, jis pe sabne *shart* lagayi thi", {"gap": .35}),
 (N, "SSB से एक रात पहले।| SSB Stay,| SSB candidates के लिए, affordable dormitory।| आठ bed,| आठ अनजान लड़के।", "SSB se *ek raat* pehle| *SSB STAY*| SSB candidates ke liye *AFFORDABLE* dormitory| *8* bed| *8* anjaan ladke", {"gap": .35}),
 (N, "Bed number एक, कबीर।| तीन साल की coaching।| पूरी रात, सबको ज्ञान दे रहा था।", "Bed number 1, *KABIR*| *3 saal* ki coaching| Poori raat sabko *gyaan* de raha tha", {"gap": .15}),
 ("kabir", "सुनो,| GTO में ना, बस मेरी सुनना।", "Suno,| GTO mein na, bas *MERI* sunna", {"gap": .35}),
 (N, "Bed number पाँच, मनोज।| चुपचाप।| पर जब बगल वाला लड़का, घबराहट में सो नहीं पा रहा था,| तो मनोज उठा।", "Bed number 5, *MANOJ*| Chupchaap| Par jab bagal wala ladka *ghabrahat* mein so nahi pa raha tha| to *Manoj* utha", {"gap": .2}),
 ("manoj", "चल,| तेरी narration practice करते हैं।", "Chal,| teri *narration* practice karte hain", {"gap": .35}),
 (N, "फिर आया GTO।| कबीर ने सबको order दिए।| किसी ने नहीं सुने।| मनोज ने बस इतना पूछा,", "Phir aaya *GTO*| Kabir ne sabko *ORDER* diye| *Kisi ne* nahi sune| Manoj ne bas itna *poocha*", {"gap": .2}),
 ("manoj", "तेरा idea क्या था?| चल, उसी से try करते हैं।", "Tera *IDEA* kya tha?| Chal, usi se *try* karte hain", {"gap": .3}),
 (N, "पूरा group, उसके साथ हो गया।| पाँचवाँ दिन।| एक ही chest number बोला गया।| मनोज।", "Poora *GROUP* uske saath ho gaya| *Paanchwa* din| Ek hi *chest number* bola gaya| !*MANOJ*", {"gap": .55, "maxgap": .4}),
 (N, "Officer वाली quality, gate के अंदर जाकर on नहीं होती।| वो उस रात भी दिख रही थी,| जब कोई देख नहीं रहा था।", "Officer wali *quality* gate ke andar jaakar *ON* nahi hoti| Wo *us raat* bhi dikh rahi thi| jab *koi dekh* nahi raha tha", {"gap": .4}),
 (N, "अपनी तैयारी जाँचनी है?| Comment करो PRO,| SSB Arena का link, DM में भेज दूँगा।", "Apni *taiyari* jaanchni hai?| Comment karo *PRO*| SSB Arena ka link *DM* mein bhej dunga", {}),
]
R["ssbstay-04-bag-check"] = [
 (N, "SSB की reporting चल रही है।| और तुम्हें याद आया,| एक original document, घर पर है।", "SSB ki *reporting* chal rahi hai| aur tumhe yaad aaya| ek *ORIGINAL* document *ghar par* hai", {"gap": .35}),
 (N, "ये reel अभी save कर लो।| SSB bag की, पूरी list।", "Ye reel abhi *SAVE* kar lo| SSB bag ki *poori list*", {"gap": .25}),
 (N, "एक,| call letter, print निकालकर।| दो,| सारे original certificates, और उनकी photocopy।", "!1| *CALL LETTER*, print nikaalkar| !2| Saare *ORIGINAL* certificates, aur unki *photocopy*", {"gap": .2}),
 (N, "तीन,| passport size photos,| जितनी call letter में लिखी हैं, उससे थोड़ी ज़्यादा।| चार,| formal कपड़े, और polish किए हुए जूते।", "!3| *Passport size* photos| jitni call letter mein likhi hain, usse *thodi zyada*| !4| *FORMAL* kapde, aur polish kiye hue *joote*", {"gap": .2}),
 (N, "पाँच,| GTO के लिए, sports kit और sports shoes।| छह,| PIQ की details, एक कागज़ पर।| Marks, dates, family की जानकारी।", "!5| GTO ke liye *sports kit* aur *sports shoes*| !6| *PIQ* ki details ek kaagaz par| *Marks, dates, family* ki jaankari", {"gap": .2}),
 (N, "सात,| दो pen, एक ताला, और रोज़ की दवाई।", "!7| Do *pen*, ek *taala*, aur roz ki *dawai*", {"gap": .3}),
 (N, "ये check, एक बार घर पर करो,| और दोबारा, SSB से एक रात पहले।| जैसे, SSB Stay की dormitory में।| SSB candidates के लिए, बहुत ही affordable,| Jalandhar, Prayagraj और Bhopal में।", "Ye check ek baar *ghar par* karo| aur dobara, SSB se *ek raat pehle*| Jaise *SSB STAY* ki dormitory mein| SSB candidates ke liye, bahut hi *AFFORDABLE*| *Jalandhar, Prayagraj* aur *Bhopal* mein", {"gap": .35}),
 (N, "और हाँ,| final list, हमेशा तुम्हारे call letter वाली है।| उसे दो बार पढ़ो।", "Aur haan,| final list hamesha tumhare *CALL LETTER* wali hai| Use *DO BAAR* padho", {"gap": .35}),
 (N, "Bag तो pack हो गया।| दिमाग की तैयारी?| Comment करो PRO,| SSB Arena का link, DM में भेज दूँगा।", "Bag to *pack* ho gaya| *Dimaag* ki taiyari?| Comment karo *PRO*| SSB Arena ka link *DM* mein bhej dunga", {}),
]
R["ssbstay-05-papa-ne-mana"] = [
 ("papa", "इतनी दूर?| इतना खर्चा?| नहीं जाना SSB।", "Itni door?| Itna *kharcha?*| *NAHI JAANA* SSB", {"gap": .35}),
 (N, "पापा ने call letter, मेज़ पर रख दिया।| आरव ने बहस नहीं की।| रात भर बैठकर, एक कागज़ पे पूरा हिसाब लिखा।", "Papa ne *call letter* mez par rakh diya| Aarav ne *behas* nahi ki| Raat bhar baithkar ek kaagaz pe poora *HISAAB* likha", {"gap": .3}),
 (N, "Train, sleeper class।| खाना, घर का डिब्बा।| और रुकना?| SSB Stay।| SSB candidates के लिए dormitory,| बहुत ही affordable दाम में।", "Train, *sleeper* class| Khaana, ghar ka *dabba*| Aur *rukna?*| *SSB STAY*| SSB candidates ke liye *dormitory*| bahut hi *AFFORDABLE* daam mein", {"gap": .35}),
 (N, "सुबह वो कागज़, पापा की चाय के पास रखा था।| पापा ने पढ़ा।| और बिना कुछ बोले, अलमारी खोली।", "Subah wo kaagaz papa ki *chai* ke paas rakha tha| Papa ne *padha*| aur bina kuch bole *almari* kholi", {"gap": .4}),
 (N, "अंदर से, एक पुराना लिफ़ाफ़ा निकला।| उसमें भी, एक call letter था।| पच्चीस साल पुराना।| पापा का अपना।", "Andar se ek *purana* lifafa nikla| Usmein bhi ek *CALL LETTER* tha| *25 SAAL* purana| !*PAPA KA APNA*", {"gap": .7, "maxgap": .4}),
 ("papa", "मेरे पास उस दिन,| किराए के पैसे नहीं थे।", "Mere paas us din| *kiraaye* ke paise nahi the", {"gap": .8, "maxgap": .4}),
 ("papa", "तू जा बेटा।| इस बार,| हम दोनों की तरफ़ से।", "*TU JA* beta| Is baar| *hum dono* ki taraf se", {"gap": .6, "maxgap": .4}),
 (N, "कभी कभी, पापा मना नहीं करते।| वो बस डरते हैं,| कि जो उनके साथ हुआ,| वो तुम्हारे साथ ना हो।", "Kabhi kabhi papa *mana* nahi karte| Wo bas *darte* hain| ki jo unke saath hua| wo *tumhare* saath na ho", {"gap": .4}),
 (N, "ये reel, अपने पापा को भेजो।| और तैयारी शुरू करनी है,| तो comment करो PRO,| SSB Arena का link, DM में।", "Ye reel apne *PAPA* ko bhejo| Aur *taiyari* shuru karni hai| to comment karo *PRO*| SSB Arena ka link *DM* mein", {}),
]
R["ssbstay-06-ppdt"] = [
 (N, "इस picture को, ध्यान से देखो।| असली SSB में,| सिर्फ तीस second मिलते हैं।", "Is *PICTURE* ko dhyaan se dekho| Asli SSB mein| sirf *30 SECOND* milte hain", {"gap": 2.4}),
 (N, "Time up।| क्या हो रहा है यहाँ?", "!*TIME UP*| Kya ho raha hai *yahan?*", {"gap": .4}),
 (N, "ज़्यादातर लोग लिखते हैं,| लड़का, रास्ता भटक गया।| एक uncle ने, उसकी मदद की।| और वो खुश हो गया।", "Zyadatar log likhte hain| ladka *raasta* bhatak gaya| Ek *uncle* ne uski madad ki| aur wo *khush* ho gaya", {"gap": .35}),
 (N, "गलती पकड़ी?| Hero तो, uncle बन गए।", "*GALTI* pakdi?| Hero to *UNCLE* ban gaye", {"gap": .4}),
 (N, "अब यही picture, दूसरी story।| अर्जुन, SSB के लिए शहर पहुँचा।| Gate के पास, एक बुज़ुर्ग की आखिरी bus छूट गई थी।| अर्जुन ने, उनके घर call किया,| auto करवाया,| और फिर अपनी dormitory पहुँचकर, अगले दिन की तैयारी की।", "Ab yahi picture, *DOOSRI* story| *Arjun* SSB ke liye sheher pahuncha| Gate ke paas ek buzurg ki *aakhri bus* chhoot gayi thi| Arjun ne unke ghar *call* kiya| *auto* karwaya| aur phir apni dormitory pahunchkar agle din ki *taiyari* ki", {"gap": .35}),
 (N, "वैसे ये scene, सच में होता है।| SSB से एक रात पहले,| कोई न कोई bag उठाए, रुकने की जगह ढूँढ रहा होता है।| तुम मत ढूँढना।| SSB Stay है ना,| SSB candidates के लिए, affordable dormitory,| Jalandhar, Prayagraj और Bhopal में।", "Waise ye scene *sach mein* hota hai| SSB se ek raat pehle| koi na koi bag uthaye *rukne ki jagah* dhoond raha hota hai| *Tum* mat dhoondna| *SSB STAY* hai na| SSB candidates ke liye *AFFORDABLE* dormitory| *Jalandhar, Prayagraj* aur *Bhopal* mein", {"gap": .35}),
 (N, "Picture वही है।| फर्क बस इतना है,| एक में, लड़के को मदद मिली,| दूसरे में, लड़के ने मदद की।", "Picture *wahi* hai| Farak bas itna hai| ek mein ladke ko madad *MILI*| doosre mein ladke ne madad *KI*", {"gap": .35}),
 (N, "तुम्हारी story क्या थी?| एक line में comment करो,| और साथ में लिखो PPDT।| SSB Arena पे practice का link, DM में भेज दूँगा।", "*Tumhari* story kya thi?| Ek line mein *comment* karo| aur saath mein likho *PPDT*| SSB Arena pe practice ka link *DM* mein bhej dunga", {}),
]
R["ssbstay-07-kal-raat"] = [
 (IO, "कल रात, कहाँ रुके थे?", "Kal raat *KAHAN* ruke the?", {"gap": .25}),
 (N, "IO ने सबसे आसान सवाल पूछा।| और candidate फँस गया।", "IO ne sabse *AASAAN* sawaal poocha| aur candidate *PHANS* gaya", {"gap": .3}),
 ("sameer", "Sir, SSB Stay में।| SSB candidates की dormitory है, बहुत affordable।", "Sir, *SSB STAY* mein| SSB candidates ki *dormitory* hai, bahut *AFFORDABLE*", {"gap": .3}),
 (IO, "अच्छा।| साथ में कितने लोग थे?", "Achha| Saath mein *kitne* log the?", {"gap": .25}),
 ("sameer", "Sir, पाँच।", "Sir, *paanch*", {"gap": .25}),
 (IO, "बढ़िया।| किन्हीं तीन के नाम बताओ,| और वो कहाँ से आए हैं।", "Badhiya| Kinhi *TEEN* ke *naam* batao| aur wo *kahan se* aaye hain", {"gap": 1.4}),
 ("sameer", "Sir...| मैं earphones लगाकर, revision कर रहा था।", "Sir...| main *earphones* lagakar revision kar raha tha", {"gap": .35, "maxgap": .5}),
 (IO, "पाँच लोग,| पूरी एक रात,| और एक भी नाम नहीं?", "*Paanch* log| poori *ek raat*| aur *EK BHI NAAM* nahi?", {"gap": .5, "maxgap": .35}),
 (N, "सवाल, रुकने की जगह का था ही नहीं।| IO देख रहे थे,| कि तुम अनजान लोगों से, घुलते मिलते हो या नहीं।| क्योंकि कल को तुम्हें, पूरी platoon के साथ रहना है।", "Sawaal rukne ki jagah ka *tha hi nahi*| IO dekh rahe the| ki tum *anjaan logon* se ghulte milte ho ya nahi| kyunki kal ko tumhe poori *PLATOON* ke saath rehna hai", {"gap": .3}),
 (N, "वहीं रुका, दूसरा candidate बोला,", "Wahin ruka *doosra* candidate bola", {"gap": .15}),
 ("nikhil", "Sir, रोहित Patna से है, तीसरा attempt।| इमरान Kozhikode से, football खेलता है।| और हरप्रीत ने, हम सबको चाय पिलाई।", "Sir, *ROHIT* Patna se hai, teesra attempt| *IMRAN* Kozhikode se, football khelta hai| Aur *HARPREET* ne hum sabko *chai* pilayi", {"gap": .3}),
 (N, "IO मुस्कुरा दिए।| SSB से एक रात पहले, किताब बंद करो।| पाँच लोगों से बात करो।", "IO *muskura* diye| SSB se ek raat pehle *kitaab band* karo| *5 LOGON* se baat karo", {"gap": .35}),
 (N, "तुम्हारा AI IO interview, SSB Arena पे तैयार है।| Comment करो PRO,| link DM में।", "Tumhara *AI IO* interview SSB Arena pe taiyar hai| Comment karo *PRO*| link *DM* mein", {}),
]
R["ssbstay-08-do-ladke"] = [
 (N, "एक ही train।| एक ही SSB।| दो लड़के।| और एक रात ने, सब बदल दिया।", "Ek hi *TRAIN*| Ek hi *SSB*| *DO* ladke| Aur *EK RAAT* ne sab badal diya", {"gap": .3}),
 (N, "शाम सात बजे,| दोनों station पर उतरे।| पहला बोला,", "Shaam *7* baje| dono *station* par utre| *Pehla* bola", {"gap": .15}),
 ("ladka", "Room का क्या है,| platform पे सो जाऊँगा।", "Room ka kya hai| *PLATFORM* pe so jaunga", {"gap": .3}),
 (N, "दूसरा, सीधा SSB Stay पहुँचा।| SSB candidates के लिए dormitory,| बहुत ही affordable दाम में,| Jalandhar, Prayagraj और Bhopal में।", "*Doosra* seedha *SSB STAY* pahuncha| SSB candidates ke liye *dormitory*| bahut hi *AFFORDABLE* daam mein| *Jalandhar, Prayagraj* aur *Bhopal* mein", {"gap": .35}),
 (N, "रात ग्यारह बजे।| पहला, bag को तकिया बनाकर जाग रहा है।| दूसरा, सो चुका है।", "Raat *11* baje| Pehla *bag* ko takiya banakar *JAAG* raha hai| Doosra *SO* chuka hai", {"gap": .35}),
 (N, "सुबह पाँच बजे।| पहले की पीठ अकड़ी हुई है।| दूसरा, तैयार होकर file check कर रहा है।", "Subah *5* baje| Pehle ki *peeth* akdi hui hai| Doosra *TAIYAR* hokar file check kar raha hai", {"gap": .35}),
 (N, "अब OIR।| पहले की आँखें, बंद हो रही हैं।| एक ही सवाल, तीन बार पढ़ रहा है।| फिर PPDT।| Picture आई,| और गई।| उसे याद ही नहीं, कि picture में कितने लोग थे।", "Ab *OIR*| Pehle ki *aankhein* band ho rahi hain| Ek hi sawaal *TEEN BAAR* padh raha hai| Phir *PPDT*| Picture *aayi*| aur *gayi*| Use yaad hi nahi ki picture mein *kitne log* the", {"gap": .35}),
 (N, "तैयारी, दोनों की बराबर थी।| बस एक का दिमाग जाग रहा था,| दूसरे का सो रहा था।", "Taiyari dono ki *BARABAR* thi| Bas ek ka *dimaag* jaag raha tha| doosre ka *SO* raha tha", {"gap": .35}),
 (N, "नींद से, कोई recommend नहीं होता।| पर बिना नींद के,| तुम वो दिखा ही नहीं पाओगे,| जो तुम हो।", "*Neend* se koi recommend nahi hota| Par *bina neend* ke| tum wo dikha hi nahi paoge| jo *TUM HO*", {"gap": .4}),
 (N, "SSB से पहले वाली रात, तुम क्या करोगे?| Comment में बताओ।| और OIR की practice करनी है, तो लिखो OIR,| SSB Arena का link, DM में भेज दूँगा।", "SSB se pehle wali raat *tum* kya karoge?| *Comment* mein batao| Aur OIR ki practice karni hai to likho *OIR*| SSB Arena ka link *DM* mein bhej dunga", {}),
]
R["ssbstay-09-screened-out"] = [
 (N, "पहला दिन।| दोपहर में result आया।| और उसका chest number,| नहीं बोला गया।", "Pehla din| Dopahar mein *RESULT* aaya| aur uska *chest number*| *NAHI* bola gaya", {"gap": .5, "maxgap": .35}),
 (N, "राहुल ने bag उठाया,| और gate से बाहर निकल गया।", "Rahul ne *bag* uthaya| aur gate se *bahar* nikal gaya", {"gap": .35}),
 (N, "उस रात, वो SSB Stay में रुका।| SSB candidates के लिए, affordable dormitory।| अपने bed पर बैठकर, उसने पापा को phone लगाया।", "Us raat wo *SSB STAY* mein ruka| SSB candidates ke liye *AFFORDABLE* dormitory| Apne bed par baithkar usne *PAPA* ko phone lagaya", {"gap": .45}),
 ("rahul", "पापा...| नहीं हुआ।", "Papa...| *nahi hua*", {"gap": 1.0, "maxgap": .7}),
 ("papa", "खाना खाया?", "*KHAANA* khaya?", {"gap": .7}),
 (N, "बस।| कोई ताना नहीं।| कोई सवाल नहीं।", "Bas.| Koi *taana* nahi| Koi *sawaal* nahi", {"gap": .5, "maxgap": .35}),
 (N, "लौटते हुए train में, राहुल ने तीन काम किए।| तुम भी करना।", "Lautte hue train mein Rahul ne *3 KAAM* kiye| *Tum bhi* karna", {"gap": .3}),
 (N, "पहला,| अपनी PPDT story, वैसी की वैसी कागज़ पर लिखी, भूलने से पहले।", "!1| Apni *PPDT STORY* waisi ki waisi kaagaz par likhi, *bhoolne se pehle*", {"gap": .25}),
 (N, "दूसरा,| खुद से सच बोला।| मैंने discussion में, कितनी बार बोला,| और किसी की बात, सुनी भी?", "!2| Khud se *SACH* bola| Maine discussion mein kitni baar *bola*| aur kisi ki baat *SUNI* bhi?", {"gap": .25}),
 (N, "तीसरा,| उसी हफ्ते, अगली entry की date निकाली।", "!3| Usi hafte *agli entry* ki *DATE* nikaali", {"gap": .4}),
 (N, "छह महीने बाद,| वही gate।| और इस बार,| chest number बोला गया।", "*6 mahine* baad| *wahi* gate| Aur is baar| chest number *BOLA GAYA*", {"gap": .5}),
 (N, "Screen out होना, reject होना नहीं है।| वो एक दिन का result है,| तुम्हारा नहीं।", "Screen out hona *REJECT* hona nahi hai| Wo *ek din* ka result hai| *TUMHARA* nahi", {"gap": .4}),
 (N, "ये reel उसे भेजो, जो अभी अभी वापस आया है।| और PPDT की practice, आज से।| Comment करो PPDT,| SSB Arena का link, DM में।", "Ye reel use *bhejo* jo abhi abhi *wapas* aaya hai| Aur PPDT ki practice *aaj se*| Comment karo *PPDT*| SSB Arena ka link *DM* mein", {}),
]
R["ssbstay-10-chauthi-baar"] = [
 (N, "तीन बार, conference out।| चौथी बार,| वही दरवाज़ा।", "*3 BAAR* conference out| *CHAUTHI* baar| wahi *DARWAZA*", {"gap": .4}),
 (N, "SSB से एक रात पहले,| विक्रम, SSB Stay पहुँचा।| SSB candidates के लिए dormitory,| बहुत ही affordable,| Jalandhar, Prayagraj और Bhopal में।", "SSB se ek raat pehle| *Vikram* *SSB STAY* pahuncha| SSB candidates ke liye *dormitory*| bahut hi *AFFORDABLE*| *Jalandhar, Prayagraj* aur *Bhopal* mein", {"gap": .3}),
 ("dost", "भाई, कौनसा attempt?", "Bhai, kaunsa *attempt?*", {"gap": .3}),
 ("vikram", "चौथा।| पर इस बार,| वापस जाने के लिए नहीं आया।", "*CHAUTHA*| Par is baar| *wapas* jaane ke liye nahi aaya", {"gap": .4, "maxgap": .3}),
 (N, "पहले तीन बार, वो answers रटकर गया था।| हर बार मन में, एक ही सवाल,| board को क्या सुनना है?", "Pehle teen baar wo answers *RATKAR* gaya tha| Har baar mann mein ek hi sawaal| *BOARD* ko kya *sunna* hai?", {"gap": .35}),
 (N, "इस बार उसने copy में, सिर्फ एक line लिखी।| जो हूँ,| वही बोलूँगा।", "Is baar usne copy mein sirf *EK LINE* likhi| *Jo hoon*| *WAHI BOLUNGA*", {"gap": .4}),
 (IO, "तीन बार, क्यों नहीं हुआ?", "Teen baar *KYUN* nahi hua?", {"gap": .4}),
 ("vikram", "Sir, मैं आपको वो सुनाता था, जो आप सुनना चाहते थे।| Group में सुनता कम था, बोलता ज़्यादा।| इस साल, मैंने उसी पे काम किया।", "Sir, main aapko wo sunata tha jo *AAP* sunna chahte the| Group mein *sunta kam* tha, bolta zyada| Is saal maine *usi pe* kaam kiya", {"gap": .4}),
 (N, "पाँचवाँ दिन।| सब line में खड़े हैं।| दिल की धड़कन, कानों में सुनाई दे रही है।", "*Paanchwa* din| Sab *line* mein khade hain| Dil ki *dhadkan* kaanon mein sunai de rahi hai", {"gap": .5}),
 ("officer", "Chest number...| उन्नीस।", "Chest number...| !*19*", {"gap": .9, "maxgap": .9}),
 (N, "विक्रम, हिला नहीं।| बगल वाले ने धक्का दिया।", "Vikram *hila nahi*| Bagal wale ne *dhakka* diya", {"gap": .2}),
 ("dost", "भाई,| तेरा number है!", "Bhai,| *TERA NUMBER* hai!", {"gap": .5}),
 (N, "तीन बार हारने वाला, वही लड़का था।| बस इस बार,| वो खुद बनकर गया था।", "*3 baar* haarne wala *wahi* ladka tha| Bas is baar| wo *KHUD BANKAR* gaya tha", {"gap": .4}),
 (N, "तुम्हारा कौनसा attempt है?| Comment में लिखो।| और इस बार तैयारी अलग करनी है, तो लिखो PRO,| SSB Arena का link, DM में।", "*Tumhara* kaunsa attempt hai?| *Comment* mein likho| Aur is baar taiyari *alag* karni hai to likho *PRO*| SSB Arena ka link *DM* mein", {}),
]
for k, L in R.items():
    for i, (w, s, c, o) in enumerate(L): assert len(s.split("|")) == len(c.split("|")), (k, i + 1)
