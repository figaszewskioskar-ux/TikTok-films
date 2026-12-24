# Trailer: fragmenty gotowego filmu (z lektorem i napisami) + szybki montaż + plansza.  python3 zloz.py
import subprocess as sp, os, sys
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'out'))
V='../../leg45b/out/video_noaudio.mp4'; A='../../leg45b/out/audio.wav'; S='../../cache/sfx/'
# (źródło, start w filmie, długość, czy bierzemy dźwięk filmu)
L=[(V,54.5,2.6,1),(V,60.75,.6,0),('pysk_1.mp4',0,.6,0),(V,90.2,.7,0),('czern',0,.4,0),('KARTA',0,3.6,0)]
t=0; P=[]
for s,a,d,z in L: P.append((round(t,3),s,a,d,z)); t+=d
END=t; T=[p[0] for p in P]; print('razem',round(END,2),T)
# dźwięk
E=[('riser',T[1]-1.4,-9),('lawina',T[1],-8),('krok_olbrzym',T[1],-2),*[('hit_low',T[i],-1) for i in (1,2,3)],('warkot_olbrzym',T[2],-5),('ryk_olbrzym',T[3]-.1,0),
   ('hit_low',T[5]+.35,-2),('door_bang',T[5]+.75,-4),('heartbeat',T[5]+.8,-9),('oddech_olbrzym',T[5]+1.5,-7)]
I=[];F='';M='';n=0
for t0,s,a,d,z in P:
    if z: I+=['-ss',str(a),'-t',str(d),'-i',A]; F+=f'[{n}]aresample=48000,aformat=channel_layouts=stereo,afade=t=in:d=0.02,afade=t=out:st={d-.06:.3f}:d=0.06,adelay={int(t0*1000)}:all=1[s{n}];'; M+=f'[s{n}]'; n+=1
stop=[(0,T[4]+.1),(T[5],END)]
for s,a,g in E:
    e=next(q[1] for q in stop if q[0]-.01<=a<q[1]); d=e-a
    I+=['-i',S+s+'.wav']; F+=f'[{n}]aresample=48000,aformat=channel_layouts=stereo,atrim=0:{d:.3f},afade=t=out:st={max(0,d-.1):.3f}:d=0.1,volume={g}dB,adelay={int(a*1000)}:all=1[s{n}];'; M+=f'[s{n}]'; n+=1
sp.run(['ffmpeg','-y','-v','error',*I,'-filter_complex',F+M+f'amix=inputs={n}:normalize=0:duration=longest,apad,atrim=0:{END:.3f},alimiter=limit=0.85,afade=t=out:st={END-.4:.3f}:d=0.4','-ar','48000','dzwiek.wav'],check=True)
if len(sys.argv)>1: sys.exit()
for w in ('jutro','dzis'):
    I=[];F='';M='';n=0
    for t0,s,a,d,z in P:
        for s2,d2 in ([(w+'_7.5.mp4',1.8),(w+'_9.3.mp4',1.8)] if s=='KARTA' else [(s,d)]):
            I+=(['-f','lavfi','-t',f'{d2}','-i','color=black:s=1080x1920:r=30'] if s2=='czern' else ['-ss',str(a),'-t',f'{d2+.2}','-i',s2]); k=round(d2*30)
            F+=f'[{n}:v]fps=30,trim=end_frame={k},setpts=PTS-STARTPTS,setsar=1,format=yuv420p[v{n}];'; M+=f'[v{n}]'; n+=1
    sp.run(['ffmpeg','-y','-v','error',*I,'-i','dzwiek.wav','-filter_complex',F+M+f'concat=n={n}:v=1[v]','-map','[v]','-map',f'{n}:a','-c:v','libx264','-preset','faster','-crf','17','-maxrate','6M','-bufsize','12M','-af','loudnorm=I=-14:TP=-1.5','-c:a','aac','-b:a','192k','-ar','48000','-movflags','+faststart',f'../../../wideo/LEGENDY/ZAPOWIEDZ_{w}.mp4'],check=True)
print('ok')
