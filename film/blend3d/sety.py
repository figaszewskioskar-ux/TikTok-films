"""Osiedle z lat 90. i mieszkanie Haliny. Elewacja w płaszczyźnie y=0 (na zewnątrz = -Y), ziemia z=0."""
from obsada import *
PIETRO, PARTER = 2.8, .9
OKH = dict(x=-3.0, z=PARTER + PIETRO + .95, w=1.9, h=1.42)   # okno Haliny (1. piętro)
OKM = dict(x=3.0, z=PARTER + 3 * PIETRO + .95, w=1.5, h=1.42)  # okno Mamy (3. piętro)
@raz
def m_tynk(kol='#b9b2a2', brud=1.):
    m = M('tynk'); c = m.w('NewGeometry'); mp = m.w('Mapping'); mp.inputs['Scale'].default_value = (5, 5, .35); m.t.links.new(c.outputs['Position'], mp.inputs[0]); z = m.w('TexNoise'); z.inputs['Scale'].default_value = 1.; z.inputs['Detail'].default_value = 5; m.t.links.new(mp.outputs[0], z.inputs[0]); z2 = m.w('TexNoise'); z2.inputs['Scale'].default_value = .5; z2.inputs['Detail'].default_value = 6; m.t.links.new(c.outputs['Position'], z2.inputs[0])
    k = m.mix(m.rampa(z, (.42, (0, 0, 0, 1)), (.72, (.8 * brud, .8 * brud, .8 * brud, 1))), kol, tuple(x * .42 for x in hexk(kol)[:3]) + (1,)); k = m.mix(m.rampa(z2, (.4, (0, 0, 0, 1)), (.75, (.45, .45, .45, 1))), k, '#8a7b66'); n = m.w('TexNoise'); n.inputs['Scale'].default_value = 90; n.inputs['Detail'].default_value = 3; m.t.links.new(c.outputs['Position'], n.inputs[0]); m.pb(kol=k, szor=.92, norm=m.bump(n, .5, .006)); return m.m
@raz
def m_ziemia(kind='trawa'):
    m = M('z' + kind); c = m.w('NewGeometry'); f = lambda s, d=5: (lambda n: (setattr(n.inputs['Scale'], 'default_value', s), setattr(n.inputs['Detail'], 'default_value', d), m.t.links.new(c.outputs['Position'], n.inputs[0]), n)[-1])(m.w('TexNoise'))
    a, b, d_ = dict(trawa=('#3f5a2c', '#6d6b3a', .9), chodnik=('#8f8a80', '#6b665e', .85), asfalt=('#4b4a4c', '#37363a', .8))[kind]; n = f(1.2); g = f(60 if kind != 'trawa' else 25); m.pb(kol=m.mix(m.rampa(n, (.35, (0, 0, 0, 1)), (.7, (1, 1, 1, 1))), a, b), szor=d_, norm=m.bump(g, .7 if kind == 'trawa' else .4, .01)); return m.m
def lakier(k='#f0ebde', s=.35): return m_zwykly(k, s, lak=.2, szumk=.05, bump=.06, sk=25)
def plaszcz(n, P, mat, uv=((0, 0), (1, 0), (1, 1), (0, 1)), rodzic=None): return siatka(n, P, [(0, 1, 2, 3)], mat, gladka=False, uv=np.array(uv, float), rodzic=rodzic)
def zaslona(n, x0, x1, z0, z1, y, mat, fald=9, gl=.03, nx=120, nz=14, uvw=1.5, ruch=0., marsz=1.):
    u, w = np.meshgrid(np.linspace(0, 1, nx), np.linspace(0, 1, nz), indexing='ij'); X = x0 + (x1 - x0) * u; Z = z1 + (z0 - z1) * w; Y = y + gl * np.sin(u * fald * 2 * pi + .6 * np.sin(w * 2)) * (.5 + .5 * w) + ruch * w ** 2 * np.sin(u * 5); return siatka(n, np.stack([X, Y, Z], -1).reshape(-1, 3), siec(nx, nz), mat, uv=np.stack([u * uvw * marsz, 1 - w], -1).reshape(-1, 2))
def rama_okna(x, z, w, h, y=.10, kol='#e9e4d6', otwarte=False, g=.055):
    m = lakier(kol); 
    for a in ((x, z + h / 2 - g / 2, w, g), (x, z - h / 2 + g / 2, w, g)): pudlo('ram', a[2], .07, a[3], m, (a[0], y, a[1]), faz=.008)
    for q in (-1, 1): pudlo('ram', g, .07, h, m, (x + q * (w / 2 - g / 2), y, z), faz=.008)
    if not otwarte:
        pudlo('ram', g * 1.4, .075, h, m, (x, y, z), faz=.008); pudlo('ram', w, .06, .035, m, (x, y, z + h * .22), faz=.006); plaszcz('szyba', [(x - w / 2, y, z - h / 2), (x + w / 2, y, z - h / 2), (x + w / 2, y, z + h / 2), (x - w / 2, y, z + h / 2)], m_szyba('#eef4f2', .5))
    else:  # skrzydła otwarte do środka
        for q in (-1, 1):
            r = pusty('skrz', None, (x + q * (w / 2 - g), y + .03, z)); r.rotation_euler = (0, 0, q * -1.75 if q > 0 else 1.75); sw, sh = w / 2 - g, h - 2 * g
            for a, b, c, d in ((sw / 2, sh / 2 - .025, sw, .05), (sw / 2, -sh / 2 + .025, sw, .05), (.025, 0, .05, sh), (sw - .025, 0, .05, sh)): pudlo('skr', c, .045, d, m, (-q * a, 0, b), faz=.006, rodzic=r)
            plaszcz('szyba', [(0, 0, -sh / 2), (-q * sw, 0, -sh / 2), (-q * sw, 0, sh / 2), (0, 0, sh / 2)], m_szyba('#eef4f2', .5), rodzic=r); kula('klam', .016, m_zwykly('#c9b178', .3, met=.9), r, (-q * (sw - .025), -.04, 0), seg=12)
def mur_z_oknem(cx, z0, sw, sh, ox, oz, ow, oh, mat, gl=.30, y=.15, faz=.018, szp=.0):
    x0, x1, zz0, zz1 = cx - sw / 2 + szp / 2, cx + sw / 2 - szp / 2, z0 + szp / 2, z0 + sh - szp / 2; L, R, B, Tt = ox - ow / 2, ox + ow / 2, oz - oh / 2, oz + oh / 2
    v = []; F = []
    def blok(a, b, c, d): 
        if b - a > .01 and d - c > .01: pudlo('mur', b - a, gl, d - c, mat, ((a + b) / 2, y, (c + d) / 2), faz=0)
    blok(x0, L, zz0, zz1); blok(R, x1, zz0, zz1); blok(L, R, zz0, B); blok(L, R, Tt, zz1)
