# buzz.py FILES: finds loud static (flat spectrum) in a voice or finished file
import sys,subprocess,numpy as np
for f in sys.argv[1:]:
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar','24000','-f','f32le','-'],capture_output=True).stdout,np.float32);n=480
    y=x[:len(x)//n*n].reshape(-1,n);F=np.abs(np.fft.rfft(y*np.hanning(n),axis=1))**2+1e-12;F=F[:,4:220];fl=np.exp(np.log(F).mean(1))/F.mean(1);e=np.sqrt((y**2).mean(1));b=(fl>.3)&(e>.06)
    t=[round(float(i)*n/24000,2) for i in np.where(b)[0]];print(f.split('/')[-1],len(t),t[:20])
