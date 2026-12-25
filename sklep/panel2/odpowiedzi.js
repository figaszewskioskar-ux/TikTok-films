// zgoda albo odmowa zapisuje się od razu, a funkcja „mail” wysyła ładny e-mail z Twojego Gmaila; gdy się nie uda, zostaje gotowa wiadomość do ręcznego wysłania
const WAR = '68293664309639', linkKupna = kod => `https://protokolocaleni.online/cart/${WAR}:1?discount=${encodeURIComponent(kod)}`;
const list = x => tresc(x.st === 'ok', x.cena, S.dane.cena, new Date(x.utworzona).toLocaleDateString('pl-PL', { day: 'numeric', month: 'long' })), celListu = x => x.st === 'ok' ? linkKupna(x.kod) : SKLEPU;
const wiadomosc = x => { const T = list(x); return `mailto:${encodeURIComponent(x.mail)}?subject=${encodeURIComponent(T.temat)}&body=${encodeURIComponent(tekst(T, celListu(x)).replace(/\n/g, '\r\n'))}`; };
function stopka(x) {
  if (S.leci.has(x.id)) return `<div class="sta"><span>${ik('zegar')}Wysyłam e-mail…</span></div>`;
  if (x.st === 'nowa') return `<div class="dwa"><button class="p" type="button" data-tak="${x.id}">${ik('tak')}Akceptuję</button><button class="p nie" type="button" data-nie="${x.id}">${ik('nie')}Nie akceptuję</button></div>`;
  const st = `<span class="${x.st}">${ik(x.st === 'ok' ? 'tak' : 'nie')}${x.st === 'ok' ? 'Zgoda' : 'Odmowa'}${x.wyslane ? ', e-mail wysłany' : ''}</span>`, m = esc(wiadomosc(x));
  if (!x.wyslane) return `<div class="kro"><div class="sta">${st}</div><button class="p" type="button" data-wys="${x.id}">${ik('mail')}Wyślij e-mail</button><a data-mail="${x.id}" href="${m}">Wyślij ręcznie z Gmaila</a></div>`;
  return `<div class="sta">${st}<button type="button" data-wys="${x.id}">Wyślij jeszcze raz</button>${x.st === 'zl' ? `<button type="button" data-tak="${x.id}">Jednak akceptuję</button>` : ''}</div>`;
}
async function wyslijList(x, ponow = false) {
  const T = list(x);
  try { const r = await zlecenie('/functions/v1/mail', { id: x.id, ponow, temat: T.temat, tekst: tekst(T, celListu(x)), html: listHtml(T, celListu(x), 'cid:baner'), obraz: T.ob }); (znajdz(x.id) || x).wyslane = r.wyslane; znak(r.juz ? 'Ten e-mail był już wysłany.' : 'E-mail wysłany.'); }
  catch (e) { $('to').hidden = true; info(/zly_ksztalt/.test(e.message) ? 'Odpowiedź zapisana, ale zapisane hasło nie jest hasłem aplikacji Google. Powinno mieć 16 małych liter, bez cyfr. To nie jest zwykłe hasło do Gmaila.' : /brak_hasla/.test(e.message) ? 'Odpowiedź zapisana, ale e-mail nie wyszedł: panel nie ma jeszcze hasła aplikacji Gmail. Na razie użyj „Wyślij ręcznie z Gmaila”.' : /zle_haslo/.test(e.message) ? 'Odpowiedź zapisana, ale Gmail odrzucił hasło aplikacji. Wygląda jak hasło aplikacji, ale jest z innego konta albo już nieważne. Utwórz nowe na protokolocaleni@gmail.com.' : `Odpowiedź zapisana, ale nie ma pewności, czy e-mail wyszedł. Zajrzyj do Wysłanych w Gmailu. (${e.message})`); }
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
  const m = e.target.closest('[data-mail]'), b = e.target.closest('[data-tak],[data-nie]'), w = e.target.closest('[data-wys]');
  if (w) { const x = znajdz(w.dataset.wys); if (!x || S.leci.size) return; S.leci.add(x.id); info(''); lista(); return void wyslijList(x, !!x.wyslane).finally(() => { S.leci.delete(x.id); lista(); }); }
  if (m) { const x = znajdz(m.dataset.mail); if (x && !x.wyslane) funkcja('po_wyslane', { i: x.id }).then(() => { x.wyslane = new Date().toISOString(); setTimeout(lista, 1200); }).catch(() => info('Nie zapisano, że e-mail został otwarty. Odśwież panel.')); }
  else if (b) odpowiedz(znajdz(b.dataset.tak || b.dataset.nie), !!b.dataset.tak);
});

// próba własna: czat na stronie pamięta w przeglądarce, że cena już padła
$('prb').addEventListener('click', () => { try { ['w2cena', 'w2plac'].forEach(k => localStorage.removeItem(k)); } catch (e) {} location.href = '/'; });
