"""fourth batch, same short form as make_batch1.py; facts from official PIB releases plus a second report, real PIB photo at the end"""
import make_batch1 as m
B='https://';P=B+'pib.gov.in/PressReleasePage.aspx?PRID=';story=m.story
m.ASK.update({
 'deoghar-ropeway':('तो इतनी ऊँचाई से|उन्हें कैसे बचाया गया?','To itni *oonchai se|unhe *kaise bachaya gaya?',['w_hills_ropeway:c','w_hills_ropeway@dawn 2']),
 'sumitra-36':('तो एक ही जहाज़ ने|दो बार ये कैसे किया?','To *ek hi jahaaz ne|*do *baar ye kaise kiya?',['w_sea_shipheli','w_sea_raid 2']),
 'barge-p305':('तो Navy ने उन्हें|लहरों के बीच कैसे ढूँढा?','To *Navy ne unhe|lehron ke beech *kaise dhoondha?',['w_sea_ship@storm','w_sea_overboard@night:b 2']),
 'heilan-star':('तो बीच समुद्र से|उन्हें hospital कैसे पहुँचाया गया?','To beech *samudra se|unhe hospital *kaise pahunchaya gaya?',['w_sea_shipwinch:b','w_sea_shipheli@dawn 2']),
 'wanhai-tow':('तो उस जलते जहाज़ को|किनारे से दूर कैसे खींचा गया?','To us *jalte jahaaz ko|kinaare se *door *kaise kheencha gaya?',['w_sea_fireship:c','w_sea_shipwinch 2']),
 'yicheng-fire':('तो तेल के जहाज़ की|आग कैसे बुझाई गई?','To *tel ke jahaaz ki|*aag *kaise bujhayi gayi?',['w_sea_firehose','w_sea_fireship:c 2']),
 'genco-drone':('तो उस रात|Navy वहाँ कैसे पहुँची?','To us *raat|*Navy wahan *kaise pahunchi?',['w_sea_ship@night','w_sea_fireship@night:c 2']),
 'mangalam-16':('तो सोलह लोगों को|वहाँ से कैसे निकाला गया?','To *16 logon ko|wahan se *kaise nikala gaya?',['w_sea_shipwinch@rain:b','w_sea_shipheli@rain 2']),
 'nathula-snow':('तो इतने लोगों को|उस बर्फ़ से कैसे निकाला गया?','To itne logon ko|us *baraf se *kaise nikala gaya?',['w_snow_snowcars:b','w_snow_march@storm 2']),
 'lakhi-chhat':('तो Army उन तक|कैसे पहुँची?','To *Army un tak|*kaise pahunchi?',['w_flood_choppers','w_flood_flood 2']),
 'punjab-winch':('तो जवानों को|बचाने कौन आया?','To *jawanon ko|bachane *kaun aaya?',['w_flood_choppers:b','w_flood_flood:b 2']),
 'alhamid-dhow':('तो इन तेरह लोगों को|किसने बचाया?','To in *13 logon ko|*kisne bachaya?',['w_sea_patrol','w_sea_shipheli@dawn:b 2']),
 'himalay-boat':('तो डूबती हुई boat को|कैसे बचाया गया?','To *doobti hui boat ko|*kaise bachaya gaya?',['w_sea_fishboat@night','w_sea_ship@night:b 2'])})
