"""Wspólna scena: ujęcia starego silnika z karykaturami i nową osią czasu."""
import sys, os, json; TB = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [TB, TB + '/../mon1b', TB + '/../mon1', TB + '/../ludzie']
import rezyser as R; from karykatura import HalinaK, ZdzisiekK, MariuszK, obrot
R.Halina, R.Zdzisiek, R.Mariusz = HalinaK, ZdzisiekK, MariuszK
if os.path.exists(TB + '/mowa.json'): R.MOWA.clear(); R.MOWA.update(json.load(open(TB + '/mowa.json')))
import ujecia as UJ; from ujecia import *; U.clear()
