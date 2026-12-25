"""tenth batch, same short form as make_batch1.py; facts from official PIB releases plus a second report, real PIB photo at the end"""
import make_batch1 as m
B='https://';P=B+'pib.gov.in/PressReleasePage.aspx?PRID=';story=m.story
m.ASK.update({
 'ongc-ditch':('तो इन नौ लोगों तक|पहले कौन पहुँचा?','To in *9 *logon tak|pehle *kaun pahuncha?',['w_sea_overboard@dusty:b','w_sea_lookout@rain 2']),
 'kanchan-dark':('तो अँधेरे में|इन बारह लोगों को किसने निकाला?','To *andhere mein|in *12 logon ko *kisne nikala?',['w_sea_drift@night','w_sea_ship@night 2']),
 'seagull-nine':('तो डूबते tanker को|सीधा कैसे किया गया?','To *doobte *tanker ko|seedha *kaise kiya gaya?',['w_sea_tilt@dawn','w_sea_ship@rain:b 2']),
 'manju-matha':('तो इन छह लोगों तक|मदद कैसे पहुँची?','To in *6 logon tak|madad *kaise pahunchi?',['w_sea_fishboat@rain:c','w_sea_lookout@rain:b 2']),
 'lorenzo-putha':('तो इन मछुआरों को|किसने छुड़ाया?','To in *machhuaron ko|*kisne *chhudaya?',['w_sea_skiff@dawn','w_sea_control 2']),
 'saint-nicholas':('तो बीच समुद्र में|इनकी मदद किसने की?','To beech *samudra mein|inki *madad *kisne ki?',['w_sea_fishboat@dusty:b','w_sea_ship@dawn 2']),
 'rohtang-gorge':('तो उन्हें अस्पताल तक|कैसे पहुँचाया गया?','To unhe *aspataal tak|*kaise pahunchaya gaya?',['w_rock_lostcar@dusty:b','w_rock_choppers 2']),
 'bhadarwah-bus':('तो इतनी ऊँचाई से|इन्हें कैसे निकाला?','To itni *oonchai se|inhe *kaise nikala?',['w_hills_street@dusty','w_hills_choppers@dawn 2']),
 'sangli-flood':('तो डूबे हुए गाँवों तक|जवान कैसे पहुँचे?','To *doobe hue gaon tak|*jawan *kaise pahunche?',['w_flood_flood@rain:b','w_flood_boat@rain 2']),
 'jamnagar-boats':('तो शहर के अंदर|नौसेना कैसे पहुँची?','To *sheher ke andar|*nausena *kaise pahunchi?',['w_flood_street@dusty','w_flood_boat@dawn 2']),
 'vijayawada-drop':('तो छतों पर बैठे लोगों तक|खाना कैसे पहुँचा?','To *chhaton par baithe logon tak|*khaana *kaise pahuncha?',['w_flood_stranded@dawn','w_flood_choppers@dusty 2']),
 'shirur-tanker':('तो gas से भरे tanker को|किसने निकाला?','To *gas se bhare *tanker ko|*kisne nikala?',['w_valley_gorge@dusty','w_hills_convoy@rain:b 2']),
 'elim-captain':('तो captain को|ज़मीन तक कैसे लाए?','To *captain ko|*zameen tak *kaise laaye?',['w_sea_cargo@rain:b','w_plain_scramble@dawn 2']),
 'huawei-sailor':('तो कोहरे में|उसे कैसे निकाला गया?','To *kohre mein|use *kaise nikala gaya?',['w_sea_cargo@dusty','w_sea_ship@dusty:b 2']),
 'sengalamman':('तो आधी रात को|उसे किसने बचाया?','To *aadhi *raat ko|use *kisne bachaya?',['w_sea_fishboat@night','w_sea_ship@night:b 2']),
 'yagi-relief':('तो इतनी जल्दी|मदद कैसे पहुँची?','To itni *jaldi|*madad *kaise pahunchi?',['w_flood_stranded@rain:b','w_sea_ferry 2']),
 'st-francis':('तो इतनी दूर|रात में कौन पहुँचा?','To itni *door|*raat mein *kaun pahuncha?',['w_sea_fishboat@night:b','w_sea_lookout@night 2'])})

story('ongc-ditch','Rig par utarna tha, helicopter paani mein gir gaya','Pawan Hans helicopter working for ONGC, Mumbai High, 28 June 2022',[P+'1837686',B+'maritime-executive.com/article/four-killed-in-helicopter-crash-near-ongc-offshore-oil-rig'],'Two pilots and seven others aboard; OSV Malviya-16 picked up four, a lifeboat of rig Sagar Kiran one, Navy Sea King and ALH four in critical condition who died; over within two hours.',[
('समुद्र के बीच|एक oil rig,|उस पर उतरता helicopter,|और अचानक|वो सीधा पानी में चला गया।','*Samudra ke beech|ek *oil *rig,|us par utarta *helicopter,|aur *achanak|wo seedha *paani mein chala gaya.',['w_sea_rig@dusty','w_sea_rig@rain:b 3'],'danger','PAANI MEIN'),
('अट्ठाईस June 2022,|Mumbai High,|जहाँ समुद्र के नीचे से|तेल निकाला जाता है।','*28 *June *2022,|*Mumbai *High,|jahan samudra ke neeche se|*tel nikala jaata hai.',['w_sea_rig','w_sea_flight@dusty 2'],'dark','MUMBAI HIGH'),
('Helicopter में नौ लोग थे,|दो pilot,|और सात|rig पर जाने वाले।','Helicopter mein *9 *log the,|*2 *pilot,|aur *7|*rig par jaane waale.',['w_sea_cockpit@dusty','w_sea_overboard@rain 2'],'danger','9 LOG'),
('Mumbai में|Coast Guard को|ख़तरे का signal मिला,|और फ़ौरन|सबको ख़बर दी गई।','*Mumbai mein|*Coast *Guard ko|*khatre ka *signal mila,|aur *fauran|sabko *khabar di gayi.',['w_sea_control','w_sea_control:b 2'],'drive','SIGNAL'),
('सबसे पास था|एक जहाज़, Malviya सोलह,|उसने ख़राब मौसम में|चार लोगों को|पानी से निकाल लिया।','Sabse *paas tha|ek jahaaz, *Malviya *16,|usne *kharaab mausam mein|*4 *logon ko|paani se *nikaal liya.',['w_sea_ship@rain','w_sea_fishaid@rain:b 2'],'drive','MALVIYA 16'),
('Rig से भी|एक lifeboat उतरी,|और एक और आदमी को|बचा लाई।','*Rig se bhi|ek *lifeboat utri,|aur *ek aur aadmi ko|*bacha laayi.',['w_sea_rig@dusty:b','w_sea_rescued@dusty 2'],'hope','LIFEBOAT'),
('नौसेना के helicopter|बाक़ी चार को|लेकर उड़े,|पर उनकी जान|नहीं बच सकी।','*Nausena ke helicopter|*baaki *4 ko|lekar ude,|par unki *jaan|*nahi bach saki.',['w_sea_shipwinch@dusty','w_sea_shipheli@dusty 2'],'sad'),
('दो घंटे में|नौ के नौ लोग|पानी से बाहर थे,|और पाँच|घर लौट सके।','*2 *ghante mein|*9 ke *9 log|paani se *bahar the,|aur *5|*ghar laut sake.',['w_sea_rescued@dawn:b','w_sea_flag@dawn 2'],'hope','2 GHANTE')],'sea',
'''Rig par utarte waqt helicopter samudra mein gir gaya. Andar 9 log the. 🚁🌊

28 June 2022, Mumbai High. Coast Guard, Navy aur ONGC ki team ne 2 ghante mein sabko paani se nikala. 5 log bach gaye, 4 ko nahi bachaya ja saka.

Sources: PIB (Defence), The Maritime Executive
Aakhri photo: Indian Coast Guard / PIB''','#IndianCoastGuard #IndianNavy #MumbaiHigh #SSB #NDA','w_sea_rig',('1837686',0,'Asli photo: Mumbai High, June 2022, Indian Coast Guard / PIB'))

