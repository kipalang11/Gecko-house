import sys,re,shutil,os,glob
import pathlib
R=pathlib.Path(__file__).resolve().parent.parent
src=open(R/'src'/'index.html').read()
cfg=dict(apiKey=sys.argv[1] if len(sys.argv)>1 else 'AIzaSyADUxvvYQz5kIIi65wmOBPQJbUuh54XpEo',projectId=sys.argv[2] if len(sys.argv)>2 else 'gecko-house-a59b6')
s=src
def rep(a,b):
    global s
    assert s.count(a)==1,a[:80]; s=s.replace(a,b)
rep("async function cloudInit(){","async function cloudInitClaude(){")
WEB=r"""
const FB={apiKey:'%s',projectId:'%s'},LK='geckohouse.login';
async function sha(t){const b=await crypto.subtle.digest('SHA-256',new TextEncoder().encode(t));return[...new Uint8Array(b)].map(x=>x.toString(16).padStart(2,'0')).join('')}
function fsRef(id){const u='https://firestore.googleapis.com/v1/projects/'+FB.projectId+'/databases/(default)/documents/saves/'+id+'?key='+FB.apiKey;
return{get:async()=>{const r=await fetch(u,{cache:'no-store'});if(r.status===404)return{exists:false};if(!r.ok){const e=new Error('get '+r.status);e.st=r.status;throw e}const j=await r.json();const f=j.fields||{};return{exists:true,data:()=>({s:f.s&&f.s.stringValue,t:+((f.t&&f.t.integerValue)||0)})}},
set:async o=>{const r=await fetch(u,{method:'PATCH',headers:{'Content-Type':'application/json'},body:JSON.stringify({fields:{s:{stringValue:o.s},t:{integerValue:String(o.t)}}})});if(!r.ok)throw new Error('set '+r.status)}}}
let visHooked=0;const IDS='geckohouse.ids',LACT='geckohouse.act',IDLE=30*60e3;let lastAct=Date.now(),curL=null;
const lsg=(k,d)=>{try{return JSON.parse(localStorage.getItem(k)||'null')??d}catch(e){return d}},lss=(k,v)=>{try{localStorage.setItem(k,JSON.stringify(v))}catch(e){}};
function hookVis(){if(visHooked)return;visHooked=1;document.addEventListener('visibilitychange',()=>{if(!curL)return;if(document.visibilityState==='visible'){if(Date.now()-(lsg(LACT,0)||0)>IDLE)return autoOut();cloudCheck(0)}else{lss(LACT,lastAct);if(CL.ready)cloudWrite()}})}
['pointerdown','keydown'].forEach(ev=>document.addEventListener(ev,()=>{lastAct=Date.now();if(curL&&(!hookVis.t||lastAct-hookVis.t>15e3)){hookVis.t=lastAct;lss(LACT,lastAct)}},true));
setInterval(()=>{if(curL&&Date.now()-lastAct>IDLE)autoOut()},30e3);
async function startCloud(L){curL=L;CL.ref=fsRef(L.id);CL.who=L.name;outBtn();await cloudCheck(1);hookVis();if(inBook)cloudSt()}
async function cloudInit(){const L=lsg(LK,null);if(!L||!L.id){loginShow();return}if(Date.now()-(lsg(LACT,0)||0)>IDLE){await leave(L,1);return}lastAct=Date.now();lss(LACT,lastAct);try{await startCloud(L)}catch(e){CL.status='err'}}
function outBtn(){const b=$('outBtn');if(!b)return;b.classList.toggle('hide',!curL);b.textContent=curL?'나가기 · '+curL.name:'나가기'}
function loginShow(){const o=$('loginOv');o.classList.remove('hide');$('lgMsg').textContent='';$('lgNew').classList.add('hide');$('lgGo').classList.remove('hide');$('lgPin').value='';
const ids=lsg(IDS,[]);$('lgIds').innerHTML=ids.length?'<p>이 기기에서 들어왔던 사람</p><div class="row">'+ids.map(n=>'<button class="lgid" data-n="'+esc(n)+'">'+esc(n)+'</button>').join('')+'</div>':'';
$('lgIds').querySelectorAll('.lgid').forEach(x=>x.onclick=()=>{$('lgName').value=x.dataset.n;$('lgPin').focus()});setTimeout(()=>$(ids.length?'lgPin':'lgName').focus(),100)}
let lgPend=null;
async function loginGo(){const name=($('lgName').value||'').trim().slice(0,10),pin=($('lgPin').value||'').trim(),m=$('lgMsg');
if(!name){m.textContent='아이디를 써 주세요.';return}if(!/^\d{4}$/.test(pin)){m.textContent='비밀번호는 숫자 4개예요.';return}
m.textContent='찾는 중...';const id=await sha('geckohouse|'+name+'|'+pin),ref=fsRef(id),cache=lsg('geckohouse.c.'+id,null);let snap;
try{snap=await ref.get()}catch(e){if(e&&e.st&&e.st!==429&&e.st<500){m.textContent='서버 설정에 문제가 있어요 (코드 '+e.st+'). 아빠에게 알려 주세요.';return}if(cache){loginDone({name,id});adopt(cache);toast('인터넷이 안 돼서 이 기기에 있던 기록으로 열었어요');return}m.textContent='인터넷 연결을 확인하고 다시 눌러 주세요.';return}
if(snap.exists){let o=null;try{o=JSON.parse(snap.data().s)}catch(e){}if(cache&&(!o||(cache.savedAt||0)>(o.savedAt||0)))o=cache;loginDone({name,id});if(o)adopt(o);toast(name+', 어서 와요! 이어서 해요');return}
if(cache){loginDone({name,id});adopt(cache);cloudWrite();return}
lgPend={name,id};m.textContent='"'+name+'" 아이디와 이 비밀번호로 된 기록이 없어요. 비밀번호를 잘못 눌렀다면 [다시 입력하기], 처음 왔다면 [새로 시작하기]를 눌러요. 비밀번호는 꼭 기억해 두세요!';$('lgGo').classList.add('hide');$('lgNew').classList.remove('hide')}
function loginDone(L){lss(LK,L);const ids=lsg(IDS,[]).filter(n=>n!==L.name);ids.unshift(L.name);lss(IDS,ids.slice(0,8));lastAct=Date.now();lss(LACT,lastAct);$('loginOv').classList.add('hide');curL=L;CL.ref=fsRef(L.id);CL.who=L.name;CL.ready=1;CL.status='cloud';hookVis();outBtn()}
function loginNew(){const L=lgPend;if(!L)return;S=fresh();S.player=L.name;try{localStorage.setItem(K,JSON.stringify(S))}catch(e){}loginDone(L);$('inPlayer').value=L.name;view();S.savedAt=Date.now();cloudWrite();toast(L.name+', 반가워요! 새로 시작해요')}
async function leave(L,auto){if(L){lss('geckohouse.c.'+L.id,S)}if(L&&CL.ref&&!auto){try{await Promise.race([cloudWrite(),sleep(2500)])}catch(e){}}try{localStorage.removeItem(LK);localStorage.removeItem(K)}catch(e){}curL=null;CL.ref=null;CL.ready=0;CL.who=null;S=fresh();inBook=0;try{view()}catch(e){}outBtn();loginShow();if(auto)$('lgMsg').textContent='오랫동안 쉬어서 자동으로 나갔어요. 다시 입장해 주세요.'}
async function autoOut(){if(!curL)return;const L=curL;try{if(CL.ref)await Promise.race([cloudWrite(),sleep(2500)])}catch(e){}leave(L,1)}
function logout(){leave(curL,0)}
"""%(cfg['apiKey'],cfg['projectId'])
rep("async function cloudInitClaude(){", WEB+"async function cloudInitClaude(){")
# cloud status text
rep("function cloudSt(){$('cloudSt').textContent=CL.status==='cloud'?",
    "function cloudSt(){$('cloudSt').textContent=CL.who?(CL.status==='err'?'서버 저장이 잠시 안 되고 있어요. 이 기기에는 그대로 저장돼요.':'\"'+CL.who+'\" 이름으로 저장되고 있어요. 다른 기기에서도 같은 이름과 비밀번호로 입장하면 이어서 할 수 있어요.'):CL.status==='cloud'?")