def blok(kolumny=range(-4, 5), pietra=5, pomin=(), swiatla=True):
    """fasada z wielkiej płyty: kolumny co 3 m, okno w każdej płycie"""
    t1, t2 = m_tynk('#cfcab9'), m_tynk('#9fb0a8'); sp = pudlo('spoiny', len(list(kolumny)) * 3 + .2, .1, pietra * PIETRO + PARTER, m_zwykly('#5a554c', .95), ((min(kolumny) + max(kolumny)) * 1.5, .28, (pietra * PIETRO + PARTER) / 2), faz=0) if 0 else None
    pudlo('cokol', len(list(kolumny)) * 3, .34, PARTER, m_tynk('#7f776a'), ((min(kolumny) + max(kolumny)) * 1.5, .14, PARTER / 2), faz=.01); KOL = ['#ffcf7a', '#ffb95a', '#ffd890', '#7fb0ff', None, '#ffc468', None, '#ffe0a8']; par = m_zwykly('#d9d3c4', .5)
    for c in kolumny:
        for p in range(pietra):
            x = c * 3.; z0 = PARTER + p * PIETRO; b = c in (-2, 4); ow, oh, ox, oz = 1.5, 1.42, x, z0 + .95 + .71
            if c == 0: ow, oh, oz = 1.0, .9, z0 + 1.5
            if (c, p) == (-1, 1): ow = OKH['w']
            if c == 0 and p == 0: continue
            mt = t2 if c == 0 or p == 0 else t1; mur_z_oknem(x, z0, 3, PIETRO, ox, oz, ow, oh, mt)
            if (c, p) in pomin: continue
            i = (c + 9) * 7 + p * 3; k = KOL[int(hsh(i) * 8)]; rama_okna(ox, oz, ow, oh); pudlo('parapet', ow + .12, .16, .03, par, (ox, -.05, oz - oh / 2 - .005), faz=.006); y = .62
            plaszcz('wn', [(ox - ow, y, oz - oh * .7), (ox + ow, y, oz - oh * .7), (ox + ow, y, oz + oh * .7), (ox - ow, y, oz + oh * .7)], m_swieci(k, 1.5 + hsh(i + 5)) if k and swiatla else m_zwykly('#1c1f28', .8))
            if c != 0: zaslona('fir', ox - ow / 2 - .05, ox + ow / 2 + .05, oz - oh / 2, oz + oh / 2, .26, m_obraz('firanka.png', .9, (1, 1), alfa=True), 8, .02); kz = m_tkanina(['#b5523a', '#4f7a6a', '#c98f3a', '#7a5a88'][int(hsh(i + 2) * 4)], 500.); [zaslona('zas', ox + q * ow / 2, ox + q * (ow / 2 - .28 - .15 * hsh(i + q)), oz - oh / 2, oz + oh / 2, .33, kz, 4, .025, 40) for q in (-1, 1)]
            if hsh(i + 9) > .45 and c != 0: donica(ox + (hsh(i) - .5) * .9, -.03, oz - oh / 2 + .01, int(i), .75)
            if b and p > 0: balkon(x, z0, i)
    fg = m_zwykly('#3f3a34', .95)
    for c in list(kolumny) + [max(kolumny) + 1]: pudlo('fuga', .022, .012, pietra * PIETRO, fg, (c * 3 - 1.5, -.004, PARTER + pietra * PIETRO / 2), faz=0)
    for p in range(pietra): pudlo('fugah', len(list(kolumny)) * 3, .012, .022, fg, ((min(kolumny) + max(kolumny)) * 1.5, -.0035, PARTER + p * PIETRO), faz=0)
    if pietra >= 4: [antena(c * 3 + (hsh(c + 40) - .5) * 1.6, .6, PARTER + pietra * PIETRO + .1, c + 20) for c in kolumny]
    pudlo('dach', len(list(kolumny)) * 3 + .4, .7, .22, m_tynk('#6f695f'), ((min(kolumny) + max(kolumny)) * 1.5, .1, PARTER + pietra * PIETRO + .1), faz=.02)
def donica(x, y, z, s=0, sk=1., doniczka=True):
    """pelargonia: karbowane liście i kwiatostany z pięciopłatkowych kwiatków"""
    g = pusty('don', None, (x, y, z)); g.scale = (sk,) * 3; rs = np.random.RandomState(s)
    if doniczka: toczone('d', [(0, 0), (.055, 0), (.075, .12), (.085, .12), (.085, .15), (.07, .15), (.068, .12), (0, .12)], m_zwykly('#a9552f', .8, bump=.1), 28, rodzic=g)
    B = [[], []]; FF = [[], []]
    def platek(k, c, n, r, zab, wkl):
        n = nrm(n); u = nrm(np.cross(n, V(.3, 1, .2) + rs.randn(3) * .1)); w = np.cross(n, u); t = np.arange(20) * 2 * pi / 20; q = len(B[k]); rr = r * (1 + zab * np.cos(t * 7)) * (1 - .35 * np.exp(-((t - pi) / .35) ** 2)); fal = wkl * r * (.5 + .35 * np.cos(t * 7)); B[k] += [c - n * wkl * r * .3] + list(c + (np.cos(t) * rr * .55)[:, None] * u + (np.sin(t) * rr * .55)[:, None] * w) + list(c + (np.cos(t) * rr)[:, None] * u + (np.sin(t) * rr)[:, None] * w + fal[:, None] * n); FF[k] += [(q, q + 1 + i, q + 1 + (i + 1) % 20) for i in range(20)] + [(q + 1 + i, q + 21 + i, q + 21 + (i + 1) % 20, q + 1 + (i + 1) % 20) for i in range(20)]
    for i in range(80): a = rs.rand() * 6.28; r = .135 * rs.rand() ** .5; c = V(math.cos(a) * r, math.sin(a) * r, .15 + .16 * rs.rand() * (1 - r * 3) - (.05 * rs.rand() if r > .1 else 0)); platek(i % 2, c, V(math.cos(a) * .7, math.sin(a) * .7, 1) + rs.randn(3) * .3, .026 + .016 * rs.rand(), .07, .35)
    for k, kol in ((0, '#3f7a35'), (1, '#5c9445')): siatka('l', B[k], FF[k], m_zwykly(kol, .5, szumk=.25, sk=60), rodzic=g)
    K = [[], []]; kf = m_zwykly(['#d8283c', '#ec6f92', '#f1ebe0', '#e2562a'][s % 4], .5, szumk=.1)
    for i in range(7):
        a = rs.rand() * 6.28; r = .105 * rs.rand() ** .5; c = V(math.cos(a) * r, math.sin(a) * r, .30 + .06 * rs.rand()); rura('lod', krzywa([(c[0] * .4, c[1] * .4, .12), (c[0] * .75, c[1] * .75, .22), tuple(c)], 8), .0024, m_zwykly('#5a8a45', .55), 6, rodzic=g)
        for j in range(17):
            n = nrm(rs.randn(3) + V(0, 0, .7)); p = c + n * .022; u = nrm(np.cross(n, V(.2, 1, .3))); w = np.cross(n, u)
            for f in range(5): t = f * 1.2566 + j; d = u * math.cos(t) + w * math.sin(t); e = np.cross(n, d); q = len(K[0]); K[0] += [p, p + d * .008 + e * .0055 + n * .002, p + d * .0150 + e * .0035 + n * .001, p + d * .0150 - e * .0035 + n * .001, p + d * .008 - e * .0055 + n * .002]; K[1].append((q, q + 1, q + 2, q + 3, q + 4))
    siatka('kw', K[0], K[1], kf, rodzic=g, gladka=False); return g
def balkon(x, z0, i):
    b = m_tynk('#9d9585'); pudlo('plyta', 2.7, 1.0, .14, b, (x, -.5, z0 + .02), faz=.015); k = ['#b0603f', '#4f7f8a', '#c9a24a', '#7f9a5a'][i % 4]; m = m_zwykly(k, .5, szumk=.18, bump=.08); r = m_zwykly('#6a6660', .5, met=.4)
    n = 90; u = np.linspace(-1.33, 1.33, n); X = np.repeat(x + u, 2); Y = np.repeat(-.97 + .014 * np.sin(u * 60), 2); Z = np.tile([z0 + .16, z0 + .98], n); siatka('blacha', np.stack([X, Y, Z], -1), siec(n, 2), m)
    for q in (-1, 1): v = np.linspace(-.97, 0, 30); siatka('bl', np.stack([np.repeat(x + q * 1.33 + .014 * np.sin(v * 60), 2), np.repeat(v, 2), np.tile([z0 + .16, z0 + .98], 30)], -1), siec(30, 2), m)
    rura('por', [(x - 1.35, 0, z0 + 1.02), (x - 1.35, -.98, z0 + 1.02), (x - 1.34, -.99, z0 + 1.02), (x + 1.34, -.99, z0 + 1.02), (x + 1.35, -.98, z0 + 1.02), (x + 1.35, 0, z0 + 1.02)], .022, r, 10)
    if i % 3 != 1: pranie(x - 1.2, x + 1.2, -.75, z0 + 1.95, i)
def pranie(x0, x1, y, z, s=0):
    for d in (0, .22): rura('sz', [(x0, y + d, z), ((x0 + x1) / 2, y + d, z - .03), (x1, y + d, z)], .003, m_zwykly('#d8d4c8', .7), 6)
    x = x0 + .08; j = 0
    while x < x1 - .3:
        w = .26 + .28 * hsh(s * 5 + j); h = .45 + .45 * hsh(s * 3 + j + 9); k = ['#efe9da', '#7fa3c4', '#d86a5a', '#f0d27a', '#9fc49a', '#efe9da', '#c79fc0'][int(hsh(s + j * 3.3) * 7)]; nx, nz = 16, 12; u, v = np.meshgrid(np.linspace(0, 1, nx), np.linspace(0, 1, nz), indexing='ij'); koszula = j % 3 == 1; X = x + w * u; 
        if koszula: X = X + (u - .5) * -.0
        P = np.stack([X, y + .025 * np.sin(u * 9 + s + v * 2) * (.3 + v), z - .01 - h * v], -1).reshape(-1, 3); o = siatka('pr', P, siec(nx, nz), m_tkanina(k, 600.), uv=np.stack([u, v], -1).reshape(-1, 2)); o.modifiers.new('g', 'SOLIDIFY').thickness = .006
        for q in (.1, .9): pudlo('kl', .012, .014, .05, m_zwykly(['#d8433c', '#3f7fb0', '#e8c23a'][j % 3], .4), (x + w * q, y, z + .005), faz=.003)
        x += w + .05; j += 1
