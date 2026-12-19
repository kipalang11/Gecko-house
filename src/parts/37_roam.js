/* 게코 움직임: 밤에는 사육장 여기저기 걷고, 귀여운 동작·용품 쓰기·친구 만나기. 낮에는 가끔 뒤척여요. */
const RM={},RMB={};let rmSeq=0;
const rmNow=()=>performance.now(),rmR=(a,b)=>a+Math.random()*(b-a),rmPick=a=>a[Math.floor(Math.random()*a.length)];
const rmRed=()=>{try{return matchMedia('(prefers-reduced-motion: reduce)').matches}catch(e){return false}};
function rmKey(id){return bTk+':'+GTAG+':'+id}
function rmCur(st,t){if(t>=st.t1||st.t1<=st.t0)return[st.tx,st.ty];const p=(t-st.t0)/(st.t1-st.t0);return[st.fx+(st.tx-st.fx)*p,st.fy+(st.ty-st.fy)*p]}
function rmBand(w,id){const G=GEOS[GTAG],sm=GTAG==='s',b={x0:(sm?11.5:4.5),x1:(sm?89:96)-w,y0:G.rows[0]-2,y1:G.rows[2]+(sm?3:4)};const sd=id!=null?gside(GB(+id)):-1;if(sd===0)b.x1=Math.min(b.x1,49-w);if(sd===1)b.x0=Math.max(b.x0,51);if(b.x1<b.x0)b.x1=b.x0;return b}
const rmSd=id=>gside(GB(+id));
function rmZ(y){return Math.max(6,Math.min(9,6+Math.round((34-y)/6)))}
/* called while drawing a gecko at night: where is it now, which way does it face */
function rmGet(id,x,y,w,goR){const k=rmKey(id),t=rmNow();let st=RM[k];if(!st){st=RM[k]={id,fx:x,fy:y,tx:x,ty:y,t0:t,t1:t,f:goR?1:-1,w,act:'idle',until:t+rmR(300,2500),seq:++rmSeq}}st.w=w;const [cx,cy]=rmCur(st,t);return{x:cx,y:cy,f:st.f,act:st.act}}
function rmDayF(id){const st=RM['d'+rmKey(id)];return st?st.f:1}
function rmEls(){return[...document.querySelectorAll('.bsc .bgk')]}
function rmApply(el,st){const t=rmNow(),left=Math.max(0,st.t1-t);el.style.transition='left '+(left/1000).toFixed(2)+'s linear,bottom '+(left/1000).toFixed(2)+'s linear,transform .3s';el.style.left=st.tx.toFixed(2)+'%';el.style.bottom=st.ty.toFixed(2)+'%';el.style.zIndex=rmZ(st.ty);el.classList.toggle('fl',st.f<0);el.classList.toggle('wk',left>40);el.classList.toggle('hid',st.act==='hid');el._rm=st.seq}
function rmGo(st,x,y,sp,t){const b=rmBand(st.w,st.id);x=Math.max(b.x0,Math.min(b.x1,x));const [cx,cy]=rmCur(st,t);const d=Math.hypot(x-cx,(y-cy)*1.4),dur=Math.max(700,d/(sp||4.5)*1000);st.fx=cx;st.fy=cy;st.tx=x;st.ty=y;st.t0=t;st.t1=t+dur;if(Math.abs(x-cx)>0.8)st.f=x>cx?1:-1;st.seq=++rmSeq;return dur}
function rmFreeze(st,t){const [cx,cy]=rmCur(st,t);st.fx=st.tx=cx;st.fy=st.ty=cy;st.t0=st.t1=t;st.seq=++rmSeq}
function rmFx(el,txt,cls){if(!el)return;const s=document.createElement('span');s.className='rmfx'+(cls?' '+cls:'');s.textContent=txt;s.setAttribute('aria-hidden','true');el.appendChild(s);setTimeout(()=>s.remove(),2200)}
function rmCls(el,c,ms){if(!el)return;el.classList.add(c);setTimeout(()=>{const e=document.querySelector('.bsc .bgk[data-v="'+el.dataset.v+'"]');if(e)e.classList.remove(c);if(e!==el)el.classList.remove(c)},ms)}
const RMI={hide:'hide',castle:'hide',mush:'hide',bowl:'drink',stone:'bask',wood:'bask'};
function rmItems(){const out=[];Object.keys(RMI).forEach(k=>{if(!ieq(bTk,k))return;const im=document.querySelector('.bsc .tkin img.obj[src*="item_'+k+'."]')||document.querySelector('.bsc img.obj[src*="item_'+k+'."]');if(im)out.push([k,im])});return out}
function rmSpot(el,im,kind,w){const p=el.offsetParent;if(!p)return null;const pr=p.getBoundingClientRect(),ir=im.getBoundingClientRect();if(!pr.width||!ir.width)return null;
const cx=(ir.left+ir.width/2-pr.left)/pr.width*100,bot=(pr.bottom-ir.bottom)/pr.height*100,b=rmBand(w,el.dataset.v),sd=rmSd(el.dataset.v);if(sd===0&&cx>50||sd===1&&cx<50)return null;
if(kind==='bask')return{x:cx-w/2,y:Math.min(b.y1+10,bot+ir.height/pr.height*100*.38)};
if(kind==='drink'){const right=Math.random()<.5;return{x:right?cx+ir.width/pr.width*100*.42-w*.15:cx-ir.width/pr.width*100*.42-w*.85,y:Math.max(b.y0,bot-1),f:right?-1:1}}
return{x:cx-w/2,y:Math.max(b.y0,bot+.5)}}
function rmNext(el,st,t,all){const R=Math.random(),items=rmItems(),free=all.filter(o=>o.st!==st&&o.st.act!=='hid'&&o.st.act!=='use'&&o.st.act!=='meet'&&!o.st.lock&&rmSd(o.st.id)===rmSd(st.id));
const kid=stage(GB(st.id)||{})==='baby',sp=kid?3.6:4.6;st.lock=0;
if(R<.38){const b=rmBand(st.w,st.id),oth=all.filter(o=>o.st!==st).map(o=>[o.st.tx,o.st.ty]);let best=null,bs=-1;for(let i=0;i<5;i++){const c=[rmR(b.x0,b.x1),rmR(b.y0,b.y1)],d=oth.length?Math.min(...oth.map(([x,y])=>Math.hypot(x-c[0],(y-c[1])*2.2))):1;if(d>bs){bs=d;best=c}}const dur=rmGo(st,best[0],best[1],sp,t);st.act='walk';st.until=st.t1+rmR(200,900);return}
if(R<.54){st.act='idle';st.until=t+rmR(1200,3200);return}
if(R<.74){const tk=rmPick(['lick','tail','look','yawn','stretch','hop']);st.act='trick';st.until=t+2000;
if(tk==='look'){[0,550,1100].forEach((d,i)=>setTimeout(()=>{st.f=-st.f;st.seq=++rmSeq},d+200));rmFx(el,'두리번')}
else{rmCls(el,'tk-'+tk,1900);if(tk==='yawn')rmFx(el,'하암~');if(tk==='lick')rmFx(el,'날름');if(tk==='hop')rmFx(el,'깡총!')}return}
if(R<.88&&items.length){const [k,im]=rmPick(items),kind=RMI[k];if(!RMB[bTk+k]||RMB[bTk+k]<t){const s=rmSpot(el,im,kind,st.w);if(s){const dur=rmGo(st,s.x,s.y,sp,t);RMB[bTk+k]=t+dur+7000;st.act='use';st.use={kind,k,at:st.t1,f:s.f};st.until=st.t1+(kind==='hide'?rmR(3500,6000):kind==='bask'?4200:2600);return}}}
if(free.length){const o=rmPick(free),ob=o.st;const [ax]=rmCur(st,t),[bx,by]=rmCur(ob,t);const [,ay]=rmCur(st,t);const b=rmBand(st.w,st.id),mx=Math.max(b.x0+st.w*.5,Math.min(b.x1+st.w*.5-ob.w*.5,(ax+bx)/2)),my=Math.max(b.y0,Math.min(b.y1,(ay+by)/2));const aL=ax<=bx;
const d1=rmGo(st,aL?mx-st.w*.92:mx-ob.w*.08,my,sp,t),d2=rmGo(ob,aL?mx-ob.w*.08:mx-st.w*.92,my,sp,t),T=Math.max(d1,d2);st.t1=ob.t1=t+T;st.f=aL?1:-1;ob.f=aL?-1:1;
st.act=ob.act='meet';st.meet=ob.meet={at:t+T};st.until=ob.until=t+T+2600;ob.lock=1;return}
st.act='idle';st.until=t+rmR(800,2000)}
function rmTick(){if(S.at!=='breed'||!S.B||inBook||rmRed())return;const t=rmNow(),els=rmEls();if(!els.length)return;
const night=els.some(e=>e.classList.contains('rm'));
if(!night){/* 낮: 가끔 뒤척이기·꼬리 움찔 */if(Math.random()<.025){const el=rmPick(els),k='d'+rmKey(el.dataset.v),st=RM[k]||(RM[k]={f:1});if(Math.random()<.45){st.f=-st.f;el.classList.toggle('fl',st.f<0);rmCls(el,'toss',900)}else rmCls(el,'twitch',1200)}return}
const all=els.filter(e=>e.classList.contains('rm')).map(el=>({el,st:RM[rmKey(el.dataset.v)]})).filter(o=>o.st);
if(bHunt&&!bEdit&&bHunt.tank===bTk){const lk=bTk+':'+all.length;if(bHunt.ln!==lk){bHunt.ln=lk;feedLine(all,t)}all.forEach(o=>{if(o.el._rm!==o.st.seq)rmApply(o.el,o.st);o.st.until=t+800});return}if(bHunt||bEdit){all.forEach(o=>{if(o.st.t1>t||o.st.act==='hid'){rmFreeze(o.st,t);o.st.act='idle';o.el.classList.remove('hid');rmApply(o.el,o.st)}o.st.until=t+800});return}
all.forEach(({el,st})=>{if(el._rm!==st.seq)rmApply(el,st);
if(st.act==='use'&&st.use&&t>=st.use.at&&!st.use.done){st.use.done=1;const u=st.use;if(u.f)st.f=u.f,st.seq=++rmSeq;if(u.kind==='hide'){st.act='hid';el.classList.add('hid');rmFx(el,'쏙!')}else if(u.kind==='drink'){rmCls(el,'drink',2400);rmFx(el,'할짝할짝','w')}else{rmCls(el,'bask',4000);rmFx(el,'따뜻해~','h')}}
if(st.act==='meet'&&st.meet&&t>=st.meet.at&&!st.meet.done){st.meet.done=1;rmCls(el,'meet',2400);rmFx(el,'♥','pk')}
if(t>=st.until&&!st.lock){if(st.act==='hid'){el.classList.remove('hid');rmFx(el,'짠!');st.act='idle';st.until=t+1400;return}rmNext(el,st,t,all)}});
all.forEach(({el,st})=>{if(el._rm!==st.seq)rmApply(el,st);if(st.lock&&t>=st.until)st.lock=0})}
setInterval(rmTick,220);
/* 먹이 시간: 게코들이 간격을 두고 바닥에 줄 서기 */
function feedLine(all,t){const G=GEOS[GTAG],sm=GTAG==='s',L0=sm?11.5:4.5,R0=sm?89:96;if(!all.length)return;const grp=all.some(o=>rmSd(o.st.id)>=0)?[[all.filter(o=>rmSd(o.st.id)!==1),L0,49],[all.filter(o=>rmSd(o.st.id)===1),51,R0]]:[[all,L0,R0]];grp.forEach(([A,L,R])=>{const n=A.length;if(!n)return;const M=(L+R)/2;const cur=A.map(o=>({o,x:rmCur(o.st,t)[0]})).sort((a,b)=>a.x-b.x);const aw=A.reduce((m,o)=>m+(o.st.w||25),0)/n,c0=L+aw/2,c1=R-aw/2;cur.forEach(({o},i)=>{const st=o.st,cx=n<2?M:c0+(c1-c0)*i/(n-1),y=n<=2&&R-L>60?G.rows[0]:(i%2?G.rows[2]:G.rows[0]);st.act='idle';st.lock=0;st.use=null;st.meet=null;o.el.classList.remove('hid');rmGo(st,cx-st.w/2,y,9,t);st.f=cx<M?1:-1;st.seq=++rmSeq;rmApply(o.el,st)})})}
