"""three look-test frames"""
from lib.stage import *; from lib.moves import *
def p1(s):
    s.reset(); s.use('square', 'otto', 'u_otto', 'puddle', rain=1); s.p['puddle'].at((0, -2.1, .012), k=1.3); o = s.c['otto']; o.p['pos'] = (0, -2, 0); t = .28; g = wrestle(o, s.u['otto'], t); o.p['f'] = strain(g, t); s.u['otto'].shape(.03); s.shot((.25, -5.4, 1.35), (.02, -2, 1.42), 30); s.finish(t)
def p2(s):
    s.reset(); s.use('park', 'nia', 'crank', 'u_crank', rain=1); n, c = s.c['nia'], s.c['crank']; n.p.update(pos=(-40.62, -1.2, 0), yaw=.35, head=(-.15, .25, 0), f=dict(HAPPY, mo=.7, look=(.3, .5))); c.p.update(pos=(-39.45, -1.1, 0), yaw=-.3, head=(0, -.15, .05), f=dict(SHOCK, look=(-.5, .2), mo=.5)); u = s.u['crank']; u.shape(1); shared(n, c, u, (-40.08, -1.5, 1.03), .5, .06, .30); s.shelter('crank'); s.burst[0].tick(.22, (-40.08, -1.5, 2.1), 1.2); s.shot((-40.0, -6.5, 1.0), (-40.04, -1.3, 1.62), 30); s.finish(.5)
def p3(s):
    s.reset(); s.use('home', 'nia', 'otto', 'biscotti', 'u_nia'); n = s.c['nia']; n.p.update(pos=(39.85, -.4, 0), f=dict(HAPPY, mo=.8, look=(.2, .6)), head=(-.1, 0, .06), roll=.05); u = s.u['nia']; put_umb(u, local(n, (.36, -.20, 1.08), 0, .30)); n.p['hl'] = u.grip(.14); n.p['hr'] = (-.42, -.2, .44); u.shape(0); b = s.c['biscotti']; b.p.update(pos=(40.75, -.7, 0), yaw=-.5, f=dict(look=(-.5, .7)), head=(-.2, 0, 0)); o = s.c['otto']; o.p.update(pos=(41.3, 1.1, 0), yaw=-.25, f=dict(SMUG, look=(-.5, -.2))); s.shot((40.3, -5.3, 1.05), (40.38, 0, 1.15), 32); s.finish(.8)
ALL = [p1, p2, p3]