def wejscie(x=0):
    b = m_tynk('#8f8778'); d = lakier('#6b3f2a', .4); 
    for q in (-1, 1): pudlo('sc', .62, .30, 3.7, b, (x + q * 1.19, .15, 1.85), faz=.01)
    pudlo('nad', 1.8, .30, 1.2, b, (x, .15, 3.1)); pudlo('daszek', 2.7, 1.35, .14, m_tynk('#9d9585'), (x, -.60, 2.72), faz=.02); [rura('slup', [(x + q * 1.2, -1.15, 0), (x + q * 1.2, -1.15, 2.66)], .035, m_zwykly('#5b6f7c', .5, bump=.1), 14) for q in (-1, 1)]
    for i in range(3): pudlo('st', 2.2 + .0, .95 - i * .30, .15, m_tynk('#8a8478'), (x, -.02 - (.95 - i * .30) / 2 + .0, .075 + i * .15), faz=.012)
    z = .45
    for q in (-1, 1):  # dwuskrzydłowe drzwi z szybami
        X = x + q * .43; [pudlo('dr', a, .05, c, d, (X + dx, .06, z + dz), faz=.006) for a, c, dx, dz in ((.10, 2.05, -.37, 1.03), (.10, 2.05, .37, 1.03), (.84, .14, 0, 1.98), (.84, .55, 0, .28), (.84, .08, 0, 1.12))]; plaszcz('sz', [(X - .33, .06, z + .5), (X + .33, .06, z + .5), (X + .33, .06, z + 1.95), (X - .33, .06, z + 1.95)], m_szyba('#d8e4d8', .5)); rura('klm', [(X - q * .34, .02, z + 1.0), (X - q * .34, -.05, z + 1.0), (X - q * .22, -.05, z + 1.0)], .010, m_zwykly('#c9b178', .3, met=.9), 10)
    plaszcz('kl', [(x - 1, 1.6, 0), (x + 1, 1.6, 0), (x + 1, 1.6, 3), (x - 1, 1.6, 3)], m_swieci('#ffd48a', .9)); toczone('lampa', [(0, 0), (.11, 0), (.11, -.02), (.10, -.06), (.05, -.09), (0, -.095)], m_swieci('#ffe0a0', 9), 24, (x, -.45, 2.64)); lampa('POINT', (x, -.55, 2.48), 38, '#ffc878', .10)
    pudlo('dom', .22, .035, .33, m_zwykly('#6d7379', .4, met=.6), (x + 1.17, -.02, 1.62), faz=.006); plaszcz('domf', [(x + 1.07, -.039, 1.465), (x + 1.27, -.039, 1.465), (x + 1.27, -.039, 1.775), (x + 1.07, -.039, 1.775)], m_obraz('domofon.png', .35)); pudlo('nr', .30, .02, .30, m_obraz('numer.png', .3, lak=.5), (x - 1.17, -.02, 2.05), faz=0); plaszcz('og', [(x - 1.32, -.015, 1.3), (x - 1.02, -.012, 1.3), (x - 1.02, -.012, 1.72), (x - 1.32, -.015, 1.72)], m_obraz('ogloszenie.png', .8))
def drzewo(x, y, h=6.5, s=1, gest=5200):
    rs = np.random.RandomState(s); kora = m_zwykly('#5b4a3a', .95, szumk=.35, bump=.8, sk=14); rura('pien', krzywa([(x, y, -.1), (x + .1, y, h * .25), (x - .05, y + .08, h * .5), (x + .1, y, h * .75)], 14), np.linspace(.17, .05, 14), kora, 14); C = []
    for i in range(16): a = rs.rand() * 6.28; r = h * .24 * rs.rand() ** .5; c = V(x + math.cos(a) * r, y + math.sin(a) * r, h * (.52 + .42 * rs.rand())); C.append((c, h * (.11 + .07 * rs.rand()))); rura('gal', krzywa([(x, y, h * (.32 + .2 * rs.rand())), (x * .5 + c[0] * .5, y * .5 + c[1] * .5, c[2] - .5), tuple(c)], 8), np.linspace(.045, .012, 8), kora, 8)
    N = gest; idx = rs.randint(0, 16, N); d = nrm(rs.randn(N, 3)); R = np.array([C[i][1] for i in idx]) * (.65 + .4 * rs.rand(N)); c = np.array([C[i][0] for i in idx]) + d * R[:, None]; n = nrm(d + rs.randn(N, 3) * .6 + V(0, 0, .4)); u = nrm(np.cross(n, rs.randn(N, 3))); w = np.cross(n, u); l = (.05 + .035 * rs.rand(N))[:, None] * (h / 6.5) ** .5 * 1.25; P = np.stack([c - u * l, c + w * l * .62, c + u * l, c - w * l * .62], 1).reshape(-1, 3); g = rs.rand(N); a, b = np.array(hexk('#48702e')[:3]), np.array(hexk('#8a9a3c')[:3]); K = np.repeat(a + (b - a) * g[:, None] ** 2, 4, 0); m = M('lisc'); v = m.w('VertexColor'); v.layer_name = 'kol'; tl = m.w('BsdfTranslucent'); m.t.links.new(v.outputs[0], tl.inputs[0]); q = m.pb(kol=v.outputs[0], szor=.55); x_ = m.w('MixShader'); x_.inputs[0].default_value = .35; m.t.links.new(q.outputs[0], x_.inputs[1]); m.t.links.new(tl.outputs[0], x_.inputs[2]); m.t.links.new(x_.outputs[0], m.o.inputs[0]); siatka('liscie', P, np.arange(N * 4).reshape(-1, 4), m.m, kol=K, gladka=False)
def krzak(x, y, r=.6, s=1):
    rs = np.random.RandomState(s); N = 1800; d = nrm(rs.randn(N, 3)); d[:, 2] = np.abs(d[:, 2]); c = V(x, y, 0) + d * r * (.7 + .4 * rs.rand(N, 1)) * V(1.2, 1, .95); n = nrm(d + rs.randn(N, 3) * .5); u = nrm(np.cross(n, rs.randn(N, 3))); w = np.cross(n, u); l = .04; siatka('krz', np.stack([c - u * l, c + w * l * .6, c + u * l, c - w * l * .6], 1).reshape(-1, 3), np.arange(N * 4).reshape(-1, 4), m_zwykly('#3f6a34', .7, szumk=.4, sk=6), gladka=False); kula('sr', r * .72, m_zwykly('#1f2f1a', 1.), None, (x, y, 0), seg=16)
