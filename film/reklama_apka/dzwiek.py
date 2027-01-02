"""lektor + lokalne efekty + prosty podkład wygenerowany tutaj -> out/mix.wav"""
import numpy as np,subprocess,glob,os,sys,json
SR=48000;ST='story' in sys.argv;N=int((29.2 if ST else 30)*SR);S=[.1,2.5,7.85,16.3,20.85,26.6]
def w(p):return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',p,'-ac','2','-ar','48000','-f','f32le','-'],capture_output=True).stdout,np.float32).reshape(-1,2).copy()
v=np.zeros((N,2));m=np.zeros((N,2));fx=np.zeros((N,2))
def put(b,x,t,g=1):
    a=max(0,int(t*SR));x=x[:N-a];b[a:a+len(x)]+=x*g
for i,s in enumerate(S):
    x=w(f'glosy/{i}.wav')
    if ST and i==5:x=x[int(1.21*SR):].copy();x[:240]*=np.linspace(0,1,240)[:,None]
    x/=np.sqrt((x**2).mean());put(v,x,s,.13)
# podkład 100 BPM: stopa, klaśnięcie, hihat, bas i akordy moll
rng=np.random.default_rng(4);B=.6
def t_(d):return np.arange(int(d*SR))/SR
def st(x):return np.stack([x,x],1)
t=t_(.32);kick=np.sin(2*np.pi*(48*t+ (150-48)/38*(1-np.exp(-38*t))))*np.exp(-11*t)
t=t_(.18);n=rng.standard_normal(len(t));clap=np.diff(n,prepend=0)*np.exp(-26*t)*.35
t=t_(.05);hat=np.diff(np.diff(rng.standard_normal(len(t)),prepend=0),prepend=0)*np.exp(-90*t)*.1
ak=[(57,60,64),(53,57,60),(48,55,64),(55,59,62)];f=lambda k:440*2**((k-69)/12)
k=0
while 5.95+k*B<N/SR-.6:
    T=5.95+k*B;A=ak[(k//4)%4]
    put(m,st(kick),T,.55)
    if k%2:put(m,st(clap),T,.35)
    for h in(0,.5):put(m,st(hat),T+h*B,.5)
    for h in(0,.75 if k%2 else .5):
        t=t_(.28);put(m,st(np.tanh(2*np.sin(2*np.pi*f(A[0]-24)*t))*np.exp(-5*t)*np.minimum(1,t*300)),T+h*B,.2)
    t=t_(.5);q=f(A[(k*2)%3]+12);put(m,st((np.sin(2*np.pi*q*t)+.3*np.sin(4*np.pi*q*t))*np.exp(-7*t)*np.minimum(1,t*400)),T+.25*B,.09)
    k+=1
D='../cache/sfx/'
def sfx(n,t,g):
    p=glob.glob(D+n+'.*')
    if not p:print('brak',n);return
    x=w(p[0]);x/=max(1e-6,abs(x).max());put(fx,x,t,g)
sfx('hit_low',0,.9);sfx('ryk_olbrzym',0,.55);sfx('tension',0,.1);fx[int(6.6*SR):]=0
for T in(1.4,3.3,4.1,5.1):sfx('hit_low',T,.5)
for q in range(22):sfx('tap',2.55+q*.1,.1)
sfx('whoosh',5.55,.45);sfx('boom',6.0,.4)
for z in(7.5,9.95,11.82,13.35,15.15):sfx('tap',z,.6)
for z in(11.8,13.15,14.45):sfx('whoosh',z,.2)
for q in range(7):sfx("tap",16.4+q*.46,.35)
sfx('dzwonek_ding',17.1,.25);sfx('whoosh',20.45,.4);sfx('moneta',21.87,.35);sfx('whoosh',24.1,.25);sfx('whoosh',26.15,.4);sfx('hit_low',26.42,.7)
for z in(27.9 if ST else 28,28.9):sfx('tap',z,.6)
e=np.convolve(abs(v).mean(1),np.ones(4800)/4800,'same');duck=1-.45*np.clip(e/.05,0,1)
mix=v*1.0+m*duck[:,None]*.42+fx*(.55+.45*duck[:,None]);f_=int(.35*SR);mix[-f_:]*=np.linspace(1,0,f_)[:,None]
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar','48000','-ac','2','-i','-','-af','loudnorm=I=-14:TP=-1.5:LRA=9,aresample=48000','out/mix_story.wav' if ST else 'out/mix.wav'],input=mix.astype(np.float32).tobytes())
