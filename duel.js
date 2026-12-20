/* Duel: Ben tegen Marcel (en andersom). Elke week dezelfde 10 vragen voor allebei (zaadje = jaar + week),
   de eerste poging van de week telt; daarna mag je oefenen. Score per week in localStorage 'duel-<vak>'
   (leerlog.js zet er '@<wie>' achter en synchroniseert hem als v2-duel-<vak>). De score van de ander komt
   van het scorebord-script (?actie=stand&naam=..), dus het werkt ook als jullie op verschillende apparaten spelen.
   Gebruik: Duel.open({vak:'chem-h3', el:P, titel:'Scheikunde H3', vragen:()=>[{q, o:[...], g:0, u:'uitleg'}], terug:()=>goHome()})
   vragen() mag Math.random gebruiken: die is tijdens de aanroep geseed, dus beide spelers krijgen dezelfde vragen. */
(function(){
const URL='https://script.google.com/macros/s/AKfycbzo6b4TQRiL2j1ZhEtBa6xpbNcBxmL7IIIB6e1FdYWnswDIxJ1MphWAlAjm12aK_J9U/exec';
const N=10;
const naamVan=w=>({ben:'Ben',dana:'Dana',marcel:'Marcel',anja:'Anja'})[w]||'Jij';
const wie=()=>{try{const w=localStorage.getItem('leren-wie');return w==='alle'?'marcel':w}catch(e){return null}};
const tegenVan=w=>w==='marcel'?'ben':'marcel';
function week(d){d=new Date(Date.UTC(d.getFullYear(),d.getMonth(),d.getDate()));const dag=d.getUTCDay()||7;d.setUTCDate(d.getUTCDate()+4-dag);
 const j=new Date(Date.UTC(d.getUTCFullYear(),0,1));return {j:d.getUTCFullYear(),w:Math.ceil(((d-j)/864e5+1)/7)}}
function rngVan(s){let h=2166136261;for(const c of s){h^=c.charCodeAt(0);h=Math.imul(h,16777619)}
 return ()=>{h+=0x6D2B79F5;let t=h;t=Math.imul(t^t>>>15,t|1);t^=t+Math.imul(t^t>>>7,t|61);return((t^t>>>14)>>>0)/4294967296}}
const esc=s=>String(s).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'})[c]);
const lees=k=>{try{return JSON.parse(localStorage.getItem(k)||'{}')||{}}catch(e){return {}}};
const beter=(a,b)=>!b||a.goed>b.goed||(a.goed===b.goed&&a.tijd<b.tijd);
const fmt=r=>!r?'nog niet gespeeld':r.bezig?'gestopt: 0 goed':`${r.goed} van ${N} goed in ${Math.round(r.tijd)} s`;
let css=false;function stijl(){if(css)return;css=true;const s=document.createElement('style');s.textContent=`
.duel{max-width:640px;margin:0 auto;padding:4px 0 24px;color:var(--ink,inherit)}
.duel .dkop{background:linear-gradient(135deg,#2b2d42,#4a4e69);color:#fff;border-radius:18px;padding:16px 18px;margin-bottom:12px}
.duel .dkop small{opacity:.8;display:block;font-size:13px}.duel .dkop b{font-size:22px;display:block;margin:2px 0}
.duel .dvs{display:grid;grid-template-columns:1fr auto 1fr;gap:8px;align-items:center;margin:12px 0}
.duel .dsp{background:var(--surface,#fff);border:1px solid var(--line,#ddd);border-radius:14px;padding:12px;text-align:center}
.duel .dsp b{display:block;font-size:17px}.duel .dsp span{font-size:14px;opacity:.85}.duel .dsp.win{border:2px solid #2e9e5b}
.duel .dx{font-weight:800;font-size:20px;opacity:.6}
.duel .dbtn{display:block;width:100%;padding:14px;border-radius:14px;border:0;font:inherit;font-weight:700;font-size:17px;margin:8px 0;cursor:pointer;background:#e8662b;color:#fff}
.duel .dbtn.g{background:transparent;color:inherit;border:1px solid var(--line,#ccc)}
.duel .dq{background:var(--surface,#fff);border:1px solid var(--line,#ddd);border-radius:16px;padding:14px;margin:10px 0;font-size:17px;line-height:1.45}
.duel .dopt{display:block;width:100%;text-align:left;padding:12px 14px;margin:8px 0;border-radius:12px;border:1px solid var(--line,#ccc);background:var(--surface,#fff);color:inherit;font:inherit;font-size:16px;cursor:pointer}
.duel .dopt.ok{background:#d8f3e2;border-color:#2e9e5b;color:#123}.duel .dopt.fout{background:#fbe0dc;border-color:#c8442f;color:#123}
.duel .dbar{display:flex;justify-content:space-between;align-items:center;font-size:14px;opacity:.85;gap:8px}
.duel .dterug{padding:8px 14px;border-radius:10px;border:1px solid var(--line,#ccc);background:transparent;color:inherit;font:inherit;cursor:pointer}
.duel .dnote{font-size:14px;opacity:.8;margin:6px 0}.duel .dmis{border-left:4px solid #c8442f;padding:8px 12px;margin:10px 0;background:var(--surface,#fff);border-radius:8px;font-size:15px}
.duel .dmis i{display:block;opacity:.85;margin-top:4px;font-style:normal}.duel .dq svg,.duel .dopt svg{max-width:100%;height:auto}
.duel .dstand{font-size:15px;text-align:center;margin:6px 0 12px}`;document.head.appendChild(s)}

function open(cfg){stijl();const ik=wie();const W=week(new Date()),wk=W.j+'-'+W.w,K='duel-'+cfg.vak;
 const el=cfg.el;let tegen=null,status='laden';
 const ikN=naamVan(ik),tg=tegenVan(ik),tgN=naamVan(tg);
 if(!/^(ben|dana|marcel|anja)$/.test(ik||'')){el.innerHTML=`<div class="duel"><div class="dkop"><small>Duel</small><b>Alleen voor de familie</b></div><p>Het duel speel je tegen Marcel, met je eigen naam.</p><button class="dbtn g" id="dterug">Terug</button></div>`;el.querySelector('#dterug').onclick=cfg.terug;return}
 function haal(){status='laden';scherm();
  fetch(URL+'?actie=stand&naam='+tg,{cache:'no-store'}).then(r=>r.json()).then(o=>{const v=o&&o.stand&&o.stand['v2-'+K];
   tegen=v&&typeof v.d==='string'?(JSON.parse(v.d)||{}):{};status='ok'}).catch(()=>{status='fout'}).then(scherm)}
 function tally(mij){let a=0,b=0;if(!tegen)return '';for(const k in mij.w||{}){const x=mij.w[k],y=(tegen.w||{})[k];if(!x||!y)continue;if(beter(x,y))a++;else if(beter(y,x))b++}
  return (a||b)?`Gewonnen weken: <b>${ikN} ${a}</b> – <b>${b} ${tgN}</b>`:''}
 function scherm(){const mij=lees(K);const m=(mij.w||{})[wk],t=tegen&&(tegen.w||{})[wk];
  const winM=m&&t&&beter(m,t),winT=m&&t&&beter(t,m);
  let msg='';
  if(status==='laden')msg=`${tgN}s score ophalen…`;else if(status==='fout')msg=`Kon de score van ${tgN} niet ophalen (geen internet?). Je kunt wel spelen.`;
  else if(m&&t)msg=winM?`🏆 Jij wint deze week van ${tgN}!`:winT?`${tgN} staat voor. Volgende week revanche!`:`Gelijkspel!`;
  else if(t)msg=`${tgN} heeft al gespeeld. Kun jij dat verslaan?`;else if(m)msg=`Nu is ${tgN} aan de beurt.`;else msg=`Wie begint? De eerste poging telt, daarna mag je oefenen.`;
  el.innerHTML=`<div class="duel"><div class="dbar"><button class="dterug" id="dterug">‹ Terug</button><span>week ${W.w}</span></div>
  <div class="dkop"><small>⚔️ Duel · ${esc(cfg.titel||'')}</small><b>${ikN} tegen ${tgN}</b><small>Elke week ${N} nieuwe vragen, voor jullie allebei dezelfde. Meeste goed wint; bij gelijk de snelste. Alleen je eerste poging telt, en stoppen = 0 goed.</small></div>
  <div class="dvs"><div class="dsp${winM?' win':''}"><b>${ikN}</b><span>${fmt(m)}</span></div><div class="dx">vs</div><div class="dsp${winT?' win':''}"><b>${tgN}</b><span>${status==='ok'?fmt(t):status==='laden'?'…':'?'}</span></div></div>
  <p class="dstand">${msg}</p><p class="dstand">${tally(mij)}</p>
  <button class="dbtn" id="dgo">${m?'Nog eens oefenen (telt niet)':'Start het duel ▶'}</button>
  ${status==='fout'?'<button class="dbtn g" id="dweer">Opnieuw ophalen</button>':''}</div>`;
  el.querySelector('#dterug').onclick=cfg.terug;el.querySelector('#dgo').onclick=()=>spel(!m);const w=el.querySelector('#dweer');if(w)w.onclick=haal;window.scrollTo(0,0)}
 function spel(telt){const rng=rngVan(cfg.vak+'|'+wk);const r0=Math.random;let qs=[];Math.random=rng;
  try{qs=cfg.vragen().slice(0,N).map(q=>{const idx=q.o.map((_,i)=>i);for(let i=idx.length-1;i>0;i--){const j=Math.floor(rng()*(i+1));[idx[i],idx[j]]=[idx[j],idx[i]]}return {q:q.q,o:idx.map(i=>q.o[i]),g:idx.indexOf(q.g),u:q.u||''}})}finally{Math.random=r0}
  let i=0,goed=0,mis=[],t0=performance.now(),bezig=false;
  if(telt){const mij=lees(K);mij.w=mij.w||{};if(!mij.w[wk]){mij.w[wk]={goed:0,tijd:9999,bezig:1,d:Date.now()};try{localStorage.setItem(K,JSON.stringify(mij))}catch(e){}}} // stoppen of herladen = 0 goed: anders kun je eerst de vragen bekijken
  function toon(){const q=qs[i];el.innerHTML=`<div class="duel"><div class="dbar"><button class="dterug" id="dstop">Stoppen</button><span>vraag ${i+1}/${qs.length} · ${goed} goed</span><span id="dklok">${Math.round((performance.now()-t0)/1000)} s</span></div>
   <div class="dq">${q.q}</div>${q.o.map((o,j)=>`<button class="dopt" data-j="${j}">${o}</button>`).join('')}</div>`;
   el.querySelector('#dstop').onclick=()=>{if(confirm('Stoppen? '+(telt?'Deze poging telt dan als 0 goed.':'')))scherm()};
   el.querySelectorAll('[data-j]').forEach(b=>b.onclick=()=>{if(bezig)return;bezig=true;const j=+b.dataset.j,ok=j===q.g;if(ok)goed++;else mis.push(q);
    b.classList.add(ok?'ok':'fout');if(!ok)el.querySelector(`[data-j="${q.g}"]`).classList.add('ok');
    setTimeout(()=>{bezig=false;i++;if(i<qs.length)toon();else eind()},ok?450:1300)});window.scrollTo(0,0)}
  const klok=setInterval(()=>{const k=el.querySelector('#dklok');if(!k)return clearInterval(klok);k.textContent=Math.round((performance.now()-t0)/1000)+' s'},500);
  function eind(){clearInterval(klok);const tijd=Math.round((performance.now()-t0)/100)/10;const res={goed,tijd,d:Date.now()};
   const mij=lees(K);mij.w=mij.w||{};let tekst='Oefenpoging: telt niet mee voor het duel.';
   if(telt&&(!mij.w[wk]||mij.w[wk].bezig)){mij.w[wk]=res;tekst='Deze poging telt voor het duel!'}mij.n=(mij.n||0)+1;try{localStorage.setItem(K,JSON.stringify(mij))}catch(e){}
   el.innerHTML=`<div class="duel"><div class="dkop"><small>⚔️ Duel klaar</small><b>${goed} van ${qs.length} goed</b><small>in ${Math.round(tijd)} seconden · ${tekst}</small></div>
    ${mis.length?'<p class="dnote">Dit ging mis:</p>'+mis.map(q=>`<div class="dmis">${q.q}<i>Goed: <b>${q.o[q.g]}</b>${q.u?' · '+q.u:''}</i></div>`).join(''):'<p class="dstand">Alles goed! 💪</p>'}
    <button class="dbtn" id="dverder">Bekijk de stand</button></div>`;el.querySelector('#dverder').onclick=haal;window.scrollTo(0,0)}
  toon()}
 haal()}
window.Duel={open};
})();