def auto(x, y, rot=0, kol='#c8b98a', s=1.):
    """małe auto z epoki, bez znaków: nadwozie z przekrojów"""
    g = pusty('auto', None, (x, y, 0)); g.rotation_euler = (0, 0, rot); la = m_zwykly(kol, .22, lak=1., szumk=.05, sk=6); cz = m_zwykly('#1d1d20', .6); ch = m_zwykly('#cfcfd2', .2, met=1.); L = [(-1.52, .30, .52, .50), (-1.50, .27, .68, .60), (-1.38, .25, .76, .66), (-.85, .24, .83, .69), (-.62, .24, .86, .70), (.55, .24, .88, .70), (1.10, .24, .86, .69), (1.42, .26, .78, .66), (1.52, .30, .60, .58)]; w = np.linspace(0, 2 * pi, 41)[:-1]; e = .42; f = lambda X, a, b, h: np.stack([np.full(40, X), np.sign(np.cos(w)) * np.abs(np.cos(w)) ** e * h, (a + b) / 2 + np.sign(np.sin(w)) * np.abs(np.sin(w)) ** e * (b - a) / 2], -1); La = krzywa(np.array(L), 40); siatka('nadw', np.array([f(*q) for q in La]).reshape(-1, 3), siec(40, 40, zv=True) + [tuple(range(40)), tuple(range(39 * 40, 1600))[::-1]], la, rodzic=g)
    D = [(-.72, .84, .86, .62), (-.30, .80, 1.30, .56), (-.05, .80, 1.35, .55), (.60, .80, 1.34, .55), (.85, .80, 1.28, .56), (1.12, .82, .86, .62)]; Da = krzywa(np.array(D), 26); siatka('dach', np.array([f(*q) for q in Da]).reshape(-1, 3), siec(26, 40, zv=True), la, rodzic=g); sz = m_zwykly('#141a22', .04, lak=1.)
    for z in (-1, 1): 
        for P in (((-.44, 1.20), (-.60, .93), (.22, .93), (.22, 1.24), (-.28, 1.24)), ((.28, 1.24), (.28, .93), (.94, .93), (.82, 1.20), (.76, 1.24))): siatka('szb', [(px, z * (.605 - (pz - .93) * .16), pz) for px, pz in P], [tuple(range(len(P)))], sz, gladka=False, rodzic=g)
        for px in (-.98, .98): t = toczone('kolo', [(0, -.07), (.17, -.07), (.25, -.06), (.27, -.03), (.27, .03), (.25, .06), (.17, .07), (.16, .05), (0, .05)], cz, 32, (px, z * .62, .27), g, (pi / 2, 0, 0)); toczone('fel', [(0, .02), (.06, .02), (.08, 0), (.16, 0)], ch, 24, (px, z * .70, .27), g, (-z * pi / 2, 0, 0)); toczone('nadk', [(.29, -.02), (.33, -.02), (.33, .02), (.29, .02)], cz, 32, (px, z * .685, .27), g, (pi / 2, 0, 0))
        kula('lam', 1, m_zwykly('#f4f0e0', .08, lak=1.), g, (-1.49, z * .42, .60), (.05, .11, .11), 20); pudlo('tyl', .03, .20, .12, m_zwykly('#b3261e', .15, lak=1.), (1.50, z * .42, .62), rodzic=g); rura('kl', [(-.02, z * .705, .78), (.12, z * .72, .78)], .012, ch, 8, rodzic=g)
    for X in (-1.55, 1.55): rura('zd', krzywa([(X * .96, -.66, .40), (X * 1.01, -.5, .40), (X * 1.01, .5, .40), (X * .96, .66, .40)], 14), .045, ch, 12, rodzic=g)
    siatka('przsz', [(-.66, -.50, .90), (-.66, .50, .90), (-.33, .44, 1.27), (-.33, -.44, 1.27)], [(0, 1, 2, 3)], sz, rodzic=g); siatka('tsz', [(1.06, -.50, .92), (1.06, .50, .92), (.88, .44, 1.25), (.88, -.44, 1.25)], [(0, 1, 2, 3)], sz, rodzic=g); g.scale = (s,) * 3; return g
def trzepak(x, y, rot=0):
    g = pusty('trz', None, (x, y, 0)); g.rotation_euler = (0, 0, rot); m = m_zwykly('#6f8a7a', .5, szumk=.35, bump=.2, met=.2, sk=12); rura('t', krzywa([(-1, 0, 0), (-1, 0, 1.0), (-1, 0, 1.75), (-.94, 0, 1.85), (0, 0, 1.86), (.94, 0, 1.85), (1, 0, 1.75), (1, 0, 1.0), (1, 0, 0)], 60), .028, m, 14, rodzic=g, gora=(0, 1, 0)); rura('t2', [(-1, 0, 1.15), (1, 0, 1.15)], .025, m, 12, rodzic=g); u, v = np.meshgrid(np.linspace(0, 1, 30), np.linspace(-1, 1, 41), indexing='ij'); X = -.6 + 1.2 * u; Z = 1.90 - np.maximum(0, np.abs(v) - .03) * 1.1 + .0; Y = np.sign(v) * .045 * np.minimum(1, np.abs(v) * 14) + .01 * np.sin(u * 8); o = siatka('dyw', np.stack([X, Y, Z], -1).reshape(-1, 3), siec(30, 41), m_obraz('dywan.png', .95), uv=np.stack([(v + 1) / 2, u], -1).reshape(-1, 2), rodzic=g); o.modifiers.new('g', 'SOLIDIFY').thickness = .015; return g
def lawka(x, y, rot=0):
    g = pusty('law', None, (x, y, 0)); g.rotation_euler = (0, 0, rot); m = m_zwykly('#7a4a2c', .6, szumk=.25, bump=.25, sk=8); b = m_tynk('#8d877b'); [pudlo('l', 1.7, .10, .035, m, (0, -.16 + i * .13, .46), faz=.008, rodzic=g) for i in range(4)]; [pudlo('o', 1.7, .03, .10, m, (0, .29 + i * .02, .62 + i * .15), (-.15, 0, 0), .008, g) for i in range(2)]; [pudlo('n', .12, .46, .44, b, (q * .6, .03, .22), faz=.02, rodzic=g) for q in (-1, 1)]; [pudlo('n2', .05, .04, .45, m_zwykly('#4a4a4a', .5, met=.5), (q * .6, .30, .66), (-.15, 0, 0), .005, g) for q in (-1, 1)]; return g
def latarnia(x, y, h=4.4, moc=160, rot=0):
    g = pusty('lat', None, (x, y, 0)); g.rotation_euler = (0, 0, rot); rura('sl', krzywa([(0, 0, 0), (0, 0, h * .6), (0, 0, h * .93), (0, -.15, h), (0, -.6, h + .06)], 24), np.linspace(.07, .035, 24), m_tynk('#8f8a80'), 14, rodzic=g, gora=(1, 0, 0)); toczone('kl', [(0, .06), (.10, .05), (.16, .0), (.17, -.02), (.14, -.02)], m_zwykly('#5b6268', .5, met=.4), 24, (0, -.72, h + .06), g); kula('zar', .12, m_swieci('#ffc370', 16), g, (0, -.72, h + .02), (1, 1, .55), 20); lampa('SPOT', (0, -.72, h - .08), moc * 3, '#ffb860', .10, None, kat=2.3, miek=.9, rodzic=g); return g
def smietnik(x, y, rot=0):
    g = pusty('sm', None, (x, y, 0)); g.rotation_euler = (0, 0, rot); m = m_zwykly('#4f6b4a', .55, szumk=.3, bump=.25, met=.3, sk=7); 
    for i in range(2):
        X = i * 1.15; P = [(-.45, -.34, .12), (.45, -.34, .12), (.45, .34, .12), (-.45, .34, .12), (-.52, -.42, 1.05), (.52, -.42, 1.05), (.52, .42, 1.05), (-.52, .42, 1.05)]; o = siatka('k', [(a + X, b, c) for a, b, c in P], [(0, 3, 2, 1), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)], m, gladka=False, rodzic=g); o.modifiers.new('b', 'BEVEL').width = .02; rura('rn', [(X - .53, -.43, 1.05), (X + .53, -.43, 1.05), (X + .53, .43, 1.05), (X - .53, .43, 1.05), (X - .53, -.43, 1.05)], .025, m, 10, rodzic=g); kula('klapa', 1, m, g, (X, 0, 1.06), (.52, .42, .16), 24); [kula('ko', .07, m_zwykly('#222222', .7), g, (X + a * .36, b * .26, .07), seg=14) for a in (-1, 1) for b in (-1, 1)]
    kula('worek', 1, m_zwykly('#20232b', .25, lak=.4, bump=.5, sk=9), g, (-.95, -.05, .24), (.30, .27, .27), 24); return g
def kiosk(x, y, rot=0):
    g = pusty('kio', None, (x, y, 0)); g.rotation_euler = (0, 0, rot); m = m_zwykly('#d8cba0', .5, szumk=.12, bump=.1); n = m_zwykly('#1f5f9a', .45, szumk=.1); pudlo('b', 2.4, 1.8, .95, m, (0, 0, .5), faz=.03, rodzic=g); pudlo('d', 2.7, 2.1, .16, n, (0, 0, 2.55), faz=.04, rodzic=g); [pudlo('s', .08, .08, 1.5, n, (a * 1.15, b * .85, 1.7), faz=.01, rodzic=g) for a in (-1, 1) for b in (-1, 1)]
    plaszcz('g', [(-1.1, -.84, 1.0), (1.1, -.84, 1.0), (1.1, -.84, 2.3), (-1.1, -.84, 2.3)], m_obraz('gazety.png', .6, ems=.55), rodzic=g); plaszcz('sz', [(-1.13, -.90, .97), (1.13, -.90, .97), (1.13, -.90, 2.45), (-1.13, -.90, 2.45)], m_szyba('#ffffff', .6), rodzic=g); plaszcz('szy', [(-1.2, -1.07, 2.44), (1.2, -1.07, 2.44), (1.2, -1.07, 2.86), (-1.2, -1.07, 2.86)], m_obraz('kiosk.png', .4, ems=.7), rodzic=g); pudlo('szt', 2.4, .05, .44, n, (0, -1.04, 2.65), faz=.01, rodzic=g); lampa('AREA', (0, -.95, 2.3), 14, '#ffe6b0', .8, (0, -1.4, 0), rodzic=g); return g
