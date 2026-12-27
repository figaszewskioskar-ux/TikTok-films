"""Sprawdza głosy serii na bieżącym koncie ElevenLabs i dodaje brakujące z biblioteki głosów.
Użycie: python3 film/glosy_konto.py  (klucz wstrzykuje proxy środowiska)"""
import json, os, urllib.request, urllib.error
KEY = os.environ.get('ELEVEN_API_KEY', 'proxy-injected')
VOICES = [('lektor', 'eodmrbuYw8DsHyDR5b6f', '1043d4f9fea830ee8f9a2bb1803bfed8bf2c09f9b4584e4d0db7ff100b2ff401', 'Victor - Warm & Engaging Narrator'),
          ('kuba', 'mr1ubFaLs5xVrh1EqWtc', 'a043df56b11c6b0a1fb2683f1f9c8f37e83ef156a808a1e1fb83a88f8a02b8ad', 'Konwersacyjny kAImil'),
          ('babcia', '6qkrzTbAj75WW5U8X5mB', '0471683625633f757030fac65cc0aff4f241d16be9add2dbace36120760eb163', 'Babcia Bożenka'),
          ('mama', 'Xb7hH8MSUJpSbSDYk0k2', None, 'Alice'),
          ('zloczynca', 'bX8ZXtFbQtanSpI1KPZ1', 'c70c0c7a0d16e77e5940f2b254a4aa68e89b16ddbae083f650cfd317f7675028', 'Ksawery lektor grozy'),
          ('kolega', '0Wf1qAPYadufJQRrU48G', '7656b415518d625cd1c9fb7a29ef4ebec167ae934c15b262cf7a575d2728175d', 'Thomas Martin'),
          ('zegarmistrz', 'GYIFzZqrrlcE48raxPZg', '0e4895fb0271ec509c7cb36dddc304856f073a4a944bd69e8f8a1dfe98e1d2e8', 'Dziadek Wiktor'),
          ('mama2', '3U1eLgixPqHuRDH10Wyb', 'aaaf45281f1eae8b44b197ad76dfd02ea70e1458d3787080f88d690a3175969f', 'Julia')]
def req(url, data=None):
    r = urllib.request.Request(url, data=json.dumps(data).encode() if data else None, headers={'xi-api-key': KEY, 'Content-Type': 'application/json'}, method='POST' if data else 'GET')
    with urllib.request.urlopen(r, timeout=60) as f: return json.load(f)
u = req('https://api.elevenlabs.io/v1/user'); s = u.get('subscription', {})
print('Konto:', u.get('first_name'), u.get('user_id'), '| plan:', s.get('tier'), '| zostało znaków:', s.get('character_limit', 0) - s.get('character_count', 0))
for role, vid, owner, name in VOICES:
    try: req(f'https://api.elevenlabs.io/v1/voices/{vid}'); print(f'OK      {role:10s} {vid}'); continue
    except urllib.error.HTTPError: pass
    if not owner: print(f'BRAK    {role:10s} {vid} (wbudowany – sprawdź ręcznie)'); continue
    try: r = req(f'https://api.elevenlabs.io/v1/voices/add/{owner}/{vid}', {'new_name': name}); print(f'DODANO  {role:10s} {r.get("voice_id")}' + ('' if r.get('voice_id') == vid else '  <- INNE ID, popraw config.py'))
    except urllib.error.HTTPError as e: print(f'BŁĄD    {role:10s} {vid}: {e.code} {e.read()[:200]}')
