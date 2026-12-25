"""twelfth batch, same short form as make_batch11.py; facts from official PIB releases plus a second report, real PIB photo at the end"""
import make_batch1 as m
B='https://';P=B+'pib.gov.in/PressReleasePage.aspx?PRID='
def story(name,title,note,prids,second,facts,ask,lines,world,caption,tags,cover,photo):
    m.ASK[name]=ask;m.story(name,title,note,[P+p for p in prids.split()]+[B+second],facts,lines,world,caption,tags,cover,photo)

story('trikand-ungliyan','Pakistani machhuara, aur use bachaane aaye Bhartiya commando','INS Trikand helps an injured Pakistani crewman, central Arabian Sea, 4 April 2025','2119512','www.tribuneindia.com/news/india/navys-3-hour-mid-sea-procedure-saves-pak-fishermans-hand','About 350 nautical miles east of Oman; dhow Al Omeedi called for help; hand crushed in the engine; moved to FV Abdul Rehman Hanzia (11 Pakistanis, 5 Iranians); medical officer, MARCOS and boarding team; operation of more than three hours; medicine left until Iran.',
('तो उसका हाथ|किसने बचाया?','To uska *haath|*kisne *bachaya?',['w_sea_fishboat@dawn:c','w_sea_ship@dusty 2']),[
('एक Pakistani मछुआरा,|engine में फँसा हाथ,|बहता हुआ ख़ून,|और चारों तरफ़|सिर्फ़ समुद्र।','Ek *Pakistani *machhuara,|*engine mein *phansa haath,|behta hua *khoon,|aur *chaaron *taraf|sirf *samudra.',['w_sea_engine','w_sea_fishboat@dusty:b 2'],'danger','PAKISTANI MACHHUARA'),
('चार April 2025,|अरब सागर,|Oman से|साढ़े तीन सौ समुद्री मील दूर।','*4 *April *2025,|*Arab *Saagar,|*Oman se|*350 *samudri *meel door.',['w_sea_fishboat@dawn','w_sea_flight@dawn 2'],'dark','OMAN SE DOOR'),
('Radio पर|मदद की पुकार गई,|और सुनने वाला|जहाज़ था|भारत का INS Trikand।','*Radio par|*madad ki *pukaar gayi,|aur *sunne waala|jahaaz tha|*Bharat ka INS *Trikand.',['w_sea_control','w_sea_ship@dawn 2'],'still','TRIKAND'),
('उसने ये नहीं पूछा|कि वो किस देश का है,|जहाज़ ने|फ़ौरन रास्ता बदल दिया।','Usne ye *nahi *poocha|ki wo *kis *desh ka hai,|jahaaz ne|*fauran *raasta *badal diya.',['w_sea_ship','w_sea_lookout@dawn 2'],'drive','RAASTA BADLA'),
('नाव पर चढ़े|नौसेना के doctor,|और उनके साथ|marine commando।','Naav par chadhe|*Nausena ke *doctor,|aur unke saath|*marine *commando.',['w_sea_fishnavy@dusty','w_sea_fishnavy@dawn:b 2'],'drive','DOCTOR + COMMANDO'),
('हिलती हुई नाव पर|तीन घंटे से ज़्यादा|operation चला,|टाँके लगे,|हड्डियाँ सीधी की गईं।','*Hilti hui *naav par|*3 *ghante se *zyada|*operation chala,|*taanke lage,|*haddiyan *seedhi ki gayin.',['w_hills_patient','w_hills_patient:b 3'],'danger','3 GHANTE'),
('थोड़ी देर और होती|तो उँगलियाँ|काटनी पड़ सकती थीं,|पर ख़ून|वक़्त पर रुक गया।','*Thodi *der aur hoti|to *ungliyan|*kaatni pad sakti thin,|par *khoon|*waqt par *ruk gaya.',['w_sea_fishnavy@dawn','w_sea_rescued@dawn 2'],'hope','WAQT PAR'),
('समुद्र में|दुश्मन कोई नहीं होता,|सिर्फ़ एक इंसान होता है|जिसे मदद चाहिए।','*Samudra mein|*dushman *koi *nahi hota,|sirf ek *insaan hota hai|jise *madad chahiye.',['w_sea_ship@dawn:b','w_sea_flag@dawn 2'],'hope','EK INSAAN')],'sea',
'''Machhuara Pakistani tha, doctor Bhartiya. Beech samudra mein 3 ghante ka operation. ⚓🤝

4 April 2025, Arab Saagar. INS Trikand ne raasta badla aur uski ungliyan bacha lin.

Sources: PIB (Defence), The Tribune
Aakhri photo: Indian Navy / PIB''','#IndianNavy #INSTrikand #Humanity #SSB #NDA','w_sea_fishnavy',('2119512',0,'Asli photo: INS Trikand ki team, April 2025, Indian Navy / PIB'))

story('paanch-dornier','Hawai jahaaz mein 5 log, aur paanchon mahila officer','First all-women maritime reconnaissance mission, Porbandar, 3 August 2022','1848366','www.tribuneindia.com/news/nation/a-first-navys-all-woman-crew-conducts-recce-surveillance-op-418905','INAS 314, Porbandar; Dornier 228; captain Lt Cdr Aanchal Sharma, pilots Lt Shivangi and Lt Apurva Gite, tactical and sensor officers Lt Pooja Panda and SLt Pooja Shekhawat; months of training; North Arabian Sea.',
('तो ये उड़ान|इतनी ख़ास क्यों थी?','To ye *udaan|itni *khaas *kyun thi?',['w_sea_flight@dusty','w_sea_patrol@dusty 2']),[
('एक जहाज़ उड़ा,|अंदर पाँच लोग थे,|और भारत में|ऐसा|पहले कभी नहीं हुआ था।','Ek *jahaaz uda,|andar *5 *log the,|aur Bharat mein|*aisa|*pehle *kabhi *nahi hua tha.',['w_plain_land@dusty','w_sea_flight 2'],'danger','PEHLE KABHI NAHI'),
('तीन August 2022,|Gujarat का Porbandar,|नौसेना का|हवाई अड्डा।','*3 *August *2022,|Gujarat ka *Porbandar,|*Nausena ka|*hawai *adda.',['w_plain_land@dawn','w_plain_brief@dawn 2'],'dark','PORBANDAR'),
('Captain थीं|lieutenant commander आँचल,|pilot थीं|शिवांगी और अपूर्वा।','*Captain thin|*lieutenant *commander *Aanchal,|*pilot thin|*Shivangi aur *Apurva.',['w_plain_salute','w_plain_salute:b 2'],'still','AANCHAL'),
('पीछे screen पर|नज़र रखने वाली भी|दो पूजा थीं,|यानी पूरा crew|महिला officer।','Peeche *screen par|*nazar rakhne waali bhi|*2 *Pooja thin,|yaani *poora *crew|*mahila *officer.',['w_sea_control','w_sea_control:b 2'],'drive','POORA CREW'),
('इसके पीछे थी|महीनों की तैयारी,|हर नक़्शा,|हर signal,|हर ख़तरा याद।','Iske peeche thi|*mahinon ki *taiyaari,|har *naksha,|har *signal,|har *khatra *yaad.',['w_plain_brief','w_plain_march@dawn 2'],'drive','MAHINON KI TAIYAARI'),
('और काम असली था,|अरब सागर के ऊपर|घंटों उड़कर|हर जहाज़ को|पहचानना।','Aur *kaam *asli tha,|*Arab *Saagar ke upar|*ghanton udkar|*har *jahaaz ko|*pehchaanna.',['w_sea_patrol@dawn','w_sea_cargo@dawn 2'],'danger','ASLI MISSION'),
('नीचे जो जहाज़ थे,|उन्हें पता भी नहीं था|कि ऊपर|इतिहास|गुज़र रहा है।','*Neeche jo jahaaz the,|unhe *pata bhi *nahi tha|ki *upar|*itihaas|*guzar raha hai.',['w_sea_ship@dawn','w_sea_flight@dawn:b 2'],'hope','ITIHAAS'),
('पाँचों|mission पूरा करके|लौटीं,|और एक रास्ता|हमेशा के लिए खुल गया।','*Paanchon|*mission *poora karke|*lautin,|aur ek *raasta|*hamesha ke liye *khul gaya.',['w_plain_land@dawn:b','w_plain_flag@dawn 2'],'hope','RAASTA KHULA')],'sea',
'''5 log ka crew, aur paanchon mahila officer. ✈️⚓

3 August 2022, Porbandar. Nausena ki pehli all-women maritime surveillance flight. Captain: Lt Cdr Aanchal Sharma.

Sources: PIB (Defence), The Tribune
Aakhri photo: Indian Navy / PIB''','#IndianNavy #NariShakti #Dornier #SSB #CDS','w_sea_flight',('1848366',2,'Asli photo: Porbandar, August 2022, Indian Navy / PIB'))