story('kanchan-dark','Na engine, na bijli, aur jahaaz jhukne laga','MV Kanchan off Umargam, Gujarat, 21 July 2021',[P+'1737631',B+'www.tribuneindia.com/news/nation/12-crew-of-cargo-ship-mv-kanchan-stranded-off-gujarat-coast-saved-286666'],'Contaminated fuel stopped the engine, no electricity; steel coils aboard; anchored and leaning to starboard; MV Hermeez diverted through the International Safety Net, 12 crew taken off at night.',[
('जहाज़ की बिजली गई,|engine बंद हुआ,|और फिर|वो एक तरफ़|झुकने लगा।','Jahaaz ki *bijli gayi,|*engine *band hua,|aur phir|wo *ek *taraf|*jhukne laga.',['w_sea_drift@rain:c','w_sea_tilt@night 2'],'danger','BIJLI GAYI'),
('इक्कीस July 2021,|Gujarat के Umargam के पास,|जहाज़ का नाम Kanchan,|और उस पर|बारह लोग।','*21 *July *2021,|Gujarat ke *Umargam ke paas,|jahaaz ka naam *Kanchan,|aur us par|*12 *log.',['w_sea_drift@dusty','w_sea_drift@dusty:b 3'],'dark','12 LOG'),
('गड़बड़ तेल में थी,|उसी ने engine को|रोक दिया,|और ऊपर से|मौसम भी ख़राब था।','*Gadbad *tel mein thi,|usi ne *engine ko|*rok diya,|aur upar se|*mausam bhi *kharaab tha.',['w_sea_engine','w_sea_drift@rain 2'],'danger','GADBAD TEL'),
('अंदर भरा था steel,|हज़ारों kilo,|और शाम तक|जहाज़ दाईं तरफ़|झुक चुका था।','Andar bhara tha *steel,|*hazaaron *kilo,|aur *shaam tak|jahaaz *daayin taraf|*jhuk chuka tha.',['w_sea_tilt@blue','w_sea_tilt@blue:b 2'],'danger','STEEL'),
('Mumbai में|Coast Guard ने|आस पास के जहाज़ों को|message भेजा,|कौन सबसे पास है?','*Mumbai mein|*Coast *Guard ne|aas paas ke *jahaazon ko|*message bheja,|*kaun sabse *paas hai?',['w_sea_control:b','w_sea_control 3'],'drive','MESSAGE'),
('जवाब दिया|जहाज़ Hermeez ने,|उसने फ़ौरन|रास्ता बदला,|और अँधेरे में चल पड़ा।','*Jawab diya|jahaaz *Hermeez ne,|usne *fauran|*raasta *badla,|aur *andhere mein chal pada.',['w_sea_cargo@night','w_sea_lookout@night 2'],'drive','HERMEEZ'),
('ऊँची लहरों के बीच,|उसी रात,|बारह के बारह लोग|सुरक्षित|उतार लिए गए।','*Oonchi *lehron ke beech,|*usi *raat,|*12 ke *12 log|*surakshit|utaar liye gaye.',['w_sea_boarders@night:b','w_sea_rescued@night 2'],'hope','12 KE 12'),
('जहाज़ अँधेरे में था,|पर वो बारह लोग|अकेले नहीं थे।','Jahaaz *andhere mein tha,|par wo *12 *log|*akele *nahi the.',['w_sea_ship@dawn:b'],'hope','AKELE NAHI')],'sea',
'''Engine band, bijli gayab, aur jahaaz ek taraf jhukta ja raha tha. 🚢🌑

21 July 2021, Umargam ke paas. Coast Guard ne MV Hermeez ko moda, aur usi raat MV Kanchan ke 12 ke 12 log bacha liye gaye.

Sources: PIB (Defence), The Tribune
Aakhri photo: Indian Coast Guard / PIB''','#IndianCoastGuard #Gujarat #Rescue #SSB #NDA','w_sea_drift',('1737631',0,'Asli photo: MV Kanchan, July 2021, Indian Coast Guard / PIB'))

story('seagull-nine','9000 ton tel, aur tanker palatne waala tha','Tanker Seagull 9 off Paradip, Odisha, 27 September 2026',[P+'2316037',B+'maritime-executive.com/article/indian-coast-guard-stops-flooding-on-product-tanker-in-distress'],'About 37 nautical miles off Paradip; 23 crew; 9,000 t palm oil; engine failure and flooded ballast tank; ICGS Vishwast; two damaged pipes blanked, a third contained; Dornier; tug Dolphin; sheen gone on 28 September.',[
('नौ हज़ार ton तेल|से भरा tanker,|उसमें पानी घुस रहा था,|और वो|पलटने वाला था।','*9000 *ton *tel|se bhara *tanker,|usme *paani ghus raha tha,|aur wo|*palatne waala tha.',['w_sea_tilt@rain','w_sea_tilt@rain:b 2'],'danger','9000 TON'),
('सत्ताईस September 2026,|Odisha का Paradip,|सुबह साढ़े सात बजे|जहाज़ Seagull nine से|मदद की पुकार आई।','*27 *September *2026,|Odisha ka *Paradip,|subah *saadhe *7 baje|jahaaz *Seagull *nine se|*madad ki pukaar aayi.',['w_sea_cargo@dawn','w_sea_control 3'],'dark','SEAGULL 9'),
('Engine बंद था,|नीचे की एक tank|पानी से भर रही थी,|और अंदर|तेईस लोग थे।','*Engine *band tha,|neeche ki ek *tank|*paani se bhar rahi thi,|aur andar|*23 *log the.',['w_sea_tilt@dusty','w_sea_drift@dawn:c 2'],'danger','23 LOG'),
('Coast Guard का|जहाज़ Vishwast पहुँचा,|और एक special team|उसी झुके हुए जहाज़ पर|चढ़ गई।','*Coast *Guard ka|jahaaz *Vishwast pahuncha,|aur ek *special *team|usi *jhuke hue jahaaz par|*chadh gayi.',['w_sea_ship@dawn','w_sea_boarders@dusty 2'],'drive','VISHWAST'),
('Pump उतारे गए,|पानी बाहर फेंका,|और टूटे हुए pipe|एक एक करके|बंद किए।','*Pump utaare gaye,|paani *bahar phenka,|aur *toote hue *pipe|*ek *ek karke|*band kiye.',['w_sea_engine:b','w_sea_engine 2'],'drive','PUMP'),
('ऊपर से|Dornier विमान नज़र रखे था,|कि तेल समुद्र में|न फैल जाए।','Upar se|*Dornier vimaan *nazar rakhe tha,|ki *tel samudra mein|*na *phail jaaye.',['w_sea_flight@dawn','w_sea_cockpit@dawn 1'],'dark','DORNIER'),
('जहाज़ सँभल गया,|तेईस के तेईस लोग|सुरक्षित रहे,|और एक tug|उसे खींचकर ले गई।','Jahaaz *sambhal gaya,|*23 ke *23 log|*surakshit rahe,|aur ek *tug|use *kheench kar le gayi.',['w_sea_rescued','w_sea_cargo@dawn:c 2'],'hope','23 KE 23'),
('लोग भी बचे,|और समुद्र भी|साफ़ रहा।','*Log bhi bache,|aur *samudra bhi|*saaf raha.',['w_sea_salute@dawn'],'hope','SAMUDRA SAAF')],'sea',
'''9000 ton palm oil, 23 log, aur jahaaz palatne waala tha. 🛢️🌊

September 2026, Paradip, Odisha. Coast Guard ki team jhuke hue tanker par chadhi, paani nikala aur toote pipe band kiye.

Sources: PIB (Defence), The Maritime Executive
Aakhri photo: Indian Coast Guard / PIB''','#IndianCoastGuard #Paradip #Odisha #SSB #NDA','w_sea_tilt',('2316037',0,'Asli photo: Seagull 9, September 2026, Indian Coast Guard / PIB'))

