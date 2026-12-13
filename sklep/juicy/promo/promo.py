# Film promocyjny Juicy Couture grafit – 1080x1920, 30 fps. Użycie: python3 promo.py FONTDIR OUT_DIR
import sys, math, subprocess, numpy as np, wave
from PIL import Image, ImageDraw, ImageFont, ImageFilter
FD, OUT = sys.argv[1], sys.argv[2]
SRC = '/home/user/TikTok-films/sklep/juicy/juicy_%d.jpg'
W, H, FPS = 1080, 1920, 30
INK=(38,35,41); ROSE=(194,87,127); BLUSH=(246,239,236); PINKL=(243,184,205)
F = lambda n,s: ImageFont.truetype(f'{FD}/{n}.ttf', s)
SER, SERI, J5, J7 = 'cormi','corm','jost5','jost7'   # cormi=regular, corm=italic
imgs = {i: Image.open(SRC % i).convert('RGB') for i in range(1,8)}
def cover(im, z, fx=.5, fy=.5):
    s = max(W/im.width, H/im.height)*z
    w, h = int(im.width*s), int(im.height*s)
    r = im.resize((w,h), Image.BILINEAR)
    x = int((w-W)*fx); y = int((h-H)*fy)
    return r.crop((x,y,x+W,y+H))
ease = lambda t: 1-(1-max(0,min(1,t)))**3
# sceny: (start, koniec, zdjęcie, zoom0, zoom1, fx, fy, teksty)
SC = [
 (0.0, 2.5, 1, 1.25,1.05,.5,.45, 'hook'),
 (2.5, 5.0, 2, 1.05,1.18,.5,.4, 'name'),
 (5.0, 7.0, 3, 1.15,1.30,.5,.5, 'ccc'),
 (7.0, 9.0, 4, 1.10,1.25,.45,.4, 'heart'),
 (9.0, 11.0,5, 1.20,1.06,.5,.5, 'back'),
 (11.0,13.0,6, 1.08,1.22,.5,.55,'inside'),
 (13.0,15.5,7, 1.15,1.05,.5,.5, 'vinted'),
 (15.5,18.5,0, 1,1,.5,.5,'grid'),
 (18.5,22.0,0, 1,1,.5,.5,'end'),
]
DUR = 22.0
def shade(im, top=False):
    g = Image.new('L',(1,H))
    for y in range(H):
        a = max(0,(y-H*.45)/(H*.55)) if not top else 0
        g.putpixel((0,y), int(220*a**1.3))
    g = g.resize((W,H))
    dark = Image.new('RGB',(W,H),(20,16,22))
    return Image.composite(dark, im, g)
SHADE = None
def pill(d, x, y, txt, bg, fg, f, pad=(26,12), anchor='l'):
    tw = d.textlength(txt, font=f); bh = f.size+pad[1]*2
    if anchor=='c': x = x - (tw+pad[0]*2)/2
    d.rounded_rectangle((x,y,x+tw+pad[0]*2,y+bh), radius=bh/2, fill=bg)
    d.text((x+pad[0], y+pad[1]-f.size*.08), txt, font=f, fill=fg)
def txt(base, lines, y0, lt, x=80, align='l'):
    """lines: [(tekst, font, kolor)] – wjazd z dołu + przenikanie"""
    lay = Image.new('RGBA',(W,H),(0,0,0,0)); d = ImageDraw.Draw(lay)
    y = y0
    for k,(s,f,c) in enumerate(lines):
        e = ease((lt-.08*k)/.45); off = (1-e)*60
        if e<=0: y += f.size*1.05; continue
        if isinstance(c, tuple) and len(c)==4 and c[3]=='pill':
            pill(d, x if align=='l' else W/2, y+off, s, c[0] if False else ROSE, (255,255,255), f, anchor='c' if align=='c' else 'l')
            y += f.size+40; continue
        tw = d.textlength(s, font=f); xx = x if align=='l' else (W-tw)/2
        sh = Image.new('RGBA',(W,H),(0,0,0,0)); ds = ImageDraw.Draw(sh)
        ds.text((xx+3, y+off+4), s, font=f, fill=(0,0,0,int(150*e)))
        lay = Image.alpha_composite(lay, sh.filter(ImageFilter.GaussianBlur(6))); d = ImageDraw.Draw(lay)
        d.text((xx, y+off), s, font=f, fill=c+(int(255*e),))
        y += f.size*1.05
    base.paste(lay, (0,0), lay)
