/* sound & missions */
let AC=null;const SFXK='geckohouse.sfx';let sfxOn=(()=>{try{return localStorage.getItem(SFXK)!=='0'}catch(e){return true}})();
function sfx(n){if(!sfxOn)return;try{AC=AC||new(window.AudioContext||window.webkitAudioContext)();if(AC.state==='suspended')AC.resume();const t=AC.currentTime;
if(!AC.__m){const m=AC.createGain();m.gain.value=.8;const dl=AC.createDelay(),fb=AC.createGain(),wet=AC.createGain();dl.delayTime.value=.17;fb.gain.value=.25;wet.gain.value=.22;m.connect(AC.destination);m.connect(dl);dl.connect(fb);fb.connect(dl);dl.connect(wet);wet.connect(AC.destination);AC.__m=m}
const M=AC.__m,tone=(f,d,st,type,vol,f2)=>{const o=AC.createOscillator(),g=AC.createGain();o.type=type||'sine';o.frequency.setValueAtTime(f,t+st);if(f2)o.frequency.exponentialRampToValueAtTime(f2,t+st+d*.8);g.gain.setValueAtTime(.0001,t+st);g.gain.exponentialRampToValueAtTime(vol||.2,t+st+.015);g.gain.exponentialRampToValueAtTime(.0001,t+st+d);o.connect(g);g.connect(M);o.start(t+st);o.stop(t+st+d+.05);return o},
bell=(f,st,vol,d)=>{tone(f,d||.6,st,'sine',vol||.14);tone(f*2,(d||.6)*.6,st,'sine',(vol||.14)*.35);tone(f*3.01,(d||.6)*.3,st,'sine',(vol||.14)*.12)},
noise=(d,st,vol,lo,hi)=>{const b=AC.createBuffer(1,Math.ceil(AC.sampleRate*d),AC.sampleRate),x=b.getChannelData(0);for(let i=0;i<x.length;i++)x[i]=Math.random()*2-1;const sr=AC.createBufferSource(),fl=AC.createBiquadFilter(),g=AC.createGain();sr.buffer=b;fl.type='bandpass';fl.frequency.setValueAtTime(lo,t+st);fl.frequency.exponentialRampToValueAtTime(hi,t+st+d);fl.Q.value=1.2;g.gain.setValueAtTime(vol,t+st);g.gain.exponentialRampToValueAtTime(.0001,t+st+d);sr.connect(fl);fl.connect(g);g.connect(M);sr.start(t+st);sr.stop(t+st+d+.02)};
({yum:()=>{tone(620,.09,0,'triangle',.16,700);tone(820,.12,.1,'triangle',.16,900)},
coin:()=>{bell(1319,0,.12,.25);bell(1760,.07,.12,.45)},
pop:()=>{tone(320,.22,0,'sine',.28,900)},
fan:()=>{[523,659,784,1047].forEach((f,i)=>bell(f,i*.11,.13,.7))},
whoosh:()=>{noise(.32,0,.35,500,2600)},
no:()=>{tone(330,.14,0,'triangle',.12,300);tone(262,.22,.15,'triangle',.12,240)},
water:()=>{[0,.09,.2].forEach((s,i)=>tone(500+i*140,.12,s,'sine',.18,1100+i*200))},
heart:()=>{bell(784,0,.12,.5);bell(988,.14,.12,.5);bell(1175,.28,.14,.9)},
crack:()=>{noise(.06,0,.5,1500,2500);noise(.05,.12,.4,1700,2800);noise(.08,.26,.55,1200,2400)},
hatch:()=>{noise(.06,0,.5,1500,2500);noise(.07,.14,.5,1600,2700);[659,784,988,1319].forEach((f,i)=>bell(f,.32+i*.09,.12,.8))},
dex:()=>{[784,988,1175,1568].forEach((f,i)=>bell(f,i*.1,.12,.6));bell(2093,.45,.1,1.2)},
sparkle:()=>{[1568,2093,1760,2349,2637].forEach((f,i)=>bell(f,i*.07,.07,.5))}})[n]()}catch(e){}}
function sfxBtnSet(){const b=$('sfxBtn');if(b){b.innerHTML=ic(sfxOn?'snd':'mute');b.setAttribute('aria-label',sfxOn?'소리 끄기':'소리 켜기')}}
const MSN={feed:['핀셋으로 먹이 주기',2],poop:['똥 치우기',1],water:['물 갈아 주기',1],hand:['손 산책하기',1],weigh:['몸무게 재기',1],photo:['사진 찍기',1],snack:['밀웜 간식 주기',1],game:['공부 퀴즈 성공하기',1],crk:['귀뚜라미 잡기 성공하기',1],mem:['짝 맞추기 성공하기',1],quiz:['오늘의 퀴즈 맞히기',1]};
function msToday(){const B=S.B;if(!B)return null;const d=rday();if(!B.ms||B.ms.day!==d){const pool=Object.keys(MSN),pick=[];let x=(d*7919+(B.seq||1)*31)%233280;while(pick.length<3){x=(x*9301+49297)%233280;pick.push(pool.splice(x%pool.length,1)[0])}B.ms={day:d,list:pick.map(k=>({k,n:MSN[k][1],h:0})),bonus:0}}return B.ms}
function msHit(k){const m=msToday();if(!m)return;const it=m.list.find(x=>x.k===k);if(!it||it.h>=it.n)return;it.h++;if(it.h>=it.n){S.B.coins+=5;toast('미션 완료! '+MSN[k][0]+' · 코인 +5');sfx('coin')}
if(!m.bonus&&m.list.every(x=>x.h>=x.n)){m.bonus=1;S.B.coins+=10;S.B.stamps=(S.B.stamps||0)+1;setTimeout(()=>{toast('오늘의 미션을 모두 끝냈어요! 보너스 +10코인 · 도장 '+S.B.stamps+'개');sfx('fan')},1600)}}
const msnBox=()=>{const m=msToday();if(!m)return'';const all=m.list.every(x=>x.h>=x.n);return'<div class="box msn"><h3>오늘의 미션 <small>도장 '+(S.B.stamps||0)+'개</small></h3>'+m.list.map(x=>'<div class="msr'+(x.h>=x.n?' ok':'')+'"><span class="msc">'+(x.h>=x.n?'✔':'')+'</span><span>'+MSN[x.k][0]+'</span><b>'+Math.min(x.h,x.n)+' / '+x.n+'</b></div>').join('')+'<p class="note">'+(all?'오늘 미션 끝! 내일 또 새 미션이 나와요.':'하나 끝낼 때마다 코인 +5, 모두 끝내면 보너스 +10과 도장 1개')+'</p></div>'};
