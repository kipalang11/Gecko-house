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
return{get:async()=>{const r=await fetch(u,{cache:'no-store'});if(r.status===404)return{exists:false};if(!r.ok){const e=new Error('get '+r.status);e.st=r.status;throw e}const j=await r.json();const f=j.fields||{};if(f.s&&f.s.stringValue===MOVED){if(curL&&curL.id===id)setTimeout(movedOut,0);return{exists:true,moved:true,data:()=>({s:null,t:0})}}return{exists:true,data:()=>({s:f.s&&f.s.stringValue,t:+((f.t&&f.t.integerValue)||0)})}},
set:async o=>{if(movedIds.has(id))throw new Error('moved');const r=await fetch(u,{method:'PATCH',headers:{'Content-Type':'application/json'},body:JSON.stringify({fields:{s:{stringValue:o.s},t:{integerValue:String(o.t)}}})});if(!r.ok)throw new Error('set '+r.status);boardPush(id).catch(()=>{})}}}
const FSB='https://firestore.googleapis.com/v1/projects/'+FB.projectId+'/databases/(default)/documents/board';let bLast='';
function boardSum(){const B=S.B||{},dex=(B.dex||[]).filter(k=>MO[k]);let b='';dex.forEach(k=>{if(!b||MO[k].r>=MO[b].r)b=k});const P=S.play&&S.play.day===dayK()?S.play:{day:dayK(),ms:0};return{n:(curL&&curL.name)||'',d:dex.length,k:dex.join(','),g:(B.geckos||[]).length,tk:B.tankN||1,b,pd:P.day,pm:Math.floor(P.ms/60e3)}}
let bOld=0;async function boardPush(sid,force){if(!curL||movedIds.has(sid))return;const o=boardSum(),sig=JSON.stringify(o);if(sig===bLast&&!force)return;const bid=await sha(sid+'|board');const I=v=>({integerValue:String(v)}),T=v=>({stringValue:v});
const F={n:T(o.n),d:I(o.d),k:T(o.k),g:I(o.g),tk:I(o.tk),b:T(o.b),t:I(Date.now())};if(!bOld){F.pd=T(o.pd);F.pm=I(o.pm)}let r=await fetch(FSB+'/'+bid+'?key='+FB.apiKey,{method:'PATCH',headers:{'Content-Type':'application/json'},body:JSON.stringify({fields:F})});
if(!r.ok&&!bOld&&r.status===403){bOld=1;delete F.pd;delete F.pm;r=await fetch(FSB+'/'+bid+'?key='+FB.apiKey,{method:'PATCH',headers:{'Content-Type':'application/json'},body:JSON.stringify({fields:F})})}if(r.ok)bLast=sig}
let rkData=[];
async function rankOpen(){ovMake();mgBox('<h3>🏆 랭킹</h3><p>불러오는 중...</p>');let L=[];try{let tok='';for(let i=0;i<5;i++){const r=await fetch(FSB+'?key='+FB.apiKey+'&pageSize=300'+(tok?'&pageToken='+tok:''),{cache:'no-store'});if(!r.ok)throw 0;const j=await r.json();(j.documents||[]).forEach(d=>{const f=d.fields||{},g=k=>f[k]?(f[k].stringValue!=null?f[k].stringValue:+f[k].integerValue):'';L.push({id:(d.name||'').split('/').pop(),pd:g('pd')||'',pm:+g('pm')||0,n:g('n'),d:+g('d')||0,k:g('k')||'',g:+g('g')||0,tk:+g('tk')||1,b:g('b')||'',t:+g('t')||0})});if(!j.nextPageToken)break;tok=j.nextPageToken}}catch(e){mgBox('<h3>🏆 랭킹</h3><p>랭킹을 불러오지 못했어요. 인터넷 연결을 확인해 주세요.</p><button class="main" data-m="close">닫기</button>');return}
const me=boardSum();L=L.filter(x=>x.n);L.sort((a,b)=>b.d-a.d||((MO[b.b]||{r:0}).r-(MO[a.b]||{r:0}).r)||a.t-b.t);rkData=L;
MG.rk=v=>rankDet(+v);MG.rkback=()=>rankOpen();
mgBox('<h3>🏆 랭킹 <small>도감을 많이 모은 순서</small></h3><div class="rk">'+(L.length?L.map((x,i)=>{const mo=MO[x.b];const mine=x.id===myBid;return'<button class="rkr'+(mine?' me':'')+'" data-m="rk" data-v="'+i+'"><b class="rkn">'+(i<3?['🥇','🥈','🥉'][i]:(i+1))+'</b><span class="rkid">'+esc(x.n)+(mine?' <i>나</i>':'')+'</span><span class="rkd">도감 '+x.d+' / '+MK.length+'</span><span class="rkb">'+(mo?mimg(x.b)+'<small>'+mo.n+' '+badge(mo.r)+'</small>':'<small>아직 없음</small>')+'</span><span class="rkg">게코 '+x.g+' · 사육장 '+x.tk+'</span></button>'}).join(''):'<p>아직 아무도 없어요.</p>')+'</div><p class="mgnote">아이디를 누르면 모은 모프를 볼 수 있어요. 저장할 때 자동으로 바뀌어요.</p><button data-m="close">닫기</button>')}
function rankDet(i){const x=rkData[i];if(!x)return;const has=new Set((x.k||'').split(',').filter(Boolean));mgBox('<h3>'+esc(x.n)+'의 모프 현황 <small>'+x.d+' / '+MK.length+'</small></h3><div class="rkdex">'+MK.map(k=>'<div class="rkc'+(has.has(k)?'':' no')+'">'+mimg(k)+'<small>'+(has.has(k)?MO[k].n:'???')+'</small></div>').join('')+'</div><div class="row"><button class="main" data-m="rkback">랭킹으로</button><button data-m="close">닫기</button></div>')}

