"""Monitoring 24/7, odc. 2 „Rower”: Halina sama w oknie, mówi prosto do widza. (nr, kto, napis, tekst do nagrania z emocjami)"""
_o = '[hoarse raspy old woman, '
K = [
 ('01', 'H', 'Ej! Ty z telefonem! Nie przewijaj, bo ja cię widzę!', _o + 'shouting at a stranger, fast] EJ! Ty z TELEFONEM! Nie przewijaj, bo ja cię WIDZĘ!'),
 ('02', 'H', 'Siadaj. Rower sam jedzie po podwórku. BEZ CZŁOWIEKA!', '[bossy] Siadaj. [conspiratorial, fast] Rower SAM jedzie po podwórku. [screaming, voice cracking] BEZ CZŁOWIEKA!!!'),
 ('03', 'H', 'Duchy? Jakie duchy. Patrz za śmietnik. Kij od szczotki go pcha!', '[scoffs] Duchy? Jakie duchy. [fast] Patrz za śmietnik. [outraged] KIJ od SZCZOTKI go pcha!'),
 ('04', 'H', 'To rower tego Mariusza spod trójki. Nowiutki. Jak Gierek był nowiutki.', '[gossiping, fast] To rower tego Mariusza spod trójki. Nowiutki. [sarcastic] Jak GIEREK był nowiutki.'),
 ('05', 'H', 'Widzisz te nogi za śmietnikiem? Ja też. Lornetka nie kłamie.', '[suspicious] Widzisz te NOGI za śmietnikiem? Ja też. [proud] Lornetka nie kłamie.'),
 ('06', 'H', 'Czekaj, czekaj... wsiada na niego ksiądz. KSIĄDZ!', '[excited] Czekaj, czekaj... wsiada na niego ksiądz. [shrieking in disbelief] KSIĄDZ!!!'),
 ('07', 'H', 'Nie patrz tak. Ja tego nie wymyśliłam, ja to tylko wszystkim powiem.', _o + 'offended, fast] Nie patrz tak. Ja tego nie WYMYŚLIŁAM, [sly] ja to tylko wszystkim powiem.'),
 ('08', 'H', 'O, ksiądz spadł. Bo koło było na słowo honoru.', '[deadpan] O, ksiądz spadł. Bo koło było na słowo honoru.'),
 ('09', 'H', 'A teraz bierze go matka Mariusza. W garnku na głowie! Po ziemniaki!', '[gleeful, fast] A teraz bierze go MATKA Mariusza. [yelling] W GARNKU na głowie! Po ZIEMNIAKI!'),
 ('10', 'H', 'Ty się śmiejesz? To się śmiej ciszej, bo cały blok śpi.', '[sharp] Ty się śmiejesz? [yelling] To się śmiej CISZEJ, bo cały blok ŚPI!'),
 ('11', 'H', 'Moment. Matka wraca bez roweru. Bez ziemniaków. I bez garnka.', '[suspicious] Moment. Matka wraca bez roweru. Bez ziemniaków. I bez garnka.'),
 ('12', 'H', 'Kto teraz jedzie? W moim garnku?! Z moją pelargonią?!', _o + 'suspicious] Kto teraz jedzie? [outraged] W MOIM garnku?! [screeching] Z MOJĄ PELARGONIĄ?!'),
 ('13', 'H', 'I z walizką...', '[voice sinking, stunned] I z walizką...'),
 ('14', 'H', 'To jest mój stary.', '[quiet, flat, devastated] To jest mój stary.'),
 ('15', 'H', 'ZDZISIEK! K***a! A emerytura?!', '[screaming at the top of her lungs, voice cracking] ZDZISIEK!!! KURWA!!! A EMERYTURA?!'),
 ('16', 'H', 'Pięćdziesiąt trzy lata. Na rowerze sąsiada.', '[hoarse whisper, hurt] Pięćdziesiąt trzy lata. Na rowerze sąsiada.'),
 ('17', 'H', 'Ty! Widziałeś, w którą stronę skręcił? Pisz w komentarzu. Tylko szybko, bo ma moje klucze!', '[shouting, fast] TY! Widziałeś, w którą stronę skręcił?! Pisz w komentarzu. [panicking] Tylko SZYBKO, bo ma moje KLUCZE!'),
]
# nowe otwarcie i zakończenie (stawka: pieniądze na pogrzeb), zastępują 01–03, 15 i 17
K += [
 ('N1', 'H', 'To moja stówa.', _o + 'very quiet, deadly serious, slow] To moja... stówa.'),
 ('N2', 'H', 'A tam jedzie reszta. Czterdzieści tysięcy. Na MÓJ POGRZEB!', '[low, tense, fast] A tam jedzie RESZTA. [bitter] Czterdzieści TYSIĘCY. [screaming, voice cracking] Na MÓJ POGRZEB!!!'),
 ('N3', 'H', 'Za minutę autobus do Ciechocinka. Jak on wsiądzie, chowają mnie w kartonie!', '[urgent, fast] Za MINUTĘ autobus do Ciechocinka. [outraged] Jak on WSIĄDZIE, [screaming] chowają mnie w KARTONIE!!!'),
 ('N5', 'H', 'ZDZISIEK! K***a! A mój pogrzeb?!', _o + 'screaming at the top of her lungs, voice cracking] ZDZISIEK!!! KURWA!!! A MÓJ POGRZEB?!'),
 ('N7', 'H', 'Wsiadł czy nie wsiadł? Pisz, bo ja nie patrzę!', '[panicking, fast] Wsiadł czy NIE wsiadł?! [yelling] PISZ, bo ja nie PATRZĘ!'),
]
LISTA = ['N1', 'N2', 'N3', '04', '05', '06', '07', '08', '09', '10', '11', '12', '13', '14', 'N5', '16', 'N7']   # kolejność w filmie
SC = dict(D=['N1', 'N2', 'N3'], E=['N5', 'N7'], A=['01', '02', '03', '04', '05', '06'], B=['07', '08', '09', '10', '11'], C=['12', '13', '14', '15', '16', '17'])
