"""eighth batch, same short form as make_batch1.py; facts from official PIB releases plus a second report, real PIB photo at the end"""
import make_batch1 as m
B='https://';P=B+'pib.gov.in/PressReleasePage.aspx?PRID=';story=m.story
m.ASK.update({
 'chinese-sikkim':('तो Indian Army ने|उनके साथ क्या किया?','To *Indian Army ne|unke saath *kya kiya?',['w_rock_lostcar:c','w_rock_march@dawn 2']),
 'kurgiak-mother':('तो उस गाँव तक|मदद कैसे पहुँची?','To us *gaon tak|madad *kaise pahunchi?',['w_snow_village','w_snow_choppers 2']),
 'kasauli-fire':('तो इतनी बड़ी आग|आसमान से कैसे बुझी?','To itni badi *aag|*aasmaan se *kaise bujhi?',['w_hills_bambi:b','w_hills_wildfire:b 2']),
 'chatergala-snow':('तो इतनी बर्फ़ में|रास्ता कैसे खुला?','To itni *baraf mein|*raasta *kaise khula?',['w_snow_stranded@storm','w_snow_snowcars:c 2']),
 'suvarnamukhi-night':('तो उस अँधेरे में|वो आदमी कैसे मिला?','To us *andhere mein|wo aadmi *kaise mila?',['w_flood_flood@night','w_flood_choppers@night 2']),
 'sindhu-sadhana':('तो इस जहाज़ को|किसने बचाया?','To is *jahaaz ko|*kisne bachaya?',['w_sea_drift@rain:c','w_sea_ship@rain 2']),
 'azini-pirates':('तो Navy ने|उन्हें कैसे छुड़ाया?','To *Navy ne|unhe *kaise chhudaya?',['w_sea_hijack@dawn:c','w_sea_ship@dawn 2']),
 'andaman-5500':('तो इतनी बड़ी खेप|पकड़ी कैसे गई?','To itni badi *khep|*pakdi *kaise gayi?',['w_sea_patrol@dawn','w_sea_fishboat@dawn 2']),
 'islander-missile':('तो जलते जहाज़ की|मदद किसने की?','To *jalte jahaaz ki|madad *kisne ki?',['w_sea_fireship@dusty:b','w_sea_ship@dusty 2']),
 'jettison-300':('तो अँधेरे समुद्र में|वो drugs कैसे मिले?','To *andhere samudra mein|wo *drugs *kaise mile?',['w_sea_lookout@night','w_sea_skiff@night:b 2']),
 'leh-hercules':('तो इतनी रात को|उसे Delhi कैसे पहुँचाया?','To itni *raat ko|use *Delhi *kaise pahunchaya?',['w_hills_hospital@night','w_rock_land@night 2']),
 'airavat-matha':('तो उस रात|उनकी आवाज़ किसने सुनी?','To us *raat|unki *awaaz *kisne suni?',['w_sea_fishboat@rain:c','w_sea_ship@night 2']),
 'ganga-tug':('तो इन लोगों तक|सबसे पहले कौन पहुँचा?','To in logon tak|sabse pehle *kaun pahuncha?',['w_sea_barge','w_sea_ship@dusty 2'])})
