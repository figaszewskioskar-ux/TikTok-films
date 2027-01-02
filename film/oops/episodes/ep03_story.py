"""Episode 3 (the giant), told by Milo"""
TITLE = 'In This Town, We All Live On A Sleeping Giant'
LINES = [('01', "In this town, we all live on a sleeping giant.", .03, .15), ('02', "And we have only one rule. Never, ever wake him up.", .05, .20), ('03', "But yesterday... he opened one eye.", .05, .30),
 ('04', "I'm Milo. My house is on his shoulder. Best view ever!", .05, .20), ('05', "When he breathes in, we all go up. When he breathes out, we go down. My soup hates it.", .05, .25),
 ('06', "So we whisper. We wear socks on our shoes.", .05, .20), ('07', "The mayor sneezes into a pillow. Inside another pillow.", .05, .30),
 ('08', "But yesterday, I got the hiccups. Really big ones. Hic!", .05, .45), ('09', "And the giant opened one eye.", .05, .45), ('10', "It looked left. It looked right. It looked at me.", .05, .40), ('11', "Everybody screamed. Very, very quietly.", .05, .50),
 ('12', "Then his huge finger came closer. And closer. And closer!", .05, .35), ('13', "And he tickled my tummy. My hiccups were gone!", .05, .40),
 ('14', "\"Sorry,\" I whispered. \"Did I wake you up?\"", .05, .30), ('15', "\"No,\" he said. \"I was never asleep.\"", .10, .50),
 ('16', "\"Long ago, a little bird built her nest in my hand. I didn't want to break it. So I sat very still.\"", .05, .35), ('17', "\"Then came a house. Then a school. Then you.\"", .05, .50),
 ('18', "A hundred years. He never moved. Because of us.", .10, .55), ('19', "So we asked him, \"What do you miss the most?\"", .05, .30), ('20', "\"Waving,\" he said.", .15, .55),
 ('21', "So that night, the whole town held on tight.", .05, .30), ('22', "And for the first time in a hundred years, the giant waved.", .05, .70), ('23', "And far away, behind the mountains... somebody waved back.", .10, 1.3)]
SAY = {}
def MUSIC(c): return c['15']['a'], c['19']['a'], 0
def RAIN(c): return []
BPM = 92; CAP = dict(MAXN=1, SIZE=88, HI='#e1fd00', EDGE=9, FONT='Montserrat-Black.ttf', POP=.20, BASE=1190); CALM = True; TRACK = 'music/chek_loop.mp3'
GRADE = 1.25; STILLS = []; TEST = [('01', 1.0), ('09', 1.2), ('22', 2.0)]
_T = {'01': '[excited] ', '02': '[whispers] ', '03': '[gasps] ', '04': '[cheerful] ', '05': '[laughs] ', '06': '[whispers] ', '07': '[amused] ', '08': '[nervous] ', '09': '[gasps] ', '10': '[whispers] ', '11': '[excited] ', '12': '[scared] ', '13': '[laughs] ', '14': '[shy] ', '15': '[calm] ', '16': '[warmly] ', '17': '[warmly] ', '18': '[softly] ', '19': '[curious] ', '20': '[sad] ', '21': '[excited] ', '22': '[amazed] ', '23': '[whispers] '}
EXPR = {i: _T[i] + t if i in ('01', '03', '08', '11', '12', '13', '15', '19', '22') else t for i, t, *_ in LINES}
SPLIT = {'02': [6], '03': [2], '04': [2, 8], '05': [8, 14], '06': [4], '07': [5], '08': [6, 9], '10': [3, 6], '11': [2], '12': [6, 8], '13': [6], '14': [3], '16': [10, 17], '17': [4, 7], '18': [3, 6], '23': [6]}   # phrases that must land on the picture
