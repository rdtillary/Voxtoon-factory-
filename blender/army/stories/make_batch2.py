"""second batch, same short form as make_batch1.py"""
import make_batch1 as m
B='https://';story=m.story
m.ASK.update({'karachi-trident':('तो तीन छोटी boats ने|इतना बड़ा हमला|कैसे कर दिया?','To *3 *chhoti boats ne|itna bada *hamla|*kaise kar diya?',['w_sea_mboats@night:b','w_sea_shiphit@night 2']),
 'meghna-heli':('तो Army ने बिना पुल के|इतनी चौड़ी नदी|कैसे पार की?','To Army ne *bina *pul ke|itni *chaudi *nadi|*kaise paar ki?',['w_flood_airlift:b','w_plain_heliland@night 2']),
 'maldives-cactus':('तो हमारे जवान|इतनी दूर, इतनी जल्दी|कैसे पहुँचे?','To hamare *jawan|itni *door, itni *jaldi|*kaise pahunche?',['w_sea_flightj@night:b','w_desert_landj@night:b 2']),
 'khukri-gorkha':('तो वो वहाँ से|बाहर कैसे निकले?','To wo wahan se|*bahar *kaise nikle?',['w_jungle_march','w_jungle_heliland@rain 1']),
 'lila-norfolk':('तो Navy ने उन्हें|कैसे बचाया?','To *Navy ne unhe|*kaise bachaya?',['w_sea_hijack:c','w_sea_raid 1'])})