const ADMIN=['아빠'],isAdm=()=>!!(curL&&ADMIN.includes(curL.name));window.__nolock=isAdm;

const MOVED='{"moved":1}',movedIds=new Set();let myBid='';
const dayK=()=>{const d=new Date();return d.getFullYear()+'-'+String(d.getMonth()+1).padStart(2,'0')+'-'+String(d.getDate()).padStart(2,'0')};
function movedOut(){if(!curL)return;const L=curL;movedIds.add(L.id);try{localStorage.removeItem('geckohouse.c.'+L.id)}catch(e){}curL=null;myBid='';CL.ref=null;CL.ready=0;CL.who=null;try{localStorage.removeItem(LK);localStorage.removeItem(K)}catch(e){}S=fresh();inBook=0;try{view()}catch(e){}outBtn();loginShow();$('lgName').value=L.name;$('lgMsg').textContent='이름이나 비밀번호가 바뀌었어요. 바뀐 걸로 다시 입장해 주세요.'}
/* play time */
setInterval(()=>{if(!curL||document.visibilityState!=='visible'||Date.now()-lastAct>90e3||!S)return;const d=dayK();if(!S.play||S.play.day!==d)S.play={day:d,ms:0};S.play.ms+=30e3;if(!(S.play.ms%%120e3))boardPush(curL.id).catch(()=>{})},30e3);
const FSBASE='https://firestore.googleapis.com/v1/projects/'+FB.projectId+'/databases/(default)/documents/';
async function boardAll(){const L=[];let tok='';for(let i=0;i<5;i++){const r=await fetch(FSB+'?key='+FB.apiKey+'&pageSize=300'+(tok?'&pageToken='+tok:''),{cache:'no-store'});if(!r.ok)throw 0;const j=await r.json();(j.documents||[]).forEach(d=>{const f=d.fields||{},g=k=>f[k]?(f[k].stringValue!=null?f[k].stringValue:+f[k].integerValue):'';L.push({id:(d.name||'').split('/').pop(),n:g('n'),d:+g('d')||0,k:g('k')||'',g:+g('g')||0,tk:+g('tk')||1,b:g('b')||'',t:+g('t')||0,pd:g('pd')||'',pm:+g('pm')||0})});if(!j.nextPageToken)break;tok=j.nextPageToken}return L.filter(x=>x.n)}
const ago=t=>{if(!t)return'기록 없음';const m=Math.floor((Date.now()-t)/60e3);if(m<3)return'지금 하는 중';if(m<60)return m+'분 전';const h=Math.floor(m/60);if(h<24)return h+'시간 전';const d=new Date(t);return(d.getMonth()+1)+'월 '+d.getDate()+'일'};
/* admin */
async function admOpen(){if(!isAdm())return;ovMake();mgBox('<h3>👀 관리자 · 아이들 현황</h3><p>불러오는 중...</p>');let L;try{L=await boardAll()}catch(e){mgBox('<h3>👀 관리자</h3><p>불러오지 못했어요. 인터넷 연결을 확인해 주세요.</p><button class="main" data-m="close">닫기</button>');return}
L.sort((a,b)=>b.t-a.t);const d=dayK();MG.admdel=v=>{const x=L.find(y=>y.id===v);if(!x)return;MG.admdel2=async()=>{mgBox('<h3>지우는 중...</h3>');try{await boardBlank(v);mgBox('<h3>지웠어요</h3><p><b>'+esc(x.n)+'</b> 계정을 목록과 랭킹에서 지웠어요.</p><p class="mgnote">그 아이디와 비밀번호로 다시 들어오면 기록이 남아 있어서 다시 나타나요.</p><div class="row"><button class="main" data-m="admback">목록으로</button><button data-m="close">닫기</button></div>')}catch(e){mgBox('<h3>못 지웠어요</h3><p>인터넷 연결을 확인해 주세요.</p><button data-m="close">닫기</button>')}};mgBox('<h3>계정 지우기</h3><p><b>'+esc(x.n)+'</b> 계정을 관리자 목록과 랭킹에서 지울까요?</p><p class="mgnote">마지막 접속: '+ago(x.t)+' · 도감 '+x.d+' · 게코 '+x.g+'</p><div class="row"><button class="main" data-m="admdel2">지우기</button><button data-m="admback">그만두기</button></div>')};MG.admback=admOpen;
mgBox('<h3>👀 관리자 · 아이들 현황</h3><div class="adm">'+(L.length?L.map(x=>{const pm=x.pd===d?x.pm:0;return'<div class="admr"><b>'+esc(x.n)+(ADMIN.includes(x.n)?' <i>관리자</i>':'')+'</b><span>오늘 <em>'+pm+'분</em></span><span>마지막 접속 · '+ago(x.t)+'</span><span>도감 '+x.d+' / '+MK.length+' · 게코 '+x.g+' · 사육장 '+x.tk+'</span>'+(x.id!==myBid&&!ADMIN.includes(x.n)?'<button class="admdel" data-m="admdel" data-v="'+x.id+'">이 계정 지우기</button>':'')+'</div>'}).join(''):'<p>아직 아무도 없어요.</p>')+'</div><p class="mgnote">오늘 시간은 화면을 켜고 놀고 있던 시간이에요 (1~2분 늦게 바뀔 수 있어요). 새 버전으로 들어온 뒤부터 기록돼요.</p><button data-m="close">닫기</button>')}
/* account: name & password change */
function pwOpen(){if(!curL)return;ovMake();MG.pwgo=pwGo;const adm=isAdm();mgBox('<h3>⚙️ 이름·비밀번호 바꾸기</h3><div class="pwf"><label>지금 비밀번호<input id="pw0" type="password" inputmode="numeric" maxlength="4" autocomplete="off"></label><label>새 이름 (10글자까지)'+(adm?' · 관리자는 이름을 바꿀 수 없어요':'')+'<input id="pwN" maxlength="10" autocomplete="off" value="'+esc(curL.name).replace(/"/g,'&quot;')+'"'+(adm?' disabled':'')+'></label><label>새 비밀번호 (숫자 4개, 그대로 두려면 비워요)<input id="pw1" type="password" inputmode="numeric" maxlength="4" autocomplete="off"></label><label>새 비밀번호 한 번 더<input id="pw2" type="password" inputmode="numeric" maxlength="4" autocomplete="off"></label></div><p class="lgmsg" id="pwMsg" aria-live="polite"></p><div class="row"><button class="main" data-m="pwgo">바꾸기</button><button data-m="close">그만두기</button></div>');setTimeout(()=>{const e=$('pw0');if(e)e.focus()},100)}
async function pwGo(){const L=curL,m=$('pwMsg');if(!L||!m)return;const a=$('pw0').value.trim(),b0=$('pw1').value.trim(),c=$('pw2').value.trim(),nn=(isAdm()?L.name:($('pwN').value||'').trim().slice(0,10));
if(await sha('geckohouse|'+L.name+'|'+a)!==L.id){m.textContent='지금 비밀번호가 맞지 않아요.';return}
if(!nn){m.textContent='새 이름을 써 주세요.';return}if(ADMIN.includes(nn)&&!isAdm()){m.textContent='그 이름은 쓸 수 없어요.';return}
const b=b0||a;if(b0){if(!/^\d{4}$/.test(b0)){m.textContent='새 비밀번호는 숫자 4개예요.';return}if(b0!==c){m.textContent='새 비밀번호 두 개가 달라요.';return}}
if(nn===L.name&&b===a){m.textContent='바뀐 게 없어요.';return}
m.textContent='바꾸는 중...';
if(nn!==L.name){try{const all=await boardAll();if(all.some(x=>x.n===nn&&x.id!==myBid)){m.textContent='"'+nn+'"는 다른 사람이 쓰고 있어요. 다른 이름으로 해 주세요.';return}}catch(e){m.textContent='인터넷 연결을 확인하고 다시 눌러 주세요.';return}}
const nid=await sha('geckohouse|'+nn+'|'+b),nref=fsRef(nid);try{const sn=await nref.get();if(sn.exists){m.textContent='그 이름과 비밀번호 조합은 쓸 수 없어요. 다른 걸로 해 주세요.';return}}catch(e){m.textContent='인터넷 연결을 확인하고 다시 눌러 주세요.';return}
try{await giftPoll()}catch(e){}S.savedAt=Date.now();try{await nref.set({s:JSON.stringify(S),t:S.savedAt})}catch(e){m.textContent='저장이 안 됐어요. 잠시 뒤에 다시 해 주세요.';return}
movedIds.add(L.id);const obid=await sha(L.id+'|board');try{await fetch(FSBASE+'saves/'+L.id+'?key='+FB.apiKey,{method:'PATCH',headers:{'Content-Type':'application/json'},body:JSON.stringify({fields:{s:{stringValue:MOVED},t:{integerValue:'0'}}})})}catch(e){}
try{await boardBlank(obid)}catch(e){}
try{localStorage.removeItem('geckohouse.c.'+L.id)}catch(e){}if(nn!==L.name){const ids=lsg(IDS,[]).filter(x=>x!==L.name&&x!==nn);ids.unshift(nn);lss(IDS,ids.slice(0,8))}
bLast='';const NL={name:nn,id:nid};loginDone(NL);CL.ref=nref;boardPush(nid,1).catch(()=>{});
const what=(nn!==L.name?'이름을 <b>'+esc(nn)+'</b>(으)로':'')+(nn!==L.name&&b!==a?', ':'')+(b!==a?'비밀번호를':'');
mgBox('<h3>⚙️ 바꿨어요</h3><p>'+what+' 바꿨어요. 다음부터는 바뀐 걸로 입장해요. 다른 기기에서도 다시 입장해야 해요.</p>'+(b!==a?'<p><b>아빠에게도 새 비밀번호를 꼭 알려 줘요!</b></p>':'')+'<button class="main" data-m="close">알겠어요</button>')}
async function boardBlank(bid){const I=v=>({integerValue:String(v)}),T=v=>({stringValue:v});const r=await fetch(FSB+'/'+bid+'?key='+FB.apiKey,{method:'PATCH',headers:{'Content-Type':'application/json'},body:JSON.stringify({fields:{n:T(''),d:I(0),k:T(''),g:I(0),tk:I(1),b:T(''),t:I(Date.now())}})});if(!r.ok)throw 0}
/* gifts */
const FSG=FSBASE+'gifts';let gBusy=0,gWait='';
window.__gift=async g=>{if(!curL)return;ovMake();mgBox('<h3>🎁 선물하기</h3><p>불러오는 중...</p>');let L;try{L=await boardAll()}catch(e){mgBox('<h3>🎁 선물하기</h3><p>목록을 불러오지 못했어요. 인터넷 연결을 확인해 주세요.</p><button class="main" data-m="close">닫기</button>');return}
L=L.filter(x=>x.id!==myBid).sort((a,b)=>b.t-a.t);const k=pheno(g.g);
MG.gfto=v=>{const x=L[+v];if(!x)return;MG.gfgo=()=>giftSend(g,x);mgBox('<h3>🎁 정말 선물할까요?</h3><div class="gfc">'+mimg(k)+'<p><b>'+esc(g.name)+'</b> ('+MO[k].n+')를<br><b>'+esc(x.n)+'</b>에게 보내요.</p></div><p class="mgnote">선물한 게코는 내 사육장에서 떠나서 돌아오지 않아요.</p><div class="row"><button class="main" data-m="gfgo">보내기</button><button data-m="close">그만두기</button></div>')};
mgBox('<h3>🎁 '+esc(g.name)+'를 누구에게 줄까요?</h3>'+(L.length?'<div class="gfl">'+L.map((x,i)=>'<button data-m="gfto" data-v="'+i+'">'+esc(x.n)+'</button>').join('')+'</div>':'<p>아직 선물할 친구가 없어요.</p>')+'<button data-m="close">닫기</button>')};
async function giftSend(g,x){mgBox('<h3>🎁 보내는 중...</h3>');const gid=Array.from(crypto.getRandomValues(new Uint8Array(10)),b=>b.toString(16).padStart(2,'0')).join('');const o=Object.assign({},g);delete o.mate;
const T=v=>({stringValue:v});let ok=0;try{const r=await fetch(FSG+'/'+gid+'?key='+FB.apiKey+'&currentDocument.exists=false',{method:'PATCH',headers:{'Content-Type':'application/json'},body:JSON.stringify({fields:{to:T(x.id),from:T(curL.name),g:T(JSON.stringify(o)),t:{integerValue:String(Date.now())}}})});ok=r.ok}catch(e){}
if(!ok){mgBox('<h3>🎁 못 보냈어요</h3><p>인터넷 연결을 확인하고 다시 해 주세요. 게코는 그대로 있어요.</p><button class="main" data-m="close">닫기</button>');return}
window.__giftApi.remove(g.id);try{cloudWrite()}catch(e){}if(typeof sfx==='function')sfx('fan');mgBox('<h3>🎁 선물을 보냈어요!</h3><p><b>'+esc(x.n)+'</b>가 다음에 들어오면 '+esc(g.name)+'를 받아요.</p><button class="main" data-m="close">좋아요</button>')}
async function giftPoll(){if(!curL||!myBid||gBusy||!window.__giftApi)return;gBusy=1;try{const r=await fetch(FSG+'?key='+FB.apiKey+'&pageSize=300',{cache:'no-store'});if(!r.ok)return;const j=await r.json();
const mine=(j.documents||[]).map(d=>{const f=d.fields||{};return{name:d.name,to:f.to&&f.to.stringValue,from:(f.from&&f.from.stringValue)||'',g:f.g&&f.g.stringValue}}).filter(x=>x.to===myBid&&x.g);if(!mine.length)return;
const A=window.__giftApi;if(!A.ready()){if(gWait!=='r'){gWait='r';toast('선물 게코가 와 있어요! 브리더를 시작하면 받을 수 있어요')}return}
const got=[];for(const x of mine){if(A.free()<1){if(gWait!=='f'){gWait='f';toast('선물 게코가 와 있어요! 사육장 자리를 하나 비우면 받을 수 있어요')}break}
const dr=await fetch('https://firestore.googleapis.com/v1/'+x.name+'?key='+FB.apiKey+'&currentDocument.exists=true',{method:'DELETE'});if(!dr.ok)continue;let gj=null;try{gj=JSON.parse(x.g)}catch(e){}if(!gj||!gj.g)continue;const res=A.add(gj,x.from);if(res)got.push(Object.assign(res,{from:x.from}))}
if(got.length){gWait='';try{cloudWrite()}catch(e){}if(typeof sfx==='function')sfx('fan');ovMake();mgBox('<h3>🎁 선물이 왔어요!</h3>'+got.map(x=>'<div class="gfc">'+mimg(x.k)+'<p><b>'+esc(x.from)+'</b>가 <b>'+esc(x.name)+'</b> ('+MO[x.k].n+')를 보내 줬어요!'+(x.r?'<br>새 모프라서 도감에 등록됐어요 +'+x.r+'코인':'')+'</p></div>').join('')+'<button class="main" data-m="close">고마워요!</button>')}}catch(e){}finally{gBusy=0}}
setInterval(()=>{if(curL&&document.visibilityState==='visible')giftPoll()},120e3);
let visHooked=0;const IDS='geckohouse.ids',LACT='geckohouse.act',IDLE=30*60e3;let lastAct=Date.now(),curL=null;
const lsg=(k,d)=>{try{return JSON.parse(localStorage.getItem(k)||'null')??d}catch(e){return d}},lss=(k,v)=>{try{localStorage.setItem(k,JSON.stringify(v))}catch(e){}};
function hookVis(){if(visHooked)return;visHooked=1;document.addEventListener('visibilitychange',()=>{if(!curL)return;if(document.visibilityState==='visible'){if(Date.now()-(lsg(LACT,0)||0)>IDLE)return autoOut();cloudCheck(0);setTimeout(giftPoll,1500)}else{lss(LACT,lastAct);if(CL.ready)cloudWrite()}})}
['pointerdown','keydown'].forEach(ev=>document.addEventListener(ev,()=>{lastAct=Date.now();if(curL&&(!hookVis.t||lastAct-hookVis.t>15e3)){hookVis.t=lastAct;lss(LACT,lastAct)}},true));
setInterval(()=>{if(curL&&Date.now()-lastAct>IDLE)autoOut()},30e3);
async function startCloud(L){curL=L;CL.ref=fsRef(L.id);CL.who=L.name;outBtn();try{view()}catch(e){}myBid=await sha(L.id+'|board');await cloudCheck(1);hookVis();boardPush(L.id,1).catch(()=>{});setTimeout(giftPoll,800);if(inBook)cloudSt()}
async function cloudInit(){const L=lsg(LK,null);if(!L||!L.id){loginShow();return}if(Date.now()-(lsg(LACT,0)||0)>IDLE){await leave(L,1);return}lastAct=Date.now();lss(LACT,lastAct);try{await startCloud(L)}catch(e){CL.status='err'}}
function outBtn(){const b=$('outBtn');if(!b)return;b.classList.toggle('hide',!curL);$('rankBtn').classList.toggle('hide',!curL);b.textContent=curL?'나가기 · '+curL.name+(isAdm()?' (관리자)':''):'나가기';$('admBtn').classList.toggle('hide',!isAdm())}
function loginShow(){const o=$('loginOv');o.classList.remove('hide');$('lgMsg').textContent='';$('lgNew').classList.add('hide');$('lgGo').classList.remove('hide');$('lgPin').value='';
const ids=lsg(IDS,[]);$('lgIds').innerHTML=ids.length?'<p>이 기기에서 들어왔던 사람</p><div class="row">'+ids.map(n=>'<span class="lgidw"><button class="lgid" data-n="'+esc(n)+'">'+esc(n)+'</button><button class="lgx" data-n="'+esc(n)+'" aria-label="'+esc(n)+' 이 기기 목록에서 빼기">✕</button></span>').join('')+'</div>':'';
$('lgIds').querySelectorAll('.lgid').forEach(x=>x.onclick=()=>{$('lgName').value=x.dataset.n;$('lgPin').focus()});$('lgIds').querySelectorAll('.lgx').forEach(x=>x.onclick=()=>{lss(IDS,lsg(IDS,[]).filter(n=>n!==x.dataset.n));loginShow()});setTimeout(()=>$(ids.length?'lgPin':'lgName').focus(),100)}
let lgPend=null;
async function loginGo(){const name=($('lgName').value||'').trim().slice(0,10),pin=($('lgPin').value||'').trim(),m=$('lgMsg');
if(!name){m.textContent='아이디를 써 주세요.';return}if(!/^\d{4}$/.test(pin)){m.textContent='비밀번호는 숫자 4개예요.';return}
m.textContent='찾는 중...';const id=await sha('geckohouse|'+name+'|'+pin),ref=fsRef(id),cache=lsg('geckohouse.c.'+id,null);let snap;
try{snap=await ref.get()}catch(e){if(e&&e.st&&e.st!==429&&e.st<500){m.textContent='서버 설정에 문제가 있어요 (코드 '+e.st+'). 아빠에게 알려 주세요.';return}if(cache){loginDone({name,id});adopt(cache);toast('인터넷이 안 돼서 이 기기에 있던 기록으로 열었어요');return}m.textContent='인터넷 연결을 확인하고 다시 눌러 주세요.';return}
if(snap.moved){try{localStorage.removeItem('geckohouse.c.'+id)}catch(e){}m.textContent='이름이나 비밀번호가 바뀐 계정이에요. 바뀐 이름과 비밀번호로 입장해 주세요.';return}
if(snap.exists){let o=null;try{o=JSON.parse(snap.data().s)}catch(e){}if(cache&&(!o||(cache.savedAt||0)>(o.savedAt||0)))o=cache;loginDone({name,id});if(o)adopt(o);setTimeout(()=>boardPush(id,1).catch(()=>{}),300);toast(name+', 어서 와요! 이어서 해요');return}
if(cache){loginDone({name,id});adopt(cache);cloudWrite();return}
if(ADMIN.includes(name)){m.textContent='"'+name+'" 아이디는 새로 만들 수 없어요. 다른 아이디를 써 주세요.';return}lgPend={name,id};m.textContent='"'+name+'" 아이디와 이 비밀번호로 된 기록이 없어요. 비밀번호를 잘못 눌렀다면 [다시 입력하기], 처음 왔다면 [새로 시작하기]를 눌러요. 비밀번호는 꼭 기억하고, 아빠에게도 알려 줘요!';$('lgGo').classList.add('hide');$('lgNew').classList.remove('hide')}
function loginDone(L){lss(LK,L);sha(L.id+'|board').then(b=>{myBid=b;setTimeout(giftPoll,900)});const ids=lsg(IDS,[]).filter(n=>n!==L.name);ids.unshift(L.name);lss(IDS,ids.slice(0,8));lastAct=Date.now();lss(LACT,lastAct);$('loginOv').classList.add('hide');curL=L;CL.ref=fsRef(L.id);CL.who=L.name;CL.ready=1;CL.status='cloud';hookVis();outBtn();try{view()}catch(e){}}
function loginNew(){const L=lgPend;if(!L)return;S=fresh();S.player=L.name;try{localStorage.setItem(K,JSON.stringify(S))}catch(e){}loginDone(L);$('inPlayer').value=L.name;view();S.savedAt=Date.now();cloudWrite();toast(L.name+', 반가워요! 비밀번호는 아빠에게 꼭 알려 줘요')}
async function leave(L,auto){if(L){lss('geckohouse.c.'+L.id,S)}if(L&&CL.ref&&!auto){try{await Promise.race([cloudWrite(),sleep(2500)])}catch(e){}}try{localStorage.removeItem(LK);localStorage.removeItem(K)}catch(e){}curL=null;myBid='';CL.ref=null;CL.ready=0;CL.who=null;S=fresh();inBook=0;try{view()}catch(e){}outBtn();loginShow();if(auto)$('lgMsg').textContent='오랫동안 쉬어서 자동으로 나갔어요. 다시 입장해 주세요.'}
async function autoOut(){if(!curL)return;const L=curL;try{if(CL.ref)await Promise.race([cloudWrite(),sleep(2500)])}catch(e){}leave(L,1)}
function logout(){leave(curL,0)}
"""%(cfg['apiKey'],cfg['projectId'],BUILD)
rep("async function cloudInitClaude(){", WEB+"async function cloudInitClaude(){")
# cloud status text
rep("function cloudSt(){$('cloudSt').textContent=CL.status==='cloud'?",
    "function cloudSt(){$('cloudSt').textContent=CL.who?(CL.status==='err'?'서버 저장이 잠시 안 되고 있어요. 이 기기에는 그대로 저장돼요.':'\"'+CL.who+'\" 이름으로 저장되고 있어요. 다른 기기에서도 같은 이름과 비밀번호로 입장하면 이어서 할 수 있어요.'):CL.status==='cloud'?")
# logout button in save box
rep('<div class="row"><button id="ldCode">이 코드로 불러오기</button></div><p class="cmsg" id="codeMsg"></p></div>',
    '<div class="row"><button id="ldCode">이 코드로 불러오기</button></div><p class="cmsg" id="codeMsg"></p><div class="row"><button id="pwBtn">⚙️ 이름·비밀번호 바꾸기</button><button id="lgOut">나가기 (다른 사람으로 입장)</button></div><p style="font-size:12px;opacity:.6">버전 '+"BUILDV"+'</p></div>')
# login overlay html after <body>
m=re.search(r'<body[^>]*>',s); 
LOGIN='''<div id="loginOv" class="lgov hide" role="dialog" aria-modal="true" aria-label="입장하기"><div class="lgbox"><img src="img/gecko_normal_happy.webp" alt=""><h2>사랑 &amp; 봄이의<br>게코 하우스</h2><p>내 아이디와 비밀번호(숫자 4개)를 넣고 입장해요.</p><div id="lgIds" class="lgids"></div>
<label>아이디<input id="lgName" maxlength="10" autocomplete="off" placeholder="예: 봄이"></label><label>비밀번호<input id="lgPin" type="password" inputmode="numeric" pattern="[0-9]*" maxlength="4" autocomplete="off" placeholder="숫자 4개"></label>
<p class="lgmsg" id="lgMsg" aria-live="polite"></p><button class="main" id="lgGo">입장하기</button><div class="row hide" id="lgNew"><button class="main" id="lgYes">새로 시작하기</button><button id="lgNo">다시 입력하기</button></div></div></div>'''
s=s[:m.end()]+LOGIN+s[m.end():]
s=s.replace("</style>",".lgov{position:fixed;inset:0;z-index:10000;background:var(--bg);display:grid;place-items:center;padding:16px;color-scheme:light;color:#3E2B1D;background:#FFF6EA}.lgov.hide{display:none}.lgbox{width:min(420px,100%);display:grid;gap:12px;text-align:center}.lgbox img{width:60%;margin:0 auto}.lgbox h2{font:40px Jua;margin:0;color:#8A4612}.lgbox p{margin:0;font-size:17px}.lgbox label{display:grid;gap:4px;text-align:left;font:18px Jua}.lgbox input{font-size:22px;padding:10px 14px;border-radius:14px;border:2px solid #D9C6AA;background:#fff;color:#3E2B1D}.lgmsg{min-height:24px;color:#B0442E}.lgbox .row{justify-content:center;flex-wrap:wrap}.verbar{position:fixed;left:50%;bottom:calc(16px + env(safe-area-inset-bottom));transform:translateX(-50%);z-index:10050;display:flex;gap:12px;align-items:center;background:#FFF6EA;color:#3E2B1D;border:3px solid #F28C28;border-radius:18px;padding:10px 14px;box-shadow:0 6px 16px #0004;font:18px Jua;white-space:nowrap}.rk{display:grid;gap:8px;margin:8px 0}.rkr{display:grid;grid-template-columns:44px 1fr auto;grid-template-areas:'n id b' 'n d b' 'n g b';align-items:center;text-align:left;padding:8px 12px;border-radius:14px;min-height:0;column-gap:10px}.rkr.me{border-color:#F28C28;background:#FFF1DC}.rkn{grid-area:n;font:26px Jua;text-align:center}.rkid{grid-area:id;font:20px Jua}.rkid i{font:12px Jua;font-style:normal;background:#F28C28;color:#fff;border-radius:999px;padding:1px 8px}.rkd{grid-area:d;font-size:15px}.rkg{grid-area:g;font-size:13px;color:#7A5E48}.rkb{grid-area:b;display:grid;justify-items:center;width:110px}.rkb img{width:100px}.rkb small{font:13px Jua;text-align:center}.rkdex{display:grid;grid-template-columns:repeat(auto-fill,minmax(88px,1fr));gap:6px;margin:8px 0}.rkc{display:grid;justify-items:center;background:#fff;border-radius:12px;padding:4px}.rkc img{width:100%}.rkc small{font:12px Jua;text-align:center}.rkc.no img{filter:brightness(0) opacity(.2)}.rkc.no small{color:#aaa}.lgids p{font:16px Jua;color:#7A5E48}.adm{display:grid;gap:8px;margin:8px 0}.admr{display:grid;gap:2px;text-align:left;background:#fff;border:2px solid #E8D8C0;border-radius:14px;padding:10px 14px}.admr b{font:21px Jua}.admr i{font:12px Jua;font-style:normal;background:#6B4FA0;color:#fff;border-radius:999px;padding:1px 8px}.admr em{font:19px Jua;font-style:normal;color:#C2621A}.admr span{font-size:15px}.pwf{display:grid;gap:10px;text-align:left}.pwf label{display:grid;gap:4px;font:17px Jua}.pwf input{font-size:22px;padding:8px 12px;border-radius:12px;border:2px solid #D9C6AA;background:#fff;color:#3E2B1D}.gfl{display:grid;grid-template-columns:repeat(auto-fill,minmax(120px,1fr));gap:8px;margin:10px 0}.gfl button{font:20px Jua}.gfc{display:grid;grid-template-columns:110px 1fr;gap:12px;align-items:center;text-align:left;margin:8px 0}.gfc img{width:110px}.admdel{justify-self:start;margin-top:4px;font:14px Jua;padding:4px 12px;min-height:0;color:#B0442E;border-color:#E0A090}.lgidw{display:inline-flex;align-items:center;gap:2px}.lgx{min-height:0;padding:2px 8px;font-size:14px;border-radius:999px;background:transparent;border:1px solid #D9C6AA;color:#9A7A60}.lgid{font:20px Jua;padding:8px 18px;border-radius:999px;background:#fff;border:2px solid #F28C28;color:#8A4612}\n</style>",1)
# wire buttons (before cloudInit(); call at end)
rep('<button id="bookBtn">기록장</button>','<button id="bookBtn">기록장</button><button id="rankBtn" class="hide">🏆 랭킹</button><button id="admBtn" class="hide">👀 관리자</button><button id="outBtn" class="hide">나가기</button>')
rep("$('homeSave').onclick=","$('lgGo').onclick=loginGo;$('lgYes').onclick=loginNew;$('lgNo').onclick=()=>{lgPend=null;loginShow();$('lgPin').value=''};$('lgPin').onkeydown=e=>{if(e.key==='Enter')loginGo()};$('lgOut').onclick=logout;$('outBtn').onclick=logout;$('rankBtn').onclick=rankOpen;$('admBtn').onclick=admOpen;$('pwBtn').onclick=pwOpen;\n$('homeSave').onclick=")
s=s.replace('BUILDV',BUILD)
open(R/'index.html','w').write(s)
import json
json.dump({'v':BUILD},open(R/'version.json','w'))
print('built index.html (web) from src/index.html')
