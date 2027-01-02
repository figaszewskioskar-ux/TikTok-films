// Zakładanie konta i nowe hasło do aplikacji „Warsztat”. Samo konto nie daje dostępu do treści – do tego potrzebny jest klucz (sprawdza baza).
const U = Deno.env.get('SUPABASE_URL')!, KL = Deno.env.get('SUPABASE_SERVICE_ROLE_KEY')!;
const H = { apikey: KL, Authorization: 'Bearer ' + KL, 'Content-Type': 'application/json' };
const CORS = { 'Access-Control-Allow-Origin': 'https://protokolocaleni.online', 'Access-Control-Allow-Headers': 'content-type, apikey', 'Access-Control-Allow-Methods': 'POST', Vary: 'Origin' };
const odp = (o: unknown) => new Response(JSON.stringify(o), { headers: { ...CORS, 'Content-Type': 'application/json' } });
const rpc = async (n: string, d: unknown) => { const r = await fetch(`${U}/rest/v1/rpc/${n}`, { method: 'POST', headers: H, body: JSON.stringify(d) }); if (!r.ok) throw new Error(n + r.status); const t = await r.text(); return t ? JSON.parse(t) : null; };
Deno.serve(async (req) => {
  if (req.method === 'OPTIONS') return new Response(null, { status: 204, headers: CORS });
  if (req.method !== 'POST') return odp({ blad: 'format' });
  try {
    const d = await req.json(), mail = String(d.mail ?? '').trim().toLowerCase(), haslo = String(d.haslo ?? '');
    if (mail.length > 200 || !/^[^\s@<>"',;?&]+@[^\s@<>"',;?&]+\.[a-z]{2,}$/.test(mail)) return odp({ blad: 'mail' });
    if (d.co === 'zapomnialem') { await rpc('ma_reset_nowy', { m: mail }); return odp({ ok: true }); }
    if (haslo.length < 8 || haslo.length > 72) return odp({ blad: 'haslo' });
    if (d.co === 'zaloz') {
      if (!(await rpc('ma_limit', {}))) return odp({ blad: 'stop' });
      const r = await fetch(`${U}/auth/v1/admin/users`, { method: 'POST', headers: H, body: JSON.stringify({ email: mail, password: haslo, email_confirm: true }) });
      if (r.ok) return odp({ ok: true }); const b = await r.text(); return odp({ blad: /already|exists/i.test(b) ? 'zajety' : /weak|password/i.test(b) ? 'haslo' : 'inny' });
    }
    if (d.co === 'nowe') {
      const id = await rpc('ma_reset_sprawdz', { m: mail, c: String(d.kod ?? '') }); if (!id) return odp({ blad: 'kod' });
      const r = await fetch(`${U}/auth/v1/admin/users/${id}`, { method: 'PUT', headers: H, body: JSON.stringify({ password: haslo }) }); return odp(r.ok ? { ok: true } : { blad: 'haslo' });
    }
    return odp({ blad: 'format' });
  } catch (e) { console.error('konto', String(e).slice(0, 80)); return odp({ blad: 'inny' }); }
});