story('nireekshak-219','219 metre neeche, jahan suraj kabhi nahi pahunchta','INS Nireekshak, deepest salvage in Indian waters, Arabian Sea, early 2023','1900823','theprint.in/india/ins-nireekshak-awarded-on-the-spot-navy-chief-unit-citation-for-salvage-ops/1387481','Salvage at 219 m, deepest in the country\'s waters; record dive 257 m; dive support and submarine rescue ship built 1985; wreath at 80 m for INS Khukri; Navy chief gave the unit citation on the spot, 20 February 2023.',
('तो इतनी गहराई में|कोई काम कैसे करता है?','To itni *gehraai mein|koi *kaam *kaise karta hai?',['w_sea_dive:c','w_sea_ship@dusty 2']),[
('ऊपर दो सौ उन्नीस metre पानी,|चारों तरफ़ अँधेरा,|और वहाँ|इंसान|काम कर रहे थे।','*Upar *219 *metre *paani,|chaaron taraf *andhera,|aur wahan|*insaan|*kaam kar rahe the.',['w_sea_dive','w_sea_dive:b 2'],'danger','219 METRE'),
('2023 की शुरुआत,|अरब सागर,|और जहाज़ का नाम|INS निरीक्षक।','*2023 ki *shuruaat,|*Arab *Saagar,|aur jahaaz ka naam|INS *Nireekshak.',['w_sea_ship@dawn','w_sea_ship@dawn:b 2'],'dark','NIREEKSHAK'),
('ये जहाज़|लड़ने के लिए नहीं है,|ये उन चीज़ों|और लोगों के लिए है|जो नीचे रह गए।','Ye jahaaz|*ladne ke liye *nahi hai,|ye un *cheezon|aur *logon ke liye hai|jo *neeche *reh gaye.',['w_sea_lookout','w_sea_engine 2'],'still','JO NEECHE REH GAYE'),
('इतनी गहराई में|पानी का दबाव|ज़मीन के मुक़ाबले|क़रीब बाईस गुना होता है।','Itni *gehraai mein|*paani ka *dabaav|*zameen ke *mukable|*kareeb *22 *guna hota hai.',['w_sea_dive@dusty:b','w_sea_dive 2'],'danger','22 GUNA DABAAV'),
('साधारण हवा|वहाँ ज़हर बन जाती है,|इसलिए diver|एक ख़ास gas में|साँस लेते हैं।','*Saadharan *hawa|wahan *zehar ban jaati hai,|isliye *diver|ek *khaas *gas mein|*saans lete hain.',['w_sea_control','w_sea_shipheli 2'],'danger','KHAAS GAS'),
('फिर भी|काम पूरा हुआ,|भारत के समुद्र में|उस वक़्त तक का|सबसे गहरा salvage।','Phir bhi|*kaam *poora hua,|*Bharat ke samudra mein|*us *waqt *tak ka|*sabse *gehra *salvage.',['w_sea_dive@dawn:c','w_sea_lookout@dawn 2'],'hope','SABSE GEHRA'),
('नौसेना प्रमुख|ख़ुद जहाज़ पर आए,|और वहीं खड़े खड़े|पूरे जहाज़ को|सम्मान दिया।','*Nausena *pramukh|*khud jahaaz par aaye,|aur *wahin *khade *khade|*poore jahaaz ko|*sammaan diya.',['w_sea_salute','w_sea_salute@dawn 2'],'hope','SAMMAAN'),
('ऐसा नौसेना में|पहली बार हुआ,|उन लोगों के लिए|जिनका काम|कोई देख नहीं पाता।','Aisa *Nausena mein|*pehli *baar hua,|un *logon ke liye|jinka *kaam|*koi *dekh *nahi paata.',['w_sea_ship@blue','w_sea_flag@dawn 2'],'hope','PEHLI BAAR')],'sea',
'''219 metre neeche, jahan suraj ki roshni bhi nahi pahunchti. 🤿

INS Nireekshak ne Bharat ke samudra ka sabse gehra salvage kiya. 20 February 2023 ko Navy chief ne wahin poore jahaaz ko sammaan diya.

Sources: PIB (Defence), ThePrint
Aakhri photo: Indian Navy / PIB''','#IndianNavy #INSNireekshak #Divers #SSB #NDA','w_sea_dive',('1900823',2,'Asli photo: INS Nireekshak, February 2023, Indian Navy / PIB'))

story('sharda-dweep','Chhote dweep, aur oxygen sirf jahaaz se aa sakti thi','INS Sharda takes oxygen to Lakshadweep, 25 April 2021','1713976','maritime-executive.com/article/as-india-s-covid-crisis-grows-its-navy-takes-active-role-in-response','INS Sharda from Kochi reached Kavaratti early on 25 April 2021 with 35 cylinders, test kits, PPE; went on to Minicoy; 41 empty cylinders back to Kochi on the vessel Meghna; doctor and team to Kadmat; ten beds kept free in Kochi.',
('तो इन द्वीपों तक|साँसें कैसे पहुँचीं?','To in *dweepon tak|*saansein *kaise pahunchin?',['w_sea_ferry@dusty','w_sea_ship@dusty:b 2']),[
('समुद्र के बीच|छोटे छोटे द्वीप,|वहाँ मरीज़ बढ़ रहे थे,|और oxygen का|कोई कारख़ाना नहीं।','*Samudra ke beech|*chhote chhote *dweep,|wahan *mareez badh rahe the,|aur *oxygen ka|*koi *kaarkhaana *nahi.',['w_sea_flight@dusty:b','w_hills_patient 2'],'danger','DWEEP'),
('April 2021,|Lakshadweep,|Kerala के तट से|सैकड़ों kilometre दूर।','*April *2021,|*Lakshadweep,|*Kerala ke tat se|*sainkdon *kilometre *door.',['w_sea_flight@dawn','w_sea_cargo@dusty 2'],'dark','LAKSHADWEEP'),
('यहाँ सड़क नहीं जाती,|जो भी चाहिए,|या तो हवा से आता है,|या लहरों से।','Yahan *sadak *nahi jaati,|jo bhi chahiye,|ya to *hawa se aata hai,|ya *lehron se.',['w_sea_lookout','w_sea_shipheli 2'],'still','SADAK NAHI'),
('तो नौसेना ने|एक mission शुरू किया,|नाम रखा|Oxygen Express।','To *Nausena ne|ek *mission shuru kiya,|naam rakha|*Oxygen *Express.',['w_sea_control','w_sea_ship@night 2'],'drive','OXYGEN EXPRESS'),
('पच्चीस April,|सुबह होने से पहले,|INS शारदा|पैंतीस cylinder लेकर|कवरत्ती पहुँच गया।','*25 *April,|*subah hone se *pehle,|INS *Sharda|*35 *cylinder lekar|*Kavaratti pahunch gaya.',['w_sea_ship@blue','w_sea_ferry@blue 2'],'drive','35 CYLINDER'),
('सामान उतरा,|और जहाज़ रुका नहीं,|सीधा अगले द्वीप,|Minicoy की तरफ़।','*Saamaan utra,|aur jahaaz *ruka *nahi,|seedha *agle *dweep,|*Minicoy ki taraf.',['w_sea_ship@dawn','w_sea_lookout@dawn 2'],'drive','RUKA NAHI'),
('इकतालीस ख़ाली cylinder|दूसरे जहाज़ से|वापस Kochi गए,|भरकर|फिर लौटने के लिए।','*41 *khaali *cylinder|*doosre jahaaz se|*waapas *Kochi gaye,|*bharkar|phir *lautne ke liye.',['w_sea_cargo@dawn','w_sea_engine 2'],'drive','41 KHAALI'),
('और एक द्वीप पर|नौसेना का doctor|ख़ुद रुक गया,|ताकि कोई|अकेला न रहे।','Aur ek *dweep par|*Nausena ka *doctor|*khud *ruk gaya,|taaki koi|*akela *na *rahe.',['w_hills_patient:b','w_sea_flag@dawn 2'],'hope','AKELA NA RAHE')],'sea',
'''Jahan sadak nahi jaati, wahan Nausena ki Oxygen Express gayi. ⚓🏝️

25 April 2021. INS Sharda 35 cylinder lekar Kavaratti, phir Minicoy.

Sources: PIB (Defence), The Maritime Executive
Aakhri photo: Indian Navy / PIB''','#IndianNavy #Lakshadweep #OxygenExpress #SSB #NDA','w_sea_ship',('1713976',0,'Asli photo: Lakshadweep, April 2021, Indian Navy / PIB'))