story('manju-matha','Remote se chalne waala lifebuoy','Fishing boat Manju Matha off Mangaluru, 29 June 2026',[P+'2279313',B+'www.onmanorama.com/news/kerala/2026/06/30/coast-guard-rescues-six-fishermen-from-sinking-boat-off-mangaluru.html'],'Call at about 1600 hrs, 33 nautical miles off Surathkal; hull damage and flooding; ICGS Sachet; remote-operated lifebuoys; all six safe by 1800 hrs.',[
('इन लोगों तक|कोई boat नहीं पहुँच सकती थी,|तो भेजा गया|एक lifebuoy,|जो remote से चलता है।','In logon tak|*koi *boat nahi pahunch sakti thi,|to bheja gaya|ek *lifebuoy,|jo *remote se chalta hai.',['w_sea_overboard@rain:b','w_sea_overboard 3'],'danger','REMOTE LIFEBUOY'),
('उनतीस June 2026,|Karnataka का Mangaluru,|शाम के चार बजे|radio पर|एक आवाज़ आई।','*29 *June *2026,|Karnataka ka *Mangaluru,|shaam ke *4 *baje|*radio par|ek *awaaz aayi.',['w_sea_ship@dusty','w_sea_control:b 2'],'dark','MANGALURU'),
('मछली पकड़ने वाली boat,|नाम Manju Matha,|नीचे से टूट चुकी थी,|और पानी|भरता जा रहा था।','*Machhli pakadne waali boat,|naam *Manju *Matha,|neeche se *toot chuki thi,|aur *paani|*bharta ja raha tha.',['w_sea_fishboat@rain','w_sea_fishboat@rain:b 2'],'danger','PAANI BHAR RAHA'),
('अंदर छह मछुआरे,|किनारा साठ kilometer दूर,|और सामने|ऊँची लहरें।','Andar *6 *machhuare,|kinaara *60 *kilometer door,|aur saamne|*oonchi *lehrein.',['w_sea_overboard@dusty','w_sea_lookout@dusty 2'],'danger','6 MACHHUARE'),
('Coast Guard का|जहाज़ Sachet|उसी तरफ़ मुड़ा,|पर हवा इतनी तेज़ थी|कि पास जाना ख़तरा था।','*Coast *Guard ka|jahaaz *Sachet|usi taraf *muda,|par *hawa itni tez thi|ki *paas jaana *khatra tha.',['w_sea_ship@rain','w_sea_cockpit@rain 3'],'drive','SACHET'),
('तब जहाज़ से|वो lifebuoy पानी में उतरा,|और लहरों को काटते हुए|मछुआरों तक|पहुँच गया।','Tab *jahaaz se|wo *lifebuoy paani mein utra,|aur *lehron ko kaat-te hue|machhuaron tak|*pahunch gaya.',['w_sea_overboard:b','w_sea_zodiac@dusty 2'],'drive','PAHUNCH GAYA'),
('शाम छह बजे तक,|सिर्फ़ दो घंटे में,|छह के छह लोग|जहाज़ पर थे।','Shaam *6 *baje tak,|sirf *2 *ghante mein,|*6 ke *6 log|*jahaaz par the.',['w_sea_rescued@dusty:b','w_sea_fishaid@dusty 2'],'hope','2 GHANTE'),
('Machine ने रास्ता बनाया,|पर हिम्मत|उन जवानों की थी।','*Machine ne raasta banaya,|par *himmat|un *jawanon ki thi.',['w_sea_flag@dawn'],'hope','HIMMAT')],'sea',
'''Boat paas nahi ja sakti thi, to Coast Guard ne remote se chalne waala lifebuoy bheja. 🛟🇮🇳

29 June 2026, Mangaluru. ICGS Sachet ne 2 ghante mein Manju Matha ke 6 machhuaron ko bacha liya.

Sources: PIB (Defence), Onmanorama
Aakhri photo: Indian Coast Guard / PIB''','#IndianCoastGuard #Mangaluru #Rescue #SSB #NDA','w_sea_overboard',('2279313',0,'Asli photo: Mangaluru, June 2026, Indian Coast Guard / PIB'))

story('lorenzo-putha','3 desh, 3 luteri, aur 6 machhuare','Hijack of the Sri Lankan trawler Lorenzo Putha 04, 27 to 29 January 2024',[P+'2000673',B+'news.navy.lk/operation-news/2024/01/29/202401291900',B+'news.usni.org/2024/01/30/indian-navy-repels-3-somali-pirate-hijackings'],'955 nautical miles east of Mogadishu; three pirates; INS Sharda and a Sea Guardian drone; information through IFC IOR; stopped by the Seychelles ship Topaz on 29 January; all six safe.',[
('तीन लुटेरे|एक छोटी सी boat पर चढ़े,|छह मछुआरों को पकड़ा,|और उन्हें|समुद्र में ले चले।','*3 *lutere|ek *chhoti si *boat par chadhe,|*6 *machhuaron ko pakda,|aur unhe|*samudra mein le chale.',['w_sea_skiff@dusty','w_sea_fishboat@dusty 2'],'danger','3 LUTERE'),
('सत्ताईस January 2024,|Somalia से बहुत दूर,|Sri Lanka की boat|Lorenzo Putha।','*27 *January *2024,|*Somalia se *bahut door,|*Sri *Lanka ki boat|*Lorenzo *Putha.',['w_sea_fishboat@dawn:c','w_sea_fishboat@dawn 2'],'dark','SOMALIA'),
('किनारा|सत्रह सौ kilometer दूर था,|और इतने बड़े समुद्र में|एक छोटी सी boat|ढूँढनी थी।','Kinaara|*1700 *kilometer door tha,|aur itne *bade samudra mein|ek *chhoti si boat|*dhoondhni thi.',['w_sea_patrol','w_sea_flight 2'],'danger','1700 KM'),
('भारत की नौसेना ने|Kochi से|INS Sharda को रवाना किया,|और ऊपर से|एक drone लगाया।','*Bharat ki nausena ne|*Kochi se|*INS *Sharda ko ravaana kiya,|aur *upar se|ek *drone lagaya.',['w_sea_ship','w_sea_ship:b 2'],'drive','INS SHARDA'),
('Delhi के पास|एक centre है,|जहाँ कई देश मिलकर|समुद्र पर|नज़र रखते हैं।','*Delhi ke paas|ek *centre hai,|jahan *kai *desh milkar|samudra par|*nazar rakhte hain.',['w_sea_control','w_sea_control:b 2'],'dark','KAI DESH'),
('वहीं से ख़बर|Seychelles पहुँची,|और उनके जहाज़ Topaz ने|boat को|रास्ते में रोक लिया।','Wahin se *khabar|*Seychelles pahunchi,|aur unke jahaaz *Topaz ne|boat ko|*raaste mein *rok liya.',['w_sea_raid@dawn','w_sea_raid 2'],'drive','TOPAZ'),
('तीनों लुटेरों ने|हथियार डाल दिए,|और छह के छह मछुआरे|सुरक्षित थे।','*Teenon luteron ne|*hathiyaar daal diye,|aur *6 ke *6 machhuare|*surakshit the.',['w_sea_custody@dawn','w_sea_rescued@dawn 2'],'hope','6 KE 6'),
('समुद्र बहुत बड़ा है,|पर जब देश साथ हों,|तो लुटेरे|छुप नहीं सकते।','Samudra *bahut *bada hai,|par jab *desh *saath hon,|to *lutere|*chhup *nahi sakte.',['w_sea_flag:b','w_sea_salute 2'],'hope','DESH SAATH')],'sea',
'''3 luteron ne 6 machhuaron ki boat chheen li. Phir 3 desh ek saath nikle. 🏴‍☠️🇮🇳

January 2024. Bharat, Seychelles aur Sri Lanka ne milkar Lorenzo Putha 04 ko chhudaya. INS Sharda aur Navy ka drone talaash mein lage the.

Sources: PIB (Defence), Sri Lanka Navy, USNI News
Aakhri photo: Indian Navy / PIB''','#IndianNavy #INSSharda #AntiPiracy #SSB #NDA','w_sea_skiff',('2000673',0,'Asli photo: Lorenzo Putha 04, January 2024, Indian Navy / PIB'))

story('saint-nicholas','Ghar se nikle, aur poora desh band ho gaya','INS Nireekshak and the fishing boat Saint Nicholas off Kochi, 1 April 2020',[P+'1610412',B+'business-standard.com/article/pti-stories/navy-rescues-10-fishermen-stranded-in-sea-off-kochi-coast-120040201390_1.html'],'Left Kochi on 12 March; ten crew; home port Kolachel; could not enter Kochi because of the lockdown; 300 litres fuel, water and food moved by the ship crane without contact.',[
('ये दस लोग|मछली पकड़ने निकले थे,|और जब लौटे,|तो पूरा देश|बंद हो चुका था।','Ye *10 *log|*machhli pakadne nikle the,|aur jab *laute,|to *poora *desh|*band ho chuka tha.',['w_sea_fishboat@dusty','w_sea_fishboat@dusty:c 2'],'danger','DESH BAND'),
('बारह March 2020 को|Kochi से निकली|ये boat,|नाम Saint Nicholas।','*12 *March *2020 ko|*Kochi se nikli|ye boat,|naam *Saint *Nicholas.',['w_sea_fishboat@dawn','w_sea_fishboat@dawn:b 2'],'dark','12 MARCH'),
('बीस दिन बाद|तेल ख़त्म होने को था,|पानी भी,|और खाना भी।','*20 *din baad|*tel *khatam hone ko tha,|*paani bhi,|aur *khaana bhi.',['w_sea_overboard@dusty:b','w_sea_fishboat@blue 1'],'danger','20 DIN'),
('Kochi से तेल लेना था,|पर lockdown में|वो अंदर|आ ही नहीं सकते थे।','*Kochi se *tel lena tha,|par *lockdown mein|wo *andar|aa hi *nahi sakte the.',['w_hills_street','w_hills_street@dusty:b 2'],'danger','LOCKDOWN'),
('एक April को|गश्त पर निकले|INS Nireekshak ने|इस boat को|देख लिया।','*1 *April ko|*gasht par nikle|*INS *Nireekshak ne|is *boat ko|*dekh liya.',['w_sea_ship@dawn:c','w_sea_lookout 2'],'drive','NIREEKSHAK'),
('पर corona का डर था,|कोई किसी को|छू नहीं सकता था,|तो काम आई|जहाज़ की crane।','Par *corona ka *darr tha,|koi kisi ko|*chhoo nahi sakta tha,|to kaam aayi|jahaaz ki *crane.',['w_sea_fishnavy','w_sea_fishnavy:b 2'],'drive','CRANE'),
('Crane से उतरा|तीन सौ litre तेल,|पानी और राशन,|इतना कि वो|घर पहुँच सकें।','*Crane se utra|*300 *litre *tel,|*paani aur *raashan,|itna ki wo|*ghar pahunch sakein.',['w_sea_fishnavy@dawn','w_sea_fishnavy@dawn:b 2'],'hope','300 LITRE'),
('देश बंद था,|पर समुद्र में|नौसेना|जाग रही थी।','*Desh *band tha,|par *samudra mein|*nausena|*jaag rahi thi.',['w_sea_flag','w_sea_salute@dawn 1'],'hope','NAUSENA')],'sea',
'''Machhli pakadne gaye the, laute to poora desh lockdown mein tha. 🎣🇮🇳

1 April 2020, Kochi ke paas. INS Nireekshak ne crane se 300 litre tel, paani aur raashan Saint Nicholas ke 10 machhuaron tak pahunchaya.

Sources: PIB (Defence), Business Standard
Aakhri photo: Indian Navy / PIB''','#IndianNavy #INSNireekshak #Lockdown #SSB #NDA','w_sea_fishnavy',('1610412',0,'Asli photo: Saint Nicholas, April 2020, Indian Navy / PIB'))

