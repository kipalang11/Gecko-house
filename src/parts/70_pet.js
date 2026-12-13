/* pet: 내 게코 (다마고치) */
const GDAY=36e5,DAYPH=20*6e4,DAYMS=GDAY,HOV=location.hash.match(/h=(\d+)/);
const hour=()=>HOV?+HOV[1]:new Date().getHours();
const EPOCH=new Date(2026,0,1).getTime();
function GT(t){const d=new Date(t),m=new Date(d.getFullYear(),d.getMonth(),d.getDate()).getTime(),di=Math.round((m-EPOCH)/864e5);return di*16*36e5+clamp(t-(m+7*36e5),0,16*36e5)}
const gnow=()=>GT(Date.now());
const lockNow=()=>{if(window.__nolock&&window.__nolock())return false;const h=hour();return h>=23||h<7};
const dIdx=t=>Math.floor(t/GDAY);
const phaseLeft=()=>{const r=gnow()%GDAY;return r<DAYPH?DAYPH-r:GDAY-r};const rday=()=>Math.floor((Date.now()-EPOCH)/864e5);
const hm=ms=>{const m=Math.max(1,Math.ceil(ms/6e4));return m>=60?Math.floor(m/60)+'시간'+(m%60?' '+m%60+'분':''):m+'분'};
const today=()=>dIdx(gnow());
const EVERY={baby:1,juv:2,adult:3},SHED={baby:10,juv:14,adult:28},GAIN={baby:.8,juv:1.2,adult:.3};
const REQ=['water','temp','poop','left','spray','feed'];
const WK='일월화수목금토';
let flStep=0,holding=0,lastP='';
const pst=()=>S.P.w<25?'baby':S.P.w<45?'juv':'adult';
const awake=()=>gnow()%GDAY>=DAYPH;
const wl=()=>hm(phaseLeft())+' 뒤';
const lightsOff=()=>awake();
const moodNow=()=>{const P=S.P;if(P.mood==null){P.mood=70;P.moodAt=gnow()}return clamp(P.mood-(gnow()-P.moodAt)/GDAY*40,0,100)};
function addMood(dv){const P=S.P;P.mood=clamp(moodNow()+dv,0,100);P.moodAt=gnow()}
const cleanNow=()=>{const P=S.P;return clamp(100-(today()-dIdx(P.floorAt))*9-(P.poop?35:0)-(P.left?15:0),0,100)};
let hunt=null,seek=null,quizOn=0,curFace='';
const WORM='<svg viewBox="0 0 60 24" style="width:100%;display:block"><g fill="#E8BE62" stroke="#8A5A1E" stroke-width="2"><ellipse cx="9" cy="12" rx="8" ry="7"/><ellipse cx="21" cy="12" rx="8" ry="7"/><ellipse cx="33" cy="12" rx="8" ry="7"/><ellipse cx="45" cy="12" rx="8" ry="7"/></g><circle cx="50" cy="10" r="1.6" fill="#3E2B1D"/></svg>';
const QZ=[['게코가 가장 활발한 시간은?',['낮','해질녘과 밤','하루 종일'],1],['게코를 만질 때 절대 잡으면 안 되는 곳은?',['꼬리','배','등'],0],['물은 얼마나 자주 갈아 줄까요?',['매일','일주일에 한 번','한 달에 한 번'],0],['귀뚜라미에 묻혀 주는 하얀 가루는?',['설탕','칼슘','소금'],1],['따뜻한 쪽 바닥 온도로 알맞은 것은?',['20℃','30℃','40℃'],1],['아기 게코에게 안전한 바닥재는?',['모래','키친타월','자갈'],1],['허물을 벗을 때 꼭 필요한 것은?',['촉촉한 은신처','더 뜨거운 히터','굶기기'],0],['다 먹지 않은 귀뚜라미는?',['그대로 둬요','꼭 치워요','하나 더 넣어요'],1],['게코를 만지기 전과 후에 할 일은?',['손 씻기','노래 부르기','박수 치기'],0],['꼬리가 통통하면?',['건강하다는 뜻','아프다는 뜻','배고프다는 뜻'],0],['게코가 혀를 날름거리는 이유는?',['냄새를 맡으려고','화가 나서','졸려서'],0],['레오파드 게코는 얼마나 살까요?',['1~2년','10~20년','100년'],1],['똥의 하얀 부분은?',['병이에요','소변 성분이라 정상','먹이 찌꺼기'],1],['밤에 사육장 조명은?',['밝게 켜 둬요','꺼 줘요','반짝반짝 켜요'],1],['게코가 기운이 없을 때 먼저 볼 것은?',['온도','장난감','이름표'],0],['다 큰 게코는 얼마나 자주 먹을까요?',['하루 세 번','2~3일에 한 번','한 달에 한 번'],1]];
const feedDue=()=>today()-dIdx(S.P.fedAt)>=EVERY[pst()];
const starving=()=>gnow()-S.P.fedAt>(EVERY[pst()]+2)*DAYMS;
const shedOn=()=>gnow()>=S.P.shedNext;
const pday=()=>S.P?(S.P.base||8)+today()-dIdx(S.P.since):8;
function initPet(){const t=gnow(),d=dIdx(t);if(!S.P)S.P={gt:1,since:t,w:15,aff:clamp(30+S.aff*6,0,100),lv:0,fedAt:t,gutDay:-1,poop:0,poopPend:0,left:0,waterDay:d,tempDay:d,temp:30,day:d,shedNext:t+10*DAYMS,sprays:0,weighAt:t,floorAt:t-3*DAYMS,hN:0,light:-1,stamps:[d],done:{d,l:[]},wlog:[{d:7,w:15}],sheds:0,seen:t,notice:''};S.P.lv=Math.floor(S.P.aff/20);if(!S.pets){S.pets=[{id:1,name:S.name,morph:S.morph||'normal'}];S.cur=1;S.petSeq=1}S.step='pet';S.at='kid';feedStep=0;H={w1:0,hold:0};save()}
function catchUp(){const P=S.P,t=gnow();if(!P)return;if(t-P.seen>8*GDAY){P.fedAt=t-EVERY[pst()]*DAYMS;P.poop=0;P.poopPend=0;P.left=0;P.aff=Math.max(10,P.aff-15);P.lv=Math.floor(P.aff/20);P.mood=10;P.moodAt=t;P.notice='vet'}P.seen=t;save()}
function roll(){const P=S.P,d=today();if(P.poopPend&&gnow()>=P.poopPend){P.poop=1;P.poopPend=0}
if(P.day!==d){P.day=d;const r=Math.random();P.temp=r<.15?27:r<.25?26:r<.32?33:[29,30,30,31][Math.floor(Math.random()*4)];P.hN=0;P.done={d,l:[]}}
if(gnow()-P.seen>6e4)P.seen=gnow();save()}
function ptasks(){const P=S.P,d=today(),o=[];
if(P.waterDay!==d)o.push('water');if(P.tempDay!==d)o.push('temp');if(P.poop)o.push('poop');if(P.left)o.push('left');
if(shedOn())o.push(P.sprays<3?'spray':'toes');
if(feedDue()){if(P.gutDay!==d)o.push('gut');o.push('feed')}
if(d-dIdx(P.weighAt)>=7)o.push('weigh');if(d-dIdx(P.floorAt)>=7)o.push('floor');
if(awake()&&P.hN<2)o.push('play');return o}
function pdone(lbl,a){const P=S.P;roll();P.aff=clamp(P.aff+(a||1),0,100);addMood(2);if(!P.done.l.includes(lbl))P.done.l.push(lbl);
const N=pday();let j=S.journal.find(x=>x.day===N&&x.n===S.name);if(!j){j={day:N,n:S.name,m:[],w:null};S.journal.push(j)}if(!j.m.includes(lbl))j.m.push(lbl);
if(!P.stamps.includes(P.day)&&!ptasks().some(k=>REQ.includes(k))){P.stamps.push(P.day);P.aff=clamp(P.aff+3,0,100);setTimeout(()=>{$('stTitle').textContent='오늘의 도장!';$('stampc').classList.add('on');setTimeout(()=>$('stampc').classList.remove('on'),2200)},900)}
const lv=Math.floor(P.aff/20);if(lv>P.lv){P.lv=lv;setTimeout(()=>toast('친밀도 ♥'+lv+'! '+(S.name||'게코')+'랑 더 친해졌어요'),2400);if(lv===3)S.album.push({day:N,n:S.name,f:'joy',c:'나를 알아봐요'});if(lv===5)S.album.push({day:N,n:S.name,f:'hand',c:'제일 친한 친구'})}
save();draw();return j}
function pmood(){if(flash)return flash;const P=S.P,h=hour();
if(zone(P.temp)!=='ok')return{f:'sick',m:P.temp<29?'으슬으슬 추워요… 온도계를 봐 주세요.':'너무 뜨거워요! 온도를 내려 주세요.'};
if(starving())return{f:'sick',m:'배가 너무 고파서 기운이 없어요…'};
if(shedOn()&&P.sprays<3)return{f:'shedding',m:'몸이 간질간질… 허물을 벗을 때가 됐어요. 촉촉하게 해 주세요.'};
if(!awake())return{f:'sleeping',m:'쿨쿨… 불이 꺼지면 깨어날게요.'};
if(P.left)return{f:'surprised',m:'귀뚜라미가 자꾸 날 건드려요! 치워 주세요.'};
if(moodNow()<25&&!feedDue())return{f:'sleepy',m:'심심하고 쓸쓸해요… 같이 놀아 줄래요?'};
if(feedDue())return{f:'hungry',m:'배고파요! 오늘은 밥 먹는 날이에요.'};
if(shedOn())return{f:'happy',m:'허물을 다 벗었어요! 발가락도 봐 줄래요?'};
const L=['오늘 밤도 기분 좋아요.','사육장 구석구석 탐험 중이에요.','혀로 날름날름, 냄새를 맡고 있어요.',P.aff>=60?'어? 너 왔구나! 반가워요.':'누가 왔나 두리번두리번…',pst()!=='baby'?'꼬리가 통통해졌어요!':'얼른 크고 싶어요!'];
return{f:'happy',m:L[Math.floor(new Date().getMinutes()/12)%L.length]}}
function pstory(){const n=S.name||'게코';if(!awake())return'조명이 켜진 낮이에요. '+n+'는 은신처에서 자는 시간이에요. '+hm(phaseLeft())+' 뒤에 밤이 되면 깨어나요.';return'조명이 꺼진 밤이에요! '+n+'가 깨어나 돌아다녀요. '+hm(phaseLeft())+' 뒤에 다시 잠들어요.'}
const PT={water:['물 갈기','bowl_clean','물그릇을 눌러 새 물로 바꿔요. 물은 매일 새로!'],temp:['온도 확인','heatmat','온도계를 보고 초록 칸에 오게 맞춰요.'],poop:['똥 치우기','tweezers','바닥에 똥이 있어요. 집게로 치워요.'],left:['남은 귀뚜라미 치우기','tweezers','다 못 먹은 귀뚜라미가 돌아다녀요.'],spray:['촉촉하게 만들기','spray','허물 벗을 때가 됐어요! 습식 은신처에 물을 3번 뿌려요.'],toes:['발가락 확인',null,'허물을 다 벗었는지 발가락을 봐요.'],gut:['귀뚜라미 밥 주기','insect_box','오늘 밤 먹을 귀뚜라미에게 먼저 당근을 줘요.'],feed:['귀뚜라미 사냥','cricket','칼슘 가루를 묻힌 뒤, 뛰어다니는 귀뚜라미를 눌러 잡게 해 줘요.'],weigh:['몸무게 재기','scale','일주일에 한 번, 얼마나 컸는지 재 봐요.'],floor:['일주일 대청소','towel','헌 키친타월을 걷고 새것을 깔아요.'],play:['함께 놀기',null,'손을 씻고 천천히 손을 내밀어요. 하루 두 번까지만!']};
function pcard(id){const P=S.P,[t,ic,ds]=PT[id],aw=awake(),sl='<p class="note">지금은 자는 시간이에요. '+wl()+'에 깨면 해요.</p>';let c='';
if(id==='water')c='<button data-a="p_water">새 물로 바꾸기</button>';
if(id==='temp')c='<div class="row"><button data-a="p_tdown" aria-label="온도 내리기">− 내리기</button><span class="tnum" style="color:var(--'+(zone(P.temp)==='ok'?'ok':zone(P.temp)==='warn'?'warn':'bad')+')">'+P.temp+'℃</span><button data-a="p_tup" aria-label="온도 올리기">+ 올리기</button></div><div class="row" style="margin-top:8px"><button class="main" data-a="p_tok"'+(zone(P.temp)!=='ok'?' disabled':'')+'>이 온도로 할게요</button></div>';
if(id==='poop')c='<button class="ib" data-a="p_poop"><img src="'+I('tweezers')+'" alt="">집게로 치우기</button>';
if(id==='left')c='<button class="ib" data-a="p_left"><img src="'+I('tweezers')+'" alt="">집게로 치우기</button>';
if(id==='spray')c='<button class="ib main" data-a="p_spray"><img src="'+I('spray')+'" alt="">칙! ('+P.sprays+'/3)</button>';
if(id==='toes')c=aw?'<button class="main" data-a="p_toes">발가락 살펴보기</button>':sl;
if(id==='gut')c='<button class="ib" data-a="p_gut"><img src="'+I('insect_box')+'" alt="">당근 넣기</button>';
if(id==='feed')c=!aw?sl:hunt?'<p class="note">사육장의 귀뚜라미를 눌러요! 남은 귀뚜라미 '+hunt.left+'마리</p>':'<div class="row"><button class="ib" data-a="p_cal"'+(feedStep?' disabled':'')+'><img src="'+I('calcium')+'" alt="">① 칼슘 묻히기 '+(feedStep?'✓':'')+'</button><button class="main" data-a="p_hunt"'+(!feedStep?' disabled':'')+'>② 사냥 시작!</button></div>';
if(id==='weigh')c='<button class="ib main" data-a="p_weigh"><img src="'+I('scale')+'" alt="">저울에 살짝 올리기</button>';
if(id==='floor')c='<div class="row"><button data-a="p_fl1"'+(flStep?' disabled':'')+'>① 헌 키친타월 걷기 '+(flStep?'✓':'')+'</button><button class="ib main" data-a="p_fl2"'+(!flStep?' disabled':'')+'><img src="'+I('towel')+'" alt="">② 새것 깔기</button></div>';
if(id==='play')c='<div class="row"><button data-a="p_w1"'+(H.w1?' disabled':'')+'>① 비누로 손 씻기 '+(H.w1?'✓':'')+'</button></div><div class="row" style="margin-top:8px"><button class="main" data-a="p_hand"'+(!H.w1||H.hold?' disabled':'')+'>② 천천히 손 내밀기 '+(H.hold?'✓':'')+'</button></div><div class="row" style="margin-top:8px"><button data-a="p_w2"'+(!H.hold?' disabled':'')+'>③ 놀고 나서 손 씻기</button></div>';
return'<div class="mis"><div class="mh">'+(ic?'<img src="'+I(ic)+'" alt="">':'')+'<h3>'+t+'</h3>'+(REQ.includes(id)?'':'<span class="pill" style="font-size:13px;padding:2px 8px">'+(id==='play'?'놀이':'보너스')+'</span>')+'</div><p>'+ds+'</p>'+c+'</div>'}
function drawPet(){const P=S.P;roll();
const mo=pmood(),g=$('gecko'),face=!flash&&mo.f==='happy'?'idle':mo.f,src=G(face);curFace=face;if(!g.src.endsWith(src))g.src=src;
const mc='m-'+face;if(!g.classList.contains(mc)){[...g.classList].filter(c=>c.startsWith('m-')).forEach(c=>g.classList.remove(c));g.classList.add(mc)}
g.classList.toggle('still',km()!=='normal');$('handc').querySelector('img').src=G('hand');
const st=pst(),gw={baby:29,juv:33,adult:38}[st];g.style.width=gw+'%';g.style.left=(33+(38-gw)/2)+'%';
$('zzz').classList.toggle('hide',face!=='sleeping');$('bubble').textContent=mo.m;$('handc').classList.toggle('on',!!H.hold);$('htxt').textContent=H.hold?(flash?flash.m:(S.name||'게코')+'가 손 위에 있어요. 다 놀면 ③ 손 씻기!'):'';
const h=hour(),T=ptasks(),dk=awake();$('scene').classList.toggle('isnight',dk);$('scene').classList.toggle('dark',dk);$('vGame').classList.add('pet');
g.style.visibility=seek?'hidden':'';g.classList.toggle('roam',face==='idle'&&!seek&&!hunt);
$('sky').innerHTML=!dk?'<svg viewBox="0 0 40 40"><circle cx="20" cy="20" r="9" fill="#FFC94A" stroke="#E0A12A" stroke-width="2"/><g stroke="#FFC94A" stroke-width="3" stroke-linecap="round"><path d="M20 3v5M20 32v5M3 20h5M32 20h5M8 8l3 3M29 29l3 3M8 32l3-3M29 11l3-3"/></g></svg>':'<svg viewBox="0 0 40 40"><path d="M26 4 A16 16 0 1 0 36 28 A13 13 0 1 1 26 4 Z" fill="#FFE27A" stroke="#C9A43A" stroke-width="2"/></svg>';
const t=P.temp;$('mark').style.bottom='calc('+Math.max(2,Math.min(98,(t-23)/13*100))+'% - 2px)';$('tval').textContent=t+'℃';$('heat').style.opacity=Math.max(.04,.06+(t-24)*.02).toFixed(2);
const wd=T.includes('water');$('bowl').src=I(wd?'bowl_dirty':'bowl_clean');$('bowl').classList.toggle('hl',wd);
$('poop').classList.toggle('hide',!P.poop);$('poop').classList.toggle('hl',!!P.poop);
$('scaleImg').classList.toggle('hide',!T.includes('weigh'));
$('stain').classList.toggle('hide',!(T.includes('floor')&&!flStep));$('stain').classList.remove('fadeout');
$('drops').style.opacity=shedOn()&&P.sprays>0?Math.min(1,P.sprays/3):0;
$('left').classList.toggle('hide',!P.left);
const d=today();$('days').innerHTML=Array.from({length:7},(_,i)=>{const x=d-6+i,got=P.stamps.includes(x),lb=pday()-6+i;return lb<1?'':'<span class="dot'+(got?' got':'')+(x===d?' now':'')+'" aria-label="'+lb+'일째'+(got?' 도장':'')+'">'+(got?'✓':lb)+'</span>'}).join('');
$('pill').textContent=pday()+'일째 · '+(awake()?'밤':'낮')+' '+hm(phaseLeft())+' 남음';
$('story').textContent=pstory();
$('full').style.width=clamp(100-(gnow()-P.fedAt)/(EVERY[st]*DAYMS)*70,5,100)+'%';$('moodB').style.width=Math.max(4,moodNow())+'%';$('cleanB').style.width=Math.max(4,cleanNow())+'%';
$('hearts').textContent='♥'.repeat(Math.ceil(P.aff/20))+'♡'.repeat(5-Math.ceil(P.aff/20));
$('bookBtn').innerHTML='기록장<span class="lg"> · 카드</span> '+S.cards.length+'/'+CK.length;
const req=T.filter(k=>REQ.includes(k)),opt=T.filter(k=>!REQ.includes(k)),stamped=P.stamps.includes(d);
const nx=feedDue()?'오늘은 밥 먹는 날':'다음 밥: '+(EVERY[st]-(d-dIdx(P.fedAt))===1?'내일':(EVERY[st]-(d-dIdx(P.fedAt)))+'일 뒤');
$('panel').innerHTML=friends()+'<div class="ph"><h2>'+nm()+'의 하루</h2><span>'+(stamped?'오늘의 도장 ✓':'할 일을 다 하면 도장!')+'</span></div><div class="pstat"><span>'+SGN[st]+'</span><span>'+P.w.toFixed(1)+'g</span><span>'+nx+'</span></div>'+
(P.notice==='vet'?'<div class="mis notice"><h3>다시 만나서 반가워요!</h3><p>오랫동안 못 와서 동물병원 선생님이 '+nm()+'를 대신 돌봐 줬어요. 게코는 날마다 돌봐 줘야 해요. 이제 다시 같이 지내요!</p><button class="main" data-a="p_ok">알겠어요</button></div>':'')+
(stamped&&!req.length?'<div class="mis stamp"><img src="'+I('stamp')+'" alt=""><p class="jua">오늘 꼭 할 일을 다 했어요! '+(awake()?'이제 같이 놀아요.':'밤이 되면 또 만나요.')+'</p></div>':'')+
req.map(pcard).join('')+(quizOn?qcard():'')+funBox()+opt.map(pcard).join('')+

(P.done.l.length?'<div class="donel">오늘 한 일 '+P.done.l.map(x=>'<b>'+x+'</b>').join('')+'</div>':'');
bindHoldPet();lastP=psig()}
const psig=()=>S.P?ptasks().join()+awake()+pmood().f+S.P.poop+Math.floor(moodNow()/10):'';
function funBox(){const P=S.P,d=today(),aw=awake(),pn=P.photo&&P.photo.d===d?P.photo.n:0;
const b=(a,t,sub,dis)=>'<button data-a="'+a+'"'+(dis?' disabled':'')+'>'+t+(sub?'<small>'+sub+'</small>':'')+'</button>';
const L=aw?[b('p_seek','숨바꼭질',seek?'어디 숨었을까?':'몇 번이든',!!seek||!!hunt),b('p_snack','밀웜 간식',P.snackDay===d?'내일 또 줘요':'하루 한 번',P.snackDay===d||!!hunt||!!seek)]:[b('p_peek','살짝 들여다보기',P.peekDay===d?'내일 또 봐요':'조용히 보기만',P.peekDay===d)];
L.push(b('p_photo','사진 찍기',(3-pn)+'장 남음',pn>=3||!!seek),b('p_quiz','오늘의 퀴즈',P.quizDay===d?'내일 또 만나요':'하루 한 문제',P.quizDay===d||quizOn));
return'<div class="mis"><div class="mh"><h3>'+(aw?'같이 놀기':'자는 동안')+'</h3><span class="pill" style="font-size:13px;padding:2px 8px">기분 '+Math.round(moodNow())+'</span></div><div class="funs">'+L.join('')+'</div></div>'}
function qcard(){const q=QZ[today()%QZ.length];return'<div class="mis notice"><h3>오늘의 퀴즈</h3><p style="color:var(--ink)">'+q[0]+'</p><div class="qz">'+q[1].map((o,i)=>'<button data-a="p_qa" data-v="'+i+'">'+o+'</button>').join('')+'</div></div>'}
function placeC(c){c.style.left=(14+Math.random()*60)+'%';c.style.top=(64+Math.random()*18)+'%'}
function endHunt(){if(!hunt)return;clearInterval(hunt.t);hunt.els.forEach(e=>e.remove());hunt=null}
function catchC(c){if(!hunt||c.dataset.gone)return;c.dataset.gone=1;const g=$('gecko');g.classList.remove('bump');void g.offsetWidth;g.classList.add('bump');c.style.opacity=0;setTimeout(()=>c.remove(),300);hunt.left--;
if(hunt.left>0){say('joy','덥석! 냠냠. '+hunt.left+'마리 남았어요!',1500);return}
clearInterval(hunt.t);hunt=null;const P=S.P,b=pst();P.fedAt=gnow();P.w=Math.min(70,Math.round((P.w+GAIN[b])*10)/10);if(!P.poop&&!P.poopPend)P.poopPend=gnow()+GDAY/2;addMood(15);feedStep=0;
say('joy','배불러요! 사냥 최고!',2600);const a=pst();if(a!==b){S.album.push({day:pday(),n:S.name,f:'joy',c:SGN[a]+'이 됐어요!'});setTimeout(()=>toast((S.name||'게코')+'가 '+SGN[a]+'이 됐어요!'),2800);give('grow')}give('calcium');pdone('귀뚜라미 사냥',3)}
function seekPick(i){if(!seek)return;const el=$(['hA','hB','hC'][i]);if(i===seek.ans){endSeek();addMood(12);S.P.aff=clamp(S.P.aff+1,0,100);save();say('joy','찾았다! 까꿍! 또 하자!',2400);return}
seek.miss++;el.classList.remove('shake');void el.offsetWidth;el.classList.add('shake');if(seek.miss>=2){endSeek();addMood(5);save();say('happy','여기 있었지롱! 다음엔 찾아봐요.',2400)}else say('happy','여기엔 없어요~ 한 번 더!',1800)}
function endSeek(){seek=null;['hA','hB','hC'].forEach(id=>$(id).classList.remove('tap','hl','shake'))}
['hA','hB','hC'].forEach((id,i)=>$(id).addEventListener('click',()=>seekPick(i)));
const PHC={idle:'두리번두리번 탐험 중',happy:'기분 좋은 하루',sleeping:'쿨쿨 낮잠 시간',hungry:'밥 기다리는 중',joy:'신난 얼굴!',sleepy:'졸린 얼굴',surprised:'깜짝!',sick:'시무룩한 날',shedding:'허물 벗는 중'};
function bindHoldPet(){const b=$('holdBtn');if(!b||b.disabled)return;let t0=0,raf=0;
const stop=()=>{cancelAnimationFrame(raf);holding=0;if(!t0)return;t0=0;$('hfill').style.width='0';say('surprised','너무 빨라요! 천천히 다시 해 봐요.',2000)};
const tick=()=>{const p=(performance.gnow()-t0)/2500;$('hfill').style.width=Math.min(100,p*100)+'%';if(p>=1){t0=0;holding=0;H.hold=1;$('handc').classList.add('on');setTimeout(()=>$('handc').classList.remove('on'),3000);say('joy',S.P.aff>=60?'할짝! 혀로 손을 맛봐요. 게코는 이렇게 냄새를 맡아요.':'손 위가 따뜻해요!',3000);return}raf=requestAnimationFrame(tick)};
b.onpointerdown=e=>{e.preventDefault();t0=performance.gnow();holding=1;raf=requestAnimationFrame(tick)};b.onpointerup=b.onpointerleave=b.onpointercancel=stop;b.oncontextmenu=e=>e.preventDefault()}
function g0(){$('gecko').classList.remove('roam')}
function pokePet(){if(seek)return;const P=S.P;P.aff=Math.max(0,P.aff-(awake()?1:2));save();say('surprised',awake()?'깜짝이야! 갑자기 만지면 놀라요. "함께 놀기"로 천천히 다가와 줘요.':'자고 있었는데… 낮에는 깨우지 말아 줘요.',2600)}
async function pfeed(){busy=1;await twTo(60,36);$('carry').innerHTML='';feedStep=0;const P=S.P,b=pst();P.fedAt=gnow();P.w=Math.min(70,Math.round((P.w+GAIN[b])*10)/10);if(!P.poop&&!P.poopPend)P.poopPend=gnow()+GDAY/2;if(Math.random()<.4)P.left=1;
say('joy','냠냠! 정말 맛있어요!',2600);await twAway();busy=0;const a=pst();if(a!==b){S.album.push({day:pday(),n:S.name,f:'joy',c:SGN[a]+'이 됐어요!'});setTimeout(()=>toast((S.name||'게코')+'가 '+SGN[a]+'이 됐어요!'),2800);give('grow')}give('calcium');pdone('먹이 주기',3)}
const TF=['since','fedAt','poopPend','shedNext','weighAt','floorAt','seen','moodAt'],DF=['waterDay','tempDay','gutDay','snackDay','peekDay','quizDay','day'];
function thaw(P){if(P.frozen==null)return;const g=gnow(),dt=g-P.frozen,dd=dIdx(g)-dIdx(P.frozen);TF.forEach(k=>{if(P[k])P[k]+=dt});DF.forEach(k=>{if(typeof P[k]==='number'&&P[k]>=0)P[k]+=dd});P.stamps=(P.stamps||[]).map(x=>x+dd);if(P.done)P.done.d+=dd;if(P.photo)P.photo.d+=dd;P.frozen=null}
function park(){const c=S.pets.find(x=>x.id===S.cur);if(!c)return;S.P.frozen=gnow();c.P=S.P;c.name=S.name;c.morph=S.morph}
function resetPlay(){feedStep=0;H={w1:0,hold:0};endHunt();endSeek();quizOn=0;flStep=0}
let addOn=0,addK='normal';
function friends(){const P=S.P;return'<div class="frs" role="group" aria-label="내 친구들">'+S.pets.map(p=>'<button class="fr'+(p.id===S.cur?' on':'')+'" data-a="p_sw" data-v="'+p.id+'" aria-pressed="'+(p.id===S.cur)+'"><img src="'+G('happy',p.morph)+'" alt=""><span>'+esc(p.name)+'</span><small>'+(p.id===S.cur?'돌보는 중':'쉬는 중')+'</small></button>').join('')+'<button class="fr add" data-a="p_add" aria-label="새 친구 데려오기">+<span>새 친구</span></button></div>'+(addOn?addCard():'')}
function addCard(){if(S.pets.length>=4){const o=S.pets.filter(p=>p.id!==S.cur);return'<div class="mis notice"><h3>친구는 4마리까지예요</h3><p>새 친구를 데려오려면, 한 친구를 좋은 주인에게 분양 보내야 해요. 분양 간 친구는 돌아오지 않아요. 지금 돌보는 친구는 보낼 수 없어요.</p><div class="row">'+o.map(p=>'<button data-a="p_rh" data-v="'+p.id+'">'+esc(p.name)+' 분양 보내기</button>').join('')+'</div><div class="row" style="margin-top:6px"><button data-a="p_add">닫기</button></div></div>'}
return'<div class="mis notice"><h3>새 친구 데려오기</h3><p>새 친구는 아기 게코예요. 지금 돌보는 친구는 쉬는 동안 시간이 멈춰요.</p><input id="pnm" maxlength="10" placeholder="새 친구 이름" style="width:100%;font:18px Jua;padding:8px 12px;border-radius:12px;border:2px solid var(--line);margin-bottom:8px"><div class="kms2">'+Object.keys(KM).filter(k=>KM[k].ok).map(k=>'<button data-a="p_ak" data-v="'+k+'" aria-pressed="'+(k===addK)+'"><img src="'+G('happy',k)+'" alt="">'+KM[k].n+'</button>').join('')+'</div><div class="row" style="margin-top:8px"><button class="main" data-a="p_new">데려오기</button><button data-a="p_add">닫기</button></div><p class="err" id="pnmErr"></p></div>'}
const PA={
p_sw:v=>{v=+v;if(v===S.cur||hunt||seek)return;park();const nx=S.pets.find(x=>x.id===v);S.P=nx.P;nx.P=null;S.name=nx.name;S.morph=nx.morph;S.cur=v;thaw(S.P);catchUp();resetPlay();addOn=0;save();view();toast(S.name+'를 돌봐요')},
p_add:()=>{addOn=addOn?0:1;draw()},
p_ak:v=>{addK=v;const n=$('pnm')?$('pnm').value:'';draw();if($('pnm'))$('pnm').value=n},
p_rh:v=>{v=+v;const b=document.querySelector('[data-a=p_rh][data-v="'+v+'"]');if(b&&!b.dataset.sure){b.dataset.sure=1;b.textContent='정말 보낼까요? 한 번 더';return}const p=S.pets.find(x=>x.id===v);S.pets=S.pets.filter(x=>x.id!==v);give('rehome');save();draw();toast(p.name+'가 좋은 주인을 만나러 갔어요')},
p_new:()=>{const n=($('pnm').value||'').trim().slice(0,10);if(!n){$('pnmErr').textContent='이름을 지어 주세요.';return}if(S.pets.length>=4)return;park();const t=gnow(),d=dIdx(t),id=(S.petSeq||S.pets.length)+1;S.petSeq=id;
S.P={gt:1,base:1,since:t,w:8,aff:30,lv:1,fedAt:t-GDAY,gutDay:-1,poop:0,poopPend:0,left:0,waterDay:-1,tempDay:-1,temp:30,day:d,shedNext:t+8*GDAY,sprays:0,weighAt:t,floorAt:t,hN:0,stamps:[],done:{d,l:[]},wlog:[{d:1,w:8}],sheds:0,seen:t,notice:'',mood:70,moodAt:t};
S.pets.push({id,name:n,morph:addK});S.cur=id;S.name=n;S.morph=addK;resetPlay();addOn=0;S.album.push({day:1,n,f:'joy',c:'새 친구가 왔어요!'});save();view();toast(n+'가 새 친구가 됐어요!')},
p_ok:()=>{S.P.notice='';save();draw()},
p_water:()=>{if(!ptasks().includes('water'))return say(awake()?'happy':'sleepy','물은 오늘 갈았어요.',1800);S.P.waterDay=today();say(awake()?'joy':'sleepy','시원한 새 물이에요!',2000);give('water');pdone('물 갈기',1)},
p_tup:()=>{if(S.P.temp<36){S.P.temp++;save();draw()}},p_tdown:()=>{if(S.P.temp>22){S.P.temp--;save();draw()}},
p_tok:()=>{if(zone(S.P.temp)!=='ok')return;S.P.tempDay=today();say(awake()?'joy':'sleepy','따끈따끈 딱 좋아요!',2000);pdone('온도 확인',1)},
p_poop:async()=>{if(busy||!S.P.poop)return;await pick($('poop'),25,12,'img/poop.webp');S.P.poop=0;give('poop');pdone('똥 치우기',1)},
p_left:async()=>{if(busy||!S.P.left)return;await pick($('left'),81,13,'img/cricket.webp');S.P.left=0;give('leftover');say('happy','휴, 이제 편해요.',2000);pdone('남은 귀뚜라미 치우기',1)},
p_spray:async()=>{busy=1;const sp=$('sprayImg'),m=$('mist');sp.classList.remove('hide','fadeout','squeeze');void sp.offsetWidth;sp.classList.add('squeeze');m.classList.remove('go');void m.offsetWidth;m.classList.add('go');S.P.sprays++;save();await sleep(500);busy=0;if(S.P.sprays>=3){await sleep(300);sp.classList.add('fadeout');setTimeout(()=>sp.classList.add('hide'),500);give('shed');pdone('촉촉하게 만들기',1)}else draw()},
p_toes:()=>{if(!awake())return;const P=S.P;P.shedNext=gnow()+SHED[pst()]*DAYMS;P.sprays=0;P.sheds=(P.sheds||0)+1;if(P.sheds===1)S.album.push({day:pday(),n:S.name,f:'shedding',c:'함께 살며 처음 벗은 허물'});say('joy','발가락 깨끗! 새 옷이 반짝반짝해요.',2600);pdone('허물 확인',2)},
p_gut:async()=>{busy=1;const b=$('boxImg'),c=$('carrot');b.classList.remove('hide','fadeout');c.style.transition='none';c.style.bottom='60%';c.classList.remove('hide');await sleep(40);c.style.transition='';c.style.bottom='16%';await sleep(700);c.classList.add('hide');await sleep(600);b.classList.add('fadeout');await sleep(500);b.classList.add('hide');busy=0;S.P.gutDay=today();give('gut');say(awake()?'happy':'sleepy','귀뚜라미도 당근 냠냠. 그 영양이 나한테 와요.',2400);pdone('귀뚜라미 밥 주기',1)},
p_f1:async()=>{if(!awake())return;busy=1;feedStep=1;twReset(CRK);await twTo(82,40);busy=0;draw()},
p_f2:async()=>{busy=1;const j=$('jarImg');j.classList.remove('hide','fadeout','shake');void j.offsetWidth;j.classList.add('shake');await sleep(1100);$('carry').innerHTML=CRK+DUST;feedStep=2;j.classList.add('fadeout');setTimeout(()=>j.classList.add('hide'),500);busy=0;say('hungry','하얀 가루가 묻었어요. 이제 주세요!',2000)},
p_f3:()=>{if(feedStep===1)return say('hungry','앗, 칼슘 가루를 먼저 묻혀 주세요! 뼈가 튼튼해져요.',2600);if(feedStep)pfeed()},
p_weigh:()=>{const P=S.P,wl=P.wlog||(P.wlog=[]),prev=wl.length?wl[wl.length-1].w:15;P.weighAt=gnow();wl.push({d:pday(),w:P.w});const df=Math.round((P.w-prev)*10)/10;say('happy',P.w+'g! '+(df>0?'지난번보다 '+df+'g 컸어요.':'지난번이랑 같아요. 다 크면 천천히 자라요.'),3200);give('health');const j=pdone('몸무게 재기',1);j.w=P.w;save()},
p_fl1:async()=>{busy=1;$('stain').classList.add('fadeout');await sleep(500);flStep=1;busy=0;say(awake()?'happy':'sleepy','헌 키친타월을 걷었어요. 이제 새것을 깔아요.',2400)},
p_fl2:async()=>{busy=1;const n=$('newTowel');n.style.transition='none';n.style.bottom='70%';n.classList.remove('hide','fadeout');await sleep(40);n.style.transition='bottom .7s ease-in';n.style.bottom='12%';await sleep(800);n.classList.add('fadeout');await sleep(500);n.classList.add('hide');busy=0;flStep=0;S.P.floorAt=gnow();give('clean');say('joy','바닥이 뽀송뽀송해요!',2400);pdone('대청소',2)},
p_wake:v=>{S.P.wake=+v;give('light');save();draw();toast('조명이 '+wl()+'에 꺼져요')},
p_cal:async()=>{busy=1;const j=$('jarImg');j.classList.remove('hide','fadeout','shake');void j.offsetWidth;j.classList.add('shake');await sleep(1100);feedStep=1;j.classList.add('fadeout');setTimeout(()=>j.classList.add('hide'),500);busy=0;say('hungry','하얀 가루를 묻혔어요. 이제 사냥 시작!',2000)},
p_hunt:()=>{if(!awake()||hunt||!feedStep)return;g0();hunt={left:3,els:[]};const sc=$('scene');for(let i=0;i<3;i++){const c=document.createElement('div');c.className='cricket tap hunt';c.setAttribute('role','button');c.setAttribute('aria-label','귀뚜라미');c.innerHTML='<img src="img/cricket.webp" alt="">';placeC(c);c.onclick=()=>catchC(c);sc.appendChild(c);hunt.els.push(c)}hunt.t=setInterval(()=>hunt&&hunt.els.forEach(c=>c.dataset.gone||placeC(c)),1500);say('hungry','귀뚜라미다! 눌러서 잡게 해 주세요!',2400)},
p_seek:()=>{if(!awake()||seek||hunt)return;g0();seek={ans:Math.floor(Math.random()*3),miss:0};['hA','hB','hC'].forEach(id=>$(id).classList.add('tap','hl'));say('happy','숨었다! 어느 은신처에 있게요? 눌러 봐요.',4000)},
p_snack:async()=>{const P=S.P;if(!awake()||P.snackDay===today())return;busy=1;twReset(WORM);await twTo(60,36);$('carry').innerHTML='';P.snackDay=today();addMood(15);save();say('joy','밀웜이다! 세상에서 제일 맛있어요!',2600);await twAway();busy=0;draw()},
p_peek:()=>{const P=S.P;if(P.peekDay===today())return;P.peekDay=today();addMood(5);save();say('sleeping','새근새근… 꿈에서 귀뚜라미를 쫓나 봐요.',3000)},
p_photo:()=>{const P=S.P,d=today();if(!P.photo||P.photo.d!==d)P.photo={d,n:0};if(P.photo.n>=3)return;P.photo.n++;const f=curFace||'happy';
S.album.push({day:pday(),n:S.name,m:S.morph,f,c:PHC[f]||'찰칵!'});addMood(3);save();const fl=document.createElement('div');fl.className='flashc';$('scene').appendChild(fl);setTimeout(()=>fl.style.opacity=0,60);setTimeout(()=>fl.remove(),700);toast('찰칵! 앨범에 저장했어요');draw()},
p_quiz:()=>{if(S.P.quizDay===today())return;quizOn=1;draw()},
p_qa:v=>{const q=QZ[today()%QZ.length],ok=+v===q[2];S.P.quizDay=today();quizOn=0;if(ok){addMood(8);S.P.aff=clamp(S.P.aff+2,0,100)}save();say(ok?'joy':'surprised',ok?'정답! 똑똑해요!':'아쉬워요! 정답은 "'+q[1][q[2]]+'"예요.',3200)},
p_w1:()=>{H.w1=1;say('happy','손에서 비누 냄새가 나요.',1800)},
p_hand:()=>{H.hold=1;say('joy',S.P.aff>=60?'할짝! 혀로 손을 맛봐요. 게코는 이렇게 냄새를 맡아요.':'손 위가 따뜻해요!',3000)},
p_w2:()=>{if(!H.hold)return;H={w1:0,hold:0};const P=S.P;P.hN++;addMood(20);give('hands');if(P.aff>=40)give('tail');say('joy',P.aff>=80?'나도 네가 제일 좋아!':'같이 놀아서 즐거웠어요!',2600);pdone('함께 놀기',5)}};
setInterval(()=>{if(S.at!=='kid'||S.step!=='pet'||inBook||busy||holding||flash||feedStep||H.w1||hunt||seek||quizOn||addOn)return;if(psig()!==lastP)draw()},15000);
setInterval(()=>{const l=lockNow();if(l!==window.__lk){window.__lk=l;view()}},20000);
window.__gh={mg:()=>bMG,gnow:()=>gnow(),GDAY,awake:()=>awake(),ptasks:()=>ptasks(),S:()=>S,save:()=>save()};
