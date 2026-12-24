"""fifth batch, same short form as make_batch1.py; facts from official PIB releases plus a second report, real PIB photo at the end"""
import make_batch1 as m
B='https://';P=B+'pib.gov.in/PressReleasePage.aspx?PRID=';story=m.story
m.ASK.update({
 'golden-arsenal':('तो उस बंद कमरे तक|मदद कैसे पहुँची?','To us *band *kamre tak|madad *kaise pahunchi?',['w_sea_hijack:c','w_sea_ship@dawn 2']),
 'msc-sky':('तो missile लगने के बाद|वो जहाज़ कैसे बचा?','To *missile lagne ke baad|wo jahaaz *kaise bacha?',['w_sea_fireship@night:c','w_sea_ship@night 2']),
 'reini-bridge':('तो टूटा हुआ रास्ता|इतनी जल्दी कैसे जुड़ा?','To *toota hua raasta|itni jaldi *kaise juda?',['w_valley_gorge:c','w_valley_bridge 2']),
 'teesta-bridge':('तो नदी के ऊपर|इतना लंबा पुल कैसे बना?','To *nadi ke upar|itna lamba *pul *kaise bana?',['w_valley_gorge:b','w_valley_bridge:c 2']),
 'sudan-c17':('तो इतना बड़ा plane|वहाँ से कैसे निकला?','To itna *bada plane|wahan se *kaise nikla?',['w_desert_landj@night','w_desert_landj@night:b 2']),
 'kalamma-dat':('तो एक छोटे से signal ने|उन्हें कैसे बचाया?','To ek chhote se *signal ne|unhe *kaise bachaya?',['w_sea_fishboat@dawn:c','w_sea_ship@storm 2']),
 'beed-flood':('तो पानी से घिरे लोग|बाहर कैसे निकले?','To *paani se ghire log|bahar *kaise nikle?',['w_flood_choppers:b','w_flood_flood 2']),
 'sea-queen':('तो उन तीन लोगों तक|Coast Guard कैसे पहुँचा?','To un *3 logon tak|*Coast *Guard *kaise pahuncha?',['w_sea_fishboat@dusty','w_sea_ship@dusty:b 2'])})