story('rohtang-gorge','Rohtang ke raaste par gaadi khaai mein','Three Israeli nationals flown from Kullu to Chandigarh, 5 June 2018',[P+'1534416',B+'business-standard.com/amp/article/pti-stories/iaf-rescues-three-israelis-from-himachal-whose-vehicle-had-fallen-down-a-gorge-118060501175_1.html'],'Vehicle fell into a gorge on the way to Rohtang Pass; one of the three died; ALH Mk III of the Himalayan Dragons from Sarsawa; Wing Commander Anil Yadav; embassy official and doctor aboard.',[
('Rohtang का रास्ता,|एक मोड़,|और गाड़ी|सीधा खाई में|जा गिरी।','*Rohtang ka raasta,|ek *mod,|aur *gaadi|seedha *khaai mein|ja *giri.',['w_rock_lostcar@dusty','w_rock_lostcar 2'],'danger','KHAAI'),
('June 2018,|Himachal Pradesh,|गाड़ी में थे|Israel से आए हुए|मुसाफ़िर।','*June *2018,|*Himachal Pradesh,|gaadi mein the|*Israel se aaye hue|*musaafir.',['w_valley_gorge@dusty','w_rock_people 2'],'dark','HIMACHAL'),
('घर से हज़ारों kilometer दूर,|चोट गहरी थी,|और बड़ा अस्पताल|Chandigarh में था।','Ghar se *hazaaron *kilometer door,|*chot *gehri thi,|aur *bada *aspataal|*Chandigarh mein tha.',['w_hills_ward','w_hills_convoy@dusty 2'],'danger','CHOT GEHRI'),
('सड़क से जाते,|तो पहाड़ी मोड़ों पर|घंटों लगते,|और हर झटका|दर्द बढ़ाता।','*Sadak se jaate,|to *pahaadi *modon par|*ghanton lagte,|aur *har *jhatka|*dard badhata.',['w_rock_convoy','w_valley_gorge:b 2'],'danger','GHANTON'),
('तब वायु सेना की|Himalayan Dragons unit को|बुलाया गया,|जो Sarsawa में रहती है।','Tab *vaayu *sena ki|*Himalayan *Dragons *unit ko|bulaya gaya,|jo *Sarsawa mein rehti hai.',['w_plain_scramble','w_plain_brief@dawn 2'],'drive','HIMALAYAN DRAGONS'),
('Wing Commander|Anil Yadav का helicopter|पहले Kullu उतरा,|साथ में doctor,|और embassy के एक अफ़सर।','*Wing *Commander|*Anil *Yadav ka helicopter|pehle *Kullu utra,|saath mein *doctor,|aur *embassy ke ek *afsar.',['w_rock_heliland@dawn','w_rock_cockpit 2'],'drive','KULLU'),
('तीनों को|Chandigarh पहुँचाया गया,|पर उनमें से एक|की जान|नहीं बच सकी।','*Teenon ko|*Chandigarh *pahunchaya gaya,|par unme se *ek|ki *jaan|*nahi bach saki.',['w_rock_choppers@dawn:b','w_plain_hospital 2'],'sad'),
('वो हमारे देश के नहीं थे,|पर उस दिन|हमारे मेहमान थे।','Wo hamare *desh ke *nahi the,|par us din|hamare *mehmaan the.',['w_rock_flag@dawn','w_plain_salute@dawn 1'],'hope','MEHMAAN')],'rock',
'''Rohtang ke raaste par gaadi khaai mein giri. Andar Israel se aaye musaafir the. 🚁🏔️

June 2018. Vaayu Sena ki Himalayan Dragons unit ne teenon ko Kullu se Chandigarh pahunchaya. Ek ki jaan nahi bach saki.

Sources: PIB (Defence), Business Standard
Aakhri photo: Indian Air Force / PIB''','#IndianAirForce #Rohtang #Himachal #SSB #NDA','w_rock_lostcar',('1534416',0,'Asli photo: Kullu, June 2018, Indian Air Force / PIB'))

story('bhadarwah-bus','8800 feet par bus haadsa, 2 chhote helicopter','Casualty evacuation from the Bhadarwah sector, Jammu, 13 June 2018',[P+'1535466',B+'www.punekarnews.in/?p=24083',B+'aviation-defence-universe.com/iaf-evacuates-casualties-from-jammu'],'8,800 ft; Chetak took a woman of 23 with a broken pelvis and a man of 32 with a spine injury to Jammu; a third patient had convulsions and went to Udhampur in a Cheetah.',[
('आठ हज़ार आठ सौ feet,|एक bus का हादसा,|और एक लड़की|जिसकी कई हड्डियाँ|टूट चुकी थीं।','*8800 *feet,|ek *bus ka *haadsa,|aur ek *ladki|jiski *kai *haddiyan|*toot chuki thin.',['w_hills_street@dawn:b','w_rock_carhelp@dusty 2'],'danger','8800 FEET'),
('तेरह June 2018,|Jammu का Bhadarwah,|ऊँचे पहाड़,|और पतली|घुमावदार सड़कें।','*13 *June *2018,|Jammu ka *Bhadarwah,|*oonche pahaad,|aur *patli|*ghumaavdaar sadkein.',['w_hills_convoy@dawn','w_valley_gorge@dawn 2'],'dark','BHADARWAH'),
('एक और आदमी था,|रीढ़ की हड्डी में चोट,|उसे ज़रा सा भी|हिलाना|ख़तरनाक था।','Ek *aur aadmi tha,|*reedh ki haddi mein *chot,|use *zara sa bhi|*hilana|*khatarnaak tha.',['w_hills_ward','w_hills_people@dusty 2'],'danger','REEDH KI HADDI'),
('तो वायु सेना ने|अपना छोटा सा|Chetak helicopter|भेजा।','To *vaayu *sena ne|apna *chhota sa|*Chetak helicopter|*bheja.',['w_hills_choppers','w_hills_cockpit 2'],'drive','CHETAK'),
('Wing Commander Vishal Mehta|उस ऊँचाई पर उतरे,|दोनों को लिटाया,|और Jammu की तरफ़|उड़ गए।','*Wing *Commander *Vishal *Mehta|us *oonchai par utre,|dono ko *litaya,|aur *Jammu ki taraf|*ud gaye.',['w_hills_heliland','w_hills_heliland:b 2'],'drive','JAMMU'),
('फिर तीसरे मरीज़ की|हालत अचानक बिगड़ी,|उसे दौरे|पड़ने लगे।','Phir *teesre mareez ki|haalat *achanak *bigdi,|use *daure|*padne lage.',['w_hills_hospital@dusty','w_hills_ward 1'],'danger','HAALAT BIGDI'),
('एक और helicopter,|एक Cheetah,|उसे लेकर|सबसे पास|Udhampur पहुँचा।','Ek *aur helicopter,|ek *Cheetah,|use lekar|*sabse *paas|*Udhampur pahuncha.',['w_rock_choppers:b','w_hills_hospital 2'],'hope','CHEETAH'),
('छोटे से helicopter,|और उनमें|बहुत बड़ी|हिम्मत।','*Chhote se helicopter,|aur unme|*bahut *badi|*himmat.',['w_hills_flag@dawn','w_hills_salute 1'],'hope','HIMMAT')],'hills',
'''8800 feet par bus haadsa, aur sabse paas ka bada aspataal bahut door. 🚁⛰️

13 June 2018, Bhadarwah. Vaayu Sena ke Chetak aur Cheetah helicopter teen mareezon ko Jammu aur Udhampur le gaye.

Sources: PIB (Defence), Punekar News, Aviation & Defence Universe
Aakhri photo: Indian Air Force / PIB''','#IndianAirForce #Chetak #Jammu #SSB #NDA','w_hills_heliland',('1535466',0,'Asli photo: Bhadarwah, June 2018, Indian Air Force / PIB'))

