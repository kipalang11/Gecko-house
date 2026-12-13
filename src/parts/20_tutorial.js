/* start */
$('inPlayer').value=S.player;$('inName').value=S.name;let pickK=S.morph||'normal';
function kms(){$('kms').innerHTML=Object.keys(KM).map(k=>'<button class="km" data-k="'+k+'" aria-pressed="'+(k===pickK)+'"'+(KM[k].ok?'':' disabled')+'><img src="'+G('happy',k)+'" alt=""><span>'+KM[k].n+'</span><small>'+(KM[k].ok?KM[k].d:'그림 준비 중')+'</small></button>').join('');if(S.at!=='breed'){const h=$('heroImg'),u=G('idle',pickK);if(!h.src.endsWith(u))h.src=u}
$('kms').querySelectorAll('[data-k]').forEach(b=>b.onclick=()=>{pickK=b.dataset.k;kms()})}
kms();
$('startBtn').onclick=()=>{const p=$('inPlayer').value.trim(),n=$('inName').value.trim();if(!p||!n){$('startErr').textContent='내 이름과 게코 이름을 모두 적어 주세요.';return}S.player=p;S.name=n;S.morph=pickK;S.cards.includes('morph')||S.cards.push('morph');S.step='setup';S.q=0;save();view()};
['inPlayer','inName'].forEach(id=>$(id).oninput=()=>$('startErr').textContent='');
/* setup */
function setup(){
const box=$('qbox');
if(S.q>=Q.length){box.innerHTML='<div class="qn">입양 준비 끝!</div><h2>사육장 완성! 이제 '+nm()+'를 데려와요.</h2><p>지식 카드 4장을 얻었어요. 기록장에서 다시 볼 수 있어요.</p><button class="main" id="goGame">'+nm()+' 데려오기</button>';$('goGame').onclick=()=>{S.step='game';initDay(1);view()};return}
const q=Q[S.q];
box.innerHTML='<div class="qn">입양 준비 '+(S.q+1)+' / '+Q.length+'</div><h2>'+q.q+'</h2><div class="opts">'+q.o.map((o,i)=>'<button class="opt" data-o="'+i+'">'+(o.img?'<span class="pics'+(o.img.length>1?' three':'')+'">'+o.img.map(n=>'<img src="'+I(n)+'" alt="">').join('')+'</span>':o.heat?'<span class="mini"><i style="width:'+o.heat+'%"></i></span>':'<span class="mini"><b style="'+o.th+'"></b></span>')+'<span>'+o.l+'</span></button>').join('')+'</div>'+(qfb?'<div class="fb '+qfb[0]+'">'+qfb[1]+'</div>':'');
box.querySelectorAll('[data-o]').forEach(b=>b.onclick=()=>{const o=q.o[+b.dataset.o];if(o.ok){S.cards.includes(q.card)||S.cards.push(q.card);qfb=['yes','정답! 지식 카드 「'+CARDS[q.card][0]+'」를 얻었어요.'];save();setup();setTimeout(()=>{qfb=null;S.q++;save();setup()},1500)}else{qfb=['no',q.no+' 다시 골라 봐요.'];setup()}});
}
/* game */
function initDay(d){S.day=d;S.phase='day';S.done={};S.temp=DAYS[d].temp;S.sprays=0;S.left=false;S.quiz={};S.dayCards=[];S.weighed=false;S.fed=false;feedStep=0;H={w1:0,hold:0};watching=0;save()}
function list(){return S.phase==='end'?[]:D()[S.phase]}
function mood(){
if(flash)return flash;
const z=zone(S.temp),d=S.day;
if(S.phase==='end')return{f:'happy',m:'오늘도 돌봐 줘서 고마워요!'};
if(S.phase==='day'&&d===4)return{f:'shedding',m:S.sprays>=3?'촉촉해서 허물이 잘 벗겨져요.':'몸이 간질간질해요… 허물을 벗고 있어요.'};
if(z!=='ok')return{f:'sick',m:S.temp<29?'으슬으슬 추워요… 따뜻한 쪽 온도를 올려 주세요.':'너무 뜨거워요! 온도를 조금 내려 주세요.'};
if(S.phase==='day')return{f:'sleeping',m:'쿨쿨… 낮에는 자요. 그동안 집을 돌봐 주세요.'};
if(S.left)return{f:'surprised',m:'귀뚜라미가 자꾸 날 건드려요! 치워 주세요.'};
if(D().night.includes('feed')&&!S.done.feed)return{f:'hungry',m:'배고파요! 귀뚜라미 주세요.'};
if(d===1)return{f:'happy',m:'여긴 어디지? 두리번두리번…'};
if(d===4&&!S.done.toes)return{f:'happy',m:'새 옷 어때요? 발가락도 봐 줄래요?'};
return{f:'happy',m:'오늘 밤도 기분 좋아요.'};
}
function card(id){
const m=M[id],dn=!!S.done[id],d=S.day;let t=m.t,ds=m.d,c='';
if(id==='water')c='<button data-a="water"'+(dn?' disabled':'')+'>새 물로 바꾸기</button>';
if(id==='temp')c='<div class="row"><button data-a="tdown" aria-label="온도 내리기">− 내리기</button><span class="tnum" id="tnum" style="color:var(--'+(zone(S.temp)==='ok'?'ok':zone(S.temp)==='warn'?'warn':'bad')+')">'+S.temp+'℃</span><button data-a="tup" aria-label="온도 올리기">+ 올리기</button></div><div class="row" style="margin-top:8px"><button class="main" data-a="tok"'+(dn||zone(S.temp)!=='ok'?' disabled':'')+'>이 온도로 할게요</button></div>';
if(id==='gut')c='<button class="ib" data-a="gut"'+(dn?' disabled':'')+'><img src="'+I('insect_box')+'" alt="">당근 넣기</button>';
if(id==='poop')c='<button class="ib" data-a="poop"'+(dn?' disabled':'')+'><img src="'+I('tweezers')+'" alt="">집게로 치우기</button>';
if(id==='spray')c='<button class="ib main" data-a="spray"'+(dn?' disabled':'')+'><img src="'+I('spray')+'" alt="">칙! ('+Math.min(S.sprays,3)+'/3)</button>';
if(id==='quizpoop'){c=S.quiz.qp?'<p class="note">맞아요! 하얀 부분은 소변 성분이라 정상이에요.</p><button class="ib" data-a="poop2"'+(dn?' disabled':'')+'><img src="'+I('tweezers')+'" alt="">집게로 치우기</button>':'<p style="color:var(--ink)">똥의 하얀 부분은 뭘까요?</p><div class="row"><button data-a="qp" data-v="0">아파서 생긴 거예요</button><button data-a="qp" data-v="1">소변 성분이라 정상이에요</button></div>'}
if(id==='cause')c=dn?'<p class="note">맞아요, 너무 추웠어요! 온도계를 보고 히터를 올려 줘요. 그래도 계속 아프면 어른과 함께 동물병원에 가요.</p>':'<div class="row"><button data-a="cz" data-v="0">배가 고파서</button><button data-a="cz" data-v="1">너무 추워서</button><button data-a="cz" data-v="2">심심해서</button></div>';
if(id==='floor')c=dn?'<p class="note">새 키친타월을 깔았어요. 바닥이 뽀송뽀송!</p>':'<div class="row"><button data-a="fl1"'+(S.quiz.fl1?' disabled':'')+'>① 헌 키친타월 걷기 '+(S.quiz.fl1?'✓':'')+'</button><button class="ib main" data-a="fl2"'+(!S.quiz.fl1?' disabled':'')+'><img src="'+I('towel')+'" alt="">② 새 키친타월 깔기</button></div>';
if(id==='weigh')c=S.weighed?'<p class="note">15g! 처음 왔을 때(12g)보다 3g 컸어요.</p>':'<button class="ib main" data-a="weigh"><img src="'+I('scale')+'" alt="">저울에 살짝 올리기</button>';
if(id==='watch')c=dn?'':'<button class="main" data-a="watch"'+(watching?' disabled':'')+'>'+(watching?'조용히 지켜보는 중…':'지켜보기 시작')+'</button><div class="prog"><i id="wprog"></i></div>';
if(id==='feed')c=dn?'':'<div class="row"><button class="ib" data-a="f1"'+(feedStep?' disabled':'')+'><img src="'+I('cricket')+'" alt="">① 귀뚜라미 꺼내기</button><button class="ib" data-a="f2"'+(feedStep!==1?' disabled':'')+'><img src="'+I('calcium')+'" alt="">② 칼슘 뿌리기</button><button class="main" data-a="f3"'+(!feedStep?' disabled':'')+'>③ 게코에게 주기</button></div>';
if(id==='leftover')c=dn?'':'<button class="ib" data-a="left"'+(!S.left?' disabled':'')+'><img src="'+I('tweezers')+'" alt="">'+(S.left?'집게로 치우기':'먹이를 준 뒤에 해요')+'</button>';
if(id==='toes')c=dn?'<p class="note">발가락 깨끗해요! 허물이 하나도 안 남았어요.</p>':'<button class="main" data-a="toes">발가락 살펴보기</button>';
if(id==='handle'){const h=HS[D().hs];t=h.t;ds=h.d;c=dn?'<p class="note">잘했어요! 만진 뒤에도 손을 씻었어요.</p>':'<div class="row"><button data-a="w1"'+(H.w1?' disabled':'')+'>① 비누로 손 씻기 '+(H.w1?'✓':'')+'</button></div><div class="row" style="margin-top:8px"><button class="main" data-a="hand"'+(!H.w1||H.hold?' disabled':'')+'>② 천천히 손 내밀기 '+(H.hold?'✓':'')+'</button></div><div class="row" style="margin-top:8px"><button data-a="w2"'+(!H.hold?' disabled':'')+'>③ 만진 뒤 손 씻기</button></div>'}
return '<div class="mis'+(dn?' done':'')+'"><div class="mh">'+(m.ic&&id!=='handle'?'<img src="'+I(m.ic)+'" alt="">':'')+'<h3>'+t+'</h3><span class="chk">✓</span></div><p>'+ds+'</p>'+c+'</div>';
}
function draw(){
if(S.at!=='kid'||inBook)return;if(S.step==='pet')return drawPet();if(S.step!=='game')return;$('scene').classList.remove('dark');$('gecko').style.width='';$('gecko').style.left='';$('gecko').style.visibility='';$('gecko').classList.remove('roam');$('vGame').classList.remove('pet');
const mo=mood(),g=$('gecko'),face=!flash&&mo.f==='happy'&&S.phase!=='day'?'idle':mo.f,src=G(face);if(!g.src.endsWith(src))g.src=src;
const mc='m-'+face;if(!g.classList.contains(mc)){[...g.classList].filter(c=>c.startsWith('m-')).forEach(c=>g.classList.remove(c));g.classList.add(mc)}
g.classList.toggle('still',km()!=='normal');$('handc').querySelector('img').src=G('hand');
$('zzz').classList.toggle('hide',face!=='sleeping');
$('bubble').textContent=mo.m.replace('게코',S.name||'게코');const hon=S.phase==='night'&&list().includes('handle')&&!S.done.handle&&H.hold;$('handc').classList.toggle('on',!!hon);$('htxt').textContent=hon?(flash?$('bubble').textContent:(S.name||'게코')+'가 손 위에 있어요. 다 됐으면 ③ 손 씻기!'):'';
const n=S.phase!=='day';$('scene').classList.toggle('isnight',n);
$('sky').innerHTML=n?'<svg viewBox="0 0 40 40"><path d="M26 4 A16 16 0 1 0 36 28 A13 13 0 1 1 26 4 Z" fill="#FFE27A" stroke="#C9A43A" stroke-width="2"/></svg>':'<svg viewBox="0 0 40 40"><circle cx="20" cy="20" r="9" fill="#FFC94A" stroke="#E0A12A" stroke-width="2"/><g stroke="#FFC94A" stroke-width="3" stroke-linecap="round"><path d="M20 3v5M20 32v5M3 20h5M32 20h5M8 8l3 3M29 29l3 3M8 32l3-3M29 11l3-3"/></g></svg>';
const t=S.temp;$('mark').style.bottom='calc('+Math.max(2,Math.min(98,(t-23)/13*100))+'% - 2px)';$('tval').textContent=t+'℃';$('heat').style.opacity=Math.max(.04,.06+(t-24)*.02).toFixed(2);
const wd=S.phase==='day'&&list().includes('water')&&!S.done.water;
$('bowl').src=I(wd?'bowl_dirty':'bowl_clean');$('bowl').classList.toggle('hl',wd);
const pp=S.phase==='day'&&((list().includes('poop')&&!S.done.poop)||(list().includes('quizpoop')&&!S.done.quizpoop));
$('poop').classList.toggle('hide',!pp);$('poop').classList.toggle('hl',pp);
$('scaleImg').classList.toggle('hide',!(S.day===7&&S.phase==='day'&&list().includes('weigh')));
const fl=S.day===7&&S.phase==='day'&&list().includes('floor')&&!S.done.floor;$('stain').classList.toggle('hide',!(fl&&!S.quiz.fl1));$('stain').classList.remove('fadeout');
$('drops').style.opacity=S.day===4&&S.sprays>0?Math.min(1,S.sprays/3):0;
$('left').classList.toggle('hide',!S.left);
$('days').innerHTML=Array.from({length:7},(_,i)=>{const d=i+1,got=S.journal.some(j=>j.day===d);return '<span class="dot'+(got?' got':'')+(d===S.day&&S.phase!=='end'?' now':'')+'" aria-label="'+d+'일차">'+(got?'✓':d)+'</span>'}).join('');
$('pill').textContent=S.day+'일차 · '+(S.phase==='day'?'낮':S.phase==='night'?'밤':'하루 끝');
$('story').textContent=S.phase==='day'?D().sd:D().sn;
$('full').style.width=(S.fed||S.done.watch?100:S.phase==='day'?60:25)+'%';
$('bookBtn').innerHTML='기록장<span class="lg"> · 카드</span> '+S.cards.length+'/'+CK.length;
$('hearts').textContent='♥'.repeat(Math.min(5,S.aff))+'♡'.repeat(Math.max(0,5-S.aff));
const L=list();
$('panel').innerHTML=S.phase==='end'?'<div class="mis done endc" id="endc"><img src="'+I('stamp')+'" alt=""><h3>'+S.day+'일차 완료!</h3><p>'+(S.dayCards.length?'새 지식 카드 '+S.dayCards.length+'장을 얻었어요. ':'')+'앨범에 오늘의 사진이 추가됐어요.</p><button class="main" data-a="next">'+(S.day<7?'다음 날로':'수료증 받기')+'</button></div>':'<div class="ph"><h2>'+(S.phase==='day'?'낮 미션':'밤 미션')+'</h2><span>'+(S.phase==='day'?'낮 미션을 다 하면 밤이 돼요':'다 하면 오늘의 도장!')+'</span></div>'+L.map(card).join('');
bindHold();
}
function complete(id,card){if(S.done[id])return;S.done[id]=true;save();give(card!==undefined?card:M[id].card);draw();check()}
function check(){const L=list();if(!L.length||!L.every(k=>S.done[k]))return;
if(S.phase==='day'){setTimeout(()=>{$('duskTxt').textContent=(S.name||'게코')+'가 깨어날 시간이에요.';$('dusk').classList.add('on');setTimeout(()=>{$('dusk').classList.remove('on');S.phase='night';give('night');save();draw()},1700)},700)}
else{setTimeout(endDay,1400)}}
function endDay(){S.phase='end';const p=D().ph;S.album.push({day:S.day,f:p[0],c:p[1]});
S.journal.push({day:S.day,m:[...D().day,...D().night].map(k=>k==='handle'?HS[D().hs].t:M[k].t),w:S.day===1?12:S.day===7?15:null});
save();draw();$('stTitle').textContent=S.day+'일차 완료!';$('stampc').classList.add('on');setTimeout(()=>{$('stampc').classList.remove('on');const e=$('endc');if(e&&innerWidth<860)e.scrollIntoView({behavior:'smooth',block:'center'})},2200)}
function nextDay(){$('stampc').classList.remove('on');if(S.day<7){initDay(S.day+1);draw();if(innerWidth<860)$('scene').scrollIntoView({behavior:'smooth',block:'start'})}else{S.step='cert';save();view()}}
const sleep=ms=>new Promise(r=>setTimeout(r,ms));let busy=0;
const CRK='<img src="img/cricket.webp" alt="">',DUST='<svg class="dust" viewBox="0 0 100 86"><g fill="#fff" stroke="#bbb" stroke-width="1"><circle cx="30" cy="40" r="7"/><circle cx="48" cy="32" r="7"/><circle cx="62" cy="48" r="7"/><circle cx="40" cy="58" r="6"/><circle cx="76" cy="30" r="6"/></g></svg>';
async function twTo(x,y){const t=$('tw');t.classList.remove('hide');await sleep(30);t.style.left=x+'%';t.style.bottom=y+'%';await sleep(760)}
function twReset(c){const t=$('tw');t.style.transition='none';t.style.left='100%';t.style.bottom='75%';$('carry').innerHTML=c||'';void t.offsetWidth;t.style.transition=''}
async function twAway(){await twTo(100,75);$('tw').classList.add('hide');$('carry').innerHTML=''}
async function pick(el,x,y,img){busy=1;twReset('');await twTo(x,y);el.classList.add('hide');$('carry').innerHTML='<img src="'+img+'" alt="">';await sleep(200);await twAway();busy=0}
async function feedGo(){busy=1;await twTo(60,36);$('carry').innerHTML='';S.fed=true;feedStep=0;say('joy','냠냠! 정말 맛있어요!',2600);await twAway();busy=0;complete('feed');if(list().includes('leftover'))setTimeout(()=>{S.left=true;save();draw()},1500)}
const ACT={
water:()=>complete('water'),
tup:()=>{if(S.temp<36){S.temp++;save();draw()}},tdown:()=>{if(S.temp>22){S.temp--;save();draw()}},
tok:()=>{if(zone(S.temp)==='ok'){say(S.phase==='day'?'sleepy':'joy','따끈따끈 딱 좋아요!',2200);complete('temp')}},
gut:async()=>{busy=1;const b=$('boxImg'),c=$('carrot');b.classList.remove('hide','fadeout');c.style.transition='none';c.style.bottom='60%';c.classList.remove('hide');await sleep(40);c.style.transition='';c.style.bottom='16%';await sleep(700);c.classList.add('hide');say('sleepy','귀뚜라미도 당근 냠냠. 그 영양이 나한테 와요.',2600);await sleep(900);b.classList.add('fadeout');await sleep(500);b.classList.add('hide');busy=0;complete('gut')},
poop:async()=>{await pick($('poop'),25,12,'img/poop.webp');complete('poop')},poop2:async()=>{await pick($('poop'),25,12,'img/poop.webp');complete('quizpoop')},
spray:async()=>{busy=1;const sp=$('sprayImg'),m=$('mist');sp.classList.remove('hide','fadeout');sp.classList.remove('squeeze');void sp.offsetWidth;sp.classList.add('squeeze');m.classList.remove('go');void m.offsetWidth;m.classList.add('go');S.sprays++;save();await sleep(500);busy=0;if(S.sprays>=3){await sleep(300);sp.classList.add('fadeout');setTimeout(()=>sp.classList.add('hide'),500);complete('spray')}else draw()},
qp:v=>{if(v==='1'){S.quiz.qp=1;save();give('poop');draw()}else say('surprised','아니에요! 하얀 부분은 아파서 생긴 게 아니에요. 다시 생각해 봐요.',2600)},
cz:v=>{if(v==='1')complete('cause');else say('sick',v==='0'?'밥은 어젯밤에 잘 먹었어요… 다른 걸 살펴봐요.':'심심해서 아픈 건 아니에요… 온도계를 봐 줄래요?',2600)},
weigh:()=>{S.weighed=true;say('happy','15g! 나 많이 컸죠?',2600);complete('weigh')},
watch:()=>{watching=1;draw();requestAnimationFrame(()=>{const p=$('wprog');if(p){p.style.transition='width 4s linear';p.style.width='100%'}});watchT=setTimeout(()=>{watching=0;S.aff++;say('happy','여기가 내 집이구나. 마음에 들어요!',2600);complete('watch')},4000)},
f1:async()=>{busy=1;feedStep=1;twReset(CRK);await twTo(82,40);busy=0;draw()},
f2:async()=>{busy=1;const j=$('jarImg');j.classList.remove('hide','fadeout','shake');void j.offsetWidth;j.classList.add('shake');await sleep(1100);$('carry').innerHTML=CRK+DUST;feedStep=2;j.classList.add('fadeout');setTimeout(()=>{j.classList.add('hide')},500);busy=0;say('hungry','하얀 가루가 묻었어요. 이제 주세요!',2000)},
f3:()=>{if(feedStep===1)return say('hungry','앗, 칼슘 가루를 먼저 묻혀 주세요! 뼈가 튼튼해져요.',2600);feedGo()},
left:async()=>{if(busy||!S.left)return;await pick($('left'),81,13,'img/cricket.webp');S.left=false;save();say('happy','휴, 이제 편해요.',2000);complete('leftover')},
fl1:async()=>{busy=1;$('stain').classList.add('fadeout');await sleep(500);S.quiz.fl1=1;save();busy=0;say('sleepy','헌 키친타월을 걷었어요. 이제 새것을 깔아요.',2400)},
fl2:async()=>{busy=1;const n=$('newTowel');n.style.transition='none';n.style.bottom='70%';n.classList.remove('hide','fadeout');await sleep(40);n.style.transition='bottom .7s ease-in';n.style.bottom='12%';await sleep(800);n.classList.add('fadeout');await sleep(500);n.classList.add('hide');busy=0;say('joy','바닥이 뽀송뽀송해요!',2400);complete('floor')},
toes:()=>{say('joy','발가락 깨끗! 허물이 하나도 안 남았어요.',2400);complete('toes',null)},
w1:()=>{H.w1=1;say('happy','손에서 비누 냄새가 나요.',1800)},
hand:()=>{H.hold=1;S.aff++;save();const h=HS[D().hs];say('joy',h.ok,3000)},
w2:()=>{H={w1:0,hold:0};complete('handle',HS[D().hs].card)},
next:()=>nextDay()};
$('panel').onclick=e=>{const b=e.target.closest('[data-a]');if(!b||b.disabled||busy)return;const A=S.step==='pet'?PA:ACT;if(A[b.dataset.a])A[b.dataset.a](b.dataset.v)};
function bindHold(){const b=$('holdBtn');if(!b||b.disabled)return;let t0=0,raf=0;
const stop=ok=>{cancelAnimationFrame(raf);if(!t0)return;t0=0;$('hfill').style.width='0';if(!ok)say('surprised','너무 빨라요! 천천히 다시 해 봐요.',2000)};
const tick=()=>{const p=(performance.now()-t0)/2500;$('hfill').style.width=Math.min(100,p*100)+'%';if(p>=1){t0=0;H.hold=1;S.aff++;save();const h=HS[D().hs];if(D().hs===3){$('handc').classList.add('on');setTimeout(()=>$('handc').classList.remove('on'),3200)}say('joy',h.ok,3000);return}raf=requestAnimationFrame(tick)};
b.onpointerdown=e=>{e.preventDefault();t0=performance.now();raf=requestAnimationFrame(tick)};
b.onpointerup=b.onpointerleave=b.onpointercancel=()=>stop(false);
b.oncontextmenu=e=>e.preventDefault()}
$('gecko').addEventListener('animationend',e=>{if(e.animationName==='bump')$('gecko').classList.remove('bump')});
const poke=()=>{const g=$('gecko');g.classList.remove('bump');void g.offsetWidth;g.classList.add('bump');if(S.step==='pet')return pokePet();
if(watching){clearTimeout(watchT);watching=0;say('surprised','깜짝이야! 오늘은 만지지 말고 지켜보기만 해요.',2600);return}
S.aff=Math.max(0,S.aff-1);save();
say('surprised',S.phase==='day'?'자고 있었는데! 낮에는 깨우지 말아 줘요.':'깜짝이야! 갑자기 만지면 놀라요.',2400)};
$('gecko').onclick=poke;$('gecko').onkeydown=e=>{if(e.key==='Enter')poke()};
const kb=(id,f)=>{$(id).onclick=f;$(id).onkeydown=e=>{if(e.key==='Enter'||e.key===' '){e.preventDefault();f()}}};
kb('bowl',()=>{if(S.step==='pet')return PA.p_water();if(S.phase==='day'&&list().includes('water')&&!S.done.water)complete('water');else say(S.phase==='day'?'sleepy':'happy','물은 아까 갈았어요.',1800)});
kb('poop',()=>{if(busy)return;if(S.step==='pet')return PA.p_poop();if(list().includes('poop'))ACT.poop();else if(S.quiz.qp)ACT.poop2();else say('sleepy','치우기 전에 똥을 잘 살펴봐요!',2200)});
kb('left',()=>S.step==='pet'?PA.p_left():ACT.left());
/* book */
$('bookBtn').onclick=()=>{inBook=1;view()};$('bookClose').onclick=()=>{inBook=0;view()};$('certBook').onclick=()=>{inBook=1;view()};$('certBreed').onclick=()=>{S.step='done';startBreed(1)};$('homeBtn').onclick=()=>{if(typeof endHunt==='function'){endHunt();endSeek()}inBook=0;S.at='home';save();view()};$('doorKid').onclick=()=>{S.at='kid';if(S.step==='pet')catchUp();feedStep=0;H={w1:0,hold:0};save();view()};$('doorBreed').onclick=()=>startBreed();
document.querySelectorAll('[data-tab]').forEach(b=>b.onclick=()=>{tab=b.dataset.tab;book()});
function book(){if(typeof cloudSt==='function')cloudSt();document.querySelectorAll('[data-tab]').forEach(b=>b.setAttribute('aria-pressed',b.dataset.tab===tab));
const B=$('bookBody');
if(tab==='cards')B.innerHTML='<div class="cards">'+CK.map((k,i)=>S.cards.includes(k)?'<div class="kc"><h3>'+CARDS[k][0]+'</h3><p>'+CARDS[k][1]+'</p><small>No.'+(i+1)+'</small></div>':'<div class="kc lock"><h3>???</h3><p>?</p><small>No.'+(i+1)+'</small></div>').join('')+'</div>';
if(tab==='album')B.innerHTML=S.album.length?'<div class="album">'+S.album.map(a=>'<div class="ph2"><img src="'+(a.k?I(MO[a.k].img):G(a.f))+'" alt=""><p>'+(a.k?a.n+' · ':'')+(a.day?a.day+'일차 · ':'')+a.c+'</p></div>').join('')+'</div>':'<p class="empty">하루를 마치면 사진이 생겨요.</p>';
if(tab==='journal')B.innerHTML=S.journal.length?'<div class="jr">'+S.journal.slice().reverse().map(j=>'<div class="je"><h3>'+j.day+'일차</h3><p>'+j.m.join(' · ')+(j.w?' · 몸무게 '+j.w+'g':'')+'</p></div>').join('')+'</div>':'<p class="empty">아직 기록이 없어요.</p>'}
$('resetBtn').onclick=()=>{if($('resetBtn').dataset.sure){const B=S.B;S=fresh();if(B)S.B=B;save();inBook=0;$('inPlayer').value='';$('inName').value='';$('resetBtn').textContent='내 게코 처음부터 다시 하기';delete $('resetBtn').dataset.sure;view()}else{$('resetBtn').dataset.sure=1;$('resetBtn').textContent='정말 처음부터 할까요? 한 번 더 누르세요 (브리더는 그대로예요)'}};
/* cert */
function cert(){document.querySelector('.cert .gk').src=G('hand');$('cWho').textContent=S.player+' 사육사';$('cTxt').textContent=S.player+' 사육사는 7일 동안 '+(S.name||'게코')+'를 정성껏 돌보아 레오파드 게코 사육 체험을 마쳤기에 이 수료증을 드립니다.';$('certBreed').textContent=(S.name||'게코')+'랑 브리더 시작하기';const d=new Date();$('cDate').textContent=d.getFullYear()+'년 '+(d.getMonth()+1)+'월 '+d.getDate()+'일'}
