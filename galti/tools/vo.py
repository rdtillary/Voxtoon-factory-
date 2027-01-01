# vo.py NAME... : voice_jobs/galti-NAME/reel.yaml with one take per speaker (the whole part in one go), L01.. in the order of who()
import sys,os,json;sys.path.insert(0,'/tmp/g');from comp import parse
V={'n':'Achird','c':'Puck','i':'Charon','d':'Umbriel'}
def who(L):return [w for w in 'ncid' if any(l['who']==w for l in L)]
if __name__=='__main__':
    for n in sys.argv[1:]:
        H,L=parse(n);v=dict(V)
        if 'voice' in H:v.update(x.split('=') for x in H['voice'].split())
        d=f'/home/user/voxtoon-factory-/voice_jobs/galti-{n}';os.makedirs(d,exist_ok=True)
        with open(d+'/reel.yaml','w') as f:
            f.write(f'# "5 galtiyan" series: {n}. One take per speaker; prep.py cuts it into lines.\nvoice: Achird\nlines:\n')
            for w in who(L):f.write('- say: '+json.dumps(' '.join(l['text'] for l in L if l['who']==w),ensure_ascii=False)+f'\n  who: p{w}\n  voice: {v[w]}\n')
