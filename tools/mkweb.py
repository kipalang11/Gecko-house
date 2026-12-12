import sys,re,shutil,os,glob
import pathlib
R=pathlib.Path(__file__).resolve().parent.parent
src=open(R/'src'/'index.html').read()
import time
BUILD=time.strftime('%m.%d %H:%M',time.localtime())
cfg=dict(apiKey=sys.argv[1] if len(sys.argv)>1 else 'AIzaSyADUxvvYQz5kIIi65wmOBPQJbUuh54XpEo',projectId=sys.argv[2] if len(sys.argv)>2 else 'gecko-house-a59b6')
s=src
def rep(a,b):
    global s
    assert s.count(a)==1,a[:80]; s=s.replace(a,b)
rep("async function cloudInit(){","async function cloudInitClaude(){")
WEB=r"""
const FB={apiKey:'%s',projectId:'%s'},LK='geckohouse.login',BUILD='%s';
let verShown=0;async function verCheck(boot){try{const r=await fetch('version.json?t='+Date.now(),{cache:'no-store'});if(!r.ok)return;const j=await r.json();if(!j.v||j.v===BUILD)return;
const go=()=>{location.replace(location.pathname+'?v='+encodeURIComponent(j.v))};if(boot&&!sessionStorage.getItem('gh.vtry.'+j.v)){sessionStorage.setItem('gh.vtry.'+j.v,1);go();return}
if(verShown)return;verShown=1;const d=document.createElement('div');d.className='verbar';d.innerHTML='<span>새 버전이 나왔어요!</span><button class="main">지금 바꾸기</button>';document.body.appendChild(d);
d.querySelector('button').onclick=async()=>{d.querySelector('button').textContent='저장하는 중...';try{if(curL&&CL.ref)await Promise.race([cloudWrite(),sleep(2500)])}catch(e){}go()}}catch(e){}}
verCheck(1);document.addEventListener('visibilitychange',()=>{if(document.visibilityState==='visible')verCheck(0)});setInterval(()=>verCheck(0),10*60e3);

async function sha(t){const b=await crypto.subtle.digest('SHA-256',new TextEncoder().encode(t));return[...new Uint8Array(b)].map(x=>x.toString(16).padStart(2,'0')).join('')}
function fsRef(id){const u='https://firestore.googleapis.com/v1/projects/'+FB.projectId+'/databases/(default)/documents/saves/'+id+'?key='+FB.apiKey;
return{get:async()=>{const r=await fetch(u,{cache:'no-store'});if(r.status===404)return{exists:false};if(!r.ok){const e=new Error('get '+r.status);e.st=r.status;throw e}const j=await r.json();const f=j.fields||{};return{exists:true,data:()=>({s:f.s&&f.s.stringValue,t:+((f.t&&f.t.integerValue)||0)})}},
set:async o=>{const r=await fetch(u,{method:'PATCH',headers:{'Content-Type':'application/json'},body:JSON.stringify({fields:{s:{stringValue:o.s},t:{integerValue:String(o.t)}}})});if(!r.ok)throw new Error('set '+r.status);boardPush(id).catch(()=>{})}}}
const FSB='https://firestore.googleapis.com/v1/projects/'+FB.projectId+'/databases/(default)/documents/board';let bLast='';
function boardSum(){const B=S.B||{},dex=(B.dex||[]).filter(k=>MO[k]);let b='';dex.forEach(k=>{if(!b||MO[k].r>=MO[b].r)b=k});return{n:(curL&&curL.name)||'',d:dex.length,k:dex.join(','),g:(B.geckos||[]).length,tk:B.tankN||1,b}}
async function boardPush(sid){if(!curL)return;const o=boardSum(),sig=JSON.stringify(o);if(sig===bLast)return;const bid=await sha(sid+'|board');const I=v=>({integerValue:String(v)}),T=v=>({stringValue:v});
const r=await fetch(FSB+'/'+bid+'?key='+FB.apiKey,{method:'PATCH',headers:{'Content-Type':'application/json'},body:JSON.stringify({fields:{n:T(o.n),d:I(o.d),k:T(o.k),g:I(o.g),tk:I(o.tk),b:T(o.b),t:I(Date.now())}})});if(r.ok)bLast=sig}
let rkData=[];
async function rankOpen(){ovMake();mgBox('<h3>🏆 랭킹</h3><p>불러오는 중...</p>');let L=[];try{let tok='';for(let i=0;i<5;i++){const r=await fetch(FSB+'?key='+FB.apiKey+'&pageSize=300'+(tok?'&pageToken='+tok:''),{cache:'no-store'});if(!r.ok)throw 0;const j=await r.json();(j.documents||[]).forEach(d=>{const f=d.fields||{},g=k=>f[k]?(f[k].stringValue!=null?f[k].stringValue:+f[k].integerValue):'';L.push({n:g('n'),d:+g('d')||0,k:g('k')||'',g:+g('g')||0,tk:+g('tk')||1,b:g('b')||'',t:+g('t')||0})});if(!j.nextPageToken)break;tok=j.nextPageToken}}catch(e){mgBox('<h3>🏆 랭킹</h3><p>랭킹을 불러오지 못했어요. 인터넷 연결을 확인해 주세요.</p><button class="main" data-m="close">닫기</button>');return}
const me=boardSum();L=L.filter(x=>x.n);L.sort((a,b)=>b.d-a.d||((MO[b.b]||{r:0}).r-(MO[a.b]||{r:0}).r)||a.t-b.t);rkData=L;
MG.rk=v=>rankDet(+v);MG.rkback=()=>rankOpen();
mgBox('<h3>🏆 랭킹 <small>도감을 많이 모은 순서</small></h3><div class="rk">'+(L.length?L.map((x,i)=>{const mo=MO[x.b];const mine=curL&&x.n===curL.name&&x.d===me.d&&x.k===me.k;return'<button class="rkr'+(mine?' me':'')+'" data-m="rk" data-v="'+i+'"><b class="rkn">'+(i<3?['🥇','🥈','🥉'][i]:(i+1))+'</b><span class="rkid">'+esc(x.n)+(mine?' <i>나</i>':'')+'</span><span class="rkd">도감 '+x.d+' / '+MK.length+'</span><span class="rkb">'+(mo?mimg(x.b)+'<small>'+mo.n+' '+badge(mo.r)+'</small>':'<small>아직 없음</small>')+'</span><span class="rkg">게코 '+x.g+' · 사육장 '+x.tk+'</span></button>'}).join(''):'<p>아직 아무도 없어요.</p>')+'</div><p class="mgnote">아이디를 누르면 모은 모프를 볼 수 있어요. 저장할 때 자동으로 바뀌어요.</p><button data-m="close">닫기</button>')}
function rankDet(i){const x=rkData[i];if(!x)return;const has=new Set((x.k||'').split(',').filter(Boolean));mgBox('<h3>'+esc(x.n)+'의 모프 현황 <small>'+x.d+' / '+MK.length+'</small></h3><div class="rkdex">'+MK.map(k=>'<div class="rkc'+(has.has(k)?'':' no')+'">'+mimg(k)+'<small>'+(has.has(k)?MO[k].n:'???')+'</small></div>').join('')+'</div><div class="row"><button class="main" data-m="rkback">랭킹으로</button><button data-m="close">닫기</button></div>')}

const ADMIN=['아빠'];window.__nolock=()=>!!(curL&&ADMIN.includes(curL.name));
let visHooked=0;const IDS='geckohouse.ids',LACT='geckohouse.act',IDLE=30*60e3;let lastAct=Date.now(),curL=null;
const lsg=(k,d)=>{try{return JSON.parse(localStorage.getItem(k)||'null')??d}catch(e){return d}},lss=(k,v)=>{try{localStorage.setItem(k,JSON.stringify(v))}catch(e){}};
function hookVis(){if(visHooked)return;visHooked=1;document.addEventListener('visibilitychange',()=>{if(!curL)return;if(document.visibilityState==='visible'){if(Date.now()-(lsg(LACT,0)||0)>IDLE)return autoOut();cloudCheck(0)}else{lss(LACT,lastAct);if(CL.ready)cloudWrite()}})}
['pointerdown','keydown'].forEach(ev=>document.addEventListener(ev,()=>{lastAct=Date.now();if(curL&&(!hookVis.t||lastAct-hookVis.t>15e3)){hookVis.t=lastAct;lss(LACT,lastAct)}},true));
setInterval(()=>{if(curL&&Date.now()-lastAct>IDLE)autoOut()},30e3);
async function startCloud(L){curL=L;CL.ref=fsRef(L.id);CL.who=L.name;outBtn();try{view()}catch(e){}await cloudCheck(1);hookVis();boardPush(L.id).catch(()=>{});if(inBook)cloudSt()}
async function cloudInit(){const L=lsg(LK,null);if(!L||!L.id){loginShow();return}if(Date.now()-(lsg(LACT,0)||0)>IDLE){await leave(L,1);return}lastAct=Date.now();lss(LACT,lastAct);try{await startCloud(L)}catch(e){CL.status='err'}}
function outBtn(){const b=$('outBtn');if(!b)return;b.classList.toggle('hide',!curL);$('rankBtn').classList.toggle('hide',!curL);b.textContent=curL?'나가기 · '+curL.name:'나가기'}
function loginShow(){const o=$('loginOv');o.classList.remove('hide');$('lgMsg').textContent='';$('lgNew').classList.add('hide');$('lgGo').classList.remove('hide');$('lgPin').value='';
const ids=lsg(IDS,[]);$('lgIds').innerHTML=ids.length?'<p>이 기기에서 들어왔던 사람</p><div class="row">'+ids.map(n=>'<button class="lgid" data-n="'+esc(n)+'">'+esc(n)+'</button>').join('')+'</div>':'';
$('lgIds').querySelectorAll('.lgid').forEach(x=>x.onclick=()=>{$('lgName').value=x.dataset.n;$('lgPin').focus()});setTimeout(()=>$(ids.length?'lgPin':'lgName').focus(),100)}
let lgPend=null;
async function loginGo(){const name=($('lgName').value||'').trim().slice(0,10),pin=($('lgPin').value||'').trim(),m=$('lgMsg');
if(!name){m.textContent='아이디를 써 주세요.';return}if(!/^\d{4}$/.test(pin)){m.textContent='비밀번호는 숫자 4개예요.';return}
m.textContent='찾는 중...';const id=await sha('geckohouse|'+name+'|'+pin),ref=fsRef(id),cache=lsg('geckohouse.c.'+id,null);let snap;
try{snap=await ref.get()}catch(e){if(e&&e.st&&e.st!==429&&e.st<500){m.textContent='서버 설정에 문제가 있어요 (코드 '+e.st+'). 아빠에게 알려 주세요.';return}if(cache){loginDone({name,id});adopt(cache);toast('인터넷이 안 돼서 이 기기에 있던 기록으로 열었어요');return}m.textContent='인터넷 연결을 확인하고 다시 눌러 주세요.';return}
if(snap.exists){let o=null;try{o=JSON.parse(snap.data().s)}catch(e){}if(cache&&(!o||(cache.savedAt||0)>(o.savedAt||0)))o=cache;loginDone({name,id});if(o)adopt(o);setTimeout(()=>boardPush(id).catch(()=>{}),300);toast(name+', 어서 와요! 이어서 해요');return}
if(cache){loginDone({name,id});adopt(cache);cloudWrite();return}
if(ADMIN.includes(name)){m.textContent='"'+name+'" 아이디는 새로 만들 수 없어요. 다른 아이디를 써 주세요.';return}lgPend={name,id};m.textContent='"'+name+'" 아이디와 이 비밀번호로 된 기록이 없어요. 비밀번호를 잘못 눌렀다면 [다시 입력하기], 처음 왔다면 [새로 시작하기]를 눌러요. 비밀번호는 꼭 기억해 두세요!';$('lgGo').classList.add('hide');$('lgNew').classList.remove('hide')}
function loginDone(L){lss(LK,L);const ids=lsg(IDS,[]).filter(n=>n!==L.name);ids.unshift(L.name);lss(IDS,ids.slice(0,8));lastAct=Date.now();lss(LACT,lastAct);$('loginOv').classList.add('hide');curL=L;CL.ref=fsRef(L.id);CL.who=L.name;CL.ready=1;CL.status='cloud';hookVis();outBtn();try{view()}catch(e){}}
function loginNew(){const L=lgPend;if(!L)return;S=fresh();S.player=L.name;try{localStorage.setItem(K,JSON.stringify(S))}catch(e){}loginDone(L);$('inPlayer').value=L.name;view();S.savedAt=Date.now();cloudWrite();toast(L.name+', 반가워요! 새로 시작해요')}
async function leave(L,auto){if(L){lss('geckohouse.c.'+L.id,S)}if(L&&CL.ref&&!auto){try{await Promise.race([cloudWrite(),sleep(2500)])}catch(e){}}try{localStorage.removeItem(LK);localStorage.removeItem(K)}catch(e){}curL=null;CL.ref=null;CL.ready=0;CL.who=null;S=fresh();inBook=0;try{view()}catch(e){}outBtn();loginShow();if(auto)$('lgMsg').textContent='오랫동안 쉬어서 자동으로 나갔어요. 다시 입장해 주세요.'}
async function autoOut(){if(!curL)return;const L=curL;try{if(CL.ref)await Promise.race([cloudWrite(),sleep(2500)])}catch(e){}leave(L,1)}
function logout(){leave(curL,0)}
"""%(cfg['apiKey'],cfg['projectId'],BUILD)
rep("async function cloudInitClaude(){", WEB+"async function cloudInitClaude(){")
# cloud status text
rep("function cloudSt(){$('cloudSt').textContent=CL.status==='cloud'?",
    "function cloudSt(){$('cloudSt').textContent=CL.who?(CL.status==='err'?'서버 저장이 잠시 안 되고 있어요. 이 기기에는 그대로 저장돼요.':'\"'+CL.who+'\" 이름으로 저장되고 있어요. 다른 기기에서도 같은 이름과 비밀번호로 입장하면 이어서 할 수 있어요.'):CL.status==='cloud'?")
