import json
d=json.load(open('slownik.json'))
open('po-en.js','w').write(open('silnik.js').read().replace('/*SLOWNIK*/',json.dumps(d,ensure_ascii=False,separators=(',',':'))))
