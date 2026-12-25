"""eleventh batch, same short form as make_batch1.py; facts from official PIB releases plus a second report, real PIB photo at the end"""
import make_batch1 as m
B='https://';P=B+'pib.gov.in/PressReleasePage.aspx?PRID='
def story(name,title,note,prids,second,facts,ask,lines,world,caption,tags,cover,photo):
    m.ASK[name]=ask;m.story(name,title,note,[P+p for p in prids.split()]+[B+second],facts,lines,world,caption,tags,cover,photo)

story('katra-fire','Trikuta ki pahadiyon mein aag, neeche hazaaron yatri','Forest fire at Katra, Jammu, 23 to 24 May 2018','1533297','www.thequint.com/news/india/10000-pilgrims-stranded-as-forest-fire-breaks-out-in-katra','Two medium lift helicopters, Daring Dragons and Snow Leopards; water from the Reasi reservoir; about 2,500 litres in a Bambi bucket; first drop on the new track Ardhkuwari to Bhawan; high tension cables; about 10,000 pilgrims stopped near Katra.',
('तो पहाड़ पर लगी|ये आग किसने रोकी?','To *pahaad par lagi|ye *aag *kisne roki?',['w_hills_wildfire@dusty','w_hills_choppers 2']),[
('एक तरफ़ जलता हुआ जंगल,|दूसरी तरफ़|वैष्णो देवी जाने वाले|हज़ारों यात्री।','Ek taraf *jalta hua *jungle,|doosri taraf|*Vaishno *Devi jaane waale|*hazaaron *yatri.',['w_hills_wildfire','w_hills_people@dusty 2'],'danger','JALTA JUNGLE'),
('तेईस May 2018,|जम्मू का कटरा,|त्रिकूटा की पहाड़ियों पर|आग फैल रही थी।','*23 *May *2018,|Jammu ka *Katra,|*Trikuta ki pahadiyon par|*aag *phail rahi thi.',['w_hills_wildfire:b','w_hills_village@dusty 2'],'dark','KATRA'),
('यात्रा रोक दी गई,|क़रीब दस हज़ार लोग|कटरा के पास|इंतज़ार करते रहे।','*Yatra *rok di gayi,|kareeb *10,000 *log|Katra ke paas|*intezaar karte rahe.',['w_hills_people','w_hills_street@dusty 2'],'still','10,000 YATRI'),
('अगली सुबह|वायुसेना के दो helicopter|उड़े,|और उनके नीचे|लटकी थी एक बड़ी बाल्टी।','Agli *subah|*Vayusena ke *2 *helicopter|ude,|aur unke neeche|*latki thi ek *badi *baalti.',['w_hills_choppers@dawn:b','w_hills_cockpit 2'],'drive','2 HELICOPTER'),
('इसका नाम है|Bambi bucket,|एक बार में|क़रीब ढाई हज़ार litre पानी,|सीधा Reasi के जलाशय से।','Iska naam hai|*Bambi *bucket,|ek baar mein|kareeb *2500 *litre paani,|seedha *Reasi ke jalashay se.',['w_sea_bambi','w_sea_bambi:b 3'],'drive','2500 LITRE'),
('मुश्किल ये थी|कि पहाड़ खड़े थे,|और बीच में फैले थे|high tension तार।','*Mushkil ye thi|ki pahaad *khade the,|aur beech mein *phaile the|*high *tension *taar.',['w_hills_cockpit@dusty','w_hills_choppers@dusty 2'],'danger','HIGH TENSION'),
('फिर भी पहली बौछार|सीधे उसी रास्ते के पास गिरी|जहाँ से|यात्री ऊपर जाते हैं।','Phir bhi *pehli *bauchhaar|seedhe *usi *raaste ke paas giri|jahan se|*yatri *upar jaate hain.',['w_hills_bambi','w_hills_bambi:b 3'],'hope','PEHLI BAUCHHAAR'),
('चक्कर पर चक्कर लगे,|और यात्रा|फिर से|शुरू हो गई।','*Chakkar par *chakkar lage,|aur *yatra|*phir se|*shuru ho gayi.',['w_hills_bambi@dawn','w_hills_people@dawn 2'],'hope','YATRA SHURU')],'hills',
'''Jungle jal raha tha aur neeche hazaaron yatri ruke hue the. 🔥🚁

Katra, May 2018. Vayusena ke 2 helicopter Reasi se paani bharkar pahaad par giraate rahe, ek baar mein kareeb 2500 litre.

Sources: PIB (Defence), The Quint
Aakhri photo: Indian Air Force / PIB''','#IndianAirForce #VaishnoDevi #Katra #SSB #AFCAT','w_hills_bambi',('1533297',1,'Asli photo: Katra, May 2018, Indian Air Force / PIB'))

story('mansarovar-pul','1080 yatri, aur aage ka raasta kharaab','Air bridge Pithoragarh to Gunji, June 2018','1535974','thebetterindia.com/146831/iaf-kailash-mansarovar-yatra-airbridge-service-pilgrims-news','From 18 June 2018 for three months; 1,080 registered pilgrims; Gunji 3,100 m; three medium lift helicopters of Kirpan and Nubra Warriors units; 60 to 80 passengers a day; about 300 flying hours; asked by the foreign ministry because the road link was poor.',
('तो इन्हें वहाँ तक|किसने पहुँचाया?','To inhe *wahan tak|*kisne pahunchaya?',['w_rock_people@dusty','w_rock_choppers@dawn 2']),[
('एक हज़ार अस्सी यात्री,|सामने Himalaya,|और आगे का रास्ता|इतना ख़राब|कि भरोसा नहीं।','*1080 *yatri,|saamne *Himalaya,|aur aage ka *raasta|itna *kharaab|ki *bharosa *nahi.',['w_rock_people','w_valley_gorge@dawn 2'],'danger','1080 YATRI'),
('June 2018,|कैलाश मानसरोवर की यात्रा,|जिसके लिए लोग|बरसों इंतज़ार करते हैं।','*June *2018,|*Kailash *Mansarovar ki yatra,|jiske liye log|*barson *intezaar karte hain.',['w_rock_people@dawn:b','w_snow_flight@dawn 2'],'still','MANSAROVAR'),
('उत्तराखंड में|Pithoragarh से|गुंजी गाँव तक पहुँचना|सबसे मुश्किल हिस्सा था।','Uttarakhand mein|*Pithoragarh se|*Gunji gaon tak pahunchna|sabse *mushkil hissa tha.',['w_hills_village@dawn','w_hills_convoy@rain 2'],'dark','GUNJI'),
('विदेश मंत्रालय ने|वायुसेना से पूछा,|क्या आप इन्हें|उड़ाकर ले जा सकते हैं?','*Videsh *mantralay ne|*Vayusena se poocha,|kya aap inhe|*udaakar le jaa sakte hain?',['w_sea_control','w_hills_brief@dawn 2'],'drive','VAYUSENA SE'),
('तीन बड़े helicopter आए,|और बीच आसमान में|बन गया|एक पुल।','*3 *bade helicopter aaye,|aur beech *aasmaan mein|ban gaya|ek *pul.',['w_hills_heliland@dawn','w_rock_choppers 2'],'hope','AASMAAN KA PUL'),
('गुंजी की ऊँचाई है|तीन हज़ार एक सौ metre,|यहाँ हवा पतली है,|और उतरने की जगह|बहुत छोटी।','Gunji ki *oonchai hai|*3100 *metre,|yahan *hawa *patli hai,|aur utarne ki *jagah|*bahut *chhoti.',['w_rock_cockpit','w_rock_cockpit:b 2'],'danger','3100 METRE'),
('फिर भी रोज़|साठ से अस्सी लोग,|पहले जाने का सफ़र,|फिर वापस आने का।','Phir bhi *roz|*60 se *80 *log,|pehle *jaane ka safar,|phir *waapas aane ka.',['w_rock_heliland','w_rock_heliland:b 2'],'drive','ROZ 80 LOG'),
('तीन महीने की duty,|क़रीब तीन सौ घंटे की उड़ान,|ताकि किसी की|बरसों की इच्छा|रास्ते में न रुके।','*3 *mahine ki duty,|kareeb *300 *ghante ki udaan,|taaki kisi ki|barson ki *ichchha|*raaste mein *na *ruke.',['w_rock_choppers@dusty:b','w_rock_flag@dawn 2'],'hope','300 GHANTE')],'rock',
'''1080 yatri Mansarovar jaana chahte the, aur aage ka raasta kharaab tha. Tab aasmaan mein pul bana. 🚁🏔️

June 2018, Pithoragarh se Gunji. Vayusena ke 3 helicopter roz 60 se 80 yatri le gaye.

Sources: PIB (Defence), The Better India
Aakhri photo: Indian Air Force / PIB''','#IndianAirForce #KailashMansarovar #Uttarakhand #SSB #AFCAT','w_rock_choppers',('1535974',2,'Asli photo: Pithoragarh, June 2018, Indian Air Force / PIB'))