def trawa_kepy(x0, x1, y0, y1, n=14000, s=1, om=None):
    rs = np.random.RandomState(s); x, y = rs.uniform(x0, x1, n), rs.uniform(y0, y1, n); 
    if om is not None: k = ~om(x, y); x, y = x[k], y[k]
    n = len(x); h = .05 + .09 * rs.rand(n) * (.5 + np.sin(x * 1.7) * np.sin(y * 2.1) * .5 + .3); a = rs.rand(n) * 6.28; b = np.stack([x, y, np.zeros(n)], -1); d = np.stack([np.cos(a), np.sin(a), 0 * a], -1) * (h * .5)[:, None]; wlosy('trawa', np.stack([b, b + d * .3 + V(0, 0, 1) * h[:, None] * .6, b + d + V(0, 0, 1) * h[:, None]], 1), .004, m_wlos('#5f7a38', .7), zwez=.2)
def blok_daleki(y=-34, x0=-24, x1=24, h=15, kol='#8f8a94', s=3):
    """blok po drugiej stronie podwórka: płyta z teksturą okien"""
    from PIL import Image, ImageDraw; f = os.path.join(TX, f'daleki{s}.png')
    if not os.path.exists(f):
        im = Image.new('RGB', (2400, 760), '#9a948c'); d = ImageDraw.Draw(im)
        for i in range(24):
            d.line((i * 100, 0, i * 100, 760), fill='#6f6a64', width=4)
            for j in range(5): z = j * 150 + 10; d.line((0, z - 10, 2400, z - 10), fill='#6f6a64', width=4); r = hsh(i * 13 + j * 7 + s); k = '#ffd27a' if r < .3 else '#ffb95a' if r < .45 else '#8fb8ff' if r < .52 else '#252a38'; d.rectangle((i * 100 + 24, z + 30, i * 100 + 76, z + 95), fill=k, outline='#d8d2c4', width=4); d.line((i * 100 + 50, z + 30, i * 100 + 50, z + 95), fill='#d8d2c4', width=3)
        im.save(f)
    zd = -.01 if y > 0 else -5.2; h = h + zd; P = [(x0, y, zd), (x1, y, zd), (x1, y, h), (x0, y, h)] if y < 0 else [(x1, y, 0), (x0, y, 0), (x0, y, h), (x1, y, h)]; plaszcz('dal', [P[1], P[0], P[3], P[2]] if y < 0 else P, m_obraz(f'daleki{s}.png', .9, ems=.35)); pudlo('dald', x1 - x0, 10, h - .02, m_tynk('#8f8a80'), ((x0 + x1) / 2, y - 5.02, h / 2), faz=0)
def podworko(trawa=True, daleko=True):
    plaszcz('grunt', [(-60, -60, 0), (60, -60, 0), (60, 8, 0), (-60, 8, 0)], m_ziemia('trawa')); ch = m_ziemia('chodnik')
    for i in range(24): 
        for j in range(3): pudlo('pl', .97, .97, .05, ch, (-1 + j, -1.5 - i, .012 + .008 * hsh(i * 3 + j)), (0, 0, (hsh(i + j * 9) - .5) * .02), .01)
    for i in range(-14, 15): 
        if abs(i) > 1: [pudlo('pl', .97, .97, .05, ch, (i, -5.5 - j, .012 + .006 * hsh(i * 5 + j)), faz=.01) for j in range(2)]
    pudlo('jezdnia', 60, 5, .04, m_ziemia('asfalt'), (0, -13, .01), faz=0); [pudlo('kraw', 60, .14, .14, m_tynk('#a9a396'), (0, y, .05), faz=.02) for y in (-10.45, -15.55)]
    auto(4.2, -12.0, 0, '#d9b23a'); auto(-5.4, -12.1, pi, '#a83a32'); auto(9.2, -12.0, 0, '#7fa0a8'); trzepak(-5.4, -8.8, .25); lawka(2.9, -3.3, 0); latarnia(-2.3, -8.2, rot=0); latarnia(7.8, -8.2); smietnik(6.0, -8.6, .1); kiosk(3.6, -18.5, pi); drzewo(-9, -8.6, 7.5, 3); drzewo(-3.6, -17.5, 7, 5); drzewo(9.5, -17.5, 8, 7); drzewo(12, -7.5, 7, 9); [krzak(x, -.9, .55, i + 1) for i, x in enumerate((-6.6, -5.2, 3.2, 4.4, 5.8, 8.2))]
    szczegoly()
    if trawa: trawa_kepy(-9, 9, -10.3, -.5, 26000, 1, lambda x, y: (np.abs(x) < 1.55) | ((y < -4.95) & (y > -7.05)))
    if daleko: blok_daleki(-36)
def golab(x, y, z=0., rot=0., je=False, s=1.):
    g = pusty('golab', None, (x, y, z)); g.rotation_euler = (0, 0, rot); g.scale = (s,) * 3; b = m_zwykly('#7f8796', .7, szumk=.2, sk=40); c = m_zwykly('#4c5a5e', .3, lak=.4, szumk=.2); p = m_zwykly('#c8644a', .6); kula('tul', 1, b, g, (0, 0, .10), (.052, .095, .055), 20, (.15, 0, 0)); kula('ogon', 1, c, g, (0, .115, .10), (.028, .065, .010), 14, (.1, 0, 0)); [kula('skrz', 1, c, g, (q * .040, .02, .105), (.018, .085, .038), 16, (.12, 0, 0)) for q in (-1, 1)]; h = V(0, -.13, .045) if je else V(0, -.085, .185); rura('szy', krzywa([(0, -.055, .115), (0, -.085, .15 if not je else .10), h], 10), [.036, .035, .034, .033, .031, .029, .027, .026, .026, .025], c, 14, rodzic=g); kula('gl', .028, b, g, h, seg=16); kula('dz', .009, m_zwykly('#d8b45a', .5), g, h + V(0, -.030, -.004), (.6, 1.6, .5), 10); [kula('ok', .005, m_zwykly('#e8762a', .2, lak=1.), g, h + V(q * .023, -.012, .006), seg=8) for q in (-1, 1)]; [rura('no', [(q * .018, 0, .055), (q * .02, -.005, .005), (q * .02, -.035, .003)], .004, p, 6, rodzic=g) for q in (-1, 1)]; return g
def kot(x, y, z=0., rot=0., kol='#c9803c', s=1.):
    g = pusty('kot', None, (x, y, z)); g.rotation_euler = (0, 0, rot); g.scale = (s,) * 3; m = m_zwykly(kol, .9, szumk=.35, mech=.6, sk=14); w = m_zwykly('#f0e6d6', .9, mech=.6); rura('tul', krzywa([(0, .10, .06), (0, .08, .13), (0, .0, .22), (0, -.05, .29)], 20), np.interp(np.linspace(0, 1, 20), [0, .3, .7, 1], [.075, .095, .070, .045]), m, 24, rodzic=g, sub=1); kula('gl', 1, m, g, (0, -.075, .335), (.066, .058, .056), 24); kula('pys', 1, w, g, (0, -.125, .318), (.026, .016, .018), 14); kula('nos', .006, m_zwykly('#d87a7a', .5), g, (0, -.142, .325), seg=8); [toczone('ucho', [(.026, 0), (.016, .028), (0, .052)], m, 10, (q * .040, -.065, .375), g, (0, q * .25, 0)) for q in (-1, 1)]; [kula('ok', .011, m_zwykly('#a8d85a', .1, lak=1., ems=.6), g, (q * .026, -.124, .345), seg=12) for q in (-1, 1)]; [kula('zr', 1, m_zwykly('#101010', .2), g, (q * .027, -.134, .345), (.003, .003, .009), 8) for q in (-1, 1)]; [rura('lapa', [(q * .035, -.05, .22), (q * .034, -.075, .10), (q * .034, -.095, .02)], [.024, .020, .022], m, 12, rodzic=g) for q in (-1, 1)]; [kula('st', 1, w, g, (q * .034, -.110, .018), (.022, .032, .018), 12) for q in (-1, 1)]; rura('ogon', krzywa([(0, .14, .03), (.10, .16, .02), (.17, .06, .02), (.14, -.05, .025)], 24), np.linspace(.024, .014, 24), m, 12, rodzic=g); return g
