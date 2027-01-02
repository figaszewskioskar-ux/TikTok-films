import re
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont as iv
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.boundsPen import BoundsPen
f=iv(TTFont('A.ttf'),{'wght':850,'wdth':100});gs=f.getGlyphSet();cm=f.getBestCmap()
def zn(t,cel_w,cel_h):
    xs=0;L=[]
    for c in t:g=cm[ord(c)];L.append((g,xs));xs+=gs[g].width-(25 if len(t)>1 else 0)
    B=[1e9,1e9,-1e9,-1e9]
    for g,x in L:
        b=BoundsPen(gs);gs[g].draw(b);a=b.bounds;B=[min(B[0],a[0]+x),min(B[1],a[1]),max(B[2],a[2]+x),max(B[3],a[3])]
    s=min(cel_w/(B[2]-B[0]),cel_h/(B[3]-B[1]));p=SVGPathPen(gs,lambda v:f'{v:.2f}'.rstrip('0').rstrip('.'))
    for g,x in L:gs[g].draw(TransformPen(p,(s,0,0,-s,20+(x-(B[0]+B[2])/2)*s,20+(B[1]+B[3])/2*s)))
    return p.getCommands()
ZL,EU=zn('zł',23,22),zn('€',23,23)
pl='<path fill="#fff" d="M0 0h40v20H0z"/><path fill="#dc143c" d="M0 20h40v20H0z"/>'
# Union Jack z przesuniętymi czerwonymi ukosami (jak na prawdziwej fladze)
gb='<path fill="#012169" d="M0 0h40v40H0z"/><path stroke="#fff" stroke-width="7" d="M0 0l40 40M40 0L0 40"/><path fill="#c8102e" d="M0 0l20 20h-3.800L0 3.800zM40 40L20 20h3.800L40 36.200zM40 0L20 20v-3.800L36.200 0zM0 40l20-20v3.800L3.800 40z"/><path stroke="#fff" stroke-width="12" d="M20 0v40M0 20h40"/><path stroke="#c8102e" stroke-width="7.2" d="M20 0v40M0 20h40"/>'
zl=f'<path fill="#ffc53d" d="M0 0h40v40H0z"/><path fill="#1b1405" d="{ZL}"/>'
eu=f'<path fill="#1f49c8" d="M0 0h40v40H0z"/><path fill="#fff" d="{EU}"/>'
I=lambda x:f'<i><svg viewBox="0 0 40 40" aria-hidden="true">{x}</svg></i>'
p='/home/user/TikTok-films/sklep/jezyk/po-jezyk-guzik.liquid';s=open(p).read()
s=re.sub(r'<span class="mo mj">.*?</span>',lambda m:'<span class="mo mj">'+I(pl)+I(gb)+'</span>',s,flags=re.S)
s=re.sub(r'<span class="mo mw">.*?</span>',lambda m:'<span class="mo mw">'+I(zl)+I(eu)+'</span>',s,flags=re.S)
a=s.index('<style>');b=s.index('#w2 .na .w:has(.mon){gap')
css='''<style>.mon{display:flex;align-items:center;flex:none;height:40px;padding:0 3px;border-radius:99px;background:rgba(255,255,255,.1);box-sizing:border-box}html body .mon button,#w2 .mon button{all:unset;box-sizing:border-box;position:relative;width:36px;height:44px;margin:-2px 0;display:grid;place-items:center;cursor:pointer;perspective:260px;-webkit-tap-highlight-color:transparent}html body .mon button:focus-visible{outline:3px solid #ffc53d;outline-offset:0;border-radius:99px}.mon .mo{position:relative;display:block;width:30px;height:30px;transform-style:preserve-3d;transition:transform .6s cubic-bezier(.3,1.4,.5,1)}.mon .mo>i{position:absolute;inset:0;border-radius:50%;overflow:hidden;backface-visibility:hidden;-webkit-backface-visibility:hidden}.mon .mo>i::after{content:"";position:absolute;inset:0;border-radius:50%;box-shadow:inset 0 0 0 1px rgba(0,0,0,.22)}.mon .mo svg{display:block!important;width:30px!important;height:30px!important;max-width:none!important}.mon .mo>i+i{transform:rotateY(180deg)}html[data-j=en] .mon .mj,html[data-w=EUR] .mon .mw{transform:rotateY(180deg)}@media(hover:hover){.mon button:hover .mo>i{filter:brightness(1.12)}}.mon button:active{transform:scale(.9)}.mon.hej .mo{animation:monhej 1.1s .2s cubic-bezier(.3,1.3,.5,1) 1}.mon.hej button+button .mo{animation-delay:.35s}@keyframes monhej{0%,100%{rotate:y 0deg}35%{rotate:y 38deg}70%{rotate:y -18deg}}@media(prefers-reduced-motion:reduce){.mon .mo{transition:none!important;animation:none!important}}
'''
s=s[:a]+css+s[b:]
open(p,'w').write(s)
