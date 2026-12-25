"""seventh batch, same short form as make_batch1.py; facts from official PIB releases plus a second report, real PIB photo at the end"""
import make_batch1 as m
B='https://';P=B+'pib.gov.in/PressReleasePage.aspx?PRID=';story=m.story
m.ASK.update({
 'sikkim-barracks':('तो इतने लोगों को|उस रात किसने बचाया?','To itne logon ko|us raat *kisne bachaya?',['w_snow_stranded','w_snow_march@storm 2']),
 'rsn-beacon':('तो सिर्फ़ एक signal से|वो boat कैसे मिली?','To sirf ek *signal se|wo boat *kaise mili?',['w_sea_control','w_sea_patrol@dawn 2']),
 'vikram-tauktae':('तो उस तूफ़ान में|उन तक कौन पहुँचा?','To us *toofaan mein|un tak *kaun pahuncha?',['w_sea_fishboat@rain:b','w_sea_ship@storm 2']),
 'rosary-tow':('तो इतनी दूर से|वो boat वापस कैसे आई?','To itni *door se|wo boat wapas *kaise aayi?',['w_sea_fishboat@dawn:b','w_sea_lookout 2']),
 'kochi-scorpion':('तो वो boat|पकड़ी कैसे गई?','To wo boat|*pakdi *kaise gayi?',['w_sea_patrol','w_sea_fishnavy 2']),
 'nuh-midnight':('तो अँधेरे में|वो boat कैसे पकड़ी गई?','To *andhere mein|wo boat *kaise pakdi gayi?',['w_sea_fishboat@night:b','w_sea_lookout@night 2']),
 'chungthang-crossing':('तो इतने लोग|नदी के पार कैसे पहुँचे?','To itne log|nadi ke *paar *kaise pahunche?',['w_valley_gorge:c','w_valley_cross 2']),
 'chungthang-night':('तो रात के अँधेरे में|उसकी मदद किसने की?','To raat ke *andhere mein|uski madad *kisne ki?',['w_hills_people@night','w_hills_checkup 2']),
 'dikchu-bridge':('तो इतनी बारिश में|नया पुल कैसे बना?','To itni *baarish mein|naya *pul *kaise bana?',['w_valley_gorge:c','w_valley_bridge 2']),
 'brahma-hospital':('तो इतनी जल्दी|वहाँ मदद कैसे पहुँची?','To itni *jaldi|wahan madad *kaise pahunchi?',['w_plain_landj@dawn','w_plain_hospital 2']),
 'lanka-crystal':('तो इतने बड़े समुद्र में|वो दो boats कैसे मिलीं?','To itne *bade samudra mein|wo 2 boats *kaise milin?',['w_sea_patrol@dawn','w_sea_ship 2']),
 'vikrant-ditwah':('तो इन लोगों को|बाहर किसने निकाला?','To in logon ko|*bahar *kisne nikala?',['w_flood_street','w_flood_choppers 2']),
 'kun-women':('तो वो उस चोटी तक|कैसे पहुँचीं?','To wo us *choti tak|*kaise pahunchin?',['w_snow_march@storm','w_snow_convoy 2'])})
