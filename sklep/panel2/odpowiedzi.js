// zgoda albo odmowa zapisuje się od razu, a funkcja „mail” wysyła ładny e-mail z Twojego Gmaila; gdy się nie uda, zostaje przycisk „Wyślij e-mail”
const WAR = '68293664309639', linkKupna = kod => `https://protokolocaleni.online/cart/${WAR}:1?discount=${encodeURIComponent(kod)}`;
const list = x => tresc(x.st === 'ok', x.cena, S.dane.cena, new Date(x.utworzona).toLocaleDateString('pl-PL', { day: 'numeric', month: 'long' })), celListu = x => x.st === 'ok' ? linkKupna(x.kod) : SKLEPU;
function stopka(x) {
  if (S.leci.has(x.id)) return `<div class="sta"><span>${ik('zegar')}Wysyłam e-mail…</span></div>`;
  if (x.st === 'auto') return `<div class="sta"><span class="ok">${ik('tak')}Zgoda od razu, dostał link do zapłaty</span></div>`;
  if (x.st === 'bez') return `<div class="sta"><span>${ik('zegar')}Wpisał cenę, ale nie zostawił e-maila</span></div>`;
  if (x.st === 'nowa') return `<div class="dwa"><button class="p" type="button" data-tak="${x.id}">${ik('tak')}Akceptuję</button><button class="p nie" type="button" data-nie="${x.id}">${ik('nie')}Nie akceptuję</button></div>`;
  const st = `<span class="${x.st}">${ik(x.st === 'ok' ? 'tak' : 'nie')}${x.st === 'ok' ? 'Zgoda' : 'Odmowa'}${x.wyslane ? ', e-mail wysłany' : ''}</span>`;
  if (!x.wyslane) return `<div class="kro"><div class="sta">${st}</div><button class="p" type="button" data-wys="${x.id}">${ik('mail')}Wyślij e-mail</button></div>`;
  return `<div class="sta">${st}<button type="button" data-wys="${x.id}">Wyślij jeszcze raz</button>${x.st === 'zl' ? `<button type="button" data-tak="${x.id}">Jednak akceptuję</button>` : ''}</div>`;
}
async function wyslijList(x, ponow = false) {
  const T = list(x);
  try { const r = await zlecenie('/functions/v1/mail', { id: x.id, ponow, temat: T.temat, tekst: tekst(T, celListu(x)), html: listHtml(T, celListu(x), 'cid:baner'), obraz: T.ob }); (znajdz(x.id) || x).wyslane = r.wyslane; znak(r.juz ? 'Ten e-mail był już wysłany.' : 'E-mail wysłany.'); }
  catch (e) { $('to').hidden = true; if (/brak_hasla|zle_haslo/.test(e.message)) poczta(false); info(/brak_hasla/.test(e.message) ? 'Zapisane. E-mail czeka, bo Gmail nie jest jeszcze połączony. Połącz go poniżej, a potem kliknij „Wyślij e-mail”.' : /zle_haslo/.test(e.message) ? 'Zapisane, ale Google odrzucił hasło panelu. Połącz Gmaila jeszcze raz poniżej.' : `Odpowiedź zapisana, ale nie ma pewności, czy e-mail wyszedł. Zajrzyj do Wysłanych w Gmailu. (${e.message})`); }
}
const znajdz = id => S.dane?.oferty.find(x => String(x.id) === String(id));
function znak(t, cofnij) { $('tot').textContent = t; $('cof').hidden = !cofnij; $('to').hidden = false; clearTimeout(znak.t); if (!cofnij) znak.t = setTimeout(() => $('to').hidden = true, 5000); }
let stop = null; $('cof').onclick = () => stop?.();
// 5 sekund na „Cofnij”, zanim cokolwiek się zapisze i wyjdzie do klienta
const odlicz = napis => new Promise(gotowe => { let n = 5; const z = () => znak(`${napis} za ${n} s`, true), t = setInterval(() => { if (--n) z(); else kon(true); }, 1000), kon = w => { clearInterval(t); stop = null; gotowe(w); }; stop = () => kon(false); z(); });
async function odpowiedz(x, tak) {
  if (!x || S.leci.size) return; S.leci.add(x.id); info(''); lista();
  if (!await odlicz(`${tak ? 'Zgoda' : 'Odmowa'} na ${zl(x.cena)}: e-mail wyjdzie`)) { S.leci.delete(x.id); znak('Cofnięte. Nic nie wysłano.'); return lista(); }
  znak('Wysyłam…');
  try { const r = await funkcja('po_odpowiedz', { i: x.id, tak }), y = znajdz(x.id) || x; y.st = r.st; y.kod = r.kod; y.wyslane = r.wyslane; if (!y.wyslane) await wyslijList(y); }
  catch (e) { $('to').hidden = true; info(/skonczyly sie kody/.test(e.message) ? `Skończyły się kody na ${zl(x.cena)}. Trzeba dorobić nowe.` : `${x.mail}: nie zapisano. ${e.message}`); }
  S.leci.delete(x.id); lista();
}
$('ol').addEventListener('click', e => {
  const b = e.target.closest('[data-tak],[data-nie]'), w = e.target.closest('[data-wys]');
  if (w) { const x = znajdz(w.dataset.wys); if (!x || S.leci.size) return; S.leci.add(x.id); info(''); lista(); return void wyslijList(x, !!x.wyslane).finally(() => { S.leci.delete(x.id); lista(); }); }
  if (b) odpowiedz(znajdz(b.dataset.tak || b.dataset.nie), !!b.dataset.tak);
});

// próba własna: czat na stronie pamięta w przeglądarce, że cena już padła
$('prb').addEventListener('click', () => { try { ['w2cena', 'w2plac'].forEach(k => localStorage.removeItem(k)); } catch (e) {} location.href = '/'; });
