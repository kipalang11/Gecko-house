/* migrate save */
if(S.step==='breed'){S.step='cert';initPet()}
if(S.P&&!S.P.gt){const P=S.P,g=gnow(),d=dIdx(g);['since','fedAt','shedNext','weighAt','floorAt','seen','moodAt'].forEach(k=>{if(P[k])P[k]=GT(P[k])});if(P.poopPend)P.poopPend=GT(P.poopPend);if(P.shedNext<g)P.shedNext=g+GDAY;P.waterDay=-1;P.tempDay=-1;P.gutDay=-1;P.snackDay=-1;P.peekDay=-1;P.quizDay=-1;P.day=-1;P.stamps=[];P.done={d,l:[]};P.photo=null;P.gt=1}
if(S.step==='pet'||S.P){delete S.P;delete S.pets;delete S.cur;S.step='done';S.at='breed'}
if(S.B){const f=S.B.geckos.find(g=>g.first);if(f&&S.name&&f.name===S.name){f.name='하루';[...S.B.geckos,...S.B.eggs].forEach(x=>{if(x.pf===f.id&&x.pfN===S.name)x.pfN='하루'})}}
S.at=['start','setup','game','cert'].includes(S.step)?'kid':'breed';if(S.at==='breed'&&!S.B)startBreed();save();booting=0;
/* cloud save + save code */
var CL={ref:null,ready:0,t:0,busy:0,again:0,status:'local'};
function cloudPush(){if(!CL||!CL.ready)return;clearTimeout(CL.t);CL.t=setTimeout(cloudWrite,2500)}
async function cloudWrite(){if(!CL.ready||!CL.ref)return;if(CL.busy){CL.again=1;return}CL.busy=1;/* 서버 기록이 이 기기 기록보다 새것이면 덮어쓰지 않고 그걸 불러와요 (다른 기기에서 한 입양 등이 사라지지 않게) */try{const sn=await CL.ref.get();if(sn&&sn.exists&&!(sn.metadata&&sn.metadata.fromCache)){const r=sn.data();if(r&&r.s&&(r.t||0)>(S.savedAt||0)){CL.busy=0;CL.again=0;cloudCheck(0);return}}}catch(e){}try{await CL.ref.set({s:JSON.stringify(S),t:S.savedAt||Date.now()});CL.status='cloud'}catch(e){CL.status='err'}CL.busy=0;if(inBook)cloudSt();if(CL.again){CL.again=0;cloudWrite()}}
function adopt(o){S=Object.assign(fresh(),o);S.at='home';inBook=0;feedStep=0;H={w1:0,hold:0};pickK=S.morph||'normal';$('inPlayer').value=S.player||'';$('inName').value=S.name||'';try{localStorage.setItem(K,JSON.stringify(S))}catch(e){}view()}
async function cloudCheck(first){if(!CL.ref)return;let snap;try{snap=await CL.ref.get()}catch(e){CL.status='err';return}
if(snap.metadata&&snap.metadata.fromCache)return 'cache';
if(snap.exists){const r=snap.data();if(r&&r.s&&(r.t||0)>(S.savedAt||0)&&!busy&&!hunt&&!seek){try{adopt(JSON.parse(r.s));if(!first)toast('다른 기기에서 한 기록을 불러왔어요')}catch(e){}}else if((S.savedAt||0)>(r.t||0)){CL.ready=1;cloudWrite()}}
else if(S.savedAt){CL.ready=1;cloudWrite()}
CL.ready=1;CL.status='cloud';if(inBook)cloudSt();return 'ok'}
async function cloudInit(){try{if(!window.claude||!window.claude.use)return;const db=await claude.use('db');if(!db)return;const u=await claude.use('user');if(!u)return;const id=await u.id();if(!id)return;
CL.ref=db.doc('data/users/'+id+'/save');let r=await cloudCheck(1);if(r==='cache'){await sleep(3000);r=await cloudCheck(1)}
document.addEventListener('visibilitychange',()=>{if(document.visibilityState==='visible')cloudCheck(0)})}catch(e){CL.status='err'}if(inBook)cloudSt()}
function cloudSt(){$('cloudSt').textContent=CL.status==='cloud'?'자동 저장 켜짐: 같은 Claude 계정으로 여는 기기끼리는 기록이 저절로 이어져요. 다른 계정이나 아이 기기로 옮길 땐 저장 코드를 쓰세요.':CL.status==='err'?'자동 저장이 잠시 안 되고 있어요. 이 기기에는 그대로 저장돼요.':'이 기기에만 저장돼요. 다른 기기로 옮기거나 백업하려면 저장 코드를 만들어 두세요.'}
const b64e=u=>{let b='';for(let i=0;i<u.length;i+=8192)b+=String.fromCharCode.apply(null,u.subarray(i,i+8192));return btoa(b)};
const b64d=t=>Uint8Array.from(atob(t),c=>c.charCodeAt(0));
async function encSave(){const j=JSON.stringify(S);if(window.CompressionStream){const st=new Blob([j]).stream().pipeThrough(new CompressionStream('gzip'));return'GH1'+b64e(new Uint8Array(await new Response(st).arrayBuffer()))}return'GH0'+b64e(new TextEncoder().encode(j))}
async function decSave(c){c=c.replace(/\s+/g,'');const v=c.slice(0,3),u=b64d(c.slice(3));let j;if(v==='GH1'){const st=new Blob([u]).stream().pipeThrough(new DecompressionStream('gzip'));j=await new Response(st).text()}else if(v==='GH0')j=new TextDecoder().decode(u);else throw 0;const o=JSON.parse(j);if(!o||typeof o!=='object'||!('step' in o))throw 0;return o}
$('mkCode').onclick=async()=>{try{$('codeBox').value=await encSave();$('cpCode').disabled=false;$('codeMsg').textContent='코드를 만들었어요. 복사해서 다른 기기로 보내세요.'}catch(e){$('codeMsg').textContent='코드를 만들지 못했어요.'}};
$('cpCode').onclick=async()=>{try{await navigator.clipboard.writeText($('codeBox').value);$('codeMsg').textContent='복사했어요!'}catch(e){$('codeBox').select();$('codeMsg').textContent='코드를 길게 눌러 복사해 주세요.'}};
$('ldCode').onclick=async()=>{const b=$('ldCode');let o;try{o=await decSave($('codeBox').value)}catch(e){$('codeMsg').textContent='저장 코드가 맞지 않아요. 처음부터 끝까지 다 붙여 넣었는지 봐 주세요.';return}
if(!b.dataset.sure){b.dataset.sure=1;b.textContent='지금 기록이 이 코드로 바뀌어요. 한 번 더 누르세요';return}delete b.dataset.sure;b.textContent='이 코드로 불러오기';adopt(o);save();toast('저장 코드를 불러왔어요');$('codeBox').value=''};
$('sfxBtn').onclick=()=>{sfxOn=!sfxOn;try{localStorage.setItem(SFXK,sfxOn?'1':'0')}catch(e){}sfxBtnSet();if(sfxOn)sfx('coin')};sfxBtnSet();
$('homeSave').onclick=()=>{inBook=1;view();setTimeout(()=>$('saveBox').scrollIntoView({behavior:'smooth',block:'start'}),50)};
cloudInit();
if(S.at!=='breed')['idle','happy','sleeping','sleepy','joy','surprised','hungry','sick','shedding','hand'].forEach(f=>{const i=new Image();i.src=G(f)});
view();
}