P = (0,0,0,'pill')
TEXTS = {
 'hook':  ([('RZADKI KOLOR',F(J7,34),P),('Ten kolor',F(SER,120),(255,255,255)),('zniknął',F(SERI,130),PINKL),('ze sklepów',F(SER,120),(255,255,255))],1010),
 'name':  ([('Juicy Couture',F(SER,118),(255,255,255)),('Daydreamer',F(SERI,128),PINKL),('w graficie',F(J5,54),(255,255,255))],1080),
 'ccc':   ([('100% ORYGINAŁ',F(J7,34),P),('Oryginał',F(SER,120),(255,255,255)),('z salonu CCC',F(SERI,118),PINKL),('nowa · nieużywana · z metką',F(J5,46),(255,255,255))],1010),
 'heart': ([('Serce',F(SER,120),(255,255,255)),('z kluczykiem',F(SERI,118),PINKL),('srebrne zawieszki',F(J5,50),(255,255,255))],1110),
 'back':  ([('Miękki welur',F(SER,118),(255,255,255)),('+ czarna skóra',F(SERI,118),PINKL),('naszywka serce J z tyłu',F(J5,48),(255,255,255))],1110),
 'inside':([('Metaliczne',F(SER,118),(255,255,255)),('wnętrze',F(SERI,128),PINKL),('kieszonka na zamek',F(J5,50),(255,255,255))],1110),
 'vinted':([('ZAUFANIE',F(J7,34),P),('30+ sprzedanych',F(SER,112),(255,255,255)),('na Vinted',F(SERI,124),PINKL),('wszystkie oryginalne',F(J5,50),(255,255,255))],1010),
}
def grid(lt):
    im = Image.new('RGB',(W,H),BLUSH)
    cells = [(1,70,190),(4,570,190),(5,70,780),(6,570,780)]
    for k,(i,x,y) in enumerate(cells):
        e = ease((lt-.1*k)/.5)
        if e<=0: continue
        ph = imgs[i].resize((440,560)); s = .85+.15*e
        ph = ph.resize((int(440*s),int(560*s)))
        m = Image.new('L',ph.size,0); ImageDraw.Draw(m).rounded_rectangle((0,0)+ph.size,radius=34,fill=255)
        im.paste(ph,(int(x+(440-ph.width)/2),int(y+(560-ph.height)/2)+int((1-e)*40)),m)
    d = ImageDraw.Draw(im)
    e = ease((lt-.5)/.5)
    if e>0:
        f = F(SER,230); s='11'; tw=d.textlength(s,font=f)
        d.text(((W-tw)/2,1330+(1-e)*50), s, font=f, fill=ROSE)
        f2 = F(J7,52); s2='SZTUK W TYM KOLORZE'; tw=d.textlength(s2,font=f2)
        d.text(((W-tw)/2,1555+(1-e)*50), s2, font=f2, fill=INK)
    return im
def endcard(lt):
    im = Image.new('RGB',(W,H),BLUSH); d = ImageDraw.Draw(im)
    e = ease(lt/.6)
    ph = cover(imgs[1],1.0).resize((560,746)); s=.9+.1*e
    ph = ph.resize((int(560*s),int(746*s)))
    m = Image.new('L',ph.size,0); ImageDraw.Draw(m).rounded_rectangle((0,0)+ph.size,radius=40,fill=255)
    im.paste(ph,(int((W-ph.width)/2),300+int((1-e)*40)),m)
    pill(d, W/2, 270, 'RZADKI KOLOR', ROSE, (255,255,255), F(J7,32), anchor='c') if e>.5 else None
    def c(s,f,y,col,dl):
        ee = ease((lt-dl)/.45)
        if ee<=0: return
        tw = d.textlength(s,font=f); a = int(255*ee)
        col2 = tuple(int(BLUSH[i]+(col[i]-BLUSH[i])*ee) for i in range(3))
        d.text(((W-tw)/2, y+(1-ee)*40), s, font=f, fill=col2)
    c('Juicy Couture Daydreamer', F(SER,74), 1090, INK, .3)
    c('515 zł', F(SER,170), 1170, ROSE, .5)
    c('oryginał z CCC · nowa z metką', F(J5,44), 1370, INK, .7)
    ee = ease((lt-.9)/.45)
    if ee>0:
        f=F(J7,50); s='LINK W BIO'; tw=d.textlength(s,font=f)
        x=(W-tw)/2-50; y=1450+(1-ee)*40
        d.rounded_rectangle((x,y,x+tw+100,y+110),radius=55,fill=INK)
        d.text((x+50,y+26),s,font=f,fill=(255,255,255))
    c('protokolocaleni.online/juicy', F(J5,40), 1590, INK, 1.1)
    c('możesz też kupić przez Vinted', F(J5,36), 1645, (108,100,105), 1.25)
    return im