story('sangli-flood','4 rajya doobe, 3000 jawan utre','Army flood rescue in Maharashtra, Karnataka, Kerala and Tamil Nadu, August 2019',[P+'1581477',P+'1581762',B+'reliefweb.int/report/india/india-floods-maharashtra-and-karnataka-media-imd-echo-daily-flash-08-august-2019'],'7 August: almost 1,000 soldiers, about 500 rescued. 10 August: more than 3,000 soldiers in 17 districts of four states, about 10,000 rescued, more than 17,500 evacuated; 13 engineer teams flown from Rajasthan.',[
('चार राज्य|एक साथ डूब रहे थे,|और गाँव के गाँव|सिर्फ़ छतों से|दिख रहे थे।','*4 *rajya|ek saath *doob rahe the,|aur *gaon ke gaon|sirf *chhaton se|dikh rahe the.',['w_flood_flood@rain','w_flood_stranded@rain 2'],'danger','4 RAJYA'),
('August 2019,|Maharashtra के|Sangli और Kolhapur,|जहाँ नदियाँ|शहर में घुस आईं।','*August *2019,|Maharashtra ke|*Sangli aur *Kolhapur,|jahan *nadiyan|*sheher mein ghus aayin.',['w_flood_street@rain','w_flood_flood@dusty 2'],'dark','SANGLI'),
('कई दिन से बारिश,|बाँधों से|छूटता हुआ पानी,|और सैकड़ों लोग|फँसे हुए।','*Kai *din se baarish,|*baandhon se|chhoot-ta hua *paani,|aur *saikdon log|*phanse hue.',['w_flood_gorge@rain','w_flood_stranded@dusty:b 2'],'danger','BAANDH'),
('थल सेना ने|पहले एक हज़ार जवान भेजे,|फिर तीन दिन में|वो तीन हज़ार|हो गए।','*Thal *sena ne|pehle *1000 *jawan bheje,|phir *3 *din mein|wo *3000|ho gaye.',['w_plain_brief@rain','w_plain_convoy@rain 2'],'drive','3000 JAWAN'),
('Engineer teams को|Rajasthan से|विमान में|उड़ाकर लाया गया।','*Engineer *teams ko|*Rajasthan se|*vimaan mein|*uda kar laaya gaya.',['w_plain_landj','w_plain_landj:b 2'],'drive','RAJASTHAN SE'),
('गली गली boat चली,|किसी को खिड़की से उतारा,|किसी को|गोद में|उठाकर लाए।','*Gali *gali boat chali,|kisi ko *khidki se utaara,|kisi ko|*god mein|utha kar laaye.',['w_flood_boat@rain','w_flood_boat@rain:b 2'],'drive','GALI GALI'),
('दस August तक|दस हज़ार लोग|बचाए जा चुके थे,|और सत्रह हज़ार से ज़्यादा|सुरक्षित जगह पहुँचे।','*10 *August tak|*10000 *log|*bachaye ja chuke the,|aur *17000 se zyada|*surakshit jagah pahunche.',['w_flood_airlift@dawn','w_hills_langar 2'],'hope','10000 LOG'),
('पानी ने घर छीने,|पर जवानों ने|ज़िंदगियाँ|लौटा दीं।','*Paani ne *ghar chheene,|par *jawanon ne|*zindagiyan|*lauta din.',['w_flood_checkup@dawn','w_plain_salute 1'],'hope','ZINDAGIYAN')],'flood',
'''4 rajya ek saath doobe, aur 3000 jawan paani mein utar gaye. 🌧️🇮🇳

August 2019, Maharashtra, Karnataka, Kerala aur Tamil Nadu. Thal Sena ne kareeb 10,000 logon ko bachaya.

Sources: PIB (Defence), ReliefWeb
Aakhri photo: Indian Army / PIB''','#IndianArmy #Sangli #Kolhapur #SSB #NDA','w_flood_boat',('1581762',0,'Asli photo: Flood rescue, August 2019, Indian Army / PIB'))

story('jamnagar-boats','Sheher ki sadkon par Navy ki boat','Naval teams in Jamnagar and Rajkot, 13 September 2021',[P+'1754723',B+'zeenews.india.com/india/gujarat-floods-iaf-navy-ndrf-called-in-for-rescue-operations-in-rajkot-jamnagar-2393834.html'],'Teams of INS Valsura in Jamnagar and divers of INS Sardar Patel sent to Rajkot, Gemini boats, life vests, first aid kits; many people moved including old people and women; food packets.',[
('ये समुद्र नहीं है,|ये एक शहर की सड़क है,|और इस पर|नौसेना की boat|चल रही है।','Ye *samudra *nahi hai,|ye ek *sheher ki *sadak hai,|aur is par|*nausena ki *boat|chal rahi hai.',['w_flood_boat','w_flood_boat:b 3'],'danger','SHEHER KI SADAK'),
('तेरह September 2021,|Gujarat के|Jamnagar और Rajkot,|जहाँ इतनी बारिश हुई|कि सब डूब गया।','*13 *September *2021,|Gujarat ke|*Jamnagar aur *Rajkot,|jahan *itni *baarish hui|ki *sab doob gaya.',['w_flood_street@rain:b','w_flood_flood@rain 3'],'dark','JAMNAGAR'),
('लोग घरों में बंद थे,|बुज़ुर्ग सीढ़ियाँ|नहीं उतर सकते थे,|और पानी|चढ़ रहा था।','Log *gharon mein *band the,|*buzurg *seedhiyan|nahi utar sakte the,|aur *paani|*chadh raha tha.',['w_flood_stranded@rain','w_flood_stranded 2'],'danger','PAANI CHADH RAHA'),
('Jamnagar में ही है|INS Valsura,|नौसेना का|training केंद्र।','*Jamnagar mein hi hai|*INS *Valsura,|*nausena ka|*training kendra.',['w_plain_flag','w_plain_brief 2'],'dark','INS VALSURA'),
('वहाँ से जवान|Gemini boat लेकर निकले,|life jacket,|दवाई,|और खाने के packet।','Wahan se *jawan|*Gemini *boat lekar nikle,|*life *jacket,|*dawai,|aur khaane ke *packet.',['w_plain_convoy@rain:b','w_flood_boat@dusty 2'],'drive','GEMINI BOAT'),
('उसी शाम|INS Sardar Patel से|गोताख़ोरों की एक team|Rajkot के लिए|निकल पड़ी।','Usi *shaam|*INS *Sardar *Patel se|*gotakhoron ki ek *team|*Rajkot ke liye|nikal padi.',['w_plain_scramble@blue','w_flood_choppers 2'],'drive','GOTAKHOR'),
('घर घर जाकर|बुज़ुर्गों और औरतों को|boat में बिठाया,|और सूखी ज़मीन तक|पहुँचाया।','*Ghar *ghar jaakar|*buzurgon aur *auraton ko|*boat mein bithaya,|aur *sookhi zameen tak|*pahunchaya.',['w_flood_checkup','w_flood_boat@dawn:b 2'],'hope','GHAR GHAR'),
('समुद्र के सिपाही,|उस दिन|शहर के काम आए।','*Samudra ke *sipaahi,|us din|*sheher ke *kaam aaye.',['w_flood_airlift@dawn','w_plain_salute@dawn 1'],'hope','SAMUDRA KE SIPAAHI')],'flood',
'''Ye samudra nahi, Jamnagar ki sadak hai, aur is par Navy ki boat chal rahi hai. 🚤🇮🇳

13 September 2021, Gujarat. INS Valsura aur INS Sardar Patel ki teams ne baadh mein phanse logon ko nikala.

Sources: PIB (Defence), Zee News
Aakhri photo: Indian Navy / PIB''','#IndianNavy #Jamnagar #Rajkot #SSB #NDA','w_flood_boat',('1754723',0,'Asli photo: Gujarat, September 2021, Indian Navy / PIB'))

