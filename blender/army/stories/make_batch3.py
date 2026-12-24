"""third batch, same short form as make_batch1.py"""
import make_batch1 as m
B='https://';story=m.story
m.ASK.update({'rezang-la':('तो उस रात|वहाँ क्या हुआ था,|और वो पीछे क्यों नहीं हटे?','To us raat|wahan *kya hua tha,|aur wo peeche *kyun nahi hate?',['w_snow_post@night:b','w_snow_march@storm 2']),
 'tangail-para':('तो इतने जवान|दुश्मन के पीछे|कैसे पहुँचे?','To itne *jawan|*dushman ke *peeche|*kaise pahunche?',['w_plain_paradrop@dawn:c','w_plain_paradrop@dawn:b 1']),
 'yemen-rahat':('तो Navy ने उन्हें|वहाँ से कैसे निकाला?','To *Navy ne unhe|wahan se *kaise nikala?',['w_sea_ferry:b','w_sea_shipheli@dawn 1'])})
story('rezang-la','120 jawan, minus 30 degree, aur aakhri goli tak','Battle of Rezang La, 18 November 1962',[B+'en.wikipedia.org/wiki/Battle_of_Rezang_La',B+'theprint.in/world/rezang-la-1962-when-120-indian-soldiers-fought-to-the-end-wiped-out-over-1000-chinese-troops/1176198'],'Enemy numbers and losses are disputed between Indian and Chinese sources, so the script gives none. 114 of 120 killed is in both reports.',[
('एक सौ बीस जवान,|माइनस तीस degree ठंड,|और उनमें से|एक सौ चौदह|कभी वापस नहीं आए।','*120 jawan,|*minus *30 degree thand,|aur unme se|*114|kabhi *wapas nahi aaye.',['w_snow_post@storm','w_snow_march@storm:b 2'],'danger','120 JAWAN'),
('अठारह November 1962,|Ladakh का Rezang La,|जहाँ Major Shaitan Singh|और उनकी Charlie company|चौकी पर तैनात थी।','18 November 1962,|Ladakh ka *Rezang *La,|jahan Major *Shaitan *Singh|aur unki *Charlie company|chauki par tainaat thi.',['w_snow_post@day','w_snow_brief@day 3'],'dark','1962'),
('उनके पास|पुरानी rifle थीं,|और बीच में पहाड़ था,|इसलिए तोपों की मदद भी|नहीं मिल सकती थी।','Unke paas|*purani rifle thi,|aur beech mein *pahaad tha,|isliye *topon ki madad bhi|*nahi mil sakti thi.',['w_snow_post@day:b','w_snow_march@dawn 2'],'dark'),
('फिर एक के बाद एक|हमले होते गए,|और हमारे जवान|डटे रहे।','Phir *ek ke baad *ek|*hamle hote gaye,|aur hamare jawan|*date *rahe.',['w_snow_march@night','w_snow_post@night:b 2'],'danger'),
('Major Shaitan Singh|एक post से दूसरी post तक|जाते रहे,|और गोली लगने के बाद भी|हौसला देते रहे।','Major *Shaitan *Singh|ek post se *doosri post tak|jaate rahe,|aur *goli lagne ke baad bhi|*hausla dete rahe.',['w_snow_post@night','w_snow_brief@night:b 3'],'drive','DATE RAHE'),
('महीनों बाद|उसी बर्फ़ के नीचे|search party को|हमारे शहीद मिले,|कुछ के हाथ में|अब भी बंदूक थी।','*Mahinon baad|usi *baraf ke neeche|search party ko|hamare *shaheed mile,|kuch ke haath mein|ab bhi *bandook thi.',['w_snow_march@dawn','w_snow_march@dawn:b 2'],'sad'),
('Major Shaitan Singh को मिला|परम वीर चक्र,|और उनकी company को मिले|आठ वीर चक्र।','Major Shaitan Singh ko mila|*Param *Vir *Chakra,|aur unki company ko mile|*8 *Vir *Chakra.',['w_snow_salute@dawn'],'hope','PARAM VIR CHAKRA'),
('सामने मौत थी,|पर उन्होंने|देश चुना।','Saamne *maut thi,|par unhone|*desh chuna.',['w_snow_salute@dawn:b'],'hope')],'snow',
'''120 jawan. Minus 30 degree. 114 kabhi wapas nahi aaye. 🇮🇳🙏

18 November 1962, Rezang La, Ladakh. 13 Kumaon ki Charlie company, Major Shaitan Singh ke saath, aakhri tak dati rahi. Major Shaitan Singh ko Param Vir Chakra mila.

Sources: Wikipedia, ThePrint''','#RezangLa #ShaitanSingh #ParamVirChakra #IndianArmy #SSB','w_snow_post@storm')
story('tangail-para','Dushman ke peeche aasmaan se utre 750 jawan','Tangail Airdrop, 11 December 1971',[B+'en.wikipedia.org/wiki/Tangail_Airdrop',B+'www.tribuneindia.com/news/features/lt-col-pannu-maha-vir-of-2-para-297878'],'750 men of 2 Para (Wikipedia); ThePrint says nearly 1000 with supporting units, so "more than 700".',[
('आसमान से|सात सौ से ज़्यादा जवान|दुश्मन के पीछे|उतर रहे थे।','*Aasmaan se|*700 *se *zyada jawan|dushman ke *peeche|*utar rahe the.',['w_plain_paradrop@dawn','w_plain_paradrop@dawn:b 2'],'danger','700+ JAWAN'),
('ग्यारह December 1971,|हमारी Army को|जल्दी से जल्दी|Dhaka पहुँचना था।','11 December 1971,|hamari *Army ko|*jaldi *se *jaldi|*Dhaka pahunchna tha.',['w_hills_march@dawn','w_plain_convoy@dawn 1'],'dark','1971'),
('और दुश्मन की एक पूरी brigade|पीछे हटकर|Dhaka को बचाने|जा रही थी।','Aur *dushman ki ek poori *brigade|peeche hat kar|*Dhaka ko bachane|jaa rahi thi.',['w_plain_convoy@dawn:b'],'danger'),
('उनका रास्ता|Poongli नाम के|एक पुल से जाता था,|और वही पुल|हमें चाहिए था।','Unka raasta|*Poongli naam ke|ek *pul se jaata tha,|aur wahi *pul|hamein *chahiye tha.',['w_plain_brief@dawn:b'],'dark','POONGLI PUL'),
('शाम को plane आए,|और Lieutenant Colonel Pannu के साथ|2 Para के जवान|एक के बाद एक|कूद गए।','*Shaam ko plane aaye,|aur Lieutenant Colonel *Pannu ke saath|*2 *Para ke jawan|ek ke baad ek|*kood gaye.',['w_plain_paradrop@dawn:c','w_plain_paradrop@dawn 2'],'drive','2 PARA'),
('कुछ तोपें|तालाब में जा गिरीं,|फिर भी रात आठ बजे तक|पुल हमारा था।','Kuch *topein|*talaab mein jaa giri,|phir bhi raat *8 baje tak|pul *hamara tha.',['w_plain_paradrop@night:b','w_plain_march@night 1'],'drive','8 BAJE'),
('रात भर|दुश्मन ने हमले किए,|पर जवानों ने|पुल नहीं छोड़ा।','*Raat bhar|dushman ne *hamle kiye,|par jawanon ne|pul *nahi *chhoda.',['w_plain_post@night','w_plain_post@night:b 2'],'danger'),
('पाँच दिन बाद|Dhaka में|Pakistan की सेना ने|हथियार डाल दिए।','*5 din baad|*Dhaka mein|Pakistan ki sena ne|*hathiyaar daal diye.',['w_plain_salute@dawn'],'hope','16 DECEMBER')],'plain',
'''Aasmaan se 700 se zyada jawan, dushman ke theek peeche. 🇮🇳🪂

11 December 1971, Tangail. 2 Para ne Poongli pul par kabza kiya aur raat bhar use pakde rakha. 5 din baad Dhaka mein surrender hua.

Sources: Wikipedia, The Tribune''','#Tangail #2Para #ParaRegiment #1971War #SSB','w_plain_paradrop@dawn')
story('yemen-rahat','Jung ke beech se 5000 se zyada log nikale','Operation Raahat, Yemen, March-April 2015',[B+'en.wikipedia.org/wiki/Operation_Raahat',B+'www.governancenow.com/news/regular-story/warship-dodges-bombardment-rescue-indians-yemen'],'Totals: 5600 people, 4640 Indians and 960 foreigners. Small boats because of shelling: INS Mumbai, 4 April.',[
('शहर पर बम गिर रहे थे,|और हज़ारों Indian|वहाँ फँसे हुए थे।','Shehar par *bam gir rahe the,|aur *hazaaron *Indian|wahan *phanse hue the.',['w_desert_smoke','w_desert_people 2'],'danger','PHANSE HUE'),
('ये है साल 2015,|और देश Yemen,|जहाँ जंग छिड़ चुकी थी,|और हवाई रास्ता|लगभग बंद था।','Ye hai saal *2015,|aur desh *Yemen,|jahan *jung chhid chuki thi,|aur *hawai raasta|lagbhag *band tha.',['w_desert_smoke@dawn','w_desert_smoke:b 3'],'dark','YEMEN 2015'),
('तब Indian Navy ने|INS Sumitra को|Aden शहर की तरफ़ भेजा।','Tab *Indian *Navy ne|*INS *Sumitra ko|*Aden shehar ki taraf bheja.',['w_sea_shipheli@dawn'],'drive'),
('और पहली ही बार में|वो करीब साढ़े तीन सौ लोगों को|वहाँ से निकाल लाया।','Aur *pehli hi baar mein|wo kareeb *350 logon ko|wahan se *nikaal laaya.',['w_sea_ferry','w_desert_people:b 2'],'hope','350 LOG'),
('कुछ दिन बाद|INS Mumbai पहुँचा,|पर गोलाबारी इतनी थी|कि जहाज़ किनारे पर|लग ही नहीं पाया।','Kuch din baad|*INS *Mumbai pahuncha,|par *golabaari itni thi|ki jahaaz *kinaare par|lag hi *nahi paaya.',['w_sea_shipheli','w_desert_smoke:b 2'],'danger'),
('तो छोटी छोटी boats में|लोगों को बिठाकर|जहाज़ तक लाया गया।','To *chhoti chhoti *boats mein|logon ko bitha kar|*jahaaz tak laaya gaya.',['w_sea_ferry:b','w_sea_ferry 1'],'drive'),
('Air Force और Air India ने भी|साथ दिया,|और कुल मिलाकर|पाँच हज़ार छह सौ लोग|बचाए गए।','*Air *Force aur *Air *India ne bhi|saath diya,|aur kul mila kar|*5600 log|*bachaye gaye.',['w_desert_board@dawn','w_desert_board@dawn:b 2'],'hope','5600 LOG'),
('और उनमें|नौ सौ साठ लोग|दूसरे देशों के थे,|क्योंकि जान बचाते वक़्त|passport नहीं देखा जाता।','Aur unme|*960 log|*doosre *deshon ke the,|kyunki jaan bachate waqt|*passport nahi dekha jaata.',['w_desert_flight@dawn'],'hope','960')],'sea',
'''Shehar par bam gir rahe the, aur hazaaron Indian phanse hue the. 🇮🇳⚓

2015, Yemen, Operation Raahat. INS Sumitra, INS Mumbai, INS Tarkash, Air Force aur Air India ne milkar 5600 log nikale, jinme 960 doosre deshon ke the.

Sources: Wikipedia, Governance Now''','#OperationRaahat #IndianNavy #IndianAirForce #SSB #CDS','w_sea_ferry')