story('golden-arsenal','21 log, ek band kamra, bahar lutere','INS Trikand and MV Golden Arsenal, 1 to 2 July 2026',[P+'2280434',B+'theprint.in/india/ins-trikand-foils-piracy-attempt-on-foreign-flagged-merchant-ship-in-gulf-of-aden/2975969/'],'21 crew with one Indian, citadel, bridge damaged, 300 nautical miles east-northeast of Djibouti, no suspicious person found by the boarding team, P-8I overhead. Nobody was captured: not claimed.',[
('जहाज़ पर हमला हुआ,|और इक्कीस लोग|एक बंद कमरे में|छुप गए।','Jahaaz par *hamla hua,|aur *21 *log|ek *band *kamre mein|chhup gaye.',['w_sea_hijack','w_sea_hijack:b 3'],'danger','21 LOG'),
('ये है July 2026,|Aden की खाड़ी,|और जहाज़ का नाम|Golden Arsenal।','Ye hai *July 2026,|*Aden ki khaadi,|aur jahaaz ka naam|*Golden *Arsenal.',['w_sea_hijack@dusty','w_sea_hijack@dusty:b 3'],'dark','GULF OF ADEN'),
('बड़े जहाज़ों में|एक मज़बूत कमरा होता है,|जिसे citadel कहते हैं,|और crew|उसी में बंद हो गया।','Bade jahaazon mein|ek *mazboot *kamra hota hai,|jise *citadel kehte hain,|aur crew|usi mein *band ho gaya.',['w_sea_hijack@dawn:c','w_sea_hijack@dawn 3'],'still','CITADEL'),
('ऊपर bridge पर|नुक़सान हो चुका था,|और इन लोगों में|एक Indian भी था।','Upar *bridge par|*nuksaan ho chuka tha,|aur in logon mein|ek *Indian bhi tha.',['w_sea_hijack@night','w_sea_hijack@night:b 2'],'danger'),
('ख़बर मिलते ही|INS Trikand|उस तरफ़ मुड़ गया,|और आसमान से|Navy का P-8I नज़र रखने लगा।','Khabar milte hi|*INS *Trikand|us taraf *mud gaya,|aur aasmaan se|Navy ka *P-8I nazar rakhne laga.',['w_sea_ship@dawn:b','w_sea_patrol@dawn 3'],'drive','INS TRIKAND'),
('अगली सुबह|commando जहाज़ पर चढ़े,|और एक एक कोना|छान मारा।','Agli *subah|*commando jahaaz par chadhe,|aur ek ek *kona|chhaan maara.',['w_sea_raid@dawn','w_sea_raid@dawn:b 2'],'drive'),
('अंदर कोई लुटेरा|नहीं मिला,|और तब जाकर|उस कमरे का दरवाज़ा खुला।','Andar koi *lutera|*nahi mila,|aur tab jaakar|us kamre ka *darwaza *khula.',['w_sea_shipheli@dawn','w_sea_shipheli@dawn:b 2'],'hope'),
('इक्कीस के इक्कीस|सुरक्षित थे,|और जहाज़|अपने सफ़र पर निकल गया।','*21 ke *21|*surakshit the,|aur jahaaz|apne *safar par nikal gaya.',['w_sea_ship@dawn'],'hope','SAB SURAKSHIT')],'sea',
'''Jahaaz par hamla. 21 log ek band kamre mein. Aur phir aayi Indian Navy. 🇮🇳⚓

July 2026, Gulf of Aden. INS Trikand ke commando MV Golden Arsenal par chadhe, poora jahaaz check kiya, aur saare 21 log surakshit nikle.

Sources: PIB (Ministry of Defence), ThePrint / PTI
Aakhri photo: Indian Navy / PIB''','#INSTrikand #IndianNavy #MARCOS #SSB #CDS','w_sea_raid@dawn',('2280434',2,'Asli photo: MV Golden Arsenal, July 2026, Indian Navy / PIB'))
story('msc-sky','Jahaaz par missile, andar 13 Indian','INS Kolkata and MSC Sky II, 4 to 5 March 2024',[P+'2011785',B+'maritime-executive.com/article/video-indian-navy-assists-msc-ship-with-fire-after-houthi-attack'],'Attack 4 March, INS Kolkata there by 10:30 PM IST, 12 man fire team early on 5 March, EOD team, 23 crew with 13 Indians, nobody hurt.',[
('समुद्र के बीच|एक जहाज़ पर|missile गिरी,|और उस पर|तेरह Indian थे।','Samudra ke beech|ek jahaaz par|*missile giri,|aur us par|*13 *Indian the.',['w_sea_fireship@dawn:c','w_sea_fireship 3'],'danger','MISSILE'),
('चार March 2024,|Aden से करीब|एक सौ सत्तर kilometer दूर,|containers से भरा|MSC Sky Two।','4 March 2024,|*Aden se kareeb|*170 *kilometer door,|*containers se bhara|*MSC *Sky *II.',['w_sea_fireship:b','w_sea_fireship:c 3'],'dark','4 MARCH 2024'),
('धमाके के बाद|containers में आग लग गई,|और captain ने|मदद के लिए आवाज़ दी।','*Dhamake ke baad|containers mein *aag lag gayi,|aur captain ne|*madad ke liye awaaz di.',['w_sea_fireship@dawn','w_sea_fireship@dawn:b 2'],'danger'),
('पास में गश्त पर था|INS Kolkata,|और वो उसी रात|साढ़े दस बजे तक|वहाँ पहुँच गया।','Paas mein *gasht par tha|*INS *Kolkata,|aur wo usi *raat|saadhe *das baje tak|wahan *pahunch gaya.',['w_sea_ship@night:b','w_sea_ship@night 3'],'drive','INS KOLKATA'),
('पहले उसने|जले हुए जहाज़ को|ख़तरे वाले इलाके से|बाहर निकाला।','Pehle usne|*jale hue jahaaz ko|*khatre wale ilaake se|*bahar nikala.',['w_sea_fireship@night','w_sea_fireship@night:b 2'],'still'),
('फिर सुबह होने से पहले|Navy के बारह जवान|उस पर चढ़े,|और आग से|सीधे लड़े।','Phir subah hone se pehle|Navy ke *12 *jawan|us par chadhe,|aur *aag se|*seedhe *lade.',['w_sea_firehose@night','w_sea_firehose@night:b 3'],'drive','12 JAWAN'),
('साथ में एक|bomb squad भी था,|जिसने देखा|कि कोई और ख़तरा|बाकी तो नहीं।','Saath mein ek|*bomb *squad bhi tha,|jisne dekha|ki koi aur *khatra|baaki to nahi.',['w_sea_raid@dawn:b','w_sea_firehose@dawn 3'],'still'),
('आग बुझ गई,|और जहाज़ के|सभी तेईस लोग|सुरक्षित थे।','*Aag *bujh gayi,|aur jahaaz ke|sabhi *23 *log|*surakshit the.',['w_sea_ship@dawn'],'hope','23 LOG')],'sea',
'''Samudra ke beech missile giri. Jahaaz par 13 Indian the. 🔥🇮🇳

4 March 2024, Gulf of Aden. INS Kolkata usi raat pahuncha, aur Navy ke 12 jawanon ne jahaaz par chadh kar aag bujhayi. Saare 23 log surakshit.

Sources: PIB (Ministry of Defence), The Maritime Executive
Aakhri photo: Indian Navy / PIB''','#INSKolkata #IndianNavy #GulfOfAden #SSB #CDS','w_sea_fireship@night',('2011785',2,'Asli photo: MSC Sky II, March 2024, Indian Navy / PIB'))
story('reini-bridge','Baadh pul le gayi, 13 gaon kat gaye','BRO bridge at Reini, Chamoli, February to March 2021',[P+'1702755',B+'swarajyamag.com/amp/story/insta/bro-restores-connectivity-to-13-border-villages-in-uttarakhands-chamoli-builds-200-feet-bailey-bridge-in-record-26-days'],'26 days from the flood to the opened road (PIB). More than 200 plant workers were trapped; the bridge is named for the dead: said plainly. BRO is a road force, not only soldiers: said as BRO.',[
('एक बाढ़ आई,|नब्बे meter का पुल|बह गया,|और तेरह गाँव|दुनिया से कट गए।','Ek *baadh aayi,|*90 *meter ka pul|*beh gaya,|aur *13 *gaon|duniya se *kat gaye.',['w_valley_gorge','w_valley_gorge:b 3'],'danger','13 GAON'),
('सात February 2021,|Uttarakhand का Chamoli,|जहाँ Rishiganga नदी में|अचानक|पहाड़ से पानी उतर आया।','7 February 2021,|Uttarakhand ka *Chamoli,|jahan *Rishiganga nadi mein|*achanak|pahaad se *paani utar aaya.',['w_valley_gorge@dawn','w_valley_gorge@dawn:b 3'],'dark','CHAMOLI'),
('वहाँ बिजली घर में|दो सौ से ज़्यादा लोग|फँस गए,|और बहुत से लोग|वापस नहीं आए।','Wahan bijli ghar mein|*200 se zyada log|*phans gaye,|aur bahut se log|wapas *nahi aaye.',['w_hills_salute@dawn','w_hills_people@dawn 2'],'sad'),
('वही एक पुल|border तक जाने का|रास्ता था,|तो BRO के|दो सौ लोग वहाँ उतरे।','Wahi ek *pul|*border tak jaane ka|raasta tha,|to *BRO ke|*200 log wahan utre.',['w_valley_gorge:c','w_hills_brief@dawn 3'],'drive','BRO'),
('एक तरफ़ सीधी चट्टान,|दूसरी तरफ़|तीस meter तक मलबा,|और खड़े होने की|जगह भी नहीं।','Ek taraf seedhi *chattaan,|doosri taraf|*30 *meter tak *malba,|aur khade hone ki|*jagah bhi nahi.',['w_valley_bridge:b','w_valley_gorge@dawn:c 3'],'danger'),
('दिन और रात|काम चलता रहा,|भारी मशीनें आईं,|और Air Force ने भी|सामान पहुँचाया।','*Din aur *raat|kaam chalta raha,|bhaari *machinein aayin,|aur *Air *Force ne bhi|saamaan pahunchaya.',['w_valley_bridge@night','w_hills_choppers@dawn 3'],'drive'),
('और छब्बीस दिन बाद,|दो सौ feet का|नया पुल|खुल गया।','Aur *26 *din baad,|*200 *feet ka|naya *pul|*khul gaya.',['w_valley_bridge','w_valley_cross 2'],'hope','26 DIN'),
('इसका नाम रखा गया|Bridge of Compassion,|उन लोगों की याद में|जो लौट नहीं पाए।','Iska naam rakha gaya|*Bridge *of *Compassion,|un logon ki *yaad mein|jo *laut nahi paaye.',['w_valley_cross:b'],'sad','UNKI YAAD MEIN')],'hills',
'''Baadh pul le gayi. 13 gaon duniya se kat gaye. 🏔️🇮🇳

February 2021, Chamoli, Uttarakhand. BRO ne din raat kaam karke 26 din mein 200 feet ka naya pul khol diya, aur naam rakha Bridge of Compassion, un logon ki yaad mein jo laut nahi paaye. 🙏

Sources: PIB (Ministry of Defence), Swarajya
Aakhri photo: Border Roads Organisation / PIB''','#BRO #Chamoli #Uttarakhand #SSB #NDA','w_valley_bridge:b',('1702755',1,'Asli photo: Reini bridge, Chamoli, March 2021, BRO / PIB'))
story('teesta-bridge','Ek raat mein raasta khatam','Chungthang bridge, North Sikkim, October to November 2023',[P+'1977289',B+'assamtribune.com/north-east/indian-army-bro-completes-chungthang-bailey-bridge-in-sikkim-1504714'],'Cut off since the night of 3 October 2023; 200 feet, about five days for the bridge itself, after BRO built the abutments. "Longest single span that can be launched" is from PIB.',[
('एक रात में|नदी ने रास्ता मिटा दिया,|और पहाड़ के उस पार|पूरा इलाका|अकेला रह गया।','*Ek *raat mein|nadi ne *raasta *mita diya,|aur pahaad ke us paar|poora ilaaka|*akela reh gaya.',['w_valley_gorge@night','w_valley_gorge@night:b 3'],'danger','EK RAAT'),
('तीन October 2023,|Sikkim की|Teesta नदी,|और एक जगह|Chungthang।','3 October 2023,|*Sikkim ki|*Teesta nadi,|aur ek jagah|*Chungthang.',['w_valley_gorge:b','w_valley_gorge 3'],'dark','SIKKIM 2023'),
('North Sikkim में|राशन पहुँचाना हो|या दवाई,|सड़क से|कोई रास्ता नहीं बचा था।','*North *Sikkim mein|*raashan pahunchana ho|ya *dawai,|sadak se|koi raasta *nahi bacha tha.',['w_hills_people','w_hills_people:b 3'],'sad'),
('पहले BRO ने|दिन रात लगाकर|नदी के दोनों तरफ़|concrete की|नींव बनाई।','Pehle *BRO ne|*din *raat laga kar|nadi ke dono taraf|*concrete ki|*neenv banayi.',['w_valley_bridge@night:b','w_valley_bridge@dawn 3'],'drive','BRO'),
('फिर आए Army के engineer,|जिन्हें Sapper कहते हैं,|और लोहे का पुल|टुकड़ा टुकड़ा जोड़कर|आगे बढ़ाया।','Phir aaye *Army ke engineer,|jinhe *Sapper kehte hain,|aur *lohe ka pul|*tukda *tukda jod kar|aage badhaya.',['w_valley_bridge','w_valley_bridge:c 3'],'drive','SAPPERS'),
('नीचे तेज़ नदी थी,|और ऊपर|दो सौ feet का पुल,|जिसके बीच में|कोई खंभा नहीं।','Neeche *tez *nadi thi,|aur upar|*200 *feet ka pul,|jiske beech mein|*koi *khambha *nahi.',['w_valley_bridge:b','w_valley_gorge:c 3'],'danger','200 FEET'),
('ये सबसे लंबा|single span|Bailey bridge था,|और Army ने इसे|करीब पाँच दिन में बना दिया।','Ye sabse *lamba|*single *span|Bailey bridge tha,|aur *Army ne ise|kareeb *5 *din mein bana diya.',['w_valley_bridge@dawn:c','w_valley_cross@dawn 3'],'hope','5 DIN'),
('और उस रात के बाद|पहली बार,|गाड़ियाँ फिर से|उस पार गईं।','Aur us raat ke baad|*pehli *baar,|*gaadiyan phir se|*us *paar gayin.',['w_valley_cross'],'hope')],'hills',
'''Ek raat mein nadi ne raasta mita diya. 🌊🏔️

October 2023, Chungthang, North Sikkim. BRO ne neenv banayi, aur Army ke Sappers ne kareeb 5 din mein 200 feet ka Bailey bridge khada kar diya.

Sources: PIB (Gangtok), The Assam Tribune
Aakhri photo: PRO Defence / PIB''','#IndianArmy #Sappers #BRO #Sikkim #SSB','w_valley_bridge',('1977289',0,'Asli photo: Chungthang bridge, Sikkim, November 2023, PRO Defence / PIB'))
story('sudan-c17','Engine band nahi kiya, warna phans jaate','IAF C-17, Sudan, 3 to 4 May 2023',[P+'1922246',B+'swarajyamag.com/amp/story/defence/engines-were-kept-running-iaf-pulls-off-another-tactically-brilliant-rescue-mission-in-sudan-brings-back-192-indians-in-24-hour-long-operation'],'192 passengers, extra fuel from Jeddah, engines kept running on the ground, one passenger unconscious and given oxygen, Ahmedabad on 4 May, nearly 24 hours of duty.',[
('Plane उतरा,|लोग बैठे,|पर pilot ने engine|एक second के लिए भी|बंद नहीं किया।','*Plane utra,|log baithe,|par *pilot ne *engine|ek *second ke liye bhi|*band *nahi kiya.',['w_desert_landj@dawn','w_desert_board@dawn 3'],'danger','ENGINE CHALU'),
('ये है May 2023,|Sudan में|जंग चल रही थी,|और बहुत से Indian|वहाँ फँसे थे।','Ye hai *May 2023,|*Sudan mein|*jang chal rahi thi,|aur bahut se *Indian|wahan *phanse the.',['w_desert_burning','w_desert_people 3'],'dark','SUDAN 2023'),
('आधी रात को|Air Force का विशाल|C-17|India से उड़ा,|और Jeddah पहुँचा।','*Aadhi *raat ko|*Air *Force ka vishaal|*C-17|India se uda,|aur *Jeddah pahuncha.',['w_desert_landj@night:b','w_desert_landj@night 3'],'drive','C-17'),
('वहाँ उसने|ज़रूरत से ज़्यादा fuel भरा,|क्योंकि Sudan में|fuel मिलेगा या नहीं,|कोई नहीं जानता था।','Wahan usne|zaroorat se zyada *fuel bhara,|kyunki Sudan mein|fuel *milega *ya *nahi,|koi nahi jaanta tha.',['w_desert_board@night','w_desert_board@night:b 3'],'still'),
('Sudan के ऊपर|plane तेज़ी से|नीचे आया,|ताकि ख़तरे में|कम से कम समय रहे।','Sudan ke upar|plane *tezi se|*neeche aaya,|taaki *khatre mein|kam se kam *samay rahe.',['w_desert_landj@dusty','w_desert_landj@dusty:b 3'],'danger'),
('एक सौ बानवे लोग चढ़े,|ज़्यादातर औरतें,|बच्चे और बुज़ुर्ग,|और plane|तुरंत उड़ गया।','*192 *log chadhe,|zyadatar *auratein,|*bachche aur *buzurg,|aur plane|*turant ud gaya.',['w_desert_people:b','w_desert_board@dawn:b 3'],'drive','192 LOG'),
('रास्ते में|एक यात्री बेहोश हो गया,|तो crew ने|उसे oxygen देकर|संभाल लिया।','Raaste mein|ek yaatri *behosh ho gaya,|to *crew ne|use *oxygen dekar|*sambhaal liya.',['w_desert_smoke@dusty','w_desert_people@dawn 3'],'danger'),
('करीब चौबीस घंटे|लगातार duty,|और एक सौ बानवे लोग|India पहुँच गए।','Kareeb *24 *ghante|lagataar duty,|aur *192 log|*India pahunch gaye.',['w_desert_landj@dawn:b'],'hope','24 GHANTE')],'desert',
'''Plane utra, log baithe, par engine band nahi hua. ✈️🇮🇳

May 2023, Sudan. Air Force ka C-17 aadhi raat ko uda, aur kareeb 24 ghante ki duty mein 192 logon ko jang se nikaal kar India le aaya.

Sources: PIB (Ministry of Defence), Swarajya
Aakhri photo: Indian Air Force / PIB''','#IndianAirForce #C17 #OperationKaveri #AFCAT #SSB','w_desert_board@dawn',('1922246',0,'Asli photo: Sudan se laute log, May 2023, IAF / PIB'))
story('kalamma-dat','Boat palat gayi, bas ek signal bacha','Fishing boat Kalamma, Andaman, 8 to 9 May 2021',[P+'1717509',B+'www.dtnext.in/national/2021/05/10/indian-coast-guard-rescues-missing-fishing-boat-fb-kalamma-crew-safe'],'Boat toppled at night on 8 May; unregistered DAT alert 11 AM; C-412 found it about 2:30 PM; Hutbay about 7:45 PM; five crew healthy.',[
('रात में boat पलट गई,|engine में|समुद्र का पानी भर गया,|और पाँच लोग|समुद्र में अकेले थे।','*Raat mein boat *palat gayi,|engine mein|samudra ka *paani bhar gaya,|aur *5 *log|samudra mein *akele the.',['w_sea_fishboat@night','w_sea_fishboat@night:b 3'],'danger','5 LOG'),
('आठ May 2021,|Andaman के पास|Hutbay,|और boat का नाम था|Kalamma।','8 May 2021,|*Andaman ke paas|*Hutbay,|aur boat ka naam tha|*Kalamma.',['w_sea_fishboat@blue','w_sea_fishboat@blue:c 3'],'dark','ANDAMAN'),
('उनके पास बची थी|एक छोटी सी मशीन,|DAT,|जो button दबाते ही|satellite को signal भेजती है।','Unke paas bachi thi|ek *chhoti *si *machine,|*DAT,|jo *button dabaate hi|satellite ko *signal bhejti hai.',['w_sea_fishboat@dawn','w_sea_fishboat@dawn:b 3'],'still','EK SIGNAL'),
('सुबह ग्यारह बजे|Port Blair में|वो signal पहुँचा,|पर मुश्किल ये थी|कि मशीन registered नहीं थी।','Subah *gyarah baje|*Port *Blair mein|wo *signal pahuncha,|par *mushkil ye thi|ki machine *registered *nahi thi.',['w_sea_patrol','w_sea_ship 3'],'danger'),
('यानी किसी को|पता नहीं था|कि boat किसकी है,|या उस पर|कितने लोग हैं।','Yaani kisi ko|pata *nahi tha|ki boat *kiski hai,|ya us par|*kitne *log hain.',['w_sea_fishboat','w_sea_fishboat:b 3'],'still'),
('फिर भी Coast Guard का|जहाज़ C-412|तुरंत निकला,|और तेज़ हवा में|साढ़े तीन घंटे में ढूँढ लिया।','Phir bhi *Coast *Guard ka|jahaaz *C-412|*turant nikla,|aur *tez *hawa mein|saadhe *teen ghante mein *dhoondh liya.',['w_sea_ship@storm:b','w_sea_fishaid 4'],'drive','C-412'),
('पाँचों को खाना,|पानी और इलाज मिला,|और boat को बाँधकर|रात तक|किनारे ले आए।','*Paanchon ko *khaana,|paani aur *ilaaj mila,|aur boat ko *baandh kar|raat tak|*kinaare le aaye.',['w_sea_fishaid:b','w_sea_fishaid@dawn 3'],'hope'),
('एक छोटी सी मशीन,|और उसके पीछे|जागता हुआ|Coast Guard।','Ek *chhoti si machine,|aur uske peechhe|*jaagta hua|*Coast *Guard.',['w_sea_ship@dawn'],'hope','PAANCHON ZINDA')],'sea',
'''Boat palat gayi, engine band, aur bas ek signal bacha. 📡🌊

May 2021, Hutbay, Andaman. DAT ka signal Port Blair pahuncha, aur Coast Guard ke jahaaz C-412 ne paanchon machhuaron ko dhoondh liya.

Sources: PIB (Ministry of Defence), DT Next / ANI
Aakhri photo: Indian Coast Guard / PIB''','#IndianCoastGuard #Andaman #WeProtect #SSB #NDA','w_sea_fishboat@night',('1717509',0,'Asli photo: Kalamma boat, May 2021, Indian Coast Guard / PIB'))
story('beed-flood','Kuch ghanton mein gaon ban gaya taapu','Beed floods, Maharashtra, 15 September 2025',[P+'2166802',B+'theprint.in/india/heavy-rainfall-in-parts-of-marathwada-iaf-and-army-rescue-stranded-people-in-beed-district/2743950'],'Eight villages cut off in Ashti taluka; IAF airlifted 11 of one family, the Army team with NDRF brought out 40 (ThePrint). Totals changed over the next days, so only these are used. Four deaths in the region: said plainly.',[
('कुछ ही घंटों में|पूरा गाँव|पानी के बीच|एक टापू बन गया।','Kuch hi *ghanton mein|poora *gaon|*paani ke beech|ek *taapu ban gaya.',['w_flood_flood','w_flood_flood:b 2'],'danger','GAON YA TAAPU'),
('पंद्रह September 2025,|Maharashtra का|Beed ज़िला,|जहाँ लोग अक्सर|सूखे की बात करते हैं।','15 September 2025,|*Maharashtra ka|*Beed zila,|jahan log aksar|*sookhe ki baat karte hain.',['w_flood_flood@dawn','w_flood_choppers@dawn 3'],'dark','BEED 2025'),
('Ashti के|आठ गाँव|बाकी ज़िले से कट गए,|और बारिश से|चार लोगों की जान गई।','*Ashti ke|*8 *gaon|baaki zile se *kat gaye,|aur baarish se|*4 logon ki *jaan gayi.',['w_flood_flood@rain:b','w_flood_flood@rain 3'],'sad','8 GAON'),
('Nashik से|Air Force का helicopter आया,|और एक ही परिवार के|ग्यारह लोगों को|उठा लाया।','*Nashik se|*Air *Force ka helicopter aaya,|aur ek hi *parivaar ke|*11 *logon ko|utha laaya.',['w_flood_choppers','w_flood_winch 3'],'drive','11 LOG'),
('उधर Army की team|NDRF के साथ|गाँवों तक पहुँची,|और चालीस लोगों को|बाहर ले आई।','Udhar *Army ki team|*NDRF ke saath|*gaanvon tak pahunchi,|aur *40 *logon ko|bahar le aayi.',['w_flood_boat','w_flood_boat:b 3'],'drive','40 LOG'),
('मौसम ख़राब था,|फिर भी Army के|helicopter|बार बार|उड़ते रहे।','Mausam *kharaab tha,|phir bhi *Army ke|*helicopter|*baar *baar|udte rahe.',['w_flood_winch:b','w_flood_winch:c 3'],'danger'),
('पहले बच्चे,|औरतें और बुज़ुर्ग,|फिर बाकी सब।','Pehle *bachche,|*auratein aur *buzurg,|phir baaki sab.',['w_flood_airlift'],'still'),
('ये उसी दिन की|photo है,|helicopter के अंदर,|डर के बाद|राहत।','Ye usi din ki|*photo hai,|*helicopter ke andar,|*darr ke baad|*raahat.',['w_flood_airlift:b'],'hope')],'flood',
'''Kuch hi ghanton mein poora gaon taapu ban gaya. 🌧️🚁

15 September 2025, Beed, Maharashtra. Air Force ne ek hi parivaar ke 11 logon ko airlift kiya, aur Army ne NDRF ke saath 40 logon ko bahar nikala.

Sources: PIB (Mumbai), ThePrint / PTI
Aakhri photo: Indian Army / PIB''','#IndianArmy #ArmyAviation #Beed #SSB #NDA','w_flood_choppers',('2166802',2,'Asli photo: Beed rescue, September 2025, Indian Army / PIB'))
story('sea-queen','Engine band, paani andar, ek aadmi beemar','Fishing boat Sea Queen, off Goa, 25 January 2023',[P+'1894291',B+'www.newsdrum.in/national/three-fishermen-rescued-off-goa-coast-as-water-enters-boat'],'Alert 3 PM on 25 January, three crew on board ICGS Apoorva at 6:10 PM; boat towed to harbour on 26 January (PIB). NewsDrum/PTI reports it on 26 January.',[
('Engine बंद,|boat में पानी,|और तीन में से|एक आदमी|बीमार पड़ चुका था।','*Engine *band,|boat mein *paani,|aur *teen mein se|ek aadmi|*beemar pad chuka tha.',['w_sea_fishboat@dawn','w_sea_fishboat@dawn:c 3'],'danger','3 LOG'),
('पच्चीस January 2023,|Goa के पास का समुद्र,|और boat का नाम|Sea Queen।','25 January 2023,|*Goa ke paas ka samudra,|aur boat ka naam|*Sea *Queen.',['w_sea_fishboat','w_sea_fishboat:c 2'],'dark','GOA 2023'),
('ये boat Karwar से|Ratnagiri जा रही थी,|और रास्ते में|engine room में|पानी भरने लगा।','Ye boat *Karwar se|*Ratnagiri ja rahi thi,|aur raaste mein|*engine *room mein|*paani bharne laga.',['w_sea_fishboat@dusty:b','w_sea_fishboat@dusty:c 3'],'danger'),
('दोपहर तीन बजे|मदद की ख़बर|Coast Guard तक पहुँची,|और जहाज़ Apoorva|पूरी speed से दौड़ा।','Dopahar *teen *baje|*madad ki khabar|*Coast *Guard tak pahunchi,|aur jahaaz *Apoorva|*poori *speed se dauda.',['w_sea_ship:b','w_sea_ship 3'],'drive','ICGS APOORVA'),
('जवान छोटी boat में|उस तक पहुँचे,|और साथ में था|एक medical assistant।','*Jawan chhoti boat mein|us tak *pahunche,|aur saath mein tha|ek *medical *assistant.',['w_sea_raid@dusty','w_sea_fishaid@dusty 2'],'drive'),
('पहले इलाज हुआ,|और फिर शाम|छह बजकर दस minute पर|तीनों|जहाज़ पर सुरक्षित थे।','Pehle *ilaaj hua,|aur phir *shaam|*6 baj kar *10 *minute par|*teenon|jahaaz par *surakshit the.',['w_sea_fishaid@dusty:b','w_sea_fishaid@dawn:b 3'],'hope','SHAAM 6:10'),
('ख़बर मिलने से लेकर|जान बचने तक,|सिर्फ़ तीन घंटे|और दस minute।','Khabar milne se lekar|*jaan bachne tak,|sirf *3 *ghante|aur *10 *minute.',['w_sea_ship@dusty'],'still','3 GHANTE 10 MIN'),
('अगले दिन|उनकी boat भी|किनारे पहुँच गई,|और वो दिन था|छब्बीस January।','Agle din|unki *boat bhi|*kinaare pahunch gayi,|aur wo din tha|*26 *January.',['w_sea_ship@dawn:b'],'hope','26 JANUARY')],'sea',
'''Engine band, boat mein paani, aur ek aadmi beemar. 🌊🇮🇳

25 January 2023, Goa. Coast Guard ke jahaaz Apoorva ne 3 ghante 10 minute mein teenon ko bacha liya. Agle din, 26 January ko, boat bhi kinaare aa gayi.

Sources: PIB (Mumbai), NewsDrum / PTI
Aakhri photo: Indian Coast Guard / PIB''','#IndianCoastGuard #Goa #ICGSApoorva #SSB #NDA','w_sea_fishboat@dawn:b',('1894291',0,'Asli photo: Sea Queen rescue, January 2023, Indian Coast Guard / PIB'))
