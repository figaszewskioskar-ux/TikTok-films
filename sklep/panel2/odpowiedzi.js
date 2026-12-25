// zgoda albo odmowa zapisuje się od razu; e-mail wychodzi z Twojego Gmaila po stuknięciu w gotową wiadomość
const WAR = '68293664309639', linkKupna = kod => `https://protokolocaleni.online/cart/${WAR}:1?discount=${encodeURIComponent(kod)}`;
const wiadomosc = x => { const tak = x.st === 'ok', T = tresc(tak, x.cena, S.dane.cena); return `mailto:${encodeURIComponent(x.mail)}?subject=${encodeURIComponent(T.temat)}&body=${encodeURIComponent(tekst(T, tak ? linkKupna(x.kod) : SKLEPU).replace(/\n/g, '\r\n'))}`; };
function stopka(x) {
  if (S.leci.has(x.id)) return `<div class="sta"><span>${ik('zegar')}Zapisuję…</span></div>`;
  if (x.st === 'nowa') return `<div class="dwa"><button class="p" type="button" data-tak="${x.id}">${ik('tak')}Akceptuję</button><button class="p nie" type="button" data-nie="${x.id}">${ik('nie')}Nie akceptuję</button></div>`;
  const st = `<span class="${x.st}">${ik(x.st === 'ok' ? 'tak' : 'nie')}${x.st === 'ok' ? 'Zgoda' : 'Odmowa'}${x.wyslane ? ', e-mail otwarty' : ''}</span>`, m = esc(wiadomosc(x));
  if (!x.wyslane) return `<div class="kro"><div class="sta">${st}</div><a class="p" data-mail="${x.id}" href="${m}">${ik('mail')}Otwórz gotowy e-mail</a><p>Sprawdź i kliknij „Wyślij” w Gmailu.</p></div>`;
  return `<div class="sta">${st}<a data-mail="${x.id}" href="${m}">Otwórz e-mail ponownie</a>${x.st === 'zl' ? `<button type="button" data-tak="${x.id}">Jednak akceptuję</button>` : ''}</div>`;
}
const znajdz = id => S.dane?.oferty.find(x => String(x.id) === String(id));
async function odpowiedz(x, tak) {
  if (!x || S.leci.has(x.id)) return; S.leci.add(x.id); info(''); lista();
  try { const r = await funkcja('po_odpowiedz', { i: x.id, tak }), y = znajdz(x.id) || x; y.st = r.st; y.kod = r.kod; y.wyslane = r.wyslane; S.swieze = x.id; }
  catch (e) { info(/skonczyly sie kody/.test(e.message) ? `Skończyły się kody na ${zl(x.cena)}. Napisz do mnie w rozmowie, dorobię nowe.` : `${x.mail}: nie zapisano. ${e.message}`); }
  S.leci.delete(x.id); lista();
}
$('ol').addEventListener('click', e => {
  const m = e.target.closest('[data-mail]'), b = e.target.closest('[data-tak],[data-nie]');
  if (m) { const x = znajdz(m.dataset.mail); if (x && !x.wyslane) funkcja('po_wyslane', { i: x.id }).then(() => { x.wyslane = new Date().toISOString(); setTimeout(lista, 1200); }).catch(() => info('Nie zapisano, że e-mail został otwarty. Odśwież panel.')); }
  else if (b) odpowiedz(znajdz(b.dataset.tak || b.dataset.nie), !!b.dataset.tak);
});