# logout button in save box
rep('<div class="row"><button id="ldCode">이 코드로 불러오기</button></div><p class="cmsg" id="codeMsg"></p></div>',
    '<div class="row"><button id="ldCode">이 코드로 불러오기</button></div><p class="cmsg" id="codeMsg"></p><div class="row"><button id="lgOut">나가기 (다른 사람으로 입장)</button></div><p style="font-size:12px;opacity:.6">버전 '+"BUILDV"+'</p></div>')
# login overlay html after <body>
m=re.search(r'<body[^>]*>',s); 
LOGIN='''<div id="loginOv" class="lgov hide" role="dialog" aria-modal="true" aria-label="입장하기"><div class="lgbox"><img src="img/gecko_normal_happy.webp" alt=""><h2>사랑 &amp; 봄이의<br>게코 하우스</h2><p>내 아이디와 비밀번호(숫자 4개)를 넣고 입장해요.</p><div id="lgIds" class="lgids"></div>
<label>아이디<input id="lgName" maxlength="10" autocomplete="off" placeholder="예: 봄이"></label><label>비밀번호<input id="lgPin" type="password" inputmode="numeric" pattern="[0-9]*" maxlength="4" autocomplete="off" placeholder="숫자 4개"></label>
<p class="lgmsg" id="lgMsg" aria-live="polite"></p><button class="main" id="lgGo">입장하기</button><div class="row hide" id="lgNew"><button class="main" id="lgYes">새로 시작하기</button><button id="lgNo">다시 입력하기</button></div></div></div>'''
s=s[:m.end()]+LOGIN+s[m.end():]
s=s.replace("</style>",".lgov{position:fixed;inset:0;z-index:10000;background:var(--bg);display:grid;place-items:center;padding:16px;color-scheme:light;color:#3E2B1D;background:#FFF6EA}.lgov.hide{display:none}.lgbox{width:min(420px,100%);display:grid;gap:12px;text-align:center}.lgbox img{width:60%;margin:0 auto}.lgbox h2{font:40px Jua;margin:0;color:#8A4612}.lgbox p{margin:0;font-size:17px}.lgbox label{display:grid;gap:4px;text-align:left;font:18px Jua}.lgbox input{font-size:22px;padding:10px 14px;border-radius:14px;border:2px solid #D9C6AA;background:#fff;color:#3E2B1D}.lgmsg{min-height:24px;color:#B0442E}.lgbox .row{justify-content:center;flex-wrap:wrap}.verbar{position:fixed;left:50%;bottom:calc(16px + env(safe-area-inset-bottom));transform:translateX(-50%);z-index:10050;display:flex;gap:12px;align-items:center;background:#FFF6EA;color:#3E2B1D;border:3px solid #F28C28;border-radius:18px;padding:10px 14px;box-shadow:0 6px 16px #0004;font:18px Jua;white-space:nowrap}.rk{display:grid;gap:8px;margin:8px 0}.rkr{display:grid;grid-template-columns:44px 1fr auto;grid-template-areas:'n id b' 'n d b' 'n g b';align-items:center;text-align:left;padding:8px 12px;border-radius:14px;min-height:0;column-gap:10px}.rkr.me{border-color:#F28C28;background:#FFF1DC}.rkn{grid-area:n;font:26px Jua;text-align:center}.rkid{grid-area:id;font:20px Jua}.rkid i{font:12px Jua;font-style:normal;background:#F28C28;color:#fff;border-radius:999px;padding:1px 8px}.rkd{grid-area:d;font-size:15px}.rkg{grid-area:g;font-size:13px;color:#7A5E48}.rkb{grid-area:b;display:grid;justify-items:center;width:110px}.rkb img{width:100px}.rkb small{font:13px Jua;text-align:center}.rkdex{display:grid;grid-template-columns:repeat(auto-fill,minmax(88px,1fr));gap:6px;margin:8px 0}.rkc{display:grid;justify-items:center;background:#fff;border-radius:12px;padding:4px}.rkc img{width:100%}.rkc small{font:12px Jua;text-align:center}.rkc.no img{filter:brightness(0) opacity(.2)}.rkc.no small{color:#aaa}.lgids p{font:16px Jua;color:#7A5E48}.lgid{font:20px Jua;padding:8px 18px;border-radius:999px;background:#fff;border:2px solid #F28C28;color:#8A4612}\n</style>",1)
# wire buttons (before cloudInit(); call at end)
rep('<button id="bookBtn">기록장</button>','<button id="bookBtn">기록장</button><button id="rankBtn" class="hide">🏆 랭킹</button><button id="outBtn" class="hide">나가기</button>')
rep("$('homeSave').onclick=","$('lgGo').onclick=loginGo;$('lgYes').onclick=loginNew;$('lgNo').onclick=()=>{lgPend=null;loginShow();$('lgPin').value=''};$('lgPin').onkeydown=e=>{if(e.key==='Enter')loginGo()};$('lgOut').onclick=logout;$('outBtn').onclick=logout;$('rankBtn').onclick=rankOpen;\n$('homeSave').onclick=")
s=s.replace('BUILDV',BUILD)
open(R/'index.html','w').write(s)
import json
json.dump({'v':BUILD},open(R/'version.json','w'))
print('built index.html (web) from src/index.html')
