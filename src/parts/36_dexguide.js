/* 12.20: 도감 '지금 도전!' — 아직 못 만난 모프를 지금 가진 게코로 만들 수 있는지 알려 줘요.
   now: 어른 암수 한 쌍으로 바로 나올 수 있음(배지)  grow: 아기·청소년이 자라면 바로 가능
   two: 먼저 한 번 짝지어 중간 아기를 만들고, 그 아기가 자라서 짝지으면 가능 (다음 한 단계만 보여 줌)
   확인된 유전자만 써요(숨은 유전자는 모름). 확률이 DGMIN(5%, 20마리 중 1마리)보다 낮으면 안내하지 않아요. */
const DGMIN=.05,DGQ=.1;let dgMemo={k:'',v:{}};
const dgAll=HETL;
/* 유전자마다 '아기에게 물려줄 확률'로 바꿔서 계산해요. 확인된 헷 .5, '헷일 수도'(g.mh) q면 q/2 */
const dgGam=g=>{const v=vis(g.g,g.kn),m=g.mh||{},o={oc:v.oc,hc:v.hc};LOCI.forEach(l=>{o[l]=v[l]===2?1:v[l]===1?.5:(HETL.includes(l)&&m[l]?m[l]*.5:0)});return o};
const dgKey=g=>LOCI.map(l=>Math.round(g[l]*1e4)).join(',')+'.'+g.oc+'.'+g.hc;
function dgPred(F,M){const D={};LOCI.forEach(l=>{const a=F[l],b=M[l];D[l]=[[0,(1-a)*(1-b)],[1,a*(1-b)+b*(1-a)],[2,a*b]]});D.oc=qD(F.oc,M.oc,45,80,[60,90]);D.hc=qD(F.hc,M.hc,50,85,[70,90]);
let st=[[{},1]];for(const k of [...LOCI,'oc','hc']){const n=[];for(const [g,p] of st)D[k].forEach(([v,q])=>{if(q>1e-6)n.push([{...g,[k]:v},p*q])});st=n}
const o={};for(const [g,p] of st){const k=pheno(g);o[k]=(o[k]||0)+p}return o}
/* 12.28: 알을 품었거나(곧 낳음) 낳고 쉬는 엄마는 '바쁨' — 지금 짝지을 수 있는 다른 짝을 먼저 골라요 */
const dgBusy=g=>g.sex==='f'&&['gravid','lay','rest'].includes(gstat(g));
function dexGuide(){const B=S.B;if(!B||!B.geckos)return{};
const key=B.dex.join()+'|'+B.geckos.map(g=>g.id+g.sex+(stage(g)==='adult'?'A':'k')+(dgBusy(g)?'B':'')+dgKey(dgGam(g))).join(';');if(dgMemo.k===key)return dgMemo.v;
/* 12.28: 이미 만난 모프도 '또 만들기'로 바로·키우기 안내(한 걸음씩은 못 만난 모프만) */
const real=MK.filter(k=>!MO[k].fan),miss=real.filter(k=>!B.dex.includes(k)),out={};dgMemo={k:key,v:out};
const T=()=>(window.performance||Date).now(),t0=T(),late=()=>T()-t0>150,PM={};
const pm=(a,b)=>{const k=dgKey(a)+'x'+dgKey(b);return PM[k]||(PM[k]=dgPred(a,b))};
const G=B.geckos.map(g=>({g,v:vis(g.g,g.kn),w:dgGam(g),ad:stage(g)==='adult',bz:dgBusy(g)})),Fs=G.filter(x=>x.g.sex==='f'),Ms=G.filter(x=>x.g.sex==='m');
/* 1) 바로: 어른끼리(now) → 없으면 아직 어린 게코가 자라면(grow) */
for(const f of Fs)for(const m of Ms){const mp=pm(f.w,m.w),t=f.ad&&m.ad?'now':'grow',rk=t==='now'?(f.bz?2:3):1;for(const k of real){const p=mp[k]||0;if(p<DGMIN)continue;const o=out[k];
if(!o||rk>o.rk||(rk===o.rk&&p>o.p))out[k]={t,f:f.g.id,m:m.g.id,p,rk,bz:t==='now'&&f.bz}}}
/* 2) 한 걸음 더: 어른 한 쌍의 아기(중간 아기)를 키워서 다른 게코나 형제와 짝지으면. 오래 걸리면(0.15초) 거기서 멈춰요 */
const left=miss.filter(k=>!out[k]);if(!left.length)return out;
const PK={};G.forEach(P=>{const k=dgKey(P.w)+P.g.sex;if(!PK[k])PK[k]=P});const Ps=Object.values(PK);
for(const f of Fs){if(!f.ad)continue;for(const m of Ms){if(!m.ad||late())continue;
const oc=f.v.oc+m.v.oc?Math.round((f.v.oc+m.v.oc)/2):0,hc=f.v.hc+m.v.hc?Math.round((f.v.hc+m.v.hc)/2):0;let st=[[{},1]];
for(const l of LOCI){const d=locD(f.v[l],m.v[l]),n=[];for(const [g,p] of st)d.forEach((q,v)=>{if(q>1e-9)n.push([{...g,[l]:v},p*q])});st=n}
const C={};for(const [g0,p] of st){const g=Object.assign(g0,{oc,hc}),kn=dgAll.filter(l=>g[l]===1&&(f.v[l]===2||m.v[l]===2)),kv={...g};dgAll.forEach(l=>{if(kv[l]===1&&!kn.includes(l))kv[l]=0});
const ck=pheno(kv)+'|'+kn.join('');(C[ck]=C[ck]||{k:pheno(kv),kn,may:[],q:0,w:{oc,hc}});const c=C[ck];c.q+=p;LOCI.forEach(l=>c.w[l]=(c.w[l]||0)+p*g[l]/2);dgAll.forEach(l=>{if(g[l]===1&&!kn.includes(l)&&!c.may.includes(l))c.may.push(l)})}
for(const c of Object.values(C)){if(c.q<DGQ||late())continue;LOCI.forEach(l=>c.w[l]/=c.q);
const tryP=(id,pk,sib)=>{for(const k of left){const p2=pk[k]||0;if(p2<DGMIN)continue;const s=c.q*(sib?c.q:1)*p2*(f.bz?.5:1),o=out[k];if(!o||s>o.s)out[k]={t:'two',f:f.g.id,m:m.g.id,c:{k:c.k,kn:c.kn,may:c.may},q:c.q,p2,with:id,sib,s}}};
for(const P of Ps)tryP(P.g.id,pm(c.w,P.w),0);tryP(0,pm(c.w,c.w),1)}}}
return out}
const dgBzN=o=>{const f=o&&GB(o.f);if(!f||!dgBusy(f))return'';const st=gstat(f);return'<small class="dgbz">'+esc(f.name)+dgPP(f.name,'은','는')+' '+(st==='rest'?'알을 낳고 쉬는 중이에요':'지금 알을 품고 있어요')+'. 지금 짝지을 수 있는 다른 짝이 없어서 기다렸다가 도전해요.</small>'};
const dgPP=(w,a,b)=>jos(w,a,b).slice(w.length);
const dgPct=p=>p<.01?'1% 미만':Math.round(p*100)+'%'+(p<.45?' <span class="nw">('+Math.max(2,Math.round(1/p))+'마리 중 1마리쯤)</span>':'');
const dgNm=id=>{const g=GB(id);return g?'<b>'+esc(g.name)+'</b>('+MO[pheno(g.g)].n+')':'?'};
const dgCls=c=>{const x=c.kn.map(l=>HETN[l]+' 헷').concat(c.may.map(l=>HETN[l]+' 헷일 수도'));return MO[c.k].n+(x.length?' ('+x.join(', ')+')':'')};
/* 12.28: 다음 도전 하나 고르기 — 못 만난 모프 중 바로 되는 것(확률 높은 순) → 키우면 되는 것 → 한 걸음씩 */
function dgNext(){const D=dexGuide(),B=S.B,u=MK.filter(k=>D[k]&&!B.dex.includes(k)),by=t=>u.filter(k=>D[k].t===t);
const a=by('now').sort((x,y)=>D[y].p-D[x].p||MO[x].r-MO[y].r);if(a.length)return a[0];const b=by('grow').sort((x,y)=>D[y].p-D[x].p);if(b.length)return b[0];const c=by('two').sort((x,y)=>D[y].s-D[x].s);return c[0]||null}
function dgNextHTML(){const k=dgNext();if(!k)return'';const o=dexGuide()[k],mo=MO[k];
const line=o.t==='now'?'엄마 '+dgNm(o.f)+' × 아빠 '+dgNm(o.m)+' · 나올 확률 <b>'+dgPct(o.p)+'</b>':o.t==='grow'?'먼저 '+[GB(o.f),GB(o.m)].filter(g=>g&&stage(g)!=='adult').map(g=>'<b>'+esc(g.name)+'</b>').join(', ')+dgPP([GB(o.f),GB(o.m)].filter(g=>g&&stage(g)!=='adult').map(g=>g.name).pop()||'','을','를')+' 어른으로 키워요. 그다음 엄마 '+dgNm(o.f)+' × 아빠 '+dgNm(o.m)+'로 짝지어요':'먼저 엄마 '+dgNm(o.f)+' × 아빠 '+dgNm(o.m)+'로 <b>'+dgCls(o.c)+'</b> 아기를 만들어요';
return'<div class="dgnx"><button class="dgnp" data-b="dexI" data-v="'+k+'" aria-label="다음 도전 모프 보기">'+mimg(k)+badge(mo.r)+'</button><div><h4>'+(o.t==='now'?'🎯 다음 도전':'🌱 다음 도전 준비')+'</h4><p>'+line+'</p>'+(o.t==='grow'?'':dgBzN(o))+(o.t==='grow'?'':'<button class="main" data-b="dgGo" data-v="'+o.f+'|'+o.m+'">짝짓기 하러 가기</button>')+'</div></div>'}
function dexGuideHTML(k,known){const o=dexGuide()[k];if(known){if(!o||o.t==='two')return'';const go='<button class="main" data-m="dexGo" data-v="'+o.f+'|'+o.m+'">이 짝으로 짝짓기 하러 가기</button>';
if(o.t==='now')return'<div class="dgd again"><h4>🔁 또 만들기</h4><p>엄마 '+dgNm(o.f)+' × 아빠 '+dgNm(o.m)+'</p><p>'+MO[k].n+dgPP(MO[k].n,'이','가')+' 또 나올 확률 <b>'+dgPct(o.p)+'</b></p>'+dgBzN(o)+go+'</div>';
const kid=[GB(o.f),GB(o.m)].filter(g=>g&&stage(g)!=='adult');return'<div class="dgd again"><h4>🔁 또 만들기</h4><p>'+kid.map(g=>'<b>'+esc(g.name)+'</b>').join(', ')+dgPP(kid.length?kid[kid.length-1].name:'','이','가')+' 어른이 되면 엄마 '+dgNm(o.f)+' × 아빠 '+dgNm(o.m)+'로 짝지어요. 나올 확률 <b>'+dgPct(o.p)+'</b></p></div>'}
if(!o)return'<p class="dgno">지금 우리 집 게코로는 아직 길이 멀어요. 아래 만드는 방법을 보고, 입양 센터에서 필요한 게코를 찾아봐요.</p>';
const go=lb=>'<button class="main" data-m="dexGo" data-v="'+o.f+'|'+o.m+'">'+lb+'</button>';
if(o.t==='now')return'<div class="dgd"><h4>🎯 지금 도전!</h4><p>엄마 '+dgNm(o.f)+' × 아빠 '+dgNm(o.m)+'</p><p>이 모프가 나올 확률 <b>'+dgPct(o.p)+'</b></p>'+dgBzN(o)+go('이 짝으로 짝짓기 하러 가기')+'</div>';
if(o.t==='grow'){const f=GB(o.f),m=GB(o.m),kid=[f,m].filter(g=>g&&stage(g)!=='adult');return'<div class="dgd soon"><h4>🌱 먼저 아기를 키워요</h4><p>'+kid.map((g,i)=>'<b>'+esc(g.name)+'</b>'+(i<kid.length-1?dgPP(g.name,'과','와')+' ':dgPP(g.name,'이','가'))).join('')+' 어른이 되면 엄마 '+dgNm(o.f)+' × 아빠 '+dgNm(o.m)+'로 짝지어요.</p><p>이 모프가 나올 확률 <b>'+dgPct(o.p)+'</b></p></div>'}
const P=GB(o.with),sx=o.sib?'':P&&P.sex==='m'?'f':'m';
return'<div class="dgd soon"><h4>🌱 한 걸음씩 가요</h4><p><b>먼저</b> 엄마 '+dgNm(o.f)+' × 아빠 '+dgNm(o.m)+'로 <b>'+dgCls(o.c)+'</b> 아기를 만들어요. 이런 아기가 나올 확률 <b>'+dgPct(o.q)+'</b></p>'+
'<p>그 아기가 어른이 되면 '+(o.sib?'같은 엄마 아빠에게서 나온 <b>'+MO[o.c.k].n+'</b> 아기 암컷·수컷끼리':'<b>'+esc(P?P.name:'')+'</b>'+dgPP(P?P.name:'','과','와'))+' 짝지어요. 그때 도감이 다시 알려 줄게요.</p>'+
'<small>'+(o.sib?'암컷과 수컷이 다 있어야 해요. 부화기를 29℃로 하면 반반 나와요.':sx==='f'?esc(P.name)+dgPP(P.name,'이','가')+' 수컷이라 아기는 암컷이어야 해요. 부화기를 27℃로 하면 암컷이 많이 나와요.':esc(P?P.name:'')+dgPP(P?P.name:'','이','가')+' 암컷이라 아기는 수컷이어야 해요. 부화기를 31℃로 하면 수컷이 많이 나와요.')+'</small>'+dgBzN(o)+go('첫 짝짓기 하러 가기')+'</div>'}