story('shivangi-pilot','School mein helicopter dekha, aur zindagi badal gayi','Sub Lieutenant Shivangi, first woman pilot of the Navy, Kochi, 2 December 2019','1594603','onmanorama.com/lifestyle/women/2019/11/23/first-woman-pilot-indian-navy.amp.html','From Muzaffarpur, Bihar; idea came when a minister landed by helicopter at a school function; MTech student in Jaipur when selected in 2018; Air Force Academy Dundigal and INAS 550 Kochi; wings on 2 December 2019 from Vice Admiral AK Chawla; Dornier.',
('तो एक गाँव की लड़की|नौसेना की pilot कैसे बनी?','To ek *gaon ki ladki|*Nausena ki *pilot *kaise bani?',['w_plain_village@dawn','w_sea_flight@dusty 2']),[
('School में एक दिन|helicopter उतरा,|सब लोग मंत्री को देख रहे थे,|और एक लड़की|सिर्फ़ उस machine को।','School mein ek din|*helicopter *utra,|sab log *mantri ko dekh rahe the,|aur ek *ladki|*sirf us *machine ko.',['w_plain_heliland','w_plain_people@dusty 2'],'still','EK HELICOPTER'),
('Bihar का मुज़फ़्फ़रपुर,|समुद्र से|सैकड़ों kilometre दूर,|नाम था शिवांगी।','Bihar ka *Muzaffarpur,|*samudra se|*sainkdon *kilometre *door,|naam tha *Shivangi.',['w_plain_village','w_plain_village:b 2'],'dark','SHIVANGI'),
('पढ़ाई चलती रही,|engineering,|फिर MTech,|पर वो helicopter|दिमाग़ से नहीं निकला।','*Padhai chalti rahi,|*engineering,|phir *MTech,|par wo *helicopter|*dimaag se *nahi nikla.',['w_plain_people@dawn','w_plain_choppers@dawn 2'],'still','ENGINEERING'),
('2018 में|नौसेना ने उन्हें चुना,|और एक साल में|उन्होंने हवाई जहाज़|उड़ाना सीखा।','*2018 mein|*Nausena ne unhe *chuna,|aur *ek *saal mein|unhone *hawai *jahaaz|*udaana seekha.',['w_plain_march@dawn','w_plain_brief@dawn 2'],'drive','NAUSENA'),
('फिर Kochi,|और Dornier,|वो जहाज़ जो|समुद्र के ऊपर|घंटों पहरा देता है।','Phir *Kochi,|aur *Dornier,|wo jahaaz jo|*samudra ke upar|*ghanton *pehra deta hai.',['w_sea_flight','w_sea_flight@dawn:b 2'],'drive','DORNIER'),
('दो December 2019,|vice admiral ने|उनकी वर्दी पर|सुनहरे wings लगाए।','*2 *December *2019,|*vice *admiral ne|unki *vardi par|*sunehre *wings lagaaye.',['w_plain_salute@dawn','w_plain_salute@dawn:b 2'],'hope','SUNEHRE WINGS'),
('और उस दिन|भारतीय नौसेना को मिली|उसकी पहली|महिला pilot।','Aur *us *din|bhartiya *Nausena ko mili|uski *pehli|*mahila *pilot.',['w_plain_land@dawn','w_sea_ship@dawn 2'],'hope','PEHLI PILOT'),
('जो समुद्र से|इतनी दूर पली थी,|वो अब|समुद्र के ऊपर उड़ती थी।','Jo *samudra se|itni *door pali thi,|wo ab|*samudra ke *upar *udti thi.',['w_sea_flight@blue'],'hope','SAMUDRA KE UPAR')],'plain',
'''School mein ek helicopter utra tha. Us din ek ladki ne tay kar liya. ✈️⚓

2 December 2019, Kochi. Muzaffarpur ki Sub Lieutenant Shivangi Bhartiya Nausena ki pehli mahila pilot bani.

Sources: PIB (Defence), Onmanorama
Aakhri photo: Indian Navy / PIB''','#IndianNavy #WomenInUniform #Bihar #SSB #CDS','w_sea_flight',('1594603',0,'Asli photo: Shivangi, 2 December 2019, Indian Navy / PIB'))

story('vanilla-madagascar','Hazaaron kilometre door ek desh doob raha tha','Operation Vanilla, INS Airavat, Madagascar, January 2020','1601590','www.deccanherald.com/amp/national/operation-vanilla-indian-navy-diverts-ship-to-madagascar-799075.html','INS Airavat was on patrol in the southern Indian Ocean, diverted on 26 January 2020 after Cyclone Diane; first foreign help; tents, blankets, clothes, food, medicine handed over at Antsiranana on 1 February in the presence of the prime minister; medical camp.',
('तो सबसे पहले|वहाँ कौन पहुँचा?','To *sabse *pehle|*wahan *kaun pahuncha?',['w_flood_stranded@dusty','w_sea_ship@rain:b 2']),[
('भारत से|हज़ारों kilometre दूर,|एक पूरा देश|पानी में घिरा था,|और मदद का इंतज़ार था।','Bharat se|*hazaaron *kilometre *door,|ek poora *desh|*paani mein ghira tha,|aur *madad ka *intezaar tha.',['w_flood_flood@rain','w_flood_flood@rain:b 2'],'danger','EK POORA DESH'),
('January 2020,|Africa के पास|Madagascar,|वहाँ आया|Diane नाम का तूफ़ान।','*January *2020,|*Africa ke paas|*Madagascar,|wahan aaya|*Diane naam ka *toofan.',['w_flood_street@rain','w_flood_stranded@rain 2'],'dark','MADAGASCAR'),
('उसी वक़्त|नौसेना का जहाज़ ऐरावत|हिंद महासागर के|दक्षिण में|गश्त पर था।','*Usi waqt|Nausena ka jahaaz *Airavat|*Hind *Mahasagar ke|*dakshin mein|*gasht par tha.',['w_sea_ship@dusty','w_sea_lookout@dusty 2'],'still','AIRAVAT'),
('छब्बीस January,|यानी गणतंत्र दिवस,|उसी दिन order आया,|रास्ता बदलो।','*26 *January,|yaani *Gantantra *Diwas,|usi din *order aaya,|*raasta *badlo.',['w_sea_control','w_sea_ship@dawn 2'],'drive','26 JANUARY'),
('इस mission का नाम था|Operation Vanilla,|और ऐरावत|वहाँ पहुँचने वाली|पहली विदेशी मदद बना।','Is mission ka naam tha|*Operation *Vanilla,|aur Airavat|wahan pahunchne waali|*pehli *videshi *madad bana.',['w_sea_ship@dawn:b','w_sea_lookout@dawn 2'],'drive','OP VANILLA'),
('जहाज़ से उतरे|tent, कंबल, कपड़े,|खाना|और दवाइयाँ।','Jahaaz se utre|*tent, *kambal, *kapde,|*khaana|aur *dawaiyan.',['w_sea_ferry@dawn','w_hills_langar@dusty 2'],'hope','KHAANA, DAWA'),
('नौसेना के doctor ने|वहीं camp लगाया,|और दो दिन|लोगों का इलाज किया।','Nausena ke *doctor ne|wahin *camp lagaaya,|aur *2 *din|logon ka *ilaaj kiya.',['w_plain_hospital@dusty','w_hills_checkup@dusty 2'],'hope','MEDICAL CAMP'),
('देश दूसरा था,|भाषा दूसरी थी,|पर मदद के लिए|इतना काफ़ी था|कि वो मुसीबत में थे।','*Desh *doosra tha,|*bhasha *doosri thi,|par madad ke liye|itna *kaafi tha|ki wo *museebat mein the.',['w_hills_people@dawn','w_sea_flag@dawn 2'],'hope','DESH DOOSRA')],'flood',
'''Desh doosra tha, par sabse pehle Bharat ka jahaaz pahuncha. 🇮🇳🇲🇬

26 January 2020 ko INS Airavat ka raasta badla gaya. Operation Vanilla: tent, kambal, khaana, dawaiyan aur doctor.

Sources: PIB (Defence), Deccan Herald
Aakhri photo: Indian Navy / PIB''','#IndianNavy #INSAiravat #Madagascar #SSB #NDA','w_sea_ship',('1601590',0,'Asli photo: Madagascar, February 2020, Indian Navy / PIB'))

