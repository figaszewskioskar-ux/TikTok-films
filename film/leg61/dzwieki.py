"""cykady, głuche „po…”, pukanie w szybę: własne dźwięki (uruchamiać w film/)"""
import numpy as np, wave
sr=48000; r=np.random.default_rng(4)
def bp(x,a,b):
    F=np.fft.rfft(x); f=np.fft.rfftfreq(len(x),1/sr); F*=np.exp(-((f-(a+b)/2)/((b-a)/2))**4); return np.fft.irfft(F,len(x))
def zap(n,x,p=.7):
    x=x/np.abs(x).max()*p; w=wave.open(f'cache/sfx/{n}.wav','wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes((x*32767).astype('<i2').tobytes()); w.close()
N=sr*12; t=np.arange(N)/sr
cy=sum(bp(r.standard_normal(N),f-500,f+500)/ .3*(.55+.45*np.sign(np.sin(2*np.pi*m*t))*.8)*(.6+.4*np.sin(2*np.pi*k/12*t+p)) for f,m,k,p in [(4600,46,2,0),(5600,58,3,1.3),(6900,71,1,2.6)])
sw=np.zeros(N)
for v,(f,g) in enumerate([(4150,.0),(4480,.37)]):
    for i in range(int(12/.75)):
        for j in range(3):
            a=int((i*.75+g+j*.045)*sr); m=int(.03*sr)
            if a+m<N: sw[a:a+m]+=np.hanning(m)*np.sin(2*np.pi*f*np.arange(m)/sr)
zap('cykady',cy/np.abs(cy).max()+.5*sw,.5)
m=int(.55*sr); q=np.arange(m)/sr; po=np.sin(2*np.pi*np.cumsum(118+90*np.exp(-q*26))/sr)*np.exp(-q*8)+.5*np.sin(2*np.pi*236*q)*np.exp(-q*16)+.25*bp(r.standard_normal(m),300,900)*np.exp(-q*60)
e=po.copy()
for d,g in [(.11,.35),(.23,.2)]: k=int(d*sr); e[k:]+=po[:-k]*g
zap('gluche_po',e,.9)
m=int(.3*sr); q=np.arange(m)/sr; sz=sum(g*np.sin(2*np.pi*f*q)*np.exp(-q*d) for f,g,d in [(1240,.8,38),(2310,.5,50),(3720,.35,70),(210,.9,45)])+.3*r.standard_normal(m)*np.exp(-q*300)
zap('szyba_puk',sz,.85)
