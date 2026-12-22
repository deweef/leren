/* KINK-swipe: per kaart één artiest + nummer, rechts = bewaren, links = weg.
   A: bedient je eigen Spotify-app via de Spotify Web API (eigen Spotify-app van Marcel, inloggen met PKCE, geen server nodig).
      Speelt vanaf 45% van het nummer. Sleutels in localStorage onder 'leren-spotify' (leren-* wordt niet gesynchroniseerd).
   B: reserve zonder inloggen: de Spotify-speler in de pagina (iPhone: tik op ▶ in de speler, 30 s-fragment).
   Keuzes gaan in dezelfde opslag als de vinkjes (KINK.S.c), dus leerlog synchroniseert ze. */
(function(){
const SPOTIFY_ID='89ec06d74c5444a3810a096fe075d5c4'; // Client ID van Marcels Spotify-app (developer.spotify.com); leeg = alleen B
const REDIR=location.origin+location.pathname;
const SCOPES='user-modify-playback-state user-read-playback-state';
const TK='leren-spotify';
const $=i=>document.getElementById(i);
const esc=s=>String(s??'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const okId=s=>typeof s==='string'&&/^[A-Za-z0-9]{10,}$/.test(s);
let Q=[],pos=0,ti=0,hist=[],modus=null,dev=null,speelt=false,gen=0,bezig=false,dur={},gevonden={};

// ---------- Spotify-inlog (PKCE) ----------
const tok=()=>{try{return JSON.parse(localStorage.getItem(TK)||'null')}catch(e){return null}};
const zetTok=t=>{try{t?localStorage.setItem(TK,JSON.stringify(t)):localStorage.removeItem(TK)}catch(e){}};
const b64=b=>btoa(String.fromCharCode(...new Uint8Array(b))).replace(/\+/g,'-').replace(/\//g,'_').replace(/=+$/,'');
async function login(){
  const v=b64(crypto.getRandomValues(new Uint8Array(48)));
  const ch=b64(await crypto.subtle.digest('SHA-256',new TextEncoder().encode(v)));
  try{sessionStorage.setItem('leren-sp-v',v)}catch(e){}
  zetTok(null);location.href='https://accounts.spotify.com/authorize?'+new URLSearchParams({response_type:'code',client_id:SPOTIFY_ID,scope:SCOPES,redirect_uri:REDIR,code_challenge_method:'S256',code_challenge:ch,state:'kink',show_dialog:'true'});
}
async function tokenAanvraag(body){
  const r=await fetch('https://accounts.spotify.com/api/token',{method:'POST',headers:{'Content-Type':'application/x-www-form-urlencoded'},body:new URLSearchParams({client_id:SPOTIFY_ID,...body})});
  const j=await r.json();if(!r.ok)throw new Error(j.error_description||j.error||'inloggen mislukt');
  const old=tok()||{};zetTok({a:j.access_token,r:j.refresh_token||old.r,t:Date.now()+(j.expires_in-60)*1000,sc:j.scope??old.sc??''});
}
async function terugVanSpotify(){
  const p=new URLSearchParams(location.search);if(p.get('state')!=='kink')return false;
  history.replaceState(null,'',REDIR);
  if(p.get('error')){alertje('Inloggen bij Spotify is afgebroken.');return true}
  let v=null;try{v=sessionStorage.getItem('leren-sp-v')}catch(e){}
  try{await tokenAanvraag({grant_type:'authorization_code',code:p.get('code'),redirect_uri:REDIR,code_verifier:v||''})}catch(e){alertje('Inloggen bij Spotify mislukt: '+e.message)}
  return true;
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
  if(r.status===204)return null;
  let j=null;try{j=await r.json()}catch(e){}
  if(r.status===401){zetTok(null);throw {s:'login'}}
  if(!r.ok)throw {s:r.status,reden:j?.error?.reason||j?.error?.message||'',pad:path.split('?')[0]};
  return j;
}

// ---------- kaarten ----------
const K=()=>window.KINK;
const hoes={};
// spelers: het hoesje (--hoes) komt in het midden van de plaat / cd / cassette / tussen de speakers
const DEK={
 lp:'<div class="dek"><div class="sp"><div class="draai plaat"><i class="lab"></i></div><i class="glans"></i><i class="arm"></i></div></div>',
 cd:'<div class="dek"><div class="sp"><div class="draai plaat"><i class="lab"></i></div><i class="glans"></i></div></div>',
 cas:'<div class="dek"><div class="sp"><i class="etiket"></i><div class="raam"><i class="draai spoel"></i><i class="draai spoel"></i></div></div></div>',
 radio:'<div class="dek"><div class="sp"><i class="rooster"></i><div class="vu"><i class="schaal"></i><i class="naald"></i><i class="lab"></i></div><i class="rooster"></i></div></div>',
 spk:'<div class="dek"><div class="sp"><div class="box"><i class="kegel"></i><i class="kegel klein"></i></div><i class="lab"></i><div class="box"><i class="kegel"></i><i class="kegel klein"></i></div></div></div>'};
// gebogen pijl: vanaf onder-midden met een boog omhoog naar de zijkant, zoals je vinger veegt (rechts = gespiegeld via CSS)
const PIJL='<svg viewBox="0 0 64 64" aria-hidden="true"><path d="M52 56 C52 30 40 16 14 16" fill="none" stroke="currentColor" stroke-width="7" stroke-linecap="round"/><path d="M24 4 L10 16 L24 28" fill="none" stroke="currentColor" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/></svg>';
// per nummer willekeurig (maar vast) een speler: plaat, cd, cassette, radio of speakers
function hash(x){let h=2166136261;for(let i=0;i<x.length;i++)h=Math.imul(h^x.charCodeAt(i),16777619)>>>0;return h}
function stijl(a){return ['lp','cd','cas','radio','spk'][hash(a.k+'|'+ti)%5]}
// LP: ongeveer de helft gewoon zwart (0), de rest een bijzondere plaat (1-7)
function plaatSoort(a){const h=hash('plaat|'+a.k+'|'+ti);return h%2?0:1+(h>>>1)%7}

const tracks=a=>a._t||(a._t=a.tr.length?a.tr.map(t=>({...t,s:okId(t.s)?t.s:null})):[{t:'',pop:1,b:{},n:0,y:['','']}]);
const bewaard=a=>{const k=K().S.c[a.k];return (k?.tr?.length||0)+(k?.e?1:0)};
const lists=b=>Object.entries(b).map(([l,p])=>l+' #'+p).join(' · ');
function tel(){const c=K().S.c;let j=0,n=0;for(const v of Object.values(c)){if(v.st==='ja')j++;if(v.st==='nee')n++}
  $('swJa').textContent=j;$('swNee').textContent=n;$('swTe').textContent=K().A.filter(a=>!c[a.k]?.st&&(modus!=='A'||a.tr.length)).length}
function kaart(a,back){const t=tracks(a)[back?0:ti]||tracks(a)[0],n=tracks(a).length;
  const h=!back&&t.s&&hoes[t.s],sty=back?'':stijl(a);
  return `<div class="swc${back?' back':''}${h?' heeft':''} st-${sty}${sty==='lp'?' lpv'+plaatSoort(a):''}"${h?` style="--hoes:url('${h}')"`:''}><span class="stamp ja">BEWAREN</span><span class="stamp nee">NIET</span>
<div class="rk">#${a.rank} van ${K().A.length}${n>1?` · nummer ${(back?0:ti)+1} van ${n}`:''}${!back&&bewaard(a)?` · ${bewaard(a)} bewaard`:''}</div><h2>${esc(a.a)}</h2>
<div class="song">${t.t?esc(t.t):'Populair nummer…'}</div>
<div class="mt">${t.pop?'Staat alleen met albums in de lijsten'+(a.al.length?': '+esc(a.al.slice(0,2).map(x=>x.t).join(', ')):''):esc(lists(t.b))+(t.n>1?` · ${t.n}× genoteerd`:'')+(!t.y?'':' · '+(t.y[0]===t.y[1]?t.y[0]:t.y[0]+'–'+t.y[1]))}</div>
${!back&&modus==='B'?'<div class="emb" id="swEmb"></div>':''}
${back||modus!=='A'?'<div class="eq"><i></i><i></i><i></i><i></i><i></i></div>':DEK[sty]}
<div class="hint"><span class="hn">${PIJL}niet</span><span class="hj">${PIJL}bewaren</span></div></div>`}
function teken(){
  const a=Q[pos],b=Q[pos+1],st=$('swStage');
  if(!a){st.innerHTML='<div class="swc"><h2>Klaar!</h2><p>Alle artiesten zijn langs geweest. Zeg tegen Claude dat je klaar bent, dan maakt Claude de afspeellijst.</p></div>';tel();return}
  st.innerHTML=(b?kaart(b,true):'')+kaart(a,false);
  const c=st.lastElementChild;c.classList.toggle('playing',speelt&&modus==='A');veeg(c);tel();
  if(modus==='B')embed();
}
function veeg(c){
  let x0=null,dx=0;
  c.addEventListener('pointerdown',e=>{if(e.target.closest('button,iframe,.emb'))return;x0=e.clientX;dx=0;c.setPointerCapture(e.pointerId);c.style.transition='none'});
  c.addEventListener('pointermove',e=>{if(x0===null)return;dx=e.clientX-x0;c.style.transform=`translateX(${dx}px) rotate(${dx/18}deg)`;c.querySelector('.stamp.ja').style.opacity=Math.max(0,dx/100);c.querySelector('.stamp.nee').style.opacity=Math.max(0,-dx/100);if(speelt)zetVol(vol*(1-Math.min(1,Math.abs(dx)/160)))});
  const los=()=>{if(x0===null)return;x0=null;c.style.transition='transform .25s';
    if(Math.abs(dx)>100){const r=dx>0;c.style.transform=`translateX(${r?600:-600}px) rotate(${r?30:-30}deg)`;bezig=true;setTimeout(()=>{bezig=false;kies(r?'ja':'nee')},180)}
    else{c.style.transform='';c.querySelectorAll('.stamp').forEach(s=>s.style.opacity=0);if(speelt)zetVol(vol,true)}};
  c.addEventListener('pointerup',los);c.addEventListener('pointercancel',los);
}
function kies(keuze){
  // per nummer: rechts = dit nummer bewaren, links = dit nummer niet; daarna het volgende nummer van dezelfde band
  const a=Q[pos];if(!a||bezig)return;const t=tracks(a)[ti];const c=K().S.c;
  hist.push({pos,ti,oud:c[a.k]?JSON.parse(JSON.stringify(c[a.k])):null});
  const k={tr:[],e:'',...(c[a.k]||{})};k.tr=[...(k.tr||[])];
  if(keuze==='ja'&&t.t){if(t.pop)k.e=t.t;else if(!k.tr.includes(t.t))k.tr.push(t.t)}
  c[a.k]=k;
  if(ti+1<tracks(a).length){k.i=ti+1;K().save();ti++;teken();speel();return}
  bandKlaar();
}
function bandKlaar(metHist){
  const a=Q[pos];if(!a)return;const c=K().S.c;
  if(metHist)hist.push({pos,ti,oud:c[a.k]?JSON.parse(JSON.stringify(c[a.k])):null});
  const k={tr:[],e:'',...(c[a.k]||{})};delete k.i;k.st=(k.tr?.length||k.e)?'ja':'nee';c[a.k]=k;K().save();
  pos++;volgende();teken();speel();
}
function volgende(){const c=K().S.c;while(Q[pos]&&(c[Q[pos].k]?.st||(modus==='A'&&!Q[pos].tr.length)))pos++;ti=Q[pos]?Math.min(c[Q[pos].k]?.i||0,tracks(Q[pos]).length-1):0}

// ---------- A: afspelen via de Web API ----------
function melding(t,knop){const m=$('swMsg');m.innerHTML=t?esc(t)+(knop?`<br><button id="swOpn">${esc(knop)}</button>`:''):'';m.hidden=!t;
  if(knop)$('swOpn').onclick=()=>knop.startsWith('Inloggen')?login():(dev=null,speel())}
async function zoekId(a,t){
  const k=a.k+'|'+t.t;if(k in gevonden)return gevonden[k];
  const q=t.t?`track:${t.t} artist:${a.a}`:`artist:${a.a}`;
  let j=await api('/search?'+new URLSearchParams({q,type:'track',limit:'1',market:'from_token'}));
  let it=j?.tracks?.items?.[0];
  if(!it&&t.t){j=await api('/search?'+new URLSearchParams({q:t.t+' '+a.a,type:'track',limit:'1',market:'from_token'}));it=j?.tracks?.items?.[0]}
  gevonden[k]=it?{id:it.id,d:it.duration_ms,n:it.name}:null;return gevonden[k];
}
async function duur(id){if(dur[id])return dur[id];const j=await api('/tracks/'+id);dur[id]=j?.duration_ms||0;return dur[id]}
// volume: alleen als Spotify het voor dit toestel toestaat (supports_volume); anders geen faden
let volMag=false,vol=60,volNu=null,volT=0,volWacht=null;
async function zetVol(v,nu){v=Math.round(Math.max(0,Math.min(100,v)));if(!volMag||v===volNu)return;
  const doe=async()=>{volWacht=null;volT=Date.now();volNu=v;try{await api('/me/player/volume?volume_percent='+v+'&device_id='+encodeURIComponent(dev),{method:'PUT'})}catch(e){if(e?.s===403)volMag=false}};
  if(nu||Date.now()-volT>250)return doe();clearTimeout(volWacht?.t);volWacht={t:setTimeout(doe,250-(Date.now()-volT))}}
async function fadeIn(my){for(let i=1;i<=6;i++){if(my!==gen)return;await zetVol(vol*i/6,true);await new Promise(r=>setTimeout(r,450))}}
async function apparaat(){
  const j=await api('/me/player/devices');const d=j?.devices||[];
  const g=d.find(x=>x.is_active&&x.type==='Smartphone')||d.find(x=>x.type==='Smartphone')||d.find(x=>x.is_active)||d[0];dev=g?.id||null;
  volMag=!!g?.supports_volume&&g.volume_percent!=null;if(volMag&&g.volume_percent>5)vol=g.volume_percent;
  if(!dev)throw {s:404,reden:'NO_ACTIVE_DEVICE'};
}
let zoekenMag=true;
async function speel(vanaf){
  if(modus!=='A')return;const a=Q[pos];if(!a)return;const my=++gen;const t=tracks(a)[ti];
  try{
    if(!t.s){
      let f=null;
      if(zoekenMag){try{f=await zoekId(a,t)}catch(e){if(e?.s===403){zoekenMag=false}else throw e}}
      if(my!==gen)return;
      if(!f){melding(zoekenMag?'Dit nummer staat niet op Spotify. Swipe verder.':'Van dit nummer heb ik nog geen Spotify-link, dus het speelt niet af. Swipe op de titel of tik op Klaar met band.');speelt=false;return}
      t.s=f.id;if(!t.t){t.t=f.n;const so=document.querySelector('.swc:not(.back) .song');if(so)so.textContent=f.n}}
    if(!dev)await apparaat();
    // bekend nummer (lengte al gezien): meteen op 45%. Anders stil starten (als volume mag) of op 1:00, en daarna naar 45%
    const bekend=dur[t.s],midden=bekend>60000?Math.floor(bekend*0.45):0;
    if(vanaf!=='begin'&&!bekend)await zetVol(0,true);
    await api('/me/player/play?device_id='+encodeURIComponent(dev),{method:'PUT',body:JSON.stringify({uris:['spotify:track:'+t.s],position_ms:vanaf==='begin'?0:bekend?midden:(volMag?0:60000)})});
    if(vanaf==='begin'||bekend)zetVol(vol,true);
    vooruit();
    speelt=true;$('swPauze').textContent='❚❚';document.querySelector('.swc:not(.back)')?.classList.add('playing');melding('');
    // lengte en hoesje lezen we uit de speler zelf (geen catalogus-opvraag nodig), dan naar 45%
    for(const w of [700,1200,1500]){await new Promise(r=>setTimeout(r,w));if(my!==gen)return;
      let p=null;try{p=await api('/me/player/currently-playing')}catch(e){}
      const it=p?.item;if(!it||it.id!==t.s)continue;
      const im=it.album?.images||[];const u=(im.find(x=>x.width&&x.width<=320&&x.width>=200)||im[0])?.url;
      if(u){hoes[t.s]=u;const el=document.querySelector('.swc:not(.back)');if(el){el.style.setProperty('--hoes',`url('${u}')`);el.classList.add('heeft')}}
      dur[t.s]=it.duration_ms;
      if(vanaf!=='begin'&&!bekend){if(it.duration_ms>60000)await api('/me/player/seek?position_ms='+Math.floor(it.duration_ms*0.45)+'&device_id='+encodeURIComponent(dev),{method:'PUT'});fadeIn(my)}
      break}
    if(vanaf!=='begin'&&!bekend&&my===gen&&volNu===0)fadeIn(my);
  }catch(e){
    if(my!==gen)return;speelt=false;
    if(e?.s==='login')melding('Log in bij Spotify om af te spelen.','Inloggen bij Spotify');
    else if(e?.s===404){dev=null;melding('Je iPhone is niet bereikbaar voor Spotify. Open Spotify, laat iets spelen en tik dan hieronder.','Opnieuw verbinden')}
    else if(e?.s===403&&/scope/i.test(e.reden||''))melding('Spotify weigert '+e.pad+' (gekregen: '+(tok()?.sc||'geen')+'). Stuur Claude een screenshot.','Opnieuw verbinden');
    else if(e?.s===403)melding('Spotify weigert het afspelen'+(e.reden?' ('+e.reden+')':'')+' bij '+e.pad+'. Stuur Claude een screenshot.','Opnieuw verbinden');
    else melding('Spotify gaf een fout ('+(e?.s||e?.message||'onbekend')+(e?.pad?' bij '+e.pad:'')+'). Probeer opnieuw of swipe verder.','Opnieuw verbinden');
  }
}
// lengte van de volgende nummers vooraf ophalen, zodat ze meteen op 45% starten (zonder sprong); stopt als Spotify dit weigert
let lengteMag=true;
async function vooruit(){if(!lengteMag||modus!=='A')return;const L=[];
  for(let p=pos,t=ti;p<Q.length&&L.length<4;p++,t=0){for(const x of tracks(Q[p]).slice(p===pos?t:0,(p===pos?t:0)+2))if(x.s&&!dur[x.s])L.push(x.s);}
  if(!L.length)return;try{const j=await api('/tracks?ids='+L.slice(0,2).join(','));for(const x of j?.tracks||[])if(x?.id)dur[x.id]=x.duration_ms}catch(e){if(e?.s===403||e?.s===404||e?.s===429)lengteMag=false}}

// ---------- B: Spotify-speler in de pagina ----------
let ifApi=null,ctl=null,ctlKlaar=false,wilUri=null;
function embed(){
  const a=Q[pos],t=tracks(a)[ti],el=$('swEmb');if(!el)return;
  if(!t.s){el.innerHTML=`<a class="swl" href="https://open.spotify.com/search/${encodeURIComponent((t.t?t.t+' ':'')+a.a)}" target="_blank" rel="noopener">Zoek op Spotify ↗</a>`;ctl=null;return}
  wilUri='spotify:track:'+t.s;
  if(!ifApi){if(!window.__spApi){window.__spApi=1;window.onSpotifyIframeApiReady=x=>{ifApi=x;embed()};const s=document.createElement('script');s.src='https://open.spotify.com/embed/iframe-api/v1';s.async=true;document.body.appendChild(s)}return}
  const host=document.createElement('div');el.innerHTML='';el.appendChild(host);ctlKlaar=false;
  ifApi.createController(host,{uri:wilUri,width:'100%',height:80},c=>{ctl=c;c.addListener('ready',()=>{ctlKlaar=true;try{c.play()}catch(e){}})});
}

// ---------- scherm ----------
function alertje(t){const m=$('swMsg');if(m){m.textContent=t;m.hidden=false}}
function open(m){
  modus=m;Q=K().A.slice();pos=0;hist=[];volgende();
  $('sw').hidden=false;document.body.style.overflow='hidden';$('swKies').hidden=true;$('swSpel').hidden=false;
  $('swMode').textContent=m==='A'?'Speelt via je Spotify-app':'Tik op ▶ in de speler';
  $('swPauze').hidden=$('swHeel').hidden=m!=='A';
  melding('');teken();speel();
}
function dicht(){$('sw').hidden=true;document.body.style.overflow='';if(modus==='A'&&speelt)api('/me/player/pause',{method:'PUT'}).catch(()=>{});speelt=false;modus=null;K().render()}
function kiesScherm(){
  $('sw').hidden=false;document.body.style.overflow='hidden';$('swKies').hidden=false;$('swSpel').hidden=true;
  const heeft=!!SPOTIFY_ID,ingelogd=!!tok();
  $('swA').textContent=ingelogd?'Start: speel via mijn Spotify-app':'Inloggen bij Spotify en starten';
  $('swA').disabled=!heeft;$('swAuit').textContent=heeft?'Nummers starten vanzelf halverwege op je iPhone (Spotify Premium).':'Nog niet ingesteld: Claude heeft eerst de Client ID van je Spotify-app nodig.';
  $('swUit').hidden=!ingelogd;tel();
}
// ▶ in de gewone lijst: met Spotify-login gewoon op de achtergrond afspelen i.p.v. naar de Spotify-app
let lijstNr=null;
function toast(t){let e=$('swToast');if(!e){e=document.createElement('div');e.id='swToast';e.setAttribute('role','status');document.body.appendChild(e)}e.textContent=t;e.hidden=!t;clearTimeout(e._t);if(t)e._t=setTimeout(()=>e.hidden=true,4000)}
async function lijstSpeel(ev){
  const l=ev.target.closest('a[href^="https://open.spotify.com/track/"]');if(!l||l.closest('#sw')||!SPOTIFY_ID||!tok())return;
  ev.preventDefault();const id=l.href.split('/track/')[1].split(/[?#]/)[0];
  document.querySelectorAll('a.lspeelt').forEach(x=>{x.classList.remove('lspeelt');x.textContent='▶'});
  try{
    if(lijstNr===id){await api('/me/player/pause',{method:'PUT'});lijstNr=null;return}
    if(!dev)await apparaat();
    await api('/me/player/play?device_id='+encodeURIComponent(dev),{method:'PUT',body:JSON.stringify({uris:['spotify:track:'+id]})});
    lijstNr=id;l.classList.add('lspeelt');l.textContent='❚❚';toast('Speelt op je iPhone · tik nog eens om te stoppen');
  }catch(e){lijstNr=null;
    if(e?.s===404){dev=null;toast('Je iPhone is niet bereikbaar. Open Spotify, laat iets spelen en tik opnieuw.')}
    else if(e?.s==='login')toast('Log opnieuw in via 🎧 Swipen.');
    else toast('Spotify gaf een fout ('+(e?.s||'onbekend')+').')}
}
function init(){
  if(!window.KINK)return setTimeout(init,200);
  document.addEventListener('click',lijstSpeel);
  $('swOpen').onclick=kiesScherm;$('swDicht').onclick=dicht;$('swDicht2').onclick=dicht;
  $('swA').onclick=()=>tok()?open('A'):login();$('swB').onclick=()=>open('B');
  $('swUit').onclick=()=>{zetTok(null);kiesScherm()};
  $('swJaB').onclick=()=>kies('ja');$('swNeeB').onclick=()=>kies('nee');
  $('swHeel').onclick=()=>speel('begin');
  $('swKlaar').onclick=()=>bandKlaar(true);
  $('swPauze').onclick=async()=>{try{if(speelt){await api('/me/player/pause',{method:'PUT'});speelt=false;$('swPauze').textContent='▶';document.querySelector('.swc:not(.back)')?.classList.remove('playing')}else speel()}catch(e){}};
  $('swTerug').onclick=()=>{const h=hist.pop();if(!h)return;const a=Q[h.pos];const c=K().S.c;if(h.oud)c[a.k]=h.oud;else delete c[a.k];K().save();pos=h.pos;ti=h.ti;teken();speel()};
  document.addEventListener('keydown',e=>{if($('sw').hidden||$('swSpel').hidden)return;if(e.key==='ArrowRight')kies('ja');if(e.key==='ArrowLeft')kies('nee');if(e.key==='Escape')dicht()});
  terugVanSpotify().then(t=>{if(t&&tok()){const w=()=>K().A.length?open('A'):setTimeout(w,200);w()}});
}
init();
})();