story('sarsawa-jump','Pati patni ne ek saath hawai jahaaz se chhalaang lagayi','Parachute camp, Air Force Station Sarsawa, March 2020','1607412','aviation-defence-universe.com/women-to-the-fore-as-air-force-station-sarsawa-conducts-para-jumping-adventure-course','12 to 20 March 2020; 42 trainees; four instructors from the Para Training School, Agra; 455 safe jumps in four days; six women officers; on 16 March Squadron Leaders V Aishwarya and K Prabhakar, first married couple of the station to jump.',
('तो इस छलाँग के लिए|तैयारी कैसे हुई?','To is *chhalaang ke liye|*taiyaari *kaise hui?',['w_plain_paradrop@dusty','w_plain_brief@dusty 2']),[
('एक पति,|एक पत्नी,|और दोनों को|उड़ते जहाज़ से|कूदना था।','Ek *pati,|ek *patni,|aur *dono ko|*udte *jahaaz se|*koodna tha.',['w_plain_paradrop','w_plain_flight@dawn 2'],'danger','PATI PATNI'),
('March 2020,|UP का Sarsawa,|वायुसेना का station,|और आसमान में|रंग बिरंगे parachute।','*March *2020,|UP ka *Sarsawa,|*Vayusena ka station,|aur aasmaan mein|*rang *birange *parachute.',['w_plain_paradrop@dawn','w_plain_heliland@dawn 2'],'still','SARSAWA'),
('ये paratrooper नहीं थे,|ये वो लोग थे|जो रोज़|दूसरे काम करते हैं।','Ye *paratrooper *nahi the,|ye wo log the|jo *roz|*doosre *kaam karte hain.',['w_plain_people','w_sea_engine 2'],'still','PARATROOPER NAHI'),
('Agra से चार उस्ताद आए,|बयालीस लोगों की|class लगी,|दौड़, कूद, गिरना,|फिर से उठना।','*Agra se *4 *ustaad aaye,|*42 *logon ki|*class lagi,|*daud, *kood, *girna,|phir se *uthna.',['w_plain_brief','w_plain_march 2'],'drive','42 LOG'),
('फिर आया सोलह March,|जहाज़ का दरवाज़ा खुला,|नीचे ज़मीन|खिलौने जैसी थी।','Phir aaya *16 *March,|jahaaz ka *darwaza *khula,|neeche *zameen|*khilaune jaisi thi.',['w_plain_flight','w_plain_flight@dusty:b 2'],'danger','DARWAZA KHULA'),
('Squadron leader Aishwarya,|और squadron leader Prabhakar,|दोनों ने|छलाँग लगा दी।','*Squadron *leader *Aishwarya,|aur *squadron *leader *Prabhakar,|*dono ne|*chhalaang laga di.',['w_plain_paradrop:b','w_plain_paradrop@dusty:b 2'],'drive','CHHALAANG'),
('और वो बन गए|इस station से कूदने वाली|पहली पति पत्नी की|जोड़ी।','Aur wo ban gaye|is station se *koodne waali|*pehli *pati *patni ki|*jodi.',['w_plain_salute','w_plain_salute:b 2'],'hope','PEHLI JODI'),
('चार दिन में|चार सौ पचपन छलाँगें,|छह महिला officer,|और हर एक|सुरक्षित नीचे उतरा।','*4 *din mein|*455 *chhalaangein,|*6 *mahila *officer,|aur *har *ek|*surakshit neeche utra.',['w_plain_paradrop@dawn:b','w_plain_flag@dawn 2'],'hope','455 CHHALAANG')],'plain',
'''Pati aur patni, dono officer, aur dono ne udte jahaaz se chhalaang lagayi. 🪂

March 2020, Air Force Station Sarsawa. 4 din mein 455 surakshit jumps, aur 6 mahila officers.

Sources: PIB (Defence), Aviation & Defence Universe
Aakhri photo: Indian Air Force / PIB''','#IndianAirForce #Paratrooper #WomenInUniform #SSB #AFCAT','w_plain_paradrop',('1607412',0,'Asli photo: Sarsawa, March 2020, Indian Air Force / PIB'))

story('teesta-360','Baadal phata, aur loha ka pul bah gaya','Bridge over the Teesta at Munshithang, North Sikkim, June 2019 to March 2020','1607461','www.tribuneindia.com/news/nation/teesta-river-bridge-opened-for-public-59189','A 180 ft steel bridge was destroyed by a cloudburst in June 2019; traffic went over restricted army land; 86 Road Construction Company began a 360 ft bailey suspension bridge in October 2019 and finished in January 2020; opened 21 March 2020.',
('तो Lachen का रास्ता|फिर से कैसे जुड़ा?','To *Lachen ka raasta|*phir se *kaise juda?',['w_valley_gorge@dusty','w_valley_bridge@dawn 2']),[
('बादल फटा,|नदी उफ़नी,|और एक सौ अस्सी foot का|लोहे का पुल|ग़ायब हो गया।','*Baadal *phata,|nadi *ufni,|aur *180 *foot ka|*lohe ka *pul|*gaayab ho gaya.',['w_flood_flood@rain','w_valley_gorge@rain 2'],'danger','PUL GAAYAB'),
('June 2019,|North Sikkim,|तीस्ता नदी,|Chungthang के पास।','*June *2019,|*North *Sikkim,|*Teesta nadi,|*Chungthang ke paas.',['w_valley_gorge@rain:b','w_hills_village@rain 2'],'dark','NORTH SIKKIM'),
('उस पार था|लाचेन,|वहाँ के लोग,|और सरहद पर खड़े जवान।','Us paar tha|*Lachen,|wahan ke *log,|aur *sarhad par khade *jawan.',['w_hills_village@dawn','w_snow_post@dawn 2'],'still','US PAAR'),
('सेना ने|अपनी बंद ज़मीन खोल दी,|ताकि तब तक|गाड़ियाँ|वहाँ से निकलें।','*Sena ne|apni *band *zameen *khol di,|taaki tab tak|*gaadiyan|wahan se *niklein.',['w_hills_convoy@dusty','w_hills_convoy@dawn:b 2'],'drive','SENA KI ZAMEEN'),
('October में|BRO की company आई,|और इस बार पुल|पहले से दोगुना लंबा।','*October mein|*BRO ki company aayi,|aur is baar *pul|pehle se *doguna *lamba.',['w_valley_bridge','w_hills_brief@dawn 2'],'drive','DOGUNA LAMBA'),
('तीन सौ साठ foot,|और नीचे|कोई सहारा नहीं,|सिर्फ़ बहती नदी।','*360 *foot,|aur neeche|*koi *sahaara *nahi,|sirf *behti *nadi.',['w_valley_bridge:b','w_valley_bridge@dusty 2'],'danger','360 FOOT'),
('Sikkim की ठंड में|काम चलता रहा,|और January तक|पुल खड़ा था।','Sikkim ki *thand mein|*kaam chalta raha,|aur *January tak|*pul *khada tha.',['w_snow_convoy@dusty','w_valley_bridge@dawn:b 2'],'drive','JANUARY TAK'),
('इक्कीस March 2020,|पहली गाड़ियाँ पार हुईं,|और लाचेन|फिर से|देश से जुड़ गया।','*21 *March *2020,|pehli *gaadiyan *paar huin,|aur *Lachen|*phir se|*desh se *jud gaya.',['w_valley_cross@dawn','w_valley_cross 2'],'hope','LACHEN JUDA')],'valley',
'''180 foot ka pul nadi le gayi. BRO ne 360 foot ka bana diya. 🌉

Munshithang, North Sikkim. October 2019 mein kaam shuru, January 2020 mein pul taiyaar, 21 March ko raasta khula.

Sources: PIB (Defence), The Tribune
Aakhri photo: BRO / PIB''','#BRO #Sikkim #Teesta #IndianArmy #SSB','w_valley_bridge',('1607461',0,'Asli photo: Teesta ka naya pul, 2020, BRO / PIB'))

story('rohtang-kisaan','Desh band tha, aur 150 kisaan barf ke us paar jaana chahte the','Rohtang Pass opened early in the lockdown, 25 April 2020','1618258','theprint.in/india/rohtang-pass-opens-3-weeks-earlier-than-usual-heres-why-it-is-important/409051','Rohtang 13,500 ft; opened 25 April 2020, more than three weeks early (18 May the year before); machines from Manali and Khoksar; avalanches at Rahala Fall, Beas Nallah, Rani Nallah; first convoy with essentials and about 150 farmers.',
('तो बर्फ़ की दीवार|इतनी जल्दी कैसे कटी?','To *barf ki *deewar|itni *jaldi *kaise kati?',['w_snow_snowcars@dawn','w_snow_plough@dusty 2']),[
('पूरा देश बंद था,|और पहाड़ के इस पार|डेढ़ सौ किसान|अपने खेतों तक|नहीं जा सकते थे।','Poora *desh *band tha,|aur pahaad ke is paar|*150 *kisaan|apne *kheton tak|*nahi jaa sakte the.',['w_hills_people@dusty','w_snow_flag 2'],'danger','DESH BAND'),
('April 2020,|lockdown का महीना,|और सामने|रोहतांग,|तेरह हज़ार पाँच सौ foot।','*April *2020,|*lockdown ka mahina,|aur saamne|*Rohtang,|*13,500 *foot.',['w_snow_choppers@dawn','w_snow_village 2'],'dark','ROHTANG'),
('नवंबर से May तक|ये रास्ता|बर्फ़ के नीचे रहता है,|और लाहौल|देश से कट जाता है।','*November se *May tak|ye raasta|*barf ke *neeche rehta hai,|aur *Lahaul|desh se *kat jaata hai.',['w_snow_village@dusty','w_snow_snowcars 2'],'still','6 MAHINE'),
('पर खेत May का|इंतज़ार नहीं करते,|और वहाँ दवाई|और राशन भी चाहिए था।','Par *khet May ka|*intezaar *nahi karte,|aur wahan *dawai|aur *raashan bhi chahiye tha.',['w_hills_village','w_hills_langar@dawn 2'],'danger','KHET'),
('तो BRO ने|दोनों तरफ़ से काटना शुरू किया,|एक team मनाली से,|एक Khoksar से।','To *BRO ne|*dono *taraf se kaatna shuru kiya,|ek team *Manali se,|ek *Khoksar se.',['w_snow_plough','w_snow_plough:b 3'],'drive','DONO TARAF'),
('ऊपर से|बर्फ़ के तूफ़ान,|और बार बार|avalanche,|काम फिर भी|दिन रात चला।','*Upar se|*barf ke *toofan,|aur *baar *baar|*avalanche,|kaam phir bhi|*din *raat chala.',['w_snow_digout@storm','w_snow_plough@storm 2'],'danger','AVALANCHE'),
('पच्चीस April,|पिछले साल से|तीन हफ़्ते पहले,|रोहतांग खुल गया।','*25 *April,|pichhle saal se|*3 *hafte *pehle,|*Rohtang *khul gaya.',['w_snow_convoy@dawn','w_snow_convoy 2'],'hope','3 HAFTE PEHLE'),
('और पहले क़ाफ़िले में|डेढ़ सौ किसान|अपने घर लौटे,|बीज बोने के लिए।','Aur *pehle *kaafile mein|*150 *kisaan|apne *ghar laute,|*beej *bone ke liye.',['w_hills_convoy@dawn','w_hills_people@dawn:b 2'],'hope','BEEJ BONE')],'snow',
'''Lockdown tha, aur 150 kisaan barf ke us paar apne kheton tak nahi jaa sakte the. ❄️🌾

25 April 2020. BRO ne Rohtang Pass 3 hafte pehle khol diya, taaki Lahaul mein kheti shuru ho sake.

Sources: PIB (Defence), ThePrint
Aakhri photo: BRO / PIB''','#BRO #RohtangPass #Lahaul #SSB #NDA','w_snow_plough',('1618258',0,'Asli photo: Rohtang, April 2020, BRO / PIB'))

