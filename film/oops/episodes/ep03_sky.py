"""sea of clouds under the near sets"""
from lib.core import *; from lib import valley as va
def under_sea(x0):
    c = 0
    for y in (24, 44, 70, 105, 150, 210, 290):
        s = 9 + .16 * y; hw = 24 + .7 * y; x = -hw
        while x < hw: c += 1; va.inst(va.cloud(c), T(x0 + x, y + s * (rnd(c) - .5), -21 - .03 * y) @ R('Z', c * 1.9) @ Sc(s, s, s * (.7 + .4 * rnd(c + 31)))); x += s * 1.15
    for x, y, z, s in ((-95, 330, 120, 50), (80, 420, 150, 56), (-20, 520, 190, 44), (170, 380, 90, 50)): va.inst(va.cloud(int(abs(x))), T(x0 + x, y, z) @ Sc(s, s * .8, s * .7))
