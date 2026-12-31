"""przegląd ruchu: przeg.py katalog wynik.png szer kolumny S01 S02 … – wszystkie wyrenderowane klatki ujęć obok siebie"""
import sys, glob, json, os; from PIL import Image, ImageDraw
D, W, sz, kol = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4]); K = []
for n in sys.argv[5:]:
    o = json.load(open(f'{D}/{n}/opis.json')); T = Image.open(f'{D}/{n}/tlo.png').convert('RGB')
    for p in sorted(glob.glob(f'{D}/{n}/[0-9]*.png')): im = T.copy(); im.paste(Image.open(p).convert('RGB'), tuple(o['box'][:2])); im = im.resize((sz, sz * 16 // 9), 1); ImageDraw.Draw(im).text((4, 4), n + ' ' + os.path.basename(p)[:5], fill='#ff0'); K.append(im)
    if o['box'] is None or not glob.glob(f'{D}/{n}/[0-9]*.png'): K.append(T.resize((sz, sz * 16 // 9), 1))
h = sz * 16 // 9; w = Image.new('RGB', (sz * kol, h * -(-len(K) // kol))); [w.paste(k, (i % kol * sz, i // kol * h)) for i, k in enumerate(K)]; w.save(W); print(len(K), w.size)
