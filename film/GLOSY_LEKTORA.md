# Głosy i ustawienia lektora (ten sam schemat na każdym koncie ElevenLabs)

Model: `eleven_v3`, język `pl`. Ustawienia: lektor `stability 0.4, similarity_boost 0.85`; postacie `stability 0.5, similarity_boost 0.8`.

| Rola | Głos (nazwa w bibliotece) | voice_id | public_owner_id |
|---|---|---|---|
| lektor (Victor) | Victor - Warm & Engaging Narrator | `eodmrbuYw8DsHyDR5b6f` | `1043d4f9fea830ee8f9a2bb1803bfed8bf2c09f9b4584e4d0db7ff100b2ff401` |
| kuba (chłopiec) | Konwersacyjny kAImil | `mr1ubFaLs5xVrh1EqWtc` | `a043df56b11c6b0a1fb2683f1f9c8f37e83ef156a808a1e1fb83a88f8a02b8ad` |
| babcia | Babcia Bożenka | `6qkrzTbAj75WW5U8X5mB` | `0471683625633f757030fac65cc0aff4f241d16be9add2dbace36120760eb163` |
| mama | Alice - Clear, Engaging Educator (premade) | `Xb7hH8MSUJpSbSDYk0k2` | — (wbudowany, jest na każdym koncie) |
| złoczyńca / Ksawery | Ksawery lektor grozy | `bX8ZXtFbQtanSpI1KPZ1` | `c70c0c7a0d16e77e5940f2b254a4aa68e89b16ddbae083f650cfd317f7675028` |

Filtry (ffmpeg, `VFILTER` w config.py):
- lektor: `highpass=f=70,acompressor=threshold=-20dB:ratio=2.5,aecho=0.5:0.3:35:0.08`, tempo 1.08
- złoczyńca (`on`): `asetrate=48000*0.88,aresample=48000,atempo=1.08,highpass=f=90,acompressor=threshold=-24dB:ratio=3,aecho=0.6:0.4:60:0.22`, głośność `VGAIN = {'on': 2.2}`
- głos „zza drzwi / z ciemności” (`kuba2`, `babcia2`): ten sam głos postaci + `highpass, lowpass, aecho`
- babcia tempo 1.03

## Nowe konto ElevenLabs
1. Klucz API nowego konta wpisać w ustawieniach środowiska „Default” → Network secrets → `api.elevenlabs.io` (nagłówek `xi-api-key`). Nie na czacie.
2. Uruchomić `python3 film/glosy_konto.py` – sprawdza, czy konto ma wszystkie głosy, a brakujące dodaje z biblioteki (te same voice_id, więc config.py się nie zmienia).