story('atal-surang','Pahaad ke andar se roz 30 lakh litre paani','Atal Tunnel, Himachal, 2010 to 2020','1621196 1661364','en.wikipedia.org/wiki/Atal_Tunnel','9.02 km, above 3,000 m; dug from 2010; water at the Seri Nala fault up to 3 million litres a day in June 2012; roof fall in 2013; both ends met 13 October 2017; ten days stopped by Covid, resumed 5 April 2020; opened 3 October 2020; 46 km shorter.',
('तो इस पहाड़ को|आर पार कैसे किया?','To is *pahaad ko|*aar *paar *kaise kiya?',['w_snow_tunnel','w_snow_flight 2']),[
('पहाड़ के अंदर|सुरंग खुद रही थी,|और अचानक दीवार से|लाखों litre पानी|फूट पड़ा।','Pahaad ke *andar|*surang khud rahi thi,|aur *achanak deewar se|*laakhon *litre *paani|*phoot pada.',['w_snow_tunnel@dusty','w_snow_tunnel:b 2'],'danger','PAANI PHOOTA'),
('Himachal का रोहतांग,|हर साल छह महीने|बर्फ़ से बंद,|और उसके पीछे|पूरा लाहौल।','Himachal ka *Rohtang,|har saal *6 *mahine|*barf se *band,|aur uske peeche|poora *Lahaul.',['w_snow_snowcars','w_snow_village@dawn 2'],'dark','6 MAHINE BAND'),
('Idea सीधा था,|पहाड़ के ऊपर से नहीं,|उसके अंदर से|जाओ।','*Idea *seedha tha,|pahaad ke *upar se *nahi,|uske *andar se|*jaao.',['w_hills_brief','w_snow_flight@dawn:b 2'],'drive','ANDAR SE'),
('2010 में|खुदाई शुरू हुई,|फिर आया सेरी नाला,|जहाँ एक दिन में|तीस लाख litre पानी निकला।','*2010 mein|*khudai shuru hui,|phir aaya *Seri *Nala,|jahan *ek *din mein|*30 *laakh *litre paani nikla.',['w_hills_tunnel:b','w_hills_tunnel 2'],'danger','30 LAAKH LITRE'),
('काम महीनों|रेंगता रहा,|एक बार|छत का हिस्सा भी|गिर गया।','Kaam *mahinon|*rengta raha,|ek baar|*chhat ka hissa bhi|*gir gaya.',['w_sea_engine:b','w_snow_convoy@storm 2'],'danger','CHHAT GIRI'),
('पर October 2017 में|दोनों तरफ़ के मज़दूर|पहाड़ के बीचोंबीच|मिल गए।','Par *October *2017 mein|*dono *taraf ke mazdoor|pahaad ke *beechon *beech|*mil gaye.',['w_rock_tunnel:b','w_hills_salute@dawn 2'],'hope','MIL GAYE'),
('Lockdown में|काम सिर्फ़ दस दिन रुका,|और तीन October 2020 को|सुरंग खुल गई।','*Lockdown mein|kaam *sirf *10 *din ruka,|aur *3 *October *2020 ko|*surang *khul gayi.',['w_rock_tunnel','w_hills_convoy@dawn 2'],'hope','3 OCTOBER 2020'),
('नौ kilometre लंबी|अटल सुरंग,|और अब बर्फ़|लाहौल को|क़ैद नहीं कर सकती।','*9 *kilometre lambi|*Atal *Surang,|aur ab *barf|*Lahaul ko|*qaid *nahi kar sakti.',['w_snow_village@dawn:b','w_snow_flag@dawn 2'],'hope','ATAL SURANG')],'snow',
'''Surang khodte khodte deewar se paani phoot pada, ek din mein 30 lakh litre. 🏔️

BRO ne haar nahi maani. 3 October 2020 ko 9.02 kilometre ki Atal Tunnel khuli.

Sources: PIB (Defence), Wikipedia (Atal Tunnel)
Aakhri photo: BRO / PIB''','#AtalTunnel #BRO #Himachal #SSB #NDA','w_snow_tunnel',('1621196',0,'Asli photo: Atal Tunnel, 2020, BRO / PIB'))

story('jalashwa-698','Flights band, aur 698 log samudra paar phanse','INS Jalashwa, Male to Kochi, May 2020','1622791','www.oneindia.com/india/naval-ship-arrives-in-kochi-with-698-repatriated-indians-from-maldives-3086072.html','Operation Samudra Setu; sailed from Male late on 8 May 2020, entered Kochi about 10 am on 10 May with 698 Indians, among them elderly, children and pregnant women; ship made for troops was changed for the trip; crew in protective suits.',
('तो इन्हें घर|कौन लाया?','To inhe *ghar|*kaun laaya?',['w_sea_ferry','w_sea_ship@dusty 2']),[
('Flight बंद,|काम बंद,|और समुद्र के उस पार|छह सौ अट्ठानवे भारतीय|फँसे हुए थे।','*Flight *band,|*kaam *band,|aur samudra ke us paar|*698 *bhartiya|*phanse hue the.',['w_sea_flight@dusty','w_plain_people@dusty 2'],'danger','698 LOG'),
('May 2020,|Corona का समय,|जगह थी|Maldives।','*May *2020,|*Corona ka samay,|jagah thi|*Maldives.',['w_sea_cargo@dusty','w_sea_control 2'],'dark','MALDIVES'),
('इनमें बुज़ुर्ग थे,|छोटे बच्चे थे,|और वो औरतें भी|जो माँ बनने वाली थीं।','Inme *buzurg the,|*chhote *bachche the,|aur wo *auratein bhi|jo *maa *banne waali thin.',['w_plain_people','w_hills_ward 2'],'still','MAA BANNE WAALI'),
('नौसेना ने भेजा|INS जलाश्व,|एक जहाज़|जो जंग में|फ़ौज ले जाने के लिए बना है।','*Nausena ne bheja|INS *Jalashwa,|ek jahaaz|jo *jung mein|*fauj le jaane ke liye bana hai.',['w_sea_ship','w_sea_ship:b 2'],'drive','JALASHWA'),
('इस बार|उसी जहाज़ के अंदर|बिस्तर लगे,|खाना रखा गया,|और doctor तैयार थे।','Is baar|*usi jahaaz ke andar|*bistar lage,|*khaana rakha gaya,|aur *doctor taiyaar the.',['w_sea_lookout','w_hills_langar 2'],'drive','JAHAAZ BADLA'),
('आठ May की रात,|जहाज़ Male से निकला,|नौसैनिक|सिर से पाँव तक|ढके हुए थे।','*8 *May ki *raat,|jahaaz *Male se nikla,|*nausainik|*sir se *paanv tak|*dhake hue the.',['w_sea_ship@night','w_sea_lookout@night:b 2'],'still','8 MAY KI RAAT'),
('दो रातें समुद्र में,|और दस May की सुबह,|सामने था|Kochi।','*2 *raatein samudra mein,|aur *10 *May ki *subah,|saamne tha|*Kochi.',['w_sea_ship@dawn','w_sea_lookout@dawn:b 2'],'hope','KOCHI'),
('जंग का जहाज़ था,|पर उस दिन|वो छह सौ अट्ठानवे लोगों को|घर लाया।','*Jung ka *jahaaz tha,|par us din|wo *698 *logon ko|*ghar laaya.',['w_sea_ferry@dawn:b','w_sea_flag@dawn 2'],'hope','GHAR LAAYA')],'sea',
'''Flights band thin. Tab jung ka jahaaz 698 logon ko ghar laaya. ⚓🇮🇳

INS Jalashwa, Male se Kochi, 8 se 10 May 2020. Operation Samudra Setu.

Sources: PIB (Defence), Oneindia
Aakhri photo: Indian Navy / PIB''','#IndianNavy #SamudraSetu #INSJalashwa #SSB #NDA','w_sea_ship',('1622791',0,'Asli photo: INS Jalashwa, May 2020, Indian Navy / PIB'))

