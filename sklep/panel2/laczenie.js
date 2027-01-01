// ---- wczytywanie i logowanie ----
const info = (t, znow) => { const i = $('inf'); i.hidden = !t; i.textContent = t || ''; if (t && znow) { const b = document.createElement('button'); b.type = 'button'; b.textContent = 'Spróbuj ponownie'; b.onclick = wczytaj; i.append(b); } };
const mow = t => { $('lob').textContent = t; $('lob').hidden = !t; };
let nr = 0;
async function wczytaj() {
  if (!ses) return; const n = S.dni, ja = ++nr; $('odsw').classList.add('kr'); if (!S.dane) $('w').classList.add('lad');
  try { const [p, ko] = await Promise.all([funkcja('po_panel', { ile: n }), funkcja('po_kontry', {}).catch(() => [])]), d = uloz(p, n); if (ja !== nr || !ses) return; koPis(); for (const k of ko) Object.assign(d.oferty.find(x => x.id === k.id) || {}, k); S.dane = d; if (!PA) partnerzy(); info(''); $('w').classList.remove('lad'); $('sw').textContent = 'Dane z ' + new Date().toLocaleTimeString('pl-PL', { hour: '2-digit', minute: '2-digit' }); rysuj(); }
  catch (e) { if (ja !== nr || !ses) return; info(e.kod === 403 || /brak dostepu/.test(e.message) ? 'To konto nie ma dostępu do panelu.' : e.message, true); $('sw').textContent = S.dane ? 'Dane mogą być nieaktualne' : 'Brak danych'; }
  finally { if (ja === nr) $('odsw').classList.remove('kr'); }
}
setInterval(() => { if (!document.hidden && ses && !S.leci.size) wczytaj(); }, 120000);
document.addEventListener('visibilitychange', () => { if (!document.hidden && ses) wczytaj(); });
const dok = () => document.querySelector('.dok');
function wejdz() { $('log').hidden = true; $('w').hidden = false; dok().hidden = false; wczytaj(); stanPoczty(); }
function wyloguj() { const a = ses?.a; trzymaj(null); nr++; S.dane = null; $('ol').textContent = ''; $('kpi').textContent = ''; $('w').hidden = true; dok().hidden = true; $('log').hidden = false; if (a) fetch(SB + '/auth/v1/logout?scope=local', { method: 'POST', headers: { apikey: KEYA, Authorization: 'Bearer ' + a } }).catch(() => { }); }
// wielkość liter, polskie znaki, spacje i myślniki nie mają znaczenia, bo klawiatura telefonu lubi je zmieniać
const czyste = t => t.toLowerCase().replace(/ł/g, 'l').normalize('NFD').replace(/[^a-z0-9]/g, '');
async function loguj() {
  const b = $('lok'), pole = $('loh'); if (b.disabled) return; if (!czyste(pole.value)) return mow('Wpisz hasło.'); b.disabled = true; b.textContent = 'Sprawdzam…'; mow('');
  try { trzymaj(bilet(await siec('/auth/v1/token?grant_type=password', { email: KONTO, password: czyste(pole.value) })), $('zap').checked); pole.value = ''; wejdz(); }
  catch (e) { mow(e.kod === 400 ? 'To nie to hasło. Spróbuj jeszcze raz.' : e.kod === 429 ? 'Za dużo prób. Odczekaj chwilę.' : e.message); pole.select(); }
  b.disabled = false; b.textContent = 'Zaloguj się';
}
// ---- ikona na pulpicie ----
const samo = matchMedia('(display-mode:standalone)').matches || navigator.standalone; let zach = null;
if (!samo && !pam('bezpul')) { const ios = /iPhone|iPad/.test(navigator.userAgent); $('pul').hidden = false; $('pul').dataset.v = 'start'; $('pulo').textContent = ios ? 'W Safari stuknij „Udostępnij”, a potem „Do ekranu początkowego”. Panel otworzy się jak aplikacja. Przy pierwszym otwarciu wpisz hasło jeszcze raz.' : 'W menu przeglądarki wybierz „Dodaj do ekranu głównego”. Panel otworzy się jak aplikacja.'; } else $('pul').remove();
addEventListener('beforeinstallprompt', e => { if (!$('pul')) return; e.preventDefault(); zach = e; $('pulb').hidden = false; });
if ($('pul')) { $('pulb').onclick = async () => { try { await zach?.prompt(); } catch { } $('pulb').hidden = true; }; $('puln').onclick = () => { pam('bezpul', 1); $('pul').remove(); }; }
// ---- nowa wersja panelu wczytuje się sama, gdy wracasz do karty (telefon trzyma starą stronę w pamięci) ----
let wersja = null;
async function nowsza() { try { const v = (await fetch(SB + '/storage/v1/object/public/panel/po-panel.js', { method: 'HEAD', cache: 'no-store' })).headers.get('last-modified'); if (v && wersja && v !== wersja && !S.leci.size && !$('gmh').value && !$('loh').value) location.reload(); else wersja ??= v; } catch { } }
nowsza(); setInterval(() => { if (!document.hidden) nowsza(); }, 120000); document.addEventListener('visibilitychange', () => { if (!document.hidden) nowsza(); });