def frame(t):
    for (a,b,i,z0,z1,fx,fy,key) in SC:
        if a<=t<b: break
    lt = t-a; p = lt/(b-a)
    if key=='grid': im = grid(lt)
    elif key=='end': im = endcard(lt)
    else:
        im = cover(imgs[i], z0+(z1-z0)*p, fx, fy)
        im = Image.composite(Image.new('RGB',(W,H),(20,16,22)), im, SHADE)
        ls, y0 = TEXTS[key]; txt(im, ls, y0, lt+(.6 if key=='hook' else 0))
    # błysk na cięciu
    if lt<.12 and t>0.1:
        im = Image.blend(im, Image.new('RGB',(W,H),(255,255,255)), .55*(1-lt/.12))
    return im
g = np.zeros((H,1),np.uint8)
for y in range(H):
    a = max(0,(y-H*.36)/(H*.28)); g[y,0]=int(238*min(1,a**1.1))
SHADE = Image.fromarray(np.repeat(g,W,1),'L')
p = subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-',
  '-c:v','libx264','-preset','medium','-crf','18','-pix_fmt','yuv420p',f'{OUT}/video.mp4'],stdin=subprocess.PIPE)
N = int(DUR*FPS)
for n in range(N):
    p.stdin.write(frame(n/FPS).tobytes())
    if n%60==0: print(n,'/',N,flush=True)
p.stdin.close(); p.wait()
# --- muzyka: spokojny bit 120 BPM (generowany lokalnie) ---
SR=44100; L=int(DUR*SR); tt=np.arange(L)/SR; mix=np.zeros(L)
def add(sig, at):
    i=int(at*SR); n=min(len(sig),L-i)
    if n>0: mix[i:i+n]+=sig[:n]
bt=.5
k_t=np.arange(int(.35*SR))/SR; kick=np.sin(2*np.pi*(50+90*np.exp(-k_t*30))*k_t)*np.exp(-k_t*9)
c_t=np.arange(int(.2*SR))/SR; clap=np.random.randn(len(c_t))*np.exp(-c_t*25)*.35
h_t=np.arange(int(.05*SR))/SR; hat=np.random.randn(len(h_t))*np.exp(-h_t*90)*.12
hat=np.convolve(hat,[1,-1],'same')
chords=[[57,60,64,67],[53,57,60,64],[48,52,55,59],[55,59,62,65]]  # Am7 Fmaj7 Cmaj7 G7
for b in range(int(DUR/bt)):
    at=b*bt
    if at>DUR-1.2: break
    add(kick*.9, at) if b%2==0 or b%8==7 else None
    if b%4 in (1,3): add(clap, at)
    add(hat, at); add(hat*.6, at+bt/2)
for bar in range(int(DUR/2)):
    ch=chords[bar%4]; n=int(2*SR); x=np.arange(n)/SR; env=np.minimum(1,x/.08)*np.exp(-x*.6)
    s=sum(np.sin(2*np.pi*440*2**((m-69)/12)*x)*.08 + np.sin(2*np.pi*440*2**((m-57)/12)*x)*.03 for m in ch)
    add(s*env, bar*2)
fade=np.ones(L); fe=int(1.0*SR); fade[-fe:]=np.linspace(1,0,fe); mix*=fade
mix=mix/np.max(np.abs(mix))*.8
w=wave.open(f'{OUT}/beat.wav','wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
w.writeframes((mix*32767).astype(np.int16).tobytes()); w.close()
print('ok')
