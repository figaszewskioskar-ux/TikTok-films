"""Kwestie odc. 3 „Paczka”: (id, kto, tekst, napis, przerwa po kwestii w s)."""
K = [
 ('01', 'H', '[shouting, alarmed, clear articulation] Zdzisiek! Kurwa, tam coś siedzi!', 'Zdzisiek! K***a, tam coś siedzi!', .15),
 ('02', 'Z', '[raspy, waking up] Gdzie siedzi? Kto siedzi?', 'Gdzie siedzi? Kto siedzi?', .12),
 ('03', 'H', '[raspy, scared] W paczce! Pod samą klatką! Rusza się!', 'W paczce! Pod samą klatką! Rusza się!', 1.7),
 ('04', 'Z', '[raspy, dreamy] Może z Ameryki. Jak kiedyś.', 'Może z Ameryki. Jak kiedyś.', .15),
 ('05', 'H', '[nostalgic, raspy, clear articulation] O, z Ameryki to były paczki! Kawa, czekolada, dżinsy. I żadna się nie trzęsła!', 'O, z Ameryki to były paczki! Kawa, czekolada, dżinsy. I żadna się nie trzęsła!', .2),
 ('06', 'Z', '[raspy] A może cukier?', 'A może cukier?', .12),
 ('07', 'H', '[raspy, firm] Cukier to był na kartki. Dwa kilo na głowę!', 'Cukier to był na kartki. Dwa kilo na głowę!', .4),
 ('08', 'M', '[surprised, scared] O, paczka… Ona burczy! Maaamo!', 'O, paczka… Ona burczy! Maaamo!', .5),
 ('20', 'Z', '[raspy, slow, clear articulation] Dwudziesta druga trzy. Paczka burczy.', 'Dwudziesta druga trzy. Paczka burczy.', .15),
 ('21', 'H', '[raspy, dry] Burczy, bo głodna. Jak ty.', 'Burczy, bo głodna. Jak ty.', .3),
 ('09', 'H', '[raspy, commanding] Idź sprawdź! Chłop jesteś czy firanka?', 'Idź sprawdź! Chłop jesteś czy firanka?', .5),
 ('10', 'Z', '[whispering, scared] Spokojnie, Zdzisiek. Byłeś w wojsku.', 'Spokojnie, Zdzisiek. Byłeś w wojsku.', .1),
 ('11', 'H', '[raspy, shouting] Chyba kucharzem!', 'Chyba kucharzem!', 2.6),
 ('12', 'A', '[shouting angrily] Mam cię, złodzieju!', 'Mam cię, złodzieju!', .45),
 ('13', 'Z', '[shouting in pain] Ała! Kurwa mać!', 'Ała! K***a mać!', .5),
 ('14', 'A', '[embarrassed] O jeju… pan Zdzisio! A ja myślałam, że złodziej.', 'O jeju… pan Zdzisio! A ja myślałam, że złodziej.', 1.0),
 ('22', 'H', '[laughing, raspy, shouting] Dobrze mu tak! Za tę szynkę!', 'Dobrze mu tak! Za tę szynkę!', 2.2),
 ('15', 'Z', '[raspy, offended] No i co? Kot. Mówiłem, że kot!', 'No i co? Kot. Mówiłem, że kot!', .3),
 ('23', 'M', '[confused] A paczka gdzie?', 'A paczka gdzie?', 2.0),
 ('24', 'Z', '[whispering, amazed] Odleciała…', 'Odleciała…', 1.6),
 ('16', 'P', '[sweet, polite, confident] Dobry wieczór, sąsiadko.', 'Dobry wieczór, sąsiadko.', .8),
 ('17', 'H', '[whispering, shocked, raspy] Zdzisiek… mamy konkurencję.', 'Zdzisiek… mamy konkurencję.', .3),
 ('18', 'Z', '[whispering, impressed] I to jaką… dwa razy większą!', 'I to jaką… dwa razy większą!', .3),
 ('19', 'H', '[raspy, proud, firm] Zeszyt! Stara gwardia się nie poddaje!', 'Zeszyt! Stara gwardia się nie poddaje!', .2),
]
WUL = ('kurwa', 'pierdolony')
GLOSY = dict(H=('ny15MOyARAqlafkv8vfE', .5), Z=('o3G3wOQ1hQ513RtGHo6Z', .5), M=('JWUOwsYG4XgR9Od3eeon', .5), K=('mr1ubFaLs5xVrh1EqWtc', .5), P=('cgSgspJ2msm6clMCkdW9', .5), A=('3U1eLgixPqHuRDH10Wyb', .0))
WYTNIJ = {}
