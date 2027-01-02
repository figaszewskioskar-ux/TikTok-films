"""lektor + lokalne efekty + prosty podkład wygenerowany tutaj -> out/mix.wav"""
import numpy as np,subprocess,glob,os
SR=48000;N=int(21.9*SR);S=[.25,2.85,5.9,11.6,13.8,18.8]
def w(p):return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',p,'-ac','2','-ar','48000','-f','f32le','-'],capture_output=True).stdout,np.float32).reshape(-1,2).copy()
v=np.zeros((N,2));m=np.zeros((N,2));fx=np.zeros((N,2))
def put(b,x,t,g=1):
    a=max(0,int(t*SR));x=x[:N-a];b[a:a+len(x)]+=x*g
for i,s in enumerate(S):
    x=w(f'glosy/{i}.wav');x/=np.sqrt((x**2).mean());put(v,x,s,.13)
# podkład 100 BPM: stopa, klaśnięcie, hihat, bas i akordy moll
rng=np.random.default_rng(4);B=.6
def t_(d):return np.arange(int(d*SR))/SR
def st(x):return np.stack([x,x],1)
t=t_(.32);kick=np.sin(2*np.pi*(48*t+ (150-48)/38*(1-np.exp(-38*t))))*np.exp(-11*t)
t=t_(.18);n=rng.standard_normal(len(t));clap=np.diff(n,prepend=0)*np.exp(-26*t)*.35
t=t_(.05);hat=np.diff(np.diff(rng.standard_normal(len(t)),prepend=0),prepend=0)*np.exp(-90*t)*.1
ak=[(57,60,64),(53,57,60),(48,55,64),(55,59,62)];f=lambda k:440*2**((k-69)/12)
k=0
while 2.85+k*B<21.3:
    T=2.85+k*B;A=ak[(k//4)%4]
    put(m,st(kick),T,.55 if T<21 else 0)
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
sfx('hit_low',.0,.8)
for T in(.72,1.36,2.0):sfx('hit_low',T,.5)
sfx('riser',2.9-4 if False else .0,.12)
sfx('whoosh',5.35,.45);sfx('boom',5.9,.4)
import json
for z in(7.0,7.55,8.3,9.35,10.2):sfx('tap',z,.5)
sfx('whoosh',13.45,.4);sfx('moneta',14.75,.35);sfx('dzwonek_ding',17.0,.3);sfx('whoosh',18.35,.4);sfx('hit_low',18.65,.6);sfx('tap',20.0,.7);sfx('tap',21.1,.7)
e=np.convolve(abs(v).mean(1),np.ones(4800)/4800,'same');duck=1-.45*np.clip(e/.05,0,1)
mix=v*1.0+m*duck[:,None]*.42+fx*(.55+.45*duck[:,None]);f_=int(.35*SR);mix[-f_:]*=np.linspace(1,0,f_)[:,None]
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar','48000','-ac','2','-i','-','-af','loudnorm=I=-14:TP=-1.5:LRA=9,aresample=48000','out/mix.wav'],input=mix.astype(np.float32).tobytes())
