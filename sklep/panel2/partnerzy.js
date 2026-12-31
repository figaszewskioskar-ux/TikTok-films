// ---- partnerzy: konto powstaje tylko z jednorazowego kodu od właściciela (ważny dobę), partner loguje się na /pages/partner ----
const PST = 'https://protokolocaleni.online/pages/partner', PLI = k => 'https://protokolocaleni.online/?p=' + k, kw = n => lz(+n, 2) + '\u00a0zł', dzp = t => new Date(t).toLocaleDateString('pl-PL', { day: 'numeric', month: 'long' });
let PA = null, WN = [], NOWY = null;
const licznikP = () => { $('lwn').hidden = !WN.length; $('lwn').textContent = WN.length; }, telp = t => t.replace(/(...)(?=.)/g, '$1 ');
setInterval(() => { if (!document.hidden && ses && PA) partnerzy(); }, 120000);
document.addEventListener('visibilitychange', () => { if (!document.hidden && ses) partnerzy(); });
let ZAP = null;
const linZ = () => PST + '#kod=' + ZAP.kod;
const zapro = () => `Hej! Zapraszam Cię do programu partnerskiego Warsztatu Grozy. Dostajesz 50% ceny z każdej sprzedaży ze swojego linku, minus opłata za płatność w sklepie. Przy 49,50 zł to 22,91 zł dla Ciebie.

1. Załóż konto: ${linZ()}
Kod: ${ZAP.kod}
Działa raz, przez 24 godziny (do ${new Date(ZAP.wygasa).toLocaleString('pl-PL', { day: 'numeric', month: 'long', hour: '2-digit', minute: '2-digit' })}). Ustaw login, hasło i e-mail.

2. Co znajdziesz w panelu:
• Zacznij tutaj: 6 kroków na start
• Twój link: skopiuj go i wklej do profilu na każdym social media
• Wstawki: pobierz jedną z trzech i dodaj do każdego filmu
• Statystyki: wejścia, zakupy i zarobek
• Zleć wypłatę: mały napis pod saldem, od 50 zł, BLIK na telefon
• Gotowe teksty i zasady: na dole strony

3. Następnym razem zaloguj się tutaj: ${PST}
Nie pamiętasz hasła? Stuknij „Nie pamiętam hasła”, kod przyjdzie na e-mail.`;
const haslop = p => `Nowe hasło do panelu partnera\n\n${PST}\nLogin: ${p.kod}\nHasło: ${p.haslo}`;
setInterval(() => { const c = $('zcz'); if (!c || !ZAP) return; const s = Math.max(0, Math.round((new Date(ZAP.wygasa) - Date.now()) / 1000)); c.textContent = s ? `Wygasa za ${s >= 3600 ? Math.floor(s / 3600) + ' godz. ' + Math.floor(s % 3600 / 60) + ' min' : Math.floor(s / 60) + ':' + String(s % 60).padStart(2, '0')}` : 'Ten kod wygasł. Utwórz nowy.'; if (!s) $('pan').querySelectorAll('.zdz').forEach(x => x.hidden = true); }, 1000);
async function kopiuj(t, ok) { try { await navigator.clipboard.writeText(t); znak(ok); } catch { info('Telefon nie pozwolił skopiować. Przytrzymaj tekst i skopiuj go ręcznie.', true); } }
async function zakupyP() { try { const L = await funkcja('po_sprzedaz', {}); $('zkr').textContent = 'od początku: ' + kw(L.reduce((a, z) => a + (z.stan === 'oplacone' ? +z.kwota : 0), 0)); $('zkl').innerHTML = L.slice(0, 20).map(z => `<li><span>${dzp(z.kiedy)}, ${new Date(z.kiedy).toLocaleTimeString('pl-PL', { hour: '2-digit', minute: '2-digit' })}${z.partner ? '<br>z linku: ' + esc(z.partner) + ', prowizja ' + kw(z.prowizja) : ''}</span><b>${kw(z.kwota)}</b></li>`).join('') || '<li><span>Jeszcze nic.</span></li>'; } catch { } }
async function partnerzy() { zakupyP(); try { const d = await funkcja('po_pw_lista', {}); PA = d.partnerzy; WN = d.wnioski; licznikP(); rysujP(); } catch (e) { $('pal').innerHTML = `<p class="brak">${esc(e.message)}</p>`; } }
function rysujP() {
  const s = f => PA.reduce((a, p) => a + f(p.liczby), 0), akt = PA.filter(p => p.aktywny).length;
  $('pas').innerHTML = [['Partnerzy', PA.length], ['Aktywni', akt], ['Zakupy z linków', s(l => +l.zakupy)], ['Wejścia z linków', s(l => +l.wejscia)], ['Do wypłaty razem', kw(s(l => Math.max(0, l.saldo) + +l.czeka))], ['Wypłacone', kw(s(l => +l.wyplacone))]].map(([a, b]) => `<div><small>${a}</small><b>${b}</b></div>`).join('');
  $('wns').textContent = WN.length ? WN.length + ' do wypłaty' : 'nic nie czeka';
  $('wnl').innerHTML = WN.map(w => `<article class="pr"><header><span class="aw">${esc(w.nazwa[0]).toUpperCase()}</span><p>${esc(w.nazwa)}<small>${dzp(w.kiedy)}</small></p><b>${kw(w.kwota)}</b></header>${w.blokada ? `<p class="wsk"><b>Wypłaty zablokowane.</b> Powód: ${esc(w.blokada)}</p>` : ''}${w.saldo < 0 ? `<p class="wsk"><b>Uwaga:</b> po tym wniosku klient dostał zwrot. Partnerowi należy się o ${kw(-w.saldo)} mniej.</p>` : ''}<button class="tlf" type="button" data-pa="tel" data-id="${w.id}"><span>BLIK na telefon</span><b>${telp(w.telefon)}</b><u>Kopiuj</u></button>${w.uwagi ? `<q>${esc(w.uwagi)}</q>` : ''}<div class="dwa"><button class="p" type="button" data-pa="tak" data-id="${w.id}">Wypłacone</button><button class="p nie" type="button" data-pa="odr" data-id="${w.id}">Odrzuć</button></div></article>`).join('') || '<p class="brak">Gdy partner zleci wypłatę, wniosek pojawi się tutaj. Dostaniesz też e-maila.</p>';
  $('pan').innerHTML = NOWY ? `<div class="pan"><h3>Nowe hasło: ${esc(NOWY.kod)}</h3><p>Hasło widać tylko teraz. Skopiuj je i wyślij tej osobie.</p><pre>${esc(haslop(NOWY))}</pre><div class="dwa"><button class="p" type="button" data-pa="kop">Kopiuj hasło</button><button class="p nie" type="button" data-pa="zam">Zamknij</button></div></div>`
    : ZAP ? `<div class="pan"><small>Kod dla jednej osoby</small><strong class="zkd">${esc(ZAP.kod)}</strong><p id="zcz">Wygasa za 10:00</p><div class="dwa zdz"><button class="p" type="button" data-pa="zws">Kopiuj zaproszenie</button><button class="p nie" type="button" data-pa="zli">Sam link</button></div><small class="zdz">Zaproszenie zawiera link, kod i krótki opis, gdzie co jest w panelu.</small></div>` : '';
  $('pal').innerHTML = PA.map(p => { const l = p.liczby; return `<article class="pr${p.aktywny ? '' : ' wyl'}"><header><span class="aw">${esc(p.nazwa[0]).toUpperCase()}</span><p>${esc(p.nazwa)}<small>${p.aktywny ? '?p=' + esc(p.kod) : 'wyłączony'}${p.mail ? '<br>' + esc(p.mail) : ''}</small></p><b>${kw(l.saldo)}</b></header>
<button class="pcz" type="button" data-pa="pro" data-id="${p.id}"><span>Zarabia ze sprzedaży</span><b>${p.procent}%</b><u>Zmień</u></button>
<div class="cele pcl"><div><b>${+l.wejscia}</b>wejść</div><div><b>${+l.zakupy}</b>zakupów</div><div><b>${kw(l.zarobione)}</b>zarobione</div></div>
${p.blokada ? `<p class="wsk"><b>Wypłaty zablokowane.</b> Powód: ${esc(p.blokada)}</p>` : ''}${(p.korekty || []).length ? `<ul class="pza">${p.korekty.map(k => `<li><span>${dzp(k.kiedy)}, saldo wyzerowane: ${esc(k.powod)}</span><b>−${kw(k.kwota)}</b><button type="button" data-pa="cof" data-id="${p.id}" data-k="${k.id}">Cofnij</button></li>`).join('')}</ul>` : ''}
${p.zakupy.length ? `<ul class="pza">${p.zakupy.map(z => `<li class="${z.zwrot ? 'zwr' : ''}"><span>${dzp(z.kiedy)}, sprzedaż ${kw(z.kwota)}</span><b>${kw(z.prowizja)}</b><button type="button" data-pa="zwr" data-id="${esc(z.zam)}" data-t="${z.zwrot ? '' : 1}">${z.zwrot ? 'Przywróć' : 'Zwrot'}</button></li>`).join('')}</ul>` : ''}
${p.wyplaty.length ? `<ul class="pza">${p.wyplaty.map(w => `<li><span>${dzp(w.zalatwiony)}, ${w.stan === 'wyplacony' ? 'wypłacone' : 'wniosek odrzucony'}</span><b>${kw(w.kwota)}</b></li>`).join('')}</ul>` : ''}
<div class="pma"><button type="button" data-pa="lin" data-id="${p.id}">Kopiuj link</button><button type="button" data-pa="has" data-id="${p.id}">Nowe hasło</button>${p.mail ? `<a href="mailto:${esc(p.mail)}?subject=${encodeURIComponent('Program partnerski Protokół Ocaleni')}">Napisz e-mail</a>` : ''}<button type="button" data-pa="blo" data-id="${p.id}">${p.blokada ? 'Odblokuj wypłaty' : 'Zablokuj wypłaty'}</button>${l.saldo > 0 || l.czeka > 0 ? `<button type="button" data-pa="zer" data-id="${p.id}">Wyzeruj saldo</button>` : ''}<button type="button" data-pa="sta" data-id="${p.id}">${p.aktywny ? 'Wyłącz konto' : 'Włącz konto'}</button></div></article>`; }).join('') || '<p class="brak">Nie masz jeszcze partnerów. Utwórz zaproszenie powyżej i wyślij link.</p>';
}
$('pnb').onclick = async () => { const b = $('pnb'); b.disabled = true; try { ZAP = await funkcja('po_pw_zapros', {}); NOWY = null; rysujP(); b.textContent = 'Utwórz kolejne zaproszenie'; } catch (x) { info(x.message, true); } b.disabled = false; };
document.addEventListener('click', async e => {
  const b = e.target.closest('[data-pa]'); if (!b) return; const a = b.dataset.pa, p = PA?.find(x => x.id == b.dataset.id);
  if (a === 'kop') return kopiuj(haslop(NOWY), 'Hasło skopiowane'); if (a === 'zli') return kopiuj(linZ(), 'Link skopiowany'); if (a === 'zko') return kopiuj(ZAP.kod, 'Kod skopiowany'); if (a === 'zws') return kopiuj(zapro(), 'Zaproszenie skopiowane'); if (a === 'zam') { NOWY = null; return rysujP(); } if (a === 'tel') return kopiuj(WN.find(w => w.id == b.dataset.id).telefon, 'Numer skopiowany'); if (a === 'lin') return kopiuj(PLI(p.kod), 'Link skopiowany');
  const w = WN.find(x => x.id == b.dataset.id);
  let np; if (a === 'pro') { const o = prompt(`Ile procent ceny dostaje ${p.nazwa}? Wpisz liczbę od 1 do 90. Zmiana obejmie tylko nowe zakupy.`, p.procent); if (o === null) return; np = Number(o.replace('%', '').trim()); if (!Number.isInteger(np) || np < 1 || np > 90) return info('Wpisz całą liczbę od 1 do 90.', true); if (np === p.procent) return; }
  let pow = ''; if ((a === 'blo' && !p.blokada) || a === 'zer') { const o = prompt(a === 'zer' ? `Wyzerować saldo: ${p.nazwa}? Zniknie ${kw(+p.liczby.saldo + +p.liczby.czeka)}${+p.liczby.czeka ? ', a czekający wniosek zostanie odrzucony' : ''}. Wpisz powód, partner go zobaczy.` : `Zablokować wypłaty: ${p.nazwa}? Wpisz powód, partner go zobaczy.`, ''); if (o === null) return; pow = o.trim().slice(0, 300); if (!pow) return info('Wpisz powód, żeby partner wiedział, o co chodzi.', true); }
  const pyt = { tak: () => `BLIK już wysłany? Zapiszę wypłatę ${kw(w.kwota)} dla: ${w.nazwa}. Numer telefonu zniknie z panelu.`, odr: () => `Odrzucić wniosek: ${w.nazwa}? Kwota ${kw(w.kwota)} wróci na saldo partnera.`, has: () => `Stare hasło przestanie działać. Utworzyć nowe dla: ${p.nazwa}?`, sta: () => p.aktywny ? `Wyłączyć konto: ${p.nazwa}? Link przestanie liczyć, a historia zostanie.` : '', blo: () => p.blokada ? `Odblokować wypłaty: ${p.nazwa}?` : '', cof: () => 'Oddać te środki na saldo partnera?', zwr: () => b.dataset.t ? 'Zdjąć prowizję za ten zakup, bo klient dostał zwrot pieniędzy?' : '' }[a]?.();
  if (pyt && !confirm(pyt)) return; b.disabled = true;
  try {
    if ((a === 'tak' || a === 'odr') && !await funkcja('po_pw_wniosek', { i: w.id, zap: a === 'tak' })) throw new Blad('Ten wniosek jest już załatwiony.', 0); if (a === 'has') NOWY = { ...await funkcja('po_pw_haslo', { i: p.id }), procent: p.procent };
    if (a === 'blo') await funkcja('po_pw_blokada', { i: p.id, powod: pow }); if (a === 'zer') await funkcja('po_pw_zeruj', { i: p.id, powod: pow }); if (a === 'cof') await funkcja('po_pw_cofnij', { k: +b.dataset.k });
    if (a === 'pro') await funkcja('po_pw_procent', { i: p.id, n: np }); if (a === 'sta') await funkcja('po_pw_stan', { i: p.id, a: !p.aktywny }); if (a === 'zwr') await funkcja('po_pw_zwrot', { z: b.dataset.id, t: !!b.dataset.t });
    await partnerzy(); if (a === 'has') $('pan').scrollIntoView({ block: 'center' }); else znak('Zapisane');
  } catch (x) { info(x.message, true); partnerzy(); }
});

document.addEventListener('click', e => { const b = e.target.closest('[data-do]'); if (b) document.querySelector(b.dataset.do)?.closest('section').scrollIntoView({ behavior: 'smooth', block: 'start' }); });