story('sapper-7din','Oxygen thi, phir bhi mareez tak nahi pahunch rahi thi','Army Engineers turn liquid oxygen into gas at the bedside, Delhi, May 2021','1719940','www.tribuneindia.com/news/chandigarh/army-engineers-come-up-with-innovative-solution-for-conversion-of-liquid-oxygen-to-bedside-oxygen-covid-19-patients-255304','Team under Major General Sanjay Rihani with CSIR and DRDO; seven days; vaporiser, valves, 250 litre self pressurising liquid cylinders; 40 beds for two to three days at Base Hospital Delhi Cantt; no electricity needed.',
('तो सेना के engineer ने|क्या बनाया?','To *Sena ke *engineer ne|*kya *banaaya?',['w_plain_brief@dusty','w_sea_engine:b 2']),[
('Oxygen थी,|मरीज़ भी वहीं था,|फिर भी|दोनों के बीच|एक दीवार थी।','*Oxygen thi,|*mareez bhi *wahin tha,|phir bhi|*dono ke beech|ek *deewar thi.',['w_hills_patient','w_plain_hospital@dusty 2'],'danger','EK DEEWAR'),
('May 2021,|Delhi,|और अस्पतालों में|cylinder बदलते बदलते|लोग थक चुके थे।','*May *2021,|*Delhi,|aur *aspataalon mein|*cylinder *badalte badalte|log *thak chuke the.',['w_plain_hospital','w_plain_hospital@dusty:b 2'],'dark','MAY 2021'),
('Oxygen tanker में|बर्फ़ से भी ठंडा|liquid बनकर आती है,|उसे पहले|gas बनाना पड़ता है।','Oxygen *tanker mein|*barf se bhi *thanda|*liquid bankar aati hai,|use *pehle|*gas *banaana padta hai.',['w_plain_loadplane@dusty:b','w_plain_convoy@dusty 2'],'still','LIQUID SE GAS'),
('सेना के engineer|आमतौर पर|पुल और सड़कें बनाते हैं,|इस बार उन्हें|साँसें बनानी थीं।','*Sena ke *engineer|*aamtaur par|*pul aur *sadkein banaate hain,|*is *baar unhe|*saansein banaani thin.',['w_valley_bridge','w_plain_brief@dawn 2'],'drive','SAANSEIN BANAANI'),
('वक़्त मिला|सात दिन,|और सामान|DRDO और CSIR से।','*Waqt mila|*7 *din,|aur *saamaan|*DRDO aur *CSIR se.',['w_sea_control','w_plain_march@night 2'],'danger','7 DIN'),
('उन्होंने जोड़ा|एक ख़ास pipe,|कुछ valve,|और ढाई सौ litre के|छोटे cylinder।','Unhone *joda|ek *khaas *pipe,|kuchh *valve,|aur *250 *litre ke|*chhote *cylinder.',['w_sea_engine','w_rock_engine:b 2'],'drive','PIPE + VALVE'),
('न बिजली चाहिए,|न बार बार cylinder बदलना,|और चालीस बिस्तरों को|दो से तीन दिन|oxygen।','*Na *bijli chahiye,|*na *baar *baar cylinder badalna,|aur *40 *bistaron ko|*2 se *3 *din|*oxygen.',['w_plain_hospital@dawn','w_hills_patient:b 2'],'hope','40 BISTAR'),
('कभी कभी|फ़ौजी की सबसे बड़ी जीत|बंदूक़ से नहीं,|एक pipe से|होती है।','*Kabhi *kabhi|*fauji ki sabse *badi *jeet|*bandook se *nahi,|ek *pipe se|hoti hai.',['w_plain_salute@dawn','w_plain_flag@dawn 2'],'hope','EK PIPE SE')],'plain',
'''Oxygen thi, mareez bhi tha, par beech mein ek deewar. Sena ke engineers ne 7 din mein wo gira di. 🔧

May 2021, Base Hospital, Delhi Cantt. 40 bistar, bina bijli.

Sources: PIB (Defence), The Tribune
Aakhri photo: Indian Army / PIB''','#IndianArmy #CorpsOfEngineers #Oxygen #SSB #TGC','w_plain_brief',('1719940',0,'Asli photo: Army Engineers, May 2021, Indian Army / PIB'))

story('vikrant-raat','Raat, samudra, aur chalte jahaaz par fighter jet utaarna','First night landing of a MiG-29K on INS Vikrant, 24 May 2023','1927354','www.tribuneindia.com/news/nation/mig-29k-fighter-makes-maiden-night-landing-on-ins-vikrant-navy-terms-it-historic-milestone-511201','First day landing of LCA Navy and MiG-29K on 6 February 2023; first night landing on 24 May 2023.',
('तो अँधेरे में|ये jet कैसे उतरा?','To *andhere mein|ye *jet *kaise utra?',['w_sea_carrier@night','w_sea_lookout@night 2']),[
('काली रात,|काला समुद्र,|और एक pilot को|हिलते हुए जहाज़ पर|उतरना था।','*Kaali *raat,|*kaala *samudra,|aur ek *pilot ko|*hilte hue jahaaz par|*utarna tha.',['w_sea_carrier@night:b','w_sea_newcarrier@night 2'],'danger','KAALI RAAT'),
('चौबीस May 2023,|जहाज़ INS Vikrant,|और jet|MiG उनतीस K।','*24 *May *2023,|jahaaz *INS *Vikrant,|aur jet|*MiG *29 *K.',['w_sea_newcarrier@blue','w_sea_newcarrier@night:b 2'],'dark','MiG-29K'),
('ज़मीन पर runway|दो kilometre से लंबा होता है,|यहाँ जगह है|बस कुछ सौ metre।','Zameen par *runway|*2 *kilometre se *lamba hota hai,|yahan *jagah hai|bas *kuchh *sau *metre.',['w_plain_takeoff','w_sea_newcarrier:c 2'],'danger','KUCHH SAU METRE'),
('दिन में ये काम|तीन महीने पहले|हो चुका था,|पर रात में|आँखें धोखा देती हैं।','*Din mein ye kaam|*3 *mahine *pehle|ho chuka tha,|par *raat mein|*aankhein *dhokha deti hain.',['w_sea_carrier','w_sea_skijump@dusty 2'],'still','AANKHEIN DHOKHA'),
('न ज़मीन दिखती है,|न आसमान,|बस छोटी सी रोशनी,|और उस पर|पूरा भरोसा।','*Na *zameen dikhti hai,|*na *aasmaan,|bas *chhoti si *roshni,|aur us par|*poora *bharosa.',['w_sea_jets@night','w_sea_control 2'],'danger','BAS ROSHNI'),
('Jet नीचे आया,|पीछे का hook|deck पर लगी तार में फँसा,|और कुछ ही second में|वो रुक गया।','*Jet *neeche aaya,|peeche ka *hook|deck par lagi *taar mein *phansa,|aur *kuchh hi *second mein|wo *ruk gaya.',['w_sea_carrier@blue','w_sea_carrier@blue:b 2'],'drive','HOOK, TAAR, STOP'),
('नौसेना ने कहा,|ये एक|ऐतिहासिक पड़ाव है,|क्योंकि अब Vikrant|रात में भी जागता है।','*Nausena ne kaha,|ye ek|*aitihaasik *padaav hai,|kyunki ab *Vikrant|*raat mein bhi *jaagta hai.',['w_sea_newcarrier@dawn:b','w_sea_salute@dawn 2'],'hope','RAAT MEIN BHI'),
('जहाज़ भी अपना,|deck भी अपना,|और हौसला|तो हमेशा से|अपना था।','*Jahaaz bhi *apna,|*deck bhi *apna,|aur *hausla|to *hamesha se|*apna tha.',['w_sea_skijump@dawn','w_sea_flag@dawn 2'],'hope','APNA')],'sea',
'''Kaali raat, kaala samudra, aur chalte jahaaz par fighter jet ki landing. ✈️🌑

24 May 2023: INS Vikrant par MiG-29K ki pehli night landing.

Sources: PIB (Defence), The Tribune
Aakhri photo: Indian Navy / PIB''','#INSVikrant #MiG29K #IndianNavy #SSB #NDA','w_sea_carrier',('1927354',0,'Asli photo: MiG-29K, INS Vikrant, May 2023, Indian Navy / PIB'))

story('dharchula-500','500 metre sadak nadi mein chali gayi','Road to Dharchula washed away, Uttarakhand, 30 August 2021','1751305','swarajyamag.com/news-brief/uttarakhand-bro-deploys-special-team-to-restore-connectivity-in-flash-flood-hit-dharchula-town-in-pithoragarh','30 August 2021, cloudburst near Dobat on the Pithoragarh to Tawaghat highway; about 500 m gone; 80 BRO people, excavators and JCBs day and night; foot track first; food packets for cut off villagers.',
('तो इन लोगों तक|पहला रास्ता किसने बनाया?','To in *logon tak|*pehla *raasta *kisne banaaya?',['w_valley_gorge@rain:b','w_hills_convoy@rain:b 2']),[
('कल तक|यहाँ एक सड़क थी,|आज वहाँ|सिर्फ़ नदी|बह रही थी।','*Kal tak|yahan ek *sadak thi,|*aaj wahan|*sirf *nadi|beh rahi thi.',['w_valley_gorge@rain','w_flood_flood@rain 2'],'danger','SADAK GAAYAB'),
('तीस August 2021,|उत्तराखंड का Dharchula,|Nepal की सरहद के पास,|और फटा|एक बादल।','*30 *August *2021,|Uttarakhand ka *Dharchula,|*Nepal ki sarhad ke paas,|aur *phata|ek *baadal.',['w_hills_village@rain','w_hills_street@rain 2'],'dark','DHARCHULA'),
('पाँच सौ metre सड़क|एक झटके में गई,|और ऊपर के गाँव|अकेले|रह गए।','*500 *metre *sadak|*ek *jhatke mein gayi,|aur upar ke *gaon|*akele|reh gaye.',['w_valley_gorge@dusty','w_hills_people@rain 2'],'danger','500 METRE'),
('BRO के अस्सी लोग,|बड़ी machine के साथ|वहाँ पहुँचे,|और काम शुरू हुआ,|दिन रात।','*BRO ke *80 *log,|badi *machine ke saath|*wahan pahunche,|aur kaam shuru hua,|*din *raat.',['w_hills_convoy@rain','w_hills_brief@rain 2'],'drive','80 LOG'),
('सड़क बनने में|वक़्त लगता,|इसलिए सबसे पहले|उन्होंने|एक पगडंडी काटी।','*Sadak banne mein|*waqt lagta,|isliye *sabse *pehle|unhone|ek *pagdandi *kaati.',['w_hills_march@dusty','w_hills_march@dusty:b 2'],'drive','PAGDANDI'),
('उसी पगडंडी से|लोग निकले,|और उसी से|खाने के packet|अंदर गए।','*Usi pagdandi se|log *nikle,|aur usi se|*khaane ke *packet|*andar gaye.',['w_hills_langar@dusty','w_hills_people@dusty 2'],'hope','KHAANE KE PACKET'),
('मुख्यमंत्री वहाँ पहुँचे,|तो machine के शोर के बीच|यही लोग|काम करते मिले।','*Mukhyamantri wahan pahunche,|to *machine ke *shor ke beech|*yahi *log|*kaam karte mile.',['w_hills_brief@dawn','w_hills_convoy@dawn 2'],'still','WAHI LOG'),
('पहाड़ रास्ता तोड़ता है,|और ये लोग|फिर से जोड़ देते हैं,|हर साल,|हर बारिश में।','*Pahaad raasta *todta hai,|aur ye *log|*phir se *jod dete hain,|*har *saal,|*har *baarish mein.',['w_valley_bridge@dawn','w_hills_flag@dawn 2'],'hope','PHIR SE JOD')],'hills',
'''Kal tak yahan sadak thi, aaj sirf nadi. BRO ke 80 log din raat lage rahe. 🏔️

Dharchula, Uttarakhand, 30 August 2021. Sabse pehle paidal raasta, phir khaana, phir sadak.

Sources: PIB (Defence), Swarajya
Aakhri photo: BRO / PIB''','#BRO #Uttarakhand #Dharchula #SSB #NDA','w_valley_gorge',('1751305',0,'Asli photo: Dharchula, September 2021, BRO / PIB'))