story('deoghar-ropeway','400 feet upar latki trolley, andar log','Trikut ropeway rescue, Deoghar, 10 to 12 April 2022',[P+'1816092',B+'theprint.in/india/winds-narrow-gorge-unsteady-trolleys-why-jharkhand-ropeway-rescue-turned-into-44-hr-mission/913890'],'35 people were winched by the IAF (PIB); more than 76 were trapped, over 44 hours, up to 400 feet (ThePrint). Two people died during the rescue: said plainly.',[
('चार सौ feet ऊपर|एक trolley लटकी थी,|और उसके अंदर|लोग फँसे हुए थे।','*400 *feet upar|ek *trolley latki thi,|aur uske andar|log *phanse hue the.',['w_hills_ropeway','w_hills_ropeway:b 3'],'danger','400 FEET'),
('ये है दस April 2022,|Jharkhand का Deoghar,|जहाँ Trikut पहाड़ की ropeway|चलते चलते रुक गई।','Ye hai 10 April 2022,|Jharkhand ka *Deoghar,|jahan Trikut pahaad ki *ropeway|chalte chalte *ruk gayi.',['w_hills_ropeway@dawn:c','w_hills_people 3'],'dark','DEOGHAR'),
('सत्तर से ज़्यादा लोग|हवा में अटके थे,|कुछ को नीचे से निकाल लिया गया,|पर बीच वाली trolley तक|कोई नहीं पहुँच सकता था।','*70 se zyada log|hawa mein *atke the,|kuch ko neeche se nikaal liya gaya,|par beech wali trolley tak|koi *nahi pahunch sakta tha.',['w_hills_ropeway:b','w_hills_ropeway:c 3'],'danger'),
('तब Air Force के helicopter आए,|और साथ में आए|पाँच Garud commando।','Tab *Air *Force ke helicopter aaye,|aur saath mein aaye|*5 *Garud *commando.',['w_hills_choppers','w_hills_brief 2'],'drive','5 GARUD'),
('Commando रस्सी से लटककर|trolley तक पहुँचे,|और एक एक इंसान को बाँधकर|ऊपर helicopter में खींचा गया।','Commando *rassi se latak kar|trolley tak pahunche,|aur *ek *ek insaan ko baandh kar|upar helicopter mein kheencha gaya.',['w_hills_ropeway:b','w_hills_ropeway 3'],'drive'),
('तेज़ हवा थी,|नीचे गहरी खाई थी,|और छोटे बच्चों को|commando ख़ुद|गोद में लेकर गए।','*Tez *hawa thi,|neeche gehri *khaai thi,|aur chhote *bachchon ko|commando *khud|god mein lekar gaye.',['w_hills_ropeway@dawn','w_hills_ropeway@dawn:b 3'],'danger'),
('दो लोगों को|बचाया नहीं जा सका,|और इसका दुख|Air Force ने भी जताया।','*Do logon ko|bachaya *nahi ja saka,|aur iska *dukh|Air Force ne bhi jataya.',['w_hills_salute@dawn'],'sad'),
('पर दो दिन में|पैंतीस लोग|उस ऊँचाई से|ज़िंदा वापस आए।','Par *do *din mein|*35 *log|us oonchai se|*zinda wapas aaye.',['w_hills_ropeway:c'],'hope','35 LOG')],'hills',
'''400 feet upar latki trolley, andar log, aur neeche khaai. 🇮🇳🚁

April 2022, Trikut ropeway, Deoghar. Air Force ke 5 Garud commando rassi se latak kar trolley tak pahunche. 26 ghante se zyada ki udaan, 35 log bachaye gaye. Do log nahi bach sake. 🙏

Sources: PIB (Ministry of Defence), ThePrint
Aakhri photo: Indian Air Force / PIB''','#Deoghar #GarudCommando #IndianAirForce #SSB #AFCAT','w_hills_ropeway:b',('1816092',0,'Asli photo: Trikut ropeway, Deoghar, April 2022, IAF / PIB'))
story('sumitra-36','Ek jahaaz, 36 ghante, do hijack boat','INS Sumitra, 28 to 29 January 2024',[P+'2000473',B+'www.dawn.com/news/1809913/indian-navy-rescues-19-pakistanis-from-somali-pirates'],'Both reports: Iman (17 Iranians), then Al Naeemi (19 Pakistanis, 11 pirates), under 36 hours, about 850 nautical miles west of Kochi.',[
('एक जहाज़,|छत्तीस घंटे,|और समुद्री लुटेरों से|छुड़ाई गईं दो boats।','*Ek jahaaz,|*36 *ghante,|aur samudri *luteron se|chhudayi gayi *do *boats.',['w_sea_raid','w_sea_custody 3'],'danger','36 GHANTE'),
('ये है January 2024,|Kochi से करीब|पंद्रह सौ kilometer दूर,|Somalia के पास का समुद्र।','Ye hai *January 2024,|Kochi se kareeb|*1500 *kilometer door,|*Somalia ke paas ka samudra.',['w_sea_ship','w_sea_patrol 3'],'dark','SOMALIA'),
('पहले ख़बर आई|कि Iman नाम की fishing boat पर|लुटेरे चढ़ गए हैं,|और उसमें सत्रह Irani फँसे हैं।','Pehle khabar aayi|ki *Iman naam ki fishing boat par|*lutere chadh gaye hain,|aur usme *17 *Irani phanse hain.',['w_sea_fishboat@dusty','w_sea_custody:b 3'],'danger'),
('INS Sumitra ने उसे घेर लिया,|और सुबह होने से पहले|सब लोग|सुरक्षित थे।','*INS *Sumitra ne use *gher liya,|aur subah hone se pehle|sab log|*surakshit the.',['w_sea_shipheli@night','w_sea_raid@night 2'],'drive','INS SUMITRA'),
('पर कुछ ही घंटों में|दूसरी ख़बर आ गई,|एक और boat,|Al Naeemi,|और ग्यारह लुटेरे।','Par kuch hi ghanton mein|*doosri khabar aa gayi,|ek aur boat,|*Al *Naeemi,|aur *11 *lutere.',['w_sea_ship:b','w_sea_fishboat@dawn 3'],'danger','11 LUTERE'),
('इस पर उन्नीस|Pakistani मछुआरे थे,|और Navy ने फिर|एक पल भी नहीं सोचा।','Is par *19|*Pakistani machhuare the,|aur Navy ne phir|ek pal bhi *nahi socha.',['w_sea_fishboat@dawn:b','w_sea_ship@dawn 3'],'still'),
('Helicopter ऊपर से,|commando boats से,|और लुटेरों को|हार माननी पड़ी।','*Helicopter upar se,|*commando boats se,|aur luteron ko|*haar maanni padi.',['w_sea_shipheli@dawn:b','w_sea_raid@dawn 2'],'drive'),
('छत्तीस लोग,|दो देशों के,|और उन्हें बचाने वाली|एक Indian Navy।','*36 *log,|*do deshon ke,|aur unhe bachane wali|ek *Indian *Navy.',['w_sea_custody'],'hope','36 LOG')],'sea',
'''Ek jahaaz. 36 ghante. Do hijack boats. 🇮🇳⚓

January 2024, Somalia ke paas. INS Sumitra ne pehle 17 Irani, phir 19 Pakistani machhuaron ko samudri luteron se chhudaya.

Sources: PIB (Ministry of Defence), Dawn
Aakhri photo: Indian Navy / PIB''','#INSSumitra #IndianNavy #MARCOS #SSB #CDS','w_sea_raid:b',('2000473',2,'Asli photo: FV Al Naeemi, January 2024, Indian Navy / PIB'))
story('barge-p305','Raat bhar samudra mein, haath pakad kar','Barge P-305 rescue, Cyclone Tauktae, 17 to 19 May 2021',[P+'1719721',B+'pib.gov.in/PressReleasePage.aspx?PRID=1720055',B+'www.deccanherald.com/india/i-had-not-thought-i-would-survive-rescued-workmen-of-p305-barge-recall-horror-in-sea-amid-cyclone-tauktae-987555.html'],'Numbers on board differ (261 or 273), so none is given. 186 from the barge were rescued (PIB, 19 May). Many died: said plainly. Waves up to 10 m and 7 to 12 hours in the water are from survivors (Deccan Herald / PTI).',[
('रात का समय,|दस meter ऊँची लहरें,|और समुद्र में तैरते|सैकड़ों लोग।','*Raat ka samay,|*10 *meter oonchi lehren,|aur samudra mein tairte|*sainkdon log.',['w_sea_overboard@night','w_sea_overboard@night:b 3'],'danger','10 METER'),
('सत्रह May 2021,|Mumbai के पास|Tauktae तूफ़ान आया,|और P-305 नाम की|एक barge डूबने लगी।','17 May 2021,|*Mumbai ke paas|*Tauktae toofan aaya,|aur *P-305 naam ki|ek barge *doobne lagi.',['w_sea_ship@storm','w_sea_ship@storm:b 4'],'dark','MUMBAI 2021'),
('उस पर तेल के काम में लगे|मज़दूर रहते थे,|और जब barge डूबी,|तो उन्हें|पानी में कूदना पड़ा।','Us par tel ke kaam mein lage|*mazdoor rehte the,|aur jab barge doobi,|to unhe|paani mein *koodna pada.',['w_sea_overboard@blue:b','w_sea_overboard@blue 3'],'sad'),
('कुछ लोग|सात से आठ घंटे तैरते रहे,|और कुछ|पूरी रात।','Kuch log|*7 *se *8 ghante tairte rahe,|aur kuch|*poori *raat.',['w_sea_overboard@night'],'still','POORI RAAT'),
('पर उसी तूफ़ान में|INS Kochi और INS Kolkata|उनकी तरफ़ बढ़ रहे थे।','Par usi *toofan mein|*INS *Kochi aur *INS *Kolkata|unki taraf badh rahe the.',['w_sea_ship@night','w_sea_ship@night:b 2'],'drive','INS KOCHI'),
('जहाज़ इतने हिल रहे थे|कि लोगों को|एक एक करके|ऊपर खींचना पड़ा।','Jahaaz itne *hil rahe the|ki logon ko|*ek *ek karke|upar *kheenchna pada.',['w_sea_shipheli@storm','w_sea_overboard@blue:b 2'],'danger'),
('बहुत से लोग|वापस नहीं लौटे,|और Navy कई दिन|उन्हें ढूँढती रही।','Bahut se log|*wapas *nahi laute,|aur Navy kai din|unhe *dhoondhti rahi.',['w_sea_patrol@storm'],'sad'),
('पर उस barge से|एक सौ छियासी लोग|ज़िंदा बचाए गए,|और उन्होंने कहा,|हम Navy की वजह से ज़िंदा हैं।','Par us barge se|*186 *log|*zinda bachaye gaye,|aur unhone kaha,|hum *Navy ki wajah se zinda hain.',['w_sea_salute@dawn'],'hope','186 LOG')],'sea',
'''Raat. 10 meter oonchi lehren. Aur samudra mein tairte sainkdon log. 🌊⚓

May 2021, Cyclone Tauktae. Barge P-305 Mumbai ke paas doob gayi. INS Kochi, INS Kolkata aur Navy ke helicopter ne 186 logon ko zinda bacha liya. Jo nahi laute, unhe naman. 🙏

Sources: PIB (Ministry of Defence), Deccan Herald / PTI
Aakhri photo: Indian Navy / PIB''','#INSKochi #CycloneTauktae #IndianNavy #SSB #NDA','w_sea_overboard@night:b',('1719721',0,'Asli photo: Cyclone Tauktae rescue, May 2021, Indian Navy / PIB'))
story('heilan-star','Jahaaz par dhamaka, 400 km door hospital','MV Heilan Star medevac, 21 March 2025',[P+'2113906',B+'www.marineinsight.com/deadly-explosion-onboard-bulk-carrier-off-goa-injures-3-kills-1-crew-member/'],'230 nautical miles = 426 km. One crew member had already died before help came (both reports).',[
('जहाज़ पर धमाका हुआ,|चार लोग बुरी तरह जल गए,|और सबसे पास का किनारा|चार सौ kilometer दूर था।','Jahaaz par *dhamaka hua,|*4 log buri tarah *jal gaye,|aur sabse paas ka kinaara|*400 *kilometer door tha.',['w_sea_fireship','w_sea_shipwinch 3'],'danger','400 KM DOOR'),
('ये है March 2025|की एक रात,|और Goa से दूर|Heilan Star नाम का|एक cargo जहाज़।','Ye hai *March 2025|ki ek raat,|aur *Goa se door|*Heilan *Star naam ka|ek cargo jahaaz.',['w_sea_fireship@night:c','w_sea_fireship@night:b 3'],'dark','GOA 2025'),
('Coast Guard को ख़बर मिली,|उन्होंने Navy को बताया,|और मदद के लिए|भेजा गया|INS Vikrant।','*Coast *Guard ko khabar mili,|unhone *Navy ko bataya,|aur *madad ke liye|bheja gaya|*INS *Vikrant.',['w_sea_ship@night','w_sea_ship@night:b 3'],'drive','INS VIKRANT'),
('INS Vikrant,|यानी हमारा अपना|aircraft carrier,|अपना रास्ता बदलकर|उनकी तरफ़ मुड़ गया।','INS Vikrant,|yaani hamara apna|*aircraft *carrier,|apna *raasta badal kar|unki taraf mud gaya.',['w_sea_ship@dawn'],'drive'),
('सुबह की पहली रोशनी में|Sea King helicopter उड़ा,|और हिलते हुए जहाज़ के|ठीक ऊपर रुक गया।','Subah ki *pehli *roshni mein|*Sea *King helicopter uda,|aur hilte hue jahaaz ke|theek *upar ruk gaya.',['w_sea_shipheli@dawn','w_sea_shipwinch@dawn 3'],'drive','SEA KING'),
('एक साथी|पहले ही जान गँवा चुका था,|पर बाकी तीन को|रस्सी से ऊपर खींचा गया।','Ek saathi|pehle hi *jaan gawa chuka tha,|par baaki *teen ko|*rassi se upar kheencha gaya.',['w_sea_shipwinch@dawn:b','w_sea_shipwinch@dawn 3'],'sad'),
('दो China के थे|और एक Indonesia का,|पर उस दिन|वो बस इंसान थे।','*Do *China ke the|aur ek *Indonesia ka,|par us din|wo bas *insaan the.',['w_sea_shipwinch:b'],'still'),
('Helicopter सीधे Goa उतरा,|और तीनों|hospital पहुँच गए।','Helicopter seedhe *Goa utra,|aur *teenon|*hospital pahunch gaye.',['w_plain_heliland@dawn:b'],'hope')],'sea',
'''Jahaaz par dhamaka, 4 log jal gaye, aur kinaara 400 km door. 🇮🇳🚁

March 2025, Goa se door MV Heilan Star. INS Vikrant ne raasta badla, aur Sea King helicopter ne teen logon ko winch se uthakar hospital pahunchaya. Ek saathi ko nahi bachaya ja saka.

Sources: PIB (Ministry of Defence), Marine Insight
Aakhri photo: Indian Navy / PIB''','#INSVikrant #IndianNavy #SeaKing #SSB #CDS','w_sea_shipwinch:b',('2113906',0,'Asli photo: Medevac, INS Hansa, Goa, March 2025, Indian Navy / PIB'))
story('wanhai-tow','Jalta jahaaz Kerala ki taraf beh raha tha','MV Wan Hai 503, 9 to 14 June 2025',[P+'2136309',P+'2136319',B+'www.tribuneindia.com/news/india/burning-merchant-vessel-towed-away-from-kerala-coast-in-high-risk-operation',B+'www.tribuneindia.com/news/india/ins-surat-rescues-18-from-blaze-hit-singapore-flagged-container-ship-off-kerala-coast'],'18 of 22 crew rescued; 4 were missing. 600 m tow rope. The script does not say the ship was finally safe, only that it was pulled away.',[
('आग से जलता हुआ|एक बड़ा जहाज़|सीधे Kerala के किनारे|की तरफ़ बह रहा था।','*Aag se jalta hua|ek bada *jahaaz|seedhe *Kerala ke kinaare|ki taraf *beh raha tha.',['w_sea_fireship','w_sea_fireship:b 3'],'danger','JALTA JAHAAZ'),
('ये है June 2025,|जहाज़ का नाम|Wan Hai 503,|और उस पर भरे हुए container।','Ye hai *June 2025,|jahaaz ka naam|*Wan *Hai *503,|aur us par bhare hue *container.',['w_sea_fireship:c','w_sea_fireship@dusty 3'],'dark','WAN HAI 503'),
('बाईस में से|अठारह लोगों को|बचा लिया गया,|पर चार लापता थे,|और आग बुझ नहीं रही थी।','*22 mein se|*18 logon ko|bacha liya gaya,|par *char *laapata the,|aur aag *bujh nahi rahi thi.',['w_sea_ferry','w_sea_firehose 4'],'sad','18 LOG'),
('Coast Guard कई दिन तक|उसे किनारे से दूर रोके रही,|फिर मौसम बिगड़ा,|और हवा उसे|वापस धकेलने लगी।','*Coast *Guard kai din tak|use kinaare se door roke rahi,|phir *mausam bigda,|aur *hawa use|wapas *dhakelne lagi.',['w_sea_ship@storm','w_sea_fireship@storm 3'],'danger'),
('अब एक ही रास्ता था,|जलते जहाज़ पर|किसी को उतरना होगा,|और रस्सी बाँधनी होगी।','Ab *ek *hi raasta tha,|*jalte jahaaz par|kisi ko *utarna hoga,|aur *rassi baandhni hogi.',['w_sea_fireship:b'],'still','EK HI RAASTA'),
('Kochi से Navy का|Sea King helicopter उड़ा,|और धुएँ के बीच|team को|deck पर उतार दिया।','Kochi se Navy ka|*Sea *King helicopter uda,|aur *dhuen ke beech|team ko|*deck par utaar diya.',['w_sea_shipheli@storm','w_sea_shipwinch@storm:b 3'],'drive','SEA KING'),
('छह सौ meter लंबी रस्सी|एक ताक़तवर tug से जोड़ी गई,|और फिर helicopter|team को वापस ले आया।','*600 *meter lambi rassi|ek taaqatwar *tug se jodi gayi,|aur phir helicopter|team ko *wapas le aaya.',['w_sea_shipwinch@storm','w_sea_ship 2'],'drive','600 METER'),
('और वो जलता हुआ जहाज़|धीरे धीरे|हमारे किनारे से|दूर जाने लगा।','Aur wo *jalta hua jahaaz|dheere dheere|hamare *kinaare se|*door jaane laga.',['w_sea_fireship:c'],'hope')],'sea',
'''Jalta hua jahaaz, aur woh seedhe Kerala ke kinaare ki taraf beh raha tha. 🔥🚢

June 2025, MV Wan Hai 503. Navy ke Sea King helicopter ne team ko jalte jahaaz par utaara, 600 meter ki rassi jodi gayi, aur use kinaare se door kheencha gaya. Coast Guard, Navy aur Air Force ne saath kaam kiya.

Sources: PIB (Ministry of Defence), The Tribune
Aakhri photo: Indian Navy / PIB''','#IndianNavy #IndianCoastGuard #Kerala #SSB #CDS','w_sea_fireship:b',('2136309',2,'Asli photo: MV Wan Hai 503, June 2025, Indian Navy / PIB'))
story('yicheng-fire','Tel ka jahaaz, engine room mein aag','MT Yi Cheng 6, 29 June 2025',[P+'2141085',B+'maritime-executive.com/article/indian-navy-responds-to-fire-on-tanker-off-oman'],'14 Indian crew; seven moved to INS Tabar; 6 firefighters first, then 13 more.',[
('तेल ढोने वाला जहाज़,|engine room में आग,|और उस पर|चौदह Indian।','*Tel dhone wala jahaaz,|*engine *room mein *aag,|aur us par|*14 *Indian.',['w_sea_fireship@dusty','w_sea_firehose 2'],'danger','14 INDIAN'),
('उनतीस June 2025 की सुबह,|Yi Cheng 6 नाम के tanker से|एक आवाज़ आई,|Mayday, Mayday।','29 June 2025 ki subah,|*Yi *Cheng *6 naam ke tanker se|ek awaaz aayi,|*Mayday, *Mayday.',['w_sea_fireship@dawn:c','w_sea_fireship@dawn 3'],'dark','MAYDAY'),
('जहाज़ बिना power के|बह रहा था,|और उसी समुद्र में|Indian Navy का|INS Tabar मौजूद था।','Jahaaz bina *power ke|beh raha tha,|aur usi samudra mein|Indian Navy ka|*INS *Tabar maujood tha.',['w_sea_fireship:b','w_sea_ship 3'],'drive','INS TABAR'),
('Tabar पूरी speed से पहुँचा,|और सबसे पहले|सात लोगों को|boat से निकाल लिया गया।','Tabar *poori *speed se pahuncha,|aur sabse pehle|*saat logon ko|*boat se nikaal liya gaya.',['w_sea_ship@dawn:b','w_sea_ferry 2'],'drive','7 LOG'),
('पर captain और बाकी लोग|जहाज़ पर ही रुके,|क्योंकि आग|अभी बाकी थी।','Par *captain aur baaki log|jahaaz par hi *ruke,|kyunki *aag|abhi baaki thi.',['w_sea_firehose:b'],'still'),
('Navy के छह जवान|आग बुझाने उतरे,|फिर तेरह और आए,|धुआँ, गर्मी,|और पैरों के नीचे तेल का जहाज़।','Navy ke *6 jawan|aag bujhane utre,|phir *13 *aur aaye,|dhuan, garmi,|aur pairon ke neeche *tel ka jahaaz.',['w_sea_firehose','w_sea_firehose@dusty:b 3'],'danger','6 + 13'),
('घंटों की मेहनत के बाद|आग काबू में आ गई,|और चौदह के चौदह|सुरक्षित थे।','*Ghanton ki mehnat ke baad|aag *kaabu mein aa gayi,|aur *14 *ke *14|*surakshit the.',['w_sea_salute@dawn'],'hope','14 KE 14'),
('डर सबको लगता है,|पर कुछ लोग|आग की तरफ़|चलते हैं।','*Dar sabko lagta hai,|par kuch log|*aag *ki *taraf|chalte hain.',['w_sea_firehose:b'],'hope')],'sea',
'''Tel ka jahaaz. Engine room mein aag. Aur upar 14 Indian. 🔥⚓

29 June 2025, MT Yi Cheng 6. INS Tabar ke 19 jawan aag bujhane us jahaaz par utre. 14 ke 14 log surakshit.

Sources: PIB (Ministry of Defence), The Maritime Executive
Aakhri photo: Indian Navy / PIB''','#INSTabar #IndianNavy #Mayday #SSB #CDS','w_sea_firehose',('2141085',2,'Asli photo: MT Yi Cheng 6, June 2025, Indian Navy / PIB'))
story('genco-drone','Raat 11:11 baje, jahaaz par drone hamla','MV Genco Picardy, Gulf of Aden, 17 to 18 January 2024',[P+'1997275',B+'maritime-executive.com/article/indian-navy-assists-genco-bulker-damaged-in-gulf-of-aden-in-houthi-attack'],'Attack 2311 hrs, INS Visakhapatnam reached at 0030 hrs (PIB); 22 crew, 9 Indian, no casualties. No blame is given in the script.',[
('रात के ग्यारह बजे,|बीच समुद्र में,|एक जहाज़ पर|drone आकर टकराया।','*Raat ke *11 baje,|beech samudra mein,|ek jahaaz par|*drone aakar takraya.',['w_sea_fireship@night','w_sea_fireship@night:b 3'],'danger','DRONE HAMLA'),
('ये है January 2024,|Gulf of Aden,|और जहाज़ का नाम|Genco Picardy।','Ye hai *January 2024,|*Gulf *of *Aden,|aur jahaaz ka naam|*Genco *Picardy.',['w_sea_hijack@night','w_sea_ship@night 3'],'dark','GULF OF ADEN'),
('उस पर बाईस लोग थे,|जिनमें नौ Indian थे,|और जहाज़ के एक हिस्से में|आग लग चुकी थी।','Us par *22 log the,|jinme *9 *Indian the,|aur jahaaz ke ek hisse mein|*aag lag chuki thi.',['w_sea_firehose@night','w_sea_fireship@night:c 3'],'danger','9 INDIAN'),
('मदद की पुकार गई,|और उसे सुना|INS Visakhapatnam ने।','*Madad ki pukaar gayi,|aur use suna|*INS *Visakhapatnam ne.',['w_sea_ship@night:b'],'drive','INS VISAKHAPATNAM'),
('ग्यारह बजकर ग्यारह minute पर|हमला हुआ,|और साढ़े बारह बजे|हमारा जहाज़|उनके सामने था।','*11 bajkar *11 minute par|hamla hua,|aur *12:30 baje|hamara jahaaz|unke *saamne tha.',['w_sea_shipheli@night','w_sea_ship@night 3'],'drive','80 MINUTE'),
('पर ख़तरा अभी टला नहीं था,|क्योंकि drone का कोई टुकड़ा|अब भी|फट सकता था।','Par *khatra abhi tala nahi tha,|kyunki drone ka koi tukda|ab bhi|*phat sakta tha.',['w_sea_fireship@night:b'],'still'),
('तो Navy के bomb experts|उस जहाज़ पर चढ़े,|एक एक कोना देखा,|और कहा,|अब रास्ता साफ़ है।','To Navy ke *bomb *experts|us jahaaz par chadhe,|*ek *ek kona dekha,|aur kaha,|ab raasta *saaf hai.',['w_sea_raid@night','w_sea_firehose@dawn:b 3'],'drive','BOMB EXPERTS'),
('बाईस लोग,|सब सुरक्षित,|और जहाज़|फिर से चल पड़ा।','*22 log,|sab *surakshit,|aur jahaaz|*phir *se chal pada.',['w_sea_hijack@dawn'],'hope','22 LOG')],'sea',
'''Raat 11:11 baje drone hamla. 12:30 baje Indian Navy saamne. 🇮🇳⚓

January 2024, Gulf of Aden, MV Genco Picardy. 22 log, jinme 9 Indian. INS Visakhapatnam ke bomb experts ne jahaaz ko check kiya, aur woh phir se chal pada.

Sources: PIB (Ministry of Defence), The Maritime Executive
Aakhri photo: Indian Navy / PIB''','#INSVisakhapatnam #IndianNavy #GulfOfAden #SSB #CDS','w_sea_fireship@night',('1997275',2,'Asli photo: MV Genco Picardy, January 2024, Indian Navy / PIB'))
story('mangalam-16','Jahaaz doob raha tha, 16 log deck par','MV Mangalam, Revdanda, 17 June 2021',[P+'1728048',B+'maritime-executive.com/article/video-dramatic-helicopter-rescue-of-crew-from-grounded-vessel'],'All 16 lifted by helicopter because the surf was too heavy for boats (Maritime Executive).',[
('जहाज़ में पानी भर रहा था,|captain उसे|छोड़ने वाला था,|और deck पर|सोलह लोग खड़े थे।','Jahaaz mein *paani bhar raha tha,|captain use|*chhodne wala tha,|aur deck par|*16 *log khade the.',['w_sea_shipwinch@rain','w_sea_shipwinch@rain:b 4'],'danger','16 LOG'),
('सत्रह June 2021,|Maharashtra का Revdanda,|और तेज़ बारिश में फँसा|MV Mangalam।','17 June 2021,|Maharashtra ka *Revdanda,|aur tez *baarish mein phansa|*MV *Mangalam.',['w_sea_ship@rain','w_sea_hijack@rain 3'],'dark','REVDANDA'),
('Coast Guard को phone आया,|और उन्होंने कहा,|जहाज़ मत छोड़ना,|हम आ रहे हैं।','*Coast *Guard ko phone aaya,|aur unhone kaha,|jahaaz *mat chhodna,|*hum *aa *rahe *hain.',['w_sea_hijack@rain:c','w_sea_ship@rain:b 3'],'drive','HUM AA RAHE HAIN'),
('पहले boat भेजी गई,|पर लहरें इतनी तेज़ थीं|कि boat|पास जा ही नहीं सकती थी।','Pehle *boat bheji gayi,|par *lehren itni tez thi|ki boat|paas ja hi *nahi sakti thi.',['w_sea_raid@storm','w_sea_ship@storm:b 2'],'danger'),
('तब Daman से उड़े|दो Chetak helicopter,|और बारिश और हवा में|जहाज़ के ऊपर|आकर रुक गए।','Tab *Daman se ude|*do *Chetak helicopter,|aur *baarish aur *hawa mein|jahaaz ke upar|aakar *ruk gaye.',['w_sea_shipheli@rain:b','w_sea_shipwinch@rain 3'],'drive','2 CHETAK'),
('रस्सी नीचे आती,|एक इंसान को बाँधा जाता,|और उसे|ऊपर खींच लिया जाता।','Rassi *neeche aati,|ek insaan ko *baandha jaata,|aur use|*upar kheench liya jaata.',['w_sea_shipwinch@storm:b'],'still'),
('और ये|एक बार नहीं,|बार बार हुआ,|जब तक deck|ख़ाली नहीं हो गया।','Aur ye|ek baar *nahi,|*baar *baar hua,|jab tak deck|*khaali nahi ho gaya.',['w_sea_shipwinch@storm'],'drive'),
('सोलह के सोलह लोग|सुरक्षित थे,|और किसी को|चोट तक नहीं आई।','*16 *ke *16 log|*surakshit the,|aur kisi ko|*chot tak *nahi aayi.',['w_sea_shipheli@dawn'],'hope','16 KE 16')],'sea',
'''Jahaaz mein paani bhar raha tha, aur deck par 16 log khade the. 🌊🚁

17 June 2021, MV Mangalam, Revdanda. Lehren itni tez thi ki boat paas nahi ja saki. Coast Guard ke do Chetak helicopter ne 16 ke 16 logon ko winch se uthaya.

Sources: PIB (Ministry of Defence), The Maritime Executive
Aakhri photo: Indian Coast Guard / PIB''','#IndianCoastGuard #Chetak #Rescue #SSB #AFCAT','w_sea_shipwinch@rain:b',('1728048',0,'Asli photo: MV Mangalam rescue, June 2021, Indian Coast Guard / PIB'))
story('nathula-snow','500 tourist, 175 gaadiyan, aur baraf','Nathu La snow rescue, 21 February 2024',[P+'2007808',B+'www.nationalheraldindia.com/national/army-rescues-500-tourists-stranded-in-sikkim-snowfall'],'More than 500 tourists, about 175 vehicles, sub-zero.',[
('पाँच सौ लोग घूमने गए थे,|और अचानक|इतनी बर्फ़ गिरी|कि सब वहीं फँस गए।','*500 log *ghoomne gaye the,|aur *achanak|itni *baraf giri|ki sab wahin *phans gaye.',['w_snow_snowcars','w_snow_snowcars:c 3'],'danger','500 LOG'),
('ये है इक्कीस February 2024,|Sikkim का Nathu La,|जो China border के|बिल्कुल पास है।','Ye hai 21 February 2024,|Sikkim ka *Nathu *La,|jo *China *border ke|bilkul paas hai.',['w_snow_march@day','w_snow_post@day 3'],'dark','NATHU LA'),
('करीब एक सौ पचहत्तर गाड़ियाँ|रास्ते में अटक गईं,|और temperature|zero से भी नीचे था।','Kareeb *175 *gaadiyan|raaste mein *atak gayi,|aur temperature|*zero se bhi *neeche tha.',['w_snow_snowcars@storm','w_snow_snowcars@storm:c 3'],'danger','175 GAADIYAN'),
('पहाड़ पर|बर्फ़ में रात काटना|जान पर|भारी पड़ सकता था।','Pahaad par|baraf mein *raat kaatna|*jaan par|*bhaari pad sakta tha.',['w_snow_snowcars@night'],'sad'),
('तब Trishakti Corps के जवान|बर्फ़ में निकले,|और लोगों तक पहुँचे।','Tab *Trishakti *Corps ke jawan|baraf mein nikle,|aur logon tak *pahunche.',['w_snow_march@storm:b','w_snow_march@storm 2'],'drive','TRISHAKTI CORPS'),
('किसी को सहारा दिया,|किसी को दवाई,|और सबको|गरम खाना।','Kisi ko *sahara diya,|kisi ko *dawai,|aur sabko|*garam *khana.',['w_snow_snowcars:b','w_snow_brief@day 3'],'hope'),
('जो जवान|border की पहरेदारी करते हैं,|उस दिन|वो tourists का|सहारा बन गए।','Jo jawan|*border ki pehredari karte hain,|us din|wo *tourists ka|*sahara ban gaye.',['w_snow_post@day:b','w_snow_snowcars:c 3'],'hope'),
('ऐसे मौसम में|सब नीचे भागते हैं,|और Army|ऊपर जाती है।','Aise mausam mein|sab *neeche bhaagte hain,|aur *Army|*upar jaati hai.',['w_snow_march@dawn'],'hope')],'snow',
'''500 log ghoomne gaye the. Achanak itni baraf giri ki sab phans gaye. ❄️🇮🇳

21 February 2024, Nathu La, Sikkim. Trishakti Corps ke jawan zero se neeche temperature mein tourists tak pahunche, dawai di, garam khana diya, aur surakshit wapas laaye.

Sources: PIB / PRO Defence, National Herald (IANS)
Aakhri photo: Indian Army / PIB''','#NathuLa #Sikkim #IndianArmy #SSB #NDA','w_snow_snowcars',('2007808',0,'Asli photo: Nathu La, Sikkim, February 2024, Indian Army / PIB'))
story('lakhi-chhat','Kamzor chhat, 12 log, chaaron taraf paani','Lakhi village, Dharashiv, 22 September 2025',[P+'2169762',B+'www.punekarnews.in/?p=218528'],'12 on a weak rooftop, 27 airlifted in all. The two reports do not say if the 27 include the 12, so neither does the script.',[
('चारों तरफ़ पानी था,|और बारह लोग|एक ऐसी छत पर खड़े थे|जो कभी भी|गिर सकती थी।','Chaaron taraf *paani tha,|aur *12 log|ek aisi *chhat par khade the|jo *kabhi *bhi|*gir sakti thi.',['w_flood_winch','w_flood_winch:c 3'],'danger','12 LOG'),
('ये है September 2025,|Maharashtra का Dharashiv,|और एक छोटा सा गाँव,|Lakhi।','Ye hai *September 2025,|Maharashtra ka *Dharashiv,|aur ek chhota sa gaon,|*Lakhi.',['w_flood_flood','w_flood_flood:b 3'],'dark','LAKHI GAON'),
('दो दिन तक|लगातार बारिश हुई,|और पूरा गाँव|पानी में चला गया।','*Do *din tak|lagataar *baarish hui,|aur poora gaon|*paani mein chala gaya.',['w_flood_boat','w_flood_flood 3'],'sad'),
('घर का ढाँचा|कमज़ोर था,|और चारों तरफ़|पानी ही पानी था।','Ghar ka dhaancha|*kamzor tha,|aur chaaron taraf|*paani hi paani tha.',['w_flood_winch:c'],'danger'),
('तब Army Aviation के|helicopter निकले,|उसी ख़राब मौसम में|जिसमें उड़ना|मुश्किल होता है।','Tab *Army *Aviation ke|helicopter nikle,|usi *kharaab *mausam mein|jisme udna|*mushkil hota hai.',['w_flood_choppers','w_flood_choppers:b 3'],'drive','ARMY AVIATION'),
('Pilot ने helicopter को|गाँव के ऊपर रोका,|और एक एक करके|लोगों को निकाला गया।','*Pilot ne helicopter ko|gaon ke upar *roka,|aur *ek *ek karke|logon ko nikala gaya.',['w_flood_winch:b','w_flood_winch@dawn 3'],'drive'),
('उस दिन|उस एक गाँव से|सत्ताईस लोग|निकाले गए।','Us din|us ek gaon se|*27 *log|nikaale gaye.',['w_flood_choppers@dawn'],'hope','27 LOG'),
('इन चेहरों को देखो,|कुछ देर पहले|ये पानी से घिरे थे,|और अब ये|सुरक्षित हैं।','In *chehron ko dekho,|kuch der pehle|ye *paani se ghire the,|aur ab ye|*surakshit hain.',['w_plain_heliland@dawn:b'],'hope')],'flood',
'''Chaaron taraf paani, aur 12 log ek kamzor chhat par. 🌊🚁

September 2025, Lakhi gaon, Dharashiv. Army Aviation ke helicopter ne kharaab mausam mein 27 logon ko surakshit nikala.

Sources: PIB / PRO Defence, Punekar News
Aakhri photo: Indian Army / PIB''','#ArmyAviation #IndianArmy #MaharashtraFloods #SSB #AFCAT','w_flood_winch:c',('2169762',0,'Asli photo: Lakhi gaon, Dharashiv, September 2025, Indian Army / PIB'))
story('punjab-winch','Jab jawan khud baadh mein phans gaye','Dera Baba Nanak and Akhnoor, 27 August 2025',[P+'2161332',B+'www.tribuneindia.com/news/punjab/iaf-deploys-several-helicopters-aircraft-for-food-relief-in-flood-hit-punjab-jammu'],'Winched: 38 Army + 10 BSF at Dera Baba Nanak, 12 Army + 11 BSF at Akhnoor = 71. 46 civilians at Pathankot.',[
('जो जवान|हमारी हिफ़ाज़त करते हैं,|एक दिन|वो ख़ुद|बाढ़ में फँस गए।','Jo *jawan|hamari *hifazat karte hain,|ek din|wo *khud|*baadh mein phans gaye.',['w_flood_flood','w_flood_boat 4'],'danger','JAWAN PHANSE'),
('ये है August 2025,|Punjab और Jammu,|जहाँ लगातार बारिश से|बाढ़|आ गई थी।','Ye hai *August 2025,|*Punjab aur *Jammu,|jahan lagataar *baarish se|baadh|*aa gayi thi.',['w_flood_flood:b','w_flood_gorge 3'],'dark','PUNJAB 2025'),
('Border के पास|Dera Baba Nanak में|Army और BSF के जवान|पानी से घिर चुके थे।','*Border ke paas|*Dera *Baba *Nanak mein|*Army aur *BSF ke jawan|paani se *ghir chuke the.',['w_flood_boat','w_flood_boat:b 3'],'danger','DERA BABA NANAK'),
('तब Air Force ने|पाँच Mi-17|और एक Chinook helicopter|काम पर लगा दिए।','Tab *Air *Force ne|*5 *Mi-17|aur ek *Chinook helicopter|kaam par *laga diye.',['w_flood_choppers','w_flood_choppers@dawn:b 3'],'drive','5 MI-17 + CHINOOK'),
('रस्सी नीचे आई,|और वहाँ से|अड़तालीस जवान|एक एक करके|ऊपर खींचे गए।','*Rassi neeche aayi,|aur wahan se|*48 *jawan|ek ek karke|*upar kheenche gaye.',['w_flood_winch:b','w_flood_winch 3'],'drive','48 JAWAN'),
('Akhnoor में|तेईस और जवान निकाले गए,|जिनमें|BSF की तीन|महिला जवान भी थीं।','*Akhnoor mein|*23 *aur jawan nikaale gaye,|jinme|*BSF ki teen|*mahila jawan bhi thi.',['w_flood_winch@dawn:b','w_flood_choppers@dawn 3'],'drive','AKHNOOR'),
('और Pathankot में|छियालीस आम लोगों को भी|बचाया गया,|और साढ़े सात सौ kilo राहत का सामान|गिराया गया।','Aur *Pathankot mein|*46 aam logon ko bhi|*bachaya gaya,|aur *750 *kilo raahat ka saamaan|giraya gaya.',['w_flood_winch@dawn','w_flood_airlift@dawn:b 3'],'hope','46 LOG'),
('क्योंकि forces में|कोई अकेला नहीं होता,|आज तुम मुझे बचाओगे,|कल मैं तुम्हें।','Kyunki *forces mein|koi *akela nahi hota,|aaj tum *mujhe bachaoge,|kal main *tumhe.',['w_plain_heliland@dawn:b'],'hope')],'flood',
'''Jo jawan hamari hifazat karte hain, ek din wo khud baadh mein phans gaye. 🇮🇳🚁

August 2025, Punjab aur Jammu. Air Force ke Mi-17 aur Chinook ne Dera Baba Nanak se 48 aur Akhnoor se 23 jawan nikaale. Pathankot mein 46 aam log bhi bachaye gaye.

Sources: PIB (Ministry of Defence), The Tribune
Aakhri photo: Indian Air Force / PIB''','#IndianAirForce #Chinook #BSF #SSB #AFCAT','w_flood_winch:b',('2161332',0,'Asli photo: Punjab / Jammu baadh, August 2025, IAF / PIB'))
story('alhamid-dhow','Engine toota, aur boat Somalia ki taraf','Dhow Al-Hamid, 6 January 2020',[P+'1598682',B+'maritime-executive.com/article/indian-navy-rescues-dhow-adrift-near-somali-coast'],'13 Indian crew, broken shaft, spotted by helicopter, towed away from the Somali coast, water and medicine given.',[
('Engine टूट चुका था,|boat बह रही थी,|और धीरे धीरे|पास आ रहा था|Somalia का किनारा।','*Engine toot chuka tha,|boat *beh rahi thi,|aur dheere dheere|*paas aa raha tha|*Somalia ka kinaara.',['w_sea_fishboat@dawn','w_sea_patrol 4'],'danger','ENGINE BAND'),
('ये है January 2020,|और लकड़ी की|एक boat,|Al-Hamid,|जिस पर तेरह Indian थे।','Ye hai *January 2020,|aur *lakdi ki|ek boat,|*Al-Hamid,|jis par *13 *Indian the.',['w_sea_fishboat:c','w_sea_fishboat 3'],'dark','13 INDIAN'),
('वही Somalia,|जिसका समुद्र|लुटेरों के लिए|जाना जाता है।','Wahi *Somalia,|jiska samudra|*luteron ke liye|jaana jaata hai.',['w_sea_hijack@dusty','w_sea_hijack@dusty:b 3'],'danger','SOMALIA'),
('पर उसी इलाके में|INS Sumedha|गश्त पर था,|और उसके helicopter ने|इस boat को देख लिया।','Par usi ilaake mein|*INS *Sumedha|*gasht par tha,|aur uske *helicopter ne|is boat ko *dekh liya.',['w_sea_shipheli','w_sea_ship 3'],'drive','INS SUMEDHA'),
('Navy की team|boat पर पहुँची,|और पता चला|कि engine का shaft टूटा है,|जो समुद्र में|ठीक नहीं हो सकता।','Navy ki *team|boat par pahunchi,|aur pata chala|ki engine ka *shaft toota hai,|jo samudra mein|theek *nahi ho sakta.',['w_sea_fishnavy','w_sea_fishnavy:b 4'],'still'),
('तो जंगी जहाज़ ने|उस छोटी सी boat को|रस्सी से बाँधा,|और ख़तरे से दूर|खींच ले गया।','To *jangi *jahaaz ne|us chhoti si boat ko|*rassi se baandha,|aur *khatre se door|kheench le gaya.',['w_sea_ship@dawn','w_sea_ship@dawn:b 3'],'drive','KHATRE SE DOOR'),
('पीने का पानी दिया,|दवाइयाँ दीं,|और boat के मालिक ने|दूसरी boat|भेज दी।','Peene ka *paani diya,|*dawaiyan di,|aur boat ke maalik ne|doosri *boat|bhej di.',['w_sea_ferry','w_sea_salute@dawn 3'],'hope'),
('घर से इतनी दूर,|जब कोई नहीं था,|तब तिरंगा|दिखाई दिया।','Ghar se itni *door,|jab koi *nahi tha,|tab *tiranga|dikhayi diya.',['w_sea_flag'],'hope','TIRANGA')],'sea',
'''Engine band. Boat beh rahi thi. Aur saamne Somalia ka kinaara. 🇮🇳⚓

January 2020, Al-Hamid, 13 Indian. INS Sumedha ke helicopter ne unhe dhoondha, aur jahaaz unhe rassi se baandh kar khatre se door le gaya.

Sources: PIB (Ministry of Defence), The Maritime Executive
Aakhri photo: Indian Navy / PIB''','#INSSumedha #IndianNavy #Somalia #SSB #CDS','w_sea_fishboat@dawn',('1598682',0,'Asli photo: Dhow Al-Hamid, January 2020, Indian Navy / PIB'))
story('himalay-boat','Aadhi raat, boat mein bharta paani','Fishing boat Himalay, off Gujarat, 7 March 2023',[P+'1904914',B+'aviation-defence-universe.com/indian-coast-guard-rescues-six-fishermen-from-a-flooding-fishing-boat-off-gujarat-coast'],'Six fishermen, about 80 km off Gujarat, distress call in the wee hours; boat repaired and handed back.',[
('अँधेरा समुद्र,|boat में भरता पानी,|और किनारे से|अस्सी kilometer दूर|छह मछुआरे।','*Andhera samudra,|boat mein *bharta *paani,|aur kinaare se|*80 *kilometer door|*6 *machhuare.',['w_sea_fishboat@night','w_sea_fishboat@night:c 3'],'danger','80 KM DOOR'),
('सात March 2023,|Gujarat के पास|Arabian Sea,|और boat का नाम था|Himalay।','7 March 2023,|*Gujarat ke paas|*Arabian *Sea,|aur boat ka naam tha|*Himalay.',['w_sea_fishboat@blue:c','w_sea_ship@night 4'],'dark','HIMALAY'),
('पानी इतनी तेज़ी से|अंदर आ रहा था|कि उसे रोकना|उनके बस में नहीं था।','*Paani itni tezi se|andar aa raha tha|ki use *rokna|unke bas mein *nahi tha.',['w_sea_fishboat@night:b'],'danger'),
('उन्होंने मदद माँगी,|और Coast Guard का जहाज़|Arush|उसी समुद्र में|मौजूद था।','Unhone *madad maangi,|aur *Coast *Guard ka jahaaz|*Arush|usi *samudra mein|maujood tha.',['w_sea_ship@night:b','w_sea_ship@blue 3'],'drive','ICGS ARUSH'),
('जहाज़ तुरंत पहुँचा,|और सबसे पहले|उन छह लोगों को|बचाया गया।','Jahaaz *turant pahuncha,|aur sabse pehle|un *6 *logon ko|*bachaya gaya.',['w_sea_fishaid@night'],'drive','6 LOG'),
('कोई और होता,|तो कहता, जान बच गई,|boat को डूबने दो।','Koi aur hota,|to kehta, *jaan bach gayi,|*boat ko doobne do.',['w_sea_fishboat@blue'],'still'),
('पर एक मछुआरे के लिए|boat ही उसकी रोज़ी है,|तो जवान boat में उतरे,|पानी रोका,|और उसे फिर से चला दिया।','Par ek *machhuare ke liye|boat hi uski *rozi hai,|to jawan boat mein utre,|*paani roka,|aur use *phir *se chala diya.',['w_sea_fishaid@night:b','w_sea_fishaid@dawn 3'],'drive','PHIR SE CHALA DI'),
('ये उसी rescue की photo है,|जान भी बची,|और रोज़ी भी।','Ye usi rescue ki *photo hai,|*jaan bhi bachi,|aur *rozi bhi.',['w_sea_ship@dawn'],'hope','JAAN BHI, ROZI BHI')],'sea',
'''Andhera samudra, boat mein bharta paani, aur kinaara 80 km door. 🌊🇮🇳

7 March 2023, Gujarat. Coast Guard ke jahaaz Arush ne 6 machhuaron ko bachaya, phir unki boat ko bhi theek karke wapas de diya.

Sources: PIB (Ministry of Defence), Aviation Defence Universe
Aakhri photo: Indian Coast Guard / PIB''','#IndianCoastGuard #ICGSArush #Gujarat #SSB #NDA','w_sea_fishboat@night:b',('1904914',0,'Asli photo: IFB Himalay, March 2023, Indian Coast Guard / PIB'))
