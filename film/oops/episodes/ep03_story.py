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
BPM = 92; CAP = dict(MAXN=1, SIZE=88, HI='#e1fd00', EDGE=9, FONT='Montserrat-Black.ttf', POP=.20, BASE=1427); CALM = True
STILLS = []; TEST = [('01', 1.0), ('09', 1.2), ('22', 2.0)]