story('cycle-longewala','14 mahila officer, 1009 kilometre, aur sirf cycle','Women\'s cycling expedition Longewala to Delhi, September to October 2021','1762583','www.lokmattimes.com/national/tri-service-women-cycling-expedition-reaches-national-war-memorial','Flagged off at the Longewala war memorial on 25 September 2021; 14 women officers led by Squadron Leader Snehal Satija; 1,009 km in 12 days; met students and villagers; ended at the National War Memorial, New Delhi.',
('तो रेगिस्तान से|Delhi तक कैसे पहुँचीं?','To *registaan se|*Delhi tak *kaise pahunchin?',['w_desert_cycles@dawn','w_desert_march@dawn 2']),[
('नीचे तपती रेत,|सामने हज़ार kilometre,|और चलने के लिए|सिर्फ़|एक cycle।','Neeche *tapti *ret,|saamne *hazaar *kilometre,|aur chalne ke liye|*sirf|ek *cycle.',['w_desert_cycles','w_desert_cycles:c 2'],'danger','1009 KILOMETRE'),
('पच्चीस September 2021,|राजस्थान का लोंगेवाला,|जहाँ 1971 में|मुट्ठी भर जवानों ने|tank रोक दिए थे।','*25 *September *2021,|Rajasthan ka *Longewala,|jahan *1971 mein|*mutthi bhar *jawanon ne|*tank *rok diye the.',['w_desert_post@dusty','w_desert_burning 2'],'dark','LONGEWALA'),
('वहीं से निकलीं|चौदह महिला officer,|तीनों सेनाओं की|साझी team।','*Wahin se nikli|*14 *mahila *officer,|*teeno *senaon ki|*saajhi team.',['w_desert_salute','w_desert_cycles:b 2'],'drive','14 OFFICER'),
('आगे थीं|squadron leader स्नेहल,|और रास्ते में|न बहाना,|बस pedal।','*Aage thin|*squadron *leader *Snehal,|aur *raaste mein|*na *bahaana,|bas *pedal.',['w_desert_cycles@dawn:b','w_plain_cycles@dusty 2'],'drive','SNEHAL'),
('हर दिन|क़रीब पचासी kilometre,|धूप में, हवा में,|थके हुए पैरों से।','*Har *din|*kareeb *85 *kilometre,|*dhoop mein, *hawa mein,|*thake hue *pairon se.',['w_plain_cycles','w_plain_cycles:b 2'],'danger','ROZ 85 KM'),
('रास्ते में गाँव आते,|school आते,|और वो रुककर|लड़कियों से कहतीं,|तुम भी आ सकती हो।','Raaste mein *gaon aate,|*school aate,|aur wo *rukkar|*ladkiyon se kehtin,|*tum *bhi aa sakti ho.',['w_plain_village@dusty','w_plain_people@dawn 2'],'hope','TUM BHI'),
('बारहवें दिन|सामने था|Delhi का|National War Memorial।','*12ve *din|saamne tha|*Delhi ka|*National *War *Memorial.',['w_plain_cycles@dawn','w_plain_cycles@dawn:c 2'],'hope','12 DIN'),
('जहाँ से चलीं|वहाँ भी शहीदों के नाम थे,|जहाँ पहुँचीं|वहाँ भी,|बीच में था उनका सलाम।','*Jahan se chali|wahan bhi *shaheedon ke *naam the,|*jahan pahunchin|*wahan *bhi,|beech mein tha unka *salaam.',['w_plain_salute@dawn','w_plain_flag@dawn 2'],'hope','SALAAM')],'desert',
'''14 mahila officer, 12 din, 1009 kilometre, Longewala se Delhi, cycle par. 🚴‍♀️🇮🇳

25 September 2021 ko Longewala se nikli, National War Memorial par khatm.

Sources: PIB (Defence), Lokmat Times
Aakhri photo: Indian Air Force / PIB''','#Longewala #WomenInUniform #NationalWarMemorial #SSB #AFCAT','w_desert_cycles',('1762583',0,'Asli photo: cycling team, October 2021, Indian Air Force / PIB'))

story('aditya-vipin','Haath kuchla gaya, aur kinaara 140 kilometre door','INS Aditya helps fisherman Vipin, off Goa, 3 February 2022','1795363','www.freepressjournal.in/mumbai/mumbai-ins-aditya-provides-prompt-medical-aid-to-critically-injured-fisherman-near-goa-see-pics','Fishing boat Mahonnathan, about 75 nautical miles west of Goa; crushed fingers, heavy blood loss, low oxygen; oxygen and first aid in the boat, then treated on board; food for the crew; returned stable.',
('तो विपिन तक|मदद कैसे पहुँची?','To *Vipin tak|*madad *kaise pahunchi?',['w_sea_fishboat@dusty:c','w_sea_ship@rain 2']),[
('मछली पकड़ते हुए|उसका हाथ|कुचला गया,|ख़ून रुक नहीं रहा था,|और साँस कम पड़ रही थी।','*Machhli pakadte hue|uska *haath|*kuchla gaya,|*khoon *ruk *nahi raha tha,|aur *saans *kam pad rahi thi.',['w_sea_fishboat@dusty','w_sea_fishboat@dusty:b 2'],'danger','KHOON NAHI RUKA'),
('तीन February 2022,|Goa से|पचहत्तर समुद्री मील दूर,|नाम था विपिन।','*3 *February *2022,|*Goa se|*75 *samudri *meel door,|naam tha *Vipin.',['w_sea_flight@dusty','w_sea_fishboat@dawn 2'],'dark','VIPIN'),
('साथियों ने|radio उठाया,|और बस|मदद के लिए|पुकारते रहे।','*Saathiyon ne|*radio uthaya,|aur *bas|*madad ke liye|*pukaarte rahe.',['w_sea_fishboat@dawn:b','w_sea_control 2'],'danger','PUKAAR'),
('आवाज़ पहुँची|INS आदित्य तक,|ये एक tanker है,|जो जंगी जहाज़ों को|तेल देता है।','*Aawaaz pahunchi|INS *Aditya tak,|ye ek *tanker hai,|jo *jungi *jahaazon ko|*tel deta hai.',['w_sea_cargo@dusty:b','w_sea_ship@dusty 2'],'still','INS ADITYA'),
('उस दिन|उसने एक|छोटी सी नाव की तरफ़|अपना रास्ता मोड़ा।','*Us *din|usne ek|*chhoti si *naav ki taraf|apna *raasta *moda.',['w_sea_lookout@dusty','w_sea_ship@dawn 2'],'drive','RAASTA MODA'),
('Doctor नाव में उतरे,|पहले oxygen लगाई,|फिर विपिन को|जहाज़ पर लाए।','*Doctor naav mein *utre,|pehle *oxygen lagaayi,|phir *Vipin ko|*jahaaz par laaye.',['w_sea_fishnavy','w_sea_fishnavy:b 2'],'drive','OXYGEN'),
('टूटी हुई उँगलियाँ संभालीं,|ख़ून रोका,|और उसकी नाव के|साथियों को|गरम खाना भी दिया।','*Tooti hui *ungliyan *sambhaali,|*khoon *roka,|aur uski naav ke|*saathiyon ko|*garam *khaana bhi diya.',['w_hills_patient','w_hills_patient:b 2'],'hope','KHOON RUKA'),
('जब उसकी हालत संभली,|तो वो लौटा|अपनी ही नाव पर,|अपने ही|लोगों के बीच।','Jab uski *haalat *sambhli,|to wo *lauta|*apni *hi *naav par,|*apne *hi|*logon ke beech.',['w_sea_fishnavy@dawn','w_sea_flag@dawn 2'],'hope','APNI NAAV')],'sea',
'''Haath kuchla gaya, khoon nahi ruk raha tha, aur zameen bahut door thi. 🌊

3 February 2022, Goa se 75 samudri meel. INS Aditya ne machhuare Vipin ki jaan bachayi.

Sources: PIB (Defence), Free Press Journal
Aakhri photo: Indian Navy / PIB''','#IndianNavy #INSAditya #Goa #SSB #NDA','w_sea_fishnavy',('1795363',0,'Asli photo: INS Aditya, February 2022, Indian Navy / PIB'))

