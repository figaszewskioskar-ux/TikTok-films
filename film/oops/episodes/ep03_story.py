"""Episode 3 (the giant), told by Milo"""
TITLE = 'In This Town, We All Live On A Sleeping Giant'
PAUSE = .42      # longest pause kept inside a line (commas, full stops)
HOLD = {'23': (6, .8)}      # extra silence before this word (one quiet plum sounds in it)
LINES = [('01', 'In this town, we all live on a sleeping giant.', .05, .35),
 ('02', 'And we have only one rule. Never, ever wake him up.', .05, .35),
 ('W1', 'Easy, right? Yeah... not really.', .05, 1.0),
 ('03', 'But yesterday... he opened one eye.', .05, .7),
 ('04', "I'm Milo. My house is on his shoulder. Best view ever!", .05, .45),
 ('05', 'When he breathes in, we all go up. When he breathes out, we go down. My soup hates it.', .05, .9),
 ('06', 'So we whisper. We wear socks on our shoes.', .05, .6),
 ('N1', 'At school, our teacher teaches us how to whisper.', .05, .8),
 ('N2', 'Even our school bell rings very, very softly.', .05, .7),
 ('N3', 'And our bus? It tiptoes too. On big, fluffy socks.', .05, .8),
 ('N4', 'At birthday parties, we sing happy birthday... inside our heads.', .05, .9),
 ('N5', 'Nobody claps. We just wiggle our fingers. Like this.', .05, 1.0),
 ('07', 'The mayor sneezes into a pillow. Inside another pillow.', .05, 1.0),
 ('08', 'But yesterday, I got the hiccups. Really big ones. Hic!', .05, .5),
 ('N6', 'I tried to hold them in. Hic! That made them bigger.', .05, 1.0),
 ('09', 'And the giant opened one eye.', .05, .9),
 ('N7', 'The counter in the market jumped from thirty-six thousand five hundred... to zero.', .05, 2.3),
 ('10', 'It looked left. It looked right. It looked at me.', .05, .8),
 ('W2', 'Wait... why me?', .05, .9),
 ('11', 'Everybody screamed. Very, very quietly.', .05, .9),
 ('12', 'Then his huge finger came closer. And closer. And closer!', .05, .5),
 ('13', 'And he tickled my tummy. My hiccups were gone!', .05, 1.0),
 ('14', '"Sorry," I whispered. "Did I wake you up?"', .05, .6),
 ('15', '"No," he said. "I was never asleep."', .05, 1.0),
 ('N8', "In our classroom, there's an old painting. Him, and a little blue bird.", .05, .9),
 ('16', '"Long ago, a little bird built her nest in my hand. I didn\'t want to break it. So I sat very still."', .05, .8),
 ('17', '"Then came a house. Then a school. Then you."', .05, .9),
 ('18', 'A hundred years. He never moved. Because of us.', .05, 1.0),
 ('19', 'So we asked him, "What do you miss the most?"', .05, .8),
 ('20', '"Waving," he said.', .05, .6),
 ('W3', 'Waving? Really?', .05, .8),
 ('N9', "For a hundred years, he couldn't wave. Not even once.", .05, .9),
 ('21', 'So that night, the whole town held on tight.', .05, .8),
 ('22', 'And for the first time in a hundred years, the giant waved.', .05, 1.3),
 ('N10', 'And we waved back. Every one of us.', .05, 1.0),
 ('23', 'And far away, behind the mountains... somebody waved back.', .05, 2.0)]
