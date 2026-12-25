// Narzędzia planu zdjęciowego: dekoracje liczone raz, aktorzy, kamera po punktach.
const SETY = {}, zestaw = (k, fn) => SETY[k] || (SETY[k] = fn());          // zestaw('pole', () => …) buduje dekorację tylko raz
const ease3 = (x) => { x = clamp(x); return x * x * (3 - 2 * x); }, mix3 = (a, b, k) => a.map((v, i) => lerp(v, b[i], k));
// Kamera po kluczach: [[czas, [x,y,z kamery], [x,y,z celu], kąt widzenia, przechył], …]; o.hand = drgania ręki, o.shake = wstrząs
function jazda(cam, K, t, o = {}) { let i = 0; while (i < K.length - 2 && t > K[i + 1][0]) i++; const a = K[i], b = K[i + 1] || a, k = (o.lin ? clamp : ease3)((t - a[0]) / ((b[0] - a[0]) || 1)); cam.fov = lerp(a[3] || 45, b[3] || a[3] || 45, k); cam.updateProjectionMatrix(); look3(cam, ...mix3(a[1], b[1], k), ...mix3(a[2], b[2], k), lerp(a[4] || 0, b[4] || 0, k)); hand3(cam, t, o.hand ?? 1); if (o.shake) shake3(cam, t, o.shake); return cam; }
const AKT = {}, aktor = (n) => AKT[n] || (AKT[n] = OBSADA[n]());           // aktor('bohater') – postać z listy OBSADA
function graj(sc, ...P) { let A = sc.userData.akt; if (!A) { A = sc.userData.akt = new T3.Group(); sc.add(A); } A.clear(); P.forEach(p => p && A.add(p.g || p)); }   // kto jest teraz na planie
function poz(p, x, y, z, ry = 0, rx = 0, rz = 0) { p.g.position.set(x, y, z); p.g.rotation.set(rx, ry, rz); return p; }   // ustaw postać (metry, obrót w radianach)