story('nechiphu-kohra','Sadak thi, par kohre mein dikhti nahi thi','Nechiphu Tunnel, Arunachal Pradesh, 2020 to 2023','1826890','indiatvnews.com/news/india/nechiphu-tunnel-built-by-bro-in-arunachal-pradesh-ready-for-inauguration-pm-modi-rajnath-singh-updates-2023-09-09-891643','Nechiphu Pass on the road to Tawang, thick fog for decades; 500 m D-shaped tunnel at 5,700 ft; foundation 12 October 2020; breakthrough blast on 20 May 2022 set off from Delhi; opened September 2023.',
('तो इस कोहरे को|कैसे हराया?','To is *kohre ko|*kaise *haraaya?',['w_hills_convoy@storm','w_hills_tunnel 2']),[
('गाड़ी चल रही थी,|और driver को|अपने ही आगे की सड़क|दिखाई नहीं दे रही थी।','*Gaadi chal rahi thi,|aur *driver ko|apne hi *aage ki *sadak|*dikhaai *nahi de rahi thi.',['w_hills_convoy@storm:b','w_hills_convoy@storm 2'],'danger','KUCHH NAHI DIKHTA'),
('अरुणाचल का|Nechiphu Pass,|इसी रास्ते से|फ़ौज|Tawang जाती है।','*Arunachal ka|*Nechiphu *Pass,|*isi raaste se|*fauj|*Tawang jaati hai.',['w_hills_village@storm','w_hills_march@storm 2'],'dark','NECHIPHU'),
('यहाँ का कोहरा|इतना घना है|कि दशकों से|क़ाफ़िले|रुक रुक कर चलते थे।','Yahan ka *kohra|itna *ghana hai|ki *dashakon se|*kaafile|*ruk *ruk kar chalte the.',['w_hills_convoy@storm:c','w_hills_people@storm 2'],'danger','GHANA KOHRA'),
('कोहरा हटाया|नहीं जा सकता,|तो BRO ने कहा,|हम उसके नीचे से|निकल जाएँगे।','*Kohra *hataaya|*nahi jaa sakta,|to *BRO ne kaha,|hum uske *neeche se|*nikal jaayenge.',['w_hills_brief@dusty','w_hills_brief@dawn 2'],'drive','NEECHE SE'),
('October 2020 में|नींव रखी गई,|और पहाड़ में|पाँच सौ metre की|सुरंग कटने लगी।','*October *2020 mein|*neenv rakhi gayi,|aur *pahaad mein|*500 *metre ki|*surang *katne lagi.',['w_hills_tunnel:b','w_sea_engine 2'],'drive','500 METRE'),
('बीस May 2022,|Delhi में एक button दबा,|और हज़ारों kilometre दूर|आख़िरी चट्टान|टूट गई।','*20 *May *2022,|*Delhi mein ek *button *daba,|aur *hazaaron kilometre door|*aakhri *chattaan|*toot gayi.',['w_sea_control','w_rock_tunnel 2'],'hope','EK BUTTON'),
('सुरंग के आर पार|रोशनी आई,|और September 2023 में|गाड़ियाँ|चलने लगीं।','*Surang ke *aar *paar|*roshni aayi,|aur *September *2023 mein|*gaadiyan|*chalne lagin.',['w_rock_tunnel:b','w_hills_convoy@dawn 2'],'hope','SEPTEMBER 2023'),
('बाहर कोहरा|आज भी वैसा ही है,|बस अब वो|किसी का रास्ता|नहीं रोकता।','*Bahar *kohra|*aaj *bhi *waisa hi hai,|bas *ab wo|kisi ka *raasta|*nahi *rokta.',['w_hills_choppers@dawn','w_hills_flag@dawn 2'],'hope','AB NAHI ROKTA')],'hills',
'''Sadak thi, par kohre mein dikhti nahi thi. BRO ne pahaad ke andar se raasta nikaala. 🏔️

Nechiphu Tunnel, Arunachal Pradesh. 20 May 2022 ko aakhri chattaan tooti, September 2023 mein khuli.

Sources: PIB (Defence), India TV
Aakhri photo: BRO / PIB''','#BRO #Arunachal #Tawang #SSB #NDA','w_hills_tunnel',('1826890',0,'Asli photo: Nechiphu Tunnel, May 2022, BRO / PIB'))

story('sushant-7','Sipahi ka beta, jise mamooli bukhaar bhi maar sakta tha','Bone marrow transplant for Sushant, 7, Army Hospital Delhi, 30 November 2023','1987514','medicaldialogues.in/news/health/hospital-diagnostics/army-hospital-in-delhi-successfully-conducts-life-saving-bone-marrow-transplant-in-a-child-121749','Son of Sepoy Pradip Paudel; ARPC1b immunodeficiency found at age one; no matching sibling; unrelated volunteer donor; high dose chemotherapy; transplant on 30 November 2023; first of its kind in India to the hospital\'s knowledge.',
('तो सुशांत को|नई ज़िंदगी किसने दी?','To *Sushant ko|*nayi *zindagi *kisne di?',['w_hills_childward:b','w_plain_hospital@dusty 2']),[
('सात साल का बच्चा,|जिसके शरीर में|बीमारी से लड़ने वाली|फ़ौज|कमज़ोर थी।','*7 *saal ka *bachcha,|jiske *shareer mein|*beemari se *ladne waali|*fauj|*kamzor thi.',['w_hills_childward','w_plain_people@dusty 2'],'danger','7 SAAL KA'),
('नाम सुशांत,|पिता सेना में सिपाही,|और बीमारी इतनी rare|कि नाम भी|कम ही लोग जानते हैं।','Naam *Sushant,|*pita *Sena mein *sipahi,|aur beemari itni *rare|ki *naam bhi|*kam *hi log jaante hain.',['w_hills_post','w_hills_march@dawn 2'],'dark','SUSHANT'),
('एक साल की उम्र से|हर छोटा infection|उसके लिए|जानलेवा था।','*Ek *saal ki umar se|har *chhota *infection|uske liye|*jaanleva tha.',['w_plain_hospital','w_hills_childward@dusty:b 2'],'danger','HAR INFECTION'),
('इलाज एक ही था,|bone marrow transplant,|पर परिवार में|भाई बहन का|match नहीं मिला।','*Ilaaj *ek hi tha,|*bone *marrow *transplant,|par *parivaar mein|*bhai *behen ka|*match *nahi mila.',['w_sea_control','w_plain_people@dawn 2'],'danger','MATCH NAHI'),
('फिर मिला|एक अनजान इंसान,|जो इस बच्चे को|जानता भी नहीं था,|पर मदद को तैयार था।','Phir mila|ek *anjaan *insaan,|jo is *bachche ko|*jaanta bhi *nahi tha,|par *madad ko *taiyaar tha.',['w_hills_people@dawn','w_hills_patient:b 2'],'hope','ANJAAN INSAAN'),
('तीस November 2023,|Delhi का Army Hospital,|पहले पुराने cell मिटाए,|फिर नए|उसकी रगों में उतारे।','*30 *November *2023,|Delhi ka *Army *Hospital,|pehle *puraane *cell *mitaaye,|phir *naye|uski *ragon mein utaare.',['w_plain_hospital@dawn','w_hills_childward@dawn 2'],'drive','30 NOVEMBER'),
('ख़तरा बहुत था,|पर transplant|सफल रहा,|और डॉक्टरों के मुताबिक़|ये देश में पहली बार था।','*Khatra *bahut tha,|par *transplant|*safal raha,|aur *doctoron ke *mutaabik|ye *desh mein *pehli *baar tha.',['w_hills_childward@dawn:b','w_plain_salute@dawn 2'],'hope','PEHLI BAAR'),
('पिता देश की|हिफ़ाज़त करते हैं,|और उस दिन सेना ने|उनके बेटे की|हिफ़ाज़त की।','*Pita *desh ki|*hifaazat karte hain,|aur us din *Sena ne|unke *bete ki|*hifaazat ki.',['w_hills_salute@dawn','w_hills_flag@dawn 2'],'hope','BETE KI HIFAAZAT')],'hills',
'''Pita sipahi, beta 7 saal ka, aur bimari jo har infection ko jaanleva bana deti thi. 🏥

30 November 2023, Army Hospital (R&R), Delhi. Ek anjaan donor aur Sena ke doctors ne Sushant ko nayi ummeed di.

Sources: PIB (Defence), Medical Dialogues
Aakhri photo: Army Hospital / PIB''','#IndianArmy #AMC #ArmyHospital #SSB #NDA','w_hills_childward',('1987514',0,'Asli photo: Army Hospital (R&R), December 2023, PIB'))

