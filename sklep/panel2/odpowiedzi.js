// zgoda albo odmowa zapisuje się od razu, a funkcja „mail” wysyła ładny e-mail z Twojego Gmaila; gdy się nie uda, zostaje przycisk „Wyślij e-mail”
const WAR = '68293664309639', linkKupna = kod => `https://protokolocaleni.online/cart/${WAR}:1?discount=${encodeURIComponent(kod)}`;
const list = x => tresc(x.st === 'ok', x.cena, S.dane.cena, new Date(x.utworzona).toLocaleDateString('pl-PL', { day: 'numeric', month: 'long' }), x.st === 'kontra' ? x : null), celListu = x => x.st === 'ok' || x.st === 'kontra' ? linkKupna(x.kod) : SKLEPU;
function stopka(x) {
  if (S.leci.has(x.id)) return `<div class="sta"><span>${ik('zegar')}Wysyłam e-mail…</span></div>`;
  if (x.st === 'auto') return `<div class="sta"><span class="ok">${ik('tak')}Zgoda od razu, dostał link do zapłaty</span></div>`;
  if (x.st === 'bez') return `<div class="sta"><span>${ik('zegar')}Wpisał cenę, ale nie zostawił e-maila</span></div>`;
  if (x.st === 'nowa') return `<div class="dwa"><button class="p" type="button" data-tak="${x.id}">${ik('tak')}Akceptuję</button><button class="p nie" type="button" data-nie="${x.id}">${ik('nie')}Nie akceptuję</button></div>${kontra(x)}`;
  if (x.st === 'kontra') return `<div class="kro"><div class="moj"><small>Twoja odpowiedź</small><b>${zl(x.kontra)}</b>${x.wiad ? `<p>${esc(x.wiad)}</p>` : ''}<small>Klient widzi ją też na stronie</small></div>${x.wyslane ? `<div class="sta"><span class="ok">${ik('tak')}E-mail wysłany</span><button type="button" data-wys="${x.id}">Wyślij jeszcze raz</button></div>` : `<div class="sta"><span class="ok">${ik('tak')}Widzi ją na stronie</span></div><button class="p" type="button" data-wys="${x.id}">${ik('mail')}Wyślij e-mail</button>`}</div>`;
  const st = `<span class="${x.st}">${ik(x.st === 'ok' ? 'tak' : 'nie')}${x.st === 'ok' ? 'Zgoda' : 'Odmowa'}${x.wyslane ? ', e-mail wysłany' : ''}</span>`;
  if (!x.wyslane) return `<div class="kro"><div class="sta">${st}</div><button class="p" type="button" data-wys="${x.id}">${ik('mail')}Wyślij e-mail</button></div>`;
  return `<div class="sta">${st}<button type="button" data-wys="${x.id}">Wyślij jeszcze raz</button>${x.st === 'zl' ? `<button type="button" data-tak="${x.id}">Jednak akceptuję</button>` : ''}</div>${x.st === 'zl' ? kontra(x) : ''}`;
}
// „Odpowiedz ceną”: kwotę wpisuje zawsze właściciel, pole startuje puste
S.ko = null;
const kontra = x => S.ko?.id !== x.id ? `<button class="p kob" type="button" data-ko="${x.id}">${ik('portfel')}Odpowiedz ceną</button>` : `<form class="kof" data-kof="${x.id}"><label>Twoja cena dla tej osoby<span class="kwo"><input name="c" type="text" inputmode="numeric" maxlength="3" autocomplete="off" value="${esc(S.ko.c)}"><i>zł</i></span></label><label>Krótka wiadomość (jeśli chcesz)<textarea name="w" rows="2" maxlength="300">${esc(S.ko.w)}</textarea></label><p class="kob2" role="alert"${S.ko.b ? '' : ' hidden'}>${esc(S.ko.b)}</p><div class="dwa"><button class="p">Wyślij cenę</button><button class="p nie" type="button" data-kon>Anuluj</button></div></form>`;
const koPis = () => { const f = document.querySelector('[data-kof]'); if (f && S.ko) { S.ko.c = f.c.value; S.ko.w = f.w.value; } };
$('ol').addEventListener('input', () => { koPis(); const b = document.querySelector('.kob2'); if (b && S.ko) { b.hidden = true; S.ko.b = ''; } });
$('ol').addEventListener('submit', async e => {
  const f = e.target.closest('[data-kof]'); if (!f) return; e.preventDefault(); koPis(); const x = znajdz(f.dataset.kof), c = /^\d+$/.test(S.ko.c.trim()) ? +S.ko.c : 0; if (!x || S.leci.size) return;
  const blad = t => { S.ko.b = t; lista(); document.querySelector('[data-kof] input')?.focus(); };
  if (!c) return blad('Wpisz kwotę w pełnych złotych.'); if (c <= x.cena) return blad(`Ta osoba daje już ${zl(x.cena)}. Wpisz więcej albo kliknij „Akceptuję”.`); if (c >= S.dane.cena) return blad('To nie mniej niż zwykła cena w sklepie.');
  const w = S.ko.w.trim(), mam = S.ko; S.ko = null; S.leci.add(x.id); info(''); lista();
  if (!await odlicz(`Odpowiedź ${zl(c)}: klient zobaczy ją`)) { S.leci.delete(x.id); S.ko = mam; znak('Cofnięte. Nic nie wysłano.'); return lista(); }
  znak('Wysyłam…');
  try { Object.assign(x, await funkcja('po_kontra', { i: x.id, c, w })); await wyslijList(x); }
  catch (er) { $('to').hidden = true; S.ko = { ...mam, b: /brak kodu/.test(er.message) ? `W sklepie nie ma kodu na ${zl(c)}. Wpisz inną kwotę albo najpierw dodaj kod.` : 'Nie zapisano. ' + er.message }; }
  S.leci.delete(x.id); lista();
});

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
  const b = e.target.closest('[data-tak],[data-nie]'), ko = e.target.closest('[data-ko]'), w = e.target.closest('[data-wys]');
  if (w) { const x = znajdz(w.dataset.wys); if (!x || S.leci.size) return; S.leci.add(x.id); info(''); lista(); return void wyslijList(x, !!x.wyslane).finally(() => { S.leci.delete(x.id); lista(); }); }
  if (ko) { S.ko = { id: znajdz(ko.dataset.ko).id, c: '', w: '', b: '' }; lista(); return document.querySelector('[data-kof] input').focus(); }
  if (e.target.closest('[data-kon]')) { S.ko = null; return lista(); }
  if (b) odpowiedz(znajdz(b.dataset.tak || b.dataset.nie), !!b.dataset.tak);
});

// próba własna: czat na stronie pamięta w przeglądarce, że cena już padła
$('prb').addEventListener('click', () => { try { ['w2cena', 'w2plac'].forEach(k => localStorage.removeItem(k)); } catch (e) {} location.href = '/'; });
