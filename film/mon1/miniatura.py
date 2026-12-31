"""miniaturka odc. 1: Halina z lornetką, Zdzisiek zagląda, z tyłu pokój; tekst dokłada PIL.  python miniatura.py [szer] [próbki]"""
import sys; from ujecia import *
w = int(sys.argv[1]) if len(sys.argv) > 1 else 360; pr = int(sys.argv[2]) if len(sys.argv) > 2 else 8
czysto(); ustawienia(w, w * 16 // 9, pr); p = okno('hz', False, hx=-.17, zx=.33); X = OX - .17
p.halina(2.4, 'lornetka', yaw=.0, pitch=.04, brew=1., szer=.8, us=dict(open=.75, wide=.3)); p.zdzisiek(2.4, 'zlozone', yaw=-.55, pitch=.0, brew=1., szer=1., spoj=(-.5, 0), us=dict(open=.55), mrugn=0)
lampa('AREA', (OX - 1.0, -1.6, OZ + 1.2), 22, '#ffd2a0', .7, (X, 0, OZ + .5)); lampa('AREA', (OX + 1.2, .9, OZ + 1.1), 26, '#ff9a50', .5, (X, .2, OZ + .6)); kamera((OX + .02, -1.66, OZ + .50), (OX + .035, 0, OZ + .57), 44, (X, -.10, OZ + .52), 3.2); zrob(sys.argv[3] if len(sys.argv) > 3 else 'proby/mini.png')
