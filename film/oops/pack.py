"""builds the Windows zip:  pack.py step1|film out.zip"""
import sys, os, zipfile
H = os.path.dirname(os.path.abspath(__file__)); mode, out = sys.argv[1:3]
if mode == 'voice':
    z = zipfile.ZipFile(out, 'w', zipfile.ZIP_DEFLATED); B = open(H + '/win/voice.bat.txt').read()
    for n, m, d in (('voices_pc.bat', 'samples', r'C:\film_en\voices'), ('episode_voice_pc.bat', 'episode', r'C:\film_en')): z.writestr(n, B.replace('@@MODE@@', m).replace('@@DIR@@', d).replace('\n', '\r\n'))
    for f in ('voice_pc.py', 'sound.py', 'film.py', 'captions.py', 'lib/fonts/Baloo2.ttf', *(f'episodes/ep01_{x}' for x in ('story.py', 'cues.json', 'sfx.json', 'sfx_v1.json'))): z.write(f'{H}/{f}', 'film/' + f)
    z.close(); print(out, os.path.getsize(out) // 1024, 'kB', zipfile.ZipFile(out).namelist()); sys.exit()
EP = os.environ.get('EP', 'ep01')
if mode in ('film', 'all'):      # never ship a film package that cannot finish
    miss = [f for f in (f'audio/{EP}.wav', f'audio/{EP}.json', f'episodes/{EP}.py', f'episodes/{EP}_story.py', f'episodes/{EP}_cues.json', f'episodes/{EP}_voice.json', 'voice_recipe.json') if not os.path.exists(f'{H}/{f}') or os.path.getsize(f'{H}/{f}') < (1000 if f.endswith('.wav') else 1)]
    if miss: sys.exit(f'BLAD: nie robie paczki {EP}, brakuje: ' + ', '.join(miss) + f'\nDzwiek robi: python sound.py {EP}')
z = zipfile.ZipFile(out, 'w', zipfile.ZIP_DEFLATED); bat = open(H + '/win/common.bat.txt').read()
if mode == 'all':      # render, then narrator if the key is set in that window
    bat = bat.replace('set PYTHONUTF8=1', 'set PYTHONUTF8=1\nset EP=' + EP).replace('"%PY%" render_en.py @@MODE@@ %*\nif errorlevel 4 goto blad\nif errorlevel 3 goto stop\nif errorlevel 1 goto blad', '"%PY%" render_en.py film\nif errorlevel 4 goto blad\nif errorlevel 3 goto stop\nif errorlevel 1 goto blad\n:koniec')
z.writestr('FILM.bat' if mode == 'all' else {'step1': 'STEP1_profile.bat', 'banner': 'BANNER.bat'}.get(mode, 'render_en.bat'), bat.replace('@@MODE@@', mode).replace('\n', '\r\n'))
for d in (('', 'lib', 'lib/fonts', 'episodes') if mode == 'banner' else ('', 'lib', 'lib/fonts', 'episodes', 'audio')):
    p = os.path.join(H, d)
    for f in sorted(os.listdir(p)) if os.path.isdir(p) else []:
        q = os.path.join(p, f)
        if os.path.isfile(q) and f.endswith(('.py', '.json', '.ttf', '.wav')) and f not in ('t1.py', 'pack.py', 'sketch.py', 'sketch2.py', 'pt.py', 'board.py', 'cover02.py', 'avatar.py', 'sheet_hero.py', 'open_frame.py', 'open_frame_cam.py', 'grade.py', 'voice_lead.py', 'voice_here.py', 'plan.py') and (mode != 'all' or 'ep0' not in f or EP in f): z.write(q, 'film/' + (d + '/' if d else '') + f)
if os.path.exists(f'{H}/episodes/{EP}.py') and 'valley' in open(f'{H}/episodes/{EP}.py').read(): [z.write(f'{H}/lib/tex/{f}', f'film/lib/tex/{f}') for f in sorted(os.listdir(H + '/lib/tex')) if f.endswith(('.jpg', '.txt'))]
z.close(); print(out, os.path.getsize(out) // 1024, 'kB'); print('\n'.join(zipfile.ZipFile(out).namelist()))
