"""short form -> stories/<name>/story.yaml + caption.txt. A line: say ; cap ; shots ; mood ; big"""
import json,os,sys,shutil
Q=lambda s:json.dumps(s,ensure_ascii=False)
CTA=("तुम भी officer|बनना चाहते हो?|Comment करो OFFICER,|और मैं तुम्हें|link भेज दूँगा।","Tum bhi *officer|banna chahte ho?|Comment karo *OFFICER,|aur main tumhe|link bhej dunga.")
AAO=("आओ, 3D animation की|मदद से समझते हैं|कि आख़िर क्या हुआ।","Aao, *3D *animation ki|madad se samajhte hain|ki aakhir *kya *hua.")      # rd, 24 Dec 2026: after the hook comes one question and this line
ASK={'bhuj-runway':('पर गाँव की औरतों ने|ये कैसे कर दिखाया?','Par gaon ki auraton ne|ye *kaise kar dikhaya?',['w_plain_repair:c','w_plain_hide:b 2']),
 'longewala':('तो एक सौ बीस जवानों ने|चालीस tank कैसे रोके?','To *120 jawanon ne|*40 *tank *kaise roke?',['w_desert_post@night:c','w_desert_burning 2']),
 'kerala-winch':('तो Navy ने उन्हें|वहाँ से कैसे निकाला?','To *Navy ne unhe|wahan se *kaise nikala?',['w_flood_winch:b','w_flood_flood 2']),
 'wayanad-bridge':('तो Army ने इतनी जल्दी|नया पुल कैसे बना दिया?','To *Army ne itni jaldi|naya *pul *kaise bana diya?',['w_flood_gorge:c','w_flood_bridge 2']),
 'ruen-pirates':('तो Navy ने ये जहाज़|कैसे छुड़ाया?','To *Navy ne ye jahaaz|*kaise chhudaya?',['w_sea_hijack:c','w_sea_drop 2']),
 'sudan-landing':('तो pilot ने अँधेरे में|plane कैसे उतारा?','To *pilot ne andhere mein|plane *kaise utaara?',['w_desert_flight@night','w_desert_land@night:b 2']),
 'babu-cliff':('तो उसे वहाँ से|ज़िंदा कैसे निकाला गया?','To use wahan se|*zinda *kaise nikala gaya?',['w_cliff_cliffman:b','w_cliff_cliffheli 2']),
 'abhilash-tomy':('तो उन्हें इतनी दूर|कैसे ढूँढा गया?','To unhe itni *door|*kaise dhoondha gaya?',['w_sea_wreck@dawn','w_sea_patrol 2'])}
PIB='/mnt/project-files/instagram/story-factory/pib'
def story(name,title,head,src,notes,lines,world,cap,tags,cover,photo=None):
    """photo = (PIB release id, picture number, credit): the real picture at the end; a photo line already in story.yaml is kept"""
    d=f'stories/{name}';os.makedirs(d,exist_ok=True);old=[l for l in open(d+'/story.yaml').read().splitlines() if l.startswith('photo:')] if os.path.exists(d+'/story.yaml') else []
    if photo:
        f=f'{PIB}/{photo[0]}/{photo[1]}.jpg';os.path.exists(f) and shutil.copy(f,d+'/photo.jpg');old=[f'photo: {{file: photo.jpg, credit: {Q(photo[2])}}}   # https://www.pib.gov.in/PressReleasePage.aspx?PRID={photo[0]}']
    o=[f'# {head}. Every fact below is in the listed reports.',f'name: {name}',f'title: {Q(title)}','voice: {name: Achird, tags: "", one: true, models: [gemini-2.5-flash-preview-tts, gemini-2.5-pro-preview-tts, gemini-3.1-flash-tts-preview]}   # one take for the whole reel, scenes follow the voice','tempo: 1.08','sources:']+[f'- {s}' for s in src]+[f'notes: {Q(notes)}',f'cover: {cover}','lines:']
    q=ASK[name];n=q[0].count('|')+1;b0=lines[0][2][0].split(' ')[0];b,_,ang=b0.partition(':');used=[x.split(' ')[0] for x in q[2]]      # a third angle for the "Aao" line, so no picture stays for five seconds
    q=(*q[:2],q[2]+[next(c for c in (b+':b',b) if c not in used)+f' {n+1}']);lines=lines[:1]+[(q[0]+'|'+AAO[0],q[1]+'|'+AAO[1],q[2],'danger','KAISE?')]+lines[1:]
    for l in lines+[(CTA[0],CTA[1],[f'w_{ {'flood':'hills'}.get(world,world)}_flag'],'call')]:
        say,cp,shots,mood=l[:4];assert say.count('|')==cp.count('|'),(name,cp);sh=[]
        for s in shots:b,_,a=s.partition(' ');sh.append(f'{{block: {Q(b)}, at: {a}}}' if a else Q(b))
        o.append(f'- {{say: {Q(say)}, cap: {Q(cp)}, shots: [{", ".join(sh)}], mood: {mood}'+(f', big: {Q(l[4])}' if len(l)>4 else '')+'}')
    open(d+'/story.yaml','w').write('\n'.join(o+old)+'\n')
    open(d+'/caption.txt','w').write(cap.strip()+'\n\nTum bhi officer banna chahte ho? Comment karo OFFICER, main tumhe link bhej dunga. 👇\n\n3D animation, sachchi ghatna par aadharit. Kuch drishya samjhane ke liye banaye gaye hain.\n\n'+tags+'\n')