def przechodzien(x, y, rot=0., pl='#5a4a7a', sp='#2f3440', wl='#3a2a20', rodz='czapka', torba=None, w=1.):
    """dalszy plan: człowiek w kroku, wys. ok. 1,7 m"""
    g = pusty('przech', None, (x, y, 0)); g.rotation_euler = (0, 0, rot); g.scale = (w,) * 3; m = m_tkanina(pl, 400., .4); n = m_tkanina(sp, 500., .3); sk = m_zwykly('#e2ab8c', .55); bu = m_zwykly('#241f1c', .5); toczone('pl', [(0, .70), (.20, .70), (.215, .74), (.19, 1.0), (.205, 1.25), (.19, 1.38), (.10, 1.45), (.06, 1.47)], m, 28, rodzic=g, sub=1).scale = (1, .72, 1); kula('gl', 1, sk, g, (0, -.01, 1.60), (.105, .115, .125), 24); kula('nos', .022, sk, g, (0, -.125, 1.59), seg=10); [kula('ok', .010, m_zwykly('#1a1614', .3), g, (q * .040, -.112, 1.625), seg=8) for q in (-1, 1)]
    if rodz == 'czapka': kula('cz', 1, m_tkanina('#b5452f', 300., .8), g, (0, 0, 1.655), (.118, .125, .10), 20); kula('pom', .035, m_zwykly('#f0e6d6', 1., mech=1.), g, (0, 0, 1.775), seg=12)
    elif rodz == 'chustka': kula('ch', 1, m_tkanina('#4f7a5a', 400., .3), g, (0, .022, 1.62), (.122, .118, .135), 20)
    else: kula('wl', 1, m_zwykly(wl, .7, szumk=.3), g, (0, .025, 1.64), (.115, .115, .115), 20)
    for q in (-1, 1): rura('no', krzywa([(q * .085, 0, .80), (q * .085, -q * .10 - .03, .45), (q * .085, -q * .20, .08)], 12), np.linspace(.085, .055, 12), n, 16, rodzic=g); kula('bu', 1, bu, g, (q * .085, -q * .20 - .05, .045), (.05, .12, .045), 14); rura('re', krzywa([(q * .19, 0, 1.36), (q * .26, q * .08, 1.10), (q * .24, q * .16 - .06, .86)], 12), np.linspace(.062, .045, 12), m, 14, rodzic=g); kula('dl', .045, sk, g, (q * .24, q * .17 - .07, .82), seg=12)
    if torba: pudlo('torb', .30, .10, .32, m_tkanina(torba, 300., .5), (.26, .12, .58), faz=.03, rodzic=g); rura('uc', [(.20, .12, .74), (.24, .11, .82), (.30, .12, .74)], .008, m, 6, rodzic=g)
    return g
def kaluza(x, y, r=.6, s=1, z=.045):
    a = np.linspace(0, 2 * pi, 60, endpoint=False); q = r * (1 + .28 * np.sin(a * 2 + s) + .16 * np.sin(a * 3 + s * 2.3) + .08 * np.sin(a * 7 + s)); siatka('kal', np.stack([x + q * np.cos(a) * 1.35, y + q * np.sin(a) * .8, np.full(60, z)], -1), [tuple(range(60))], m_zwykly('#1c2230', .02, lak=1., szumk=.0), gladka=False)
def pekniecia(n=46, s=3):
    rs = np.random.RandomState(s); m = m_zwykly('#3b352e', .95); tr = m_zwykly('#4f6a34', .9)
    for i in range(n):
        if i % 2: p = V(rs.uniform(-1.4, 1.4), rs.uniform(-10, -1.8), 0)
        else: p = V(rs.uniform(-8, 8), rs.uniform(-6.9, -5.1), 0)
        a = rs.rand() * 6.3; L = [p]
        for k in range(9): a += rs.randn() * .75; L.append(L[-1] + V(math.cos(a), math.sin(a), 0) * rs.uniform(.02, .10))
        L = np.array(L); L[:, 2] = .0465; T = np.gradient(L, axis=0); N = nrm(np.stack([-T[:, 1], T[:, 0], 0 * T[:, 0]], -1)); w = np.linspace(.0045, .0008, 10)[:, None]; siatka('pek', np.stack([L - N * w, L + N * w], 1).reshape(-1, 3), siec(10, 2), m)
        if i % 3 == 0:
            for k in range(9): b = rs.rand() * 6.3; o = L[3] + V(rs.randn() * .03, rs.randn() * .03, 0); siatka('kepka', np.array([o - V(.004, 0, 0), o + V(.004, 0, 0), o + V(math.cos(b) * .04, math.sin(b) * .04, .05 + .05 * rs.rand())]), [(0, 1, 2)], tr, gladka=False)
def przewod(a, b, zwis=.5, r=.012): P = np.array([V(*a) + (V(*b) - V(*a)) * f - V(0, 0, 4 * zwis * f * (1 - f)) for f in np.linspace(0, 1, 24)]); rura('przew', P, r, m_zwykly('#15161a', .6), 6)
def antena(x, y, z, s=0):
    m = m_zwykly('#9aa0a8', .4, met=.8); h = 1.3 + .7 * hsh(s); g = pusty('ant', None, (x, y, z)); g.rotation_euler = (0, .04 * (hsh(s + 1) - .5), hsh(s) * 3); rura('m', [(0, 0, 0), (0, 0, h)], .022, m, 8, rodzic=g); rura('b', [(0, -.5, h - .1), (0, .5, h - .1)], .014, m, 6, rodzic=g); [rura('e', [(-.34 + .03 * i, -.45 + i * .15, h - .1), (.34 - .03 * i, -.45 + i * .15, h - .1)], .010, m, 6, rodzic=g) for i in range(7)]
def szczegoly():
    """życie osiedla: kałuże, pęknięcia, gołębie, kot, przechodnie, pranie, przewody"""
    pekniecia(); [kaluza(*q) for q in ((.75, -4.4, .30, 1), (-3.4, -6.0, .55, 2), (3.0, -6.4, .42, 4), (-1.1, -9.1, .34, 5), (1.6, -11.6, .8, 6, .036), (-3.2, -14.2, .7, 8, .036), (5.4, -5.7, .3, 9))]
    [golab(*q) for q in ((-1.25, -7.4, .04, .6, True), (-1.75, -7.0, .04, 2.2), (-1.0, -8.2, .04, 4.4, True), (1.9, -7.7, .02, 1.2), (2.3, -7.2, .02, -.8, True), (-2.2, -8.0, .02, 5.2), (2.1, -4.9, .04, 3.), (-.7, -10.3, .12, 2.7))]
    kot(2.55, -3.3, .47, pi + .5); lawka(-4.3, -4.2, 0); lawka(-3.2, -8.7, pi); smietnik(-7.6, -8.8, -.1)
    przechodzien(-2.3, -9.9, pi / 2, '#7a3f5a', '#3a3440', rodz='chustka', torba='#c9a24a', w=.95); przechodzien(1.75, -16.4, -pi / 2 - .2, '#3f5f7a', rodz='czapka'); przechodzien(4.6, -16.6, .4, '#b08a4a', '#4a3a30', rodz='wlosy', torba='#3f7a5a'); przechodzien(-6.6, -16.3, pi / 2, '#4f6a4a', rodz='czapka', w=1.03)
    for x in (-8.2, -5.6): rura('slupp', [(x, -7.6, 0), (x, -7.6, 2.05)], .03, m_zwykly('#7d8f8a', .6), 10); rura('pop', [(x, -7.9, 2.0), (x, -7.3, 2.0)], .025, m_zwykly('#7d8f8a', .6), 8)
    pranie(-8.2, -5.6, -7.75, 1.98, 5); pranie(-8.2, -5.6, -7.45, 1.98, 9)
    for a, b in (((-2.3, -8.2, 4.35), (7.8, -8.2, 4.35)), ((-12, -8.2, 4.35), (-2.3, -8.2, 4.35)), ((-2.3, -8.2, 4.3), (-7, .0, 9.5)), ((-14, -16.6, 6.2), (14, -16.6, 6.2)), ((-14, -16.6, 5.9), (14, -16.6, 5.9))): przewod(a, b)
    [antena(-20 + i * 3.7, -36, 9.8, i) for i in range(12)]