story('sikkim-barracks','Jawanon ne apne bistar tourists ko de diye','Tourists stranded in snow, East Sikkim, 13 December 2023',[P+'1986076',B+'eastmojo.com/sikkim/2023/12/14/indian-army-rescues-1217-tourists-in-east-sikkim-amid-harsh-weather/'],'PIB said more than 800 on the evening of 13 December while the rescue was still going on; the final count was 1,217 by midnight. Taken to 17 Mile.',[
('बर्फ़ में फँसे|बारह सौ लोग,|और उन्हें बचाने के लिए|जवानों ने|अपने कमरे ख़ाली कर दिए।','*Baraf mein phanse|*1200 *log,|aur unhe bachane ke liye|jawanon ne|apne *kamre *khaali kar diye.',['w_snow_snowcars','w_snow_stranded:b 2'],'danger','1200 LOG'),
('तेरह December 2023,|East Sikkim के|ऊँचे पहाड़,|और अचानक|भारी बर्फ़बारी शुरू हो गई।','*13 December 2023,|*East *Sikkim ke|oonche pahaad,|aur achanak|bhaari *barafbaari shuru ho gayi.',['w_snow_street','w_snow_snowcars@storm 3'],'dark','EAST SIKKIM'),
('Tourists की गाड़ियाँ|रास्ते में रुक गईं,|और उनमें बुज़ुर्ग भी थे,|औरतें भी,|और बच्चे भी।','*Tourists ki gaadiyan|raaste mein *ruk gayin,|aur unme *buzurg bhi the,|auratein bhi,|aur *bachche bhi.',['w_snow_snowcars:c','w_snow_stranded 2'],'danger'),
('ख़बर मिलते ही|Army की Trishakti Corps के|जवान निकल पड़े,|और बर्फ़ में|उन तक पहुँचे।','Khabar milte hi|Army ki *Trishakti *Corps ke|jawan nikal pade,|aur *baraf mein|un tak *pahunche.',['w_snow_brief@day','w_snow_march@storm:b 3'],'drive','TRISHAKTI CORPS'),
('वो लोगों को|हाथ पकड़कर|सुरक्षित जगह तक लाए,|और doctor ने|सबकी जाँच की।','Wo logon ko|*haath pakad kar|*surakshit jagah tak laaye,|aur *doctor ne|sabki jaanch ki.',['w_snow_digout@day','w_snow_checkup 3'],'drive'),
('पर इतने लोग|रात को सोएँगे कहाँ?|तो जवानों ने|अपने barracks|उनके लिए ख़ाली कर दिए।','Par itne log|raat ko *soyenge *kahan?|To jawanon ne|apne *barracks|unke liye *khaali kar diye.',['w_snow_stranded:c','w_hills_ward 2'],'hope','APNE BARRACKS'),
('गरम कपड़े दिए,|गरम खाना दिया,|और आधी रात तक|बारह सौ सत्रह लोग|सुरक्षित थे।','*Garam *kapde diye,|*garam *khaana diya,|aur *aadhi *raat tak|*1217 log|*surakshit the.',['w_snow_langar@storm','w_snow_langar@storm:b 2'],'hope','1217 LOG'),
('सरहद की पहरेदारी भी,|और मेहमानों की|देखभाल भी।','*Sarhad ki pehredaari bhi,|aur *mehmaanon ki|*dekhbhaal bhi.',['w_snow_salute@dawn'],'hope')],'snow',
'''Jawanon ne apne barracks khaali kar diye, taaki tourists so sakein. ❄️🇮🇳

13 December 2023, East Sikkim. Achanak barafbaari mein 1,217 tourists phans gaye. Army ki Trishakti Corps ne unhe nikala, garam khaana diya, aur apne kamre de diye.

Sources: PIB (Defence), EastMojo
Aakhri photo: Indian Army / PIB''','#IndianArmy #Sikkim #TrishaktiCorps #SSB #NDA','w_snow_snowcars',('1986076',0,'Asli photo: East Sikkim, December 2023, Indian Army / PIB'))
story('rsn-beacon','Ek button ne 7 jaanein bacha li','Fishing boat RSN-Two, off Tillanchong Island, 30 June to 1 July 2021',[P+'1732054',B+'telanganatoday.com/signal-from-isro-coast-guard-transmitter-saved-7-fishermen'],'Distress Alert Transmitter developed by ISRO and the Coast Guard; the unit was not registered. Alert about 11:30 on 30 June; boat found on 1 July, about 350 km south of Port Blair; gearbox defect; towed to Kamorta.',[
('बीच समुद्र में|एक ख़राब boat,|सात मछुआरे,|और बचने का रास्ता|सिर्फ़ एक button।','Beech samudra mein|ek *kharaab boat,|*7 *machhuaare,|aur bachne ka raasta|sirf *ek *button.',['w_sea_fishboat','w_sea_fishboat@dusty:c 3'],'danger','EK BUTTON'),
('June 2021 में|ये boat|Port Blair से निकली,|मछली पकड़ने के लिए,|और फिर gearbox टूट गया।','*June 2021 mein|ye boat|*Port *Blair se nikli,|machhli pakadne ke liye,|aur phir *gearbox toot gaya.',['w_sea_fishboat@dawn','w_sea_fishboat@dawn:c 4'],'dark','PORT BLAIR'),
('तब मछुआरों ने|एक छोटी सी device का|button दबाया,|जो ISRO और Coast Guard ने|मिलकर बनाई है।','Tab machhuaaron ne|ek *chhoti si *device ka|*button dabaya,|jo *ISRO aur *Coast *Guard ne|mil kar banayi hai.',['w_sea_fishboat@dusty:b','w_sea_control:b 3'],'still','ISRO KI DEVICE'),
('Signal satellite से होकर|Port Blair पहुँचा,|पर एक दिक़्क़त थी,|device registered नहीं थी,|तो किसकी boat है, पता नहीं।','*Signal *satellite se hokar|Port Blair pahuncha,|par ek *dikkat thi,|device *registered *nahi thi,|to *kiski boat hai, pata nahi.',['w_sea_control','w_sea_lookout@blue:b 3'],'danger','KISKI BOAT?'),
('फिर भी Coast Guard ने|इंतज़ार नहीं किया,|दो जहाज़ भेजे,|और ऊपर से|Dornier plane।','Phir bhi *Coast *Guard ne|*intezaar *nahi kiya,|*2 *jahaaz bheje,|aur upar se|*Dornier plane.',['w_sea_ship@rain','w_sea_patrol 3'],'drive','2 JAHAAZ'),
('अगले ही दिन,|Port Blair से|साढ़े तीन सौ kilometer दूर,|एक द्वीप के पास|वो boat मिल गई।','Agle hi *din,|Port Blair se|*350 *kilometer door,|ek *dweep ke paas|wo boat *mil gayi.',['w_sea_lookout@dawn:b','w_sea_cockpit@dusty:b 3'],'drive','350 KM'),
('जवानों ने|खाना पानी दिया,|और जहाज़ Vishwast|boat को खींचकर|किनारे ले आया।','Jawanon ne|*khaana *paani diya,|aur jahaaz *Vishwast|boat ko *kheench kar|kinaare le aaya.',['w_sea_fishaid','w_sea_fishaid@dawn:b 3'],'hope','VISHWAST'),
('सातों लोग ठीक थे,|एक signal की वजह से।','*Saaton log *theek the,|ek *signal ki wajah se.',['w_sea_rescued@dawn'],'hope','7 ZINDAGI')],'sea',
'''Beech samudra mein ek kharaab boat, aur bachne ka raasta sirf ek button. 🛰️🇮🇳

30 June 2021, Andaman. Machhuaaron ne ISRO aur Coast Guard ki banayi device ka button dabaya. Agle din jahaaz Vishwast ne 7 logon ko dhoondh liya.

Sources: PIB (Ministry of Defence), Telangana Today
Aakhri photo: Indian Coast Guard / PIB''','#IndianCoastGuard #ISRO #Andaman #SSB #CDS','w_sea_fishboat@dusty',('1732054',0,'Asli photo: RSN-Two, Andaman Sea, July 2021, Indian Coast Guard / PIB'))
story('vikram-tauktae','Toofaan, raat, aur 3 machhuaare','Fishing boat Badhriya, off Kannur, Cyclone Tauktae, 14 May 2021',[P+'1718797',B+'www.onmanorama.com/news/kerala/2021/05/15/coast-guard-rescues-fishermen-stranded-in-sea-off-kannur.html'],'Left Thalassery harbour 9 May; rescued in the night of 14 May by ICGS Vikram; three crew, first aid on board.',[
('सामने cyclone,|चारों तरफ़ अँधेरा,|और समुद्र में|तीन मछुआरे|अकेले।','Saamne *cyclone,|chaaron taraf *andhera,|aur samudra mein|*3 *machhuaare|*akele.',['w_sea_fishboat@rain','w_sea_fishboat@night:c 2'],'danger','CYCLONE'),
('नौ May 2021 को|Kerala के|Thalassery harbour से|Badhriya नाम की|एक छोटी boat निकली।','*9 May 2021 ko|*Kerala ke|*Thalassery harbour se|*Badhriya naam ki|ek *chhoti boat nikli.',['w_sea_fishboat@dawn','w_sea_fishboat@dawn:b 3'],'dark','KERALA 2021'),
('और तभी|Arabian Sea में|cyclone Tauktae बनने लगा,|और लहरें|ऊँची होती गईं।','Aur tabhi|*Arabian *Sea mein|cyclone *Tauktae banne laga,|aur *lehren|oonchi hoti gayin.',['w_sea_ship@storm:b','w_sea_cockpit@rain:b 3'],'danger','TAUKTAE'),
('बाक़ी boats|किनारे लौट रही थीं,|पर Badhriya|बीच समुद्र में|फँस चुकी थी।','Baaki boats|*kinaare laut rahi thin,|par *Badhriya|beech samudra mein|*phans chuki thi.',['w_sea_mboats@dawn:b','w_sea_fishboat@dusty 2'],'still'),
('चौदह May की रात,|Coast Guard का जहाज़|Vikram|उन ऊँची लहरों के बीच|आगे बढ़ा।','*14 May ki raat,|*Coast *Guard ka jahaaz|*Vikram|un oonchi *lehron ke beech|aage badha.',['w_sea_control','w_sea_ship@rain 2'],'drive','VIKRAM'),
('अँधेरे में|उन्होंने boat ढूँढी,|और तीनों को|अपने जहाज़ पर|ले आए।','*Andhere mein|unhone boat *dhoondhi,|aur *teenon ko|apne jahaaz par|le aaye.',['w_sea_lookout@night:b','w_sea_fishaid@night 2'],'drive'),
('वहीं जहाज़ पर|उन्हें तुरंत|इलाज मिला,|और तीनों|सुरक्षित थे।','Wahin jahaaz par|unhe *turant|*ilaaj mila,|aur teenon|*surakshit the.',['w_sea_fishaid@night:b','w_sea_rescued@dawn 3'],'hope','3 ZINDAGI'),
('Coast Guard का|एक ही वादा है,|वयम रक्षामः,|हम रक्षा करते हैं।','*Coast *Guard ka|ek hi *vaada hai,|*Vayam *Rakshamah,|*hum *raksha karte hain.',['w_sea_salute@dawn'],'hope','HUM RAKSHA KARTE HAIN')],'sea',
'''Saamne cyclone, aur samudra mein 3 machhuaare akele. 🌀🇮🇳

14 May 2021 ki raat, Kerala ke Kannur se door. Cyclone Tauktae ke beech Coast Guard ke jahaaz Vikram ne boat Badhriya ko dhoondha, aur teenon ko bacha liya.

Sources: PIB (Ministry of Defence), Onmanorama
Aakhri photo: Indian Coast Guard / PIB''','#IndianCoastGuard #CycloneTauktae #Kerala #SSB #CDS','w_sea_fishboat@rain',('1718797',0,'Asli photo: Bachaye gaye machhuaare, May 2021, Indian Coast Guard / PIB'))
story('rosary-tow','Kinaare se 400 km door, engine band','Fishing boat Rosary, off Karwar, 13 to 16 April 2024',[P+'2018032',B+'udayavani.com/english-news/indian-coast-guard-rescues-stranded-fishing-boat-off-karwar'],'215 nautical miles is about 398 km. Distress call 13 April, ICGS Savitribai Phule, engine could not be repaired, towed, handed to IFB Shree Laxmi Narayan. The number of crew is not in the reports, so none is given.',[
('किनारे से|चार सौ kilometer दूर,|engine बंद,|और चारों तरफ़|सिर्फ़ समुद्र।','Kinaare se|*400 *kilometer door,|*engine *band,|aur chaaron taraf|sirf *samudra.',['w_sea_fishboat','w_sea_fishboat@dusty:c 3'],'danger','400 KM DOOR'),
('April 2024,|Karnataka के Karwar से दूर,|Rosary नाम की|मछली पकड़ने वाली boat|अचानक रुक गई।','*April 2024,|Karnataka ke *Karwar se door,|*Rosary naam ki|machhli pakadne wali boat|achanak *ruk gayi.',['w_sea_fishboat@blue','w_sea_fishboat@blue:c 3'],'dark','KARWAR'),
('उसका engine|पूरी तरह जाम था,|मौसम ख़राब था,|और radio पर|मदद की पुकार गई।','Uska engine|poori tarah *jaam tha,|mausam *kharaab tha,|aur *radio par|*madad ki pukaar gayi.',['w_sea_wreck@rain','w_sea_control 3'],'danger','ENGINE JAAM'),
('ये पुकार सुनी|Coast Guard के जहाज़|Savitribai Phule ने,|और वो|उसी तरफ़ मुड़ गया।','Ye pukaar suni|*Coast *Guard ke jahaaz|*Savitribai *Phule ne,|aur wo|*usi taraf mud gaya.',['w_sea_lookout@dusty','w_sea_ship@dusty 2'],'drive','SAVITRIBAI PHULE'),
('वहाँ पहुँचकर|जवान boat पर उतरे,|और engine|ठीक करने की|कोशिश की।','Wahan pahunch kar|jawan boat par *utre,|aur *engine|*theek karne ki|*koshish ki.',['w_sea_fishaid@dusty','w_sea_fishaid@dusty:b 2'],'drive'),
('पर engine नहीं चला,|तो उन्होंने|boat को|रस्सी से बाँधा,|और खींचना शुरू किया।','Par engine *nahi chala,|to unhone|boat ko|*rassi se baandha,|aur *kheenchna shuru kiya.',['w_sea_fishboat@dawn','w_sea_ship@dawn:b 2'],'drive','RASSI SE'),
('फिर रास्ते में|एक दूसरी boat को सौंपा,|जो उसे|Karwar के harbour तक|ले आई।','Phir raaste mein|ek *doosri boat ko saunpa,|jo use|*Karwar ke harbour tak|le aayi.',['w_sea_mboats@dawn:b','w_sea_rescued@dawn 2'],'hope'),
('समुद्र में|कोई अकेला|नहीं छोड़ा जाता।','Samudra mein|koi *akela|*nahi chhoda jaata.',['w_sea_salute@dawn'],'hope')],'sea',
'''Kinaare se 400 km door, aur engine band. 🌊🇮🇳

April 2024, Karwar, Karnataka. Machhuaaron ki boat Rosary beech samudra mein ruk gayi. Coast Guard ka jahaaz Savitribai Phule wahan pahuncha aur use kheench kar laaya.

Sources: PIB (Ministry of Defence), Udayavani
Aakhri photo: Indian Coast Guard / PIB''','#IndianCoastGuard #Karwar #Karnataka #SSB #CDS','w_sea_fishboat',('2018032',0,'Asli photo: Rosary aur Coast Guard ka jahaaz, April 2024, Indian Coast Guard / PIB'))
story('kochi-scorpion','Packet par bichhu ka nishaan','Navy and NCB, 200 kg heroin off Kochi, October 2022',[P+'1865935',B+'www.onmanorama.com/news/kerala/2022/10/08/afghan-heroin-worth-rs-1-200-crore-seized-from-iranian-vessel-ne.html'],'200 packets, about 200 kg, Rs 1,200 crore as told by NCB, seven layer waterproof packing, scorpion and dragon seals, six crew held, tried to jump and to dump the packets.',[
('दो सौ packet,|जिन पर|बिच्छू या dragon का निशान,|और क़ीमत|बारह सौ करोड़।','*200 *packet,|jin par|*bichhu ya *dragon ka nishaan,|aur keemat|*1200 *crore.',['w_sea_custody','w_sea_fishboat@dawn:c 3'],'danger','1200 CRORE'),
('October 2022,|Arabian Sea,|और Kerala के Kochi से दूर|एक boat|चुपचाप जा रही थी।','*October 2022,|*Arabian *Sea,|aur Kerala ke *Kochi se door|ek boat|*chupchaap jaa rahi thi.',['w_sea_fishboat@dawn','w_sea_fishboat@blue 3'],'dark','KOCHI'),
('इसमें heroin थी,|जो Afghanistan से चली,|और बीच समुद्र में|इस boat पर|चढ़ाई गई थी।','Isme *heroin thi,|jo *Afghanistan se chali,|aur *beech *samudra mein|is boat par|chadhayi gayi thi.',['w_sea_fishboat@night','w_sea_mboats@night 2'],'still','HEROIN'),
('पर Navy|और Narcotics Control Bureau|पहले से|इस पर|नज़र रख रहे थे।','Par *Navy|aur *Narcotics *Control *Bureau|pehle se|is par|*nazar rakh rahe the.',['w_sea_control','w_sea_lookout@dusty 2'],'drive','NAZAR'),
('Navy का जहाज़|सामने आया,|तो कुछ लोग|भागने के लिए|समुद्र में कूद गए।','Navy ka *jahaaz|saamne aaya,|to kuch log|*bhaagne ke liye|samudra mein *kood gaye.',['w_sea_ship','w_sea_overboard@blue 2'],'danger','KOOD GAYE'),
('उन्होंने packet भी|पानी में|फेंकने की कोशिश की,|पर जवान|पहले पहुँच गए।','Unhone *packet bhi|paani mein|*phenkne ki koshish ki,|par *jawan|*pehle *pahunch gaye.',['w_sea_fishnavy:b','w_sea_raid 3'],'drive','PEHLE PAHUNCHE'),
('सात परतों में लिपटी|दो सौ kilo heroin,|और छह लोग|पकड़े गए।','*7 *parton mein lipti|*200 *kilo heroin,|aur *6 *log|pakde gaye.',['w_sea_raid:b','w_sea_custody:b 2'],'hope','200 KILO'),
('बिच्छू का ज़हर|किनारे तक|पहुँच ही नहीं पाया।','*Bichhu ka zeher|*kinaare tak|pahunch hi *nahi paaya.',['w_sea_ship@dawn'],'hope')],'sea',
'''200 packet, aur un par bichhu ya dragon ka nishaan. 🦂🇮🇳

October 2022, Kochi se door. Navy aur NCB ne ek boat ko roka, aur 200 kilo heroin pakdi. 6 log pakde gaye.

Sources: PIB (Ministry of Defence), Onmanorama
Aakhri photo: Indian Navy / PIB''','#IndianNavy #NCB #Kochi #SSB #CDS','w_sea_raid',('1865935',0,'Asli photo: Navy aur NCB, October 2022, Indian Navy / PIB'))
story('nuh-midnight','Aadhi raat, ek anjaan boat','Boat Nuh, off Jakhau, Gujarat, 14-15 April 2021',[P+'1712026',B+'deshgujarat.com/2021/04/15/ats-coast-guard-apprehend-8-pakistanis-on-boat-with-heroin-off-gujarat-coast/'],'30 packets of about 1 kg each, eight crew. Reports give 150 and 300 crore for the value, so no value is said. Nationality once, as in the reports.',[
('आधी रात,|India के समुद्र में|एक अनजान boat,|और उसमें|तीस packet।','*Aadhi *raat,|India ke samudra mein|ek *anjaan boat,|aur usme|*30 *packet.',['w_sea_fishboat@night','w_sea_fishboat@night:c 3'],'danger','AADHI RAAT'),
('तेरह April 2021,|Gujarat ATS को|एक ख़बर मिली,|कि सरहद के पास|drugs आने वाले हैं।','*13 April 2021,|*Gujarat *ATS ko|ek *khabar mili,|ki *sarhad ke paas|*drugs aane wale hain.',['w_sea_control','w_sea_control:b 2'],'dark','GUJARAT ATS'),
('उन्होंने Coast Guard को बताया,|और दोनों की टीम|एक तेज़ boat में|चुपचाप|निकल पड़ी।','Unhone *Coast *Guard ko bataya,|aur dono ki team|ek *tez boat mein|*chupchaap|nikal padi.',['w_sea_launch@night','w_sea_mboats@night 3'],'drive'),
('रात गहरी हुई,|और सबकी नज़र|उस अँधेरे|समुद्र पर|टिकी थी।','Raat *gehri hui,|aur sabki *nazar|us *andhere|samudra par|*tiki thi.',['w_sea_lookout@night','w_sea_ship@night 3'],'still','NAZAR'),
('फिर Nuh नाम की|एक Pakistani boat|हमारे पानी में|अंदर आ गई।','Phir *Nuh naam ki|ek *Pakistani boat|*hamare *paani mein|andar aa gayi.',['w_sea_fishboat@night:b','w_sea_lookout@night:b 2'],'danger','NUH'),
('टीम ने|उसे तुरंत घेर लिया,|ऊपर चढ़े,|और एक एक कोने की|तलाशी ली।','Team ne|use turant *gher liya,|upar *chadhe,|aur *ek *ek kone ki|talaashi li.',['w_sea_mboats@night:b','w_sea_raid@night 2'],'drive','GHER LIYA'),
('तीस packet में|तीस kilo heroin मिली,|और boat के|आठों लोग|पकड़े गए।','*30 packet mein|*30 *kilo *heroin mili,|aur boat ke|*aathon log|pakde gaye.',['w_sea_custody','w_sea_custody@dawn 2'],'hope','30 KILO'),
('किनारे पर|सब सो रहे थे,|क्योंकि समुद्र में|कोई जाग रहा था।','Kinaare par|sab *so rahe the,|kyunki samudra mein|*koi *jaag raha tha.',['w_sea_ship@dawn'],'hope')],'sea',
'''Aadhi raat, ek anjaan boat, aur usme 30 packet. 🌑🇮🇳

14-15 April 2021, Jakhau, Gujarat. Coast Guard aur Gujarat ATS ne boat Nuh ko pakda, 30 kilo heroin mili aur 8 log pakde gaye.

Sources: PIB (Ministry of Defence), DeshGujarat
Aakhri photo: Indian Coast Guard / PIB''','#IndianCoastGuard #GujaratATS #Jakhau #SSB #CDS','w_sea_fishboat@night:b',('1712026',0,'Asli photo: Boat Nuh, Jakhau, April 2021, Indian Coast Guard / PIB'))
story('chungthang-crossing','Pul beh gaya, 3500 log us paar','Chungthang, North Sikkim, 16-17 June 2023',[P+'1933066',B+'www.lokmattimes.com/national/indian-army-rescues-3500-tourists-stranded-due-to-landslides-in-north-sikkim'],'Bridge near Chungthang washed away, about 3,500 tourists, Trishakti Corps and BRO worked overnight on a temporary crossing; over 2,000 rescued till 3 PM on 17 June.',[
('नदी ने|पुल ही बहा दिया,|और उस पार|साढ़े तीन हज़ार लोग|फँस गए।','Nadi ne|*pul hi *baha diya,|aur us *paar|*3500 *log|*phans gaye.',['w_valley_gorge','w_valley_gorge:b 2'],'danger','3500 LOG'),
('सोलह June 2023,|North Sikkim में|Chungthang के पास|इतनी बारिश हुई,|कि पहाड़ टूटने लगे।','*16 June 2023,|*North *Sikkim mein|*Chungthang ke paas|itni *baarish hui,|ki *pahaad tootne lage.',['w_flood_flood@rain','w_hills_convoy@rain 3'],'dark','NORTH SIKKIM'),
('सड़क बंद,|पुल ग़ायब,|और नीचे|इतना तेज़ पानी,|कि कोई उतर नहीं सकता।','*Sadak band,|*pul gaayab,|aur neeche|itna *tez *paani,|ki koi utar *nahi sakta.',['w_hills_people','w_valley_gorge@dawn:c 3'],'danger'),
('तो Army की Trishakti Corps|और Border Roads के लोग|रात में ही|काम पर|लग गए।','To Army ki *Trishakti *Corps|aur *Border *Roads ke log|*raat mein hi|kaam par|lag gaye.',['w_hills_brief@rain','w_valley_bridge@night 2'],'drive','RAAT MEIN HI'),
('भारी बारिश में,|पूरी रात जागकर,|उन्होंने पानी के ऊपर|एक कामचलाऊ रास्ता|बना दिया।','Bhaari *baarish mein,|*poori *raat jaag kar,|unhone paani ke upar|ek *kaamchalau raasta|bana diya.',['w_valley_bridge@night:b','w_valley_bridge@dawn 3'],'drive','POORI RAAT'),
('सुबह हुई,|और जवानों ने|हाथ पकड़कर|एक एक इंसान को|पार कराया।','*Subah hui,|aur jawanon ne|*haath *pakad kar|*ek *ek insaan ko|*paar karaya.',['w_valley_cross@dawn','w_valley_cross 2'],'hope','EK EK INSAAN'),
('उस पार|गरम खाना तैयार था,|tent लगे थे,|और doctor भी|मौजूद थे।','Us paar|*garam *khaana taiyaar tha,|*tent lage the,|aur *doctor bhi|maujood the.',['w_hills_langar','w_hills_checkup 3'],'hope'),
('दोपहर तीन बजे तक|दो हज़ार से ज़्यादा लोग|बाहर आ चुके थे।','Dopahar *3 *baje tak|*2000 *se *zyada log|*bahar aa chuke the.',['w_hills_people@dawn'],'hope','2000+ BAHAR')],'hills',
'''Nadi ne pul hi baha diya, aur us paar 3,500 log phans gaye. 🌉🇮🇳

16 June 2023, Chungthang, North Sikkim. Army ki Trishakti Corps aur BRO ne poori raat kaam karke ek raasta banaya, aur jawanon ne haath pakad kar logon ko paar karaya.

Sources: PIB (Defence), Lokmat Times
Aakhri photo: Indian Army / PIB''','#IndianArmy #BRO #Sikkim #SSB #NDA','w_valley_gorge',('1933066',0,'Asli photo: Chungthang, June 2023, Indian Army / PIB'))
story('chungthang-night','Raat 12:25, aur ek aurat ki tabiyat bigdi','Chungthang, North Sikkim, 19-20 May 2023',[P+'1925727',B+'www.thenewsminute.com/news/indian-army-rescues-nearly-500-stranded-tourists-landslide-hit-sikkim-177450'],'About 500 tourists (PIB: 216 men, 113 women, 54 children counted), three army camps, three medical teams; at 00:25 on 20 May one woman had signs of Acute Mountain Sickness after Gurudongmar Lake; ICU; stable by morning.',[
('रात के बारह बजकर|पच्चीस minute,|रास्ते बंद,|और एक औरत को|हो गई पहाड़ की बीमारी।','Raat ke *12 bajkar|*25 *minute,|raaste *band,|aur ek *aurat ko|ho gayi *pahaad ki bimaari.',['w_hills_brief@night','w_hills_ward 3'],'danger','RAAT 12:25'),
('उन्नीस May 2023,|North Sikkim में|तेज़ बारिश हुई,|पहाड़ गिरे,|और रास्ते बंद हो गए।','*19 May 2023,|*North *Sikkim mein|tez *baarish hui,|*pahaad gire,|aur raaste *band ho gaye.',['w_hills_convoy@rain','w_flood_flood@rain 3'],'dark','NORTH SIKKIM'),
('Chungthang में|करीब पाँच सौ tourists|फँस गए,|जिनमें चौवन|बच्चे थे।','*Chungthang mein|kareeb *500 tourists|*phans gaye,|jinme *54|*bachche the.',['w_hills_people','w_hills_stranded:c 2'],'danger','54 BACHCHE'),
('Army उन्हें|अपने तीन camp में लाई,|गरम खाना दिया,|और जवानों ने|अपने कमरे भी दे दिए।','Army unhe|apne *3 *camp mein laayi,|*garam *khaana diya,|aur jawanon ne|apne *kamre bhi de diye.',['w_hills_convoy@dawn','w_hills_langar@night 2'],'drive','APNE KAMRE'),
('पर आधी रात को|एक औरत के सिर में|तेज़ दर्द उठा,|और चक्कर|आने लगे।','Par *aadhi *raat ko|ek aurat ke *sir mein|tez *dard utha,|aur *chakkar|aane lage.',['w_hills_langar@night:b','w_hills_ward:b 2'],'danger'),
('वो उसी दिन|Gurudongmar झील गई थी,|और इतनी ऊँचाई|उसके शरीर ने|सही नहीं।','Wo usi din|*Gurudongmar jheel gayi thi,|aur itni *oonchai|uske shareer ne|*sahi *nahi.',['w_snow_people@day','w_snow_stranded:c 2'],'still','GURUDONGMAR'),
('Army की|lady doctor की टीम|तुरंत पहुँची,|बीमारी पहचानी,|और उसे ICU ले गई।','Army ki|*lady *doctor ki team|*turant pahunchi,|bimaari *pehchaani,|aur use *ICU le gayi.',['w_hills_checkup','w_hills_hospital@night 3'],'drive','LADY DOCTOR'),
('सुबह तक|उसकी हालत ठीक थी,|क्योंकि कोई|रात भर|जाग रहा था।','*Subah tak|uski haalat *theek thi,|kyunki koi|*raat *bhar|*jaag raha tha.',['w_hills_hospital@dawn'],'hope')],'hills',
'''Raat ke 12:25, raaste band, aur ek aurat ki tabiyat achanak bigad gayi. 🏔️🇮🇳

19-20 May 2023, Chungthang, Sikkim. Army ne kareeb 500 tourists ko apne camp mein jagah di, aur raat mein hi ek aurat ko ICU pahuncha kar bacha liya.

Sources: PIB (Defence), The News Minute
Aakhri photo: Indian Army / PIB''','#IndianArmy #Sikkim #ArmyDoctor #SSB #NDA','w_hills_ward',('1925727',3,'Asli photo: Chungthang, May 2023, Indian Army / PIB'))
story('dikchu-bridge','70 feet ka pul, 72 ghante mein','Bailey bridge at Dett Khola, Dikchu-Sanklang road, Sikkim, 23-27 June 2024',[P+'2029111',B+'organiser.org/2024/06/28/244750/bharat/sikkim-indian-army-constructs-70-foot-bailey-bridge-in-less-than-72-hours/'],'70 feet, started 23 June, completed within 72 hours, rain since 11 June, link to Mangan district.',[
('सत्तर feet का पुल,|लगातार बारिश,|और समय|सिर्फ़ बहत्तर घंटे।','*70 *feet ka pul,|lagataar *baarish,|aur samay|sirf *72 *ghante.',['w_valley_bridge@dawn:c','w_valley_gorge:b 2'],'danger','72 GHANTE'),
('June 2024,|Sikkim में|कई दिन से|बारिश रुक ही|नहीं रही थी।','*June 2024,|*Sikkim mein|*kai *din se|*baarish ruk hi|*nahi rahi thi.',['w_flood_flood@rain','w_hills_brief@rain:b 2'],'dark','SIKKIM 2024'),
('पहाड़ गिरे,|सड़कें टूटीं,|और Mangan ज़िले के|कई इलाक़े|बाक़ी दुनिया से कट गए।','*Pahaad gire,|*sadkein tootin,|aur *Mangan zile ke|kai ilaake|baaki duniya se *kat gaye.',['w_hills_convoy@rain','w_valley_gorge 3'],'danger','RAASTA BAND'),
('न दवाई पहुँच रही थी,|न राशन,|और बीच में थी|एक उफ़नती हुई|धारा।','Na *dawai pahunch rahi thi,|na *raashan,|aur beech mein thi|ek *ufanti hui|*dhaara.',['w_hills_people','w_valley_gorge@night:b 2'],'still'),
('तेईस June को|Army के engineers आए,|और लोहे के हिस्से|जोड़ने लगे,|एक के बाद एक।','*23 June ko|Army ke *engineers aaye,|aur *lohe ke hisse|*jodne lage,|*ek ke baad *ek.',['w_hills_convoy@dawn','w_valley_bridge 2'],'drive','ENGINEERS'),
('ऊपर से बारिश,|नीचे गरजता पानी,|पर काम|दिन रात|चलता रहा।','Upar se *baarish,|neeche *garajta paani,|par kaam|*din *raat|chalta raha.',['w_valley_bridge@night','w_hills_pull 3'],'drive','DIN RAAT'),
('और बहत्तर घंटे के अंदर|पुल तैयार था,|अब गाड़ियाँ|फिर से|उस पार जा सकती थीं।','Aur *72 *ghante ke andar|*pul *taiyaar tha,|ab *gaadiyan|phir se|us *paar jaa sakti thin.',['w_valley_bridge@dawn','w_valley_cross 3'],'hope','PUL TAIYAAR'),
('जहाँ रास्ता|ख़त्म होता है,|वहीं से|Army के engineer|शुरू करते हैं।','Jahan *raasta|*khatam hota hai,|wahin se|Army ke *engineer|*shuru karte hain.',['w_hills_salute@dawn'],'hope')],'hills',
'''70 feet ka pul, lagataar baarish, aur sirf 72 ghante. 🌉🇮🇳

June 2024, Sikkim. Baadh mein raasta toota to Army ke Trishakti Corps ke engineers ne Dikchu-Sanklang road par 72 ghante ke andar naya pul bana diya.

Sources: PIB (Defence), Organiser
Aakhri photo: Indian Army / PIB''','#IndianArmy #ArmyEngineers #Sikkim #SSB #TES','w_valley_bridge',('2029111',3,'Asli photo: Dett Khola ka pul, June 2024, Indian Army / PIB'))
story('brahma-hospital','Doosre desh mein khada kiya hospital','Operation Brahma, Indian Army field hospital, Mandalay, Myanmar, March-April 2025',[P+'2116635',B+'www.thestatesman.com/india/operation-brahma-indian-army-field-hospital-returns-after-treating-over-2500-in-quake-ravaged-mandalay-1503421052.html'],'7.7 magnitude on 28 March 2025; 118 member team of the Shatrujeet Brigade led by Lt Col Jagneet Gill; 60 bed centre; over 2,500 treated and 65 major surgeries.',[
('सात point सात का भूकंप,|टूटा हुआ शहर,|और India से आए|एक सौ अठारह लोग|एक पूरा hospital लेकर।','*7.7 ka *bhookamp,|*toota hua shehar,|aur *India se aaye|*118 log|ek poora *hospital lekar.',['w_plain_people','w_plain_board@dawn 2'],'danger','7.7 BHOOKAMP'),
('अट्ठाईस March 2025,|हमारा पड़ोसी देश Myanmar,|और एक ही झटके में|हज़ारों लोग|मुसीबत में थे।','*28 March 2025,|hamara padosi desh *Myanmar,|aur *ek hi jhatke mein|*hazaaron log|museebat mein the.',['w_plain_village@dawn','w_plain_people:b 3'],'dark','MYANMAR'),
('अगले ही दिन|Army की|Shatrujeet Brigade के doctor|और जवान|उड़ने को तैयार थे।','*Agle *hi *din|Army ki|*Shatrujeet *Brigade ke doctor|aur jawan|udne ko *taiyaar the.',['w_plain_brief@dawn:b','w_plain_landj@dawn:b 3'],'drive','AGLE HI DIN'),
('इन्हें कहते हैं|Airborne Angels,|और इनके leader थे|Lieutenant Colonel|Jagneet Gill।','Inhe kehte hain|*Airborne *Angels,|aur inke *leader the|Lieutenant Colonel|*Jagneet *Gill.',['w_plain_salute','w_plain_flight@dawn 2'],'still','AIRBORNE ANGELS'),
('Mandalay शहर में|इन्होंने साठ bed का|hospital खड़ा किया,|operation theatre|के साथ।','*Mandalay shehar mein|inhone *60 *bed ka|hospital khada kiya,|*operation *theatre|ke saath.',['w_plain_convoy@dawn','w_plain_hospital:b 1'],'drive','60 BED'),
('घायल लोग आते गए,|और वहाँ के hospital भी|अपने मरीज़|इन्हीं के पास|भेजने लगे।','*Ghayal log aate gaye,|aur wahan ke hospital bhi|apne *mareez|*inhi ke paas|bhejne lage.',['w_plain_checkup','w_hills_ward 2'],'hope'),
('ढाई हज़ार से ज़्यादा लोगों का|इलाज हुआ,|और पैंसठ बड़े|operation।','*2500 *se *zyada logon ka|*ilaaj hua,|aur *65 bade|*operation.',['w_hills_ward:b','w_plain_hospital@dawn 2'],'hope','2500+ LOG'),
('देश अलग था,|भाषा अलग थी,|पर दर्द|सबका एक जैसा था।','*Desh alag tha,|*bhasha alag thi,|par *dard|sabka *ek *jaisa tha.',['w_plain_salute@dawn'],'hope')],'plain',
'''7.7 ka bhookamp, aur India se aaya ek poora hospital. 🏥🇮🇳

March 2025, Myanmar. Army ki Shatrujeet Brigade ke doctors ne Mandalay mein 60 bed ka hospital khada kiya, aur 2,500 se zyada logon ka ilaaj kiya.

Sources: PIB (Ministry of Defence), The Statesman
Aakhri photo: Indian Army / PIB''','#OperationBrahma #IndianArmy #AMC #SSB #AFMC','w_plain_hospital',('2116635',0,'Asli photo: Myanmar jaane se pehle, March 2025, Indian Army / PIB'))
story('lanka-crystal','Do desh, do boats, 500 kilo zeher','Indian Navy and Sri Lanka Navy, Arabian Sea, 24-25 November 2024',[P+'2078843',B+'www.ft.lk/news/Indian-Navy-supports-Lankan-counterpart-to-nab-narcotics-worth-nearly-Rs-170-b/56-769897'],'Two Sri Lankan flagged fishing boats boarded on 24 and 25 November 2024, about 500 kg crystal meth, handed to Sri Lanka.',[
('देखने में|मछली पकड़ने वाली boats,|पर अंदर|मछली नहीं,|पाँच सौ kilo drugs।','Dekhne mein|*machhli pakadne wali boats,|par andar|*machhli *nahi,|*500 *kilo *drugs.',['w_sea_fishboat@dusty','w_sea_custody 3'],'danger','500 KILO'),
('November 2024,|Sri Lanka की Navy ने|India को|एक ख़बर दी,|कि दो boats पर शक है।','*November 2024,|*Sri *Lanka ki Navy ne|*India ko|ek *khabar di,|ki *do boats par *shak hai.',['w_sea_control','w_sea_mboats@dawn:b 4'],'dark','SHAK'),
('पर Arabian Sea|दूर दूर तक फैला है,|और वहाँ|ऐसी कई boats|घूमती हैं।','Par *Arabian *Sea|*door *door tak phaila hai,|aur wahan|aisi *kai boats|ghoomti hain.',['w_sea_fishboat@blue','w_sea_fishboat@dawn:c 3'],'still','KAUNSI BOAT?'),
('तो Navy ने|अपने plane भेजे,|और साथ में|बिना pilot वाले|drone भी।','To *Navy ne|apne *plane bheje,|aur saath mein|*bina *pilot wale|*drone bhi.',['w_sea_patrol','w_sea_cockpit@dusty:b 3'],'drive','PLANE + DRONE'),
('ऊपर से|दोनों boats पहचानी गईं,|और नीचे|Navy का जहाज़|उनकी तरफ़ बढ़ा।','*Upar se|dono boats *pehchaani gayin,|aur neeche|*Navy ka jahaaz|unki taraf badha.',['w_sea_lookout','w_sea_ship@dawn 2'],'drive'),
('चौबीस November को|पहली boat पर चढ़े,|और अगले ही दिन|दूसरी पर।','*24 November ko|*pehli boat par chadhe,|aur *agle hi din|*doosri par.',['w_sea_raid','w_sea_fishnavy:b 2'],'danger','EK, PHIR DOOSRI'),
('अंदर मिला|crystal meth,|और दोनों boats|Sri Lanka को|सौंप दी गईं।','Andar mila|*crystal *meth,|aur dono boats|*Sri *Lanka ko|*saunp di gayin.',['w_sea_raid:b','w_sea_custody@dawn 2'],'hope','CRYSTAL METH'),
('दो देशों की Navy,|एक साथ,|और ज़हर|समुद्र में ही|रुक गया।','*Do deshon ki Navy,|*ek *saath,|aur *zeher|samudra mein hi|*ruk gaya.',['w_sea_shipheli@dawn'],'hope')],'sea',
'''Machhli pakadne wali boats, par andar machhli nahi, 500 kilo drugs. 🚢🇮🇳🇱🇰

November 2024, Arabian Sea. Sri Lanka Navy ki khabar par Indian Navy ne 24 aur 25 November ko do boats pakdin.

Sources: PIB (Ministry of Defence), Daily FT Sri Lanka
Aakhri photo: Indian Navy / PIB''','#IndianNavy #SriLankaNavy #ArabianSea #SSB #CDS','w_sea_raid',('2078843',4,'Asli photo: Boat par Navy ki team, November 2024, Indian Navy / PIB'))
story('vikrant-ditwah','Mehmaan bankar gaye the, madad karke laute','INS Vikrant and Cyclone Ditwah, Sri Lanka, November-December 2025',[P+'2197802',B+'www.newsonair.gov.in/indian-navy-rescues-eight-flood-victims-in-sri-lanka-after-cyclone-ditwah/',B+'www.tribuneindia.com/news/world/indian-helicopters-carry-out-rescue-operations-in-sri-lanka'],'INS Vikrant and INS Udaygiri were in Colombo for the fleet review; two Navy helicopters rescued eight people at Pannala; INS Sukanya reached Trincomalee on 1 December with relief.',[
('INS Vikrant|Sri Lanka में|मेहमान बनकर गया था,|और अचानक|तूफ़ान आ गया।','*INS *Vikrant|*Sri *Lanka mein|*mehmaan ban kar gaya tha,|aur achanak|*toofaan aa gaya.',['w_sea_ship@storm','w_flood_flood@rain 3'],'danger','INS VIKRANT'),
('November 2025,|Colombo में|कई देशों के warship|एक समारोह के लिए|जमा थे।','*November 2025,|*Colombo mein|kai deshon ke *warship|ek *samaaroh ke liye|jama the.',['w_sea_ship@dawn','w_sea_salute@dawn 3'],'dark','COLOMBO'),
('तभी cyclone Ditwah आया,|नदियाँ उफ़न गईं,|और कई घर|पानी से|घिर गए।','Tabhi cyclone *Ditwah aaya,|*nadiyan ufan gayin,|aur kai *ghar|paani se|*ghir gaye.',['w_flood_flood','w_flood_street 2'],'danger','DITWAH'),
('Pannala नाम की जगह पर|लोग पानी के बीच|फँसे थे,|और रास्ता|कोई नहीं था।','*Pannala naam ki jagah par|log *paani ke beech|*phanse the,|aur raasta|*koi *nahi tha.',['w_flood_stranded','w_flood_stranded:b 3'],'still'),
('तब Vikrant से|Navy के दो helicopter उड़े,|और साथ में बैठे थे|Sri Lanka Air Force के|जवान।','Tab *Vikrant se|Navy ke *2 *helicopter ude,|aur saath mein baithe the|*Sri *Lanka Air Force ke|jawan.',['w_sea_shipheli','w_flood_cockpit 2'],'drive','2 HELICOPTER'),
('वो बार बार|उड़ान भरते रहे,|और आठ लोगों को|पानी के बीच से|उठा लाए।','Wo *baar *baar|udaan bharte rahe,|aur *8 *logon ko|paani ke beech se|*utha laaye.',['w_flood_winch','w_flood_choppers 2'],'drive','8 LOG'),
('फिर एक और जहाज़|INS Sukanya|राहत का सामान लेकर|Trincomalee पहुँचा।','Phir ek aur jahaaz|*INS *Sukanya|*raahat ka saamaan lekar|*Trincomalee pahuncha.',['w_sea_ship','w_flood_checkup 3'],'hope','INS SUKANYA'),
('पड़ोसी मुसीबत में हो,|तो मेहमान भी|मददगार बन जाता है।','*Padosi museebat mein ho,|to *mehmaan bhi|*madadgaar ban jaata hai.',['w_flood_thanks@day'],'hope')],'flood',
'''INS Vikrant Sri Lanka mein mehmaan ban kar gaya tha. Aur tabhi toofaan aa gaya. 🌀🚁🇮🇳🇱🇰

November 2025, cyclone Ditwah. Vikrant ke helicopters ne Pannala mein paani se ghire 8 logon ko bachaya.

Sources: PIB (Ministry of Defence), News On AIR, The Tribune
Aakhri photo: Indian Navy / PIB''','#INSVikrant #IndianNavy #OperationSagarBandhu #SSB #CDS','w_flood_stranded',('2197802',0,'Asli photo: INS Vikrant, Colombo, 2025, Indian Navy / PIB'))
story('kun-women','7077 meter, aur 10 women officers','Indian Army expedition to Mount Kun, Ladakh, 30 July to 29 August 2019',[P+'1583652',B+'business-standard.com/article/news-ani/indian-army-mountaineering-expedition-scales-mount-kun-in-ladakh-119082701405_1.html'],'22 members, 10 women officers, led by Col Mohit Thapa, summit on 13 and 16 August 2019.',[
('सात हज़ार meter ऊँची चोटी,|बर्फ़ीला तूफ़ान,|और उस पर चढ़ने निकलीं|Army की|दस women officers।','*7000 *meter oonchi choti,|*barfeela toofaan,|aur us par chadhne niklin|Army ki|*10 *women *officers.',['w_snow_march@storm:b','w_snow_salute@dawn:b 3'],'danger','10 WOMEN OFFICERS'),
('July 2019,|Ladakh का Leh,|और बाईस लोगों की|एक टीम|Mount Kun की तरफ़ निकली।','*July 2019,|Ladakh ka *Leh,|aur *22 logon ki|ek team|*Mount *Kun ki taraf nikli.',['w_snow_convoy','w_snow_brief@day 2'],'dark','MOUNT KUN'),
('इनके leader थे|Colonel Mohit Thapa,|और टीम में|करीब आधी|women officers थीं।','Inke *leader the|Colonel *Mohit *Thapa,|aur team mein|kareeb *aadhi|*women officers thin.',['w_rock_people','w_snow_post@day 2'],'still','22 KI TEAM'),
('रास्ते में|बर्फ़ की गहरी दरारें थीं,|जहाँ एक ग़लत क़दम|और सब ख़त्म।','Raaste mein|baraf ki *gehri *daraarein thin,|jahan *ek *galat kadam|aur sab *khatam.',['w_snow_march@day','w_snow_digout@day:b 2'],'danger','EK GALAT KADAM'),
('फिर बर्फ़ीले तूफ़ान आए,|पर टीम ने|हिम्मत नहीं हारी,|और धीरे धीरे|आगे बढ़ती रही।','Phir *barfeele *toofaan aaye,|par team ne|*himmat *nahi haari,|aur dheere dheere|*aage badhti rahi.',['w_snow_post@storm','w_snow_langar@storm 2'],'danger','TOOFAAN'),
('आगे थी|चट्टान और बर्फ़ की|लगभग सीधी दीवार,|और उस पर भी|वो चढ़ते गए।','Aage thi|*chattaan aur *baraf ki|lagbhag *seedhi *deewar,|aur us par bhi|wo *chadhte gaye.',['w_rock_people:b','w_snow_march@dawn 3'],'drive','SEEDHI DEEWAR'),
('तेरह और सोलह August को|वो चोटी पर थे,|सात हज़ार सतहत्तर meter|ऊपर।','*13 aur *16 August ko|wo *choti par the,|*7077 *meter|upar.',['w_snow_march@dawn:b','w_snow_flag 1'],'hope','7077 METER'),
('पहाड़ ने ये नहीं पूछा|कि तुम कौन हो,|बस ये देखा|कि रुके या नहीं।','*Pahaad ne ye nahi poochha|ki tum *kaun ho,|bas ye dekha|ki *ruke ya *nahi.',['w_snow_salute@dawn'],'hope')],'snow',
'''7,077 meter oonchi choti, aur Army ki 10 women officers. 🏔️🇮🇳

August 2019, Mount Kun, Ladakh. 22 logon ki team, gehri daraarein, barfeele toofaan aur lagbhag seedhi deewar. 13 aur 16 August ko wo choti par the.

Sources: PIB (Ministry of Defence), Business Standard (ANI)
Aakhri photo: Indian Army / PIB''','#IndianArmy #MountKun #WomenInUniform #SSB #OTA','w_snow_march@storm:b',('1583652',0,'Asli photo: Mount Kun ki team, August 2019, Indian Army / PIB'))