story('vizag-gas','Zehreeli gas ko rokne ki dawa 1500 kilometre door thi','Gas leak at Vizag, chemicals by An-32 from Mundra, 9 May 2020','1623002','www.thestatesman.com/india/vizag-gas-leak-8-3-tonnes-of-chemicals-needed-to-control-toxicity-airlifted-from-gujarat-1502887317.html','Styrene leaked from a tank at the LG Polymers plant in the early hours of 7 May 2020; on 9 May two An-32 brought 8.3 tonnes from Mundra, Gujarat: about 1,100 kg tertiary butylcatechol and 7.2 t inhibitors and retarders; two experts flown in from Delhi and Mumbai.',
('तो वो दवा|वहाँ तक कैसे पहुँची?','To wo *dawa|*wahan tak *kaise pahunchi?',['w_plain_hospital@dusty','w_plain_flight@dusty 2']),[
('एक शहर की हवा में|ज़हर था,|और उसे रोकने वाली चीज़|देश के|दूसरे कोने में थी।','Ek *sheher ki *hawa mein|*zehar tha,|aur use *rokne waali cheez|desh ke|*doosre *kone mein thi.',['w_plain_village@blue','w_plain_hospital@blue 2'],'danger','HAWA MEIN ZEHAR'),
('सात May 2020,|Vizag,|सुबह होने से पहले|एक factory की tank से|gas निकलने लगी।','*7 *May *2020,|*Vizag,|*subah hone se *pehle|ek *factory ki *tank se|*gas nikalne lagi.',['w_plain_hospital@night','w_plain_village@dusty 2'],'dark','VIZAG'),
('लोग सो रहे थे,|कई लोग|कभी नहीं उठे,|और tank में|अब भी ख़तरा था।','Log *so *rahe the,|*kai log|*kabhi *nahi *uthe,|aur *tank mein|*ab bhi *khatra tha.',['w_hills_patient','w_plain_hospital@dusty:b 2'],'sad'),
('Tank को शांत करने वाले|chemical थे|Gujarat के Mundra में,|और सड़क से|बहुत देर हो जाती।','Tank ko *shaant karne waale|*chemical the|Gujarat ke *Mundra mein,|aur *sadak se|bahut *der ho jaati.',['w_sea_control','w_hills_convoy@dusty 2'],'danger','MUNDRA'),
('नौ May को|वायुसेना के दो|An बत्तीस जहाज़|उड़े।','*9 *May ko|*Vayusena ke *2|*An *32 *jahaaz|*ude.',['w_plain_scramble@dusty','w_plain_flight 2'],'drive','2 JAHAAZ'),
('अंदर था|आठ हज़ार तीन सौ kilo सामान,|जो उस ज़हर को|फैलने से रोकता।','Andar tha|*8300 *kilo saamaan,|jo us *zehar ko|*phailne se *rokta.',['w_desert_flight@dawn','w_plain_flight:b 2'],'drive','8300 KILO'),
('दो जानकार भी आए,|एक Delhi से,|एक Mumbai से,|वो भी|वायुसेना के साथ।','*2 *jaankaar bhi aaye,|ek *Delhi se,|ek *Mumbai se,|wo bhi|*Vayusena ke saath.',['w_plain_land@dusty','w_plain_brief@dawn 2'],'drive','2 EXPERT'),
('जंग सरहद पर नहीं थी,|एक शहर में थी,|और वायुसेना|वहाँ भी पहुँची।','*Jung *sarhad par *nahi thi,|ek *sheher mein thi,|aur *Vayusena|*wahan *bhi pahunchi.',['w_plain_land@dawn:b','w_plain_flag@dawn 2'],'hope','WAHAN BHI')],'plain',
'''Vizag ki hawa mein zehar tha, aur use rokne ka saamaan Gujarat mein. ✈️

9 May 2020. Vayusena ke 2 An-32 Mundra se 8.3 ton chemical lekar Vizag pahunche.

Sources: PIB (Defence), The Statesman
Aakhri photo: Indian Air Force / PIB''','#IndianAirForce #Vizag #AN32 #SSB #AFCAT','w_plain_flight',('1623002',0,'Asli photo: Vizag ke liye chemical, May 2020, Indian Air Force / PIB'))

story('tiddi-helicopter','Karodon tiddiyan, aur machine aane mein mahine baaki','Airborne locust control system, 3 Base Repair Depot, Chandigarh, June 2020','1635472','www.tribuneindia.com/news/nation/indigenous-airborne-locust-control-system-on-mi-17-helicopter-at-3-brd-chandigarh-106693','A UK firm was to change two Mi-17 but could deliver only from September 2020; swarms spread from the last week of May; 3 BRD made its own system: nozzles on both sides, 800 litre tank, about 40 minutes of spray, about 750 hectares a mission; tested by ASTE Bangalore.',
('तो इन टिड्डियों को|कैसे रोका जाता?','To in *tiddiyon ko|*kaise *roka jaata?',['w_plain_locust:b','w_plain_choppers@dusty 2']),[
('आसमान काला हो गया,|ये बादल नहीं थे,|ये करोड़ों टिड्डियाँ थीं,|और नीचे|किसान का खेत।','*Aasmaan *kaala ho gaya,|ye *baadal *nahi the,|ye *karodon *tiddiyan thin,|aur neeche|*kisaan ka *khet.',['w_plain_locust','w_plain_village@dusty 2'],'danger','TIDDI DAL'),
('May 2020,|टिड्डी दल|एक राज्य से|दूसरे राज्य में|फैलता जा रहा था।','*May *2020,|*tiddi *dal|*ek *rajya se|*doosre rajya mein|*phailta jaa raha tha.',['w_desert_locust','w_desert_locust:b 2'],'dark','MAY 2020'),
('दवा छिड़कने वाली machine|England से आनी थी,|पर Corona की वजह से|वो September से पहले|नहीं मिलती।','Dawa *chhidakne waali machine|*England se aani thi,|par *Corona ki wajah se|wo *September se *pehle|*nahi milti.',['w_sea_control','w_sea_cargo@dusty 2'],'danger','SEPTEMBER'),
('तब Chandigarh में|वायुसेना की workshop से|एक जवाब आया,|हम ख़ुद बनाएँगे।','Tab *Chandigarh mein|*Vayusena ki *workshop se|ek *jawab aaya,|*hum *khud *banaayenge.',['w_sea_engine','w_plain_brief@dusty 2'],'drive','KHUD BANAAYENGE'),
('उन्होंने एक|Mi सत्रह helicopter लिया,|अंदर रखी|आठ सौ litre की tank,|और दोनों तरफ़|लगाए फुहारे।','Unhone ek|*Mi *17 *helicopter liya,|andar rakhi|*800 *litre ki *tank,|aur *dono *taraf|lagaaye *phuhaare.',['w_sea_engine:b','w_plain_scramble@dawn 2'],'drive','800 LITRE'),
('Test pilot|उसे लेकर उड़े,|पहले ज़मीन पर जाँच,|फिर हवा में।','*Test *pilot|use lekar *ude,|pehle *zameen par *jaanch,|phir *hawa mein.',['w_plain_choppers','w_hills_cockpit@dusty 2'],'drive','TEST PILOT'),
('एक उड़ान में|क़रीब चालीस मिनट छिड़काव,|और साढ़े सात सौ hectare|ज़मीन cover।','*Ek *udaan mein|kareeb *40 *minute chhidkaav,|aur *750 *hectare|zameen *cover.',['w_plain_locust@dawn','w_plain_locust@dawn:b 2'],'hope','750 HECTARE'),
('जो चीज़|बाहर से महीनों बाद आती,|वो अपने ही|हाथों से|तैयार हो गई।','Jo cheez|*bahar se *mahinon *baad aati,|wo *apne *hi|*haathon se|*taiyaar ho gayi.',['w_plain_village@dawn','w_plain_flag@dawn 2'],'hope','APNE HAATHON SE')],'plain',
'''Karodon tiddiyan khet kha rahi thin, aur machine videsh se September mein aati. Vayusena ne khud bana li. 🚁🌾

June 2020, 3 Base Repair Depot, Chandigarh. Mi-17 par 800 litre ka apna spray system.

Sources: PIB (Defence), The Tribune
Aakhri photo: Indian Air Force / PIB''','#IndianAirForce #AatmanirbharBharat #Locust #SSB #AFCAT','w_plain_locust',('1635472',0,'Asli photo: Mi-17 spray system, June 2020, Indian Air Force / PIB'))

