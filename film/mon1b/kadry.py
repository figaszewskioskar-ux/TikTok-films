import sys, os; from ujecia_c import *
src = open(TB + '/../mon1/kadry.py').read().replace("from ujecia import *; from pauzy import nowy, stary;", "").replace("n not in ('S03', 'S04', 'S06', 'S08', 'S14', 'S16', 'S34', 'S35', 'S45')", "True"); nowy = stary = lambda t: t; TU = TB
exec(src)
