"""ninth batch, same short form as make_batch1.py; facts from official PIB releases plus a second report, real PIB photo at the end"""
import make_batch1 as m
B='https://';P=B+'pib.gov.in/PressReleasePage.aspx?PRID=';story=m.story
m.ASK.update({
 'zojila-open':('तो इस रास्ते को|खुला कैसे रखा गया?','To is *raaste ko|*khula *kaise rakha gaya?',['w_snow_convoy@storm','w_snow_plough 2']),
 'daporijo-bridge':('तो lockdown में|ये पुल कैसे बना?','To *lockdown mein|ye *pul *kaise bana?',['w_valley_gorge@dawn:b','w_valley_bridge@dawn 2']),
 'jauljibi-bridge':('तो बीस गाँव|फिर से कैसे जुड़े?','To *20 *gaon|phir se *kaise jude?',['w_hills_village@rain','w_valley_gorge@rain 2']),
 'chiplun-mi17':('तो उस ख़राब मौसम में|मदद कैसे पहुँची?','To us *kharaab mausam mein|madad *kaise pahunchi?',['w_flood_street@rain','w_flood_choppers@rain:b 2']),
 'eluru-godavari':('तो इन गाँवों तक|खाना कैसे पहुँचा?','To in *gaon tak|*khaana *kaise pahuncha?',['w_flood_flood@dawn','w_flood_airlift 2']),
 'daman-170':('तो इतने लोगों को|कैसे निकाला गया?','To itne *logon ko|*kaise nikala gaya?',['w_flood_street@night','w_flood_boat@night 2']),
 'xpress-pearl':('तो इस आग से|कौन लड़ा?','To is *aag se|*kaun lada?',['w_sea_fireship@night','w_sea_spray@dawn 2']),
 'elsa-3':('तो डूबते जहाज़ से|सब लोग कैसे बचे?','To *doobte jahaaz se|*sab log *kaise bache?',['w_sea_lookout@dusty:b','w_sea_ship@rain 2']),
 'talwar-nayan':('तो बीच समुद्र में|जहाज़ ठीक किसने किया?','To beech *samudra mein|jahaaz *theek *kisne kiya?',['w_sea_drift@dusty:c','w_sea_engine:b 2']),
 'omari-19':('तो इन लोगों को|किसने छुड़ाया?','To in logon ko|*kisne *chhudaya?',['w_sea_skiff@dusty:c','w_sea_ship@dawn:b 2']),
 'biparjoy-rig':('तो पचास लोग|वहाँ से कैसे निकले?','To *50 log|wahan se *kaise nikle?',['w_sea_lookout@rain','w_sea_ship@storm 2']),
 'zeal-tanker':('तो उस तूफ़ानी मौसम में|उसे कैसे निकाला?','To us *toofaani mausam mein|use *kaise nikala?',['w_sea_cargo@rain','w_plain_scramble@dusty 2']),
 'aashni-11':('तो डूबती boat को|किसने बचाया?','To *doobti boat ko|*kisne bachaya?',['w_sea_fishboat@night:c','w_sea_ship@night:b 2'])})