story('jiya-36','12 saal ki ladki, raat, aur 36 kilometre ka samudra','Jiya Rai, Bandra-Worli Sea Link to Gateway of India, 17 February 2021','1699006 1808143','www.thequint.com/good-news/12-year-old-jiya-rai-swims-36-km-to-create-awareness-about-autism','Daughter of Navy sailor Madan Rai, aged 12, on the autism spectrum; began 3:50 am, finished 12:30 pm, 36 km in 8 h 40 min; earlier 14 km from Elephanta; on 20 March 2022 swam the Palk Strait, 29 km in 13 h 10 min.',
('तो इतनी दूर|वो तैरी कैसे?','To *itni *door|wo *tairi *kaise?',['w_sea_swim@night:b','w_sea_ship@blue 2']),[
('रात के|तीन बजकर पचास मिनट,|काला समुद्र,|और उसमें उतरी|बारह साल की एक लड़की।','*Raat ke|*3 *bajkar *50 *minute,|*kaala *samudra,|aur usme utri|*12 *saal ki ek *ladki.',['w_sea_swim@night','w_sea_swim@night:c 2'],'danger','12 SAAL'),
('सत्रह February 2021,|Mumbai,|नाम जिया राय,|पिता नौसेना में|sailor।','*17 *February *2021,|*Mumbai,|naam *Jiya *Rai,|*pita *Nausena mein|*sailor.',['w_sea_ship@night','w_plain_salute@dusty 2'],'dark','JIYA RAI'),
('जिया को autism है,|वो दुनिया को|अलग तरह से समझती है,|और पानी में|वो किसी से कम नहीं।','Jiya ko *autism hai,|wo *duniya ko|*alag tarah se samajhti hai,|aur *paani mein|wo *kisi se *kam nahi.',['w_plain_people','w_plain_people@dawn 2'],'still','ALAG TARAH SE'),
('सामने था|छत्तीस kilometre का रास्ता,|Bandra Worli sea link से|Gateway of India तक।','Saamne tha|*36 *kilometre ka raasta,|*Bandra *Worli *sea *link se|*Gateway *of *India tak.',['w_sea_flight@blue','w_sea_cargo@blue 2'],'danger','36 KILOMETRE'),
('घंटे बीतते गए,|लहरें आती रहीं,|सूरज निकल आया,|और उसके हाथ|रुके नहीं।','*Ghante beette gaye,|*lehrein aati rahin,|*suraj *nikal aaya,|aur uske *haath|*ruke *nahi.',['w_sea_swim@dawn','w_sea_swim@dawn:b 2'],'drive','HAATH RUKE NAHI'),
('आठ घंटे चालीस मिनट,|और दोपहर|साढ़े बारह बजे|उसने किनारा छू लिया।','*8 *ghante *40 *minute,|aur *dopahar|*saadhe *12 *baje|usne *kinaara *chhoo liya.',['w_sea_lookout@dawn','w_sea_swim:c 2'],'hope','8 GHANTE 40'),
('अगले साल वो|श्रीलंका से भारत तक तैरी,|उनतीस kilometre,|तेरह घंटे दस मिनट।','Agle saal wo|*Sri *Lanka se *Bharat tak *tairi,|*29 *kilometre,|*13 *ghante *10 *minute.',['w_sea_ship@dawn:b','w_sea_fishaid@dawn 2'],'drive','SRI LANKA SE'),
('जो लोग कहते हैं|ये बच्चे नहीं कर सकते,|जिया ने उन्हें|लहरों पर|जवाब लिखकर दिया।','Jo log kehte hain|ye *bachche *nahi kar sakte,|*Jiya ne unhe|*lehron par|*jawab *likhkar diya.',['w_plain_salute@dawn','w_sea_flag@dawn 2'],'hope','JAWAB')],'sea',
'''Raat ke 3:50, kaala samudra, aur 12 saal ki Jiya Rai. 🌊🏊‍♀️

17 February 2021: Bandra-Worli Sea Link se Gateway of India, 36 kilometre, 8 ghante 40 minute. Nausena ke ek sailor ki beti, jise autism hai.

Sources: PIB (Defence), The Quint
Aakhri photo: PIB''','#JiyaRai #IndianNavy #Autism #SSB #NDA','w_sea_swim',('1699006',0,'Asli photo: Jiya Rai, 17 February 2021, Indian Navy / PIB'))

story('c17-oxygen','Khaali tanker ko hawai jahaaz mein kyun chadhaya?','Air Force C-17 and IL-76 fly empty oxygen tankers, April 2021','1713580','yourstory.com/socialstory/2021/04/iaf-airlifts-empty-oxygen-containers-filling-stations','From 22 to 23 April 2021 C-17 and IL-76 flew big empty oxygen tankers from the cities to filling stations; full ones came back by road or rail; doctors and nurses flown from Kochi, Mumbai, Vizag and Bangalore to Delhi.',
('तो ख़ाली tanker को|हवा में क्यों उड़ाया?','To *khaali *tanker ko|*hawa mein *kyun udaya?',['w_plain_loadplane@dusty','w_sea_flightj@dusty 2']),[
('अस्पतालों में|साँसें रुक रही थीं,|और वायुसेना|ख़ाली tanker को|जहाज़ में चढ़ा रही थी।','*Aspataalon mein|*saansein *ruk rahi thin,|aur *Vayusena|*khaali *tanker ko|*jahaaz mein chadha rahi thi.',['w_plain_hospital@dusty','w_plain_loadplane 2'],'danger','SAANSEIN'),
('April 2021,|Corona की दूसरी लहर,|हर शहर को|एक ही चीज़ चाहिए थी,|oxygen।','*April *2021,|*Corona ki *doosri *lehar,|*har *sheher ko|ek hi cheez chahiye thi,|*oxygen.',['w_hills_patient','w_plain_hospital@dusty:b 2'],'dark','OXYGEN'),
('Oxygen बन तो रही थी,|पर कारख़ाने|बहुत दूर थे,|और सड़क से|tanker को दिन लगते थे।','Oxygen *ban to rahi thi,|par *kaarkhaane|*bahut *door the,|aur *sadak se|tanker ko *din lagte the.',['w_hills_convoy@dusty','w_hills_convoy@dusty:b 2'],'danger','BAHUT DOOR'),
('भरा हुआ tanker|जहाज़ में ले जाना|ख़तरनाक था,|तो किसी ने कहा,|ख़ाली वाला उड़ाओ।','*Bhara hua tanker|jahaaz mein le jaana|*khatarnaak tha,|to kisi ne kaha,|*khaali *waala *udaao.',['w_sea_control','w_plain_brief@dusty 2'],'drive','KHAALI UDAAO'),
('C सत्रह का|पिछला दरवाज़ा खुला,|और पूरी की पूरी|गाड़ी|अंदर चली गई।','*C *17 ka|*pichhla *darwaza khula,|aur *poori ki *poori|*gaadi|*andar chali gayi.',['w_plain_loadplane:b','w_plain_loadplane@night:b 3'],'drive','POORI GAADI'),
('एक तरफ़ का सफ़र|दिनों से|घंटों में आ गया,|और tanker|भरकर सड़क से लौटा।','Ek taraf ka safar|*dinon se|*ghanton mein aa gaya,|aur *tanker|*bharkar sadak se lauta.',['w_sea_flightj','w_desert_landj 2'],'drive','DIN SE GHANTE'),
('साथ में|Kochi, Mumbai,|Vizag और Bangalore से|doctor और nurse भी|Delhi पहुँचाए गए।','Saath mein|*Kochi, *Mumbai,|*Vizag aur *Bangalore se|*doctor aur *nurse bhi|*Delhi pahunchaaye gaye.',['w_plain_landj@dawn','w_hills_checkup@dawn 2'],'hope','DOCTOR BHI'),
('उन दिनों|हर बचा हुआ घंटा|किसी एक इंसान की|साँस था।','Un dinon|*har *bacha hua *ghanta|kisi *ek *insaan ki|*saans tha.',['w_plain_landj@dawn:b','w_plain_flag@dawn 2'],'hope','EK SAANS')],'plain',
'''Khaali tanker ko hawai jahaaz mein kyun chadhaya gaya? Kyunki har ghanta kisi ki saans tha. ✈️

April 2021. Vayusena ke C-17 aur IL-76 khaali oxygen tanker ko filling station tak udaakar le gaye.

Sources: PIB (Defence), YourStory
Aakhri photo: Indian Air Force / PIB''','#IndianAirForce #C17 #Oxygen #SSB #AFCAT','w_plain_loadplane',('1713580',0,'Asli photo: oxygen tanker, April 2021, Indian Air Force / PIB'))