story('chinese-sikkim','Bharat ke jawanon ne 3 Chinese nagrikon ko bachaya','Three Chinese citizens lost in North Sikkim, 3 September 2020',[P+'1651540',B+'www.tribuneindia.com/news/nation/3-chinese-nationals-take-a-wrong-turn-reach-sikkim-indian-army-rescues-them-136763'],'Two men and a woman, plateau area of North Sikkim at 17,500 ft, temperatures below zero. Oxygen, food, warm clothes, directions. The Tribune: during the Ladakh stand-off.',[
('एक तरफ़ सरहद पर|China से तनातनी,|और दूसरी तरफ़|Indian Army ने बचाई|तीन Chinese लोगों की जान।','Ek taraf sarhad par|*China se *tanatani,|aur doosri taraf|*Indian *Army ne bachayi|*3 *Chinese logon ki jaan.',['w_snow_post@day','w_rock_lostcar 3'],'danger','3 CHINESE'),
('तीन September 2020,|North Sikkim,|साढ़े सत्रह हज़ार feet,|दो आदमी और एक औरत|अपनी car में रास्ता भटक गए।','*3 *September *2020,|*North *Sikkim,|*17500 *feet,|2 aadmi aur 1 aurat|apni *car mein *raasta *bhatak gaye.',['w_rock_lostcar@dawn','w_rock_lostcar:b 3'],'dark','17500 FEET'),
('वहाँ temperature|zero से नीचे था,|और इतनी ऊँचाई पर|साँस लेना भी|मुश्किल होता है।','Wahan *temperature|*zero se *neeche tha,|aur itni *oonchai par|*saans lena bhi|*mushkil hota hai.',['w_snow_people@day','w_rock_lostcar@dusty:c 2'],'danger','ZERO SE NEECHE'),
('उन्हीं महीनों में|Ladakh में|दोनों देशों की सेनाएँ|आमने सामने खड़ी थीं।','Unhi mahinon mein|*Ladakh mein|dono deshon ki *senaayein|*aamne *saamne khadi thin.',['w_snow_post@day:b','w_rock_brief@dawn 2'],'dark','AAMNE SAAMNE'),
('पर जवानों ने|ये नहीं पूछा|कि वो किस देश के हैं,|वो सीधे|मदद लेकर पहुँच गए।','Par jawanon ne|ye *nahi *poocha|ki wo *kis *desh ke hain,|wo *seedhe|*madad lekar pahunch gaye.',['w_rock_march','w_rock_carhelp 3'],'drive','SEEDHE MADAD'),
('सबसे पहले oxygen दी,|फिर खाना खिलाया,|और ठंड से बचने के लिए|गरम कपड़े दिए।','Sabse pehle *oxygen di,|phir *khaana khilaya,|aur *thand se bachne ke liye|*garam *kapde diye.',['w_rock_checkup','w_rock_langar 2'],'hope','OXYGEN'),
('फिर उनकी car देखी,|सही रास्ता समझाया,|और वो तीनों|शुक्रिया कहकर|अपने घर लौट गए।','Phir unki *car dekhi,|*sahi *raasta samjhaya,|aur wo teeno|*shukriya keh kar|apne *ghar laut gaye.',['w_rock_carhelp:b','w_rock_convoy@dawn 2'],'hope'),
('क्योंकि भारतीय सेना के लिए|इंसानियत|सबसे पहले है।','Kyunki *bhartiya *sena ke liye|*insaniyat|*sabse *pehle hai.',['w_rock_salute@dawn'],'hope','INSANIYAT')],'rock',
'''Sarhad par tanatani thi, phir bhi Indian Army ne 3 Chinese nagrikon ki jaan bachayi. 🇮🇳

3 September 2020, North Sikkim, 17,500 feet. 2 aadmi aur ek aurat raasta bhatak gaye. Jawanon ne oxygen, khaana aur garam kapde diye, aur sahi raasta dikhaya.

Sources: PIB (Defence), The Tribune
Aakhri photo: Indian Army / PIB''','#IndianArmy #Sikkim #Insaniyat #SSB #NDA','w_rock_lostcar',('1651540',3,'Asli photo: North Sikkim, September 2020, Indian Army / PIB'))
story('kurgiak-mother','Baadal band, 2 helicopter aur 2 zindagi','Casualty evacuation from Kurgiak village, Zanskar, 16 February 2018',[P+'1520817',B+'www.shethepeople.tv/news/siachen-pioneer-rescues-pregnant-woman'],'Siachen Pioneers, Air Force Station Leh. Patient 35, three months pregnant, dysphagia; name left out. 2 PM, overcast; airborne within 30 minutes; Padam, then 50 km on to Kurgiak; sloping site near the village.',[
('बर्फ़ में बंद एक गाँव,|एक बीमार माँ,|पेट में बच्चा,|और आसमान में|सिर्फ़ बादल।','*Baraf mein band ek gaon,|ek *beemaar *maa,|pet mein *bachcha,|aur aasmaan mein|sirf *baadal.',['w_snow_village@storm','w_snow_choppers@storm 3'],'danger','EK MAA'),
('सोलह February 2018,|Ladakh का Kurgiak गाँव,|जहाँ सर्दियों में|चारों तरफ़|सिर्फ़ बर्फ़ होती है।','*16 *February *2018,|Ladakh ka *Kurgiak gaon,|jahan *sardiyon mein|*charon taraf|sirf *baraf hoti hai.',['w_snow_village:c','w_snow_village@dawn 2'],'dark','KURGIAK'),
('तीन महीने की गर्भवती औरत|को ऐसी बीमारी हुई|कि खाना निगलना भी|मुश्किल हो गया।','*3 mahine ki *garbhvati aurat|ko aisi *beemaari hui|ki *khaana *nigalna bhi|*mushkil ho gaya.',['w_hills_ward','w_hills_ward:b 2'],'still'),
('Leh में दोपहर के|दो बज चुके थे,|ऊपर घने बादल थे,|फिर भी आधे घंटे में|दो helicopter उड़ गए।','*Leh mein dopahar ke|*2 baj chuke the,|upar ghane *baadal the,|phir bhi *aadhe *ghante mein|*2 *helicopter ud gaye.',['w_rock_scramble','w_rock_choppers@dusty 3'],'drive','30 MINUTE'),
('Wing Commander S I Khan|आगे थे,|नीचे पतली सी घाटी थी,|और emergency में उतरने की|कोई जगह नहीं थी।','*Wing *Commander *SI *Khan|aage the,|neeche *patli si *ghaati thi,|aur *emergency mein utarne ki|koi *jagah *nahi thi.',['w_snow_cockpit','w_snow_choppers:b 2'],'danger','WG CDR SI KHAN'),
('बर्फ़ में गाँव तो मिल गया,|पर मैदान नहीं मिला,|तो pilots ने|एक ढलान पर ही|helicopter उतार दिया।','Baraf mein gaon to mil gaya,|par *maidaan nahi mila,|to *pilots ne|ek *dhalaan par hi|helicopter *utaar diya.',['w_snow_heliland','w_snow_heliland:b 2'],'drive','DHALAAN PAR'),
('माँ को साँस लेने में|दिक़्क़त हो रही थी,|रोशनी घट रही थी,|और हवा helicopter को|हिला रही थी।','*Maa ko *saans lene mein|dikkat ho rahi thi,|*roshni ghat rahi thi,|aur *hawa helicopter ko|*hila rahi thi.',['w_rock_cockpit@dusty','w_snow_choppers@dawn 2'],'danger'),
('फिर भी वो|वक़्त पर Leh पहुँचे,|और माँ और बच्चा|दोनों बच गए।','Phir bhi wo|*waqt par *Leh pahunche,|aur *maa aur *bachcha|*dono *bach gaye.',['w_rock_heliland@dawn','w_hills_hospital 2'],'hope','2 ZINDAGI')],'snow',
'''Ek beemaar maa, pet mein bachcha, aur baraf mein band gaon. 🚁🇮🇳

16 February 2018, Kurgiak, Ladakh. Air Force ke Siachen Pioneers ne ghane baadalon ke beech helicopter ek dhalaan par utaara aur maa ko waqt par Leh pahunchaya.

Sources: PIB (Defence), SheThePeople
Aakhri photo: Indian Air Force / PIB''','#IndianAirForce #SiachenPioneers #Ladakh #SSB #AFCAT','w_snow_heliland',('1520817',0,'Asli photo: Kurgiak rescue, February 2018, Indian Air Force / PIB'))
story('kasauli-fire','Raat ke andhere mein aasmaan se paani','Kasauli forest fire, Himachal Pradesh, 26 May 2026',[P+'2266935',B+'www.aviation-defence-universe.com/iaf-deploys-air-assets-for-sustained-fire-suppression-operations-in-kasauli/'],'About 10 hectares; a Cheetah to look first, then Mi-17 V5 with Bambi Bucket; water from Sukhna Lake, 2,000 to 2,500 litres a trip, more than 93,000 litres; first IAF night Bambi operation, with night vision goggles.',[
('जंगल में भयंकर आग,|और उसे बुझाने के लिए|एक helicopter,|जो झील से|बाल्टी भरकर पानी ला रहा है।','Jungle mein bhayankar *aag,|aur use *bujhaane ke liye|ek *helicopter,|jo *jheel se|*baalti bhar kar *paani la raha hai.',['w_hills_bambi','w_sea_bambi:b 3'],'danger','JUNGLE KI AAG'),
('छब्बीस May 2026,|Himachal का Kasauli,|जहाँ दस hectare जंगल|आग की लपटों में था।','*26 *May *2026,|Himachal ka *Kasauli,|jahan *10 *hectare jungle|aag ki *lapton mein tha.',['w_hills_wildfire','w_hills_wildfire:c 2'],'dark','KASAULI'),
('आग बढ़ती जा रही थी,|और सामने थे|लोगों के घर,|और सेना के ठिकाने।','Aag *badhti ja rahi thi,|aur saamne the|logon ke *ghar,|aur *sena ke thikaane.',['w_hills_people@dusty','w_hills_village 2'],'danger'),
('Air Force ने पहले|एक छोटा Cheetah helicopter भेजा,|जिसने ऊपर से|पूरी आग का|जायज़ा लिया।','*Air *Force ne pehle|ek chhota *Cheetah helicopter bheja,|jisne *upar se|poori aag ka|*jaayza liya.',['w_hills_scramble','w_hills_cockpit@dusty 2'],'drive','CHEETAH'),
('फिर आए Mi-17,|जिनके नीचे लटकी थी|Bambi Bucket,|यानी एक बड़ी सी बाल्टी|जो झील से पानी भरती है।','Phir aaye *Mi-17,|jinke neeche *latki thi|*Bambi *Bucket,|yaani ek *badi si *baalti|jo *jheel se paani bharti hai.',['w_hills_choppers','w_sea_bambi 2'],'still','BAMBI BUCKET'),
('Chandigarh की Sukhna Lake से|हर चक्कर में|दो हज़ार litre से ज़्यादा पानी,|और सीधे|आग के ऊपर।','*Chandigarh ki *Sukhna *Lake se|har *chakkar mein|*2000 *litre se zyada paani,|aur *seedhe|*aag ke *upar.',['w_sea_bambi@dawn:b','w_hills_bambi:b 2'],'drive','2000 LITRE'),
('रात हुई तो भी नहीं रुके,|night vision goggles पहनकर|पहली बार|Air Force ने अँधेरे में|ये काम किया।','*Raat hui to bhi *nahi *ruke,|*night *vision *goggles pehen kar|*pehli *baar|Air Force ne *andhere mein|ye kaam kiya.',['w_hills_cockpit@night','w_hills_bambi@night 2'],'drive','PEHLI BAAR'),
('तिरानवे हज़ार litre पानी गिराकर|आग को रोका गया,|और Kasauli बच गया।','*93000 *litre paani gira kar|aag ko *roka gaya,|aur *Kasauli *bach gaya.',['w_hills_choppers@dawn','w_hills_salute@dawn 2'],'hope','93000 LITRE')],'hills',
'''Jungle mein aag, aur aasmaan se paani ki baarish. 🔥🚁🇮🇳

26 May 2026, Kasauli. Air Force ke Mi-17 ne Sukhna Lake se paani bhar kar 93,000 litre se zyada paani giraya, aur pehli baar raat mein bhi.

Sources: PIB (Defence), Aviation & Defence Universe
Aakhri photo: Indian Air Force / PIB''','#IndianAirForce #Kasauli #Mi17 #SSB #AFCAT','w_hills_bambi',('2266935',4,'Asli photo: Kasauli, May 2026, Indian Air Force / PIB'))
story('chatergala-snow','40 ghante, 38 kilometer baraf','Chatergala Pass, Bhaderwah, J&K, 23 to 26 January 2026',[P+'2218921',B+'www.thestatesman.com/india/40-soldiers-20-civilians-rescued-by-bro-from-deep-snow-in-jk-1503547178.html'],'Snowfall 23 January, work began morning 24 January, nearly 40 hours, 38 km under 5 to 6 ft of snow, 20 civilians and 40 soldiers of 4 Rashtriya Rifles, finished 02:30 on 26 January. 118 RCC, 35 BRTF, Project Sampark.',[
('छह feet बर्फ़ के नीचे|दबी हुई सड़क,|और उसके पार फँसे|साठ लोग।','*6 *feet *baraf ke neeche|dabi hui *sadak,|aur uske paar phanse|*60 *log.',['w_snow_plough:c','w_snow_stranded:b 2'],'danger','60 LOG PHANSE'),
('तेईस January 2026,|Jammu का Chatergala Pass,|साढ़े दस हज़ार feet,|जहाँ लगातार|बर्फ़ गिरती रही।','*23 *January *2026,|Jammu ka *Chatergala *Pass,|*10500 *feet,|jahan *lagataar|*baraf girti rahi.',['w_snow_street@storm','w_snow_snowcars@storm 2'],'dark','CHATERGALA'),
('फँसे हुए लोगों में|बीस आम लोग थे,|और चालीस जवान|Rashtriya Rifles के।','Phanse hue logon mein|*20 *aam *log the,|aur *40 *jawan|*Rashtriya *Rifles ke.',['w_snow_stranded','w_snow_march@storm:b 2'],'danger','40 JAWAN'),
('अगली सुबह|Border Roads की team|machines लेकर निकली,|और सामने थी|अड़तीस kilometer बर्फ़।','Agli subah|*Border *Roads ki team|*machines lekar nikli,|aur saamne thi|*38 *kilometer baraf.',['w_snow_brief@day','w_snow_plough@dawn 2'],'drive','38 KM BARAF'),
('ये machine बर्फ़ को|काटती है,|और घुमाकर|दूर फेंक देती है,|पर धीरे धीरे।','Ye *machine baraf ko|*kaatti hai,|aur *ghuma kar|*door phenk deti hai,|par *dheere *dheere.',['w_snow_plough:b','w_snow_plough 3'],'still','KAISE CHALTI HAI'),
('दिन गया, रात गई,|पर काम रुका नहीं,|लगातार|चालीस घंटे।','Din gaya, *raat gayi,|par kaam *ruka *nahi,|*lagataar|*40 *ghante.',['w_snow_digout@day','w_snow_plough@night:b 1'],'drive','40 GHANTE'),
('पच्चीस तारीख़ की शाम|रास्ता खुल गया,|और रात ढाई बजे तक|सब लोग|बाहर आ चुके थे।','*25 taareekh ki shaam|*raasta *khul gaya,|aur raat *2:30 baje tak|*sab log|*bahar aa chuke the.',['w_snow_convoy@dawn','w_snow_convoy@night 2'],'hope','RAASTA KHULA'),
('और वो सुबह थी|छब्बीस January की,|Republic Day।','Aur wo subah thi|*26 *January ki,|*Republic *Day.',['w_snow_flag','w_snow_salute@dawn 2'],'hope','REPUBLIC DAY')],'snow',
'''6 feet baraf, 38 kilometer sadak, aur 40 ghante ki mehnat. ❄️🇮🇳

January 2026, Chatergala Pass, Jammu. Border Roads Organisation ne raasta khol kar 20 aam log aur Rashtriya Rifles ke 40 jawan nikaale. Kaam poora hua 26 January ki subah.

Sources: PIB (Defence), The Statesman
Aakhri photo: Border Roads Organisation / PIB''','#BRO #IndianArmy #RepublicDay #SSB #NDA','w_snow_plough',('2218921',0,'Asli photo: Chatergala Pass, January 2026, BRO / PIB'))
story('suvarnamukhi-night','Pehla helicopter khaali laut gaya','Night rescue from a flooded river, Vizianagaram, 27 September 2021',[P+'1758876',B+'www.deccanchronicle.com/nation/current-affairs/280921/vizags-navy-chopper-rescues-ap-man-stranded-in-flooded-river.html'],'Cyclone Gulab flood. First helicopter (ALH from INS Dega) could not find him in rain and dark; Seaking 42C with night vision went about 11 PM. Taken to hospital. Name left out.',[
('रात का अँधेरा,|उफनती हुई नदी,|बीच में फँसा एक आदमी,|और उसे ढूँढने गया helicopter|ख़ाली लौट आया।','*Raat ka *andhera,|ufanti hui *nadi,|beech mein phansa *ek *aadmi,|aur use dhoondhne gaya *helicopter|*khaali laut aaya.',['w_flood_flood@night:b','w_flood_choppers@night:b 3'],'danger','KHAALI LAUTA'),
('सत्ताईस September 2021,|Andhra Pradesh में|cyclone Gulab के बाद|नदियाँ भर चुकी थीं।','*27 *September *2021,|*Andhra *Pradesh mein|*cyclone *Gulab ke baad|*nadiyan bhar chuki thin.',['w_flood_street@rain','w_flood_gorge:c 2'],'dark','CYCLONE GULAB'),
('एक आदमी|नदी के बीचोबीच|फँस गया,|और चारों तरफ़|पानी बढ़ रहा था।','Ek *aadmi|nadi ke *beechobeech|*phans gaya,|aur charon taraf|*paani *badh raha tha.',['w_flood_stranded:c','w_flood_flood@rain:b 3'],'danger'),
('Navy का पहला helicopter|पहुँच तो गया,|पर तेज़ बारिश|और अँधेरे में|वो आदमी दिखा ही नहीं।','*Navy ka *pehla helicopter|pahunch to gaya,|par tez *baarish|aur *andhere mein|wo aadmi *dikha *hi *nahi.',['w_flood_cockpit@night','w_flood_choppers@rain 2'],'dark','DIKHA NAHI'),
('पर Navy ने हार नहीं मानी,|रात के ग्यारह बजे|एक और helicopter भेजा,|Seaking,|जो अँधेरे में देख सकता है।','Par Navy ne *haar *nahi *maani,|raat ke *11 baje|ek *aur helicopter bheja,|*Seaking,|jo *andhere mein *dekh sakta hai.',['w_plain_scramble@night','w_plain_heliland@night 2'],'drive','SEAKING'),
('Night vision goggles से|pilots ने|पूरी नदी छान मारी,|और आख़िर|वो आदमी मिल गया।','*Night *vision *goggles se|pilots ne|*poori *nadi chhaan maari,|aur aakhir|wo aadmi *mil *gaya.',['w_flood_cockpit@night:b','w_flood_flood@night 3'],'drive','MIL GAYA'),
('Helicopter नदी के|बहुत क़रीब आया,|उसे ऊपर खींचा गया,|और अंदर ही|first aid दी गई।','Helicopter nadi ke|*bahut *qareeb aaya,|use *upar kheencha gaya,|aur *andar hi|*first *aid di gayi.',['w_flood_winch@night','w_flood_checkup@night 3'],'drive'),
('उसी रात|वो hospital पहुँच गया,|ज़िंदा।','Usi raat|wo *hospital pahunch gaya,|*zinda.',['w_hills_ward'],'hope','ZINDA')],'flood',
'''Pehla helicopter use dhoondh nahi paaya. Navy ne doosra bheja. 🚁🇮🇳

27 September 2021, Andhra Pradesh. Cyclone Gulab ke baad ek aadmi nadi ke beech phans gaya. Raat ke 11 baje Navy ke Seaking ne night vision se use dhoondh nikala.

Sources: PIB (Defence), Deccan Chronicle
Aakhri photo: Indian Navy / PIB''','#IndianNavy #Seaking #AndhraPradesh #SSB #NDA','w_flood_flood',('1758876',0,'Asli photo: Vizianagaram, September 2021, Indian Navy / PIB'))
story('sindhu-sadhana','Scientists ka jahaaz patthar ki taraf beh raha tha','Research ship Sindhu Sadhana, off Karwar, 26 to 27 July 2023',[P+'1943410',B+'maritime-executive.com/article/indian-coast-guard-rescues-scientists-when-research-ship-breaks-down'],'NIO research vessel, engine failure, about 20 nautical miles from Karwar, drifting up to 3 knots towards the coast. PIB: 36 on board including 8 scientists. Towed to Goa by the Coast Guard.',[
('छत्तीस लोग,|एक बंद engine,|और एक जहाज़|जो बहते हुए|सीधा किनारे की तरफ़ जा रहा था।','*36 *log,|ek *band *engine,|aur ek *jahaaz|jo *behte hue|seedha *kinaare ki taraf ja raha tha.',['w_sea_drift@rain:b','w_sea_drift@rain:c 2'],'danger','36 LOG'),
('July 2023,|Karnataka का Karwar,|और समुद्र में था|Sindhu Sadhana,|भारत का research जहाज़।','*July *2023,|Karnataka ka *Karwar,|aur samudra mein tha|*Sindhu *Sadhana,|Bharat ka *research jahaaz.',['w_sea_drift@dusty','w_sea_drift@dawn:b 2'],'dark','SINDHU SADHANA'),
('उस पर|आठ scientists भी थे,|जो समुद्र को|पढ़ने निकले थे,|और अचानक engine बंद हो गया।','Us par|*8 *scientists bhi the,|jo *samudra ko|*padhne nikle the,|aur achanak *engine *band ho gaya.',['w_sea_control:b','w_sea_citadel 3'],'danger','8 SCIENTISTS'),
('डर दो बातों का था,|एक, जहाज़ टकरा जाता|तो छत्तीस जानें ख़तरे में,|और दो, तेल समुद्र में फैल जाता।','Darr *2 baaton ka tha,|ek, jahaaz *takra jaata|to *36 *jaanein khatre mein,|aur do, *tel samudra mein *phail jaata.',['w_sea_drift@rain','w_sea_ship@storm:b 3'],'still','2 KHATRE'),
('Coast Guard को ख़बर मिली,|और उन्होंने फ़ौरन|एक जहाज़ भेजा,|जिसमें उनकी|technical team भी थी।','*Coast *Guard ko khabar mili,|aur unhone *fauran|ek *jahaaz bheja,|jisme unki|*technical *team bhi thi.',['w_sea_control','w_sea_ship@storm 2'],'drive','COAST GUARD'),
('Engine वहाँ|ठीक नहीं हो सका,|हवा तेज़ थी,|लहरें ऊँची थीं,|तो एक ही रास्ता बचा था।','Engine wahan|*theek *nahi ho saka,|*hawa tez thi,|*lehrein oonchi thin,|to *ek *hi *raasta bacha tha.',['w_sea_fishaid@rain','w_sea_lookout@rain 2'],'dark'),
('मोटी रस्सी बाँधी गई,|और Coast Guard का जहाज़|उसे खींचते हुए|Goa की तरफ़|ले चला।','Moti *rassi baandhi gayi,|aur *Coast *Guard ka jahaaz|use *kheenchte hue|*Goa ki taraf|le chala.',['w_sea_fishaid@rain:b','w_sea_ship@rain:b 2'],'drive','GOA KI TARAF'),
('छत्तीस लोग सुरक्षित,|जहाज़ भी,|और समुद्र भी।','*36 log *surakshit,|*jahaaz bhi,|aur *samudra bhi.',['w_sea_rescued@dawn'],'hope','SAB SURAKSHIT')],'sea',
'''36 log, 8 scientists, aur ek band engine. 🌊🇮🇳

July 2023, Karwar ke paas. Bharat ka research jahaaz Sindhu Sadhana kinaare ki taraf beh raha tha. Coast Guard use kheench kar Goa le gaya.

Sources: PIB (Defence), The Maritime Executive
Aakhri photo: Indian Coast Guard / PIB''','#IndianCoastGuard #SindhuSadhana #Goa #SSB #NDA','w_sea_drift',('1943410',0,'Asli photo: Sindhu Sadhana, July 2023, Indian Coast Guard / PIB'))
story('azini-pirates','Aasmaan se utre MARCOS, 20 log aazaad','Fishing vessel Azini, off Somalia, November 2026',[P+'2331872',B+'www.khaleejtimes.com/world/asia/indian-navy-recapture-hijack-iran-ship-somalia'],'Hijacked 29 October 2026 off the north-east coast of Somalia; Navy operation of more than 48 hours; MARCOS dropped from an IAF C-17; all 20 crew safe, no injuries.',[
('समुद्री डाकुओं के क़ब्ज़े में|बीस लोग,|और उन्हें छुड़ाने के लिए|आसमान से कूदे|MARCOS।','*Samudri *daakuon ke kabze mein|*20 *log,|aur unhe *chhudaane ke liye|*aasmaan se koode|*MARCOS.',['w_sea_hijack','w_sea_drop 3'],'danger','20 LOG'),
('October 2026,|Somalia के पास,|मछली पकड़ने वाली boat|Azini पर|हथियारबंद डाकुओं ने क़ब्ज़ा कर लिया।','*October *2026,|*Somalia ke paas,|machhli pakadne wali boat|*Azini par|*hathiyaarband *daakuon ne kabza kar liya.',['w_sea_fishboat@dusty','w_sea_skiff@dusty:b 4'],'dark','AZINI'),
('डाकू ऐसी boat को|mother ship बनाते हैं,|ताकि दूर समुद्र में|बड़े जहाज़ों पर|हमला कर सकें।','Daaku aisi boat ko|*mother *ship banaate hain,|taaki *door samudra mein|*bade *jahaazon par|*hamla kar sakein.',['w_sea_hijack@dusty','w_sea_cargo@dawn 3'],'still','MOTHER SHIP'),
('Indian Navy ने|अपना warship भेजा,|और ऊपर से|एक plane ने|boat को ढूँढ निकाला।','*Indian *Navy ne|apna *warship bheja,|aur *upar se|ek *plane ne|boat ko *dhoondh *nikala.',['w_sea_ship@dusty:b','w_sea_patrol 3'],'drive','WARSHIP'),
('अब उन्होंने|boat का रास्ता रोक दिया,|ताकि वो भाग न सके,|पर अंदर|बीस लोग बंधक थे।','Ab unhone|boat ka *raasta *rok diya,|taaki wo *bhaag *na sake,|par andar|*20 log *bandhak the.',['w_sea_shipheli','w_sea_citadel 3'],'danger','20 BANDHAK'),
('तब Air Force का|C-17 आया,|और समुद्र के ऊपर|MARCOS commandos|parachute से उतरे।','Tab *Air *Force ka|*C-17 aaya,|aur samudra ke upar|*MARCOS commandos|*parachute se utre.',['w_sea_flightj','w_sea_drop:b 2'],'drive','C-17'),
('अड़तालीस घंटे से ज़्यादा चले|इस operation में|commandos boat पर चढ़े,|और डाकुओं का खेल|ख़त्म हो गया।','*48 *ghante se zyada chale|is *operation mein|commandos boat par *chadhe,|aur daakuon ka khel|*khatm ho gaya.',['w_sea_raid','w_sea_custody 3'],'drive','48 GHANTE'),
('बीस के बीस लोग|आज़ाद,|और किसी को|चोट तक नहीं आई।','*20 ke *20 log|*aazaad,|aur kisi ko|*chot tak *nahi aayi.',['w_sea_fishnavy@dawn','w_sea_salute@dawn 2'],'hope','20 AAZAAD')],'sea',
'''Somalia ke paas 20 log daakuon ke kabze mein, aur aasmaan se utre MARCOS. ⚓🇮🇳

November 2026: Indian Navy ne 48 ghante se zyada chale operation mein boat Azini ko chhudaya. Saare 20 log surakshit.

Sources: PIB (Defence), Khaleej Times
Aakhri photo: Indian Navy / PIB''','#IndianNavy #MARCOS #Somalia #SSB #NDA','w_sea_drop',('2331872',0,'Asli photo: Azini operation, 2026, Indian Navy / PIB'))
story('andaman-5500','Ek shak, aur 5500 kilo drugs','Boat Soe Wai Yan Htoo, near Barren Island, November 2024',[P+'2077225',B+'maritime-executive.com/article/indian-coast-guard-makes-its-largest-ever-drug-bust-seizing-nearly-six-tons'],'Dornier saw the boat on 24 November 2024 near Barren Island; fast patrol vessel; six crew; satellite phone; about 5,500 kg methamphetamine in 2 kg packets, more than 3,000 packets by early count (so packets number is left out).',[
('एक छोटी सी boat,|छह लोग,|और अंदर छुपे थे|साढ़े पाँच हज़ार kilo|drugs।','Ek *chhoti si *boat,|*6 log,|aur andar *chhupe the|*5500 *kilo|*drugs.',['w_sea_fishboat@dawn:b','w_sea_custody:b 2'],'danger','5500 KILO'),
('November 2024,|Andaman के पास|Barren Island,|जहाँ भारत का|active volcano है।','*November *2024,|*Andaman ke paas|*Barren *Island,|jahan *Bharat ka|*active *volcano hai.',['w_sea_patrol','w_sea_flight@dawn:b 3'],'dark','BARREN ISLAND'),
('Coast Guard का Dornier|रोज़ की गश्त पर था,|और pilot को|एक boat|अजीब लगी।','*Coast *Guard ka *Dornier|roz ki *gasht par tha,|aur *pilot ko|ek boat|*ajeeb lagi.',['w_sea_cockpit@dawn','w_sea_fishboat:c 3'],'still','AJEEB BOAT'),
('उन्होंने radio पर कहा,|speed कम करो,|पर boat ने|रफ़्तार और|बढ़ा दी।','Unhone *radio par kaha,|*speed *kam karo,|par boat ne|raftaar *aur|*badha di.',['w_sea_flight@dawn','w_sea_skiff@dawn 2'],'danger','SPEED BADHI'),
('Pilot ने|Port Blair को बताया,|और वहाँ से|एक तेज़ जहाज़|उसके पीछे निकला।','Pilot ne|*Port *Blair ko bataya,|aur wahan se|ek *tez *jahaaz|uske *peeche nikla.',['w_sea_control','w_sea_ship 2'],'drive','PEECHHA'),
('Boat पकड़ी गई,|और जब तलाशी ली,|तो packet पर packet|निकलते गए,|सब नशे के।','Boat *pakdi gayi,|aur jab *talaashi li,|to *packet par *packet|nikalte gaye,|*sab *nashe ke.',['w_sea_raid@dawn','w_sea_fishnavy@dawn 2'],'drive','TALAASHI'),
('कुल मिलाकर|करीब साढ़े पाँच हज़ार kilo,|Coast Guard के इतिहास की|सबसे बड़ी|पकड़।','Kul mila kar|kareeb *5500 *kilo,|*Coast *Guard ke itihaas ki|*sabse *badi|*pakad.',['w_sea_custody@dawn','w_sea_custody 2'],'hope','SABSE BADI PAKAD'),
('और ये सब शुरू हुआ|एक pilot के|शक से।','Aur ye sab shuru hua|ek *pilot ke|*shak se.',['w_sea_salute@dawn'],'hope','EK SHAK')],'sea',
'''Ek pilot ko shak hua, aur 5,500 kilo drugs pakde gaye. ✈️🇮🇳

November 2024, Barren Island ke paas. Coast Guard ke Dornier ne ek ajeeb boat dekhi, aur ye Coast Guard ke itihaas ki sabse badi drugs pakad bani.

Sources: PIB (Defence), The Maritime Executive
Aakhri photo: Indian Coast Guard / PIB''','#IndianCoastGuard #Andaman #Dornier #SSB #NDA','w_sea_fishboat',('2077225',2,'Asli photo: Andaman, November 2024, Indian Coast Guard / PIB'))
story('islander-missile','Jalte jahaaz par chadhi Navy ki bomb team','MV Islander, Gulf of Aden, 22 February 2024',[P+'2008582',B+'www.deccanherald.com/india/destroyer-ins-kolkata-assists-mv-islander-in-gulf-of-aden-2908965'],'Palau flag, fire after an attack likely by drone or missile. INS Kolkata arrived the same afternoon; EOD specialists checked the ship; medical team treated one injured crew member; ship cleared to sail on.',[
('समुद्र के बीच|जहाज़ पर हमला,|deck पर आग,|और डर ये|कि कहीं bomb अब भी बाक़ी न हो।','Samudra ke beech|jahaaz par *hamla,|*deck par *aag,|aur darr ye|ki kahin *bomb ab bhi *baaki na ho.',['w_sea_fireship:b','w_sea_fireship@dusty:c 2'],'danger','JAHAAZ PAR HAMLA'),
('बाईस February 2024,|Gulf of Aden,|और जहाज़ का नाम|MV Islander।','*22 *February *2024,|*Gulf *of *Aden,|aur jahaaz ka naam|*MV *Islander.',['w_sea_cargo@dusty','w_sea_cargo:b 2'],'dark','MV ISLANDER'),
('माना जाता है|कि हमला drone|या missile से हुआ,|एक आदमी घायल था,|और मदद दूर थी।','Maana jaata hai|ki hamla *drone|ya *missile se hua,|ek aadmi *ghayal tha,|aur *madad *door thi.',['w_sea_fireship@dusty','w_sea_firehose 3'],'danger','DRONE YA MISSILE'),
('Distress call|Indian Navy ने सुनी,|और warship INS Kolkata|पूरी रफ़्तार से|निकल पड़ा।','*Distress *call|*Indian *Navy ne suni,|aur warship *INS *Kolkata|*poori *raftaar se|nikal pada.',['w_sea_control:b','w_sea_ship@dusty 2'],'drive','INS KOLKATA'),
('उसी दोपहर|Navy वहाँ थी,|और सबसे पहले|जहाज़ पर चढ़ी|bomb experts की team।','Usi *dopahar|*Navy wahan thi,|aur *sabse *pehle|jahaaz par chadhi|*bomb *experts ki team.',['w_sea_shipheli@dusty','w_sea_raid 3'],'drive','BOMB EXPERTS'),
('उन्होंने पूरे जहाज़ को|एक एक कोने से जाँचा,|कि कोई विस्फोटक|बचा तो नहीं।','Unhone *poore jahaaz ko|*ek *ek *kone se jaancha,|ki koi *visphotak|bacha to *nahi.',['w_sea_citadel','w_sea_raid@dusty 2'],'still','EK EK KONA'),
('फिर Navy के doctors ने|घायल का इलाज किया,|और जहाज़ को|आगे जाने की|इजाज़त मिल गई।','Phir Navy ke *doctors ne|*ghayal ka *ilaaj kiya,|aur jahaaz ko|*aage jaane ki|*ijaazat mil gayi.',['w_hills_ward:b','w_sea_cargo@dawn:b 2'],'hope','ILAAJ'),
('जहाज़ किसी और देश का था,|पर मदद|भारत की थी।','Jahaaz kisi *aur *desh ka tha,|par *madad|*Bharat ki thi.',['w_sea_ship@dawn','w_sea_salute@dawn 1'],'hope','MADAD BHARAT KI')],'sea',
'''Jahaaz par hamla hua, aur sabse pehle pahunchi Indian Navy. 🔥⚓🇮🇳

22 February 2024, Gulf of Aden. MV Islander par aag lagi thi. INS Kolkata ke bomb experts ne poora jahaaz jaancha aur doctors ne ghayal ka ilaaj kiya.

Sources: PIB (Defence), Deccan Herald
Aakhri photo: Indian Navy / PIB''','#IndianNavy #INSKolkata #GulfOfAden #SSB #NDA','w_sea_fireship',('2008582',0,'Asli photo: MV Islander, February 2024, Indian Navy / PIB'))
story('jettison-300','Unhone 1800 crore samudra mein phenk diye','Coast Guard and Gujarat ATS, night of 12 to 13 April 2025',[P+'2121529',B+'www.tribuneindia.com/news/india/coast-guard-seizes-rs-1800-crore-drugs-dumped-in-sea-by-smugglers-off-gujarat'],'More than 300 kg of methamphetamine, about Rs 1,800 crore; the boat dumped it and crossed the maritime boundary; the Coast Guard sea boat found it at night; brought to Porbandar. 13th joint operation.',[
('Coast Guard को आते देख|smugglers ने|अठारह सौ करोड़ का माल|समुद्र में|फेंक दिया।','*Coast *Guard ko aate dekh|*smugglers ne|*1800 *crore ka maal|*samudra mein|*phenk diya.',['w_sea_skiff@night','w_sea_overboard@night:c 2'],'danger','1800 CRORE'),
('बारह April 2025 की रात,|Gujarat ATS को|ख़बर मिली|कि समुद्र में drugs|एक boat से दूसरी में जाएँगे।','*12 *April *2025 ki raat,|*Gujarat *ATS ko|*khabar mili|ki samudra mein *drugs|ek boat se *doosri mein jaayenge.',['w_plain_brief@night','w_sea_fishboat@night:c 3'],'dark','GUJARAT ATS'),
('Coast Guard का जहाज़|उसी तरफ़ मुड़ गया,|पर अँधेरे में|उस boat ने|उसे देख लिया।','*Coast *Guard ka jahaaz|usi taraf *mud gaya,|par *andhere mein|us boat ne|use *dekh liya.',['w_sea_ship@night','w_sea_fishboat@night 2'],'danger'),
('पास में ही|समुद्री सरहद थी,|तो उन्होंने|सारे packets पानी में डाले|और भाग निकले।','Paas mein hi|*samudri *sarhad thi,|to unhone|saare *packets *paani mein daale|aur *bhaag nikle.',['w_sea_skiff@blue:b','w_sea_skiff@night:c 2'],'dark','SARHAD PAAS THI'),
('अब जहाज़ ने|दो काम एक साथ किए,|ख़ुद boat का पीछा किया,|और एक छोटी नाव|drugs ढूँढने उतार दी।','Ab jahaaz ne|*2 *kaam ek saath kiye,|khud boat ka *peechha kiya,|aur ek *chhoti *naav|*drugs dhoondhne utaar di.',['w_sea_ship@night:b','w_sea_raid@night 3'],'drive','2 KAAM'),
('Boat तो सरहद पार कर गई,|पर रात के अँधेरे में|जवान लहरों के बीच|एक एक packet|ढूँढते रहे।','Boat to *sarhad *paar kar gayi,|par raat ke *andhere mein|jawan *lehron ke beech|*ek *ek *packet|dhoondhte rahe.',['w_sea_lookout@night:b','w_sea_pickup@night 2'],'drive','EK EK PACKET'),
('और मिल गए|तीन सौ kilo से ज़्यादा drugs,|जो कभी|हमारे शहरों तक|पहुँच ही नहीं पाए।','Aur mil gaye|*300 *kilo se zyada drugs,|jo *kabhi|hamare *shehron tak|pahunch hi *nahi paaye.',['w_sea_custody@dawn','w_sea_custody@dawn:b 2'],'hope','300 KILO'),
('Boat भाग गई,|पर ज़हर|भारत नहीं पहुँचा।','Boat *bhaag gayi,|par *zehar|*Bharat *nahi pahuncha.',['w_sea_ship@dawn'],'hope')],'sea',
'''Smugglers ne 1,800 crore ka maal samudra mein phenk diya. Coast Guard ne raat mein dhoondh nikala. 🌊🇮🇳

12-13 April 2025, Gujarat ke paas. Coast Guard aur Gujarat ATS ne 300 kilo se zyada drugs pakde.

Sources: PIB (Defence), The Tribune
Aakhri photo: Indian Coast Guard / PIB''','#IndianCoastGuard #GujaratATS #SSB #NDA #CDS','w_sea_skiff',('2121529',0,'Asli photo: April 2025, Indian Coast Guard / PIB'))
story('leh-hercules','Raat, pahaad, aur ek plane mein ek mareez','Night evacuation from Leh to Palam, October 2026',[P+'2324922',B+'newsonair.gov.in/iaf-airlifts-critically-ill-civilian-from-leh-to-palam-displaying-operational-readiness/'],'C-130J, late at night, difficult weather, critically ill civilian aged 30, Leh to Palam, then AIIMS. Leh airfield is about 10,700 ft up.',[
('एक आम इंसान|मौत से लड़ रहा था,|और उसके लिए|देर रात को|Air Force ने पूरा plane भेजा।','Ek *aam *insaan|*maut se lad raha tha,|aur uske liye|der *raat ko|*Air *Force ne *poora *plane bheja.',['w_hills_ward@night','w_plain_flight@night 3'],'danger','EK ZINDAGI'),
('October 2026,|Leh,|चारों तरफ़ ऊँचे पहाड़,|और एक तीस साल का मरीज़|जिसकी हालत नाज़ुक थी।','*October *2026,|*Leh,|charon taraf *oonche *pahaad,|aur ek *30 *saal ka mareez|jiski haalat *naazuk thi.',['w_rock_village@night','w_hills_ward:b 3'],'dark','LEH'),
('उसे Delhi के|बड़े hospital की|ज़रूरत थी,|पर सड़क से|वहाँ पहुँचने में दिन लग जाते।','Use *Delhi ke|*bade *hospital ki|zaroorat thi,|par *sadak se|wahan pahunchne mein *din lag jaate.',['w_rock_snowcars@night','w_rock_convoy@night 3'],'danger','DELHI DOOR'),
('तो Air Force को|ख़बर गई,|और बहुत कम वक़्त में|C-130 Hercules|तैयार हो गया।','To *Air *Force ko|*khabar gayi,|aur *bahut *kam waqt mein|*C-130 *Hercules|*taiyaar ho gaya.',['w_plain_brief@night:b','w_plain_scramble@night 2'],'drive','C-130 HERCULES'),
('अँधेरा था,|मौसम ख़राब था,|और पहाड़ों के बीच|उड़ना था,|बहुत सँभलकर।','*Andhera tha,|*mausam *kharaab tha,|aur *pahaadon ke beech|udna tha,|bahut *sambhal kar.',['w_snow_flight@night','w_rock_cockpit@night 3'],'danger','MAUSAM KHARAAB'),
('Leh में|मरीज़ को plane में चढ़ाया गया,|देखभाल शुरू हुई,|और plane|वापस हवा में था।','*Leh mein|mareez ko plane mein *chadhaya gaya,|*dekhbhaal shuru hui,|aur plane|wapas *hawa mein tha.',['w_plain_board@night','w_plain_board@night:b 2'],'drive'),
('Plane Delhi में|Palam पर उतरा,|और वहाँ से मरीज़ को|सीधे AIIMS|ले जाया गया।','Plane *Delhi mein|*Palam par utra,|aur wahan se mareez ko|*seedhe *AIIMS|le jaaya gaya.',['w_plain_land@night','w_plain_hospital@night 2'],'hope','PALAM'),
('न कोई VIP,|न कोई बड़ा नाम,|बस एक|भारतीय की जान।','Na koi *VIP,|na koi *bada *naam,|bas ek|*bhartiya ki *jaan.',['w_plain_flight@dawn','w_plain_salute@dawn 2'],'hope','EK JAAN')],'plain',
'''Ek mareez ke liye Air Force ne raat mein poora plane bheja. ✈️🇮🇳

October 2026, Leh. 30 saal ke mareez ki haalat naazuk thi. Air Force ka C-130J raat ke andhere aur kharaab mausam mein use Delhi laaya, aur wahan se AIIMS.

Sources: PIB (Defence), News On AIR
Aakhri photo: Indian Air Force / PIB''','#IndianAirForce #C130J #Leh #SSB #AFCAT','w_plain_board',('2324922',0,'Asli photo: Leh to Palam, October 2026, Indian Air Force / PIB'))
story('airavat-matha','Ghar lautta warship aur raat ke 11 baje ki pukaar','Fishing vessel Saleth Matha II, off Car Nicobar, 30 to 31 July 2021',[P+'1740981',B+'www.thestatesman.com/india/indian-navy-rescues-7-fishermen-1502988807.html'],'INS Airavat on the way back from Jakarta after COVID relief; distress call 2300 hrs 30 July; 7 crew, 20 m boat, drifting since 29 July with a gearbox defect; wind over 25 knots, swell up to 3.5 m; towed towards harbour.',[
('दो दिन से|समुद्र में बहती boat,|सात लोग,|और radio पर|मदद की एक पुकार।','*2 *din se|samudra mein *behti *boat,|*7 *log,|aur *radio par|madad ki ek *pukaar.',['w_sea_fishboat@rain:b','w_sea_control:b 1'],'danger','7 LOG'),
('July 2021,|Andaman के पास Car Nicobar,|और boat का नाम|Saleth Matha,|जिसका gearbox ख़राब हो चुका था।','*July *2021,|Andaman ke paas *Car *Nicobar,|aur boat ka naam|*Saleth *Matha,|jiska *gearbox kharaab ho chuka tha.',['w_sea_fishboat@dusty','w_sea_fishboat@rain:c 2'],'dark','CAR NICOBAR'),
('Monsoon का मौसम था,|तेज़ हवाएँ,|और साढ़े तीन meter तक|ऊँची लहरें।','*Monsoon ka mausam tha,|tez *hawaayein,|aur *3.5 *meter tak|*oonchi *lehrein.',['w_sea_fishboat@blue','w_sea_ship@storm 2'],'danger','3.5 METER LEHREIN'),
('उसी समय|INS Airavat|Indonesia से लौट रहा था,|जहाँ वो covid की|मदद का सामान देकर आया था।','Usi samay|*INS *Airavat|*Indonesia se laut raha tha,|jahan wo *covid ki|*madad ka samaan de kar aaya tha.',['w_sea_ship@dawn:b','w_sea_ship@dusty 3'],'still','INS AIRAVAT'),
('रात के ग्यारह बजे|उन्होंने वो पुकार सुनी,|और जहाज़|पूरी रफ़्तार से|उनकी तरफ़ मुड़ गया।','Raat ke *11 baje|unhone wo *pukaar suni,|aur jahaaz|*poori *raftaar se|unki taraf *mud gaya.',['w_sea_control','w_sea_ship@storm:b 2'],'drive','RAAT 11 BAJE'),
('Boat तो मिल गई,|पर इतनी लहरों में|रस्सी बाँधना ही|सबसे मुश्किल|काम था।','Boat to *mil gayi,|par itni *lehron mein|*rassi *baandhna hi|*sabse *mushkil|kaam tha.',['w_sea_lookout@night','w_sea_fishnavy@rain 2'],'danger','SABSE MUSHKIL'),
('पर जवानों ने|रस्सी बाँध दी,|और warship|उस छोटी सी boat को|किनारे की तरफ़ ले चला।','Par jawanon ne|rassi *baandh *di,|aur *warship|us *chhoti si *boat ko|*kinaare ki taraf le chala.',['w_sea_fishnavy@dawn','w_sea_fishnavy@dawn:b 3'],'drive'),
('एक मदद ख़त्म हुई थी,|और दूसरी|शुरू हो गई।','Ek *madad khatm hui thi,|aur *doosri|*shuru ho gayi.',['w_sea_rescued@dawn','w_sea_ship@dawn 1'],'hope','7 ZINDAGI')],'sea',
'''Ek madad khatm karke lauta warship, aur raat ke 11 baje doosri pukaar. ⚓🇮🇳

30 July 2021, Car Nicobar ke paas. INS Airavat Indonesia ko covid ki madad de kar laut raha tha, jab usne 7 machhuaaron ki pukaar suni.

Sources: PIB (Defence), The Statesman
Aakhri photo: Indian Navy / PIB''','#IndianNavy #INSAiravat #CarNicobar #SSB #NDA','w_sea_fishnavy',('1740981',1,'Asli photo: Saleth Matha II, July 2021, Indian Navy / PIB'))
story('ganga-tug','Doobte jahaaz se barge par kood gaye 9 log','Tug Ganga-I, off Cinque Island, Andaman, 23 June 2021',[P+'1730171',B+'www.maritime-executive.com/article/indian-coast-guard-rescues-crew-from-sinking-tugboat-in-bay-of-bengal'],'Tug with nine crew left Port Blair on 22 June with a barge of building material for Hutbay; engine room flooded; crew moved to the barge. ICG ships C-146 and C-412 diverted. One leg injury; GB Pant hospital.',[
('जहाज़ डूब रहा था,|और नौ लोगों के पास|बचने की एक ही जगह थी,|पीछे बँधा हुआ|एक barge।','*Jahaaz *doob raha tha,|aur *9 logon ke paas|bachne ki *ek *hi *jagah thi,|*peechhe bandha hua|ek *barge.',['w_sea_barge@dusty','w_sea_barge:b 3'],'danger','9 LOG'),
('June 2021,|Port Blair से|Ganga-1 नाम का tug निकला,|जो सामान से भरे|barge को खींच रहा था।','*June *2021,|*Port *Blair se|*Ganga-1 naam ka *tug nikla,|jo *samaan se bhare|*barge ko kheench raha tha.',['w_sea_drift@dawn','w_sea_cargo@dawn:c 3'],'dark','GANGA-1'),
('अगले दिन|Cinque Island के पास|engine room में|पानी भरने लगा,|और रुका ही नहीं।','Agle din|*Cinque *Island ke paas|*engine *room mein|*paani *bharne laga,|aur *ruka *hi *nahi.',['w_sea_citadel','w_sea_drift:b 2'],'danger','PAANI BHAR GAYA'),
('Crew ने|distress signal भेजा,|और डूबते tug को छोड़कर|सब लोग|barge पर चढ़ गए।','*Crew ne|*distress *signal bheja,|aur *doobte tug ko chhod kar|*sab log|*barge par chadh gaye.',['w_sea_control:b','w_sea_barge@rain 2'],'danger','BARGE PAR'),
('Coast Guard के दो जहाज़|पहले से|समुद्र में थे,|और दोनों|फ़ौरन मोड़ दिए गए।','*Coast *Guard ke *2 jahaaz|*pehle se|samudra mein the,|aur dono|*fauran *mod diye gaye.',['w_sea_ship@dusty:b','w_sea_lookout 3'],'drive','2 JAHAAZ'),
('Port Blair से|और जहाज़ निकले,|जिन पर पानी निकालने की|machines थीं,|और repair team भी।','*Port *Blair se|*aur jahaaz nikle,|jin par *paani *nikaalne ki|*machines thin,|aur *repair *team bhi.',['w_plain_brief@dawn','w_sea_ship@rain 2'],'drive'),
('Coast Guard ने|नौ के नौ लोगों को निकाला,|एक के पैर में चोट थी,|उसे सीधे|hospital पहुँचाया।','Coast Guard ne|*9 ke *9 logon ko nikala,|ek ke *pair mein *chot thi,|use *seedhe|*hospital pahunchaya.',['w_sea_pickup','w_hills_ward 2'],'hope','9 KE 9'),
('सही वक़्त पर लिया|एक फ़ैसला,|और नौ घरों के|चिराग़ बच गए।','*Sahi *waqt par liya|ek *faisla,|aur *9 gharon ke|*chiraag *bach gaye.',['w_sea_rescued@dawn','w_sea_salute@dawn 2'],'hope','9 ZINDAGI')],'sea',
'''Jahaaz doob raha tha, aur 9 log barge par chadh gaye. 🌊🇮🇳

23 June 2021, Cinque Island, Andaman. Tug Ganga-1 ke engine room mein paani bhar gaya. Coast Guard ke jahaazon ne saare 9 logon ko bacha liya.

Sources: PIB (Defence), The Maritime Executive
Aakhri photo: Indian Coast Guard / PIB''','#IndianCoastGuard #Andaman #Rescue #SSB #NDA','w_sea_barge',('1730171',0,'Asli photo: Ganga-I, June 2021, Indian Coast Guard / PIB'))
