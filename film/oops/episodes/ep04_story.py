"""Episode 4 (the snow globe), told by Milo.  Times are planned; the narrator is recorded once, at the very end."""
TITLE = 'In This Snow Globe, Every Snowball Turns Into a Snow Puppy... Except Mine'
# id, start, end, tone, text, key words (big yellow / green caption)
PLAN = [('01', .15, 5.25, 'calm', 'In this snow globe town, every snowball turns into a snow puppy... except mine.', 'snowball puppy except'),
 ('A1', 5.75, 7.45, 'playful', 'Almost... almost!', 'almost'),
 ('G1', 7.85, 11.55, 'amused', "Grandma Flake's puppy is so fluffy, it has its own snowstorm.", 'fluffy snowstorm'),
 ('G2', 11.95, 15.25, 'amused', "Tomo's puppy is so big, it needs its own sleigh.", 'big sleigh'),
 ('G3', 15.65, 19.35, 'amused', "Pip has so many puppies, she can't find her front door.", 'many door'),
 ('02', 19.75, 24.15, 'curious', 'So why are all the snow puppies carrying their little blankets to me?', 'why blankets'),
 ('03', 24.55, 30.15, 'playful', "Tonight I'm hosting the puppy sleepover... and I don't have a single puppy of my own.", 'sleepover'),
 ('04', 30.55, 35.75, 'cheerful', "I'm Milo. Every morning, kids here roll a snowball, pat it twice, and... pop!", 'milo pop'),
 ('06', 36.15, 40.05, 'puzzled', 'Mine? I rolled it. I patted it. I even said please.', 'please'),
 ('A2', 41.25, 43.15, 'hopeful', 'Almost... almost!', 'almost'),
 ('07', 43.75, 47.65, 'amused', 'Still a snowball. Have you ever seen a snowball this stubborn?', 'still stubborn'),
 ('08', 48., 52.9, 'cheerful', "But the puppies like me. Look! Here comes Pip's puppy, with a tiny yellow blanket.", 'look blanket'),
 ('09', 53.25, 56.25, 'curious', "Then Tomo's puppy. Then three more. All carrying blankets.", 'more'),
 ('10', 56.6, 60.3, 'amused', 'They drop them at my feet and wag their tails. Like this.', 'wag'),
 ('12', 60.7, 64.5, 'amused', 'I gave the blankets back. They brought them right back. Again. And again.', 'again'),
 ('13', 64.9, 70.9, 'determined', "So I made a plan. If my snowball won't be a puppy, I'll make the coziest sleepover in the globe.", 'plan coziest'),
 ('14', 71.4, 75.1, 'cheerful', 'At the market, the cocoa lady gave me little cups for everyone.', 'cocoa'),
 ('15', 75.5, 79., 'cheerful', 'Grandma Flake gave me the softest blankets, pink and turquoise.', 'softest'),
 ('16', 79.4, 83., 'playful', 'On the ice bridge, my backpack wobbled. The snowball peeked out.', 'peeked'),
 ('A3', 84., 85.8, 'excited', 'Almost... almost!', 'almost'),
 ('17', 86.3, 89.7, 'playful', 'I carried them up the pink hill. My snowball rode in my backpack.', 'hill'),
 ('18', 90.1, 94.1, 'cheerful', 'On top, I hung little lanterns and made a circle of pillows.', 'lanterns pillows'),
 ('19', 94.5, 98.5, 'softly', 'Then the glitter snow fell faster, and the sky turned sleepy purple.', 'glitter purple'),
 ('20', 98.9, 102., 'gentle', 'Where were the puppies? The puppy park was empty.', 'empty'),
 ('21', 102.3, 106.5, 'surprised', "They weren't at the puppy park. They were coming to my pink hill!", 'hill'),
 ('22', 107., 108.6, 'surprised', 'Wait... all of them?', 'all'),
 ('23', 109., 112.8, 'curious', 'They circled my snowball and pushed it, gently, with their noses.', 'gently noses'),
 ('24', 113.1, 117.5, 'laughs', 'And my snowball... squished! Soft and flat, like a big round pillow!', 'squished pillow'),
 ('25', 117.9, 122.6, 'warm', "That's when I understood. Every snowball turns into a snow puppy... except mine.", 'except'),
 ('26', 122.9, 127.7, 'warm', 'Mine turns into the coziest bed, so every puppy has a place to sleep.', 'bed'),
 ('T1', 128.1, 129.6, 'proud', 'Best snowball ever!', 'best'),
 ('WF', 130.1, 130.7, 'sfx', 'Woof?', 'woof'),
 ('27', 131.2, 135.2, 'joyful', 'Pip, Tomo, Grandma Flake, and all the puppies curled up.', 'curled'),
 ('30', 135.6, 140.6, 'warm', "So if your snowball is different... maybe it's saving a spot for everyone.", 'different everyone'),
 ('P2', 141., 143.1, 'gentle, curious', 'Wait... why is that one glowing?', 'glowing'), ('PT', 143.35, 145.2, 'screen only', 'PART_2?', 'part_2')]
END = 145.6; FPS = 30; GRADE = 1.25; STILLS = []; TEST = [('01', 1.5), ('06', 2.), ('26', 2.)]; SAY = {}; SPLIT = {}; HOLD = {}; PAUSE = .42
LINES = [(i, t, .05, round(b - a, 2)) for i, a, b, _, t, _ in PLAN]; EXPR = {i: f'[{e}] {t}' for i, a, b, e, t, _ in PLAN if i not in ('WF', 'PT')}
BPM = 92; CAP = dict(MAXN=1, SIZE=88, HI='#ffe600', EDGE=10, FONT='Montserrat-Black.ttf', POP=.20, BASE=1650, KEY=1.38, KEYS={i: k.split() for i, a, b, e, t, k in PLAN}); CALM = True; TRACK = 'music/chek_loop.mp3'; LUFS = -13.; VOICE_OVER = 13.
INSERT = dict(at=70., sec=4., crop=(0, 126, 1080, 580), size=(918, 493), x=81, y=110, slide=.4)
def MUSIC(c): return 113., 117., 0
def RAIN(c): return []
CUTS = [(str(i + 1), a) for i, a in enumerate((0., 2.9, 4.3, 5.6, 7.7, 9.7, 11.8, 13.6, 15.5, 17.5, 19.6, 22., 24.4, 26.3, 28.4, 30.4, 32.1, 34., 36., 38., 40.4, 43.6, 45.6, 47.8, 50.4, 53.1, 54.6, 56.4, 58.5, 60.5, 62.6, 64.7, 67., 69.4, 72.4, 75.3, 77.2, 79.2, 81.2, 83.2, 86.1, 88., 90., 92.2, 94.4, 96.5, 98.7, 100.4, 102.2, 104.6, 106.8, 108.8, 111., 113., 115.2, 117.8, 120.2, 122.8, 125.3, 127.9, 129.8, 131., 133., 135.5, 138., 140.9, 143.2))]
MUSENV = [(0., 1.), (43.2, 1.), (43.3, .05), (43.75, .05), (44.3, 1.), (128.0, 1.), (129.7, .9), (129.8, 0.), (130.9, 0.), (131.6, .9), (200., .9)]