story('airavat-3898','Ek jungi jahaaz, aur us par 3898 cylinder','INS Airavat, Singapore to Visakhapatnam, 10 May 2021','1717452 1717476','ca.finance.yahoo.com/news/covid-19-ins-airavat-carrying-090535283.html','Operation Samudra Setu II; left Singapore 5 May 2021, reached Visakhapatnam 10 May with eight cryogenic oxygen tanks and 3,898 cylinders; one of nine ships; Trikand and Kolkata came the same day with oxygen from Qatar and Kuwait.',
('तो ये cylinder|कहाँ से आए?','To ye *cylinder|*kahan se aaye?',['w_sea_ship@dusty:b','w_sea_cargo@dawn 2']),[
('एक जंगी जहाज़,|पर उस पर|न बम,|न missile,|सिर्फ़ oxygen।','Ek *jungi *jahaaz,|par us par|*na *bam,|*na *missile,|*sirf *oxygen.',['w_sea_ship@rain','w_sea_lookout@rain 2'],'danger','SIRF OXYGEN'),
('May 2021,|देश के अस्पतालों में|oxygen ख़त्म हो रही थी,|और हर घंटा|भारी था।','*May *2021,|desh ke *aspataalon mein|*oxygen *khatm ho rahi thi,|aur *har *ghanta|*bhaari tha.',['w_plain_hospital','w_hills_patient 2'],'dark','MAY 2021'),
('नौसेना ने|नौ जहाज़|एक साथ निकाल दिए,|पूरब में भी,|पश्चिम में भी।','*Nausena ne|*9 *jahaaz|*ek *saath nikaal diye,|*poorab mein bhi,|*pashchim mein bhi.',['w_sea_control','w_sea_ship@dawn 2'],'drive','9 JAHAAZ'),
('ऐरावत पहुँचा|Singapore,|और पाँच May को|वहाँ से भरकर|निकल पड़ा।','*Airavat pahuncha|*Singapore,|aur *5 *May ko|wahan se *bharkar|*nikal pada.',['w_sea_cargo','w_sea_ship@night 2'],'drive','SINGAPORE'),
('उसके अंदर थे|oxygen के आठ बड़े tank,|और पूरे|तीन हज़ार आठ सौ अट्ठानवे|cylinder।','Uske andar the|oxygen ke *8 *bade *tank,|aur poore|*3898|*cylinder.',['w_sea_shipheli','w_sea_engine 2'],'drive','3898 CYLINDER'),
('पाँच दिन|बिना रुके,|खुले समुद्र में,|एक ही सोच के साथ,|जल्दी।','*5 *din|*bina *ruke,|*khule *samudra mein,|ek hi *soch ke saath,|*jaldi.',['w_sea_lookout','w_sea_flight@dawn 2'],'danger','5 DIN'),
('दस May,|ऐरावत Vizag पहुँचा,|और उसी दिन|दो और जहाज़|oxygen लेकर आए।','*10 *May,|*Airavat *Vizag pahuncha,|aur *usi din|*2 *aur *jahaaz|*oxygen lekar aaye.',['w_sea_ship@dawn:b','w_hills_convoy@dawn 2'],'hope','10 MAY'),
('जंग कोई भी हो,|नौसेना का काम|एक ही है,|अपने लोगों को बचाना।','*Jung *koi bhi ho,|*Nausena ka *kaam|*ek hi hai,|*apne *logon ko *bachana.',['w_sea_salute@dawn','w_sea_flag@dawn 2'],'hope','EK HI KAAM')],'sea',
'''Jungi jahaaz par missile nahi, 3898 oxygen cylinder the. ⚓

INS Airavat, 5 May 2021 ko Singapore se nikla, 10 May ko Vizag pahuncha. Operation Samudra Setu II.

Sources: PIB (Defence), Yahoo News / ANI
Aakhri photo: Indian Navy / PIB''','#IndianNavy #INSAiravat #SamudraSetu #SSB #NDA','w_sea_ship',('1717452',1,'Asli photo: INS Airavat, May 2021, Indian Navy / PIB'))

story('nellore-plant','6 saal se band plant, aur logon ko saans chahiye thi','Navy repairs oxygen plants at Nellore and Srikalahasti, May 2021','1719030','www.thestatesman.com/india/indian-navy-team-repairs-two-major-oxygen-plants-andhra-pradesh-1502967745.html','Team of Naval Dockyard Visakhapatnam under Commander Dipayan flown by Dornier; Nellore plant dead for six years, 400 jumbo cylinders a day, minus 186 degrees; Srikalahasti 16,000 litres a minute; about seven days; parts made in the dockyard; both ran on 16 May 2021.',
('तो छह साल से बंद|plant कैसे चला?','To *6 *saal se *band|*plant *kaise chala?',['w_sea_engine:b','w_plain_flight@dawn 2']),[
('देश को oxygen चाहिए थी,|और एक बड़ा|oxygen plant|छह साल से|बंद पड़ा था।','Desh ko *oxygen chahiye thi,|aur ek *bada|*oxygen *plant|*6 *saal se|*band pada tha.',['w_plain_hospital@dusty','w_sea_engine 2'],'danger','6 SAAL SE BAND'),
('May 2021,|Andhra Pradesh का Nellore,|अस्पताल भरे हुए थे,|और cylinder ख़ाली।','*May *2021,|Andhra Pradesh ka *Nellore,|*aspataal *bhare hue the,|aur *cylinder *khaali.',['w_plain_hospital@dusty:b','w_hills_patient 2'],'dark','NELLORE'),
('राज्य ने नौसेना से कहा,|क्या आप|इसे ज़िंदा|कर सकते हैं?','Rajya ne *Nausena se kaha,|kya aap|ise *zinda|*kar sakte hain?',['w_sea_control','w_sea_ship@dawn 2'],'still','ZINDA KARO'),
('जो लोग|जंगी जहाज़ ठीक करते हैं,|उन्हें Dornier में बिठाकर|वहाँ भेजा गया।','Jo log|*jungi *jahaaz *theek karte hain,|unhe *Dornier mein bithakar|*wahan bheja gaya.',['w_sea_flight','w_plain_land@dawn 2'],'drive','DORNIER SE'),
('Compressor खोला गया,|हर पुर्ज़ा साफ़ हुआ,|जो नहीं मिला|वो dockyard में|ख़ुद बनाया।','*Compressor *khola gaya,|*har *purza *saaf hua,|jo *nahi mila|wo *dockyard mein|*khud *banaaya.',['w_rock_engine@dusty','w_rock_engine:b 3'],'drive','HAR PURZA'),
('Oxygen बनाने के लिए|तापमान चाहिए था|माइनस एक सौ छियासी degree,|और सात दिन की मेहनत।','Oxygen banaane ke liye|*taapmaan chahiye tha|*minus *186 *degree,|aur *7 *din ki mehnat.',['w_plain_brief@night','w_plain_convoy@dusty 2'],'danger','-186 DEGREE'),
('सोलह May की सुबह,|machine चल पड़ी,|दिन में|चार सौ बड़े cylinder|भरने की ताक़त।','*16 *May ki *subah,|*machine *chal padi,|din mein|*400 *bade *cylinder|bharne ki *taaqat.',['w_plain_convoy@dawn','w_plain_hospital@dawn 2'],'hope','400 CYLINDER'),
('पास का दूसरा plant भी|उन्होंने ठीक किया,|और अस्पतालों को|साँस मिली।','*Paas ka *doosra plant bhi|unhone *theek kiya,|aur *aspataalon ko|*saans mili.',['w_plain_salute@dawn','w_plain_flag@dawn 2'],'hope','SAANS MILI')],'plain',
'''6 saal se band oxygen plant, aur Nausena ki ek team. 7 din mein machine chal padi. 🔧

May 2021, Nellore aur Srikalahasti, Andhra Pradesh. Naval Dockyard Visakhapatnam ki team.

Sources: PIB (Defence), The Statesman
Aakhri photo: Indian Navy / PIB''','#IndianNavy #Oxygen #AndhraPradesh #SSB #NDA','w_sea_engine',('1719030',0,'Asli photo: oxygen plant, May 2021, Indian Navy / PIB'))

story('kanchan-umlingla','Akeli ladki, ek motorcycle, aur 19,300 foot','Kanchan Ugursandi, solo ride to Umlingla, June to July 2021','1733451','www.tribuneindia.com/news/nation/kanchan-ugursandi-finishes-worlds-1st-solo-motorcycle-expedition-covering-18-himalayan-passes-279617','Flagged off in Delhi on 11 June 2021, ended 7 July 2021; 18 passes, 3,187 km, 25 days; first solo woman biker at Umlingla, 19,300 ft, road built by BRO; from Seraikela, Jharkhand.',
('तो वो अकेली|वहाँ तक कैसे पहुँची?','To wo *akeli|*wahan tak *kaise pahunchi?',['w_rock_bike@dusty','w_snow_bike:b 2']),[
('अकेली लड़की,|एक motorcycle,|और सामने|Himalaya के|अठारह दर्रे।','*Akeli *ladki,|*ek *motorcycle,|aur saamne|*Himalaya ke|*18 *darre.',['w_rock_bike','w_rock_flight@dawn 2'],'danger','18 DARRE'),
('ग्यारह June 2021,|Delhi से निकली|Kanchan,|Jharkhand के एक|छोटी सी जगह की बेटी।','*11 *June *2021,|*Delhi se nikli|*Kanchan,|*Jharkhand ke ek|*chhoti si *jagah ki beti.',['w_plain_bike@dawn','w_plain_village@dawn 2'],'still','KANCHAN'),
('मनाली पार हुआ,|फिर लेह,|और हर दर्रे पर|हवा|थोड़ी और कम।','*Manali paar hua,|phir *Leh,|aur *har *darre par|*hawa|thodi aur *kam.',['w_hills_bike','w_hills_bike:c 2'],'drive','HAWA KAM'),
('मौसम|हर थोड़ी देर में बदलता,|कभी धूप,|कभी बर्फ़,|और मदद बहुत दूर।','*Mausam|*har thodi der mein *badalta,|kabhi *dhoop,|kabhi *barf,|aur *madad bahut *door.',['w_snow_bike@storm','w_snow_snowcars@dusty 2'],'danger','KABHI BARF'),
('जिन सड़कों पर वो चल रही थी,|उन्हें BRO ने बनाया,|पहाड़ काटकर,|सालों में।','Jin *sadkon par wo chal rahi thi,|unhe *BRO ne banaaya,|*pahaad *kaatkar,|*saalon mein.',['w_rock_convoy@dusty','w_snow_plough 3'],'still','BRO KI SADAK'),
('और फिर|उमलिंग ला,|उन्नीस हज़ार तीन सौ foot,|तब दुनिया की|सबसे ऊँची सड़क।','Aur phir|*Umling *La,|*19,300 *foot,|tab *duniya ki|*sabse *oonchi *sadak.',['w_rock_bike@dawn:b','w_snow_flight@dawn 2'],'drive','19,300 FOOT'),
('वहाँ पहुँचने वाली|वो पहली|अकेली महिला rider बनी,|और उसने|तिरंगा फहराया।','Wahan pahunchne waali|wo *pehli|*akeli *mahila *rider bani,|aur usne|*tiranga *phehraaya.',['w_rock_flag@dawn','w_rock_flag 2'],'hope','PEHLI RIDER'),
('पच्चीस दिन,|तीन हज़ार|एक सौ सत्तासी kilometre,|और साथ में|सिर्फ़ हौसला।','*25 *din,|*3187|*kilometre,|aur saath mein|*sirf *hausla.',['w_hills_bike@dawn','w_rock_people@dawn 2'],'hope','3187 KM')],'rock',
'''Akeli ladki, ek motorcycle, 18 darre, 3187 kilometre, 25 din. 🏍️🏔️

July 2021. Jharkhand ki Kanchan Ugursandi Umling La (19,300 foot) pahunchne waali pehli akeli mahila biker bani. Sadak: BRO.

Sources: PIB (Defence), The Tribune
Aakhri photo: BRO / PIB''','#UmlingLa #BRO #WomenRiders #SSB #NDA','w_rock_bike',('1733451',0,'Asli photo: Kanchan Ugursandi, July 2021, BRO / PIB'))

