"""sixth batch, same short form as make_batch1.py; facts from official PIB releases plus a second report, real PIB photo at the end"""
import make_batch1 as m
B='https://';P=B+'pib.gov.in/PressReleasePage.aspx?PRID=';story=m.story
m.ASK.update({
 'yemen-adrift':('तो महीने भर बाद|उन्हें किसने बचाया?','To *mahine bhar baad|unhe *kisne bachaya?',['w_sea_fishboat@dusty:b','w_sea_patrol 2']),
 'tarini-two':('तो दो officers ने|ये सफ़र कैसे पूरा किया?','To *do officers ne|ye *safar *kaise poora kiya?',['w_sea_tarini:b','w_sea_tarini@storm 2']),
 'tarkash-dhow':('तो इतने बड़े समुद्र में|वो boat कैसे पकड़ी गई?','To itne *bade samudra mein|wo boat *kaise pakdi gayi?',['w_sea_patrol','w_sea_ship 2']),
 'rajratan-86':('तो वो boat|बचकर क्यों नहीं निकल पाई?','To wo boat|*bach kar *kyun *nahi nikal paayi?',['w_sea_ship@night','w_sea_raid@night 2']),
 'kolahoi-landing':('तो helicopter वहाँ|उतरा कैसे?','To *helicopter wahan|*utra *kaise?',['w_rock_choppers','w_rock_heliland 2'])})
