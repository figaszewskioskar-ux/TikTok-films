"""builds the Windows zip:  pack.py step1|film out.zip"""
import sys, os, zipfile
H = os.path.dirname(os.path.abspath(__file__)); mode, out = sys.argv[1:3]; z = zipfile.ZipFile(out, 'w', zipfile.ZIP_DEFLATED); bat = open(H + '/win/common.bat.txt').read(); z.writestr({'step1': 'STEP1_profile.bat', 'banner': 'BANNER.bat'}.get(mode, 'render_en.bat'), bat.replace('@@MODE@@', mode).replace('\n', '\r\n'))
for d in (('', 'lib', 'lib/fonts', 'episodes') if mode == 'banner' else ('', 'lib', 'lib/fonts', 'episodes', 'audio')):
    p = os.path.join(H, d)
    for f in sorted(os.listdir(p)) if os.path.isdir(p) else []:
        q = os.path.join(p, f)
        if os.path.isfile(q) and f.endswith(('.py', '.json', '.ttf', '.wav')) and f not in ('t1.py', 'pack.py', 'sketch.py'): z.write(q, 'film/' + (d + '/' if d else '') + f)
z.close(); print(out, os.path.getsize(out) // 1024, 'kB'); print('\n'.join(zipfile.ZipFile(out).namelist()))