# logout button in save box
rep('<div class="row"><button id="ldCode">이 코드로 불러오기</button></div><p class="cmsg" id="codeMsg"></p></div>',
    '<div class="row"><button id="ldCode">이 코드로 불러오기</button></div><p class="cmsg" id="codeMsg"></p><div class="row"><button id="lgOut">나가기 (다른 사람으로 입장)</button></div></div>')
# login overlay html after <body>
m=re.search(r'<body[^>]*>',s); 
LOGIN='''<div id="loginOv" class="lgov hide" role="dialog" aria-modal="true" aria-label="입장하기"><div class="lgbox"><img src="img/gecko_normal_happy.webp" alt=""><h2>게코 하우스</h2><p>내 아이디와 비밀번호(숫자 4개)를 넣고 입장해요.</p><div id="lgIds" class="lgids"></div>
<label>아이디<input id="lgName" maxlength="10" autocomplete="off" placeholder="예: 봄이"></label><label>비밀번호<input id="lgPin" type="password" inputmode="numeric" pattern="[0-9]*" maxlength="4" autocomplete="off" placeholder="숫자 4개"></label>
<p class="lgmsg" id="lgMsg" aria-live="polite"></p><button class="main" id="lgGo">입장하기</button><div class="row hide" id="lgNew"><button class="main" id="lgYes">새로 시작하기</button><button id="lgNo">다시 입력하기</button></div></div></div>'''
s=s[:m.end()]+LOGIN+s[m.end():]
s=s.replace("</style>",".lgov{position:fixed;inset:0;z-index:10000;background:var(--bg);display:grid;place-items:center;padding:16px;color-scheme:light;color:#3E2B1D;background:#FFF6EA}.lgov.hide{display:none}.lgbox{width:min(420px,100%);display:grid;gap:12px;text-align:center}.lgbox img{width:60%;margin:0 auto}.lgbox h2{font:40px Jua;margin:0;color:#8A4612}.lgbox p{margin:0;font-size:17px}.lgbox label{display:grid;gap:4px;text-align:left;font:18px Jua}.lgbox input{font-size:22px;padding:10px 14px;border-radius:14px;border:2px solid #D9C6AA;background:#fff;color:#3E2B1D}.lgmsg{min-height:24px;color:#B0442E}.lgbox .row{justify-content:center;flex-wrap:wrap}.lgids p{font:16px Jua;color:#7A5E48}.lgid{font:20px Jua;padding:8px 18px;border-radius:999px;background:#fff;border:2px solid #F28C28;color:#8A4612}\n</style>",1)
# wire buttons (before cloudInit(); call at end)
rep('<button id="bookBtn">기록장</button>','<button id="bookBtn">기록장</button><button id="outBtn" class="hide">나가기</button>')
rep("$('homeSave').onclick=","$('lgGo').onclick=loginGo;$('lgYes').onclick=loginNew;$('lgNo').onclick=()=>{lgPend=null;loginShow();$('lgPin').value=''};$('lgPin').onkeydown=e=>{if(e.key==='Enter')loginGo()};$('lgOut').onclick=logout;$('outBtn').onclick=logout;\n$('homeSave').onclick=")
open(R/'index.html','w').write(s)
print('built index.html (web) from src/index.html')
