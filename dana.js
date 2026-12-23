/* Dana's muziek: alle nummers van haar 49 artiesten door elkaar, swipen (rechts = bewaren, links = niet).
   Speelt via haar eigen Spotify-app (Web API, PKCE, dezelfde Spotify-app van Marcel; inloggen loopt via kink.html omdat
   alleen dat adres bij Spotify is aangemeld). Nummers starten vooraan. Keuzes in 'dana-keus' (leerlog synchroniseert).
   Reserve zonder inloggen: de Spotify-speler in de pagina. */
(function(){
const SPOTIFY_ID='89ec06d74c5444a3810a096fe075d5c4';
const REDIR=location.origin+location.pathname.replace(/[^/]*$/,'')+'kink.html';
const SCOPES='user-modify-playback-state user-read-playback-state';
const TK='leren-spotify',KK='dana-keus';
const $=i=>document.getElementById(i);
const esc=s=>String(s??'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const wacht=ms=>new Promise(r=>setTimeout(r,ms));
let T=[],byId={},Q=[],pos=0,hist=[],modus=null,dev=null,speelt=false,gen=0,bezig=false,hoes={};

// ---------- opslag ----------
let K;try{K=JSON.parse(localStorage.getItem(KK)||'null')}catch(e){}
if(!K||!Array.isArray(K.j))K={j:[],n:[],seed:(Math.random()*2**31)>>>0,tt:{}};K.tt=K.tt||{};
const save=()=>{try{localStorage.setItem(KK,JSON.stringify(K))}catch(e){}};
const titel=t=>t[1]||K.tt[t[0]]||'';

// ---------- foutmelding zichtbaar ----------
function fout(e){const t=new Date().toLocaleString('nl-NL')+'\n'+(e?.s??'')+' '+(e?.reden||e?.message||'')+(e?.pad?' @ '+e.pad:'')+(e?.raw?'\n'+e.raw:'');$('foutT').textContent=t;$('fout').hidden=false}
$('foutK').onclick=()=>{const t=$('foutT').textContent;navigator.clipboard?.writeText(t).then(()=>$('foutK').textContent='Gekopieerd ✓',()=>{})};
function melding(t,knop,doe){const m=$('swMsg');m.innerHTML=t?esc(t)+(knop?`<br><button id="swOpn">${esc(knop)}</button>`:''):'';m.hidden=!t;if(knop)$('swOpn').onclick=doe}

// ---------- Spotify-inlog (PKCE, terugkeer via kink.html) ----------
const tok=()=>{try{return JSON.parse(localStorage.getItem(TK)||'null')}catch(e){return null}};
const zetTok=t=>{try{t?localStorage.setItem(TK,JSON.stringify(t)):localStorage.removeItem(TK)}catch(e){}};
const b64=b=>btoa(String.fromCharCode(...new Uint8Array(b))).replace(/\+/g,'-').replace(/\//g,'_').replace(/=+$/,'');
async function login(){
  const v=b64(crypto.getRandomValues(new Uint8Array(48)));
  const ch=b64(await crypto.subtle.digest('SHA-256',new TextEncoder().encode(v)));
  try{sessionStorage.setItem('leren-sp-v',v);localStorage.setItem('leren-sp-v',v)}catch(e){}
  zetTok(null);location.href='https://accounts.spotify.com/authorize?'+new URLSearchParams({response_type:'code',client_id:SPOTIFY_ID,scope:SCOPES,redirect_uri:REDIR,code_challenge_method:'S256',code_challenge:ch,state:'dana',show_dialog:'true'});
}
async function tokenAanvraag(body){
  const r=await fetch('https://accounts.spotify.com/api/token',{method:'POST',headers:{'Content-Type':'application/x-www-form-urlencoded'},body:new URLSearchParams({client_id:SPOTIFY_ID,...body})});
  const j=await r.json().catch(()=>({}));if(!r.ok)throw {s:r.status,reden:j.error_description||j.error||'inloggen mislukt',pad:'/api/token'};
  const old=tok()||{};zetTok({a:j.access_token,r:j.refresh_token||old.r,t:Date.now()+(j.expires_in-60)*1000,sc:j.scope??old.sc??''});
}
async function terugVanSpotify(){
  const p=new URLSearchParams(location.search);if(p.get('state')!=='dana')return false;
  history.replaceState(null,'',location.pathname);
  if(p.get('error')){melding('Inloggen bij Spotify is afgebroken ('+p.get('error')+').');return false}
  let v=null;try{v=sessionStorage.getItem('leren-sp-v')||localStorage.getItem('leren-sp-v')}catch(e){}
  try{await tokenAanvraag({grant_type:'authorization_code',code:p.get('code'),redirect_uri:REDIR,code_verifier:v||''});return true}
  catch(e){melding('Inloggen bij Spotify mislukt.');fout(e);return false}
}
async function access(){
  const t=tok();if(!t)throw {s:'login'};
  if(Date.now()<t.t)return t.a;
  try{await tokenAanvraag({grant_type:'refresh_token',refresh_token:t.r})}catch(e){zetTok(null);throw {s:'login'}}
  return tok().a;
}
async function api(path,opt={}){
  const a=await access();
  const r=await fetch('https://api.spotify.com/v1'+path,{...opt,headers:{Authorization:'Bearer '+a,'Content-Type':'application/json'}});
  if(r.status===204||r.status===202)return null;
  const txt=await r.text().catch(()=>'');let j=null;try{j=JSON.parse(txt)}catch(e){}
  if(r.status===401){zetTok(null);throw {s:'login'}}
  if(!r.ok)throw {s:r.status,reden:j?.error?.reason||j?.error?.message||'',pad:path.split('?')[0],raw:txt.slice(0,400)};
  return j;
}

// ---------- volgorde ----------
function rng(a){return()=>{a|=0;a=a+0x6D2B79F5|0;let t=Math.imul(a^a>>>15,1|a);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296}}
function hussel(L,seed){const r=rng(seed),a=L.slice();for(let i=a.length-1;i>0;i--){const j=Math.floor(r()*(i+1));[a[i],a[j]]=[a[j],a[i]]}return a}
function maakQ(){const gedaan=new Set([...K.j,...K.n]);Q=hussel(T,K.seed).filter(t=>!gedaan.has(t[0]));pos=0}

// ---------- kaarten ----------
const DEK={
 lp:'<div class="dek"><div class="sp"><div class="draai plaat"><i class="lab"></i></div><i class="glans"></i><i class="arm"></i></div></div>',
 cd:'<div class="dek"><div class="sp"><div class="draai plaat"><i class="lab"></i></div><i class="glans"></i></div></div>',
 cas:'<div class="dek"><div class="sp"><i class="etiket"></i><div class="raam"><i class="draai spoel"></i><i class="draai spoel"></i></div></div></div>',
 radio:'<div class="dek"><div class="sp"><i class="rooster"></i><div class="vu"><i class="schaal"></i><i class="naald"></i><i class="lab"></i></div><i class="rooster"></i></div></div>',
 spk:'<div class="dek"><div class="sp"><div class="box"><i class="kegel"></i><i class="kegel klein"></i></div><i class="lab"></i><div class="box"><i class="kegel"></i><i class="kegel klein"></i></div></div></div>'};
const PIJL='<svg viewBox="0 0 64 64" aria-hidden="true"><path d="M52 56 C52 30 40 16 14 16" fill="none" stroke="currentColor" stroke-width="7" stroke-linecap="round"/><path d="M24 4 L10 16 L24 28" fill="none" stroke="currentColor" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/></svg>';
function hash(x){let h=2166136261;for(let i=0;i<x.length;i++)h=Math.imul(h^x.charCodeAt(i),16777619)>>>0;return h}
// de platenspeler komt bij Dana vaker langs: LP 40%, de andere vier elk 15%
const SPELERS=['lp','lp','lp','lp','lp','lp','lp','lp','cd','cd','cd','cas','cas','cas','radio','radio','radio','spk','spk','spk'];
function stijl(t){return SPELERS[hash(t[0])%SPELERS.length]}
function plaatSoort(t){const h=hash('plaat|'+t[0]);return h%2?0:1+(h>>>1)%7}
function tel(){$('swJa').textContent=K.j.length;$('swNee').textContent=K.n.length;$('swTe').textContent=Math.max(0,T.length-K.j.length-K.n.length)}
function kaart(t,back){
  const h=!back&&hoes[t[0]],sty=back?'':stijl(t);
  return `<div class="swc${back?' back':''}${h?' heeft':''} st-${sty}${sty==='lp'?' lpv'+plaatSoort(t):''}"${h?` style="--hoes:url('${h}')"`:''}><span class="stamp ja">BEWAREN</span><span class="stamp nee">NIET</span>
<div class="rk">${t[4]?esc(t[4]):''}</div><h2>${esc(t[2])}</h2>
<div class="song">${titel(t)?esc(titel(t)):'…'}</div>
${t[3]?`<div class="co">met ${esc(t[3])}</div>`:''}
${!back&&modus==='B'?`<div class="emb"><iframe src="https://open.spotify.com/embed/track/${t[0]}?utm_source=generator" allow="autoplay; clipboard-write; encrypted-media; fullscreen; picture-in-picture" loading="lazy"></iframe></div>`:''}
${back||modus!=='A'?'<div class="eq"><i></i><i></i><i></i><i></i><i></i></div>':DEK[sty]}
<div class="hint"><span class="hn">${PIJL}niet</span><span class="hj">${PIJL}bewaren</span></div></div>`}
function teken(){
  const a=Q[pos],b=Q[pos+1],st=$('swStage');tel();
  if(!a){st.innerHTML='<div class="swc"><h2>Klaar!</h2><p>Je hebt alle nummers gehad. Kijk bij ♥ Mijn lijst wat je bewaard hebt.</p></div>';return}
  st.innerHTML=(b?kaart(b,true):'')+kaart(a,false);
  const c=st.lastElementChild;c.classList.toggle('playing',speelt&&modus==='A');veeg(c);
}
function veeg(c){
  let x0=null,dx=0;
  c.addEventListener('pointerdown',e=>{if(e.target.closest('button,iframe,.emb'))return;x0=e.clientX;dx=0;c.setPointerCapture(e.pointerId);c.style.transition='none'});
  c.addEventListener('pointermove',e=>{if(x0===null)return;dx=e.clientX-x0;c.style.transform=`translateX(${dx}px) rotate(${dx/18}deg)`;c.querySelector('.stamp.ja').style.opacity=Math.max(0,dx/100);c.querySelector('.stamp.nee').style.opacity=Math.max(0,-dx/100)});
  const los=()=>{if(x0===null)return;x0=null;c.style.transition='transform .25s';
    if(Math.abs(dx)>100){const r=dx>0;c.style.transform=`translateX(${r?600:-600}px) rotate(${r?30:-30}deg)`;bezig=true;setTimeout(()=>{bezig=false;kies(r?'ja':'nee')},180)}
    else{c.style.transform='';c.querySelectorAll('.stamp').forEach(s=>s.style.opacity=0)}};
  c.addEventListener('pointerup',los);c.addEventListener('pointercancel',los);
}
function kies(k){
  const t=Q[pos];if(!t||bezig)return;
  if(k==='ja')K.j.push(t[0]);else if(k==='nee')K.n.push(t[0]);
  hist.push({pos,k});save();pos++;teken();speel();
}

// ---------- afspelen via de Web API ----------
async function apparaat(){
  const j=await api('/me/player/devices');const d=j?.devices||[];
  const g=d.find(x=>x.is_active&&x.type==='Smartphone')||d.find(x=>x.type==='Smartphone')||d.find(x=>x.is_active)||d[0];dev=g?.id||null;
  if(!dev)throw {s:404,reden:'NO_ACTIVE_DEVICE',pad:'/me/player/devices'};
}
async function hoesLezen(id,my){
  for(const w of [800,1500,2500]){await wacht(w);if(my!==gen)return;
    let p=null;try{p=await api('/me/player/currently-playing')}catch(e){return}
    const it=p?.item;if(!it||it.id!==id)continue;
    const im=it.album?.images||[];const u=(im.find(x=>x.width&&x.width<=320&&x.width>=200)||im[0])?.url;
    if(u){hoes[id]=u;const el=document.querySelector('.swc:not(.back)');if(el){el.style.setProperty('--hoes',`url('${u}')`);el.classList.add('heeft')}}
    if(it.name&&!byId[id]?.[1]&&!K.tt[id]){K.tt[id]=it.name;save();const so=document.querySelector('.swc:not(.back) .song');if(so)so.textContent=it.name}
    return}
}
async function speelUris(uris,my){
  if(!dev)await apparaat();
  try{await api('/me/player/play?device_id='+encodeURIComponent(dev),{method:'PUT',body:JSON.stringify({uris,position_ms:0})})}
  catch(e){if(e?.s===404){dev=null;await apparaat();await api('/me/player/play?device_id='+encodeURIComponent(dev),{method:'PUT',body:JSON.stringify({uris,position_ms:0})})}else throw e}
}
function foutAfspelen(e){
  speelt=false;
  if(e?.s==='login')melding('Log in bij Spotify om af te spelen.','Inloggen bij Spotify',login);
  else if(e?.s===404){dev=null;melding('Je telefoon is niet bereikbaar voor Spotify. Open de Spotify-app, laat iets kort spelen en tik dan hieronder.','Opnieuw verbinden',()=>{melding('');speel()})}
  else if(e?.s===429)melding('Spotify zegt: even te veel. Wacht een paar minuten en tik dan hieronder.','Opnieuw proberen',()=>{melding('');speel()});
  else if(e?.s===403)melding('Spotify weigert dit. Misschien staat jouw Spotify-account nog niet bij Marcels app. Kopieer de foutmelding hieronder voor Marcel.','Opnieuw proberen',()=>{melding('');speel()});
  else melding('Spotify gaf een fout. Probeer opnieuw of swipe verder.','Opnieuw proberen',()=>{melding('');speel()});
  if(e?.s!=='login')fout(e);
}
async function speel(){
  if(modus!=='A')return;const t=Q[pos];if(!t)return;const my=++gen;
  try{await speelUris(['spotify:track:'+t[0]],my);if(my!==gen)return;
    speelt=true;$('swPauze').textContent='❚❚';document.querySelector('.swc:not(.back)')?.classList.add('playing');melding('');$('fout').hidden=true;
    hoesLezen(t[0],my)}
  catch(e){if(my===gen)foutAfspelen(e)}
}

// ---------- schermen ----------
function scherm(w){if(w!=='luister'){luister=false;clearTimeout(lt)}$('swLuister').hidden=w!=='luister';$('swKies').hidden=w!=='kies';$('swSpel').hidden=w!=='spel';$('swLijst').hidden=w!=='lijst';$('naarLijst').hidden=w==='lijst';$('naarStart').hidden=w==='kies'}
function kiesScherm(){scherm('kies');const ingelogd=!!tok();
  $('startA').textContent=ingelogd?'Start: speel via mijn Spotify-app':'Inloggen bij Spotify en starten';$('uitlog').hidden=!ingelogd;$('startL').textContent='▶ Luister naar mijn favorieten ('+K.j.length+')';$('startL').hidden=!K.j.length;
  const wie=localStorage.getItem('leren-wie');$('wieMelding').textContent=wie&&wie!=='dana'?'Let op: deze site staat nu op "'+wie+'". Je keuzes worden voor '+wie+' bewaard, niet voor Dana.':'';tel()}
function start(m){modus=m;maakQ();hist=[];scherm('spel');$('swPauze').hidden=m!=='A';melding('');teken();speel()}
function stop(){if(modus==='A'&&speelt)api('/me/player/pause',{method:'PUT'}).catch(()=>{});speelt=false}
function lijstScherm(){
  scherm('lijst');const L=K.j.slice().reverse().map(id=>byId[id]).filter(Boolean);
  $('swLijst').innerHTML=`<h3>Mijn lijst (${L.length})</h3>
<div class="knoppen"><button id="lSpeel">▶ Speel mijn keuzes door elkaar</button><button id="lKop">Kopieer lijst</button></div>
<p class="swn">Tip: in Spotify maak je zelf een afspeellijst. Met ▶ speel je een nummer, met ↗ open je het in Spotify en tik je daar op ··· → Toevoegen aan afspeellijst.</p>
${L.map(t=>`<div class="rij" data-id="${t[0]}"><div><b>${esc(titel(t)||'(titel volgt)')}</b><small>${esc(t[2])}${t[3]?' · met '+esc(t[3]):''}${t[4]?' · '+esc(t[4]):''}</small></div><button class="r1" aria-label="Speel">▶</button><a href="https://open.spotify.com/track/${t[0]}" target="_blank" rel="noopener" aria-label="Open in Spotify">↗</a><button class="r2" aria-label="Weghalen">✕</button></div>`).join('')||'<p>Nog niets bewaard. Swipe naar rechts om een nummer te bewaren.</p>'}`;
  $('lSpeel').onclick=()=>luisterStart();
  $('lKop').onclick=()=>{const t=L.map(x=>(titel(x)||'?')+' — '+x[2]+(x[3]?' (met '+x[3]+')':'')+'  https://open.spotify.com/track/'+x[0]).join('\n');navigator.clipboard?.writeText(t).then(()=>$('lKop').textContent='Gekopieerd ✓',()=>{})};
  $('swLijst').querySelectorAll('.rij').forEach(r=>{const id=r.dataset.id;
    r.querySelector('.r1').onclick=()=>luisterStart(id);
    r.querySelector('.r2').onclick=()=>{if(!confirm('Dit nummer uit je lijst halen?'))return;K.j=K.j.filter(x=>x!==id);save();lijstScherm()}});
}

// ---------- luisteren naar de favorieten: speler in beeld, Spotify speelt de rij zelf af ----------
let LQ=[],luister=false,lt=null,lNu=null;
function volg(ms){clearTimeout(lt);if(luister)lt=setTimeout(peil,ms)}
async function luisterStart(eerst){
  const ids=K.j.filter(id=>byId[id]);if(!ids.length)return;if(!tok())return login();
  LQ=hussel(ids.filter(x=>x!==eerst),Date.now()>>>0);if(eerst)LQ.unshift(eerst);LQ=LQ.slice(0,100);
  modus='A';scherm('luister');luister=true;melding('');lNu=null;toonL(byId[LQ[0]],null,false);
  try{await speelUris(LQ.map(id=>'spotify:track:'+id));speelt=true;$('lPauze').textContent='❚❚';volg(1200)}
  catch(e){foutAfspelen(e)}
}
function toonL(t,it,speeltNu){
  if(!t&&it)t=[it.id,it.name,(it.artists||[])[0]?.name||'',(it.artists||[]).slice(1).map(a=>a.name).join(', '),(it.album?.release_date||'').slice(0,4)];
  if(!t){$('lStage').innerHTML='<div class="swc"><h2>Even wachten…</h2><p>Spotify speelt nu niets af. Tik op ▶ of op ⏭.</p></div>';return}
  const im=it?.album?.images||[];const u=(im.find(x=>x.width&&x.width<=320&&x.width>=200)||im[0])?.url;if(u)hoes[t[0]]=u;
  if(it?.name&&!t[1]&&!K.tt[t[0]]){K.tt[t[0]]=it.name;save()}
  const n=LQ.indexOf(t[0]);$('lInfo').textContent='Mijn favorieten, door elkaar'+(n>=0?' · nummer '+(n+1)+' van '+LQ.length:'');
  $('lStage').innerHTML=kaart(t,false);const c=$('lStage').lastElementChild;c.classList.toggle('playing',!!speeltNu);
}
async function peil(){
  if(!luister)return;let p=null;
  try{p=await api('/me/player/currently-playing')}catch(e){return volg(20000)}
  if(!luister)return;const it=p?.item;
  if(!it){toonL(null);return volg(30000)}
  speelt=!!p.is_playing;$('lPauze').textContent=speelt?'❚❚':'▶';
  if(it.id!==lNu||!document.querySelector('#lStage .swc')){lNu=it.id;toonL(byId[it.id],it,speelt)}
  else document.querySelector('#lStage .swc')?.classList.toggle('playing',speelt);
  // pas weer kijken als het nummer bijna af is (spaart Spotify-verzoeken)
  const rest=(it.duration_ms||0)-(p.progress_ms||0);
  volg(speelt?Math.min(Math.max(rest+1500,2500),300000):60000);
}
async function lKnop(pad,methode){try{if(!dev)await apparaat();await api(pad+(pad.includes('?')?'&':'?')+'device_id='+encodeURIComponent(dev),{method:methode});volg(900)}catch(e){foutAfspelen(e)}}
$('lVorig').onclick=()=>lKnop('/me/player/previous','POST');
$('lVolg').onclick=()=>lKnop('/me/player/next','POST');
$('lPauze').onclick=async()=>{if(speelt){await lKnop('/me/player/pause','PUT');speelt=false;$('lPauze').textContent='▶';document.querySelector('#lStage .swc')?.classList.remove('playing')}else{await lKnop('/me/player/play','PUT');speelt=true;$('lPauze').textContent='❚❚'}};
$('lNaarLijst').onclick=()=>lijstScherm();
$('startL').onclick=()=>luisterStart();
document.addEventListener('visibilitychange',()=>{if(document.visibilityState==='visible'&&luister)volg(300)});

// ---------- knoppen ----------
$('startA').onclick=()=>tok()?start('A'):login();
$('startB').onclick=()=>start('B');
$('uitlog').onclick=()=>{zetTok(null);kiesScherm()};
$('naarLijst').onclick=()=>{if(!$('swSpel').hidden)stop();lijstScherm()};
$('naarStart').onclick=()=>{stop();kiesScherm()};
$('swJaB').onclick=()=>kies('ja');$('swNeeB').onclick=()=>kies('nee');
$('swOver').onclick=()=>{const t=Q[pos];if(!t)return;Q.push(Q.splice(pos,1)[0]);teken();speel()};
$('swPauze').onclick=async()=>{try{if(speelt){await api('/me/player/pause',{method:'PUT'});speelt=false;$('swPauze').textContent='▶';document.querySelector('.swc:not(.back)')?.classList.remove('playing')}else speel()}catch(e){foutAfspelen(e)}};
$('swTerug').onclick=()=>{const h=hist.pop();if(!h)return;const t=Q[h.pos];if(h.k==='ja')K.j=K.j.filter(x=>x!==t[0]);else K.n=K.n.filter(x=>x!==t[0]);save();pos=h.pos;teken();speel()};
document.addEventListener('keydown',e=>{if($('swSpel').hidden)return;if(e.key==='ArrowRight')kies('ja');if(e.key==='ArrowLeft')kies('nee')});

fetch('dana-nummers.json?v=1').then(r=>r.json()).then(async j=>{T=j;byId={};for(const t of T)byId[t[0]]=t;
  const terug=await terugVanSpotify();
  if(terug&&tok())start('A');else kiesScherm();
}).catch(e=>{melding('Kon de nummerlijst niet laden. Probeer het opnieuw.');fout(e)});
window.DANA={get K(){return K},get Q(){return Q}};
})();
