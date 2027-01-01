"""Wgrywa pliki panelu do magazynu bazy. Hasło podaje się w zmiennej PO_HASLO (nigdy w pliku)."""
import json, os, re, urllib.request as U
B = 'https://lddcvprrytswwsboxtam.supabase.co'; K = 'sb_publishable_UyRZ8OwXFnrzsZXU4MLQrQ_44sRtDhb'; T = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'wynik/')
def f(p, d, h): return json.loads(U.urlopen(U.Request(B + p, d, {'apikey': K, 'User-Agent': 'curl/8', **h}), timeout=30).read())
t = f('/auth/v1/token?grant_type=password', json.dumps({'email': 'protokolocaleni@gmail.com', 'password': re.sub('[^a-z0-9]', '', os.environ['PO_HASLO'].lower())}).encode(), {'Content-Type': 'application/json'})['access_token']
for n, m in [('po-panel.js', 'text/javascript'), ('po-panel.css', 'text/css'), ('po-panel.json', 'application/json'), ('po-partner.js', 'text/javascript'), ('po-partner.css', 'text/css')] + [(f'po-panel-{r}.png', 'image/png') for r in (180, 192, 512)] + [('po-partner.json', 'application/json')] + [(f'po-partner-{r}.png', 'image/png') for r in (180, 192, 512)] + [(f'wstawka-{i}.{e}', m) for i in (1, 2, 3) for e, m in (('mp4', 'video/mp4'), ('jpg', 'image/jpeg'))] + [('mail-zgoda.jpg', 'image/jpeg'), ('mail-odmowa.jpg', 'image/jpeg'), ('mail-cena.jpg', 'image/jpeg')]:
    if n.startswith('mail-'): T2 = T.replace('wynik/', 'mail/') + n[5:]
    else: T2 = T + n
    if not os.path.exists(T2) and n.startswith('wstawka') and n.endswith('.mp4'): T2 = T + '../../../wideo/WSTAWKA_PARTNER_' + n[8] + '.mp4'
    if not os.path.exists(T2): print('brak', n); continue
    print(n, f('/storage/v1/object/panel/' + n, open(T2, 'rb').read(), {'Authorization': 'Bearer ' + t, 'Content-Type': m, 'x-upsert': 'true', 'cache-control': 'max-age=60'}).get('Key'))
