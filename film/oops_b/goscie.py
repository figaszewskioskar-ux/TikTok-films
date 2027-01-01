b = piekarz((2.9, .9, 0), -.45, usta='szok', patrz=(-.7, .2), brwi=(.9, .1), zren=.6); b.reka(-1, (-.72, -.72, 2.05), 'otwarta', (.1, -.1, 1), (.9, -.5, 0), b.bl, b.ma); b.reka(1, (1.05, -.45, 2.25), 'otwarta', (.3, -.1, 1), (-.3, -1, 0), b.bl, b.ma)
b = prosty((-1.75, .7, 0), .55, 'c', '#8a4a20', '#e0455a', '#3a4a7a', '#3a2016', 'kok', 1.0, usta='wow', patrz=(.7, .2), brwi=(.8, 0)); b.reka(1, (.62, -.70, 2.02), 'otwarta', (0, -.1, 1), (-.9, -.4, 0), b.bl, b.ma); b.reka(-1, (-.62, -.70, 2.0), 'otwarta', (0, -.1, 1), (.9, -.4, 0), b.bl, b.ma)
b = prosty((-2.95, 2.0, 0), .5, 'd', '#6a3a18', '#ffb92e', '#3a7a5a', '#1f1410', 'loki', .96, usta='smiech', patrz=(.6, .2), brwi=(.6, 0)); b.reka(1, (.95, -.3, 2.75), 'otwarta', (.1, -.1, 1), (0, -1, 0), b.bl, b.ma); b.reka(-1, (-.95, -.3, 2.75), 'otwarta', (-.1, -.1, 1), (0, -1, 0), b.bl, b.ma)
b = burmistrz((-.75, 2.5, .25), .25, usta='oo', patrz=(.6, -.1), brwi=(.7, .2)); b.reka(1, (.9, -.5, 1.9), 'otwarta', (.5, -.3, .8), (0, -1, 0), b.bl, b.ma)
b = prosty((3.6, 3.0, .2), -.4, 'b', '#2f7a8a', '#3ab0a0', '#5a4a8a', '#2a1810', 'x', 1.0, '#ffd23f', usta='smiech', patrz=(-.6, 0), brwi=(.5, 0)); b.reka(-1, (-.9, -.3, 2.8), 'otwarta', (-.1, -.1, 1), (0, -1, 0), b.bl, b.ma)
b = prosty((1.95, -1.9, 0), -.55, 'a', '#4a90d0', '#ff8fc0', '#ffd23f', '#f0b840', 'kitki', .66, usta='smiech', patrz=(-.5, .6), brwi=(.7, 0)); b.reka(-1, (-.85, -.35, 2.7), 'otwarta', (-.1, -.1, 1), (0, -1, 0), b.bl, b.ma); b.reka(1, (.85, -.35, 2.7), 'otwarta', (.1, -.1, 1), (0, -1, 0), b.bl, b.ma)

rg = np.random.RandomState(3)
for i, (x, y) in enumerate(((-4.3, 3.6), (-2.2, 4.4), (1.9, 4.6), (-3.6, 5.4), (5.0, 2.0), (4.7, 4.8), (.3, 5.2), (-4.6, .9), (2.9, 6.0), (-1.2, 6.2))):
    b = prosty((x, y, 0), float(np.arctan2(-(.9 - x), (y + .3)) * -1 * -1) * .7, 'abcde'[i % 5], ('#4a7fc0', '#6a3a18', '#3f9a3a')[i % 3], ('#ff6f61', '#4aa8e0', '#ffc83a', '#9a6ae0', '#4fbf7a')[(i * 2 + 1) % 5], ('#3a4a7a', '#6b4a30', '#4a6a5a')[i % 3], ('#3a2016', '#1a1210', '#c8883a', '#8a3a1a')[i % 4], ('x', 'loki', 'kitki', 'dlugie', 'kok')[i % 5], (1., .95, .75, 1.04, .98)[i % 5], ('#fff6e0' if i % 2 else None), usta=('smiech', 'wow', 'szok', 'smiech')[i % 4], patrz=(np.clip((.9 - x) * .25, -.8, .8), .1), brwi=(.6, 0))
    for q in (-1, 1):
        if (i + q) % 3: b.reka(q, (q * .9, -.3, 2.65 + .1 * (i % 2)), 'otwarta', (q * .1, -.1, 1), (0, -1, 0), b.bl, b.ma)
        else: b.reka(q, (q * .55, -.62, 1.85), 'otwarta', (-q * .2, -.2, 1), (-q, -.3, 0), b.bl, b.ma)