story('meghdoot-1984','Ek din pehle pahunche, aur duniya ka sabse ooncha maidan jeet liya','Operation Meghdoot, Siachen, 13 April 1984','2017834','en.wikipedia.org/wiki/Operation_Meghdoot','13 April 1984; helicopters Mi-17, Mi-8, Chetak and Cheetah carried men far above the makers\' limits; An-12, An-32, IL-76 brought stores; about 300 soldiers on the key peaks and passes before Pakistan\'s troops came; first Chetak landing on the glacier October 1978.',
('तो इतनी ऊँचाई पर|जवान कैसे पहुँचे?','To itni *oonchai par|*jawan *kaise pahunche?',['w_snow_heliland@dusty','w_snow_choppers 2']),[
('दो देशों की नज़र|एक ही बर्फ़ पर थी,|और जो|पहले पहुँचता,|वही जीतता।','*2 *deshon ki nazar|*ek *hi *barf par thi,|aur jo|*pehle *pahunchta,|*wahi *jeetta.',['w_snow_flight@dawn','w_snow_post@dawn 2'],'danger','JO PEHLE'),
('April 1984,|सियाचिन,|हवा कम,|और ठंड ऐसी|कि साँस जम जाए।','*April *1984,|*Siachen,|*hawa *kam,|aur *thand aisi|ki *saans *jam jaaye.',['w_snow_choppers@dawn','w_snow_march@storm 2'],'dark','SIACHEN'),
('ख़बर मिली|कि Pakistan की फ़ौज|इन चोटियों की|तैयारी कर रही है।','*Khabar mili|ki *Pakistan ki *fauj|in *chotiyon ki|*taiyaari kar rahi hai.',['w_snow_brief@dusty','w_snow_brief 2'],'danger','KHABAR MILI'),
('तारीख़ चुनी गई|तेरह April,|और mission का नाम,|मेघदूत।','*Taareekh chuni gayi|*13 *April,|aur *mission ka naam,|*Meghdoot.',['w_sea_control','w_snow_march@dawn 2'],'drive','13 APRIL'),
('Helicopter|अपनी तय हद से|कहीं ऊपर उड़े,|और एक एक करके|जवानों को उतारा।','*Helicopter|apni *tay *had se|*kaheen *upar ude,|aur *ek *ek karke|*jawanon ko *utaara.',['w_snow_cockpit','w_snow_heliland@dawn 2'],'drive','HAD SE UPAR'),
('बड़े जहाज़|रसद लाते रहे,|और छोटी सी टुकड़ी|बर्फ़ में|पैदल आगे बढ़ी।','*Bade *jahaaz|*rasad laate rahe,|aur *chhoti si *tukdi|*barf mein|*paidal aage badhi.',['w_snow_flight','w_snow_march 2'],'drive','PAIDAL'),
('जब तक|दूसरी फ़ौज आई,|क़रीब तीन सौ जवान|ज़रूरी दर्रों पर|बैठ चुके थे।','*Jab *tak|*doosri *fauj aayi,|kareeb *300 *jawan|*zaroori *darron par|*baith chuke the.',['w_snow_post','w_snow_post@storm 2'],'hope','300 JAWAN'),
('चालीस साल से|ज़्यादा हो गए,|और आज भी|वहाँ कोई न कोई|पहरे पर खड़ा है।','*40 *saal se|*zyada ho gaye,|aur *aaj *bhi|wahan *koi *na *koi|*pehre par khada hai.',['w_snow_post@dawn:b','w_snow_flag@dawn 2'],'hope','AAJ BHI')],'snow',
'''2 desh, ek barf, aur jo pehle pahunchta wahi jeetta. 🏔️🇮🇳

13 April 1984, Operation Meghdoot. Kareeb 300 jawan Siachen ki chotiyon par pehle pahunch gaye.

Sources: PIB (Defence), Wikipedia (Operation Meghdoot)
Aakhri photo: Indian Air Force / PIB''','#Siachen #OperationMeghdoot #IndianArmy #IndianAirForce #SSB','w_snow_choppers',('2017834',0,'Asli photo: Siachen, Indian Air Force / PIB'))

story('airship-17','Na pilot, na pankh, phir bhi 17 kilometre upar','DRDO stratospheric airship, Sheopur, 3 May 2025','2126640','www.tribuneindia.com/news/india/india-conducts-maiden-flight-trials-of-stratospheric-airship-platform','First flight trial from Sheopur, Madhya Pradesh; built by ADRDE Agra; about 17 km up with instruments; envelope pressure control and emergency deflation tested; about 62 minutes; recovered.',
('तो ये चीज़|आसमान में क्या करने गई?','To ye cheez|*aasmaan mein *kya karne gayi?',['w_plain_airship@dusty','w_plain_airship@dawn:b 2']),[
('ये हवाई जहाज़ नहीं है,|इसके पंख नहीं हैं,|इसमें pilot भी नहीं,|और ये जाता है|बादलों से ऊपर।','Ye *hawai *jahaaz *nahi hai,|iske *pankh *nahi hain,|isme *pilot *bhi *nahi,|aur ye jaata hai|*baadalon se *upar.',['w_plain_airship','w_plain_airship:b 2'],'danger','NA PILOT NA PANKH'),
('तीन May 2025,|Madhya Pradesh का श्योपुर,|और DRDO की|एक team।','*3 *May *2025,|*Madhya *Pradesh ka *Sheopur,|aur *DRDO ki|ek *team.',['w_plain_people','w_plain_convoy@dawn 2'],'dark','SHEOPUR'),
('Fighter jet|कुछ घंटे उड़ता है,|satellite बहुत दूर होता है,|और बीच की जगह|ख़ाली रह जाती है।','*Fighter *jet|*kuchh *ghante udta hai,|*satellite *bahut *door hota hai,|aur *beech ki jagah|*khaali reh jaati hai.',['w_plain_jets@dawn','w_sea_control 2'],'still','BEECH KI JAGAH'),
('इसी के लिए|Agra की lab ने|ये airship बनाया,|हल्की gas से भरा|एक बड़ा platform।','*Isi ke liye|*Agra ki *lab ne|ye *airship banaaya,|*halki *gas se bhara|ek *bada *platform.',['w_sea_engine','w_plain_brief@dusty 2'],'drive','AIRSHIP'),
('वो उठा,|और उठता गया,|सत्रह kilometre तक,|जहाँ यात्री जहाज़ भी|नहीं जाते।','Wo *utha,|aur *uthta gaya,|*17 *kilometre tak,|jahan *yatri *jahaaz bhi|*nahi jaate.',['w_plain_airship@dusty:b','w_sea_flightj 2'],'danger','17 KILOMETRE'),
('ऊपर उसकी जाँच हुई,|दबाव संभालना,|और ज़रूरत पड़े|तो सुरक्षित|नीचे आना।','*Upar uski *jaanch hui,|*dabaav *sambhaalna,|aur *zaroorat pade|to *surakshit|*neeche aana.',['w_sea_control:b','w_plain_brief@dawn 2'],'drive','JAANCH'),
('बासठ minute बाद|test पूरा हुआ,|और team ने|उसे|वापस हासिल कर लिया।','*62 *minute baad|*test *poora hua,|aur *team ne|use|*waapas *hasil kar liya.',['w_plain_convoy@dusty','w_plain_people@dawn 2'],'hope','62 MINUTE'),
('ऐसी तकनीक|दुनिया में|गिने चुने देशों के पास है,|और अब उनमें|एक नाम भारत का है।','*Aisi *takneek|*duniya mein|*gine *chune deshon ke paas hai,|aur ab unme|*ek naam *Bharat ka hai.',['w_plain_airship:b','w_plain_flag@dawn 2'],'hope','BHARAT')],'plain',
'''Na pilot, na pankh, phir bhi 17 kilometre upar. 🎈🛰️

3 May 2025, Sheopur. DRDO ke stratospheric airship ki pehli udaan, 62 minute.

Sources: PIB (Defence), The Tribune
Aakhri photo: DRDO / PIB''','#DRDO #MakeInIndia #Airship #SSB #AFCAT','w_plain_airship',('2126640',0,'Asli photo: airship, Sheopur, 3 May 2025, DRDO / PIB'))