SAY = {}
def MUSIC(c): return c['15']['a'], c['19']['a'], 0
def RAIN(c): return []
BPM = 92; CAP = dict(MAXN=1, SIZE=88, HI='#e1fd00', EDGE=9, FONT='Montserrat-Black.ttf', POP=.20, BASE=1190); CALM = True; TRACK = 'music/chek_loop.mp3'
GRADE = 1.25; STILLS = []; TEST = [('01', 1.0), ('09', 1.2), ('22', 2.0)]; FPS = 30
EXPR = {'01': '[calm] In this town, we all live on a sleeping giant.',
 '02': '[whispers] And we have only one rule. Never, ever wake him up.',
 'W1': '[playful] Easy, right? Yeah... not really.',
 '03': '[mysterious] But yesterday... he opened one eye.',
 '04': "[excited] I'm Milo. My house is on his shoulder. Best view ever!",
 '05': '[cheerful] When he breathes in, we all go up. When he breathes out, we go down. My soup hates it.',
 '06': '[whispers] So we whisper. We wear socks on our shoes.',
 'N1': '[whispers] At school, our teacher teaches us how to whisper.',
 'N2': '[amused] Even our school bell rings very, very softly.',
 'N3': '[amused] And our bus? It tiptoes too. On big, fluffy socks.',
 'N4': '[amused] At birthday parties, we sing happy birthday... inside our heads.',
 'N5': '[playful] Nobody claps. We just wiggle our fingers. Like this.',
 '07': '[amused] The mayor sneezes into a pillow. Inside another pillow.',
 '08': '[surprised] But yesterday, I got the hiccups. Really big ones. Hic!',
 'N6': '[nervous] I tried to hold them in. Hic! That made them bigger.',
 '09': '[mysterious] And the giant opened one eye.',
 'N7': '[surprised] The counter in the market jumped from thirty-six thousand five hundred... to zero.',
 '10': '[slowly] It looked left. It looked right. [surprised] It looked at me.',
 'W2': '[surprised] Wait... why me?',
 '11': '[whispers] Everybody screamed. Very, very quietly.',
 '12': '[curious] Then his huge finger came closer. And closer. And closer!',
 '13': '[laughs] And he tickled my tummy. My hiccups were gone!',
 '14': '[softly] "Sorry," I whispered. "Did I wake you up?"',
 '15': '[gentle] "No," he said. "I was never asleep."',
 'N8': "[softly] In our classroom, there's an old painting. Him, and a little blue bird.",
 '16': '[softly] "Long ago, a little bird built her nest in my hand. I didn\'t want to break it. So I sat very still."',
 '17': '[softly] "Then came a house. Then a school. Then you."',
 '18': '[warmly] A hundred years. He never moved. Because of us.',
 '19': '[curious] So we asked him, "What do you miss the most?"',
 '20': '[gentle] "Waving," he said.',
 'W3': '[amused] Waving? Really?',
 'N9': "[thoughtful] For a hundred years, he couldn't wave. Not even once.",
 '21': '[determined] So that night, the whole town held on tight.',
 '22': '[awed] And for the first time in a hundred years, the giant waved.',
 'N10': '[joyful] And we waved back. Every one of us.',
 '23': '[awed] And far away, behind the mountains... somebody waved back.'}
SPLIT = {}
# where every shot starts (film seconds, set to the recording)
CUTS = [('1', 0.), ('2', 2.05), ('3', 3.95), ('4', 5.95), ('5', 8.10), ('6', 11.65), ('7', 12.75), ('8', 14.70), ('9', 16.72), ('10', 18.70), ('11', 20.62), ('12', 22.60), ('13', 24.75), ('14', 26.20), ('15', 28.05), ('16', 29.95), ('17', 31.45), ('18', 34.00), ('19', 37.10),
        ('20', 39.35), ('21', 41.45), ('22', 43.45), ('23', 45.18), ('24', 48.45), ('25', 50.10), ('26', 51.55), ('27', 53.30), ('28', 55.20), ('29', 57.20), ('30', 58.50), ('31', 61.10), ('32', 64.20), ('33', 66.60), ('34', 68.75), ('35', 69.95), ('36', 71.00), ('37', 73.05), ('38', 74.90),
        ('39', 77.25), ('39b', 79.75), ('40', 81.55), ('41', 83.55), ('42', 85.00), ('43', 87.10), ('43b', 89.05), ('44', 91.15), ('44b', 92.75), ('45', 94.35), ('46', 96.55), ('47', 98.25), ('48', 100.10), ('49', 102.75), ('50', 104.95), ('51', 107.20), ('52', 109.70), ('53', 113.05), ('54', 115.10), ('55', 116.60),
        ('56', 118.60), ('57', 120.05), ('58', 121.70), ('59', 123.55), ('60', 125.75), ('61', 127.85), ('62', 130.00), ('63', 131.60), ('64', 133.25), ('65', 135.65), ('66', 138.50), ('67', 139.95), ('68', 142.00), ('69', 143.70), ('70', 145.25)]
# music level over time (1 = 13 dB under the voice): silences, quiet memory, full at the waving
def _env(*Q):
    P = [(0., 1.)]
    for a, b, g, fa, fb, nx in Q: P += [(a, P[-1][1]), (a + fa, g), (b, g), (b + fb, nx)]
    return P + [(200., P[-1][1])]
MUSENV = _env((10.70, 11.65, 0., .10, .5, .8), (52.35, 52.75, .35, .15, .3, 1.), (56.50, 57.05, .1, .05, .4, 1.), (58.57, 59.25, 0., .04, .6, .8), (60.80, 62.95, 0., .25, .6, .55), (67.62, 68.45, 0., .05, .5, .9), (73.00, 75.30, 0., .25, .9, .8), (77.25, 79.40, 1.15, .1, .2, .6),
              (87.30, 90.90, 1.35, .25, .6, .55), (94.35, 98.00, .30, .8, .8, .6), (102.75, 117.50, .42, .8, 1.5, 1.), (121.45, 122.00, .1, .2, .7, .9), (130.00, 135.30, .75, .5, .5, .85), (136.55, 141.20, 1.95, .25, 1.4, .8), (143.45, 145.25, 0., .55, 1.2, 1.25))