B='https://'
story('bhuj-runway','300 auraton ne 72 ghante mein runway bana diya','Bhuj airstrip, December 1971',[B+'thebetterindia.com/173795/iaf-indo-pak-war-bhuj-history-vijay-karnik/',B+'theprint.in/india/in-bhuj-clouds-of-war-brought-back-1971-memories-when-hundreds-of-women-rebuilt-iaf-runway-by-hand/2623651'],'Reports differ on the number and kind of bombs (14 napalm / 64 bombs), so no number is given. Cow dung camouflage is in the first report only.',[
('Runway पर बम गिरे,|और उसे ठीक करने|निकलीं गाँव की|तीन सौ औरतें।','*Runway par *bam gire,|aur use theek karne|nikli gaon ki|*300 *auratein.',['w_plain_bombed@night','w_plain_repair 2'],'dark','300 AURATEIN'),
('यह आठ December 1971|की रात है,|जब Pakistan के हमले ने|Bhuj airbase का runway|बेकार कर दिया।','Yeh 8 December 1971|ki raat hai,|jab Pakistan ke hamle ne|*Bhuj airbase ka runway|*bekaar kar diya.',['w_plain_jets@night','w_plain_bombed@night:b 3'],'danger','1971'),
('अब fighter plane|उड़ नहीं सकते थे,|और ठीक करने वाले लोग|बहुत कम थे।','Ab *fighter *plane|ud nahi sakte the,|aur theek karne wale log|*bahut *kam the.',['w_plain_brief@night'],'dark'),
('तब पास के Madhapar गाँव से|करीब तीन सौ लोग आए,|जिनमें ज़्यादातर|औरतें थीं।','Tab paas ke *Madhapar gaon se|kareeb *300 log aaye,|jinme zyadatar|*auratein thi.',['w_plain_village@dawn','w_plain_village@dawn:b 2'],'hope'),
('Squadron Leader Vijay Karnik|की देखरेख में,|सुबह से शाम तक|वे हाथों से|गड्ढे भरती रहीं।','Squadron Leader *Vijay *Karnik|ki dekhrekh mein,|subah se shaam tak|ve *haathon *se|gaddhe bharti rahi.',['w_plain_repair:b','w_plain_repair:c 3'],'drive','3 DIN'),
('Siren बजता,|तो भागकर|झाड़ियों में छिप जातीं,|और दुश्मन को दिखें नहीं,|इसलिए हरी साड़ियाँ पहनीं।','*Siren bajta,|to bhaag kar|jhaadiyon mein *chhip jaati,|aur dushman ko dikhe nahi,|isliye *hari *saadiyan pehni.',['w_plain_hide','w_plain_hide:b 3'],'danger'),
('और सिर्फ़ बहत्तर घंटे में|runway फिर से तैयार था,|और हमारे fighter plane|फिर से उड़े।','Aur sirf *72 *ghante mein|runway phir se *taiyaar tha,|aur hamare fighter plane|*phir *se *ude.',['w_plain_takeoff@dawn','w_plain_takeoff@dawn:b 2'],'hope','72 GHANTE'),
('सरकार ने पचास हज़ार रुपये|का इनाम दिया,|तो वो भी उन्होंने|गाँव के लिए दे दिया।','Sarkar ne *50 *hazaar rupaye|ka inaam diya,|to wo bhi unhone|*gaon ke liye de diya.',['w_plain_village:c'],'hope'),
('वर्दी नहीं थी उनके पास,|पर हौसला|फ़ौजी वाला था।','*Vardi nahi thi unke paas,|par *hausla|*fauji wala tha.',['w_plain_salute@dawn'],'hope')],'plain',
'''Runway par bam gire, aur use theek karne nikli gaon ki 300 auratein. 🇮🇳

8 December 1971, Bhuj. Hamle mein airbase ka runway bekaar ho gaya. Tab Madhapar gaon ke kareeb 300 log aage aaye, zyadatar auratein. Siren bajta to jhaadiyon mein chhip jaati, phir wapas kaam par.

Sirf 72 ghante mein runway taiyaar tha. Inaam mila, to wo bhi gaon ko de diya.

Sources: The Better India, ThePrint''','#Bhuj #1971War #IndianAirForce #SSB #NDA','w_plain_repair:b')
story('longewala','120 jawan vs tanks: Longewala ki raat','Battle of Longewala, 4-5 December 1971',[B+'en.wikipedia.org/wiki/Battle_of_Longewala',B+'www.tribuneindia.com/news/features/maj-chandpuri-the-longewala-maha-vir-309946',B+'www.bharat-rakshak.com/IAF/history/1971war/longewala-saga/'],'Sources give 40 or 45 tanks and 20+, 36 or 37 destroyed, so the script says "about forty" and "more than twenty". Army and Air Force both get credit.',[
('सामने से चालीस tank|आ रहे थे,|और इस तरफ़ थे|सिर्फ़ एक सौ बीस जवान।','Saamne se *40 *tank|aa rahe the,|aur is taraf the|sirf *120 *jawan.',['w_desert_tanks@night','w_desert_post@night:b 2'],'danger','120 vs 40'),
('चार December 1971 की रात,|Rajasthan के रेगिस्तान में|Longewala post पर|Major Kuldip Singh Chandpuri|और उनकी company तैनात थी।','4 December 1971 ki raat,|Rajasthan ke registan mein|*Longewala *post par|Major *Kuldip *Singh *Chandpuri|aur unki company tainaat thi.',['w_desert_post@night','w_desert_brief@night 3'],'dark','LONGEWALA'),
('उनके पास दो रास्ते थे,|पीछे हट जाओ,|या वहीं रुककर लड़ो।','Unke paas *do *raaste the,|peeche hat jao,|ya wahin ruk kar *lado.',['w_desert_brief@night:b'],'still'),
('पर Major ने|वहीं डटकर लड़ना चुना।','Par Major ne|wahin *dat *kar *ladna chuna.',['w_desert_salute@night:b'],'drive'),
('रात साढ़े बारह बजे|हमला शुरू हुआ,|और jeep पर लगी|एक तोप ने|tank को आग लगा दी।','Raat *12:30 baje|hamla shuru hua,|aur jeep par lagi|ek *top ne|*tank ko aag laga di.',['w_desert_post@night:c','w_desert_burning@night 3'],'danger'),
('रात में हमारे|fighter plane उड़ नहीं सकते थे,|इसलिए जवानों को|सुबह तक रोकना था।','Raat mein hamare|fighter plane ud nahi sakte the,|isliye jawanon ko|*subah *tak rokna tha.',['w_desert_post@night'],'dark','SUBAH TAK'),
('और फिर सूरज निकला,|और Jaisalmer से|Hunter plane आ गए।','Aur phir *sooraj nikla,|aur Jaisalmer se|*Hunter *plane aa gaye.',['w_desert_jets@dawn','w_desert_jets@dawn:b 2'],'drive'),
('खुले रेगिस्तान में|tank छिप नहीं पाए,|और बीस से ज़्यादा tank|वहीं तबाह हो गए।','Khule registan mein|tank *chhip *nahi paaye,|aur *20 *se *zyada tank|wahin *tabaah ho gaye.',['w_desert_burning','w_desert_burning:b 2'],'drive','20+ TANK'),
('Major Chandpuri को मिला|महावीर चक्र,|और देश को मिली|एक ऐसी कहानी|जो आज भी सुनाई जाती है।','Major Chandpuri ko mila|*Maha *Vir *Chakra,|aur desh ko mili|ek aisi *kahani|jo aaj bhi sunayi jaati hai.',['w_desert_salute@dawn'],'hope')],'desert',
'''Saamne 40 tank. Is taraf sirf 120 jawan. 🇮🇳

4 December 1971 ki raat, Longewala post, Rajasthan. Major Kuldip Singh Chandpuri ke paas peeche hatne ka raasta tha. Unhone ladna chuna.

Raat bhar jawan date rahe, aur subah Air Force ke Hunter plane aa gaye.

Sources: Wikipedia, The Tribune, Bharat Rakshak''','#Longewala #1971War #IndianArmy #SSB #NDA','w_desert_tanks@night')
story('kerala-winch','Chhat par garbhvati maa, upar Navy helicopter','Kerala floods, 17 August 2018',[B+'www.thenewsminute.com/kerala/toughest-rescue-op-navy-commander-who-airlifted-pregnant-woman-kerala-floods-87067',B+'www.onmanorama.com/news/kerala/2018/08/20/thanks-to-navy-pregnant-woman.html',B+'www.thebetterindia.com/156398/navy-pilot-kerala-floods-rescue-mission-news/'],'Same rescue in all three reports. Name spelled Sajitha / Sajida / Sajita Jabil.',[
('चारों तरफ़ पानी,|छत पर एक माँ,|और बच्चा|कभी भी आ सकता था।','Chaaron taraf *paani,|chhat par ek *maa,|aur *bachcha|kabhi bhi aa sakta tha.',['w_flood_winch','w_flood_winch:c 2'],'danger'),
('August 2018,|Kerala में ऐसी बाढ़ आई|कि सड़कें और railway track|सब पानी में डूब गए।','August 2018,|*Kerala mein aisi *baadh aayi|ki sadkein aur railway track|sab *paani mein doob gaye.',['w_flood_flood','w_flood_flood:b 2'],'sad','KERALA 2018'),
('Kochi airport के पास|Sajitha Jabil|एक घर में फँसी थीं,|और उन्हें तुरंत doctor चाहिए था।','Kochi airport ke paas|*Sajitha *Jabil|ek ghar mein *phansi thi,|aur unhe turant *doctor chahiye tha.',['w_flood_winch:c'],'sad'),
('Navy के Commander Vijay Varma|अभी एक rescue से लौटे थे,|पर ख़बर मिलते ही|वे तुरंत उड़ गए।','Navy ke Commander *Vijay *Varma|abhi ek rescue se laute the,|par khabar milte hi|ve *turant ud gaye.',['w_flood_choppers'],'drive'),
('पहले एक doctor को|रस्सी से नीचे उतारा गया,|और उन्होंने कहा,|इन्हें अभी hospital ले चलो।','Pehle ek *doctor ko|rassi se *neeche utaara gaya,|aur unhone kaha,|inhe *abhi hospital le chalo.',['w_flood_winch:b'],'still'),
('तेज़ हवा थी,|आसपास पेड़ और मकान थे,|और helicopter को|करीब तीस minute|एक ही जगह रोकना था।','*Tez *hawa thi,|aas paas ped aur makaan the,|aur helicopter ko|kareeb *30 *minute|*ek hi jagah rokna tha.',['w_flood_choppers:b','w_flood_winch 2'],'danger','30 MINUTE'),
('और धीरे धीरे|वे सुरक्षित ऊपर आ गईं।','Aur dheere dheere|ve *surakshit upar aa gayi.',['w_flood_winch@day:b'],'hope'),
('Hospital पहुँचते ही|उन्होंने एक बेटे को|जन्म दिया।','Hospital pahunchte hi|unhone ek *bete ko|*janm diya.',['w_hills_hospital'],'hope'),
('और कुछ दिन बाद|उस घर की छत पर|किसी ने बड़े अक्षरों में|लिख दिया, THANKS.','Aur kuch din baad|us ghar ki *chhat par|kisi ne bade aksharon mein|likh diya, *THANKS.',['w_flood_thanks@day'],'hope')],'flood',
'''Chaaron taraf paani, chhat par ek maa, aur bachcha kabhi bhi aa sakta tha. 🌊🚁

August 2018, Kerala ki baadh. Navy ke Commander Vijay Varma ne kareeb 30 minute tak helicopter ko ek hi jagah roka. Sajitha Jabil surakshit upar aayi, aur hospital pahunchte hi unhone ek bete ko janm diya.

Kuch din baad chhat par likha tha: THANKS.

Sources: The News Minute, Onmanorama, The Better India''','#IndianNavy #KeralaFloods #Rescue #SSB #CDS','w_flood_winch')
story('wayanad-bridge','190 feet ka pul, Major Sita Shelke ki team','Wayanad landslide bridge, 31 July to 1 August 2024',[B+'www.thenewsminute.com/kerala/wayanad-landslides-all-you-need-to-know-about-how-the-bailey-bridge-was-built',B+'www.onmanorama.com/news/kerala/2024/08/02/bailey-bridge-woman-army-officer-wayanad-landslide.html',B+'theprint.in/india/indian-army-constructs-190-ft-long-bailey-bridge-at-wayanad-to-connect-landslide-affected-areas/2203482'],'Reports count 20 to 33 hours for the work, so the script gives only the day it was finished.',[
('पुल बह चुका था,|और नदी के उस पार|लोग मदद का|इंतज़ार कर रहे थे।','*Pul beh chuka tha,|aur nadi ke *us *paar|log madad ka|*intezaar kar rahe the.',['w_flood_gorge','w_flood_gorge:b 2'],'danger'),
('तीस July 2024,|Kerala के Wayanad में|पहाड़ टूटकर गिरा,|और गाँव के गाँव|मलबे में दब गए।','30 July 2024,|Kerala ke *Wayanad mein|*pahaad toot kar gira,|aur gaon ke gaon|*malbe mein dab gaye.',['w_flood_flood','w_flood_gorge:c 3'],'sad','WAYANAD'),
('मलबा हटाने वाली machine|और ambulance के लिए|एक मज़बूत पुल चाहिए था,|और वो भी जल्दी।','Malba hatane wali *machine|aur *ambulance ke liye|ek *mazboot *pul chahiye tha,|aur wo bhi jaldi.',['w_hills_brief@rain'],'dark'),
('तब Army के|Madras Engineer Group को बुलाया गया,|और team की कमान थी|Major Sita Shelke के हाथ में।','Tab Army ke|*Madras *Engineer *Group ko bulaya gaya,|aur team ki kamaan thi|*Major *Sita *Shelke ke haath mein.',['w_hills_convoy@rain','w_hills_brief@rain:b 2'],'drive'),
('बारिश में,|कीचड़ में,|दिन और रात,|एक सौ चवालीस जवान|लोहे का पुल जोड़ते रहे।','*Baarish mein,|*keechad mein,|din aur raat,|*144 *jawan|lohe ka pul jodte rahe.',['w_flood_bridge','w_flood_bridge@night 2'],'drive','144 JAWAN'),
('आराम के लिए|मुश्किल से|तीन minute मिलते थे।','Aaram ke liye|mushkil se|*3 *minute milte the.',['w_flood_bridge@night:b'],'still'),
('और एक August की शाम,|एक सौ नब्बे feet लंबा|पुल तैयार था,|जो चौबीस ton का वज़न|उठा सकता था।','Aur 1 August ki shaam,|*190 *feet lamba|pul *taiyaar tha,|jo *24 *ton ka wazan|utha sakta tha.',['w_flood_cross:b','w_flood_bridge:c 3'],'hope','190 FEET'),
('सबसे पहले Army की गाड़ी|उस पर से गुज़री,|और फिर मदद|उस पार पहुँचने लगी।','Sabse pehle *Army ki gaadi|us par se guzri,|aur phir *madad|us paar pahunchne lagi.',['w_flood_cross'],'hope'),
('जानते हो,|Major Sita ने SSB|तीसरी कोशिश में|clear किया था।','Jaante ho,|Major Sita ne *SSB|*teesri *koshish mein|clear kiya tha.',['w_hills_salute'],'hope','3RD ATTEMPT')],'hills',
'''Pul beh chuka tha, aur us paar log madad ka intezaar kar rahe the. 🌧️🇮🇳

30 July 2024, Wayanad. Army ke Madras Engineer Group ne Major Sita Shelke ki kamaan mein din raat kaam karke 190 feet ka Bailey bridge khada kiya, jo 24 ton ka wazan utha sakta hai.

Aur haan, Major Sita ne SSB teesri koshish mein clear kiya tha. Haar mat maano.

Sources: The News Minute, Onmanorama, ThePrint''','#Wayanad #IndianArmy #WomenInUniform #SSB #CDS','w_flood_bridge')
story('ruen-pirates','35 pirates, 17 bandhak, 40 ghante','INS Kolkata and MV Ruen, 15-16 March 2024',[B+'news.usni.org/2024/03/18/indian-navy-commandos-take-control-of-pirate-ship-in-airborne-raid',B+'theprint.in/defence/all-about-dramatic-ops-by-india-on-high-seas-that-led-to-arrest-of-35-pirates-rescue-of-17-hostages/2004192',B+'www.newsonair.gov.in/indian-navy-rescues-17-crew-members-of-hijacked-cargo-vessel-mv-ruen-captures-35-pirates-after-40-hour-operation'],'All numbers are in at least two of the reports.',[
('एक जहाज़,|पैंतीस समुद्री लुटेरे,|सत्रह बंधक,|और India से दूरी|छब्बीस सौ kilometre।','Ek jahaaz,|*35 samudri *lutere,|*17 *bandhak,|aur India se doori|*2600 kilometre.',['w_sea_hijack','w_sea_hijack:b 3'],'danger','2600 KM'),
('December 2023 में|लुटेरों ने MV Ruen नाम का|cargo जहाज़ कब्ज़े में लिया,|और उसी से|दूसरे जहाज़ों पर|हमले की तैयारी करने लगे।','December 2023 mein|luteron ne *MV *Ruen naam ka|cargo jahaaz *kabze mein liya,|aur usi se|doosre jahaazon par|*hamle ki taiyaari karne lage.',['w_sea_hijack@dusty','w_sea_hijack:c 3'],'dark'),
('March 2024,|Indian Navy का warship|INS Kolkata|उसके सामने आकर|खड़ा हो गया।','March 2024,|Indian Navy ka warship|*INS *Kolkata|uske *saamne aakar|khada ho gaya.',['w_sea_ship','w_sea_ship:b 3'],'drive','INS KOLKATA'),
('Navy ने ऊपर drone भेजा,|तो लुटेरों ने|उसे गोली मारकर|गिरा दिया।','Navy ne upar *drone bheja,|to luteron ne|use *goli maar kar|gira diya.',['w_sea_shipheli:b'],'danger'),
('तब Air Force का|C-17 plane|करीब दस घंटे उड़कर|वहाँ पहुँचा,|और बीच समुद्र में|commando उतार दिए।','Tab Air Force ka|*C-17 plane|kareeb *10 *ghante ud kar|wahan pahuncha,|aur beech samudra mein|*commando utaar diye.',['w_sea_flightj','w_sea_drop 3'],'drive','10 GHANTE'),
('ये थे MARCOS,|Navy के सबसे ख़तरनाक जवान,|जो अपनी नाव के साथ|parachute से कूदे थे।','Ye the *MARCOS,|Navy ke sabse *khatarnaak jawan,|jo apni naav ke saath|*parachute se koode the.',['w_sea_raid:b','w_sea_drop:b 2'],'drive','MARCOS'),
('चालीस घंटे के दबाव के बाद|सभी पैंतीस लुटेरों ने|हथियार डाल दिए।','*40 *ghante ke dabaav ke baad|sabhi *35 luteron ne|*hathiyaar *daal *diye.',['w_sea_raid','w_sea_custody 1'],'hope','40 GHANTE'),
('और सभी सत्रह बंधक|सुरक्षित बाहर आए,|और किसी को चोट नहीं आई।','Aur sabhi *17 *bandhak|*surakshit bahar aaye,|aur kisi ko *chot *nahi aayi.',['w_sea_custody:b'],'hope'),
('समुद्र कितना भी दूर हो,|Navy पहुँच ही जाती है।','Samudra kitna bhi *door ho,|Navy *pahunch hi jaati hai.',['w_sea_shipheli'],'hope')],'sea',
'''35 samudri lutere. 17 bandhak. India se 2600 km door. ⚓🇮🇳

March 2024: INS Kolkata ne MV Ruen ko roka, aur Air Force ke C-17 ne beech samudra mein MARCOS commando utaare. 40 ghante baad sabhi 35 luteron ne hathiyaar daal diye. Sabhi 17 bandhak surakshit.

Sources: USNI News, ThePrint, News On AIR''','#IndianNavy #MARCOS #INSKolkata #SSB #NDA','w_sea_drop')
story('sudan-landing','Andhera runway, night vision, 121 zindagiyan','IAF C-130J at Wadi Seidna, Sudan, 27-28 April 2023',[B+'theprint.in/defence/unlit-runway-degraded-airstrip-a-daring-midnight-rescue-operation-by-iaf-in-sudan/1545196',B+'www.tribuneindia.com/news/nation/iaf-pilots-land-aircraft-on-unlit-runway-to-rescue-121-502918'],'All facts in both reports.',[
('रात का अँधेरा,|runway पर|एक भी light नहीं,|और pilot को|यहीं उतरना था।','Raat ka *andhera,|runway par|*ek *bhi *light *nahi,|aur pilot ko|*yahin utarna tha.',['w_desert_land@night','w_desert_land@night:b 3'],'danger'),
('April 2023,|Sudan में लड़ाई छिड़ी हुई थी,|और कई Indians|राजधानी के पास फँसे थे।','April 2023,|*Sudan mein ladai chhidi hui thi,|aur kai *Indians|rajdhani ke paas *phanse the.',['w_desert_smoke@dusty'],'sad','SUDAN 2023'),
('उनमें बीमार लोग थे,|एक गर्भवती औरत थी,|और बंदरगाह वहाँ से|साढ़े आठ सौ kilometre दूर था।','Unme *beemaar log the,|ek *garbhvati aurat thi,|aur bandargaah wahan se|*850 kilometre door tha.',['w_desert_people','w_desert_people:b 2'],'sad','850 KM'),
('तब Air Force ने चुनी|Wadi Seidna की|एक छोटी सी पट्टी,|जिसकी सतह ख़राब थी,|और जहाँ fuel तक नहीं था।','Tab *Air *Force ne chuni|Wadi Seidna ki|ek chhoti si patti,|jiski satah *kharaab thi,|aur jahan *fuel tak nahi tha.',['w_desert_brief@night','w_desert_flight@night 2'],'dark'),
('सत्ताईस April की रात,|pilot ने|night vision goggles पहने,|sensor से देखा|कि रास्ता साफ़ है,|और plane उतार दिया।','27 April ki raat,|pilot ne|*night *vision *goggles pehne,|sensor se dekha|ki raasta saaf hai,|aur plane *utaar diya.',['w_desert_flight@night:b','w_desert_land@night 3'],'drive','NO LIGHTS'),
('Engine बंद नहीं किया,|क्योंकि हर second|ख़तरा था।','Engine *band *nahi kiya,|kyunki har second|*khatra tha.',['w_desert_board@night:b'],'danger'),
('आठ Garud commando|बाहर निकले,|और एक एक करके|सबको अंदर बैठाया।','*8 *Garud *commando|bahar nikle,|aur ek ek karke|sabko andar bithaya.',['w_desert_board@night'],'drive','GARUD'),
('फिर उसी अँधेरे में|plane वापस उड़ा,|और एक सौ इक्कीस लोग|सुरक्षित निकल आए।','Phir usi andhere mein|plane *wapas uda,|aur *121 *log|*surakshit nikal aaye.',['w_desert_flight@night','w_desert_flight@dawn 2'],'hope','121 LOG'),
('जहाँ रौशनी नहीं होती,|वहाँ भी|हमारे pilot पहुँचते हैं।','Jahan *roshni nahi hoti,|wahan bhi|hamare *pilot pahunchte hain.',['w_desert_salute@dawn'],'hope')],'desert',
'''Raat ka andhera. Runway par ek bhi light nahi. Aur pilot ko yahin utarna tha. 🌙✈️

27 April 2023, Sudan. Air Force ka C-130J night vision goggles ke sahare Wadi Seidna ki chhoti si patti par utra. Engine band nahi kiya. 8 Garud commando ne sabko andar bithaya, aur 121 log surakshit nikal aaye.

Sources: ThePrint, The Tribune''','#IndianAirForce #OperationKaveri #Garud #AFCAT #SSB','w_desert_board@night')
story('babu-cliff','Do din chattan par akela','Cherad hill rescue, Palakkad, 7-9 February 2022',[B+'www.thenewsminute.com/kerala/explained-how-kerala-trekker-was-rescued-after-48-hour-long-struggle-160818',B+'theprint.in/india/drones-mountaineers-rock-climbers-how-army-rescued-amateur-trekker-trapped-on-kerala-hill/825529',B+'www.tribuneindia.com/news/nation/army-rescues-trekker-trapped-in-hill-cleft-in-kerala-without-food-and-water-for-two-days-368403'],'Reports say 40 to 48 hours, so the script says about two days. The height is not given because reports differ.',[
('एक लड़का|सीधी चट्टान के बीच|फँसा था,|दो दिन से,|बिना खाना और पानी के।','Ek ladka|*seedhi *chattan ke beech|*phansa tha,|*do *din se,|bina khana aur paani ke.',['w_cliff_cliffman','w_cliff_cliffman:c 3'],'danger','2 DIN'),
('सात February 2022,|Kerala के Palakkad में|तेईस साल का Babu|दोस्तों के साथ|पहाड़ चढ़ने गया था।','7 February 2022,|Kerala ke *Palakkad mein|*23 *saal ka *Babu|doston ke saath|*pahaad chadhne gaya tha.',['w_hills_people','w_cliff_cliffman@dawn 3'],'still','BABU, 23'),
('उसका पैर फिसला,|और वो चट्टान की|एक छोटी सी दरार में|जा गिरा।','Uska *pair *phisla,|aur wo chattan ki|ek chhoti si *daraar mein|ja gira.',['w_cliff_cliffman:b'],'danger'),
('दोस्तों ने कोशिश की,|police और fire brigade ने|कोशिश की,|helicopter भी आया,|पर कोई उस तक|पहुँच नहीं पाया।','Doston ne koshish ki,|police aur fire brigade ne|koshish ki,|*helicopter bhi aaya,|par *koi us tak|*pahunch nahi paya.',['w_cliff_cliffheli','w_cliff_cliffheli:b 3'],'sad'),
('तब बुलाया गया|Army के पर्वतारोहियों को,|जो रात में ही|वहाँ पहुँच गए।','Tab bulaya gaya|*Army ke *parvatarohiyon ko,|jo raat mein hi|wahan pahunch gaye.',['w_hills_march@night','w_hills_brief@night 2'],'drive'),
('Lieutenant Colonel Hemant Raj ने|ऊपर से आवाज़ दी,|और Babu को भरोसा दिया|कि अब|Army आ गई है।','Lieutenant Colonel *Hemant *Raj ne|upar se awaaz di,|aur *Babu ko bharosa diya|ki ab|*Army aa gayi hai.',['w_hills_pull@night:b','w_cliff_cliffman@night:b 2'],'still'),
('सुबह होते ही|एक जवान रस्सी से|नीचे उतरा,|उसे पानी पिलाया,|और अपने साथ बाँध लिया।','Subah hote hi|ek jawan *rassi se|neeche utra,|use *paani pilaya,|aur apne saath *baandh liya.',['w_cliff_rope@dawn','w_cliff_rope:b 3'],'drive'),
('फिर ऊपर खड़ी team ने|रस्सी खींची,|और दोनों साथ में|ऊपर आ गए।','Phir upar khadi *team ne|rassi *kheenchi,|aur dono saath mein|*upar aa gaye.',['w_hills_pull','w_cliff_cliffup 2'],'hope'),
('ऊपर पहुँचते ही|Babu ने जवानों को|शुक्रिया कहा।','Upar pahunchte hi|Babu ne jawanon ko|*shukriya kaha.',['w_hills_people:b'],'hope')],'hills',
'''Do din. Bina khana, bina paani. Seedhi chattan ke beech akela. ⛰️

7 February 2022, Palakkad, Kerala. 23 saal ka Babu trekking karte hue phisal kar chattan ki daraar mein phans gaya. Helicopter bhi us tak nahi pahunch paya. Tab Army ke parvatarohi rassi se utre, aur use upar le aaye.

Sources: The News Minute, ThePrint, The Tribune''','#IndianArmy #Rescue #Kerala #SSB #NDA','w_cliff_cliffman')
story('abhilash-tomy','Beech samudra mein akela Navy officer','Cdr Abhilash Tomy, Golden Globe Race, September 2018',[B+'www.yachtingworld.com/news/golden-globe-skipper-recovering-hospital-dramatic-southern-ocean-rescue-116337',B+'www.onmanorama.com/news/kerala/2018/12/03/abhilash-tomy-recounts-struggle.html',B+'www.aljazeera.com/sports/2018/9/24/stranded-indian-sailor-abhilash-tomy-rescued-after-three-days',B+'www.yachtingmonthly.com/boat-events/golden-globe-race/abhilash-tomy-takes-second-place-in-the-2022-golden-globe-race-93914'],'Storm: 70 knots, about 130 km/h, waves 14 m, in the first report (150 km/h in the second), so the script gives only the waves.',[
('बीच समुद्र में|एक टूटी हुई नाव,|और अंदर एक Navy officer|जो हिल भी नहीं सकता था।','Beech *samudra mein|ek *tooti hui *naav,|aur andar ek *Navy *officer|jo *hil bhi nahi sakta tha.',['w_sea_wreck:c','w_sea_wreck:b 2'],'danger'),
('ये थे|Commander Abhilash Tomy,|जो अकेले|पूरी दुनिया का चक्कर|लगाने निकले थे।','Ye the|Commander *Abhilash *Tomy,|jo *akele|poori *duniya ka chakkar|lagane nikle the.',['w_sea_yacht','w_sea_yacht:b 3'],'still','AKELE'),
('इक्कीस September 2018,|South Indian Ocean में|तूफ़ान आया,|और चौदह metre ऊँची लहरों ने|नाव को पलट दिया।','21 September 2018,|South Indian Ocean mein|*toofaan aaya,|aur *14 *metre oonchi lehron ne|naav ko *palat diya.',['w_sea_yacht@rain','w_sea_yacht@rain:b 3'],'danger','14 METRE'),
('नाव का mast टूट गया,|कमर में गहरी चोट लगी,|और उन्होंने message भेजा,|मैं उठ नहीं सकता।','Naav ka *mast toot gaya,|*kamar mein gehri chot lagi,|aur unhone message bheja,|main *uth *nahi *sakta.',['w_sea_wreck@rain','w_sea_wreck@rain:b 2'],'sad','CANNOT GET UP'),
('Australia का शहर Perth भी|तीन हज़ार kilometre से|ज़्यादा दूर था।','Australia ka shehar Perth bhi|*3000 *kilometre se|zyada door tha.',['w_sea_wreck@blue:c'],'dark'),
('तीन दिन तक|वो नाव में लेटे रहे,|उल्टियाँ होती रहीं,|और पीने को थी|बस थोड़ी सी iced tea।','*Teen *din tak|wo naav mein *lete rahe,|ultiyaan hoti rahi,|aur peene ko thi|bas thodi si *iced *tea.',['w_sea_wreck@night:b','w_sea_wreck@dawn 3'],'sad','3 DIN'),
('फिर Indian Navy के plane ने|उनकी नाव ढूँढ ली।','Phir *Indian Navy ke *plane ne|unki naav *dhoondh li.',['w_sea_patrol'],'drive'),
('और चौबीस September को|French जहाज़ Osiris की team|उन तक पहुँची,|और stretcher पर|उन्हें बाहर निकाला।','Aur 24 September ko|French jahaaz *Osiris ki team|un tak *pahunchi,|aur *stretcher par|unhe bahar nikala.',['w_sea_pickup','w_sea_pickup:b 2'],'hope'),
('और जानते हो,|चार साल बाद|वो फिर उसी race में उतरे,|और दूसरे नंबर पर आए।','Aur jaante ho,|*4 *saal baad|wo phir usi race mein utre,|aur *doosre *number par aaye.',['w_sea_yacht@dawn','w_sea_yacht@dawn:b 2'],'hope','HAAR NAHI MAANI')],'sea',
'''Beech samudra mein ek tooti hui naav, aur andar ek Navy officer jo hil bhi nahi sakta tha. 🌊⛵

21 September 2018: Commander Abhilash Tomy akele duniya ka chakkar laga rahe the, jab 14 metre oonchi lehron ne naav palat di. Teen din baad madad pahunchi.

4 saal baad wo phir usi race mein utre, aur doosre number par aaye. Haar nahi maani.

Sources: Yachting World, Onmanorama, Al Jazeera''','#IndianNavy #AbhilashTomy #NeverGiveUp #SSB #CDS','w_sea_yacht@rain')
