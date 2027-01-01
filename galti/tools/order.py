import re
A=open('/tmp/g/all').read().split();S={n:(re.search(r'^set: *(\w+)',open(f'/tmp/g/r/{n}.txt').read(),re.M) or [0,'io'])[1] for n in A}
b1='pitaji salary dobara command baithna tat khabar mess aawaaz dost srt parichay reporting ghar raat'.split()
io='seedhi kamzori armyday gapyear haath fauj jhooth basics ladki stress marks rapid asafalta khel din bahar chai pados planb aankhein naam gaon seva ajeeb order nahipata kitab dushman aakhri dress train chalaak paise leader niji naksha film teenshabd engineer yaar didi yojana bhai nabbe'.split()
ot='pgt wat screenout gdpart2 medical coaching ppdt2 pehlaraat ladke5 oir snake mobile conf2 hgt sd lec2 dorm2 gpe maa piq2 obstacle taiyari recommend garmi'.split()
assert sorted(b1+io+ot)==sorted(A),(set(A)-set(b1+io+ot),set(b1+io+ot)-set(A))
o=[];i=j=0
while i<len(io) or j<len(ot):
    if j*len(io)<=i*len(ot)-len(ot)*.5 and j<len(ot) or i>=len(io):o.append(ot[j]);j+=1
    else:o.append(io[i]);i+=1
T=b1+o;T.remove('armyday');T.insert(7,'armyday')   # 15 January is Army Day
open('/tmp/g/order','w').write('\n'.join(T));print(len(b1+o));print(' '.join(f'{n}' if S[n]=='io' else n.upper() for n in b1+o))