story('varsha-21','Nadi ne pul tod diye, aur gaon tapu ban gaye','Operation Varsha 21, Gwalior and Chambal floods, August 2021','1743078','thestatesman.com/india/army-mobilised-rescue-ops-mp-700-evacuated-1502990916.html','3 August 2021; Gwalior, Sheopur, Shivpuri, Datia, Bhind; four columns, about 80 men of Sudarshan Chakra Corps, there within two hours; 150 saved by the morning of 4 August, then 250 more; nine columns later, more than 700 moved to safety.',
('तो इन गाँवों तक|कौन पहुँचा?','To in *gaon tak|*kaun pahuncha?',['w_flood_gorge@rain','w_flood_boat@dusty 2']),[
('पुल टूट गए,|सड़कें बह गईं,|और पूरे के पूरे गाँव|पानी के बीच|टापू बन गए।','*Pul *toot gaye,|*sadkein *bah gayin,|aur poore ke poore *gaon|*paani ke beech|*taapu ban gaye.',['w_flood_gorge@rain:b','w_flood_flood@rain 2'],'danger','GAON TAAPU'),
('तीन August 2021,|Madhya Pradesh,|Gwalior और Chambal का इलाक़ा,|नदियाँ उफ़ान पर थीं।','*3 *August *2021,|*Madhya *Pradesh,|*Gwalior aur *Chambal ka ilaaqa,|*nadiyan *ufaan par thin.',['w_flood_flood@dusty','w_flood_street@rain 2'],'dark','CHAMBAL'),
('सेना को ख़बर मिली,|और दो घंटे के अंदर|अस्सी जवान|पानी तक|पहुँच चुके थे।','*Sena ko khabar mili,|aur *2 *ghante ke andar|*80 *jawan|*paani *tak|*pahunch *chuke the.',['w_sea_control','w_plain_convoy@rain 2'],'drive','2 GHANTE'),
('नाम रखा गया|Operation वर्षा,|और काम|रात में ही|शुरू हो गया।','Naam rakha gaya|*Operation *Varsha,|aur *kaam|*raat mein hi|*shuru ho gaya.',['w_flood_boat@night','w_flood_boat@night:b 2'],'drive','OP VARSHA'),
('अँधेरा,|तेज़ धारा,|और छतों पर|मदद माँगते|लोग।','*Andhera,|*tez *dhaara,|aur *chhaton par|*madad *maangte|*log.',['w_flood_stranded@night','w_flood_stranded@blue:b 2'],'danger','ANDHERA'),
('जवान हर गाँव गए,|आख़िरी वाले तक,|और सुबह होते होते|डेढ़ सौ लोग|बाहर थे।','*Jawan *har *gaon gaye,|*aakhri waale tak,|aur *subah hote hote|*150 *log|*bahar the.',['w_flood_boat@dawn','w_flood_choppers@dawn 2'],'hope','150 LOG'),
('फिर ढाई सौ और,|और उनके साथ|ग़रीब किसानों के|जानवर भी।','Phir *250 *aur,|aur unke saath|*gareeb *kisaanon ke|*jaanwar bhi.',['w_flood_airlift@dawn','w_hills_langar@dawn 2'],'hope','250 AUR'),
('कुछ ही दिनों में|सात सौ से ज़्यादा लोग|सुरक्षित थे,|और doctor|उनके बीच थे।','Kuchh hi dinon mein|*700 se *zyada *log|*surakshit the,|aur *doctor|unke *beech the.',['w_plain_hospital@dawn','w_plain_flag@dawn 2'],'hope','700 SE ZYADA')],'flood',
'''Pul bah gaye, gaon taapu ban gaye. 2 ghante mein Sena wahan thi. 🌊

August 2021, Gwalior-Chambal, Madhya Pradesh. Operation Varsha 21: 700 se zyada log surakshit.

Sources: PIB (Defence), The Statesman
Aakhri photo: Indian Army / PIB''','#IndianArmy #MadhyaPradesh #FloodRelief #SSB #NDA','w_flood_boat',('1743078',0,'Asli photo: Madhya Pradesh, August 2021, Indian Army / PIB'))

story('vikrant-pehla','262 metre ka jahaaz, aur wo pehli baar samudra mein','Maiden sea voyage of aircraft carrier Vikrant, 4 to 8 August 2021','1743815','www.theweek.in/news/india/2021/08/08/made-in-india-aircraft-carrier-vikrant-returns-from-maiden-sea-voyage.html','262 m long, 62 m wide, 59 m high; 14 decks; more than 2,300 compartments for about 1,700 people; more than 76 percent indigenous; built at Cochin Shipyard; out on 4 August 2021, back on 8 August; commissioned 2 September 2022.',
('तो क्या ये जहाज़|समुद्र में चल पाया?','To kya ye *jahaaz|samudra mein *chal *paaya?',['w_sea_newcarrier@rain','w_sea_lookout@dusty 2']),[
('दो football मैदान|से भी लंबा जहाज़,|और इसे|भारत ने|ख़ुद बनाया था।','*2 *football *maidan|se bhi *lamba *jahaaz,|aur ise|*Bharat ne|*khud *banaaya tha.',['w_sea_newcarrier','w_sea_newcarrier:c 2'],'danger','262 METRE'),
('चार August 2021,|Kochi का समुद्र,|और पहली बार|Vikrant|अपने दम पर निकला।','*4 *August *2021,|*Kochi ka samudra,|aur *pehli *baar|*Vikrant|*apne *dam par nikla.',['w_sea_newcarrier@dawn','w_sea_ship@dawn 2'],'dark','VIKRANT'),
('ये जहाज़ नहीं,|एक तैरता हुआ शहर है,|चौदह मंज़िलें,|और दो हज़ार तीन सौ|से ज़्यादा कमरे।','Ye jahaaz *nahi,|ek *tairta hua *sheher hai,|*14 *manzilein,|aur *2300|se zyada *kamre.',['w_sea_newcarrier:b','w_sea_salute 2'],'still','14 MANZILEIN'),
('यहाँ|क़रीब सत्रह सौ लोग रहेंगे,|और इसकी छत से|लड़ाकू जहाज़|उड़ेंगे।','Yahan|kareeb *1700 *log rahenge,|aur iski *chhat se|*ladaaku *jahaaz|*udenge.',['w_sea_skijump','w_sea_carrier 2'],'drive','1700 LOG'),
('पर उससे पहले|हर machine की परीक्षा थी,|engine,|बिजली,|सब कुछ।','Par usse pehle|*har *machine ki *pareeksha thi,|*engine,|*bijli,|*sab *kuchh.',['w_sea_engine','w_sea_engine:b 3'],'danger','PAREEKSHA'),
('पाँच दिन|समुद्र में|उसे परखा गया,|और हर जाँच|ठीक निकली।','*5 *din|*samudra mein|use *parkha gaya,|aur *har *jaanch|*theek nikli.',['w_sea_control','w_sea_newcarrier@dusty:b 2'],'drive','5 DIN'),
('आठ August को|वो घर लौटा,|और ऐसे जहाज़|बनाने वाले|कुछ ही देश हैं।','*8 *August ko|wo *ghar lauta,|aur aise *jahaaz|banaane waale|*kuchh *hi *desh hain.',['w_sea_newcarrier@dawn:b','w_sea_shipheli@dawn 2'],'hope','KUCHH HI DESH'),
('अगले साल वो|नौसेना में शामिल हुआ,|और नाम रहा वही,|INS Vikrant।','Agle saal wo|*Nausena mein *shaamil hua,|aur *naam raha *wahi,|INS *Vikrant.',['w_sea_carrier@dawn:c','w_sea_flag@dawn 2'],'hope','INS VIKRANT')],'sea',
'''262 metre, 14 manzil, 2300 se zyada kamre, aur Bharat ne khud banaya. ⚓🇮🇳

4 se 8 August 2021: aircraft carrier Vikrant ki pehli samudri yatra, Kochi.

Sources: PIB (Defence), The Week
Aakhri photo: Indian Navy / PIB''','#INSVikrant #IndianNavy #MakeInIndia #SSB #NDA','w_sea_newcarrier',('1743815',0,'Asli photo: Vikrant, August 2021, Indian Navy / PIB'))
