const {chromium}=require('playwright');const fs=require('fs');const D='/home/user/TikTok-films/sklep/jezyk/';
const snip=(f,eur)=>{let s=fs.readFileSync(D+f,'utf8').replace(/\{%- comment[\s\S]*?endcomment -%\}/,'');
 s=s.replace(/\{%- assign po_eur = ''[\s\S]*?endfor -%\}/,'').replace(/\{%- assign po_eur = false[\s\S]*?endfor -%\}/,'').replace(/\{%-? if po_eur -?%\}/,'').replace(/\{%-? endif -?%\}/,'');
 return s.replace(/\{\{ cart.currency[^}]*\}\}/,eur?'"EUR"':'"PLN"').replace(/\{\{ po_eur[^}]*\}\}/,'"DE"').replace(/\{\{ 'po-en-3.js'[^}]*\}\}/,'"/po-en.js"').replace(/\{\{ localization[^}]*\}\}/,'["PL","DE","US"]')};
exports.snip=snip;
exports.otworz=async(b,p,o={})=>{const g=await b.newPage({viewport:{width:o.w||390,height:o.h||844},deviceScaleFactor:o.dpr||1,locale:o.loc||'en-US'});
 g.bledy=[];g.on('pageerror',e=>g.bledy.push(e.message));
 await g.addInitScript(()=>Object.defineProperty(navigator,'webdriver',{get:()=>true}));
 await g.route(/supabase\.co/,r=>r.abort());await g.route(/protokolocaleni\.online\/(?!cdn|cart\/)/,async r=>{const u=r.request().url();if(u.endsWith('/po-en.js'))return r.fulfill({contentType:'text/javascript',body:fs.readFileSync(D+'po-en.js','utf8')});
  if(u.includes('browsing_context'))return r.fulfill({json:{detected_values:{country:{handle:o.kraj||'US'}}}});
  if(u.endsWith('/localization')){g.lok=r.request().postData();return r.fulfill({status:204})}
  if(r.request().resourceType()!=='document')return r.continue();
  const q=await r.fetch();let h=await q.text();h=h.replace(/(Warszta[a-z]*) Grozy/g,'$1 Filmów').replace(/Kreator Grozy/g,'Kreator Filmów').replace(/filmy grozy z AI/g,'filmy z AI').replace(/animowane horrory/g,'animowane filmy').replace(/Te horrory rysuje/g,'Te filmy rysuje').replace(/animowanych horrorów/g,'animowanych filmów').replace(/animowanych (legend|filmów) grozy/g,'animowanych filmów');if(o.eur)h=h.replace(/10 000 zł/g,'2 300 €');h=h.replace(/(<meta name="viewport"[^>]*>)/,m=>m+snip('po-jezyk.liquid',o.eur));const G=snip('po-jezyk-guzik.liquid');
  h=h.replace(/<a class="kup mini"/,m=>G+m).replace(/<div class="po-ico">/,m=>m+G);
  if(o.eur)h=h.replace(/49,50 zł/g,'11,50 €').replace(/99,00 zł/g,'23,00 €').replace('data-gr="4950"','data-gr="1150"');
  r.fulfill({response:q,body:h})});
 await g.goto('https://protokolocaleni.online'+p,{waitUntil:'domcontentloaded',timeout:40000});await g.waitForTimeout(o.czek||2500);return g};