story('kaundinya-18','Rassi se sila hua jahaaz, aur saamne khula samudra','INSV Kaundinya, Porbandar to Muscat, 29 December 2025 to 14 January 2026','2209572','www.tribuneindia.com/news/world/stitched-sailing-vessel-insv-kaundinya-successfully-concludes-historic-18-day-voyage-to-muscat/','Ship modelled on a 5th century painting in the Ajanta caves; planks stitched with coir rope, fibre and resin by artisans from Kerala under Babu Sankaran; four officers and thirteen sailors; skipper Commander Vikas Sheoran; Porbandar 29 December 2025, Muscat 14 January 2026.',
('तो क्या ये जहाज़|वहाँ पहुँच पाया?','To kya ye *jahaaz|*wahan *pahunch *paaya?',['w_sea_stitched@dusty','w_sea_flight@dusty 2']),[
('ये जहाज़|रस्सी से सिला हुआ है,|और इसे|पार करना था|पूरा अरब सागर।','Ye *jahaaz|*rassi se *sila hua hai,|aur ise|*paar karna tha|poora *Arab *Saagar.',['w_sea_stitched','w_sea_stitched:c 2'],'danger','RASSI SE SILA'),
('इसका नक़्शा|किसी computer में नहीं,|अजंता की गुफ़ा में था,|डेढ़ हज़ार साल पुरानी|एक तस्वीर में।','Iska *naksha|kisi *computer mein *nahi,|*Ajanta ki *gufa mein tha,|*1500 *saal *puraani|ek *tasveer mein.',['w_hills_people@dawn','w_hills_village@dawn 2'],'still','AJANTA'),
('Kerala के कारीगरों ने|लकड़ी के तख़्ते|नारियल की रस्सी से|हाथ से सिले।','*Kerala ke *kaarigaron ne|*lakdi ke *takhte|*naariyal ki *rassi se|*haath se *sile.',['w_plain_village','w_sea_stitched@dawn:b 2'],'drive','HAATH SE SILE'),
('उनतीस December 2025,|Gujarat का Porbandar,|सत्रह नौसैनिक|और बड़े पाल।','*29 *December *2025,|Gujarat ka *Porbandar,|*17 *nausainik|aur *bade *paal.',['w_sea_salute','w_sea_stitched@dawn 2'],'dark','17 NAUSAINIK'),
('आज के जहाज़ जैसी|लोहे की दीवार नहीं,|हर लहर पर|लकड़ी हिलती,|और रस्सी थामे रखती।','*Aaj ke jahaaz jaisi|*lohe ki *deewar *nahi,|*har *lehar par|*lakdi hilti,|aur *rassi *thaame rakhti.',['w_sea_stitched@rain:b','w_sea_lookout@rain 2'],'danger','LOHA NAHI'),
('रास्ते का मालिक था|हवा का रुख़,|और वो चलते रहे,|वैसे ही|जैसे पुराने नाविक चलते थे।','Raaste ka *malik tha|*hawa ka *rukh,|aur wo *chalte rahe,|*waise hi|jaise *puraane *naavik chalte the.',['w_sea_stitched@night','w_sea_lookout@night 2'],'drive','HAWA KA RUKH'),
('अठारह दिन बाद,|चौदह January को,|सामने दिखा|Oman का|Muscat।','*18 *din baad,|*14 *January ko,|saamne dikha|*Oman ka|*Muscat.',['w_sea_flight@dawn','w_sea_stitched@dawn:c 2'],'hope','18 DIN'),
('सदियों पहले|भारत इसी रास्ते|दुनिया तक जाता था,|और उस दिन|वो रास्ता फिर जाग गया।','*Sadiyon *pehle|*Bharat *isi raaste|*duniya tak jaata tha,|aur us din|wo *raasta *phir *jaag gaya.',['w_sea_ship@dawn','w_sea_flag@dawn 2'],'hope','RAASTA JAAGA')],'sea',
'''Rassi se sila hua jahaaz, 17 nausainik, aur poora Arab Saagar. ⛵

INSV Kaundinya: Porbandar 29 December 2025, Muscat 14 January 2026. Design Ajanta ki gufa ki tasveer se.

Sources: PIB (Defence), The Tribune
Aakhri photo: Indian Navy / PIB''','#INSVKaundinya #IndianNavy #Ajanta #SSB #NDA','w_sea_stitched',('2209572',2,'Asli photo: INSV Kaundinya, December 2025, Indian Navy / PIB'))

story('gajraj-mongolia','Fauji jahaaz, par andar na hathiyar, na sipahi','Relics of the Buddha\'s disciples flown to Mongolia, 30 May 2026','2267150','www.tribuneindia.com/news/india/iaf-plane-with-lord-buddhas-relics-lands-in-mongolia/','IL-76 Gajraj flew overnight from Delhi and landed in Mongolia at 11:25 am IST on 30 May 2026 with relics of Sariputta and Mahamoggallana, chief disciples of the Buddha; shown to the public for ten days.',
('तो इस जहाज़ में|था क्या?','To is *jahaaz mein|*tha *kya?',['w_plain_landj@night','w_sea_flightj@night 2']),[
('वायुसेना का|सबसे भारी जहाज़ों में से एक,|और अंदर|न हथियार,|न tank।','*Vayusena ka|*sabse *bhaari jahaazon mein se ek,|aur andar|*na *hathiyar,|*na *tank.',['w_plain_landj@dusty','w_desert_flight@night 2'],'danger','NA HATHIYAR'),
('May 2026,|Delhi की रात,|जहाज़ का नाम|गजराज,|और मंज़िल Mongolia।','*May *2026,|*Delhi ki *raat,|jahaaz ka naam|*Gajraj,|aur manzil *Mongolia.',['w_plain_landj@night:b','w_plain_salute@night 2'],'dark','GAJRAJ'),
('अंदर थे|दो लोगों के पवित्र अवशेष,|जो ढाई हज़ार साल पहले|बुद्ध के साथ|चले थे।','Andar the|*2 *logon ke *pavitra *avshesh,|jo *2500 *saal *pehle|*Buddha ke *saath|chale the.',['w_hills_people@dawn','w_hills_village@dusty 2'],'still','2500 SAAL'),
('सारिपुत्त|और महामोग्गल्लान,|बुद्ध के|दो सबसे बड़े शिष्य।','*Sariputta|aur *Maha *Moggallana,|*Buddha ke|*2 *sabse *bade *shishya.',['w_hills_people','w_hills_langar@dawn 2'],'still','BUDDHA KE SHISHYA'),
('रात भर उड़ान चली,|हज़ारों kilometre,|पहाड़ों और रेगिस्तान के ऊपर,|और अंदर|पूरी ज़िम्मेदारी।','*Raat *bhar *udaan chali,|*hazaaron *kilometre,|*pahaadon aur *registaan ke *upar,|aur *andar|*poori *zimmedari.',['w_snow_flight@night','w_desert_flight@blue 2'],'drive','RAAT BHAR'),
('तीस May की सुबह|ग्यारह बजकर पच्चीस पर|पहिए ज़मीन से लगे।','*30 *May ki *subah|*11 *bajkar *25 par|*pahiye *zameen se lage.',['w_plain_landj@dawn','w_plain_landj@dawn:b 2'],'hope','11:25'),
('Mongolia में|बहुत लोग|बुद्ध को मानते हैं,|और दस दिन तक|लोग दर्शन को आते रहे।','*Mongolia mein|*bahut log|*Buddha ko maante hain,|aur *10 *din tak|log *darshan ko aate rahe.',['w_plain_people@dawn','w_hills_people@dawn:b 2'],'hope','10 DIN'),
('हर उड़ान|जंग के लिए नहीं होती,|कुछ उड़ानें|दो देशों के|दिल जोड़ती हैं।','*Har *udaan|*jung ke liye *nahi hoti,|*kuchh *udaanein|*2 *deshon ke|*dil *jodti hain.',['w_sea_flightj@dawn','w_plain_flag@dawn 2'],'hope','DIL JODTI')],'plain',
'''Fauji jahaaz, par andar 2500 saal purani amaanat. ✈️☸️

30 May 2026. Vayusena ka IL-76 Gajraj Buddha ke do shishyon ke pavitra avshesh Mongolia lekar gaya.

Sources: PIB (Defence), The Tribune
Aakhri photo: Indian Air Force / PIB''','#IndianAirForce #Buddha #Mongolia #SSB #AFCAT','w_plain_landj',('2267150',0,'Asli photo: IL-76, Mongolia, May 2026, Indian Air Force / PIB'))

story('nyoma-16000','16,000 foot par parachute kholna itna khatarnaak kyun?','First live jump with the high altitude parachute, Nyoma, Ladakh, autumn 2026','2319589','swarajyamag.com/defence/india-tests-indigenous-high-altitude-parachute-for-mass-paratrooper-drops-in-extreme-mountain-terrain','Jump at 16,000 ft above sea level, parachute open at 15,500 ft, landing at Mudh, Nyoma, 13,700 ft; made by ADRDE Agra and the Ordnance Parachute Factory Kanpur; for use up to 18,000 ft; high opening shock and fast descent make such jumps risky.',
('तो पहली छलाँग|कैसे लगी?','To *pehli *chhalaang|*kaise lagi?',['w_snow_paradrop@dusty','w_snow_flight 2']),[
('ऊँचाई सोलह हज़ार foot,|हवा इतनी पतली|कि parachute भी|मुश्किल से|थाम पाए।','*Oonchai *16,000 *foot,|*hawa itni *patli|ki *parachute bhi|*mushkil se|*thaam *paaye.',['w_snow_paradrop','w_snow_paradrop:b 2'],'danger','16,000 FOOT'),
('2026,|Ladakh का Nyoma,|सरहद के पास,|जहाँ ज़मीन ख़ुद|तेरह हज़ार सात सौ foot पर है।','*2026,|*Ladakh ka *Nyoma,|*sarhad ke paas,|jahan *zameen *khud|*13,700 *foot par hai.',['w_rock_choppers@dusty','w_rock_convoy 2'],'dark','NYOMA'),
('मैदान में parachute|आराम से उतारता है,|यहाँ पतली हवा में|जवान|तेज़ी से नीचे आता है।','*Maidan mein *parachute|*aaraam se utaarta hai,|yahan *patli *hawa mein|*jawan|*tezi se *neeche aata hai.',['w_plain_paradrop','w_rock_flight@dusty 2'],'danger','TEZI SE NEECHE'),
('और parachute खुलते ही|शरीर को लगता है|एक ज़बरदस्त|झटका।','Aur parachute *khulte hi|*shareer ko lagta hai|ek *zabardast|*jhatka.',['w_snow_paradrop@dawn:b','w_plain_flight@dusty 2'],'danger','JHATKA'),
('तो Agra में|DRDO की lab ने|नया parachute बनाया,|और Kanpur की factory ने|उसे तैयार किया।','To *Agra mein|*DRDO ki *lab ne|*naya *parachute banaaya,|aur *Kanpur ki *factory ne|use *taiyaar kiya.',['w_sea_control','w_plain_brief@dusty 2'],'drive','AGRA + KANPUR'),
('Test का दिन आया,|जहाज़ का दरवाज़ा खुला,|और असली इंसान|असली ऊँचाई से|कूद गए।','*Test ka din aaya,|jahaaz ka *darwaza *khula,|aur *asli *insaan|*asli *oonchai se|*kood gaye.',['w_rock_flight@dawn','w_rock_paradrop@dawn 2'],'drive','ASLI CHHALAANG'),
('Parachute खुला|पंद्रह हज़ार पाँच सौ foot पर,|और छलाँग|सफल रही।','Parachute *khula|*15,500 *foot par,|aur *chhalaang|*safal rahi.',['w_rock_paradrop@dawn:b','w_rock_salute@dawn 2'],'hope','15,500 FOOT'),
('अब हमारे जवान|उन पहाड़ों पर भी|आसमान से उतर सकते हैं,|जहाँ साँस लेना भी|मुश्किल है।','Ab hamare *jawan|un *pahaadon par bhi|*aasmaan se *utar sakte hain,|jahan *saans lena bhi|*mushkil hai.',['w_snow_march@dawn','w_rock_flag@dawn 2'],'hope','AASMAAN SE')],'rock',
'''Patli hawa mein parachute bhi mushkil se thaamta hai. Phir bhi 16,000 foot se chhalaang. 🪂🏔️

Nyoma, Ladakh, 2026. DRDO ke naye high altitude parachute ki pehli live jump.

Sources: PIB (Defence), Swarajya
Aakhri photo: DRDO / PIB''','#DRDO #ParaSF #Ladakh #SSB #NDA','w_snow_paradrop',('2319589',2,'Asli photo: Nyoma, Ladakh, 2026, DRDO / PIB'))

