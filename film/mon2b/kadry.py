import sys, os; from ujecia_t import *
if any(x not in ('H01', 'H02', 'H03', 'Y04', 'Y05', 'H06') for x in sys.argv[2:]): from ujecia_u import *
src = open(TB + '/../mon1/kadry.py').read().replace("from ujecia import *; from pauzy import nowy, stary;", "").replace("n not in ('S03', 'S04', 'S06', 'S08', 'S14', 'S16', 'S34', 'S35', 'S45')", "True").replace("(432, 768, 10) if", "(int(os.environ.get('PW', 432)), int(os.environ.get('PW', 432)) * 16 // 9, int(os.environ.get('SP', 10))) if").replace("/../proby/", '/../proby/'); nowy = stary = lambda t: t; TU = TB
exec(src)
