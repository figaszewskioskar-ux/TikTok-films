"""Ujęcia i czasy liczone od nagrań. H = Halina do kamery, Y = podwórko."""
import json, os; O_S = json.load(open(os.path.dirname(os.path.abspath(__file__)) + '/os.json')); KW = O_S['kwestie']
S_ = lambda i: KW[i][0]; E_ = lambda i: KW[i][1]; SL = lambda i, n: [w for w in O_S['napisy'] if w[3] == i][n][0]; EL = lambda i, n: [w for w in O_S['napisy'] if w[3] == i][n][1]
POCZ = O_S['pocz']; OST = lambda a, b: a if a in KW else b; I5, I7 = OST('N5', '15'), OST('N7', '17')
_p = [('N01', POCZ), ('N02', POCZ + .92), ('N03', S_('N2') - .05), ('N04', SL('N2', 4) - .05), ('N05', SL('N2', 6) - .05), ('N06', S_('N3') - .05), ('N07', SL('N3', 5) - .05),
      ('H10', S_('04') - .05), ('Y11', SL('04', 6) - .05), ('Y12', S_('05') - .05), ('H13', SL('05', 5) - .05),
      ('H14', S_('06') - .05), ('Y15', SL('06', 2) - .05), ('H16', SL('06', 6) - .05), ('Y17', E_('06') + .02), ('H18', S_('07') - .05), ('H19', SL('07', 7) - .05), ('Y20', E_('07') + .05),
      ('H21', S_('08') - .05), ('Y22', SL('08', 3) - .25), ('H23', S_('09') - .05), ('Y24', SL('09', 4) - .05), ('Y25', SL('09', 10) - .05), ('H26', S_('10') - .05), ('H27', SL('10', 3) - .05), ('Y28', SL('10', 7) - .05),
      ('H29', S_('11') - .05), ('Y30', SL('11', 1) - .05), ('Y30b', SL('11', 5) - .05), ('H31', S_('12') - .05), ('Y32', SL('12', 2) - .0), ('H33', SL('12', 6) - .05), ('Y34', S_('13') - .30), ('H35', E_('13') + .05), 
      ('H37', S_(I5) - .05), ('Y37', SL(I5, 2) - .05), ('Y38', E_(I5) - .02), ('H39', S_('16') - .05), ('Y41', E_('16') + .05), ('H40', S_(I7) - .05), ('H42', SL(I7, 4) - .05), ('Y43', E_(I7) + .05)]
KARTA = 2.1; KON = E_(I7) + 4.6 + KARTA
PLAN = [(n, a, b) for (n, a), b in zip(_p, [x[1] for x in _p[1:]] + [KON - KARTA])]
if __name__ == '__main__': [print(n, round(a, 2), round(b - a, 2)) for n, a, b in PLAN]; print('razem', round(KON - POCZ, 2))