story('vijayawada-drop','Chhat par baithe log, aur upar se khaana','Navy helicopters over flooded Vijayawada, September 2024',[P+'2051252',P+'2051821',B+'theprint.in/india/airdropping-of-food-water-begins-in-flood-hit-vijayawada/2250456'],'Two ALH, two Chetak and a Dornier; 22 rescued and more than 1,000 kg food dropped by 3 September; 1,820 kg food and 22 kg medicines by 4 September; ten relief teams; Ajit Singh Nagar.',[
('नीचे चारों तरफ़ पानी,|ऊपर एक helicopter,|और छत पर|खाने का packet|गिर रहा था।','Neeche *charon taraf *paani,|upar ek *helicopter,|aur *chhat par|*khaane ka *packet|gir raha tha.',['w_flood_supply','w_flood_supply:b 2'],'danger','CHHAT PAR'),
('September 2024,|Andhra Pradesh का Vijayawada,|कई दिन की बारिश|और पूरे मोहल्ले|पानी के अंदर।','*September *2024,|Andhra Pradesh ka *Vijayawada,|*kai *din ki baarish|aur *poore *mohalle|paani ke andar.',['w_flood_flood@dusty','w_flood_street 2'],'dark','VIJAYAWADA'),
('घर में न बिजली थी,|न पीने का पानी,|और बाहर|सड़क पर|नदी बह रही थी।','Ghar mein na *bijli thi,|na *peene ka *paani,|aur *bahar|*sadak par|*nadi beh rahi thi.',['w_flood_gorge@dusty','w_flood_stranded@dusty 2'],'danger','NA BIJLI'),
('राज्य ने मदद माँगी,|और Visakhapatnam से|नौसेना के|चार helicopter|उड़ पड़े।','Rajya ne *madad maangi,|aur *Visakhapatnam se|*nausena ke|*4 *helicopter|ud pade.',['w_plain_scramble@rain','w_flood_choppers@rain 2'],'drive','4 HELICOPTER'),
('जहाँ boat जा सकती थी,|वहाँ boat गई,|और जहाँ नहीं,|वहाँ रस्सी से|लोग उठाए गए।','Jahan *boat ja sakti thi,|wahan *boat gayi,|aur jahan *nahi,|wahan *rassi se|log *uthaye gaye.',['w_flood_boat','w_flood_winch 2'],'drive','RASSI SE'),
('Pilot छत के ऊपर|helicopter रोकते,|और नीचे|खाना गिराते,|बार बार।','*Pilot *chhat ke upar|helicopter *rokte,|aur neeche|*khaana girate,|*baar *baar.',['w_flood_cockpit','w_flood_supply@dawn 2'],'drive','BAAR BAAR'),
('दो दिन में|अठारह सौ kilo खाना,|और बाईस kilo दवाई|आसमान से पहुँची।','*2 *din mein|*1800 *kilo *khaana,|aur *22 *kilo *dawai|*aasmaan se pahunchi.',['w_flood_choppers@dawn','w_flood_checkup@dusty 2'],'hope','1800 KILO'),
('जब सब रास्ते|बंद हो गए,|तो रास्ता|ऊपर से बना।','Jab *sab *raaste|*band ho gaye,|to raasta|*upar se bana.',['w_flood_airlift','w_plain_salute@dawn 1'],'hope','UPAR SE RAASTA')],'flood',
'''Chaaron taraf paani, aur chhat par upar se khaana gir raha tha. 🚁📦

September 2024, Vijayawada. Navy ke helicopter 1800 kilo se zyada khaana aur 22 kilo dawai pahuncha chuke the.

Sources: PIB (Defence), ThePrint
Aakhri photo: Indian Navy / PIB''','#IndianNavy #Vijayawada #AndhraPradesh #SSB #NDA','w_flood_supply',('2051252',0,'Asli photo: Vijayawada, September 2024, Indian Navy / PIB'))

story('shirur-tanker','Gas se bhara tanker nadi mein beh gaya','LPG tanker in the Gangavali river after the Shirur landslide, July 2024',[P+'2038379',B+'udayavani.com/english-news/ankola-lpg-tanker-swept-by-landslide-safely-emptied-residents-heave-a-sigh-of-relief'],'Landslide on 16 July 2024, National Highway 66 closed; twelve divers and six hydrographers from Karwar with NDRF; tanker hauled ashore by 17 July and drained; search for a missing truck with sonar from 19 July.',[
('पहाड़ गिरा,|और gas से भरा|एक पूरा tanker|नदी में|बह गया।','*Pahaad *gira,|aur *gas se bhara|ek poora *tanker|*nadi mein|*beh gaya.',['w_valley_tankriver@rain:c','w_valley_gorge@rain:c 3'],'danger','GAS TANKER'),
('सोलह July 2024,|Karnataka का Shirur,|कई दिन की बारिश के बाद|पहाड़ का एक हिस्सा|highway पर आ गिरा।','*16 *July *2024,|Karnataka ka *Shirur,|kai din ki *baarish ke baad|*pahaad ka ek hissa|*highway par aa *gira.',['w_hills_march@rain','w_hills_people@rain 2'],'dark','SHIRUR'),
('सड़क बंद,|कई लोग लापता,|और नदी में|वो tanker,|जो फट सकता था।','*Sadak *band,|kai log *laapata,|aur *nadi mein|wo *tanker,|jo *phat sakta tha.',['w_hills_convoy@rain','w_valley_tankriver@dusty:b 3'],'danger','LAAPATA'),
('पास के गाँव वालों की|साँस अटकी हुई थी,|क्योंकि gas निकली|तो बहुत कुछ|जल सकता था।','Paas ke *gaon waalon ki|*saans atki hui thi,|kyunki *gas nikli|to *bahut *kuchh|*jal sakta tha.',['w_hills_village@rain','w_hills_village@dusty:b 2'],'danger','SAANS ATKI'),
('Karwar से|नौसेना के|बारह गोताख़ोर पहुँचे,|रबर की boat लेकर।','*Karwar se|*nausena ke|*12 *gotakhor pahunche,|*rubber ki *boat lekar.',['w_hills_brief@rain:b','w_flood_boat@rain:b 2'],'drive','12 GOTAKHOR'),
('नदी का बहाव तेज़ था,|पर NDRF के साथ मिलकर|उन्होंने tanker को|रस्सों से बाँधा|और खींचना शुरू किया।','Nadi ka *bahaav *tez tha,|par *NDRF ke saath milkar|unhone *tanker ko|*rasson se bandha|aur *kheenchna shuru kiya.',['w_valley_tankriver@rain','w_hills_pull@rain 3'],'drive','KHEENCHO'),
('सत्रह July तक|tanker किनारे पर था,|फिर धीरे धीरे|सारी gas|निकाल दी गई।','*17 *July tak|tanker *kinaare par tha,|phir *dheere *dheere|*saari *gas|nikaal di gayi.',['w_valley_tankriver:b','w_hills_people 2'],'hope','KINAARE PAR'),
('और बाक़ी लापता लोगों की|तलाश|उसके बाद भी|चलती रही।','Aur baaki *laapata logon ki|*talaash|uske *baad bhi|*chalti rahi.',['w_valley_gorge@dawn:b','w_hills_flag@dawn 1'],'sad')],'hills',
'''Pahaad gira, aur gas se bhara tanker nadi mein beh gaya. ⛰️🚨

July 2024, Shirur, Karnataka. Nausena ke gotakhor aur NDRF ne ek din mein tanker ko kinaare laaya, aur gas nikaal kar khatra taala. Is haadse mein kai logon ki jaan gayi.

Sources: PIB (Defence), Udayavani
Aakhri photo: Indian Navy / PIB''','#IndianNavy #NDRF #Karnataka #SSB #NDA','w_valley_tankriver',('2038379',0,'Asli photo: Shirur, July 2024, Indian Navy / PIB'))

story('elim-captain','Beech samudra mein captain hi beemaar','Captain of the tanker MT Elim, off Goa, 6 June 2021',[P+'1724978',B+'business-standard.com/amp/article/current-affairs/icg-airlifts-s-korean-in-need-of-medical-attention-from-oil-tanker-off-goa-121060600620_1.html'],'Call at 0430 hrs; 50-year-old South Korean captain; 109 nautical miles south west of Goa; C-158 sailed at 0530; Chetak with an aircrew diver; hospital in Vasco, condition stable.',[
('जो captain|पूरे जहाज़ को|सँभालता है,|बीच समुद्र में|उसी की हालत बिगड़ गई।','Jo *captain|poore *jahaaz ko|*sambhaalta hai,|*beech *samudra mein|*usi ki haalat *bigad gayi.',['w_sea_cargo@rain:c','w_sea_cargo@rain 2'],'danger','CAPTAIN'),
('छह June 2021,|सुबह के साढ़े चार बजे,|Goa से|दो सौ kilometer दूर,|tanker का नाम Elim।','*6 *June *2021,|subah ke *saadhe *4 baje,|*Goa se|*200 *kilometer door,|tanker ka naam *Elim.',['w_sea_cargo@blue','w_sea_control 2'],'dark','4:30 AM'),
('Captain South Korea के थे,|उम्र पचास साल,|और जहाज़ पर|इलाज का|कोई रास्ता नहीं।','Captain *South *Korea ke the,|umar *50 *saal,|aur jahaaz par|*ilaaj ka|*koi raasta *nahi.',['w_sea_cargo@dusty:c','w_sea_lookout@dusty:b 2'],'danger','50 SAAL'),
('Mumbai से जवाब गया,|जहाज़ को|Goa की तरफ़ मोड़ो,|हम आ रहे हैं।','*Mumbai se jawab gaya,|jahaaz ko|*Goa ki taraf *modo,|*hum *aa rahe hain.',['w_sea_control:b','w_sea_cargo@dawn:b 2'],'drive','GOA KI TARAF'),
('एक घंटे के अंदर|Coast Guard का जहाज़|निकल चुका था,|और उसके बाद|एक Chetak helicopter।','*Ek *ghante ke andar|*Coast *Guard ka jahaaz|*nikal chuka tha,|aur uske baad|ek *Chetak helicopter.',['w_sea_ship@blue','w_plain_scramble@dusty 2'],'drive','CHETAK'),
('Monsoon की हवा|helicopter को धकेल रही थी,|पर pilot ने उसे|जहाज़ के ऊपर|टिकाए रखा।','*Monsoon ki hawa|helicopter ko *dhakel rahi thi,|par *pilot ne use|jahaaz ke *upar|*tikaye rakha.',['w_sea_cockpit@rain','w_sea_shipwinch@rain 2'],'danger','MONSOON'),
('एक गोताख़ोर नीचे उतरा,|captain को ऊपर लाया,|और कुछ ही देर में|वो Goa के अस्पताल में थे।','Ek *gotakhor neeche utra,|*captain ko *upar laaya,|aur *kuchh hi der mein|wo *Goa ke *aspataal mein the.',['w_sea_shipwinch@rain:b','w_plain_hospital 2'],'hope','GOA ASPATAAL'),
('देश कोई भी हो,|समुद्र में|मुसीबत आए,|तो भारत|पहुँचता है।','*Desh *koi bhi ho,|*samudra mein|*museebat aaye,|to *Bharat|*pahunchta hai.',['w_sea_flag@dawn:b','w_sea_salute@dawn 1'],'hope','BHARAT')],'sea',
'''Jahaaz ka captain hi beemaar pad gaya, zameen se 200 kilometer door. 🚁🌊

6 June 2021, Goa. Coast Guard ke Chetak helicopter ne monsoon ki tez hawa mein South Korea ke captain ko nikala.

Sources: PIB (Defence), Business Standard
Aakhri photo: Indian Coast Guard / PIB''','#IndianCoastGuard #Goa #Chetak #SSB #NDA','w_sea_shipwinch',('1724978',0,'Asli photo: Goa, June 2021, Indian Coast Guard / PIB'))