def oswietlenie(slonce=1.1, niebo=1.25):
    tlo('#4a6cae', '#e2ae9c', niebo); lampa('SUN', (0, 0, 20), slonce, '#ffd2ae', .16, None).rotation_euler = Vector((.62, .62, -.30)).to_track_quat('-Z', 'Y').to_euler()

# ---------- mieszkanie Haliny ----------
PZ = PARTER + PIETRO; PX0, PX1, PY1 = -5.1, -1.0, 4.3; SUF = PZ + 2.6
def pokoj(swiatlo=1., umeblowanie=True):
    tap = m_obraz('tapeta.png', .85, (2.2, 1.5)); biel = m_zwykly('#e9e1cf', .8); d = m_zwykly('#5d4334', .35, szumk=.18, lak=.35, bump=.12, sk=5)
    plaszcz('sc_t', [(PX0, PY1, PZ), (PX1, PY1, PZ), (PX1, PY1, SUF), (PX0, PY1, SUF)], tap); plaszcz('sc_l', [(PX0, .3, PZ), (PX0, PY1, PZ), (PX0, PY1, SUF), (PX0, .3, SUF)], tap); plaszcz('sc_p', [(PX1, PY1, PZ), (PX1, .3, PZ), (PX1, .3, SUF), (PX1, PY1, SUF)], tap); plaszcz('suf', [(PX0, .3, SUF), (PX0, PY1, SUF), (PX1, PY1, SUF), (PX1, .3, SUF)], biel)
    ow, oh, ox, oz = OKH['w'], OKH['h'], OKH['x'], OKH['z'] + OKH['h'] / 2; y = .305
    for a, b, c, e in ((PX0, ox - ow / 2, PZ, SUF), (ox + ow / 2, PX1, PZ, SUF), (ox - ow / 2, ox + ow / 2, PZ, oz - oh / 2), (ox - ow / 2, ox + ow / 2, oz + oh / 2, SUF)): plaszcz('sc_o', [(b, y, c), (a, y, c), (a, y, e), (b, y, e)], tap, uv=((b / 4, (c - PZ) / 2.6), (a / 4, (c - PZ) / 2.6), (a / 4, (e - PZ) / 2.6), (b / 4, (e - PZ) / 2.6)))
    for i in range(18): 
        for j in range(5): pudlo('parkiet', .22, .92, .02, m_zwykly(['#8a5a34', '#7d5030', '#946238'][(i * 7 + j * 3) % 3], .3, lak=.4, szumk=.18, sk=9), (PX0 + .12 + i * .228, .35 + j * .93 + (i % 2) * .2, PZ - .005), faz=.004)
    pudlo('dywan', 2.6, 1.8, .018, m_obraz('dywan.png', .95), (ox, 2.1, PZ + .018), faz=0)
    rama_okna(ox, oz, ow, oh, .10, otwarte=True); par = lakier('#efe9da'); pudlo('parw', ow + .3, .26, .035, par, (ox, .40, oz - oh / 2 - .01), faz=.008); pudlo('parz', ow + .14, .20, .03, m_zwykly('#b9b2a2', .5), (ox, -.07, oz - oh / 2 - .005), faz=.006)
    for i in range(9): pudlo('kal', .085, .10, .55, par, (ox - .4 + i * .1, .42, PZ + .42), faz=.03)
    rura('karn', [(ox - 1.25, .45, oz + oh / 2 + .12), (ox + 1.25, .45, oz + oh / 2 + .12)], .016, d, 12)
    if umeblowanie: meble()
    lampa('AREA', (ox + .1, 1.7, SUF - .5), 58 * swiatlo, '#ffd7a2', .9, (ox, 1.6, PZ)); g = pusty('zyr', None, (ox + .1, 1.9, SUF)); rura('dr', [(0, 0, 0), (0, 0, -.32)], .008, m_zwykly('#c9b178', .3, met=.9), 8, rodzic=g); [toczone('kloszyk', [(.03, 0), (.06, -.03), (.10, -.10), (.105, -.13)], m_swieci('#ffedd2', 2.2), 24, (math.cos(a) * .2, math.sin(a) * .2, -.34), g) for a in (0, 2.1, 4.2)]; [rura('ram', krzywa([(0, 0, -.30), (math.cos(a) * .1, math.sin(a) * .1, -.38), (math.cos(a) * .2, math.sin(a) * .2, -.34)], 8), .008, m_zwykly('#c9b178', .3, met=.9), 8, rodzic=g) for a in (0, 2.1, 4.2)]
def meble():
    ox = OKH['x']; d = m_zwykly('#6e3f22', .22, szumk=.3, lak=.7, bump=.08, sk=5); d2 = m_zwykly('#8a5530', .25, szumk=.3, lak=.7, bump=.08, sk=5); zl = m_zwykly('#c9a24a', .25, met=1.); Y = PY1 - .22; b = lambda *a, m=d, **k: pudlo('mebl', *a[:3], m, (a[3], a[4], PZ + a[5]), faz=.006, **k)
    b(3.7, .45, .08, ox, Y, .04); b(3.7, .45, .05, ox, Y, 2.12)
    for x in (-1.85, -.95, 0, .95, 1.85): b(.04, .45, 2.1, ox + x, Y, 1.06)
    for i in range(4):
        x = ox - 1.4 + i * .94; b(.86, .03, .60, x, Y - .23, .40, m=d2); [kula('gal', .016, zl, None, (x + q * .34, Y - .26, PZ + .42), seg=12) for q in (1,)]
        if i in (0, 3): b(.42, .03, 1.28, x - .22, Y - .23, 1.42, m=d2); b(.42, .03, 1.28, x + .22, Y - .23, 1.42, m=d2); [kula('gal', .016, zl, None, (x + q * .04, Y - .26, PZ + 1.4), seg=12) for q in (-1, 1)]
        else:
            [b(.90, .42, .025, x, Y, h) for h in (.74, 1.18, 1.62)]; plaszcz('plecy', [(x - .45, Y + .2, PZ + .7), (x + .45, Y + .2, PZ + .7), (x + .45, Y + .2, PZ + 2.1), (x - .45, Y + .2, PZ + 2.1)], m_zwykly('#5a321c', .4))
            for j, h in enumerate((1.20, 1.64)):
                for q in range(4): krysztal(x - .3 + q * .2, Y - .06 + .05 * (q % 2), PZ + h, (i * 5 + j * 4 + q))
    lampa('AREA', (ox - .47, Y - .05, PZ + 2.05), 5, '#ffe0a8', .6, (ox - .47, Y, PZ)); lampa('AREA', (ox + .47, Y - .05, PZ + 2.05), 5, '#ffe0a8', .6, (ox + .47, Y, PZ))
    pudlo('tv', .66, .40, .48, m_zwykly('#5a3a24', .35, lak=.4), (ox - .47, Y - .04, PZ + .99), faz=.02); kula('ekr', 1, m_zwykly('#1a2426', .06, lak=1.), None, (ox - .53, Y - .24, PZ + 1.0), (.23, .03, .18), 24); [toczone('pokr', [(0, .02), (.018, .02), (.022, 0)], zl, 14, (ox - .22, Y - .245, PZ + 1.1 - q * .07), None, (pi / 2, 0, 0)) for q in range(3)]
    for q in range(9): pudlo('ks', .03 + .02 * hsh(q), .16, .22 + .06 * hsh(q + 4), m_zwykly(['#a83a32', '#2f5f7a', '#c9a24a', '#4f7a4a', '#7a3f5a'][q % 5], .6), (ox + .16 + q * .055, Y - .05, PZ + .88), faz=.004)
    paproc(ox + 1.62, Y - .25, PZ + 2.15, 2, .8); obrazek(PX0 + .02, 1.9, PZ + 1.65)
def krysztal(x, y, z, i):
    m = m_szklo(['#ffffff', '#ffd8e0', '#d8f0ff', '#fff0c0', '#ffffff'][i % 5], .03); P = [[(0, 0), (.035, 0), (.035, .008), (.006, .014), (.006, .07), (.03, .10), (.034, .16), (.030, .16), (.026, .10), (0, .08)], [(0, 0), (.04, 0), (.06, .06), (.045, .14), (.055, .22), (.050, .22), (.040, .14), (.053, .06), (0, .01)], [(0, 0), (.05, 0), (.03, .02), (.08, .07), (.095, .09), (.088, .09), (.03, .03), (0, .02)]][i % 3]; toczone('krysz', P, m, 14, (x, y, z)).data.polygons.foreach_set('use_smooth', np.zeros(14 * (len(P) - 1), bool))
