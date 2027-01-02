/* Angielska wersja strony. Plik powstaje z sklep/jezyk (zloz.py). Zmiana tekstu na stronie = nowy wpis w en.txt albo dyn.json. */
(function(w,d){
var S=/*SLOWNIK*/;
var A=['alt','aria-label','placeholder','title'],M=new WeakMap(),on=false;
function t(s){var k=s.replace(/\s+/g,' ').trim(),r=T(k);return r===k?s:s.match(/^\s*/)[0]+r+s.match(/\s*$/)[0]}
var W=[
[/^Kup Warsztat za (.+)$/,'Get the Workshop for $1'],[/^Kup za (.+)$/,'Buy for $1'],[/^Proponuję (.+)$/,'I offer $1'],
[/^Cena w sklepie: (.+)\. Podaj swoją, odpowiedź masz za chwilę\.$/,'Shop price: $1. Name yours and get an answer in a moment.'],
[/^Nie chcę czekać, kupuję za (.+)$/,'I won’t wait, I’ll buy for $1'],[/^Twoja cena: (.+)$/,'Your price: $1'],[/^Masz cenę (.+)$/,'You got $1'],
[/^Zapłać (.+) i pobierz$/,'Pay $1 and download'],[/^oszczędzasz (.+)$/,'you save $1'],[/^(.+)\? Przekonaj nas\.$/,'$1? Convince us.'],
[/^(.+), (.+)\. Odwróć obraz$/,'$1, $2. Turn the picture around'],[/^(.+): postać z naszych animowanych filmów$/,'$1: a character from our animated videos'],
[/^Daję napiwek · (.+)$/,'Leave a tip · $1'],[/^Cel: (.+) na rozwój kanału$/,'Goal: $1 to grow the channel'],[/^Koszyk, produkty: (.+)$/,'Cart, items: $1'],[/^(.+) wyświetleń$/,'$1 views']];
function T(k){if(!k)return k;var v=S[k];if(v!==undefined)return v;
 if(k.indexOf('2 300 €')>-1&&(v=S[k.replace('2 300 €','10 000 zł')]))return v.replace(/PLN 10,000|10,000 zł/,'€2,300');
 var y=k.match(/^© (\d{4}) /);if(y&&(v=S[k.replace(y[1],'2027')]))return v.replace('2027',y[1]);
 for(var i=0;i<W.length;i++){var m=k.match(W[i][0]);if(m)return W[i][1].replace(/\$(\d)/g,function(_,n){return T(m[n])})}
 if(k.indexOf(' · ')>0){var c=k.split(' · '),e=c.map(T);if(e.join()!==c.join())return e.join(' · ')}
 return k.replace(/(\d+)(?:,(\d\d))? €/g,function(_,a,b){return '€'+a+(b?'.'+b:'')}).replace(/(\d+),(\d+)(?= (?:mln|tys\.|zł))/g,'$1.$2').replace(/(\d) mln/g,'$1M').replace(/(\d) tys\./g,'$1K')}
function wez(n){var z=M.get(n);if(!z)M.set(n,z={});return z}
function zmien(n,a){var s=a?n.getAttribute(a):n.data,z=wez(n),q=z[a||'#'];if(!s||(q&&q[1]===s))return;var e=t(s);if(e===s)return;z[a||'#']=[s,e];a?n.setAttribute(a,e):n.data=e}
var omin=/^(SCRIPT|STYLE|NOSCRIPT|TEXTAREA)$/;
function idz(r){if(r.nodeType===3){if(r.parentNode&&!omin.test(r.parentNode.nodeName)&&!r.parentNode.closest('[data-bez-tlum]'))zmien(r);return}if(r.nodeType!==1||omin.test(r.nodeName))return;
 var x=d.createTreeWalker(r,5),n=r;do{if(n.nodeType===3){if(!omin.test(n.parentNode.nodeName)&&!n.parentNode.closest('[data-bez-tlum]'))zmien(n)}else for(var i=0;i<4;i++)if(n.hasAttribute(A[i]))zmien(n,A[i])}while(n=x.nextNode())}
var ob=new MutationObserver(function(L){L.forEach(function(m){if(m.type==='childList')m.addedNodes.forEach(idz);else if(m.type==='attributes')zmien(m.target,m.attributeName);else idz(m.target)})});
// liczniki na stronie głównej animują liczbę z tekstu: pamiętamy polski zapis, żeby powrót do PL był dokładny
function licz(p){d.querySelectorAll('[data-licz]').forEach(function(x){if(p){if(x.dataset.pl)x.textContent=x.dataset.pl}else if(!x.dataset.pl&&/mln|tys/.test(x.textContent))x.dataset.pl=x.textContent})}
var api=w.poEN={
 wlacz:function(){if(on)return;on=true;licz();ob.observe(d.documentElement,{childList:true,subtree:true,characterData:true,attributes:true,attributeFilter:A});idz(d.documentElement);ob.takeRecords();d.documentElement.lang='en'},
 wylacz:function(){if(!on)return;on=false;ob.disconnect();var x=d.createTreeWalker(d.documentElement,5),n=d.documentElement;do{var z=M.get(n);if(z)for(var k in z){if(k==='#'){if(n.data===z[k][1])n.data=z[k][0]}else if(n.getAttribute(k)===z[k][1])n.setAttribute(k,z[k][0])}}while(n=x.nextNode());M=new WeakMap();licz(1);d.documentElement.lang='pl'},t:T};
if(w.poJ&&w.poJ.j==='en')api.wlacz();
d.documentElement.classList.remove('jz');
})(window,document);