story('huawei-sailor','China ka naavik, aur Bharat ki boat','Medical evacuation from the tanker Hua Wei 8 off Mumbai, 14 October 2023',[P+'1967751',B+'timesofoman.com/article/137244'],'49-year-old Chinese crew member with a stroke and paralysis of one side; ship on the way from New Mangalore to Bin Qasim, 122 nautical miles from Mumbai; C-439 took him off at 0830 hrs in very low visibility.',[
('एक Chinese नाविक,|आधा शरीर सुन्न,|और सामने जो देश था,|वो था|भारत।','Ek *Chinese *naavik,|*aadha *shareer *sunn,|aur saamne jo desh tha,|wo tha|*Bharat.',['w_sea_cargo@dusty:b','w_sea_cargo@blue:c 2'],'danger','CHINESE NAAVIK'),
('तेरह October 2023 की रात,|tanker Hua Wei|Mangalore से|Pakistan|जा रहा था।','*13 *October *2023 ki raat,|tanker *Hua *Wei|*Mangalore se|*Pakistan|ja raha tha.',['w_sea_cargo@night','w_sea_cargo@night:b 2'],'dark','13 OCTOBER'),
('उनचास साल के|एक नाविक को|stroke आया,|और उसके शरीर का|एक हिस्सा काम छोड़ गया।','*49 *saal ke|ek *naavik ko|*stroke aaya,|aur uske shareer ka|*ek *hissa kaam *chhod gaya.',['w_sea_lookout@night:b','w_sea_wreck@night 3'],'danger','STROKE'),
('जहाज़ ने|Mumbai में|मदद माँगी,|वहाँ से वो|सवा दो सौ kilometer दूर था।','Jahaaz ne|*Mumbai mein|*madad maangi,|wahan se wo|*225 *kilometer door tha.',['w_sea_control','w_sea_control:b 2'],'dark','225 KM'),
('Stroke में|हर minute क़ीमती है,|और उस सुबह|इतना कोहरा था|कि कुछ दिखता नहीं था।','*Stroke mein|*har *minute keemti hai,|aur us *subah|itna *kohra tha|ki *kuchh dikhta *nahi tha.',['w_sea_lookout@storm','w_sea_lookout@storm:b 2'],'danger','KOHRA'),
('फिर भी|Coast Guard का जहाज़|सी चार सौ उनतालीस|निकला,|और उस tanker तक पहुँचा।','Phir bhi|*Coast *Guard ka jahaaz|*C *439|*nikla,|aur us *tanker tak pahuncha.',['w_sea_ship@dusty','w_sea_boarders@dusty:b 3'],'drive','C 439'),
('सुबह साढ़े आठ बजे|मरीज़ को उतारा गया,|और Mumbai के|बंदरगाह पर|पहुँचा दिया गया।','Subah *saadhe *8 baje|*mareez ko utaara gaya,|aur *Mumbai ke|*bandargaah par|*pahuncha diya gaya.',['w_sea_rescued@dawn','w_plain_hospital@dawn 2'],'hope','8:30 AM'),
('बीमार का|कोई देश नहीं होता,|बस एक|ज़िंदगी होती है।','*Beemaar ka|*koi *desh *nahi hota,|bas ek|*zindagi hoti hai.',['w_sea_flag@dusty','w_sea_salute@dawn 1'],'hope','EK ZINDAGI')],'sea',
'''China ka naavik, stroke, aur sabse paas tha Bharat. 🌫️🇮🇳

14 October 2023, Mumbai. Ghane kohre mein Coast Guard ke jahaaz C-439 ne 49 saal ke naavik ko tanker se nikala.

Sources: PIB (Defence), Times of Oman
Aakhri photo: Indian Coast Guard / PIB''','#IndianCoastGuard #Mumbai #Rescue #SSB #NDA','w_sea_cargo',('1967751',3,'Asli photo: Mumbai, October 2023, Indian Coast Guard / PIB'))

story('sengalamman','21 saal ka ladka, 183 km door, jala hua','Fishing boat Sengalamman off Kakinada, 6 to 7 August 2024',[P+'2042741',B+'www.thestatesman.com/india/indian-coast-guard-rescues-21-year-old-fisherman-1503329287.html'],'21-year-old with second-degree burns on the left side; 183 km off Kakinada; ICGS Samudra Paheredar at midnight, ship doctor treated him; moved to C-430; Government Hospital Kakinada.',[
('इक्कीस साल का लड़का,|शरीर का एक हिस्सा|जल चुका था,|और doctor|एक सौ तिरासी kilometer दूर।','*21 *saal ka *ladka,|shareer ka *ek *hissa|*jal chuka tha,|aur *doctor|*183 *kilometer door.',['w_sea_fishboat@blue','w_sea_fishboat@blue:c 2'],'danger','183 KM'),
('छह August 2024,|Andhra Pradesh के|Kakinada का समुद्र,|boat का नाम|Sengalamman।','*6 *August *2024,|Andhra Pradesh ke|*Kakinada ka samudra,|boat ka naam|*Sengalamman.',['w_sea_fishboat@dawn:c','w_sea_fishboat@dusty:b 2'],'dark','KAKINADA'),
('जलने का दर्द,|खारा पानी,|और boat पर|दवाई के नाम पर|लगभग कुछ नहीं।','*Jalne ka *dard,|*khaara paani,|aur boat par|*dawai ke naam par|lagbhag *kuchh *nahi.',['w_sea_overboard@dusty:b','w_sea_wreck@dusty 1'],'danger','DARD'),
('ख़बर Chennai पहुँची,|और वहाँ से|Coast Guard के जहाज़|Samudra Paheredar को|मोड़ा गया।','Khabar *Chennai pahunchi,|aur wahan se|*Coast *Guard ke jahaaz|*Samudra *Paheredar ko|*moda gaya.',['w_sea_control','w_sea_ship@blue:b 2'],'drive','SAMUDRA PAHEREDAR'),
('रात के बारह बजे,|अँधेरे समुद्र में,|जहाज़ ने|उस छोटी सी boat को|ढूँढ लिया।','Raat ke *12 *baje,|*andhere samudra mein,|jahaaz ne|us *chhoti si *boat ko|*dhoondh liya.',['w_sea_lookout@night','w_sea_ship@night 2'],'drive','RAAT 12 BAJE'),
('जहाज़ पर doctor था,|उसने वहीं|इलाज शुरू किया,|किनारे तक|इंतज़ार नहीं किया।','Jahaaz par *doctor tha,|usne *wahin|*ilaaj *shuru kiya,|kinaare tak|*intezaar *nahi kiya.',['w_sea_fishaid@night','w_sea_rescued@night:b 2'],'hope','DOCTOR'),
('फिर एक तेज़ boat|उसे लेकर|Kakinada की तरफ़ दौड़ी,|सीधा|सरकारी अस्पताल।','Phir ek *tez *boat|use lekar|*Kakinada ki taraf *daudi,|seedha|*sarkaari *aspataal.',['w_sea_zodiac@night','w_plain_hospital@night 2'],'hope','ASPATAAL'),
('घर से कोई|कितना भी दूर हो,|कोई न कोई|पहरे पर होता है।','Ghar se koi|*kitna bhi *door ho,|*koi na *koi|*pehre par hota hai.',['w_sea_flag@dawn','w_sea_ship@dawn 1'],'hope','PEHRE PAR')],'sea',
'''21 saal ka machhuara, jala hua, aur kinaara 183 kilometer door. 🔥🌊

7 August 2024, Kakinada. Coast Guard ke Samudra Paheredar ne aadhi raat ko use dhoondha, aur jahaaz ke doctor ne wahin ilaaj shuru kiya.

Sources: PIB (Defence), The Statesman
Aakhri photo: Indian Coast Guard / PIB''','#IndianCoastGuard #Kakinada #Rescue #SSB #NDA','w_sea_fishaid',('2042741',0,'Asli photo: Sengalamman, August 2024, Indian Coast Guard / PIB'))