def paproc(x, y, z, s=1, sk=1.):
    rs = np.random.RandomState(s); g = pusty('pap', None, (x, y, z)); g.scale = (sk,) * 3; toczone('d', [(0, 0), (.09, 0), (.13, .18), (.14, .18), (.14, .21), (.12, .21), (.115, .17), (0, .17)], m_zwykly('#d8cfba', .3, lak=.6), 28, rodzic=g); v = []; F = []
    for i in range(34):
        a = rs.rand() * 6.28; l = .28 + .28 * rs.rand(); w = .5 + rs.rand() * .5; P = krzywa([(0, 0, .18), (math.cos(a) * l * .4, math.sin(a) * l * .4, .18 + l * w * .9), (math.cos(a) * l * .8, math.sin(a) * l * .8, .18 + l * w * .75), (math.cos(a) * l * 1.1, math.sin(a) * l * 1.1, .18 + l * w * .15)], 22); T, N, B = ramki(P)
        for k in range(2, 22):
            q = .075 * math.sin(k / 21 * pi) ** .7 + .008
            for z_ in (-1, 1): n = len(v); c = P[k]; d = N[k] * z_; v += [c, c + d * q * .5 + T[k] * .012 - V(0, 0, .004), c + d * q + T[k] * .014 - V(0, 0, .014), c + d * q * .5 - T[k] * .006]; F.append((n, n + 1, n + 2, n + 3))
    siatka('p', v, F, m_zwykly('#4f8f3f', .5, szumk=.25, sk=5), gladka=False, rodzic=g); return g
def obrazek(x, y, z): pudlo('ob', .04, .7, .5, m_zwykly('#a8803a', .35, met=.5), (x, y, z), faz=.012); pudlo('obr', .045, .58, .38, m_zwykly('#5a7f6a', .6, szumk=.5, sk=4), (x + .002, y, z), faz=0)
def fotel(x, y, z, rot=0, kol='#8f5a34'):
    g = pusty('fot', None, (x, y, z)); g.rotation_euler = (0, 0, rot); m = m_tkanina(kol, 380., .6, .8); d = m_zwykly('#5a321c', .3, lak=.6, szumk=.25, sk=5); pudlo('s', .62, .62, .18, m, (0, 0, .40), faz=.07, rodzic=g, seg=5); pudlo('op', .64, .20, .86, m, (0, .34, .80), (-.20, 0, 0), .08, g, 5); [pudlo('uszy', .10, .22, .40, m, (q * .31, .28, 1.02), (-.20, 0, 0), .045, g, 4) for q in (-1, 1)]
    for q in (-1, 1): pudlo('por', .13, .64, .10, m, (q * .37, .0, .62), faz=.045, rodzic=g, seg=5); pudlo('bok', .09, .58, .32, m, (q * .37, .0, .44), faz=.03, rodzic=g, seg=3); [rura('no', [(q * .33, a, .28), (q * .35, a * 1.08, 0)], [.028, .018], d, 12, rodzic=g) for a in (-.26, .28)]
    pudlo('sp', .70, .64, .10, d, (0, .02, .28), faz=.012, rodzic=g); return g
def stolik(x, y, z):
    g = pusty('stol', None, (x, y, z)); d = m_zwykly('#6e3f22', .3, lak=.6, szumk=.3, sk=5); pudlo('b', .72, .72, .035, d, (0, 0, .70), faz=.008, rodzic=g); [rura('n', [(a * .3, b * .3, .69), (a * .32, b * .32, 0)], [.026, .018], d, 12, rodzic=g) for a in (-1, 1) for b in (-1, 1)]
    N = 49; u, w = np.meshgrid(np.linspace(-1, 1, N), np.linspace(-1, 1, N), indexing='ij'); R = .37; X = np.clip(u * .52, -R, R); Yy = np.clip(w * .52, -R, R); ox_, oy_ = np.abs(u * .52) - R, np.abs(w * .52) - R; dr = np.maximum(0, np.maximum(ox_, oy_)); X = X + np.sign(u) * .02 * (ox_ > 0) * np.minimum(1, ox_ * 20) + .012 * np.sin(w * 22) * (ox_ > 0); Yy = Yy + np.sign(w) * .02 * (oy_ > 0) * np.minimum(1, oy_ * 20) + .012 * np.sin(u * 22) * (oy_ > 0); siatka('cer', np.stack([X, Yy, .722 - dr], -1).reshape(-1, 3), siec(N, N), m_obraz('ceratka.png', .22, (1.2, 1.2), lak=.6), uv=np.stack([(u + 1) / 2, (w + 1) / 2], -1).reshape(-1, 2), rodzic=g); return g
def termos(x, y, z, rodzic=None): 
    g = pusty('term', rodzic, (x, y, z)); r = m_tkanina('#b3382c', 500., .15, .1, szor=.35); toczone('t', [(0, 0), (.045, 0), (.048, .01), (.048, .20), (.044, .225), (.034, .24)], r, 32, rodzic=g); toczone('n', [(.036, .235), (.040, .24), (.040, .30), (.036, .31), (0, .312)], m_zwykly('#e6ddc4', .3, lak=.5), 32, rodzic=g); [toczone('p', [(.0486, h), (.0492, h + .004), (.0486, h + .008)], m_zwykly('#e6c15a', .3, met=.8), 32, rodzic=g) for h in (.05, .15)]; rura('u', krzywa([(.045, 0, .19), (.085, 0, .18), (.088, 0, .09), (.045, 0, .07)], 14), .008, m_zwykly('#2a2a2a', .5), 10, rodzic=g, gora=(0, 1, 0)); return g
def poduszka(x, y, z, sx=.9, sy=.34, sz=.11, plik='poduszka.png', wg=()):
    """poduszka na parapecie; wg = wgniecenia (x, y, promień, głębokość)"""
    N, K = 64, 30; vv = []; uv = []
    for st in (1, -1):
        u, w = np.meshgrid(np.linspace(-1, 1, N), np.linspace(-1, 1, K), indexing='ij'); h = (np.clip(1 - np.abs(u) ** 5, 0, 1) * np.clip(1 - np.abs(w) ** 3.2, 0, 1)) ** .5; X = u * sx / 2 * (1 - .04 * (1 - np.abs(w)) * (np.abs(u) > .5)); Y = w * sy / 2; Z = st * h * sz / 2
        if st > 0:
            for a, b, r, g in wg: Z = Z - g * np.exp(-((X - a) ** 2 + (Y - b) ** 2) / r ** 2)
        Z = Z + .004 * np.sin(u * 23) * h * (np.abs(w) > .55); vv.append(np.stack([X, Y, Z], -1).reshape(-1, 3)); uv.append(np.stack([u * .5 + .5, w * .25 + .25], -1).reshape(-1, 2))
    F = siec(N, K); n = N * K; o = siatka('pod', np.vstack(vv), F + [tuple(i + n for i in q[::-1]) for q in F], m_tkanina('#ffffff', 900., .2, .4, plik=plik, sk=(1.4, 1.1)), uv=np.vstack(uv)); o.location = (x, y, z); return o
def lornetka(rodzic=None):
    """początek układu: środek między okularami, patrzy w -Y"""
    g = pusty('lorn', rodzic); cz = m_zwykly('#23262a', .38, lak=.3, bump=.25, sk=160); ch = m_zwykly('#b8a878', .25, met=.9); sz = M('soczewka'); sz.pb(kol=hexk('#1a2350'), szor=.03, lak=1., lakr=.0, met=.6)
    for q in (-1, 1): toczone('tub', [(0, 0), (.019, 0), (.020, .012), (.016, .016), (.017, .045), (.026, .055), (.027, .10), (.031, .115), (.033, .15), (.034, .165), (.030, .165), (.029, .158), (0, .156)], cz, 32, (q * .034, 0, 0), g, (pi / 2, 0, 0)); toczone('ob', [(.0315, .110), (.0325, .112), (.0315, .118)], ch, 32, (q * .034, 0, 0), g, (pi / 2, 0, 0)); kula('so', 1, sz.m, g, (q * .034, -.157, 0), (.0292, .005, .0292), 28)
    pudlo('mos', .05, .05, .014, cz, (0, -.075, .004), faz=.004, rodzic=g); toczone('pokr', [(0, 0), (.011, 0), (.012, .003), (.012, .022), (0, .024)], ch, 24, (0, -.06, .010), g, (pi / 2, 0, 0)); return g
