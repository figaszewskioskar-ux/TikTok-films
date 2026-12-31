"""Przechodnie w tle: te same prawdziwe postacie co obsada, w innych ubraniach."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'ludzie')); from obsada2 import *
def przechodzien(x, y, rot=0., pl='#5a4a7a', sp='#2f3440', wl='#3a2a20', rodz='czapka', torba=None, w=1.):
    ko = rodz in ('chustka', 'wlosy'); P = Mama() if ko else Mariusz(kol=sp, pasy=[(-2, -1.9, '#000000')]); P.buty(*(('#3a2a24', '#241c18', '#241c18') if ko else ('#2b2724', '#1c1a18', '#1c1a18'))) if ko else None
    for o in bpy.data.objects:
        pass
    def kol(o, k):
        for i, m in enumerate(o.data.materials): o.data.materials[i] = m_ubr(k, fald=.5)
    for q in P.ub:
        n = q['o'].name.split('.')[0]
        if n in ('sweter', 'bluza'): kol(q['o'], pl)
        elif n in ('spodnie',): kol(q['o'], sp)
    for o in P.g.children_recursive:
        if o.name.split('.')[0] == 'spodnica': kol(o, sp)
    g = P.gl.g
    if rodz == 'czapka': kula('cz', 1, m_tkanina('#b5452f', 300., .8), g, (0, .10, .42), (1.06, 1.12, .78), 24); kula('pom', .22, m_zwykly('#f0e6d6', 1., mech=1.), g, (0, .15, 1.30), seg=12)
    elif rodz == 'chustka': kula('ch', 1, m_tkanina('#4f7a5a', 400., .3), g, (0, .20, .18), (1.16, 1.12, 1.12), 24)
    P.g.location = (x, y, 1.47); P.g.rotation_euler = (0, 0, rot); P.nogi((-.10, -.16, 0), (.10, .20, .02), 1.47); P.glowa(yaw=.1, pitch=.05); P.reka('p', (-.32, .14, -.50), 'luz', (0, -.2, -1), (-1, 0, 0), (-.4, .9, 0)); P.reka('l', (.32, -.12, -.50), 'luz', (0, -.2, -1), (1, 0, 0), (.4, .9, 0))
    if torba: t = pusty('tb', P.g, (.34, -.12, -.82)); pudlo('torb', .12, .32, .30, m_tkanina(torba, 300., .5), (0, 0, 0), faz=.03, rodzic=t); rura('uc', krzywa([(0, -.10, .14), (0, 0, .25), (0, .10, .14)], 12), .008, m_tkanina(torba, 300., .5), 6, rodzic=t)
    return P.g
