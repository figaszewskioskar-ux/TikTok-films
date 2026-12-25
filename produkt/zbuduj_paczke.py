"""Składa paczkę sprzedażową: kopiuje aktualny silnik do zestaw-3d (bez naszych reklam i starych postaci), PDF i pakuje ZIP.
Uruchom: python3 produkt/zbuduj_paczke.py"""
import os, re, shutil, subprocess, zipfile
P = os.path.dirname(os.path.abspath(__file__)); F = os.path.join(P, '..', 'film'); Z = os.path.join(P, 'zestaw-3d'); W = os.path.join(P, 'paczka', 'Warsztat_Grozy')
rd = lambda p: open(p, encoding='utf-8').read()
def wr(p, s): os.makedirs(os.path.dirname(p), exist_ok=True); open(p, 'w', encoding='utf-8').write(s)
def ile(s, a, b, n=1):
    assert s.count(a) >= n, ('brak fragmentu', a[:60]); return s.replace(a, b)
# --- silnik 3D ---
for f in ['three.iife.js', 'THREE_LICENSE.txt']: shutil.copy(os.path.join(F, 'g3d', f), os.path.join(Z, 'g3d', f))
wr(Z + '/g3d/core.js', rd(F + '/g3d/core.js'))
pp = rd(F + '/g3d/people.js'); i = pp.index('// gotowa obsada'); wr(Z + '/g3d/people.js', pp[:i] + "// obsada: dopisuj własne postacie w scenes.js, np. OBSADA.bohater = () => person3({...})\nconst OBSADA = {};\n")
wr(Z + '/g3d/world.js', rd(F + '/g3d/world.js'))
wr(Z + '/g3d/miara.js', rd(F + '/g3d/miara.js').replace('cd film && NODE_PATH=$(npm root -g) node g3d/miara.js leg45b 10.5 14 26 46', 'node g3d/miara.js przyklad-3d 1 5').replace('w CLAUDE.md', 'w poradniku (rozdział 13)').replace('window.FILM, null, { timeout: 60000 }', 'window.FILM, null, { timeout: 120000 }'))
L = rd(F + '/lib.js').split('\n'); ix = lambda s: next(i for i, l in enumerate(L) if l.startswith(s))
lib = L[2:ix('function card(')] + [L[ix('function shade(')]] + L[ix('function jolt('):ix('// ekran z naszą stroną')]
lib = '// Podstawowe narzędzia silnika: czas, matematyka, napisy, efekty. Klatka = renderFrame(t), płótno 1080×1920.\n' + '\n'.join(lib) + "\n// obraz na ekranie telewizora (podmień na własny)\nfunction siteScreen(c, x, y, w, h) { c.fillStyle = '#0B0C10'; c.fillRect(x, y, w, h); for (let i = 0; i < 900; i++) { c.fillStyle = `rgba(190,205,255,${hash(i) * .35})`; c.fillRect(x + hash(i + 3) * w, y + hash(i + 7) * h, 7, 3); } }\n"
wr(Z + '/lib.js', lib)
e = rd(F + '/engine.js'); e = ile(e, '// Silnik BLOK 94: oś czasu', '// Silnik filmu: oś czasu'); e = ile(e, "EPC.badge || 'BLOK 94'", "EPC.badge || 'ODC. 1'")
a = e.index('// ---------- wtrącenie'); b = e.index('function captions('); e = e[:a] + e[b:]
e = ile(e, "  if (EPC.bio !== false) bioPlug(c, t);\n", ''); e = ile(e, "  if (EPC.bio !== false) { add(BIO_RAW, 'whoosh'); add(BIO_RAW + .05, 'tik'); }\n", ''); wr(Z + '/engine.js', e)
wr(Z + '/render.js', rd(F + '/render.js').replace('EP=odc2', 'EP=przyklad-3d').replace("process.env.EP || 'odc1'", "process.env.EP || 'przyklad-3d'").replace('window.FILM);\n', 'window.FILM, null, { timeout: 120000 });\n', 1))
wr(Z + '/film.html', rd(F + '/film.html').replace("|| 'odc1'", "|| 'przyklad-3d'").replace('ep=odc2', 'ep=przyklad-3d'))
a = rd(F + '/audio.py'); wr(Z + '/audio.py', ile(a.replace("'kaptur'", "'cien'"), 'Syntetyczna ścieżka dźwiękowa do BLOK 94 · ODC. 1.', 'Miks dźwięku odcinka: tło, uderzenia, lektor.').replace("'kurier': (140, 0.1), 'zdzisiek': (125, 0.25), 'halina': (330, 0.05), ", '').replace("VOICE = {'kuba'", "VOICE = {'lektor'"))
wr(Z + '/narr.py', rd(F + '/narr.py').replace('odc2', 'przyklad-3d'))
s = rd(F + '/sfx.py'); i = s.index('SFX = {'); j = s.index('\n}\n', i) + 3; s = s[:i] + 'SFX = {}   # efekty wpisujesz w <odcinek>/config.py: SFX = {"nazwa": (sekundy, czy_pętla, "opis po angielsku")}\n' + s[j:]
s = '"""Własne efekty dźwiękowe (ElevenLabs Sound Effects). Wynik: cache/sfx/<nazwa>.wav (48 kHz mono)."""\n' + s[s.index('import json'):]; wr(Z + '/sfx.py', s)
wr(Z + '/preview_lines.py', rd(F + '/preview_lines.py'))
wr(Z + '/build.sh', '''#!/bin/bash
# Pełny film 3D:  ./build.sh przyklad-3d            szybki szkic:  RS=.5 ./build.sh przyklad-3d
set -e
cd "$(dirname "$0")"; EP=${1:-przyklad-3d}; export EP
mkdir -p "$EP/out" cache/sfx; for f in ../dzwieki/*.wav; do [ -e "cache/sfx/$(basename "$f")" ] || cp "$f" cache/sfx/; done
if grep -q "^PREVIEW_NO_VOICE = True" "$EP/config.py"; then python3 preview_lines.py "$EP"; else python3 narr.py "$EP"; fi
python3 sfx.py "$EP"
node render.js cues
node render.js video ${N:-4}
python3 audio.py "$EP"
ffmpeg -y -v error -i "$EP/out/video_noaudio.mp4" -i "$EP/out/audio.wav" -map 0:v -map 1:a -c:v libx264 -preset slow -crf 17 -maxrate 5M -bufsize 10M -pix_fmt yuv420p \\
  -af "loudnorm=I=-14:TP=-1.5:LRA=11" -c:a aac -b:a 256k -ar 48000 -shortest -movflags +faststart "$EP/out/final.mp4"
echo "Gotowe: $EP/out/final.mp4"
''')
os.chmod(Z + '/build.sh', 0o755)
wr(Z + '/package.json', '{\n  "name": "warsztat-grozy-3d",\n  "private": true,\n  "scripts": { "klatki": "node render.js stills 1.5 8 20" },\n  "dependencies": { "playwright": "^1.48.0" }\n}\n')
# --- paczka ---
D = W + '/zestaw-3d'; shutil.rmtree(D, ignore_errors=True)
shutil.copytree(Z, D, ignore=shutil.ignore_patterns('out', 'cache', 'timeline.js', '__pycache__', 'node_modules', 'package-lock.json', 'build.log'))
shutil.rmtree(W + '/kreator', ignore_errors=True); shutil.copytree(P + '/kreator', W + '/kreator')
subprocess.run(['node', P + '/polecenia.js'], check=True)
for f in ['ZACZNIJ_TUTAJ.md', 'ZASADY_DLA_AI.md', 'polecenia.md']: shutil.copy(P + '/teksty/' + f, W + '/' + f)
for k in ['zestaw-3d', 'zestaw-startowy']: shutil.copy(P + '/teksty/ZASADY_DLA_AI.md', W + '/' + k + '/CLAUDE.md')
if os.path.exists(Z + '/przyklad-3d/out/podglad.mp4'): shutil.copy(Z + '/przyklad-3d/out/podglad.mp4', W + '/zestaw-3d/przyklad-3d/STRACH_Z_POLA_podglad.mp4')
zle = [os.path.join(r, f) for r, _, fs in os.walk(W) for f in fs if f.endswith(('.js', '.py', '.md', '.html', '.json', '.sh')) and re.search(r'BLOK 94|blok ?94|kaptur\W|sk_[0-9a-f]{20}|gmail\.com', rd(os.path.join(r, f)).replace('protokolocaleni@gmail.com', ''))]
assert not zle, zle
shutil.copy(P + '/poradnik/Warsztat_Grozy_poradnik.pdf', W + '/Warsztat_Grozy_poradnik.pdf')
zp = P + '/Warsztat_Grozy_2.0.zip'; os.path.exists(zp) and os.remove(zp)
with zipfile.ZipFile(zp, 'w', zipfile.ZIP_DEFLATED, compresslevel=9) as z:
    for r, d, fs in os.walk(W):
        d.sort()
        for f in sorted(fs): q = os.path.join(r, f); z.write(q, os.path.relpath(q, os.path.dirname(W)))
print('ZIP', round(os.path.getsize(zp) / 1e6, 2), 'MB')