story('zojila-open','31 December ke baad pehli baar khula Zojila','Zojila Pass, 11,649 ft, January 2022',[P+'1787454',B+'www.tribuneindia.com/news/j-k/bro-creates-a-record-keeps-strategically-vital-zoji-la-open-for-traffic-in-early-january-358150'],'Kept open past 31 December for the first time; about 178 vehicles crossed in the first three days of 2022; temperature down to minus 20; Projects Beacon and Vijayak of BRO.',[
('Minus बीस degree,|चारों तरफ़ बर्फ़,|और एक रास्ता|जो इतिहास में पहली बार|January में भी खुला रहा।','*Minus *20 *degree,|charon taraf *baraf,|aur ek raasta|jo itihaas mein *pehli *baar|*January mein bhi khula raha.',['w_snow_snowcars@storm','w_snow_plough:c 2'],'danger','MINUS 20'),
('ये है Zojila,|ग्यारह हज़ार feet से ऊपर,|जो Kashmir को|Ladakh से जोड़ता है।','Ye hai *Zojila,|*11000 *feet se upar,|jo *Kashmir ko|*Ladakh se jodta hai.',['w_snow_choppers:b','w_snow_convoy:b 2'],'dark','ZOJILA'),
('हर साल सर्दियों में|यहाँ इतनी बर्फ़ गिरती है|कि रास्ता|बंद करना पड़ता है।','Har saal *sardiyon mein|yahan *itni *baraf girti hai|ki raasta|*band karna padta hai.',['w_snow_street@storm','w_snow_snowcars:c 2'],'still'),
('और रास्ता बंद,|मतलब Ladakh के लोगों का|और वहाँ तैनात जवानों का|सामान भी बंद।','Aur raasta band,|matlab *Ladakh ke logon ka|aur wahan tainaat *jawanon ka|*samaan bhi *band.',['w_snow_village','w_snow_post@storm 2'],'danger','SAMAAN BAND'),
('इस बार Border Roads की|teams ने|हर दिन,|दिन रात,|बर्फ़ हटाई।','Is baar *Border *Roads ki|*teams ne|*har *din,|*din *raat,|*baraf hatayi.',['w_snow_brief@day','w_snow_plough:b 2','w_snow_plough@night 3'],'drive','DIN RAAT'),
('सड़क पर पाला जमता था,|गाड़ियाँ फिसल सकती थीं,|तो बर्फ़ हटाने के बाद भी|सड़क की|रोज़ मरम्मत हुई।','Sadak par *paala jamta tha,|gaadiyan *phisal sakti thin,|to baraf hataane ke baad bhi|sadak ki|*roz *marammat hui.',['w_snow_convoy@dawn','w_snow_digout@day 2'],'drive'),
('नतीजा,|January 2022 के|पहले तीन दिन में|एक सौ अठहत्तर गाड़ियाँ|Zojila पार कर गईं।','*Nateeja,|*January *2022 ke|pehle *3 *din mein|*178 *gaadiyan|Zojila *paar kar gayin.',['w_snow_snowcars','w_snow_snowcars:b 3'],'hope','178 GAADIYAN'),
('जो रास्ता बंद होना था,|उसे इन लोगों ने|खुला रखा।','Jo raasta *band hona tha,|use in logon ne|*khula rakha.',['w_snow_march@dawn','w_snow_salute@dawn 1'],'hope','KHULA RAKHA')],'snow',
'''Minus 20 degree, aur Zojila pehli baar January mein khula. ❄️🇮🇳

January 2022. Border Roads Organisation ne din raat baraf hata kar Kashmir aur Ladakh ka raasta khula rakha. Pehle 3 din mein 178 gaadiyan paar huin.

Sources: PIB (Defence), The Tribune
Aakhri photo: Border Roads Organisation / PIB''','#BRO #Zojila #Ladakh #SSB #NDA','w_snow_plough',('1787454',0,'Asli photo: Zojila Pass, January 2022, BRO / PIB'))
story('daporijo-bridge','Poora desh band tha, aur 27 din mein bana pul','Daporijo bridge over the Subansiri, Arunachal Pradesh, March to April 2020',[P+'1616451',B+'www.businessinsider.in/india/news/bro-constructs-strategic-bridge-over-subansiri-river-in-arunachal-during-coronavirus-lockdown/amp_articleshow/75255490.cms'],'Work 17 March to 14 April 2020 by 23 BRTF, 27 days; old bridge had cracks; class 24 to class 40 tons; road towards the LAC. A bus accident on the old bridge in 1992 is mentioned without numbers.',[
('पूरा देश lockdown में|घर के अंदर था,|और उसी वक़्त|एक टीम|उफनती नदी पर पुल बना रही थी।','*Poora *desh *lockdown mein|ghar ke *andar tha,|aur usi waqt|ek *team|ufanti nadi par *pul bana rahi thi.',['w_valley_bridge','w_valley_bridge:c 3'],'danger','LOCKDOWN 2020'),
('March 2020,|Arunachal Pradesh का Daporijo,|जहाँ Subansiri नदी पर|एक पुराना पुल था।','*March *2020,|Arunachal Pradesh ka *Daporijo,|jahan *Subansiri nadi par|ek *puraana *pul tha.',['w_valley_gorge:c','w_valley_cross@dawn 2'],'dark','DAPORIJO'),
('उसमें दरारें|आ चुकी थीं,|और China सरहद की तरफ़ का|सारा राशन|इसी पुल से जाता था।','Usme *daraarein|aa chuki thin,|aur *China sarhad ki taraf ka|saara *raashan|*isi pul se jaata tha.',['w_valley_gorge','w_jungle_convoy 2'],'danger','DARAAREIN'),
('ये डर नया नहीं था,|1992 में|इसी जगह|एक bus|पुल से गिर चुकी थी।','Ye darr *naya *nahi tha,|*1992 mein|isi jagah|ek *bus|pul se *gir chuki thi.',['w_valley_gorge@rain:b','w_valley_gorge@night 1'],'sad','1992'),
('तो सत्रह March को|Border Roads की टीम ने|काम शुरू किया,|और एक हफ़्ते बाद|पूरा देश बंद हो गया।','To *17 *March ko|*Border *Roads ki team ne|kaam shuru kiya,|aur ek *hafte baad|poora desh *band ho gaya.',['w_jungle_brief','w_hills_street 3'],'dark','17 MARCH'),
('पर काम बंद नहीं हुआ,|corona के सारे नियम मानकर|जवान लोहे के टुकड़े|जोड़ते गए।','Par kaam *band *nahi hua,|*corona ke saare *niyam maan kar|jawan *lohe ke tukde|*jodte gaye.',['w_valley_bridge@dawn:c','w_plain_repair 2'],'drive'),
('सिर्फ़ सत्ताईस दिन में|नया पुल तैयार,|जो पहले|चौबीस ton उठाता था,|और अब चालीस ton।','Sirf *27 *din mein|*naya pul *taiyaar,|jo pehle|*24 *ton uthata tha,|aur ab *40 *ton.',['w_valley_bridge:b','w_valley_cross 2'],'hope','27 DIN'),
('देश रुका था,|पर सरहद का रास्ता|नहीं रुका।','Desh *ruka tha,|par *sarhad ka *raasta|*nahi ruka.',['w_hills_convoy@dawn','w_hills_salute@dawn 1'],'hope')],'hills',
'''Poora desh lockdown mein tha, aur Border Roads ki team pul bana rahi thi. 🌉🇮🇳

April 2020, Daporijo, Arunachal Pradesh. Subansiri nadi par sirf 27 din mein naya pul, jo 40 ton uthata hai.

Sources: PIB (Defence), Business Insider India
Aakhri photo: Border Roads Organisation / PIB''','#BRO #ArunachalPradesh #Bridge #SSB #NDA','w_valley_bridge',('1616451',0,'Asli photo: Daporijo bridge, April 2020, BRO / PIB'))
story('jauljibi-bridge','Pul beh gaya, 20 gaon kat gaye','Bailey bridge in the Jauljibi sector, Pithoragarh, July to August 2020',[P+'1646382',B+'www.deccanherald.com/india/bro-constructs-180-ft-long-bailey-bridge-in-uttarakhand-874298.html'],'A 50 m concrete bridge washed out on 27 July 2020 after a cloudburst; 180 ft bailey bridge ready on 16 August, less than three weeks; about 15,000 people in 20 villages; 66 km road Jauljibi to Munsiyari.',[
('एक दिन बादल फटा,|concrete का पूरा पुल|बह गया,|और बीस गाँव|दुनिया से कट गए।','Ek din *baadal *phata,|*concrete ka poora *pul|*beh gaya,|aur *20 *gaon|duniya se *kat gaye.',['w_valley_gorge@rain:c','w_valley_gorge@rain:b 1','w_hills_people@rain 3'],'danger','PUL BEH GAYA'),
('सत्ताईस July 2020,|Uttarakhand का Pithoragarh,|जहाँ पहाड़ों से|पानी और मिट्टी|एक साथ उतर आई।','*27 *July *2020,|Uttarakhand ka *Pithoragarh,|jahan *pahaadon se|*paani aur *mitti|ek saath utar aayi.',['w_valley_gorge@dusty','w_hills_convoy@rain:b 2'],'dark','PITHORAGARH'),
('पंद्रह हज़ार लोग|फँसे हुए थे,|न दवाई आ सकती थी,|न राशन।','*15000 *log|phanse hue the,|na *dawai aa sakti thi,|na *raashan.',['w_hills_village@dusty','w_hills_ward 2'],'danger','15000 LOG'),
('Border Roads को|नया पुल बनाना था,|पर पुल का सामान|वहाँ तक पहुँचाना ही|सबसे मुश्किल था।','*Border *Roads ko|*naya pul banana tha,|par pul ka *samaan|wahan tak *pahunchana hi|*sabse *mushkil tha.',['w_hills_brief@rain','w_hills_convoy@rain 2'],'dark','SABSE MUSHKIL'),
('रास्ते में|बार बार पहाड़ गिर रहे थे,|और बारिश थी|कि रुक ही नहीं रही थी।','Raaste mein|*baar *baar *pahaad gir rahe the,|aur *baarish thi|ki *ruk hi nahi rahi thi.',['w_hills_march@rain','w_valley_gorge@dusty:b 2'],'danger'),
('फिर भी|एक एक हिस्सा जोड़कर|एक सौ अस्सी feet लंबा|लोहे का पुल|खड़ा कर दिया गया।','Phir bhi|*ek *ek *hissa jod kar|*180 *feet lamba|*lohe ka pul|*khada kar diya gaya.',['w_valley_bridge@rain','w_valley_bridge@rain:c 2'],'drive','180 FEET'),
('तीन हफ़्ते से भी|कम वक़्त में|रास्ता खुला,|और बीसों गाँव|फिर से जुड़ गए।','*3 *hafte se bhi|*kam waqt mein|raasta *khula,|aur *beeson gaon|phir se *jud gaye.',['w_valley_cross','w_hills_langar 2'],'hope','3 HAFTE'),
('पहाड़ ने रास्ता तोड़ा,|और जवानों ने|फिर जोड़ दिया।','*Pahaad ne raasta *toda,|aur *jawanon ne|phir *jod diya.',['w_hills_people@dawn','w_hills_salute 1'],'hope')],'hills',
'''Baadal phata, pul beh gaya, aur 20 gaon kat gaye. 🌧️🇮🇳

July 2020, Pithoragarh, Uttarakhand. Border Roads Organisation ne baarish aur landslides ke beech 3 hafte se kam mein 180 feet ka pul bana diya.

Sources: PIB (Defence), Deccan Herald
Aakhri photo: Border Roads Organisation / PIB''','#BRO #Uttarakhand #Pithoragarh #SSB #NDA','w_valley_gorge',('1646382',0,'Asli photo: Jauljibi bridge, August 2020, BRO / PIB'))
story('chiplun-mi17','Mausam ne roka, par helicopter phir uda','Flood relief at Chiplun and Ratnagiri, 22 to 25 July 2021',[P+'1738143',P+'1738743',B+'www.aljazeera.com/news/2021/7/30/maharashtra-deadly-floods-chiplun-konkan-region'],'Message about 1:30 PM on 22 July; Mi-17 from Mumbai 3:40 PM, Ratnagiri 5 PM, weather stopped further flying; next day 11:35 AM, two people rescued; NDRF team of 10 with about one ton of load; Army teams in Chiplun; Coast Guard total 215 in three states by 25 July.',[
('पूरा शहर|पानी के नीचे,|लोग छतों पर,|और मौसम इतना ख़राब|कि helicopter भी रुक गए।','Poora *shehar|*paani ke *neeche,|log *chhaton par,|aur mausam itna *kharaab|ki *helicopter bhi *ruk gaye.',['w_flood_flood','w_flood_stranded 2','w_flood_choppers@rain 3'],'danger','SHEHAR DOOBA'),
('बाईस July 2021,|Maharashtra का Chiplun,|जहाँ तेज़ बारिश ने|सब कुछ डुबो दिया।','*22 *July *2021,|Maharashtra ka *Chiplun,|jahan *tez baarish ne|*sab *kuchh dubo diya.',['w_flood_gorge','w_flood_street 2'],'dark','CHIPLUN'),
('दोपहर डेढ़ बजे|Air Force को message मिला,|और मौसम थोड़ा खुलते ही|Mumbai से Mi-17 उड़ा।','Dopahar *1:30 baje|*Air *Force ko message mila,|aur mausam *thoda *khulte hi|*Mumbai se *Mi-17 uda.',['w_plain_brief','w_plain_scramble 2'],'drive','MI-17'),
('वो Ratnagiri पहुँचा,|पर शाम को|मौसम फिर बिगड़ गया,|और उड़ान रोकनी पड़ी।','Wo *Ratnagiri pahuncha,|par *shaam ko|mausam phir *bigad gaya,|aur *udaan *rokni padi.',['w_flood_cockpit@rain','w_plain_heliland@rain 2'],'danger','UDAAN RUKI'),
('अगले दिन|helicopter फिर उड़ा,|ऊपर से इलाक़ा देखा,|और फँसे हुए|लोगों को खींच लिया।','Agle din|helicopter *phir *uda,|upar se ilaaqa *dekha,|aur phanse hue|logon ko *kheench liya.',['w_flood_airlift@dawn','w_flood_winch 3'],'drive','PHIR UDA'),
('साथ में NDRF की टीम|और एक ton सामान भी|हवा के रास्ते|वहाँ पहुँचाया गया।','Saath mein *NDRF ki team|aur *1 *ton samaan bhi|*hawa ke raaste|wahan pahunchaya gaya.',['w_flood_supply','w_flood_boat 2'],'drive','NDRF'),
('नीचे Army की टीमें,|पानी में Navy|और Coast Guard की नावें,|सब एक साथ|लगे रहे।','Neeche *Army ki teamein,|paani mein *Navy|aur *Coast *Guard ki naavein,|*sab *ek *saath|lage rahe.',['w_flood_boat:b','w_flood_checkup 3'],'hope','SAB EK SAATH'),
('मौसम ने रोका,|पर वो|फिर लौटकर आए।','*Mausam ne *roka,|par wo|*phir *laut kar aaye.',['w_flood_rescued'],'hope')],'flood',
'''Shehar paani ke neeche, aur mausam ne helicopter bhi rok diye. Agle din wo phir ude. 🚁🇮🇳

July 2021, Chiplun, Maharashtra. Air Force, Army, Navy, Coast Guard aur NDRF ne milkar logon ko nikala.

Sources: PIB (Defence), Al Jazeera
Aakhri photo: Indian Air Force / PIB''','#IndianAirForce #Chiplun #NDRF #SSB #AFCAT','w_flood_flood',('1738143',1,'Asli photo: Ratnagiri, July 2021, Indian Air Force / PIB'))
story('eluru-godavari','Asmaan se aaya khaana','Godavari flood relief, Eluru district, 14 July 2022',[P+'1841565',B+'www.outlookindia.com/national/godavari-flood-navy-performs-rescue-relief-operations-in-marooned-villages-in-andhra-pradesh-s-eluru-news-209286'],'Two UH-3H helicopters from INS Dega, operating from Rajahmundry; Koida (7 habitations) and Katkur (9 habitations); more than 2,000 kg food, medicine, milk, bread.',[
('सोलह बस्तियाँ,|चारों तरफ़ Godavari का पानी,|और खाना|पहुँचने का कोई रास्ता नहीं।','*16 *bastiyan,|charon taraf *Godavari ka *paani,|aur *khaana|pahunchne ka koi raasta nahi.',['w_flood_gorge:b','w_flood_stranded:c 2'],'danger','16 BASTIYAN'),
('July 2022,|Andhra Pradesh का Eluru,|जहाँ Godavari इतनी बढ़ी|कि सड़कें|ग़ायब हो गईं।','*July *2022,|Andhra Pradesh ka *Eluru,|jahan *Godavari itni badhi|ki *sadkein|*gaayab ho gayin.',['w_flood_flood@dawn:b','w_flood_street 3'],'dark','GODAVARI'),
('Koida और Katkur गाँव|के लोग|न बाहर जा सकते थे,|न कोई|अंदर आ सकता था।','*Koida aur *Katkur gaon|ke log|na *bahar ja sakte the,|na koi|*andar aa sakta tha.',['w_flood_checkup','w_flood_stranded:b 2'],'danger'),
('प्रशासन ने|Navy से मदद माँगी,|और Visakhapatnam से|दो बड़े helicopter|उड़ चले।','Prashasan ne|*Navy se madad maangi,|aur *Visakhapatnam se|*2 *bade *helicopter|ud chale.',['w_plain_scramble@dawn','w_plain_choppers@dawn 2'],'drive','2 HELICOPTER'),
('उनमें खाना भरा था,|दूध, bread,|दवाइयाँ,|और ज़रूरत|का सामान।','Unme *khaana bhara tha,|*doodh, *bread,|*dawaiyan,|aur *zaroorat|ka samaan.',['w_plain_heliland','w_flood_cockpit 2'],'still','DOODH AUR BREAD'),
('गाँव में|पहुँचना मुश्किल था,|तो packet|ऊपर से ही|नीचे गिराए गए।','Gaon mein|*pahunchna *mushkil tha,|to *packet|*upar se hi|*neeche giraye gaye.',['w_flood_choppers','w_flood_supply:b 2'],'drive','UPAR SE'),
('एक ही दिन में|दो हज़ार kilo से ज़्यादा|राहत का सामान|लोगों तक|पहुँच गया।','*Ek *hi *din mein|*2000 *kilo se zyada|*raahat ka samaan|logon tak|*pahunch gaya.',['w_flood_supply','w_flood_airlift:b 3'],'hope','2000 KILO'),
('बाढ़ ने|रास्ते बंद किए थे,|आसमान नहीं।','*Baadh ne|*raaste band kiye the,|*aasmaan nahi.',['w_flood_choppers@dawn'],'hope')],'flood',
'''Raaste band the, to khaana aasmaan se aaya. 🚁🍞🇮🇳

14 July 2022, Eluru, Andhra Pradesh. Navy ke 2 helicopter ne Godavari ki baadh mein ghire gaon tak 2,000 kilo se zyada khaana, doodh aur dawaiyan pahunchayi.

Sources: PIB (Defence), Outlook India
Aakhri photo: Indian Navy / PIB''','#IndianNavy #Godavari #AndhraPradesh #SSB #NDA','w_flood_supply',('1841565',0,'Asli photo: Eluru, July 2022, Indian Navy / PIB'))
story('daman-170','2 din, 11 operation, 170 zindagi','Flood rescues in Daman, Silvassa and South Gujarat, 22 to 24 July 2026',[P+'2289282',B+'aninews.in/news/national/general-news/indian-coast-guard-rescues-170-stranded-people-in-flood-rescue-operations20260724233649/'],'170 people in 11 operations; 60 from an industrial area at night; seven from a bus; ten including a nine-month pregnant woman; 33 by two helicopters from Mendar village, Navsari.',[
('रात का अँधेरा,|सड़क पर नदी जैसा पानी,|और बीच में फँसी|एक bus,|जिसमें लोग थे।','*Raat ka *andhera,|sadak par *nadi jaisa paani,|aur beech mein phansi|ek *bus,|jisme *log the.',['w_flood_street@night:b','w_flood_flood@night:b 2'],'danger','PHANSI BUS'),
('July 2026,|Daman, Silvassa|और South Gujarat,|जहाँ बारिश|रुक ही नहीं रही थी।','*July *2026,|*Daman, *Silvassa|aur *South *Gujarat,|jahan *baarish|*ruk hi *nahi rahi thi.',['w_flood_gorge@rain','w_flood_street@rain 2'],'dark','SOUTH GUJARAT'),
('Coast Guard,|जो समुद्र में काम करती है,|इस बार|शहर की सड़कों पर|नावें लेकर उतरी।','*Coast *Guard,|jo *samudra mein kaam karti hai,|is baar|*shehar ki *sadkon par|*naavein lekar utri.',['w_sea_ship@dawn','w_flood_boat@rain 3'],'drive','SADAK PAR NAAV'),
('एक factory इलाक़े में|साठ लोग घिरे थे,|वहाँ का हर रास्ता|डूब चुका था,|तो रात में ही सबको निकाला।','Ek *factory ilaaqe mein|*60 *log ghire the,|wahan ka *har raasta|*doob chuka tha,|to *raat mein hi sabko nikala.',['w_flood_stranded@night','w_flood_boat@night:b 3'],'drive','60 LOG'),
('Bus में फँसे|सात लोग बचाए गए,|और फिर|एक और जगह|से ख़बर आई।','*Bus mein phanse|*7 log bachaye gaye,|aur phir|*ek *aur jagah|se khabar aayi.',['w_flood_boat@night','w_sea_control@night 2'],'dark'),
('वहाँ नौ महीने की|गर्भवती औरत थी,|जिसे वक़्त रहते|doctor तक|पहुँचा दिया गया।','Wahan *9 *mahine ki|*garbhvati aurat thi,|jise *waqt *rehte|*doctor tak|pahuncha diya gaya.',['w_flood_checkup@rain','w_hills_ward 3'],'hope','9 MAHINE'),
('और Navsari के एक गाँव से|दो helicopter ने|तैंतीस लोगों को|एक ही दिन में|उठा लिया।','Aur *Navsari ke ek gaon se|*2 *helicopter ne|*33 *logon ko|*ek hi din mein|*utha liya.',['w_flood_choppers@dawn:b','w_flood_winch@dawn 2'],'drive','33 LOG'),
('कुल एक सौ सत्तर लोग|बचा लिए गए।','Kul *170 *log|*bacha *liye gaye.',['w_flood_rescued@dawn'],'hope','170 ZINDAGI')],'flood',
'''Samudra ki Coast Guard, is baar shehar ki sadkon par. 🌧️🇮🇳

July 2026: Daman, Silvassa aur South Gujarat ki baadh mein Coast Guard ne 11 operation mein 170 logon ko bachaya, jinme 9 mahine ki garbhvati aurat bhi thi.

Sources: PIB (Defence), ANI
Aakhri photo: Indian Coast Guard / PIB''','#IndianCoastGuard #Gujarat #Flood #SSB #NDA','w_flood_boat',('2289282',2,'Asli photo: July 2026, Indian Coast Guard / PIB'))
story('xpress-pearl','1486 container aur tezaab: jalta hua jahaaz','MV X-Press Pearl fire off Colombo, May 2021',[P+'1721975',P+'1722574',B+'www.ft.lk/news/Fire-spreads-onboard-MV-X-Press-Pearl-India-dispatches-Coast-Guard-to-assist/56-718425'],'1,486 containers with nitric acid and other hazardous chemicals; Coast Guard ships Vaibhav (25 May) and Vajra (26 May), later Samudra Prahari; water and foam; the ship leaned and containers fell. The ship was finally lost, so the script says only that the fire was fought and held back from spreading forward.',[
('चौदह सौ छियासी containers,|अंदर तेज़ाब और chemicals,|और पूरे जहाज़ पर|आग।','*1486 *containers,|andar *tezaab aur *chemicals,|aur *poore jahaaz par|*aag.',['w_sea_spray:c','w_sea_fireship:c 2'],'danger','TEZAAB KA JAHAAZ'),
('May 2021,|Sri Lanka के Colombo के पास|खड़ा था|X-Press Pearl,|और उसमें आग भड़क उठी।','*May *2021,|*Sri *Lanka ke *Colombo ke paas|khada tha|*X-Press *Pearl,|aur usme *aag bhadak uthi.',['w_sea_listing@dawn:c','w_sea_fireship@dawn:b 3'],'dark','COLOMBO'),
('गर्मी इतनी थी|कि containers टूटकर|समुद्र में|गिरने लगे,|और जहाज़ झुक गया।','*Garmi itni thi|ki *containers toot kar|*samudra mein|*girne lage,|aur jahaaz *jhuk gaya.',['w_sea_firehose:b','w_sea_listing:b 2'],'danger','JAHAAZ JHUK GAYA'),
('Sri Lanka ने|भारत से मदद माँगी,|और Coast Guard का जहाज़ Vaibhav|उसी दिन|उस तरफ़ मोड़ दिया गया।','*Sri *Lanka ne|*Bharat se madad maangi,|aur Coast Guard ka jahaaz *Vaibhav|*usi *din|us taraf mod diya gaya.',['w_sea_control','w_sea_lookout@dusty:b 2'],'drive','VAIBHAV'),
('अगली सुबह|Vajra भी आ गया,|और दोनों जहाज़ों ने|आग पर|पानी और foam बरसाया।','Agli subah|*Vajra bhi aa gaya,|aur *dono jahaazon ne|aag par|*paani aur *foam barsaya.',['w_sea_ship@dawn','w_sea_spray 2'],'drive','VAJRA'),
('उन्हें बार बार|जलते जहाज़ के पास जाना था,|और ऊपर लटके|containers से|बचना भी था।','Unhe *baar *baar|*jalte jahaaz ke *paas jaana tha,|aur upar *latke|*containers se|*bachna bhi tha.',['w_sea_spray:b','w_sea_listing@dusty 2'],'danger','BAAR BAAR'),
('दिन रात की|इस लड़ाई ने|आग को|जहाज़ के अगले हिस्से तक|फैलने से रोक दिया।','*Din *raat ki|is *ladaai ne|*aag ko|jahaaz ke *agle hisse tak|phailne se *rok diya.',['w_sea_spray@night','w_sea_firehose@night 2'],'hope','AAG ROKI'),
('पड़ोसी के घर|आग लगी थी,|और भारत|मदद के लिए पहुँचा।','*Padosi ke ghar|aag lagi thi,|aur *Bharat|*madad ke liye *pahuncha.',['w_sea_patrol@dawn','w_sea_salute@dawn 2'],'hope','PADOSI')],'sea',
'''1,486 containers, tezaab, aur beech samudra mein aag. 🔥🇮🇳

May 2021, Colombo ke paas. X-Press Pearl jal raha tha, aur Coast Guard ke jahaaz Vaibhav aur Vajra din raat aag se lade.

Sources: PIB (Defence), Daily FT
Aakhri photo: Indian Coast Guard / PIB''','#IndianCoastGuard #XPressPearl #SriLanka #SSB #NDA','w_sea_spray',('1721975',1,'Asli photo: X-Press Pearl, May 2021, Indian Coast Guard / PIB'))
story('elsa-3','26 degree jhuka jahaaz, 24 log','MSC ELSA 3, off Kochi, 24 to 25 May 2025',[P+'2130988',P+'2131073',B+'maritime-executive.com/article/msc-boxship-sinks-off-the-coast-of-india'],'26-degree list about 38 nautical miles from Kochi on 24 May; 21 of 24 crew rescued by the Coast Guard that day; three senior crew stayed; the ship sank about 7:50 AM on 25 May; the three were taken by INS Sujata; 640 containers.',[
('एक विशाल जहाज़|छब्बीस degree झुक गया,|छह सौ चालीस containers,|और अंदर|चौबीस लोग।','Ek *vishaal jahaaz|*26 *degree *jhuk gaya,|*640 *containers,|aur andar|*24 *log.',['w_sea_listing','w_sea_listing:c 2'],'danger','26 DEGREE'),
('चौबीस May 2025,|Kochi से कुछ दूर,|MSC Elsa 3|एक तरफ़|झुकने लगा।','*24 *May *2025,|*Kochi se kuchh door,|*MSC *Elsa *3|*ek *taraf|jhukne laga.',['w_sea_cargo:c','w_sea_listing@dawn 2'],'dark','MSC ELSA 3'),
('इतना झुका जहाज़|कभी भी पलट सकता है,|तो crew ने|मदद माँगी,|और कुछ life raft में उतर गए।','Itna jhuka jahaaz|*kabhi bhi *palat sakta hai,|to *crew ne|*madad maangi,|aur kuchh *life *raft mein utar gaye.',['w_sea_citadel','w_sea_overboard 3'],'danger','PALAT SAKTA HAI'),
('Coast Guard के Dornier ने|ऊपर से|दो life raft ढूँढ निकाले,|और जहाज़ों को|वहाँ भेजा।','*Coast *Guard ke *Dornier ne|*upar se|*2 *life *raft dhoondh nikale,|aur *jahaazon ko|wahan bheja.',['w_sea_patrol','w_sea_cockpit 2'],'drive','DORNIER'),
('रात होने तक|इक्कीस लोग बच चुके थे,|पर तीन बड़े अफ़सर|जहाज़ पर ही रुके,|उसे बचाने के लिए।','*Raat hone tak|*21 *log bach chuke the,|par *3 *bade *afsar|jahaaz par *hi *ruke,|use *bachane ke liye.',['w_sea_pickup@dusty','w_sea_lookout@night 2'],'dark','21 BACHE'),
('सुबह जहाज़|डूबने लगा,|तीनों को|उसे छोड़ना पड़ा,|और नीचे समुद्र था।','*Subah jahaaz|*doobne laga,|*teeno ko|use *chhodna pada,|aur neeche *samudra tha.',['w_sea_listing@dawn:b','w_sea_overboard@dawn:b 2'],'danger','DOOBNE LAGA'),
('पर पास ही|Navy का INS Sujata|मौजूद था,|जिसने तीनों को|उठा लिया।','Par paas hi|Navy ka *INS *Sujata|*maujood tha,|jisne *teeno ko|*utha liya.',['w_sea_ship@dawn:b','w_sea_raid@dawn:b 2'],'drive','INS SUJATA'),
('जहाज़ डूब गया,|पर चौबीस के चौबीस लोग|बच गए।','Jahaaz *doob gaya,|par *24 ke *24 log|*bach gaye.',['w_sea_rescued@dawn','w_sea_salute@dawn 1'],'hope','24 KE 24')],'sea',
'''26 degree jhuka jahaaz, 640 containers aur 24 log. 🚢🇮🇳

24-25 May 2025, Kochi ke paas. MSC Elsa 3 doob gaya, par Coast Guard ne 21 aur Navy ke INS Sujata ne 3 logon ko bacha liya.

Sources: PIB (Defence), The Maritime Executive
Aakhri photo: Indian Coast Guard / PIB''','#IndianCoastGuard #INSSujata #Kochi #SSB #NDA','w_sea_listing',('2130988',0,'Asli photo: MSC Elsa 3, May 2025, Indian Coast Guard / PIB'))
story('talwar-nayan','Warship ke mechanic ne 7 ghante mein jahaaz zinda kiya','MV Nayan, Gulf of Oman, 9 to 11 March 2021',[P+'1704309',B+'raksha-anirveda.com/indian-navys-ins-talwar-resuscitates-stranded-merchant-vessel-mv-nayan-in-gulf-of-oman/'],'Adrift since 9 March; propulsion, power and navigation failed; seven Indian crew; INS Talwar team worked seven hours: both generators, steering pump, sea water pump, compressor, main engine, GPS and navigation lights.',[
('Engine बंद,|बिजली बंद,|GPS बंद,|और बीच समुद्र में|सात भारतीय।','*Engine *band,|*bijli *band,|*GPS *band,|aur beech samudra mein|*7 *bhartiya.',['w_sea_drift','w_sea_citadel 3'],'danger','SAB BAND'),
('March 2021,|Gulf of Oman,|cargo जहाज़ MV Nayan|Oman से|Iraq जा रहा था।','*March *2021,|*Gulf *of *Oman,|cargo jahaaz *MV *Nayan|*Oman se|*Iraq ja raha tha.',['w_sea_cargo@dusty:b','w_sea_drift@dusty 2'],'dark','MV NAYAN'),
('रास्ते में|उसकी machines ने|एक साथ जवाब दे दिया,|और वो दो दिन तक|लहरों पर बहता रहा।','Raaste mein|uski *machines ne|*ek *saath jawaab de diya,|aur wo *2 *din tak|*lehron par behta raha.',['w_sea_drift@dawn:c','w_sea_drift@night:b 3'],'danger','2 DIN'),
('उन्होंने radio पर|मदद माँगी,|और पुकार सुनी|Navy के warship|INS Talwar ने।','Unhone *radio par|*madad maangi,|aur pukaar suni|Navy ke *warship|*INS *Talwar ne.',['w_sea_control@night','w_sea_ship 3'],'drive','INS TALWAR'),
('Talwar ने|पहले ऊपर से जहाज़ को देखा,|फिर boat से|अपने technicians|वहाँ भेजे।','Talwar ne|pehle *upar se jahaaz ko dekha,|phir *boat se|apne *technicians|wahan bheje.',['w_sea_shipheli@dawn','w_sea_raid 2'],'drive','TECHNICIANS'),
('सात घंटे तक|वो engine room में|लगे रहे,|पहले generator,|फिर pump, फिर main engine।','*7 *ghante tak|wo *engine *room mein|lage rahe,|pehle *generator,|phir *pump, phir *main *engine.',['w_sea_engine','w_sea_engine:b 3'],'drive','7 GHANTE'),
('और फिर|engine चल पड़ा,|बत्तियाँ जल उठीं,|GPS भी|काम करने लगा।','Aur phir|*engine *chal pada,|*battiyan jal uthin,|*GPS bhi|kaam karne laga.',['w_sea_drift@blue','w_sea_cargo@night 2'],'hope','ENGINE CHALA'),
('Warship सिर्फ़ लड़ते नहीं,|मुश्किल में|साथ भी देते हैं।','*Warship sirf *ladte nahi,|*mushkil mein|*saath bhi dete hain.',['w_sea_ship@dawn','w_sea_salute@dawn 1'],'hope')],'sea',
'''Sab machine band, aur beech samudra mein 7 bhartiya. 🔧⚓🇮🇳

March 2021, Gulf of Oman. INS Talwar ke technicians ne 7 ghante mein MV Nayan ko phir se chalu kar diya.

Sources: PIB (Defence), Raksha Anirveda
Aakhri photo: Indian Navy / PIB''','#IndianNavy #INSTalwar #GulfOfOman #SSB #NDA','w_sea_engine',('1704309',1,'Asli photo: MV Nayan, March 2021, Indian Navy / PIB'))
story('omari-19','Pakistani aur Irani crew ko chhudaya Navy ne','FV Omari, east coast of Somalia, 31 January to 2 February 2024',[P+'2002101',B+'www.tribuneindia.com/news/india/11-iranian-8-pakistani-nationals-rescued-from-pirates-off-africas-somalian-coast-586697'],'Seven pirates on board; drone (RPA) found the boat; INS Sharda intercepted early on 2 February; 11 Iranian and 8 Pakistani crew released.',[
('सात समुद्री डाकू,|उन्नीस बंधक,|जिनमें आठ|Pakistan के थे,|और उन्हें बचाने आई Indian Navy।','*7 *samudri *daaku,|*19 *bandhak,|jinme *8|*Pakistan ke the,|aur unhe bachane aayi *Indian *Navy.',['w_sea_fishboat@dawn','w_sea_citadel 1','w_sea_ship 4'],'danger','19 BANDHAK'),
('January 2024,|Somalia के पूरब में|समुद्र के बीच,|Iran की fishing boat|Omari।','*January *2024,|*Somalia ke *poorab mein|samudra ke beech,|*Iran ki fishing boat|*Omari.',['w_sea_fishboat@dusty:c','w_sea_fishboat@dusty 3'],'dark','SOMALIA'),
('डाकू boat पर चढ़े,|और पूरी crew को|बंधक बना लिया।','*Daaku boat par *chadhe,|aur *poori *crew ko|*bandhak bana liya.',['w_sea_skiff@dusty:b','w_sea_fishboat@dawn:b 1'],'danger'),
('पर ऊपर|Navy का एक drone|उड़ रहा था,|जिसने इतने बड़े समुद्र में|उस boat को ढूँढ लिया।','Par *upar|Navy ka ek *drone|ud raha tha,|jisne itne *bade samudra mein|us boat ko *dhoondh liya.',['w_sea_flight@dawn','w_sea_control:b 3'],'drive','NAVY KA DRONE'),
('INS Sharda को|उसी तरफ़ मोड़ा गया,|और दो February की सुबह|उसने boat का रास्ता|रोक लिया।','*INS *Sharda ko|usi taraf *moda gaya,|aur *2 *February ki subah|usne boat ka *raasta|*rok liya.',['w_sea_ship@night','w_sea_lookout@dawn 2'],'drive','INS SHARDA'),
('Helicopter ऊपर,|commandos की नावें नीचे,|अब डाकुओं के पास|कोई रास्ता|नहीं बचा था।','*Helicopter *upar,|*commandos ki naavein *neeche,|ab daakuon ke paas|*koi *raasta|*nahi bacha tha.',['w_sea_shipheli@dawn:b','w_sea_raid@dawn 1'],'drive','GHER LIYA'),
('उन्हें|सबको छोड़ना पड़ा,|ग्यारह Irani,|आठ Pakistani,|सब सुरक्षित।','Unhe|*sabko *chhodna pada,|*11 *Irani,|*8 *Pakistani,|*sab *surakshit.',['w_sea_fishnavy@dawn','w_sea_fishnavy@dawn:b 2'],'hope','SAB SURAKSHIT'),
('समुद्र में|Navy passport नहीं देखती,|जान देखती है।','Samudra mein|Navy *passport *nahi dekhti,|*jaan dekhti hai.',['w_sea_salute@dawn'],'hope','JAAN DEKHTI HAI')],'sea',
'''7 daaku, 19 bandhak, aur bachane aayi Indian Navy. ⚓🇮🇳

2 February 2024, Somalia ke paas. INS Sharda ne boat Omari ke 11 Irani aur 8 Pakistani logon ko chhudaya.

Sources: PIB (Defence), The Tribune
Aakhri photo: Indian Navy / PIB''','#IndianNavy #INSSharda #Somalia #SSB #NDA','w_sea_fishnavy',('2002101',2,'Asli photo: FV Omari, February 2024, Indian Navy / PIB'))
story('biparjoy-rig','Cyclone aa raha tha, aur 50 log samudra ke beech khade the','Oil rig Key Singapore, off Okha, Gujarat, 12 to 13 June 2023',[P+'1932015',B+'splash247.com/shelf-drilling-jackup-in-india-evacuated-ahead-of-cyclone/'],'50 crew on a jack-up rig 25 nautical miles west of Okha; request on 12 June; 26 evacuated by that evening, 24 the next day from first light; ICG ship Shoor and helicopter CG 858.',[
('नीचे उफनता समुद्र,|सामने से आता cyclone,|और बीच में|एक oil rig पर|पचास लोग।','Neeche *ufanta *samudra,|saamne se aata *cyclone,|aur beech mein|ek *oil *rig par|*50 *log.',['w_sea_rig@rain','w_sea_rig@dusty:c 2'],'danger','50 LOG'),
('June 2023,|Gujarat के Okha से|समुद्र में दूर,|और cyclone का नाम था|Biparjoy।','*June *2023,|Gujarat ke *Okha se|*samudra mein *door,|aur cyclone ka naam tha|*Biparjoy.',['w_sea_lookout@rain:b','w_sea_cockpit@storm 3'],'dark','BIPARJOY'),
('Oil rig|लोहे के पैरों पर|समुद्र में खड़ा होता है,|वो जहाज़ की तरह|भाग नहीं सकता।','*Oil *rig|*lohe ke *pairon par|samudra mein *khada hota hai,|wo jahaaz ki tarah|*bhaag *nahi sakta.',['w_sea_rig@blue:c','w_sea_ship@rain:b 3'],'still','BHAAG NAHI SAKTA'),
('बारह June को|Coast Guard से कहा गया,|इन सबको|तूफ़ान से पहले|निकाल लो।','*12 *June ko|*Coast *Guard se kaha gaya,|in *sabko|*toofaan se *pehle|*nikaal lo.',['w_sea_control','w_plain_brief@dusty 2'],'dark','TOOFAAN SE PEHLE'),
('जहाज़ Shoor|उस तरफ़ मुड़ा,|और Okha से|एक helicopter ने|उड़ान भरी।','Jahaaz *Shoor|us taraf *muda,|aur *Okha se|ek *helicopter ne|*udaan bhari.',['w_sea_ship@storm','w_plain_scramble@dusty 2'],'drive','SHOOR'),
('तेज़ हवा में|helicopter बार बार|rig पर उतरा,|और शाम तक|छब्बीस लोग निकाल लिए।','*Tez *hawa mein|helicopter *baar *baar|*rig par utra,|aur *shaam tak|*26 *log nikaal liye.',['w_sea_rig@rain:b','w_plain_heliland@dusty 3'],'drive','26 LOG'),
('अगली सुबह|पहली रोशनी के साथ|वो फिर उड़े,|और बाक़ी|चौबीस लोग भी आ गए।','Agli *subah|*pehli *roshni ke saath|wo *phir ude,|aur baaki|*24 *log bhi aa gaye.',['w_plain_choppers@dawn','w_sea_rig@dawn:b 2'],'hope','BAAKI 24'),
('तूफ़ान आने से पहले|rig ख़ाली था,|और पचास लोग|ज़मीन पर।','*Toofaan aane se *pehle|rig *khaali tha,|aur *50 log|*zameen par.',['w_plain_people@dawn','w_plain_salute@dawn 2'],'hope','50 LOG SAFE')],'sea',
'''Cyclone Biparjoy aa raha tha, aur 50 log samudra ke beech oil rig par the. 🌀🚁🇮🇳

12-13 June 2023, Okha, Gujarat. Coast Guard ne 2 din mein sabko nikaal liya.

Sources: PIB (Defence), Splash247
Aakhri photo: Indian Coast Guard / PIB''','#IndianCoastGuard #Biparjoy #Gujarat #SSB #NDA','w_sea_rig',('1932015',0,'Asli photo: Okha, June 2023, Indian Coast Guard / PIB'))
story('zeal-tanker','Tez hawa, baarish, aur neeche hilta hua tanker','Medical evacuation from motor tanker Zeal, off Mangrol, Gujarat, 21 July 2024',[P+'2034778',B+'www.marineinsight.com/indian-coast-guard-rescues-sick-crew-member-from-motor-tanker-amid-severe-weather-off-gujarat-coast/'],'About 20 km off Mangrol; Indian national, very low pulse, numbness in the lower body; ALH from Porbandar; strong wind, heavy rain; rescue basket.',[
('Pulse गिर रही थी,|पैर सुन्न हो चुके थे,|और वो आदमी|समुद्र के बीच|एक tanker पर था।','*Pulse gir rahi thi,|*pair *sunn ho chuke the,|aur wo *aadmi|samudra ke *beech|ek *tanker par tha.',['w_hills_ward','w_sea_cargo@rain:c 3'],'danger','PULSE GIR RAHI THI'),
('इक्कीस July 2024,|Gujarat के Mangrol से|बीस kilometer दूर,|जहाज़ का नाम|Zeal।','*21 *July *2024,|Gujarat ke *Mangrol se|*20 *kilometer door,|jahaaz ka naam|*Zeal.',['w_sea_cargo@dusty','w_sea_cargo@dusty:c 2'],'dark','TANKER ZEAL'),
('Boat से|किनारे लाने में|बहुत वक़्त लगता,|और उस भारतीय के पास|वक़्त ही नहीं था।','*Boat se|*kinaare laane mein|*bahut *waqt lagta,|aur us *bhartiya ke paas|*waqt hi *nahi tha.',['w_sea_drift@rain','w_sea_citadel 3'],'danger','WAQT NAHI THA'),
('Porbandar में|Coast Guard का helicopter|फ़ौरन तैयार हुआ,|पर बाहर|तेज़ हवा और बारिश थी।','*Porbandar mein|*Coast *Guard ka helicopter|*fauran taiyaar hua,|par bahar|*tez *hawa aur *baarish thi.',['w_sea_control:b','w_plain_scramble@rain 1'],'drive','PORBANDAR'),
('वो फिर भी उड़े,|और बादलों के बीच से|होते हुए|जहाज़ के|ठीक ऊपर पहुँचे।','Wo *phir *bhi ude,|aur *baadalon ke beech se|hote hue|jahaaz ke|*theek *upar pahunche.',['w_sea_cockpit@rain','w_sea_shipwinch@rain:b 3'],'drive'),
('नीचे जहाज़ हिल रहा था,|ऊपर helicopter,|और बीच में|एक rescue basket|नीचे उतारी गई।','Neeche jahaaz *hil raha tha,|upar *helicopter,|aur *beech mein|ek *rescue *basket|neeche utaari gayi.',['w_sea_shipwinch@rain'],'danger','RESCUE BASKET'),
('मरीज़ को उसमें|बिठाया गया,|ऊपर खींचा,|और helicopter|सीधा Porbandar लौटा।','*Mareez ko usme|*bithaya gaya,|*upar kheencha,|aur helicopter|*seedha *Porbandar lauta.',['w_plain_choppers@rain','w_plain_heliland@rain:b 3'],'drive'),
('वहाँ doctor के पास|उसे पहुँचाया गया,|और एक ज़िंदगी|को मौक़ा मिल गया।','Wahan *doctor ke paas|use *pahunchaya gaya,|aur ek *zindagi|ko *mauka mil gaya.',['w_plain_hospital','w_hills_ward:b 2'],'hope','EK ZINDAGI')],'sea',
'''Pulse gir rahi thi, aur wo beech samudra mein ek tanker par tha. 🚁🇮🇳

21 July 2024, Mangrol, Gujarat. Coast Guard ka helicopter tez hawa aur baarish mein uda aur rescue basket se use upar kheencha.

Sources: PIB (Defence), Marine Insight
Aakhri photo: Indian Coast Guard / PIB''','#IndianCoastGuard #Porbandar #Rescue #SSB #NDA','w_sea_shipwinch',('2034778',2,'Asli photo: Porbandar, July 2024, Indian Coast Guard / PIB'))
story('aashni-11','Boat mein chhed, aur andar 11 log','Fishing boat Aashni, 80 nautical miles off Kochi, 16 to 17 July 2024',[P+'2033895',B+'www.thestatesman.com/india/indian-coast-guard-rescues-stranded-indian-fishing-boat-with-11-people-onboard-off-kerala-coast-1503321699.html'],'Hull ruptured near the keel, flooding, no propulsion; found by a Dornier on the night of 16 July; ICG ships Saksham and Abhinav and a helicopter; technical team pumped the water out; all 11 and the boat saved.',[
('Boat के नीचे|छेद हो चुका था,|पानी अंदर आ रहा था,|और ऊपर थे|ग्यारह लोग।','Boat ke *neeche|*chhed ho chuka tha,|*paani *andar aa raha tha,|aur upar the|*11 *log.',['w_sea_fishboat@rain:b','w_sea_fishboat@rain 2'],'danger','BOAT MEIN CHHED'),
('July 2024,|Kochi से बहुत दूर,|boat का नाम|Aashni,|और engine भी बंद।','*July *2024,|*Kochi se *bahut *door,|boat ka naam|*Aashni,|aur *engine bhi band.',['w_sea_fishboat@blue:c','w_sea_fishboat@blue 2'],'dark','AASHNI'),
('बारिश तेज़ थी,|लहरें ऊँची थीं,|और हर minute|ख़तरा और|बढ़ रहा था।','*Baarish tez thi,|*lehrein oonchi thin,|aur *har *minute|khatra *aur|*badh raha tha.',['w_sea_lookout@rain','w_sea_fishboat@rain:c 2'],'danger','HAR MINUTE'),
('रात में|Coast Guard का Dornier|गश्त पर था,|और उसी ने|उन्हें ढूँढ निकाला।','*Raat mein|*Coast *Guard ka *Dornier|*gasht par tha,|aur *usi ne|unhe *dhoondh nikala.',['w_sea_flight@night','w_sea_cockpit@night 1'],'drive','DORNIER'),
('जहाज़ Saksham|फ़ौरन मोड़ा गया,|फिर दूसरा जहाज़|Abhinav,|और एक helicopter भी।','Jahaaz *Saksham|*fauran moda gaya,|phir *doosra jahaaz|*Abhinav,|aur ek *helicopter bhi.',['w_sea_ship@night','w_sea_lookout@rain:b 2','w_sea_shipheli@rain 4'],'drive','SAKSHAM'),
('Technical team|डूबती boat पर चढ़ी,|pump लगाए,|और अंदर भरा पानी|बाहर निकालने लगी।','*Technical *team|*doobti boat par *chadhi,|*pump lagaye,|aur andar bhara *paani|*bahar nikaalne lagi.',['w_sea_fishaid@rain','w_sea_engine 2'],'drive','PUMP LAGAYE'),
('पानी निकला,|boat सँभल गई,|और ग्यारह के ग्यारह लोग|सुरक्षित|निकाल लिए गए।','*Paani nikla,|boat *sambhal gayi,|aur *11 ke *11 log|*surakshit|nikaal liye gaye.',['w_sea_fishaid@dawn','w_sea_fishaid@dawn:b 2'],'hope','11 KE 11'),
('लोग भी बचे,|और उनकी रोज़ी,|वो boat भी।','*Log bhi bache,|aur unki *rozi,|wo *boat bhi.',['w_sea_rescued@dawn'],'hope','BOAT BHI BACHI')],'sea',
'''Boat mein chhed, engine band, aur andar 11 log. 🌊🇮🇳

July 2024, Kochi ke paas. Coast Guard ke Dornier ne raat mein boat dhoondhi, aur team ne paani nikaal kar 11 log aur boat dono ko bacha liya.

Sources: PIB (Defence), The Statesman
Aakhri photo: Indian Coast Guard / PIB''','#IndianCoastGuard #Kochi #Rescue #SSB #NDA','w_sea_fishaid',('2033895',0,'Asli photo: Aashni, July 2024, Indian Coast Guard / PIB'))
