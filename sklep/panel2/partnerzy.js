// ---- partnerzy: konta zakłada tylko właściciel, partner loguje się kodem i hasłem na /pages/partner ----
const PST = 'https://protokolocaleni.online/pages/partner', PLI = k => 'https://protokolocaleni.online/?p=' + k, kw = n => lz(+n, 2) + '\u00a0zł', dzp = t => new Date(t).toLocaleDateString('pl-PL', { day: 'numeric', month: 'long' });
let PA = null, WN = [], NOWY = null;
const licznikP = () => { $('lwn').hidden = !WN.length; $('lwn').textContent = WN.length; }, telp = t => t.replace(/(...)(?=.)/g, '$1 ');
setInterval(() => { if (!document.hidden && ses && PA && !document.activeElement?.closest('#paf')) partnerzy(); }, 120000);
document.addEventListener('visibilitychange', () => { if (!document.hidden && ses) partnerzy(); });
const zapro = p => `Hej! Zapraszam Cię do programu partnerskiego Warsztatu Grozy.\n\nTwój link: ${PLI(p.kod)}\nKto z niego wejdzie i kupi, od razu zapisuje się na Twoim koncie. Dostajesz ${p.procent || 50}% ceny, za którą sprzedaliśmy. Wklej ten link do swojego profilu.\n\nOd 50 zł możesz zlecić wypłatę BLIKIEM na telefon.\n\nTwój panel: ${PST}\nNazwa: ${p.kod}\nHasło: ${p.haslo}\n\nHasło jest tylko dla Ciebie, nie przekazuj go nikomu.`;
async function kopiuj(t, ok) { try { await navigator.clipboard.writeText(t); znak(ok); } catch { info('Telefon nie pozwolił skopiować. Przytrzymaj tekst i skopiuj go ręcznie.', true); } }
const kodz = t => t.toLowerCase().replace(/ł/g, 'l').normalize('NFD').replace(/[\u0300-\u036f]/g, '').replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '').slice(0, 30);
async function partnerzy() { try { const d = await funkcja('po_pw_lista', {}); PA = d.partnerzy; WN = d.wnioski; licznikP(); rysujP(); } catch (e) { $('pal').innerHTML = `<p class="brak">${esc(e.message)}</p>`; } }
function rysujP() {
  const s = f => PA.reduce((a, p) => a + f(p.liczby), 0), akt = PA.filter(p => p.aktywny).length;
  $('pas').innerHTML = [['Partnerzy', PA.length], ['Aktywni', akt], ['Zakupy z linków', s(l => +l.zakupy)], ['Wejścia z linków', s(l => +l.wejscia)], ['Do wypłaty razem', kw(s(l => Math.max(0, l.saldo) + +l.czeka))], ['Wypłacone', kw(s(l => +l.wyplacone))]].map(([a, b]) => `<div><small>${a}</small><b>${b}</b></div>`).join('');
  $('wns').textContent = WN.length ? WN.length + ' do wypłaty' : 'nic nie czeka';
  $('wnl').innerHTML = WN.map(w => `<article class="pr"><header><span class="aw">${esc(w.nazwa[0]).toUpperCase()}</span><p>${esc(w.nazwa)}<small>${dzp(w.kiedy)}</small></p><b>${kw(w.kwota)}</b></header>${w.saldo < 0 ? `<p class="wsk"><b>Uwaga:</b> po tym wniosku klient dostał zwrot. Partnerowi należy się o ${kw(-w.saldo)} mniej.</p>` : ''}<button class="tlf" type="button" data-pa="tel" data-id="${w.id}"><span>BLIK na telefon</span><b>${telp(w.telefon)}</b><u>Kopiuj</u></button>${w.uwagi ? `<q>${esc(w.uwagi)}</q>` : ''}<div class="dwa"><button class="p" type="button" data-pa="tak" data-id="${w.id}">Wypłacone</button><button class="p nie" type="button" data-pa="odr" data-id="${w.id}">Odrzuć</button></div></article>`).join('') || '<p class="brak">Gdy partner zleci wypłatę, wniosek pojawi się tutaj. Dostaniesz też e-maila.</p>';
  $('pan').innerHTML = NOWY ? `<div class="pan"><h3>Konto gotowe: ${esc(NOWY.kod)}</h3><p>Hasło widać tylko teraz. Skopiuj zaproszenie i wyślij je tej osobie.</p><pre>${esc(zapro(NOWY))}</pre><div class="dwa"><button class="p" type="button" data-pa="kop">Kopiuj zaproszenie</button><button class="p nie" type="button" data-pa="zam">Zamknij</button></div></div>` : '';
  $('pal').innerHTML = PA.map(p => { const l = p.liczby; return `<article class="pr${p.aktywny ? '' : ' wyl'}"><header><span class="aw">${esc(p.nazwa[0]).toUpperCase()}</span><p>${esc(p.nazwa)}<small>${p.aktywny ? '?p=' + esc(p.kod) : 'wyłączony'}</small></p><b>${kw(l.saldo)}</b></header>
<div class="cele pcl"><div><b>${+l.wejscia}</b>wejść</div><div><b>${+l.zakupy}</b>zakupów</div><div><b>${kw(l.zarobione)}</b>zarobione</div></div>
${p.zakupy.length ? `<ul class="pza">${p.zakupy.map(z => `<li class="${z.zwrot ? 'zwr' : ''}"><span>${dzp(z.kiedy)}, sprzedaż ${kw(z.kwota)}</span><b>${kw(z.prowizja)}</b><button type="button" data-pa="zwr" data-id="${esc(z.zam)}" data-t="${z.zwrot ? '' : 1}">${z.zwrot ? 'Przywróć' : 'Zwrot'}</button></li>`).join('')}</ul>` : ''}
${p.wyplaty.length ? `<ul class="pza">${p.wyplaty.map(w => `<li><span>${dzp(w.zalatwiony)}, ${w.stan === 'wyplacony' ? 'wypłacone' : 'wniosek odrzucony'}</span><b>${kw(w.kwota)}</b></li>`).join('')}</ul>` : ''}
<div class="pma"><button type="button" data-pa="lin" data-id="${p.id}">Kopiuj link</button><button type="button" data-pa="has" data-id="${p.id}">Nowe hasło</button><button type="button" data-pa="sta" data-id="${p.id}">${p.aktywny ? 'Wyłącz konto' : 'Włącz konto'}</button></div></article>`; }).join('') || '<p class="brak">Nie masz jeszcze partnerów. Dodaj pierwszą osobę powyżej.</p>';
}
$('paf').addEventListener('submit', async e => {
  e.preventDefault(); const n = $('pnn').value.trim(), k = kodz($('pnk').value || n), b = $('pnb'); $('pnk').value = k; if (n.length < 1 || k.length < 2) { $('pne').textContent = 'Wpisz nazwę, minimum 2 litery.'; $('pne').hidden = false; return; }
  $('pne').hidden = true; b.disabled = true; try { NOWY = await funkcja('po_pw_nowy', { n, k }); $('paf').reset(); await partnerzy(); $('pan').scrollIntoView({ block: 'center' }); } catch (x) { $('pne').textContent = /zajete/.test(x.message) ? 'Ta nazwa w linku jest już zajęta. Wpisz inną.' : x.message; $('pne').hidden = false; } b.disabled = false;
});
document.addEventListener('click', async e => {
  const b = e.target.closest('[data-pa]'); if (!b) return; const a = b.dataset.pa, p = PA?.find(x => x.id == b.dataset.id);
  if (a === 'kop') return kopiuj(zapro(NOWY), 'Zaproszenie skopiowane'); if (a === 'zam') { NOWY = null; return rysujP(); } if (a === 'tel') return kopiuj(WN.find(w => w.id == b.dataset.id).telefon, 'Numer skopiowany'); if (a === 'lin') return kopiuj(PLI(p.kod), 'Link skopiowany');
  const w = WN.find(x => x.id == b.dataset.id);
  const pyt = { tak: () => `BLIK już wysłany? Zapiszę wypłatę ${kw(w.kwota)} dla: ${w.nazwa}. Numer telefonu zniknie z panelu.`, odr: () => `Odrzucić wniosek: ${w.nazwa}? Kwota ${kw(w.kwota)} wróci na saldo partnera.`, has: () => `Stare hasło przestanie działać. Utworzyć nowe dla: ${p.nazwa}?`, sta: () => p.aktywny ? `Wyłączyć konto: ${p.nazwa}? Link przestanie liczyć, a historia zostanie.` : '', zwr: () => b.dataset.t ? 'Zdjąć prowizję za ten zakup, bo klient dostał zwrot pieniędzy?' : '' }[a]();
  if (pyt && !confirm(pyt)) return; b.disabled = true;
  try {
    if ((a === 'tak' || a === 'odr') && !await funkcja('po_pw_wniosek', { i: w.id, zap: a === 'tak' })) throw new Blad('Ten wniosek jest już załatwiony.', 0); if (a === 'has') NOWY = { ...await funkcja('po_pw_haslo', { i: p.id }), procent: p.procent };
    if (a === 'sta') await funkcja('po_pw_stan', { i: p.id, a: !p.aktywny }); if (a === 'zwr') await funkcja('po_pw_zwrot', { z: b.dataset.id, t: !!b.dataset.t });
    await partnerzy(); if (a === 'has') $('pan').scrollIntoView({ block: 'center' }); else znak('Zapisane');
  } catch (x) { info(x.message, true); partnerzy(); }
});
