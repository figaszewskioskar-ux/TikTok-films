import sys, os; from ujecia_c import *
src = open(TB + '/../mon1/kadry.py').read().replace("from ujecia import *; from pauzy import nowy, stary;", "").replace("n not in ('S03', 'S04', 'S06', 'S08', 'S14', 'S16', 'S34', 'S35', 'S45')", "True").replace("(432, 768, 10) if", "(int(os.environ.get('PW', 432)), int(os.environ.get('PW', 432)) * 16 // 9, int(os.environ.get('SP', 10))) if").replace("/../proby/", os.environ.get('PD', '/../proby/')); nowy = stary = lambda t: t; TU = TB
exec(src)
