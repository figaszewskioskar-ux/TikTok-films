"""Episode 1 script. (id, narrator line, silence before, silence after)"""
TITLE = 'In This Town, Umbrellas Only Open for Two'
LINES = [
 ('01', "In this town, umbrellas only open for two.", .03, .22),
 ('02', "Two hands on the handle, and... pop!", .05, .80),
 ('03', "Only one hand? You get soaked.", .05, .75),
 ('04', "Nia just got a brand-new umbrella.", .10, .25),
 ('05', "And she wanted it all to herself.", .05, .35),
 ('06', "Grandpa Otto needed a partner, too. But he was too proud to ask.", .05, .35),
 ('07', "Then the sky went... boom!", .10, .75),
 ('08', "Nia pulled.", .10, .85),
 ('09', "Nia pushed.", .05, .85),
 ('10', "She even said please.", .05, .80),
 ('11', "She tried Biscotti. But wings don't count.", .10, .50),
 ('12', "So she made a friend out of a mop.", .10, .50),
 ('13', "The umbrella was not fooled.", .10, .95),
 ('14', "The rain got worse. Much worse.", .10, .40),
 ('15', "Everybody ran home, two by two.", .05, .75),
 ('16', "And Nia was all alone.", .25, .95),
 ('17', "Then she saw Mr. Crank, the grumpiest man in town.", .15, .45),
 ('18', "His umbrella had not opened in ten years.", .10, .45),
 ('19', "Because nobody ever took the other side.", .25, .95),
 ('20', "So Nia dropped her umbrella, and held out her hand.", .15, .45),
 ('21', "\"Wanna share?\"", .15, .55),
 ('22', "Mr. Crank grumbled. Mr. Crank sniffled. And then...", .10, .55),
 ('23', "Pop!", .05, 1.75),
 ('24', "Nobody had ever seen him smile before.", .05, .85),
 ('25', "Even Grandpa gave up. \"Fine! Will somebody please help me?\"", .10, .80),
 ('26', "Pop! Pop! Pop! Soon the whole square walked two by two.", .10, .50),
 ('27', "Even Biscotti found a partner.", .10, .85),
 ('28', "The worm was a little nervous.", .10, 1.95),
]
# respellings for the local voice only (subtitles keep the real names)
SAY = {'Nia': 'Neeya', 'Biscotti': 'Biscottee', 'So Nia': 'So, Neeya'}
def MUSIC(c): return c['16']['a'], c['23']['v'] + .03, 0                       # sad part starts, big pop
def RAIN(c): return [(0, c['04']['a'], 1.), (c['07']['words'][-1][1] + .15, c['26']['a'] + 1.6, 1.), (c['26']['a'] + 1.6, 999, .35)]
STILLS = [   # file, film time, lettering: text, size, y, colour, box
 ('EPISODE_01_COVER.png', 61.75, [('IN THIS TOWN...', 92, 1330, '#2a1b2c', '#ffd93b'), ('UMBRELLAS ONLY', 124, 1462, '#ffffff', None), ('OPEN FOR TWO', 140, 1592, '#ffd93b', None)]),
 ('EPISODE_01_STORY.png', .9, [('NEW EPISODE', 96, 330, '#2a1b2c', '#ffd93b'), ("Why won't it open?!", 104, 1330, '#ffffff', None)])]
