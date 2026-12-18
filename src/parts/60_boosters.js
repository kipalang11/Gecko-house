/* boosters & mini games */
const BMAX=10,HUNG=['hypo','superhypo','supertang','blizzard','pattern','eclipse','supersnow','snowalb','tangelo','patalb','snowecl','blazing','raptor','ssalb','totalecl','diablo','sunglow','ember','sraptor','star','rainbow','cloud','heart','rudolph','santa','xtree','candy'];let bMG=null,fedFx=null,poopFx=null;
function bstNow(){const B=S.B;if(!B.bst||B.bst.day!==rday())B.bst={day:rday(),n:0};return B.bst}
const RI=(a,b)=>a+Math.floor(Math.random()*(b-a+1));
function gname(){const g=S.B.geckos;return g.length?esc(g[RI(0,g.length-1)].name):'콩이'}
function mqGen(lv){const n=gname();let q,a,k=lv;if(lv==='mix')k=['e','h','g'][RI(0,2)];
if(k==='e'){if(Math.random()<.5){const x=RI(2,12),y=RI(1,20-x);a=x+y;q=n+'가 귀뚜라미 '+x+'마리를 먹고, 조금 뒤에 '+y+'마리를 더 먹었어요. 모두 몇 마리를 먹었을까요?'}else{const x=RI(6,20),y=RI(1,x-1);a=x-y;q='귀뚜라미 '+x+'마리 중에서 '+n+'가 '+y+'마리를 먹었어요. 몇 마리가 남았을까요?'}}
else if(k==='h'){if(Math.random()<.5){const x=RI(11,60),y=RI(11,99-x);a=x+y;q='코인이 '+x+'개 있었는데 '+y+'개를 더 벌었어요. 코인은 모두 몇 개일까요?'}else{const x=RI(30,99),y=RI(11,x-5);a=x-y;q='코인 '+x+'개로 '+y+'코인짜리 먹이를 샀어요. 코인이 몇 개 남았을까요?'}}
else{const x=RI(2,5),y=RI(2,9);a=x*y;q=Math.random()<.5?'사육장 '+y+'개에 게코가 '+x+'마리씩 살아요. 게코는 모두 몇 마리일까요?':n+'가 하루에 귀뚜라미 '+x+'마리씩 먹어요. '+y+'일 동안 몇 마리를 먹을까요?'}
const o=new Set([a]);const d=k==='h'?[1,10,-10,2,-1,11]:k==='g'?[1,-1,2,x2(a)]:[1,-1,2,-2,3];let i=0;while(o.size<4&&i<20){const v=a+d[i%d.length]*(i>=d.length?2:1);if(v>=0)o.add(v);i++}
return{q,a,o:[...o].sort(()=>Math.random()-.5)}}
function x2(a){return a>=10?-(a%10||5):5}
function mgOpen(type){
if(type==='ko'||type==='ma'||type==='gk'){bMG={type:'stu',sub:type};ovMake().classList.remove('big');stuStart();return}
bMG={type};ovMake().classList.toggle('big',type!=='math');
({math:mathStart,crk:crkStart,mem:memStart})[type]()}
function mgStop(){if(!bMG)return;(bMG.ts||[]).forEach(x=>{clearInterval(x);clearTimeout(x)})}
function mgClose(){mgStop();const o=$('mgov');if(o)o.remove();fedFx=null;bMG=null;save();renderBreed()}
function mgBox(h){const o=$('mgov');if(o)o.innerHTML='<div class="mgbox"><button class="x" data-m="close" aria-label="닫기">✕</button>'+h+'</div>'}
function mgWin(msg){mgStop();bMG.done=1;sfx('fan');if(bMG.type==='crk'||bMG.type==='mem'){msHit(bMG.type);mgBox('<h3>성공! 🎉</h3><p>'+msg+'</p><p class="mgnote">오늘의 미션에 이 놀이가 있으면 코인을 받아요. 부스터는 공부 퀴즈로 받아요.</p><div class="row"><button class="main" data-m="again">한 판 더</button><button data-m="close">그만하기</button></div>');return}if(bstNow().n>=BMAX){mgBox('<h3>성공! 🎉</h3><p>'+msg+'</p><p>오늘 부스터 '+BMAX+'개는 이미 다 받았어요. 그래도 정말 잘했어요! 부스터는 내일 다시 받을 수 있어요.</p><div class="row"><button class="main" data-m="again">한 판 더</button><button data-m="close">그만하기</button></div>');return}mgBox('<h3>성공! 🎉</h3><p>'+msg+' 부스터를 하나 골라요.</p><div class="mgpick"><button class="main" data-m="pick" data-v="lamp"><img src="img/item_incubator.webp" alt="">부화 촉진 램프<small>알 하나의 남은 시간 절반</small></button><button class="main" data-m="pick" data-v="vit"><img src="img/item_cal.webp" alt="">성장 영양제<small>아기 하나가 어른 되는 시간 절반</small></button></div><p class="mgnote">게임 아이템이에요. 진짜 게코는 빨리 키울 수 없어요.</p>')}
function mgLose(msg){mgStop();mgBox('<h3>아쉬워요!</h3><p>'+msg+'</p><div class="row"><button class="main" data-m="again">다시 하기</button><button data-m="close">그만하기</button></div>')}
const MG={close:()=>mgClose(),again:()=>{const t=bMG.type,sub=bMG.sub;mgStop();bMG={type:t,sub};({math:mathStart,crk:crkStart,mem:memStart,stu:stuStart})[t]()},
slv:v=>{S.lv=v;save();if(bMG&&bMG.type==='stu'){bMG.hist=[];stuStart()}else mgClose()},sans:v=>stuAns(v),say:()=>{if(bMG&&bMG.cur){const o=sfxOn;sfxOn=true;speak(bMG.cur.say);sfxOn=o}},snext:()=>{if(bMG){bMG.wait=0;stuQ()}},
pick:v=>{const B=S.B,it=B.items||(B.items={});it[v]=(it[v]||0)+1;bstNow().n++;bmsg=(v==='lamp'?'부화 촉진 램프':'성장 영양제')+'를 받았어요! '+(v==='lamp'?'부화기에서':'아기 게코를 눌러서')+' 쓸 수 있어요.';toast(v==='lamp'?'부화 촉진 램프 +1':'성장 영양제 +1');mgClose()},
lv:v=>{bMG.lv=v;bMG.ok=0;bMG.bad=0;mathQ()},
ans:v=>{const m=bMG;if(m.wait)return;if(+v===m.cur.a){m.ok++;if(m.ok>=3)return mgWin('3문제를 맞혔어요!');m.fb='<p class="mgok">딩동댕! '+m.ok+' / 3</p>';mathQ()}else{m.bad++;if(m.bad>=3)return mgLose('정답은 '+m.cur.a+'이었어요. 다시 해 볼까요?');m.fb='<p class="mgno">앗, 정답은 '+m.cur.a+'이었어요. 다음 문제!</p>';mathQ()}},
card:v=>memFlip(+v)};
function mathStart(){mgBox('<h3>산수 문제</h3><p>게코 문제 3개를 맞히면 부스터를 받아요. 3번 틀리면 다시 해요.</p><div class="mgpick"><button class="main" data-m="lv" data-v="e">쉬움<small>20까지 더하기·빼기</small></button><button class="main" data-m="lv" data-v="h">보통<small>100까지 더하기·빼기</small></button><button class="main" data-m="lv" data-v="g">구구단<small>2단~5단</small></button><button class="main" data-m="lv" data-v="mix">섞어서<small>골고루</small></button></div>')}
function mathQ(){const m=bMG;m.cur=mqGen(m.lv);mgBox('<h3>산수 문제 <small>'+m.ok+' / 3 맞힘</small></h3>'+(m.fb||'')+'<p class="mgq">'+m.cur.q+'</p><div class="mgans">'+m.cur.o.map(v=>'<button class="main" data-m="ans" data-v="'+v+'">'+v+'</button>').join('')+'</div>');m.fb=''}
function crkStart(){const m=bMG;m.sc=0;m.left=20;m.ts=[];mgBox('<h3>귀뚜라미 잡기 <small id="mgst">0 / 10 · 20초</small></h3><p>도망가는 귀뚜라미를 톡톡 눌러서 10마리 잡아요!</p><div class="mgarea" id="mgarea"></div>');
m.ts.push(setInterval(()=>{const ar=$('mgarea');if(!ar)return;const c=document.createElement('div');c.className='mgc';c.innerHTML='<img src="img/cricket.webp" alt="귀뚜라미">';c.style.left=RI(4,82)+'%';c.style.top=RI(6,78)+'%';ar.appendChild(c);setTimeout(()=>c.remove(),1400)},550));
m.ts.push(setInterval(()=>{m.left--;crkSt();if(m.left<=0){mgStop();if(m.sc>=10)mgWin(m.sc+'마리나 잡았어요!');else mgLose(m.sc+'마리 잡았어요. 10마리를 잡아야 해요.')}},1000))}
function crkSt(){const e=$('mgst');if(e&&bMG)e.textContent=bMG.sc+' / 10 · '+bMG.left+'초'}
function crkHit(c){if(!bMG||c.dataset.got||bMG.left<=0)return;c.dataset.got=1;c.classList.add('got');bMG.sc++;crkSt();setTimeout(()=>c.remove(),200);if(bMG.sc>=10){mgStop();setTimeout(()=>mgWin('10마리를 다 잡았어요!'),300)}}
function memStart(){const B=S.B,m=bMG;let ks=B.dex.filter(k=>MO[k]).sort(()=>Math.random()-.5).slice(0,8);const pool=MK.filter(k=>!MO[k].fan&&!ks.includes(k)).sort(()=>Math.random()-.5);while(ks.length<8)ks.push(pool.shift());m.cards=[...ks,...ks].sort(()=>Math.random()-.5).map(k=>({k,open:0,done:0}));m.sel=[];m.mv=0;memDraw()}
function memDraw(){const m=bMG;mgBox('<h3>모프 짝 맞추기 <small>'+m.mv+'번 뒤집음</small></h3><p>카드를 두 장씩 뒤집어서 같은 게코를 찾아요.</p><div class="mgmem">'+m.cards.map((c,i)=>'<button class="mcard'+(c.open||c.done?' on':'')+(c.done?' done':'')+'" data-m="card" data-v="'+i+'" aria-label="카드 '+(i+1)+'">'+(c.open||c.done?mimg(c.k)+'<span>'+MO[c.k].n+'</span>':'<b>?</b>')+'</button>').join('')+'</div>')}
function memFlip(i){const m=bMG,c=m.cards[i];if(!c||c.open||c.done||m.sel.length>=2)return;c.open=1;m.sel.push(i);if(m.sel.length===2){m.mv++;const[a,b]=m.sel.map(x=>m.cards[x]);if(a.k===b.k){a.done=b.done=1;a.open=b.open=0;m.sel=[];memDraw();if(m.cards.every(x=>x.done))setTimeout(()=>mgWin('짝을 다 찾았어요!'),400);return}memDraw();m.ts=[setTimeout(()=>{a.open=b.open=0;m.sel=[];memDraw()},900)];return}memDraw()}
const BA={
dexI:v=>dexOpen(v), lsort:v=>{lSort=v}, dna:v=>dnaTest(+v), conGo:v=>conEnter(v), conSee:v=>conShow(v,0), stBuy:v=>stBuy(v), giftI:v=>{if(window.__giftItem)window.__giftItem(v)}, useStash:v=>{const B=S.B,s=B.gstash||{},T=TS(bTk);if(!s[v]||!ITEMS[v])return;T.eq=T.eq||{};if(T.eq[v]){bmsg='이 사육장엔 이미 '+jos(ITEMS[v].n,'이','가')+' 있어요. 다른 사육장에서 설치해요.';return}T.eq[v]=1;s[v]--;if(!s[v])delete s[v];bmsg='선물 받은 '+jos(ITEMS[v].n,'을','를')+' 이 사육장에 설치했어요!'+(ITEMS[v].t==='deco2'?' ✥ 버튼으로 옮길 수 있어요':'');sfx&&sfx('pop')}, bview:()=>{bEdit=0;setTimeout(viewOn,0)}, bedit:()=>{bEdit=bEdit?0:1;if(bEdit){bHunt=null;bSeek=null;openId=0;bmsg='용품 옮기기! 꾹 눌러서 원하는 곳으로 끌어 놓아요.'}else bmsg='새 자리로 꾸몄어요!'}, bedreset:()=>{delete TS(bTk).pos;bmsg='용품을 처음 자리로 돌려놨어요.'}, btemp:()=>{bTab='room';bmsg='온도계가 '+TS(bTk).temp+'℃예요. 할 일에서 − + 로 맞춰 줘요.';setTimeout(()=>{const c=document.querySelector('#breedBody .chores');if(c)c.scrollIntoView({behavior:'smooth',block:'center'})},60)}, buyInc:()=>{const B=S.B,u=B.incUp||0,p=INCP[u];if(u>=3||B.coins<p)return;B.coins-=p;B.incUp=u+1;sfx('coin');bmsg='부화기가 넓어졌어요! 이제 알을 '+incCap()+'개까지 넣을 수 있어요.';toast('부화기 알 '+incCap()+'개')},
tren:()=>{const i=bTk,T=TS(i),def=(()=>{const n=T.name;T.name='';const d=tname(i);T.name=n;return d})();ovMake().classList.remove('big');bMG={type:'ren'};
MG.renOk=()=>{const e=$('renIn'),v=((e&&e.value)||'').trim().slice(0,12);T.name=v;mgClose();toast(v?'사육장 이름: '+v:'원래 이름으로 돌아왔어요')};MG.renDef=()=>{T.name='';mgClose();toast('원래 이름으로 돌아왔어요')};
mgBox('<h3>✏️ 사육장 이름 바꾸기</h3><p>'+(i+1)+'번 사육장의 새 이름을 써요. (12글자까지)</p><input id="renIn" class="renin" maxlength="12" autocomplete="off" placeholder="'+def.replace(/"/g,'')+'" value="'+esc(T.name||'').replace(/"/g,'&quot;')+'"><div class="row"><button class="main" data-m="renOk">저장</button>'+(T.name?'<button data-m="renDef">원래 이름으로</button>':'')+'<button data-m="close">그만두기</button></div>');
setTimeout(()=>{const e=$('renIn');if(e){e.focus();e.onkeydown=ev=>{if(ev.key==='Enter')MG.renOk()}}},80)}, slvC:()=>{ovMake().classList.remove('big');bMG={type:'lv'};mgBox('<h3>단계 고르기</h3><p>지금: '+(LVN[S.lv]||'아직 안 골랐어요')+'</p><div class="mgpick">'+LVO.map(k=>'<button class="'+(S.lv===k?'main':'')+'" data-m="slv" data-v="'+k+'">'+LVN[k]+'</button>').join('')+'</div>')}, gift:v=>{const g=GB(+v);if(!g||g.pet||g.first||['gravid','lay'].includes(gstat(g))||!window.__gift)return;window.__gift(g)},
shopRef:()=>{const B=S.B;if(!B.shopR||B.shopR.day!==ymd())B.shopR={day:ymd(),n:0};if(B.shopR.n>=3)return;B.shopR.n++;B.shop=null;shop();bmsg='입양 센터에 새 게코들이 왔어요!'},
useLamp:v=>{const B=S.B,it=B.items||{},e=B.eggs.find(x=>x.id===+v);if(!e||!(it.lamp>0)||e.readyAt<=now())return;it.lamp--;e.readyAt=now()+Math.round((e.readyAt-now())/2);bmsg='따뜻한 램프를 비췄어요. 알이 더 빨리 깨어나요!'},
useVit:v=>{const B=S.B,it=B.items||{},g=GB(+v);if(!g||!(it.vit>0)||stage(g)==='adult')return;it.vit--;g.adultAt=now()+Math.round((g.adultAt-now())/2);bmsg=esc(g.name)+'가 성장 영양제를 먹었어요. 쑥쑥 자라요!'},
mgo:v=>mgOpen(v),
bfeedG:v=>{const r=feedG(v);if(r==='no')setTimeout(()=>{const nb=document.querySelector('#breedBody .bgk[data-v="'+v+'"]');if(nb)nb.classList.add('nope')},0)},
bhstop:()=>{bHunt=null;bmsg='먹이 주기를 멈췄어요.'},
buyT:()=>{const B=S.B,p=TPRICE[B.tankN-1];if(B.tankN>=TMAX||B.coins<p)return;B.coins-=p;B.tankN++;B.cap=B.tankN*TCAP;bTk=B.tankN-1;bTab='room';openId=0;bmsg='새 사육장이 생겼어요! '+B.tankN+'번 사육장이에요. 게코를 옮기거나 새 수컷을 데려올 수 있어요.';toast('새 사육장을 샀어요!')},
pickM:v=>{const B=S.B,mm=MALES[+v];B.geckos.push(newG({id:B.seq++,name:mm.n,g:mm.g,sex:'m'}));addDex(pheno(fix(mm.g)));B.intro=0;bmsg=mm.n+'가 왔어요! 둘 다 어른이니 짝을 지어 볼까요?'},
care:v=>{const g=GB(+v);g.fedAt=now();bmsg=esc(g.name)+'에게 깨끗한 물과 칼슘 묻힌 귀뚜라미를 줬어요.'},
clean:v=>{const g=GB(+v);g.cleanAt=now();bmsg=esc(g.name)+'의 사육장을 깨끗이 청소했어요. 기분이 좋아졌어요!'},
tab:v=>{bTab=v;openId=0;window.scrollTo({top:0})},
tsel:v=>{bTk=+v;openId=0;bSeek=null},
bfood:v=>{S.B.food=v},
buyI:v=>{const B=S.B,x=ITEMS[v];if(!x||B.coins<x.p)return;const it=B.items||(B.items={});if(x.t==='food'){it[v]=(it[v]||0)+x.q}else if(x.t==='perm'){if(it[v])return;it[v]=1}else{const T=TS(bTk);T.eq=T.eq||{};if(T.eq[v])return;T.eq[v]=1}B.coins-=x.p;bmsg=jos(x.n,'을','를')+' 샀어요! 코인 −'+x.p+(x.t==='deco2'?' · ✥ 버튼으로 옮길 수 있어요':'')},
petT:v=>{const g=GB(+v);if(!g)return;g.pet=g.pet?0:1;sellSure=0;bmsg=g.pet?esc(g.name)+'는 이제 반려 게코예요. 분양 보내지 않고 함께 지내요.':esc(g.name)+'의 반려 표시를 뗐어요.'},
bseekS:()=>{if(!awake())return;const gs=S.B.geckos.filter(g=>(g.tank||0)===bTk);if(!gs.length)return;const g=gs[Math.floor(Math.random()*gs.length)];bSeek={id:g.id,ans:Math.floor(Math.random()*3),miss:0};bmsg=esc(g.name)+'가 숨었어요! 어느 은신처에 있을까요?'},
bseek:v=>{if(!bSeek)return;const g=GB(bSeek.id);if(+v===bSeek.ans){g.tame=Math.min(100,(g.tame||0)+3);bmsg='찾았다! '+esc(g.name)+'가 쏙 나왔어요. 순함 +3';bSeek=null;return}bSeek.miss++;if(bSeek.miss>=2){bmsg=esc(g.name)+'는 다른 은신처에 있었어요! 다음엔 찾아봐요.';bSeek=null}else bmsg='여기엔 없어요~ 한 번 더!'},
bquizO:()=>{bQuiz=1},
bquizA:v=>{const B=S.B,d=rday(),q=QZ[d%QZ.length];if(B.qDay===d)return;B.qDay=d;bQuiz=0;if(+v===q[2]){B.coins+=5;bmsg='정답! 똑똑해요. 코인 +5';sfx('coin');msHit('quiz')}else bmsg='아쉬워요! 정답은 "'+q[1][q[2]]+'"예요.'},
bsnack:v=>{const g=GB(+v),d=today();if(!g||!awake()||g.snDay===d)return;g.snDay=d;g.tame=Math.min(100,(g.tame||0)+2);g.care=Math.min(100,(g.care||0)+2);bmsg=esc(g.name)+'가 밀웜을 냠냠! 세상에서 제일 맛있대요.';sfx('yum');msHit('snack');setTimeout(()=>fxOpen('snack',g),0)},
bphoto:v=>{const g=GB(+v);if(!g)return;const k=pheno(g.g);S.album.push({k,n:g.name,c:MO[k].n+(awake()?' · 밤 산책 중':' · 쿨쿨 낮잠')});bmsg='찰칵! '+esc(g.name)+' 사진을 기록장 앨범에 남겼어요.';msHit('photo');setTimeout(()=>fxOpen('photo',g),0)},
bwater:()=>{const t=TS(bTk);if(t.waterDay===today())return;t.waterDay=today();tcare(1);sfx('water');bmsg='새 물로 바꿨어요.';msHit('water')},
btu:()=>{const t=TS(bTk);if(t.temp<36)t.temp++},btd:()=>{const t=TS(bTk);if(t.temp>22)t.temp--},
bto:()=>{const t=TS(bTk);if(zone(t.temp)!=='ok')return;t.tempDay=today();tcare(1);bmsg='온도를 확인했어요. 딱 좋아요!'},
bpoop:()=>{const t=TS(bTk);if(!t.poop)return;t.poop--;{const P=[[22,30],[48,22],[70,28],[34,19],[58,18]][t.poop]||[40,20];poopFx={x:P[0],y:P[1],t:Date.now(),tk:bTk};setTimeout(()=>{if(poopFx&&Date.now()-poopFx.t>=1300){poopFx=null;if(S.at==='breed'&&!bMG)renderBreed()}},1350)}tcare(1);sfx('whoosh');msHit('poop');bmsg='집게로 똥을 치웠어요.'+(t.poop?' '+t.poop+'개 남았어요.':'');give('poop')},
bfloor:()=>{const t=TS(bTk);t.floorG=gnow();tcare(2);floorFx={tk:bTk,t:Date.now()};sfx('sparkle');setTimeout(()=>{if(S.at==='breed'&&!bMG)renderBreed()},2300);bmsg='헌 바닥재를 걷고 새것을 깔았어요. 뽀송뽀송!';give('clean')},
bcal:()=>{bFeed=1;bmsg='귀뚜라미에 칼슘 가루를 묻혔어요. 이제 사냥 시작!'},
bhunt:()=>{if(!awake())return;const n=S.B.geckos.filter(g=>(g.tank||0)===bTk&&food(g)<90).length;if(!n){bmsg='모두 배불러요. 배부른 게코는 안 먹어요.';return}bFeed=1;bHunt={left:n,tank:bTk,cal:1,dust:Date.now()};sfx('whoosh');setTimeout(()=>{if(bHunt)renderBreed()},1500);bmsg='먹이에 칼슘 가루를 톡톡 묻혔어요. 뼈가 튼튼해져요! 이제 핀셋을 게코에게 끌어다 줘요.'},
bhand:v=>{const g=GB(+v),d=today();if(!g||!awake())return;if(g.hDay!==d){g.hDay=d;g.hN=0}if(g.hN>=2)return;g.hN++;const ta=ieq(g.tank||0,'big')?8:6;g.tame=Math.min(100,(g.tame||0)+ta);g.care=Math.min(100,(g.care||0)+1);bmsg=esc(g.name)+'가 손 위에서 얌전히 있었어요. 순함 +'+ta;give('hands');msHit('hand');setTimeout(()=>handOpen(g,ta),0)},
bweigh:v=>{const g=GB(+v);if(!g)return;g.wG=gnow();g.care=Math.min(100,(g.care||0)+2);bmsg=esc(g.name)+'는 '+weight(g)+'g이에요.';give('health');msHit('weigh');setTimeout(()=>fxOpen('weigh',g),0)},
bspray:v=>{const g=GB(+v);if(!g)return;g.sprays=(g.sprays||0)+1;if(g.sprays>=(ieq(g.tank||0,'moss')?1:3)){g.sprays=0;g.shedG=gnow()+(stage(g)==='adult'?50+Math.random()*20:20+Math.random()*8)*GDAY;g.glow=gnow()+GDAY;g.sheds=(g.sheds||0)+1;g.care=Math.min(100,(g.care||0)+3);bmsg=esc(g.name)+'가 허물을 깨끗하게 벗었어요! 하루 동안 반짝반짝, 분양 가치 +10%';give('shed');setTimeout(()=>fxOpen('shed',g),0)}else{bmsg='칙! 촉촉하게 해 줬어요. ('+g.sprays+'/'+(ieq(g.tank||0,'moss')?1:3)+')';setTimeout(()=>fxOpen('spray',g),0)}},
hname:v=>{const g=GB(+v),n=($('hnm').value||'').trim().slice(0,10);if(g&&n){g.name=n;bmsg='이름을 '+esc(n)+'(으)로 지었어요.'}},
hclose:()=>{hatchShow=null},
tk:v=>{const T=Math.max(1,S.B.tankN||1);bTk=(bTk+(+v)+T)%T;openId=0},
mv:v=>{const[a,t]=v.split(':'),g=GB(+a);if(!g)return;const w=tankOK(g,+t);if(w){bmsg=tname(+t)+'는 '+w+'.';return}g.tank=+t;bTk=+t;bmsg=esc(g.name)+'를 옮겼어요.'},
open:v=>{bTab='room';const og2=GB(+v);if(og2&&og2.tank!=null)bTk=og2.tank;openId=openId===+v?0:+v;setTimeout(()=>{const e=$('detBox');if(e)e.scrollIntoView({behavior:'smooth',block:'start'})},30)},
close:()=>{openId=0},
rename:v=>{const g=GB(+v),n=($('rnm').value||'').trim().slice(0,10);if(!n)return;g.name=n;bmsg='이름을 '+esc(n)+'(으)로 바꿨어요.'},
sell:v=>{const B=S.B,g=GB(+v);if(!g||g.pet||g.first)return;if(sellSure!==g.id){sellSure=g.id;const wn=sellWarn(g);bmsg=(wn.length?'⚠️ '+esc(g.name)+'는 아직 못 모은 <b>'+wn.map(k=>MO[k].n).join(', ')+'</b>를 만드는 데 필요한 유전자를 갖고 있어요. 보내면 다시 구하기 어려울 수 있어요. ':'')+'정말 '+esc(g.name)+'를 분양 보낼까요? 보낸 게코는 돌아오지 않아요. 5초 안에 한 번 더 누르면 보내요.';clearTimeout(BA.sellT);BA.sellT=setTimeout(()=>{if(sellSure===g.id){sellSure=0;bmsg='분양을 그만뒀어요.';if(S.at==='breed'&&!bMG)renderBreed()}},5000);return}sellSure=0;sfx('coin');const pr=value(g);B.geckos=B.geckos.filter(x=>x!==g);B.coins+=pr;if(openId===g.id)openId=0;bmsg=esc(g.name)+'가 좋은 주인을 만나러 갔어요. 코인 +'+pr;give('rehome');toast(g.name+'가 좋은 주인을 만나러 갔어요. 코인 +'+pr)},
buy:()=>{const B=S.B;if(B.coins<50)return;B.coins-=50;B.cap+=2;bmsg='사육장을 늘렸어요! 자리가 2개 생겼어요.'},
adopt:v=>{const B=S.B,o=shop()[+v];if(!o||o.sold||B.coins<o.price||free()<1)return;if(!canHouse(o.sex==='m')){bmsg=o.sex==='m'?'수컷이 혼자 살 사육장이 없어요. 가게에서 새 사육장을 사 주세요.':'빈자리가 있는 사육장이 없어요.';return}B.coins-=o.price;o.sold=1;const n=nextName();B.geckos.push(newG({id:B.seq++,name:n,g:o.g,kn:o.kn,sex:o.sex}));const k=pheno(o.g),r=addDex(k);bmsg=n+'가 새 식구가 됐어요! '+MO[k].n+' '+(o.sex==='f'?'암컷':'수컷')+(r?' · 도감 등록 +'+r+'코인':'')},
pair:()=>{const B=S.B,f=GB(B.selF),m=GB(B.selM);if(!f||!m)return;sfx('heart');f.gravidUntil=now()+MIN;f.mate={id:m.id,name:m.name,k:pheno(m.g),gen:m.gen||1,g:{...m.g},kn:(m.kn||[]).slice()};bmsg='짝짓기 성공! '+esc(f.name)+'가 곧 알을 낳아요.'},
temp:v=>{const B=S.B,f=B.geckos.find(g=>gstat(g)==='lay');if(!f)return;const T=TEMPS[v],mt=f.mate||{g:G0(),kn:[]};
const fv=vis(f.g,f.kn),mv=vis(mt.g,mt.kn);
const FC=fanC(f,GB(mt.id)||{g:mt.g});for(let i=0;i<2;i++){const g=cross(f.g,mt.g);for(const [k,p] of FC){if(Math.random()<p){if(k==='star')g.st=1;else g.fan=k;break}}const r=rk(g),kn=[];
['a','b','p','e'].forEach(k=>{if(g[k]===1&&(fv[k]===2||mv[k]===2))kn.push(k)});
B.eggs.push({id:B.seq++,g,kn,pf:f.id,pm:mt.id,pfN:f.name,pmN:mt.name,pfK:pheno(f.g),pmK:mt.k,gen:Math.max(f.gen||1,mt.gen||1)+1,sex:Math.random()<T.fem?'f':'m',temp:+v,readyAt:now()+RT[r]*T.f*MIN})}
f.gravidUntil=0;f.restUntil=now()+3*MIN;f.proven=1;{const mm=GB(mt.id);if(mm)mm.proven=1}bmsg='알 2개를 '+v+'℃ 인큐베이터에 넣었어요. 희귀한 아기일수록 오래 걸려요.';give('tsd')},
hatch:v=>{const B=S.B,e=B.eggs.find(x=>x.id===+v);if(!e)return;if(free()<1){sfx('no');bmsg='사육장에 빈자리가 없어서 아기가 부화기에서 기다리고 있어요. 분양을 보내거나 가게에서 새 사육장을 사 주세요.';return}const g=fix(e.g),k=pheno(g),r=MO[k].r,n=nextName(),t=now();
const rv=[];['a','b','p','e'].forEach(x=>{if(g[x]!==2)return;[e.pf,e.pm].forEach(pid=>{const p=GB(pid);if(p&&p.g[x]===1&&!(p.kn||[]).includes(x)){(p.kn=p.kn||[]).push(x);rv.push(esc(p.name)+'는 '+HETN[x]+' 헷')}})});
B.eggs=B.eggs.filter(x=>x!==e);const id=B.seq++;B.geckos.push(newG({id,name:n,g,kn:e.kn||[],sex:e.sex,bornAt:t,adultAt:t+RT[r]*2*MIN,pf:e.pf,pm:e.pm,pfN:e.pfN,pmN:e.pmN,pfK:e.pfK,pmK:e.pmK,gen:e.gen||2}));const rwd=addDex(k);
bmsg='<b>'+n+'</b> 탄생! '+MO[k].n+' '+GR[r][0]+' '+(e.sex==='f'?'암컷':'수컷')+' · 주황 '+g.oc+'점'+(rwd?' · 도감에 새 모프 등록! +'+rwd+'코인':'')+((e.kn||[]).length?'<br>'+e.kn.map(x=>HETN[x]).join(', ')+' 유전자를 하나 몰래 갖고 있어요(100% 헷). 겉으론 안 보여도 아기에게 물려줄 수 있어요.':'')+
(rv.length?'<br>깜짝! 알고 보니 '+rv.join(', ')+'이었어요. 겉으로는 안 보이는 유전자를 몰래 갖고 있는 걸 "헷(het)"이라고 해요.':'');
hatchShow={id,rwd,kn:(e.kn||[]).slice(),rv};sfx('hatch');if(rwd)setTimeout(()=>sfx('dex'),1300);sfx('pop');if(rv.length||(e.kn||[]).length)give('het');if(g.s>=1)give('codom');if(g.oc>=45||g.hc>=50)give('line');if(r>=4)give('combo')}};
$('breedBody').addEventListener('click',e=>{const b=e.target.closest('[data-b]');if(!b||b.disabled)return;if(b.dataset.b!=='sell')sellSure=0;BA[b.dataset.b](b.dataset.v);save();renderBreed()});
$('breedBody').addEventListener('change',e=>{const s=e.target.closest('[data-bs]');if(!s)return;S.B[s.dataset.bs==='F'?'selF':'selM']=+s.value;save();renderBreed()});
setInterval(()=>{if(S.at!=='breed'||inBook||!S.B||bHunt||hatchShow||bSeek||bMG||lockNow())return;if(document.activeElement&&(document.activeElement.id==='rnm'||String(document.activeElement.id).indexOf('cSel_')===0))return;if(sig()!==lastSig)renderBreed();else cdFill()},1000);
