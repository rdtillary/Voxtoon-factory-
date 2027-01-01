import os
C={
'jawab':("I.O. ke 5 sawaal, aur 5 galat jawab! Inme se kitne tum bhi dete? 👇",["Army kyun join karni hai? Rata hua jawab","Kamzori poochi, apni hi taareef kar di","Nahi pata tha, tukka laga diya","Number kam aaye, doosron par ilzaam","Hobby likhi, par jhoothi"]),
'body':("Muh se kuch nahi bola, phir bhi 5 galtiyan! Tumne kitni pakdi? 👇",None),
'trap':("I.O. ke 5 trap sawaal! Tum kitnon mein phanste? 👇",["Reject ki baat par gidgidana","Sahi jawab bhi badal dena","Dosti ya imaandari?","Ek saath kai sawaal","I.O. ki chuppi se ghabrana"]),
'gd':("Ek hi GD, 5 galtiyan! Tumne kitni pakdi? 👇",["Chillana","Doosre ki baat beech mein kaatna","GTO ko dekhkar bolna","Ekdum chup rehna","Ek hi point baar baar"]),
'exit':("Interview badhiya gaya, phir jaate jaate 5 galtiyan! 👇",["I.O. ke kahe bina uth gaya","Result pooch liya","Kursi ghaseeti aur chhod di","Bina bole nikal gaya","Darwaza patka, phone nikaala"]),
'ppdt':("PPDT ki 5 galtiyan, aur screening mein bahar! Tum kaunsi karte ho? 👇",None),
'waiting':("Interview room ke bahar bhi 5 galtiyan! Tum kaunsi karte ho? 👇",None),
'piq':("PIQ form ki 5 galtiyan, jin par I.O. seedha sawaal karega! 👇",["Jhoothi hobby","Khaana khaali chhodna","Badha chadhakar likhna","Kaata peeti","Likha, aur bhool gaya"]),
'lecturette':("3 minute ka lecturette, 5 galtiyan! Tumne kitni pakdi? 👇",None),
'conference':("SSB ka aakhri din, 2 minute, aur 5 galtiyan! 👇",["Board dekhkar darna","Shikayaton ki list","Chhote sawaal par lamba bhaashan","Result poochna","Dheele pad jaana"])}
C['body']=(C['body'][0],["Jhuki hui peeth","Nazrein zameen par","Baar baar sir khujana","Pair par pair, hilta joota","Idhar udhar dekhna"])
C['ppdt']=(C['ppdt'][0],["Tasveer aate hi likhna shuru","Superman wala hero","Rati hui kahani","Narration mein nazrein neeche","Discussion mein ad jaana"])
C['waiting']=(C['waiting'][0],["Number aane tak phone","Jo bahar aaya, use pakad liya","Zor zor se hansi mazaak","Raat bhar jaagkar ubaasi","Ghabrahat mein chakkar"])
C['lecturette']=(C['lecturette'][0],["Sabse mushkil topic chun liya","3 minute mein poora bhaashan ratna","Chhat aur zameen ko dekhna","Haath baandhkar akad jaana","1 minute mein sab bol diya, phir chup"])
o='/home/user/voxtoon-factory-/galti/reels';os.makedirs(o,exist_ok=True)
for k,(h,L) in C.items():
    open(f'{o}/galti-{k}.txt','w').write(h+'\n\n'+'\n'.join(f'{i+1}. {x}' for i,x in enumerate(L))+'\n\nSSB ki poori taiyari ke liye comment karo "SSB", link DM mein mil jayega.\nUs dost ko bhejo jiska SSB aane wala hai.\n\n#ssb #ssbinterview #nda #cds #indianarmy #defenceaspirants #ssbarena\n')
