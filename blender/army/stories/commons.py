"""Real photos from Wikimedia Commons (photos/KEY.jpg, fetched by the PHOTOS workflow) as the last picture of a story."""
import os,shutil
C={ # key: (credit on screen, address)
'jaguar':('Asli photo: Vayu Sena ke Jaguar (file photo), PIB / GODL-India','IAF Jaguars Aero India 2025.jpg'),
'jagbomb':('Asli photo: Jaguar se do 1000 pound bam (file photo), Indian Air Force / GODL-India','IAF Jaguar dropping two 1000 lb bombs.jpg'),
'c130dbo':('Asli photo: Vayu Sena ka C-130J, Daulat Beg Oldie (file photo), PIB / GODL-India','IAF C-130J Super Hercules at Daulat Beg Oldie.jpg'),
'su30il78':('Asli photo: Su-30 MKI hawa mein Il-78 se tel lete hue (file photo), Indian Air Force / GODL-India','Su-30 MKI doing in-flight refuelling from Ilyushin Il-78 of Indian Air Force during Konkan Shakti 21.jpg'),
'c17':('Asli photo: Vayu Sena ka C-17 (file photo), Indian Air Force / GODL-India','Boeing C-17 Globemaster III, Indian Air Force.jpg'),
'mi17jk':('Asli photo: Vayu Sena ka Mi-17 rescue mein (file photo, 2014), PIB / GODL-India','IAF MI-17 V5 helicopter during Rescue and Relief operation, in J&K on September 13, 2014.jpg'),
'mi17guj':('Asli photo: Vayu Sena ka flood rescue (file photo, 2017), Indian Air Force / GODL-India','2017 Gujarat Flood Rescue by Indian Air Force 05.jpg'),
'dhruvnavy':('Asli photo: Nau Sena ke Dhruv helicopter (file photo), Indian Navy / GODL-India','IN Dhruv helicopters.jpg'),
'kiran':('Asli photo: HJT-16 Kiran trainer, Navy (file photo), Indian Navy / GODL-India','HAL HJT-16 Kiran of Indian Navy.JPG'),
'shukla':('Asli photo: Wing Commander Shubhanshu Shukla, PMO / GODL-India','Wing Commander Shubhanshu Shukla.jpg'),
'diamond':('Asli photo: MT New Diamond ki aag, September 2020, Indian Coast Guard / GODL-India','ICGS Samudra Paheredar dousing fire onboard MT New Diamond.jpg'),
}
def put(name,key):
    """the photo line that make_batch1.story keeps; False while the photo is not there yet"""
    d=f'stories/{name}';f=f'photos/{key}.jpg'
    if key not in C or not os.path.exists(f):print('no photo yet:',name,key);return False
    os.makedirs(d,exist_ok=True);shutil.copy(f,d+'/photo.jpg');line='photo: {file: photo.jpg, credit: "%s"}   # https://commons.wikimedia.org/wiki/File:%s\n'%(C[key][0],C[key][1].replace(' ','_'))
    p=d+'/story.yaml';old=[l for l in open(p).read().splitlines(1) if not l.startswith('photo:')] if os.path.exists(p) else [];open(p,'w').write(line+''.join(old));return True
