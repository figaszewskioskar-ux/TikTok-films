"""en.txt (numer=tekst) + dyn.json -> slownik.json. Numery to miejsca w uniq.json (polskie teksty zebrane ze strony)."""
import json
s=json.load(open('uniq.json'));d={}
for l in open('en.txt'):
    i,t=l.rstrip('\n').split('=',1)
    if s[int(i)]!=t:d[s[int(i)]]=t
d.update(json.load(open('dyn.json')));json.dump(d,open('slownik.json','w'),ensure_ascii=False,indent=0)
