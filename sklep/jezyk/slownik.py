"""en.txt (numer=tekst) + dyn.json -> slownik.json. Numery to miejsca w uniq.json (polskie teksty zebrane ze strony).
Klucze dostają też nowe nazwy (Warsztat Filmów, bez „horrorów”), stare zostają, dopóki są gdziekolwiek na stronie."""
import json,re
ZM=[(r'(Warszta[a-z]*) Grozy',r'\1 Filmów'),('Kreator Grozy','Kreator Filmów'),('filmy grozy z AI','filmy z AI'),('animowane horrory','animowane filmy'),('Te horrory rysuje','Te filmy rysuje'),('animowanych horrorów','animowanych filmów')]
def nowy(k):
    for a,b in ZM:k=re.sub(a,b,k)
    return k
s=json.load(open('uniq.json'));d={}
for l in open('en.txt'):
    i,t=l.rstrip('\n').split('=',1)
    if s[int(i)]!=t:d[s[int(i)]]=t
d.update(json.load(open('dyn.json')))
for k,v in list(d.items()):d[nowy(k)]=v
json.dump(d,open('slownik.json','w'),ensure_ascii=False,indent=0)
