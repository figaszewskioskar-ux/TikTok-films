"""Składa aplikację: szablon strony (wynik/page.warsztat.liquid) + warsztat.css i warsztat.js do publicznego magazynu „panel”.
Publiczne są tylko wygląd i logowanie. Treść (kroki, polecenia, baza wiedzy) leży w bazie i wychodzi dopiero po sprawdzeniu klucza – nie dodawaj jej tutaj ani do repozytorium.
Wgranie: PO_HASLO=… python3 zbuduj.py wgraj"""
import json,os,re,sys,hashlib,urllib.request as U
T=os.path.dirname(os.path.abspath(__file__))+'/';s=open(T+'warsztat.html',encoding='utf8').read();os.makedirs(T+'wynik',exist_ok=True)
css=re.search(r'<style>\n(.*?)</style>',s,re.S);js=re.search(r'</dialog>\n(<div class="to".*?</div>)\n<script>\n(.*)</script></body>',s,re.S);c=s.index('<svg hidden>')
html=s[c:js.end(1)]
J="document.getElementById('rama').innerHTML="+json.dumps(html,ensure_ascii=False).replace('</','<\\/')+";\n"+js.group(2);C=css.group(1)
v=hashlib.md5((J+C).encode()).hexdigest()[:8];M='https://lddcvprrytswwsboxtam.supabase.co/storage/v1/object/public/panel/'
h=s[:css.start()]+f'<link rel="stylesheet" href="{M}warsztat.css?v={v}">'+s[css.end():s.index('<svg hidden>')]+f'<div id="rama"></div><script src="{M}warsztat.js?v={v}"></script></body></html>\n'
for n,t in(('page.warsztat.liquid',h),('warsztat.css',C),('warsztat.js',J)):open(T+'wynik/'+n,'w',encoding='utf8').write(t);print(n,len(t))
if 'wgraj' in sys.argv:
    B='https://lddcvprrytswwsboxtam.supabase.co';K='sb_publishable_UyRZ8OwXFnrzsZXU4MLQrQ_44sRtDhb'
    def f(p,d,h):return json.loads(U.urlopen(U.Request(B+p,d,{'apikey':K,'User-Agent':'curl/8',**h}),timeout=40).read())
    t=f('/auth/v1/token?grant_type=password',json.dumps({'email':'protokolocaleni@gmail.com','password':re.sub('[^a-z0-9]','',os.environ['PO_HASLO'].lower())}).encode(),{'Content-Type':'application/json'})['access_token']
    for p,n,m in [(T+'wynik/','warsztat.css','text/css'),(T+'wynik/','warsztat.js','text/javascript')]+[(os.path.dirname(x)+'/',os.path.basename(x),'text/javascript' if x.endswith('.js') else 'image/webp') for x in sys.argv[2:]]:
        print(n,bool(f('/storage/v1/object/panel/'+n,open(p+n,'rb').read(),{'Authorization':'Bearer '+t,'Content-Type':m,'x-upsert':'true','cache-control':'max-age=300'}).get('Key')))
