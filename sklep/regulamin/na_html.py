"""REGULAMIN.md / ZWROTY.md → prosty HTML do zasad sklepu Shopify."""
import re, sys, html
o = []; ul = False
for l in open(sys.argv[1], encoding='utf-8').read().split('\n'):
    l = l.strip()
    if ul and not l.startswith('- '): o.append('</ul>'); ul = False
    if not l or l.startswith('# '): continue
    t = re.sub(r'(protokolocaleni@gmail\.com)', r'<a href="mailto:\1">\1</a>', html.escape(l, quote=False))
    if l.startswith('## '): o.append(f'<h2>{t[3:]}</h2>')
    elif l.startswith('- '):
        if not ul: o.append('<ul>'); ul = True
        o.append(f'<li>{t[2:]}</li>')
    else: o.append(f'<p>{t}</p>')
if ul: o.append('</ul>')
print(''.join(o))