story('deotibba-13','Samudra waali 13 officer, aur saamne 6001 metre ka pahaad','Navy women on Mount Deo Tibba, Himachal, 10 June 2018','1535529','forceindia.net/?p=6483','All-women naval team led by Lt Cdr Kokila Sajwan; Deo Tibba, 6,001 m; base camp 4,250 m, summit camp 5,250 m; white-outs, heavy snow and wind; about 12 hours of climbing; on top at 1 pm on 10 June 2018.',
('तो नौसेना की ये team|ऊपर कैसे पहुँची?','To *Nausena ki ye *team|*upar *kaise pahunchi?',['w_snow_flight@dusty','w_snow_choppers@dusty 2']),[
('इनका काम|समुद्र में था,|पर इस बार|सामने थी|बर्फ़ की एक दीवार।','Inka *kaam|*samudra mein tha,|par *is *baar|saamne thi|*barf ki ek *deewar.',['w_snow_climbers','w_sea_ship 2'],'danger','SAMUDRA SE PAHAAD'),
('June 2018,|Himachal का Deo Tibba,|छह हज़ार एक metre,|और तेरह|महिला officer।','*June *2018,|Himachal ka *Deo *Tibba,|*6001 *metre,|aur *13|*mahila *officer.',['w_snow_flight@dawn','w_hills_people@dawn 2'],'dark','DEO TIBBA'),
('आगे थीं|lieutenant commander कोकिला,|और पीछे|बारह साथी,|एक ही इरादे से जुड़ीं।','*Aage thin|*lieutenant *commander *Kokila,|aur peeche|*12 *saathi,|*ek *hi *iraade se *judi.',['w_hills_march@dawn','w_snow_climbers@dawn 2'],'still','KOKILA'),
('ऊपर जाते जाते|मौसम बिगड़ा,|चारों तरफ़ सफ़ेद,|न ज़मीन दिखे,|न आसमान।','Upar jaate jaate|*mausam *bigda,|*chaaron *taraf *safed,|*na *zameen dikhe,|*na *aasmaan.',['w_snow_climbers@storm','w_snow_climbers@storm:b 2'],'danger','SAB SAFED'),
('इसे white out कहते हैं,|इसमें|एक ग़लत क़दम|आख़िरी हो सकता है।','Ise *white *out kehte hain,|isme|ek *galat *kadam|*aakhri ho sakta hai.',['w_snow_village@storm','w_snow_flag@storm 2'],'danger','WHITE OUT'),
('आख़िरी चढ़ाई|लगभग बारह घंटे चली,|थकान,|तेज़ हवा,|क़दम दर क़दम।','*Aakhri *chadhai|*lagbhag *12 *ghante chali,|*thakaan,|*tez *hawa,|*kadam *dar *kadam.',['w_snow_climbers@blue','w_snow_climbers:c 2'],'drive','12 GHANTE'),
('दस June,|दोपहर एक बजे,|सबसे ऊपर|पहुँच गई|पूरी team।','*10 *June,|*dopahar *1 *baje,|*sabse *upar|*pahunch *gayi|*poori *team.',['w_snow_summit@day','w_snow_summit@day:b 2'],'hope','1 BAJE'),
('लहरें हों|या बर्फ़,|हौसला|दोनों को|एक जैसा देखता है।','*Lehrein hon|ya *barf,|*hausla|*dono ko|*ek *jaisa dekhta hai.',['w_snow_summit@dawn','w_snow_flag@dawn 2'],'hope','HAUSLA')],'snow',
'''Samudra ki 13 mahila officer, aur 6001 metre ka pahaad. 🏔️⚓

10 June 2018, Deo Tibba, Himachal. Lt Cdr Kokila Sajwan ki team 12 ghante ki chadhai ke baad choti par.

Sources: PIB (Defence), FORCE
Aakhri photo: Indian Navy / PIB''','#IndianNavy #Mountaineering #WomenInUniform #SSB #CDS','w_snow_climbers',('1535529',0,'Asli photo: Deo Tibba team, June 2018, Indian Navy / PIB'))

story('chadar-sagar','Barf tooti, aur wo minus 20 ke paani mein tha','IAF trekkers save a man on the frozen Zanskar, January 2019','1559963','www.asianage.com/metros/mumbai/140119/iaf-saves-engineer-from-ladakh-river.html','Seven air warriors of Air Force Station Thoise under Wing Commander Vikrant Uniyal on the Chadar trek, 65 km in five days, minus 15 to minus 25 degrees; Sagar, an engineer from Mumbai, broke through the ice; pulled out with ropes and their gear.',
('तो सागर को|बाहर किसने निकाला?','To *Sagar ko|*bahar *kisne nikaala?',['w_snow_people@dusty','w_snow_march@dusty 2']),[
('वो नदी के ऊपर चल रहा था,|नदी जमी हुई थी,|और अचानक|उसके नीचे की बर्फ़|टूट गई।','Wo *nadi ke *upar chal raha tha,|nadi *jami hui thi,|aur *achanak|uske *neeche ki *barf|*toot gayi.',['w_snow_climbers@dusty:b','w_snow_flag@storm 2'],'danger','BARF TOOTI'),
('January 2019,|Ladakh की Zanskar नदी,|जो सर्दी में|बर्फ़ की सड़क|बन जाती है।','*January *2019,|Ladakh ki *Zanskar nadi,|jo *sardi mein|*barf ki *sadak|ban jaati hai.',['w_snow_village@dawn','w_snow_flight@dawn 2'],'dark','ZANSKAR'),
('लोग इसे|चादर trek कहते हैं,|दिन में भी|तापमान रहता है|माइनस बीस तक।','Log ise|*Chadar *trek kehte hain,|*din mein bhi|*taapmaan rehta hai|*minus *20 *tak.',['w_snow_people','w_snow_climbers@dawn:b 2'],'still','CHADAR'),
('Mumbai का engineer सागर|उसी पानी में था,|जहाँ इंसान|ज़्यादा देर|नहीं टिक पाता।','*Mumbai ka *engineer *Sagar|*usi *paani mein tha,|jahan *insaan|*zyada *der|*nahi *tik paata.',['w_snow_people@storm','w_snow_climbers@storm 2'],'danger','BARFEELA PAANI'),
('उसकी चीख़|पास ही चल रहे|सात लोगों ने सुनी,|वो वायुसेना के|जवान थे।','Uski *cheekh|*paas hi *chal rahe|*7 *logon ne suni,|wo *Vayusena ke|*jawan the.',['w_snow_march@dawn','w_snow_march@dawn:b 2'],'drive','7 LOG'),
('ये लोग|गणतंत्र दिवस के सम्मान में|trek पर निकले थे,|और उनके पास|रस्सियाँ थीं।','Ye log|*Gantantra *Diwas ke *samman mein|*trek par nikle the,|aur unke paas|*rassiyan thin.',['w_snow_climbers@dawn','w_snow_brief@dawn 2'],'drive','RASSIYAN'),
('Wing commander Vikrant की|team ने रस्सी डाली,|और सागर को|बर्फ़ के ऊपर|खींच लिया।','*Wing *commander *Vikrant ki|*team ne *rassi daali,|aur *Sagar ko|*barf ke *upar|*kheench liya.',['w_snow_climbers','w_snow_checkup@dawn 2'],'hope','KHEENCH LIYA'),
('वो trek पर|गणतंत्र दिवस के लिए निकले थे,|और लौटे|एक ज़िंदगी|बचाकर।','Wo *trek par|*Gantantra *Diwas ke liye nikle the,|aur *laute|ek *zindagi|*bachaakar.',['w_snow_summit@dawn:b','w_snow_flag@dawn 2'],'hope','EK ZINDAGI')],'snow',
'''Jami hui nadi, tooti hui barf, aur minus 20 ka paani. 🧊

January 2019, Chadar trek, Ladakh. Vayusena ke 7 jawan paas hi the. Unhone Mumbai ke engineer Sagar ko kheench nikaala.

Sources: PIB (Defence), The Asian Age
Aakhri photo: Indian Air Force / PIB''','#IndianAirForce #ChadarTrek #Ladakh #SSB #AFCAT','w_snow_climbers',('1559963',0,'Asli photo: Chadar trek team, January 2019, Indian Air Force / PIB'))
