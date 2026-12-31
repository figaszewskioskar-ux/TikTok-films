import subprocess,numpy as np,json,sys
from dialog import S
def m(x):
    n=640; F=[];H=[]
    for k in range(0,len(x)-n*2,160):
        s=x[k:k+n*2]*np.hanning(n*2); e=(s**2).mean()
        if e<(x**2).mean()*.25: continue
        r=np.correlate(s,s,'full')[n*2-1:]; w=np.correlate(np.hanning(n*2),np.hanning(n*2),'full')[n*2-1:]; r=r/r[0]/(w/w[0]+1e-6); j=35+np.argmax(r[35:228]); q=min(.999,r[j])
        if q>.45: F.append(16000/j); H.append(10*np.log10(q/(1-q)))
    return np.median(F),np.mean(H),np.std(12*np.log2(np.array(F)/np.median(F)))
for a in sys.argv[1:]:
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','quiet','-i',f'glos2/{a}.mp3','-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout,'f4'); d=json.load(open(f'glos2/{a}.json'))
    for v in d['voice_segments']:
        i=v['dialogue_input_index']; p,q=v['start_time_seconds'],v['end_time_seconds']; y=x[int(p*16000):int(q*16000)]; print(a,S[a[0]][i][0],S[a[0]][i][1],'%.1f s'%(q-p),'f0 %.0f HNR %.1f rozrzut %.1f'%m(y))
