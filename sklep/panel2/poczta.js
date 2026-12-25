// ---- połączenie z Gmailem: hasło aplikacji sprawdza i zapisuje w sejfie bazy funkcja „mail” ----
const doGoogle = u => 'https://accounts.google.com/AccountChooser?Email=' + encodeURIComponent(KONTO) + '&continue=' + encodeURIComponent(u);
$('gm1').href = doGoogle('https://myaccount.google.com/signinoptions/twosv'); $('gm2').href = doGoogle('https://myaccount.google.com/apppasswords');
// S.gmail: undefined = jeszcze nie wiadomo (karty nie pokazujemy), true = połączony, false = trzeba połączyć. Kartę chowa też widok() przy zmianie zakładki.
const poczta = ok => { S.gmail = ok; $('gma').hidden = ok || S.widok === 'ruch'; $('gmo').hidden = !ok; };
const stanPoczty = (proba = 0) => zlecenie('/functions/v1/mail', { co: 'stan' }).then(r => poczta(r.polaczony === true)).catch(() => { if (proba < 2 && ses) setTimeout(() => stanPoczty(proba + 1), 4000); });
$('gmf').addEventListener('submit', async e => {
  e.preventDefault(); const b = $('gmb'), pole = $('gmh'), h = pole.value.toLowerCase().replace(/[^a-z0-9]/g, ''), mowa = t => { $('gme').textContent = t; $('gme').hidden = !t; };
  if (b.disabled) return; if (!h) return mowa('Wklej hasło z Google.'); if (!/^[a-z]{16}$/.test(h)) return mowa(`To nie jest hasło z kroku 2. Tamto ma 16 liter i żadnych cyfr${/\d/.test(h) ? ', a w tym są cyfry' : `, a to ma ${h.length}`}.`);
  b.disabled = true; b.textContent = 'Sprawdzam…'; mowa('');
  const T = tresc(true, 15, S.dane?.cena || 49.5);
  try { await zlecenie('/functions/v1/mail', { co: 'polacz', haslo: h, temat: 'Próba: tak wygląda Twój e-mail do klienta', tekst: tekst(T, SKLEPU), html: listHtml(T, SKLEPU, 'cid:baner'), obraz: T.ob }); pole.value = ''; poczta(true); info(''); znak('Gmail połączony. Próbny e-mail jest w Twojej skrzynce.'); }
  catch (x) { mowa(/zle_haslo/.test(x.message) ? 'Google nie przyjął tego hasła. Sprawdź, czy powstało na koncie protokolocaleni@gmail.com, i utwórz nowe.' : /zly_ksztalt/.test(x.message) ? 'To nie jest hasło z kroku 2. Tamto ma 16 liter.' : 'Nie udało się połączyć. Spróbuj za chwilę. (' + x.message + ')'); }
  b.disabled = false; b.textContent = 'Połącz';
});