story('karachi-trident','3 chhoti boats, aur Karachi port mein aag','Operation Trident, 4 December 1971',[B+'en.wikipedia.org/wiki/Operation_Trident_(1971)',B+'www.thebetterindia.com/122592/operation-trident-indian-navy-1971-karachi-pakistan'],'Reports differ on some hits, so the script names only what both give: PNS Khaibar sunk, Muhafiz, Venus Challenger, the fuel tanks, no Indian loss.',[
('सिर्फ़ तीन छोटी boats,|और एक ही रात में|Karachi का समुद्र|जल उठा।','Sirf *3 *chhoti *boats,|aur ek hi raat mein|*Karachi ka samudra|*jal *utha.',['w_sea_mboats@night','w_sea_shiphit@night:b 2'],'danger','3 BOATS'),
('चार December 1971,|जंग शुरू हो चुकी थी,|और Indian Navy ने|एक ख़तरनाक plan बनाया।','4 December 1971,|*jung shuru ho chuki thi,|aur *Indian *Navy ne|ek khatarnaak *plan banaya.',['w_plain_brief@night:b'],'dark','1971'),
('Plan ये था|कि missile boats|रात के अँधेरे में|Karachi के पास जाएँगी,|क्योंकि रात में Pakistan के plane|हमला नहीं कर सकते थे।','Plan ye tha|ki *missile *boats|raat ke *andhere mein|*Karachi ke paas jayengi,|kyunki raat mein Pakistan ke plane|hamla *nahi kar sakte the.',['w_sea_mboats@night','w_sea_mboats@night:b 3'],'danger'),
('तीन boats थीं,|Nipat, Nirghat और Veer,|और हर एक पर|चार missile लगी थीं।','Teen boats thi,|*Nipat, *Nirghat aur *Veer,|aur har ek par|*4 *missile lagi thi.',['w_sea_launch@night:b'],'drive'),
('रात करीब पौने ग्यारह बजे|Nirghat ने पहली missile छोड़ी,|और Pakistan का जहाज़ Khaibar|समुद्र में डूब गया।','Raat kareeb *10:45 baje|Nirghat ne *pehli *missile chhodi,|aur Pakistan ka jahaaz *Khaibar|samudra mein *doob gaya.',['w_sea_launch@night','w_sea_shiphit@night 2'],'danger','10:45 PM'),
('फिर एक के बाद एक|और missile चलीं,|और Karachi के तेल के tank|जलने लगे।','Phir ek ke baad ek|aur *missile chali,|aur Karachi ke *tel *ke *tank|*jalne lage.',['w_sea_launch@night:b','w_plain_oil@night 2'],'drive'),
('और हमारी तीनों boats|वापस लौट आईं,|एक भी जवान|खोए बिना।','Aur hamari teeno boats|*wapas laut aayi,|*ek *bhi *jawan|*khoye *bina.',['w_sea_mboats@dawn:b'],'hope','0 NUKSAN'),
('इसीलिए हर साल|चार December को|हम Navy Day मनाते हैं।','Isiliye har saal|*4 *December ko|hum *Navy *Day manate hain.',['w_sea_salute@dawn'],'hope','NAVY DAY')],'sea',
'''Sirf 3 chhoti boats, aur ek hi raat mein Karachi ka samudra jal utha. 🇮🇳⚓

4 December 1971, Operation Trident. INS Nipat, INS Nirghat aur INS Veer raat ke andhere mein Karachi ke paas pahunchi, missile chalayi, aur bina ek bhi nuksan ke laut aayi.

Isiliye 4 December ko Navy Day hota hai.

Sources: Wikipedia, The Better India''','#NavyDay #OperationTrident #IndianNavy #SSB #CDS','w_sea_launch@night')
story('meghna-heli','Pul toota, to Army ud kar nadi paar kar gayi','Meghna Heli Bridge, 9-12 December 1971',[B+'en.wikipedia.org/wiki/Meghna_Heli_Bridge',B+'theprint.in/defence/tangail-drop-meghna-heli-lift-iaf-ops-that-gave-india-edge-over-pakistan-in-1971-bangladesh-war/2404438'],'Helicopters: 14 or 12 Mi-4 in the reports, so the script says "about a dozen". River 4000 yards = about 3.6 km at the narrowest point.',[
('सामने चौड़ी नदी,|पुल उड़ा दिया गया,|और Dhaka|उस पार था।','Saamne *chaudi *nadi,|*pul uda diya gaya,|aur *Dhaka|*us *paar tha.',['w_flood_gorge','w_flood_gorge:b 1'],'danger','PUL TOOTA'),
('December 1971,|हमारी Army|Dhaka की तरफ़ बढ़ रही थी,|पर बीच में थी Meghna नदी,|जो तीन kilometre से भी|ज़्यादा चौड़ी थी।','December 1971,|hamari *Army|*Dhaka ki taraf badh rahi thi,|par beech mein thi *Meghna nadi,|jo *3 *kilometre se bhi|zyada chaudi thi.',['w_hills_march@dawn','w_flood_airlift 3'],'dark','MEGHNA'),
('दुश्मन ने जाते जाते|पुल तोड़ दिया था,|ताकि हमारी सेना|यहीं रुक जाए।','*Dushman ne jaate jaate|*pul *tod diya tha,|taaki hamari sena|yahin *ruk jaye.',['w_flood_gorge:c'],'sad'),
('तब Lieutenant General Sagat Singh का plan था,|पुल नहीं है,|तो हम उड़कर जाएँगे।','Tab Lieutenant General *Sagat *Singh ka plan tha,|*pul nahi hai,|to hum *ud *kar jayenge.',['w_plain_brief@night:b'],'drive','UD KAR'),
('नौ December की रात,|करीब एक दर्जन helicopter|जवानों को लेकर|नदी के ऊपर से उड़े।','9 December ki raat,|kareeb *ek *darjan helicopter|jawanon ko lekar|*nadi ke upar se ude.',['w_flood_airlift@night','w_flood_airlift@night:b 2'],'drive'),
('उस पार|न कोई light थी, न runway,|बस खेतों में|torch जलाकर|उतरने की जगह बनाई गई।','Us paar|na koi *light thi, na *runway,|bas *kheton mein|*torch jala kar|utarne ki jagah banayi gayi.',['w_plain_heliland@night','w_plain_heliland@night:c 2'],'danger','TORCH'),
('Helicopter बार बार|आते और जाते रहे,|और कुछ ही दिनों में|पूरी brigade|नदी पार कर चुकी थी।','Helicopter *baar *baar|aate aur jaate rahe,|aur kuch hi dinon mein|*poori *brigade|nadi *paar kar chuki thi.',['w_flood_airlift@dawn:b','w_plain_heliland@dawn:b 2'],'hope','POORI BRIGADE'),
('और सोलह December को|Dhaka में Pakistan की सेना ने|हथियार डाल दिए।','Aur *16 *December ko|Dhaka mein Pakistan ki sena ne|*hathiyaar daal diye.',['w_plain_salute@dawn'],'hope','16 DECEMBER')],'plain',
'''Pul toot chuka tha. To hamari Army nadi ke upar se ud kar gayi. 🇮🇳🚁

December 1971, Meghna nadi. Kheton mein torch jala kar raat mein helicopter utaare gaye, aur kuch hi dinon mein poori brigade us paar thi. 16 December ko Dhaka mein surrender hua.

Sources: Wikipedia, ThePrint''','#1971War #VijayDiwas #IndianArmy #IndianAirForce #SSB','w_flood_airlift')
story('maldives-cactus','Madad maangi, aur usi raat jawan utar gaye','Operation Cactus, Maldives, 3-4 November 1988',[B+'migflug.com/afterburner/operation-cactus-1988-iaf-il-76-maldives-hulhule-night-landing/',B+'en.wikipedia.org/wiki/1988_Maldives_coup_attempt'],'Attackers 80 to 200 in the reports, so no number is given. Some hostages died at sea; the script does not claim that all were saved.',[
('एक देश पर|हमला हुआ,|राष्ट्रपति छिपे हुए थे,|और मदद की पुकार|India तक पहुँची।','Ek *desh par|*hamla hua,|rashtrapati *chhipe hue the,|aur *madad ki pukaar|*India tak pahunchi.',['w_desert_smoke@dawn','w_desert_brief@night:b 2'],'danger','MADAD'),
('तीन November 1988,|Maldives की राजधानी में|हथियारबंद लोग|समुद्र के रास्ते घुस आए।','3 November 1988,|*Maldives ki rajdhani mein|*hathiyaarband log|*samudra ke raaste ghus aaye.',['w_sea_raid@dawn','w_desert_smoke@dawn:b 2'],'danger','MALDIVES'),
('राष्ट्रपति Gayoom ने|कई देशों से मदद माँगी,|और India ने|कुछ ही घंटों में हाँ कर दी।','Rashtrapati *Gayoom ne|kai *deshon se madad maangi,|aur *India ne|kuch hi ghanton mein *haan kar di.',['w_plain_brief@night'],'dark'),
('शाम छह बजे|Agra से दो बड़े plane उड़े,|जिनमें तीन सौ से ज़्यादा|Para के जवान थे।','Shaam *6 baje|*Agra se do bade plane ude,|jinme *300 se zyada|*Para ke jawan the.',['w_sea_flightj@dawn','w_sea_flightj@night:b 2'],'drive','AGRA SE'),
('पर runway पर|अँधेरा था,|और किसी को नहीं पता था|कि नीचे दुश्मन है|या दोस्त।','Par *runway par|*andhera tha,|aur kisi ko *nahi pata tha|ki neeche *dushman hai|ya *dost.',['w_desert_landj@night:b'],'danger'),
('Pilot के कहने पर|runway की lights|बस कुछ second के लिए जलीं,|और रात नौ अड़तालीस पर|plane उतर गया।','Pilot ke kehne par|runway ki *lights|bas *kuch *second ke liye jali,|aur raat *9:48 par|plane *utar gaya.',['w_desert_landj@night'],'drive','9:48 PM'),
('जवानों ने airport लिया,|boats से राजधानी पहुँचे,|और रात सवा दो बजे|राष्ट्रपति सुरक्षित थे।','Jawanon ne *airport liya,|*boats se rajdhani pahunche,|aur raat *2:15 baje|rashtrapati *surakshit the.',['w_desert_march@night','w_sea_raid@night 1','w_desert_salute@night:b 2'],'hope','SURAKSHIT'),
('जो हमलावर|जहाज़ लेकर भागे,|उन्हें Indian Navy ने|समुद्र में ही पकड़ लिया।','Jo hamlawar|*jahaaz lekar bhaage,|unhe *Indian *Navy ne|samudra mein hi *pakad liya.',['w_sea_shipheli@dawn','w_sea_custody 2'],'hope')],'desert',
'''Madad maangi gayi, aur usi raat hamare jawan doosre desh mein utar gaye. 🇮🇳✈️

3 November 1988, Operation Cactus. Maldives par hamla hua, to Agra se Para ke jawan ude aur raat 9:48 par andhere runway par utre. Raat 2:15 baje tak rashtrapati surakshit the.

Sources: MiGFlug, Wikipedia''','#OperationCactus #ParaRegiment #IndianAirForce #SSB #CDS','w_desert_landj@night')
story('khukri-gorkha','Jungle mein ghire 223 jawan','Operation Khukri, Sierra Leone, July 2000',[B+'en.wikipedia.org/wiki/Operation_Khukri',B+'www.tribuneindia.com/news/himachal/indias-peacekeeping-triumph-operation-khukri-turns-25'],'223 (Wikipedia) or 234 (Tribune) men, so "more than 220". One Indian soldier died: Havaldar Krishan Kumar. He is named in the script.',[
('Africa के जंगल में|दो सौ बीस से ज़्यादा|Indian जवान|दुश्मनों से घिरे हुए थे।','*Africa ke jungle mein|*220 *se *zyada|Indian jawan|dushmanon se *ghire hue the.',['w_jungle_post','w_jungle_march:b 2'],'danger','GHIRE HUE'),
('साल 2000,|देश Sierra Leone,|जहाँ हमारे जवान|UN के लिए|शांति बनाए रखने गए थे।','Saal *2000,|desh *Sierra *Leone,|jahan hamare jawan|*UN ke liye|*shaanti banaye rakhne gaye the.',['w_jungle_convoy','w_jungle_convoy:b 2'],'still','SIERRA LEONE'),
('पर Kailahun में|बाग़ियों ने|Gorkha Rifles की|दो company को घेर लिया,|और बाहर का रास्ता बंद था।','Par *Kailahun mein|baagiyon ne|*Gorkha *Rifles ki|do company ko *gher liya,|aur bahar ka *raasta *band tha.',['w_jungle_post:b','w_jungle_post:c 2'],'danger'),
('करीब दो महीने तक|वो वहीं घिरे रहे,|पर हिम्मत नहीं हारी।','Kareeb *2 *mahine tak|wo wahin ghire rahe,|par *himmat *nahi *haari.',['w_jungle_brief'],'drive','2 MAHINE'),
('फिर पंद्रह July की सुबह,|तेज़ बारिश में|Operation Khukri शुरू हुआ।','Phir *15 *July ki subah,|tez *baarish mein|*Operation *Khukri shuru hua.',['w_jungle_choppers@rain','w_jungle_march@rain 1'],'drive','KHUKRI'),
('आसमान से helicopter आए,|और घिरे हुए जवान|रास्ता बनाते हुए|बाहर निकल पड़े।','Aasmaan se *helicopter aaye,|aur ghire hue jawan|*raasta banate hue|*bahar nikal pade.',['w_jungle_heliland@rain','w_jungle_march@rain:b 2'],'drive'),
('अगले दिन शाम तक|सारी company|अपने base पर वापस थीं।','Agle din *shaam tak|saari company|apne base par *wapas thi.',['w_jungle_convoy:b'],'hope','WAPAS'),
('इस operation में|Havaldar Krishan Kumar|शहीद हुए,|और उनका नाम|हमें याद रखना चाहिए।','Is operation mein|Havaldar *Krishan *Kumar|*shaheed hue,|aur unka *naam|hamein yaad rakhna chahiye.',['w_jungle_salute'],'sad')],'jungle',
'''Africa ke jungle mein 220 se zyada Indian jawan ghire hue the, kareeb 2 mahine tak. 🇮🇳

July 2000, Sierra Leone, Operation Khukri. Tez baarish mein helicopter aur zameeni daste pahunche, aur agle din tak sab base par wapas the. Havaldar Krishan Kumar is operation mein shaheed hue.

Sources: Wikipedia, The Tribune''','#OperationKhukri #GorkhaRifles #IndianArmy #SSB #CDS','w_jungle_post')
story('lila-norfolk','21 log jahaaz mein chhipe the, aur commando aa gaye','MV Lila Norfolk, 4-5 January 2024',[B+'news.usni.org/2024/01/07/indian-navy-retakes-merchant-ship-from-armed-hijackers-in-the-arabian-sea',B+'theprint.in/world/indian-navy-rescues-all-21-crew-of-hijacked-vessel-off-somalia-coast/1912477/'],'No hijackers were found on board: the Navy says they probably fled after its warning. The script says so.',[
('जहाज़ पर|हथियारबंद लुटेरे चढ़ गए,|और इक्कीस लोग|एक कमरे में|बंद हो गए।','Jahaaz par|*hathiyaarband lutere chadh gaye,|aur *21 log|ek *kamre mein|*band ho gaye.',['w_sea_hijack','w_sea_hijack:b 2'],'danger','21 LOG'),
('चार January 2024,|Somalia से दूर|Arabian Sea में|MV Lila Norfolk जहाज़ पर|पाँच छह लुटेरे चढ़ आए।','4 January 2024,|*Somalia se door|*Arabian *Sea mein|*MV *Lila *Norfolk jahaaz par|*5-6 lutere chadh aaye.',['w_sea_raid:b','w_sea_hijack 2'],'dark','2024'),
('Crew में पंद्रह Indian थे,|और सब भागकर|जहाज़ के सुरक्षित कमरे में|छिप गए,|जिसे citadel कहते हैं।','Crew mein *15 *Indian the,|aur sab bhaag kar|jahaaz ke *surakshit *kamre mein|chhip gaye,|jise *citadel kehte hain.',['w_sea_hijack:c'],'danger','CITADEL'),
('खबर मिलते ही|Indian Navy ने|अपना जहाज़ INS Chennai|उसी तरफ़ मोड़ दिया।','Khabar milte hi|*Indian *Navy ne|apna jahaaz *INS *Chennai|usi taraf *mod diya.',['w_sea_shipheli','w_sea_shipheli:b 2'],'drive','INS CHENNAI'),
('ऊपर से plane और drone|नज़र रख रहे थे,|और Navy ने चेतावनी दी,|जहाज़ छोड़ दो।','Upar se *plane aur *drone|nazar rakh rahe the,|aur Navy ne *chetavni di,|*jahaaz *chhod *do.',['w_sea_flight@dawn','w_sea_flight@dawn:b 2'],'danger'),
('अगले दिन|MARCOS commando|जहाज़ पर चढ़े,|और हर कमरे की|तलाशी ली।','Agle din|*MARCOS commando|jahaaz par *chadhe,|aur har kamre ki|*talaashi li.',['w_sea_raid','w_sea_raid:b 2'],'drive','MARCOS'),
('लुटेरे शायद डरकर|पहले ही भाग चुके थे,|और इक्कीस के इक्कीस लोग|सुरक्षित बाहर आए।','Lutere shayad *darr kar|pehle hi *bhaag chuke the,|aur *21 *ke *21 log|*surakshit bahar aaye.',['w_sea_salute@dawn','w_sea_shipheli@dawn:b 2'],'hope','21 / 21')],'sea',
'''Jahaaz par lutere chadh gaye, aur 21 log ek kamre mein band ho gaye. Phir MARCOS aaye. 🇮🇳⚓

January 2024, MV Lila Norfolk, Arabian Sea. INS Chennai pahuncha, chetavni di, aur commando jahaaz par chadhe. Sab 21 log surakshit nikle, jinme 15 Indian the.

Sources: USNI News, ThePrint''','#MARCOS #IndianNavy #INSChennai #SSB #CDS','w_sea_hijack')