story('yemen-adrift','34 din samudra mein, kisi ne madad nahi ki','Yemeni boat Al Bome Marize, off Gujarat, 10 July 2017',[P+'1495153',B+'deshgujarat.com/2017/07/11/indian-coast-guard-saves-6-crews-of-foreign-boat-moving-adrift-for-over-a-month-brought-to-porbandar/'],'Snag on 6 June, found on 10 July 2017: 34 days. Merchant ships refused help, thinking they were pirates. Three Yemenis, one Somali, two Tanzanians. The boat was then checked by the agencies.',[
('चौंतीस दिन|एक boat|समुद्र में बहती रही,|और पास से गुज़रते जहाज़ों ने|मदद नहीं की।','*34 *din|ek boat|samudra mein *behti rahi,|aur paas se guzarte jahaazon ne|*madad *nahi ki.',['w_sea_fishboat','w_sea_fishboat@dusty:c 3'],'danger','34 DIN'),
('पाँच June 2017 को|ये boat Yemen से निकली,|और अगले ही दिन|उसका engine|ख़राब हो गया।','5 June 2017 ko|ye boat *Yemen se nikli,|aur *agle hi *din|uska engine|*kharaab ho gaya.',['w_sea_fishboat@dawn','w_sea_fishboat@dawn:c 3'],'dark','YEMEN'),
('Radio बंद,|GPS की battery ख़त्म,|और छह लोगों को|पता भी नहीं था|कि वो कहाँ हैं।','*Radio band,|*GPS ki battery khatam,|aur *6 logon ko|pata bhi *nahi tha|ki wo *kahan hain.',['w_sea_fishboat@night:b','w_sea_fishboat@night 3'],'danger'),
('रास्ते में|कई जहाज़ दिखे,|पर उन्हें लगा|कि ये लोग|समुद्री लुटेरे हैं।','Raaste mein|kai *jahaaz dikhe,|par unhe laga|ki ye log|samudri *lutere hain.',['w_sea_hijack@dusty','w_sea_hijack@dusty:b 3'],'still','LUTERE?'),
('Monsoon की लहरें|उन्हें धकेलते धकेलते|India के पास ले आईं,|जहाँ Coast Guard का|एक plane उड़ रहा था।','*Monsoon ki lehren|unhe dhakelte dhakelte|*India ke paas le aayin,|jahan *Coast *Guard ka|ek *plane ud raha tha.',['w_sea_fishboat@storm','w_sea_patrol@dawn 3'],'drive'),
('Pilot ने देखा,|कुछ लोग|हाथ हिला रहे हैं,|और तुरंत|जहाज़ Samudra Prahari भेजा गया।','*Pilot ne dekha,|kuch log|*haath hila rahe hain,|aur turant|jahaaz *Samudra *Prahari bheja gaya.',['w_sea_patrol','w_sea_ship@dusty 3'],'drive'),
('जवानों ने|पहले पानी दिया,|फिर खाना और दवाई,|और boat को|Porbandar ले आए।','*Jawanon ne|pehle *paani diya,|phir *khaana aur *dawai,|aur boat ko|*Porbandar le aaye.',['w_sea_fishaid','w_sea_fishaid@dawn:b 3'],'hope','PEHLE PAANI'),
('न भाषा मिली,|न देश,|फिर भी छह ज़िंदगियाँ|बच गईं।','Na *bhasha mili,|na *desh,|phir bhi *6 *zindagiyan|bach gayin.',['w_sea_fishaid@dawn'],'hope','6 ZINDAGI')],'sea',
'''34 din samudra mein behte rahe, aur kisi jahaaz ne madad nahi ki. 🌊🇮🇳

July 2017. Yemen ki ek boat ka engine kharaab hua, aur wo behte behte India ke paas aa gayi. Coast Guard ke plane ne unhe dekha, aur jahaaz Samudra Prahari ne 6 logon ko bacha liya.

Sources: PIB (Ahmedabad), DeshGujarat
Aakhri photo: Indian Coast Guard / PIB''','#IndianCoastGuard #SamudraPrahari #Porbandar #SSB #CDS','w_sea_fishboat@dusty',('1495153',0,'Asli photo: Rescue off Gujarat, July 2017, Indian Coast Guard / PIB'))
story('tarini-two','Do officers, ek naav, poori duniya','INSV Tarini, Navika Sagar Parikrama II, October 2024 to May 2025',[P+'2117120',P+'2104466',B+'www.onmanorama.com/news/india/2025/05/30/indian-navy-women-officers-return-sailboat-goa-insv-tarini.html'],'238 days, more than 25,600 nautical miles (47,000 km), three cyclones on the third leg, waves up to 7 m, winds over 50 knots (93 km/h), three hour navigation blackout, Point Nemo on 30 January 2025.',[
('दो women officers,|एक छोटी सी नाव,|और सामने|पूरी दुनिया का|चक्कर।','*Do *women officers,|ek chhoti si *naav,|aur saamne|*poori *duniya ka|chakkar.',['w_sea_tarini','w_sea_tarini:b 3'],'drive','2 OFFICERS'),
('ये हैं Navy की|Lieutenant Commander Dilna|और Lieutenant Commander Roopa,|और उनकी नाव|Tarini।','Ye hain *Navy ki|Lieutenant Commander *Dilna|aur Lieutenant Commander *Roopa,|aur unki naav|*Tarini.',['w_sea_tarini@dawn','w_sea_tarini@dawn:b 3'],'still','DILNA, ROOPA'),
('October 2024 में|वो Goa से निकलीं,|बिना engine के सहारे,|सिर्फ़ हवा|और पाल के साथ।','*October 2024 mein|wo *Goa se niklin,|*bina *engine ke sahaare,|sirf *hawa|aur *paal ke saath.',['w_sea_tarini@dusty','w_sea_tarini@dusty:b 3'],'drive'),
('रास्ते में|तीन cyclone आए,|सात meter ऊँची लहरें,|और तिरानवे kilometer की|रफ़्तार वाली हवा।','Raaste mein|*3 *cyclone aaye,|*7 *meter oonchi lehren,|aur *93 *kilometer ki|raftaar wali hawa.',['w_sea_tarini@storm','w_sea_tarini@night 3'],'danger','3 CYCLONE'),
('एक रात|navigation भी बंद हो गया,|और तीन घंटे तक|उन्हें पता नहीं था|कि रास्ता कहाँ है।','Ek raat|*navigation bhi band ho gaya,|aur *3 *ghante tak|unhe pata *nahi tha|ki *raasta kahan hai.',['w_sea_tarini@night:b','w_sea_tarini@blue 3'],'danger','3 GHANTE'),
('वो Point Nemo से गुज़रीं,|जो ज़मीन से|दुनिया की|सबसे दूर जगह है।','Wo *Point *Nemo se guzrin,|jo zameen se|duniya ki|*sabse *door jagah hai.',['w_sea_tarini@blue:b','w_sea_tarini@dawn 3'],'still','POINT NEMO'),
('और दो सौ अड़तीस दिन बाद,|वो वापस|Goa पहुँचीं,|पूरी दुनिया का|चक्कर लगाकर।','Aur *238 *din baad,|wo wapas|*Goa pahunchin,|*poori *duniya ka|chakkar laga kar.',['w_sea_tarini:b','w_sea_ship@dawn 3'],'hope','238 DIN'),
('ऐसा करने वाली|India की|पहली महिला जोड़ी।','Aisa karne wali|*India ki|*pehli *mahila *jodi.',['w_sea_tarini@dawn'],'hope','PEHLI JODI')],'sea',
'''Do women officers. Ek naav. Poori duniya ka chakkar. 🌍⛵🇮🇳

Lt Cdr Dilna K aur Lt Cdr Roopa A ne INSV Tarini par 238 din mein duniya ka chakkar lagaya. 3 cyclone, 7 meter ki lehren, aur Point Nemo.

Sources: PIB (Ministry of Defence), Onmanorama
Aakhri photo: Indian Navy / PIB''','#INSVTarini #IndianNavy #NavikaSagarParikrama #SSB #WomenInUniform','w_sea_tarini',('2117120',2,'Asli photo: Dilna aur Roopa, Cape Town, 2025, Indian Navy / PIB'))
story('tarkash-dhow','Boat ke andar 2,500 kilo drugs','INS Tarkash, Western Indian Ocean, 31 March 2025',[P+'2117629',B+'www.tribuneindia.com/news/india/navys-tarkash-seizes-2500-kg-narcotics-in-anti-smuggling-raid'],'P-8I tips on 31 March, helicopter overhead, marine commandos on board, 2,386 kg hashish and 121 kg heroin in cargo holds.',[
('देखने में|एक आम सी boat,|और उसके अंदर|पच्चीस सौ kilo|drugs।','Dekhne mein|ek *aam si *boat,|aur uske andar|*2500 *kilo|*drugs.',['w_sea_fishboat@dawn:c','w_sea_custody 3'],'danger','2500 KILO'),
('इकतीस March 2025,|भारत से दूर|Indian Ocean,|और गश्त पर|INS Tarkash।','31 March 2025,|Bharat se door|*Indian *Ocean,|aur gasht par|*INS *Tarkash.',['w_sea_ship@dawn','w_sea_ship@dawn:b 3'],'dark','INS TARKASH'),
('ऊपर उड़ रहा था|Navy का P-8I plane,|जिसने नीचे|कुछ अजीब boats|देखीं।','Upar ud raha tha|Navy ka *P-8I plane,|jisne neeche|kuch *ajeeb boats|dekhin.',['w_sea_patrol','w_sea_fishboat@dusty 3'],'still'),
('ख़बर मिलते ही|Tarkash ने रास्ता बदला,|और एक एक boat से|पूछताछ शुरू की।','Khabar milte hi|Tarkash ne *raasta badla,|aur *ek *ek boat se|*poochhtaachh shuru ki.',['w_sea_ship:b','w_sea_fishnavy 3'],'drive'),
('फिर एक dhow पर|शक गहरा हुआ,|तो helicopter|उसके ऊपर|मँडराने लगा।','Phir ek *dhow par|*shak gehra hua,|to *helicopter|uske upar|*mandrane laga.',['w_sea_shipheli','w_sea_shipheli:b 3'],'danger','SHAK'),
('Marine commando|उस पर चढ़े,|और cargo के नीचे से|packet पर packet|निकलने लगे।','*Marine *commando|us par *chadhe,|aur *cargo ke neeche se|*packet par *packet|nikalne lage.',['w_sea_raid','w_sea_raid:b 3'],'drive','MARCOS'),
('तेईस सौ छियासी kilo hashish,|और एक सौ इक्कीस kilo|heroin।','*2386 kilo hashish,|aur *121 kilo|*heroin.',['w_sea_custody:b'],'danger','121 KILO HEROIN'),
('ये ज़हर|किसी के घर तक|पहुँचता,|उससे पहले Navy|पहुँच गई।','Ye *zeher|kisi ke *ghar tak|pahunchta,|usse pehle *Navy|*pahunch gayi.',['w_sea_ship@dawn'],'hope')],'sea',
'''Dekhne mein ek aam si boat. Andar 2,500 kilo drugs. 🚢🇮🇳

31 March 2025, Indian Ocean. P-8I plane ki khabar par INS Tarkash ne boat ko roka, aur marine commandos ne 2,386 kilo hashish aur 121 kilo heroin pakdi.

Sources: PIB (Ministry of Defence), The Tribune
Aakhri photo: Indian Navy / PIB''','#INSTarkash #IndianNavy #MARCOS #SSB #CDS','w_sea_raid',('2117629',3,'Asli photo: INS Tarkash operation, March 2025, Indian Navy / PIB'))
story('rajratan-86','Bhaagti boat, 600 crore ka maal','ICGS Rajratan, off Porbandar, 28 April 2024',[P+'2019051',B+'www.tribuneindia.com/news/india/pak-boat-carrying-rs-600-cr-drugs-seized-off-gujarat-coast-14-held-615705'],'86 kg, valued at Rs 600 crore, 14 crew, ICG with ATS Gujarat and NCB; the boat tried to evade. No firing is claimed. Nationality is said once, as in the reports.',[
('एक boat|अँधेरे में भाग रही थी,|और उसमें था|छह सौ करोड़ का|माल।','Ek boat|*andhere mein *bhaag rahi thi,|aur usme tha|*600 *crore ka|maal.',['w_sea_fishboat@night','w_sea_ship@night 3'],'danger','600 CRORE'),
('April 2024,|Gujarat के Porbandar से दूर|Arabian Sea,|और एक ख़बर|जो पहले ही मिल चुकी थी।','*April 2024,|Gujarat ke *Porbandar se door|*Arabian *Sea,|aur ek *khabar|jo pehle hi mil chuki thi.',['w_sea_patrol@dawn','w_sea_fishboat@blue 3'],'dark','PORBANDAR'),
('ख़बर थी|कि Pakistan की एक boat|drugs लेकर|आने वाली है।','Khabar thi|ki *Pakistan ki ek boat|*drugs lekar|aane wali hai.',['w_sea_fishboat@dusty','w_sea_fishboat@dusty:c 3'],'still'),
('तो Coast Guard के जहाज़|Rajratan पर|ATS और NCB के officers भी|साथ निकले।','To *Coast *Guard ke jahaaz|*Rajratan par|*ATS aur *NCB ke officers bhi|saath nikle.',['w_sea_ship@blue','w_sea_ship@blue:b 3'],'drive','RAJRATAN'),
('Boat ने बचने की|पूरी कोशिश की,|पर ऊपर plane थे,|और चारों तरफ़|जहाज़।','Boat ne *bachne ki|poori *koshish ki,|par upar *plane the,|aur *chaaron *taraf|jahaaz.',['w_sea_patrol','w_sea_ship@dawn:b 3'],'danger','CHAARON TARAF'),
('टीम boat पर चढ़ी,|तलाशी ली,|और मिले|छियासी kilo|drugs।','Team boat par *chadhi,|*talaashi li,|aur mile|*86 *kilo|*drugs.',['w_sea_raid@dawn','w_sea_raid@dawn:b 3'],'drive','86 KILO'),
('चौदह लोग पकड़े गए,|और boat को|Porbandar लाया गया।','*14 *log pakde gaye,|aur boat ko|*Porbandar laaya gaya.',['w_sea_custody@dawn'],'hope','14 PAKDE GAYE'),
('तीन साल में|ये ऐसा|ग्यारहवाँ operation था।','*Teen *saal mein|ye aisa|*gyarahvaan *operation tha.',['w_sea_ship@dawn'],'hope','11 OPERATION')],'sea',
'''Bhaagti hui boat, aur usme 600 crore ka drugs. 🚨🇮🇳

28 April 2024, Porbandar se door. Coast Guard ke jahaaz Rajratan ne ATS Gujarat aur NCB ke saath 86 kilo drugs pakda, aur 14 log pakde gaye.

Sources: PIB (Ministry of Defence), The Tribune
Aakhri photo: Indian Coast Guard / PIB''','#IndianCoastGuard #Rajratan #Porbandar #SSB #CDS','w_sea_fishboat@night:b',('2019051',2,'Asli photo: Rajratan operation, April 2024, Indian Coast Guard / PIB'))
story('kolahoi-landing','12,000 feet, aur landing ki jagah nahi','Kolahoi glacier rescue, Kashmir, September 2018',[P+'1545445',B+'www.mynation.com/news/watch-iaf-cheetahs-brave-odds-to-rescue-trekkers-stranded-atop-glacier-pes9fn'],'Two trekkers died: said plainly. Two Cheetah helicopters, winching impossible because of the injuries, side doors taken off at Awantipur, guide from Lidru, Wg Cdr Vishal Mehta landed on a small flat patch at 12,000 ft.',[
('बारह हज़ार feet ऊपर,|glacier के पास|एक घायल trekker,|और helicopter उतारने की|कोई जगह नहीं।','*12000 *feet upar,|*glacier ke paas|ek *ghayal trekker,|aur helicopter utaarne ki|*koi *jagah *nahi.',['w_rock_choppers','w_rock_choppers:b 3'],'danger','12000 FEET'),
('September 2018,|Kashmir का|Kolahoi glacier,|जहाँ कुछ दोस्त|trekking पर निकले थे।','*September 2018,|*Kashmir ka|*Kolahoi *glacier,|jahan kuch *dost|trekking par nikle the.',['w_snow_march@day','w_rock_people 3'],'dark','KASHMIR 2018'),
('वो बर्फ़ की|एक गहरी दरार में गिर गए,|दो दोस्तों की जान चली गई,|और Hazik|बुरी तरह घायल था।','Wo *baraf ki|ek gehri *daraar mein gir gaye,|*do doston ki jaan chali gayi,|aur *Hazik|buri tarah *ghayal tha.',['w_snow_march@storm:b','w_rock_people:b 3'],'sad'),
('Air Force के|दो छोटे helicopter|Cheetah|तुरंत निकले,|पर मौसम ख़राब था।','*Air *Force ke|*do chhote helicopter|*Cheetah|turant nikle,|par *mausam kharaab tha.',['w_rock_choppers@dawn','w_rock_choppers@dusty:b 3'],'drive','CHEETAH'),
('Plan था|कि उसे रस्सी से खींचेंगे,|पर उसकी चोट|इतनी गहरी थी|कि ये नहीं हो सकता था।','Plan tha|ki use *rassi se kheenchenge,|par uski *chot|itni *gehri thi|ki ye *nahi ho sakta tha.',['w_cliff_cliffheli:b','w_cliff_cliffheli 3'],'danger'),
('तो pilot वापस गए,|helicopter के दरवाज़े हटाए,|एक guide को साथ लिया,|और फिर|लौटकर आए।','To *pilot wapas gaye,|helicopter ke *darwaze hataaye,|ek *guide ko saath liya,|aur phir|*laut kar aaye.',['w_plain_heliland','w_rock_choppers 3'],'drive','DARWAZE HATAYE'),
('Wing Commander Vishal Mehta ने|एक छोटी सी|समतल जगह ढूँढी,|और helicopter|वहीं उतार दिया।','Wing Commander *Vishal *Mehta ne|ek *chhoti si|samtal *jagah dhoondhi,|aur helicopter|*wahin *utaar *diya.',['w_rock_heliland','w_rock_heliland:b 3'],'hope','VISHAL MEHTA'),
('Hazik बच गया,|और pilot ने कहा,|मेरा सारा तजुर्बा|उस एक landing में|लग गया।','*Hazik *bach gaya,|aur pilot ne kaha,|mera saara *tajurba|us ek *landing mein|lag gaya.',['w_rock_choppers@dawn:b'],'hope')],'hills',
'''12,000 feet. Ghayal trekker. Aur helicopter utaarne ki koi jagah nahi. 🏔️🚁

September 2018, Kolahoi glacier, Kashmir. Wing Commander Vishal Mehta ne apne chhote Cheetah helicopter ko ek chhoti si samtal jagah par utaar diya, aur Hazik ko bacha liya. Do trekkers nahi bach sake. 🙏

Sources: PIB (Ministry of Defence), MyNation
Aakhri photo: Indian Air Force / PIB''','#IndianAirForce #Cheetah #Kashmir #AFCAT #SSB','w_rock_choppers',('1545445',0,'Asli photo: Kolahoi, Kashmir, September 2018, IAF / PIB'))