story('yagi-relief','Ek raat mein jahaaz bhara, aur nikal pada','Operation Sadbhav after typhoon Yagi, 15 September 2024',[P+'2055263',B+'theprint.in/india/india-launches-op-sadbhav-to-help-typhoon-hit-myanmar-laos-and-vietnam-sends-aid/2268941',B+'business-standard.com/india-news/operation-sadbhav-india-sends-aid-to-typhoon-hit-myanmar-vietnam-laos-124091600550_1.html'],'Naval ships loaded overnight at Visakhapatnam with drinking water, rations and medicines for Yangon; INS Satpura with 10 tonnes for Myanmar; Air Force plane with 35 tonnes for Vietnam and 10 tonnes for Laos.',[
('तूफ़ान आया|तीन देशों में,|और एक ही रात में|भारत का जहाज़|भरकर तैयार था।','*Toofaan aaya|*3 *deshon mein,|aur *ek hi *raat mein|*Bharat ka *jahaaz|bhar kar *taiyaar tha.',['w_flood_flood@rain:b','w_flood_flood@rain:c 2'],'danger','3 DESH'),
('September 2024,|typhoon Yagi|Myanmar, Laos|और Vietnam से|टकराया।','*September *2024,|*typhoon *Yagi|*Myanmar, *Laos|aur *Vietnam se|*takraya.',['w_flood_street@rain','w_flood_gorge@rain:b 2'],'dark','TYPHOON YAGI'),
('नदियाँ शहरों में घुसीं,|लाखों लोग घिरे,|और सबसे पहले|जो ख़त्म हुआ,|वो था साफ़ पानी।','Nadiyan *shehron mein ghusin,|*laakhon log *ghire,|aur sabse pehle|jo *khatam hua,|wo tha *saaf *paani.',['w_flood_stranded','w_flood_street@dusty:b 2'],'danger','SAAF PAANI'),
('भारत ने|operation शुरू किया,|नाम रखा|Sadbhav।','*Bharat ne|*operation shuru kiya,|naam rakha|*Sadbhav.',['w_plain_brief@night','w_plain_flag@dawn 2'],'drive','SADBHAV'),
('Visakhapatnam में|पूरी रात काम चला,|पानी, राशन, दवाई,|सब जहाज़ पर|चढ़ाया गया।','*Visakhapatnam mein|*poori *raat kaam chala,|*paani, *raashan, *dawai,|sab *jahaaz par|*chadhaya gaya.',['w_plain_convoy@night','w_sea_ferry@night 2'],'drive','POORI RAAT'),
('दस ton सामान लेकर|INS Satpura|Myanmar के लिए|रवाना हुआ।','*10 *ton *samaan lekar|*INS *Satpura|*Myanmar ke liye|*ravaana hua.',['w_sea_ship@dawn:c','w_sea_ship@dawn 2'],'drive','INS SATPURA'),
('और वायु सेना का|बड़ा विमान|Vietnam उड़ा,|पैंतीस ton मदद|लेकर।','Aur *vaayu *sena ka|*bada *vimaan|*Vietnam uda,|*35 *ton *madad|lekar.',['w_plain_board@dawn','w_sea_flightj@dawn 2'],'hope','35 TON'),
('पड़ोस में मुसीबत हो,|तो अच्छा पड़ोसी|सुबह का|इंतज़ार नहीं करता।','*Pados mein *museebat ho,|to *achha *padosi|*subah ka|*intezaar *nahi karta.',['w_sea_flag@dawn','w_sea_salute@dawn 1'],'hope','ACHHA PADOSI')],'flood',
'''Toofaan 3 deshon mein aaya, aur ek hi raat mein Bharat ka jahaaz bhar gaya. 🌀🇮🇳

September 2024, Operation Sadbhav. INS Satpura Myanmar ke liye 10 ton, aur Vaayu Sena Vietnam ke liye 35 ton madad lekar nikli.

Sources: PIB (Defence), ThePrint, Business Standard
Aakhri photo: Indian Navy / PIB''','#OperationSadbhav #IndianNavy #INSSatpura #SSB #NDA','w_flood_flood',('2055263',0,'Asli photo: Visakhapatnam, September 2024, Indian Navy / PIB'))

story('st-francis','Raat, 130 km door, aur sir par gehri chot','Fishing boat St Francis off Veraval, Gujarat, 1 May 2024',[P+'2019433',B+'bharatshakti.in/indian-coast-guards-swift-action-saves-injured-fisherman-off-gujarat-coast/'],'Fisherman fell in rough sea and hurt his head, about 130 km west of Veraval; C-153 was on patrol, turned and took him off at night to a hospital in Veraval.',[
('एक तेज़ लहर,|एक ज़ोर का झटका,|और वो मछुआरा|सिर के बल|गिर पड़ा।','Ek *tez *lehar,|ek zor ka *jhatka,|aur wo *machhuara|*sir ke bal|*gir pada.',['w_sea_fishboat@rain:c','w_sea_fishboat@night:c 2'],'danger','SIR KI CHOT'),
('एक May 2024 की रात,|Gujarat के Veraval से|एक सौ तीस kilometer|अंदर समुद्र में।','*1 *May *2024 ki raat,|Gujarat ke *Veraval se|*130 *kilometer|*andar samudra mein.',['w_sea_lookout@night:b','w_sea_fishboat@blue:b 2'],'dark','VERAVAL'),
('चोट गहरी थी,|बाहर घना अँधेरा,|और boat से|किनारे जाने में|पूरी रात लग जाती।','Chot *gehri thi,|bahar *ghana *andhera,|aur *boat se|kinaare jaane mein|*poori *raat lag jaati.',['w_sea_wreck@night','w_sea_overboard@night 1'],'danger','POORI RAAT'),
('Radio पर पुकार गई,|और Veraval में|Coast Guard ने|उसे सुन लिया।','*Radio par *pukaar gayi,|aur *Veraval mein|*Coast *Guard ne|use *sun liya.',['w_sea_control:b','w_sea_control 2'],'drive','PUKAAR'),
('उसी वक़्त|जहाज़ सी एक सौ तिरपन|गश्त पर था,|उसने फ़ौरन|अपना रास्ता बदला।','*Usi *waqt|jahaaz *C *153|*gasht par tha,|usne *fauran|apna *raasta *badla.',['w_sea_ship@night','w_sea_ship@night:c 2'],'drive','C 153'),
('अँधेरा, ऊँची लहरें,|और दो नावें|जिन्हें एक दूसरे के|बिल्कुल पास|आना था।','*Andhera, *oonchi *lehrein,|aur *2 *naavein|jinhe *ek *doosre ke|*bilkul *paas|aana tha.',['w_sea_zodiac@night:b','w_sea_fishaid@night:b 2'],'danger','BILKUL PAAS'),
('फिर भी|उसे सँभालकर उतारा,|और Veraval के|अस्पताल तक|पहुँचा दिया।','*Phir *bhi|use *sambhaal kar utaara,|aur *Veraval ke|*aspataal tak|*pahuncha diya.',['w_sea_rescued@night','w_plain_hospital@night 2'],'hope','ASPATAAL'),
('Coast Guard कहता है,|वयम् रक्षामः,|यानी|हम रक्षा करते हैं।','*Coast *Guard kehta hai,|*Vayam *Rakshamah,|yaani|*hum *raksha karte hain.',['w_sea_flag@dawn:b','w_sea_salute@dawn 1'],'hope','VAYAM RAKSHAMAH')],'sea',
'''Ek lehar, ek jhatka, aur machhuara sir ke bal gir pada. Kinaara 130 km door tha. 🌑🌊

1 May 2024, Veraval, Gujarat. Coast Guard ke C-153 ne raat mein raasta badla aur use aspataal pahunchaya.

Sources: PIB (Defence), BharatShakti
Aakhri photo: Indian Coast Guard / PIB''','#IndianCoastGuard #Veraval #Gujarat #SSB #NDA','w_sea_fishaid',('2019433',2,'Asli photo: Veraval, May 2024, Indian Coast Guard / PIB'))
