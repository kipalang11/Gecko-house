/* 12.31: 유전자 카드 (진국님). 보관소 대신. 카드 = "이 친구를 다시 데려오는 권리".
   칸은 도감 칸(pheno)마다 암컷 1장·수컷 1장. 검사한 게코만 카드로 남김(무료). 카드는 계속 쓸 수 있음.
   갱신: 발색·점 둘 다 같거나 높고 카드의 헷을 모두 가지면 묻지 않고 바꿈, 섞이면 나란히 보고 고르기, 더 나쁘면 "카드가 더 좋아요".
   데려오기: 같은 유전자의 어른 게코, 값은 그 게코 분양가(코인 불리기 막기). 데려온 게코는 보통 게코.
   예전 보관소 게코는 저절로 카드로 바뀜(검사 안 한 게코도, 첫 데려오기는 무료). 검사 안 한 카드는 숨은 헷이 있을 수 있어 자동으로 바꾸지 않고 늘 물어봄 */
let lPick=0,lPk=new Set(),lpKeep=1,lpSure=0,lpT=null,gcOpenR={};
const gcHet=c=>HETL.filter(l=>(c.kn||[]).includes(l)&&(c.g[l]===1||h2(c.g,l)));
const gcSx=s=>s==='f'?'f':'m',gcAll=()=>S.B.gcard||(S.B.gcard={}),gcPend=()=>S.B.gcPend||(S.B.gcPend=[]);
const gcN=()=>{let n=0;Object.values(S.B.gcard||{}).forEach(o=>{if(o.f)n++;if(o.m)n++});return n};
function gcOf(g,dna){return{k:pheno(g.g),sex:gcSx(g.sex),name:g.name,g:JSON.parse(JSON.stringify(g.g)),kn:(g.kn||[]).slice(),dna:dna==null?(g.dna?1:0):dna,gen:g.gen||1,w:g.w||55,at:Date.now()}}
const gcSlot=c=>(gcAll()[c.k]||{})[c.sex]||null;
/* 새 카드 n을 지금 카드 c와 비교: new(칸 비었음)·same·better·worse·mixed */
function gcCmp(n,c){if(!c)return'new';const A=gcHet(n),C=gcHet(c),ge=n.g.oc>=c.g.oc&&n.g.hc>=c.g.hc&&C.every(l=>A.includes(l)),le=n.g.oc<=c.g.oc&&n.g.hc<=c.g.hc&&A.every(l=>C.includes(l));
const r=ge&&le?'same':ge?'better':le?'worse':'mixed';return(r!=='same'&&(!n.dna||!c.dna))?'mixed':r}
const gcStat=g=>{const n=gcOf(g);return gcCmp(n,gcSlot(n))};
function gcPut(c){const A=gcAll();(A[c.k]=A[c.k]||{})[c.sex]=c}
/* 카드 하나를 칸에 넣어 봐요: 비었거나 더 좋으면 넣고, 섞이면 고를 목록에 (돌려주는 값: put·pend·no) */
function gcOffer(c){const r=gcCmp(c,gcSlot(c));if(r==='new'||r==='better'){const o=gcSlot(c);if(o&&o.free&&!c.free)c.free=1;gcPut(c);return'put'}if(r==='mixed'){gcPend().push(c);return'pend'}return'no'}
function gcMigrate(){const B=S.B;if(!B||!(B.vault||[]).length)return;let n=0,p=0;B.vault.forEach(v=>{const c=gcOf(v,v.dna?1:0);c.free=1;const r=gcOffer(c);n++;if(r==='pend')p++});B.vault=[];B.gcMoved=n;bmsg='🧬 보관소에 맡겼던 게코 '+n+'마리가 유전자 카드로 바뀌었어요. 현황 탭 아래 유전자 카드에서 처음 한 번은 무료로 데려와요.'+(p?' 칸이 겹쳐서 고를 카드가 '+p+'장 있어요.':'');save()}
/* 행사 선물인데 자리가 없을 때: 카드로 (처음 한 번 무료) */
function gcGift(g){const c=gcOf(g,1);c.free=1;return gcOffer(c)}
/* 데려오기: 값 = 그 게코 분양가 */
function gcMake(c){const B=S.B,g=newG({id:B.seq,name:c.name,g:JSON.parse(JSON.stringify(c.g)),kn:(c.kn||[]).slice(),sex:c.sex,gen:c.gen||1,w:c.w||55});if(c.dna)g.dna=1;const t=tankOK(g,bTk)?bestTank(g):bTk;g.tank=t;return g}
function gcTakeWhy(c){if(free()<1)return'사육장 자리가 없어요';if(!canHouse(c.sex==='m'))return c.sex==='m'?maleWhy():'빈자리가 있는 사육장이 없어요';return''}
function gcPrice(c){if(c.free)return 0;const w=gcTakeWhy(c);if(w)return null;return value(gcMake(c))}
const gcMini=(c,o)=>{const H=gcHet(c),OH=o?gcHet(o):null,cl=(a,b,hi)=>o==null||a===b?'':((hi?a>b:a<b)?' gcup':' gcdn');
return'<span class="gcm"><b>'+esc(c.name)+' '+sxl(c.sex)+'</b><span><i class="gcq'+cl(c.g.oc,o?o.g.oc:0,1)+'">주황 '+c.g.oc+'</i><i class="gcq'+cl(c.g.hc,o?o.g.hc:0,1)+'">점 '+c.g.hc+'</i></span><span class="gch">'+(H.length||(OH&&OH.length)?H.map(l=>'<i class="gcq'+(OH&&!OH.includes(l)?' gcup':'')+'">🧬 '+HETN[l]+' 헷</i>').join('')+(OH?OH.filter(l=>!H.includes(l)).map(l=>'<i class="gcq gcdn">✕ '+HETN[l]+' 헷 없음</i>').join(''):''):'<i class="gcq">헷 없음</i>')+'</span>'+(c.dna?'':'<small class="gcnd">검사 안 한 카드라 숨은 헷이 있을 수도 있어요</small>')+'</span>'};
/* 사육장 게코 상세의 카드 줄 */
function gcRow(g){const k=pheno(g.g);if(!g.dna)return'<div class="gcrow"><span>🧬 <b>유전자 카드</b> · 먼저 유전자 검사를 해 주세요. 검사한 게코만 카드로 남겨요.</span><button data-b="dna" data-v="'+g.id+'"'+(S.B.coins<DNA_P?' disabled':'')+'>🧬 검사하기 · '+DNA_P+'코인</button></div>';
const r=gcStat(g),T={new:['이 칸('+MO[k].n+' '+(g.sex==='f'?'암컷':'수컷')+')에 아직 카드가 없어요','🧬 카드로 남기기 (무료)'],better:['🧬 <b>카드보다 좋아요!</b>','카드 바꾸기'],mixed:['카드와 좋은 점이 달라요','카드와 비교하기'],same:['카드와 똑같아요',''],worse:['카드가 더 좋아요','']}[r];
return'<div class="gcrow'+(r==='better'||r==='new'?' hot':'')+'"><span>🧬 <b>유전자 카드</b> · '+T[0]+'</span>'+(T[1]?'<button class="'+(r==='better'||r==='new'?'main':'')+'" data-b="'+(r==='mixed'?'gcCmpO':'gcKeep')+'" data-v="'+g.id+'">'+T[1]+'</button>':'')+'</div>'}
/* 비교 창: mode keep(상세에서)·sell(분양하면서)·pend(고를 카드) */
function gcCmpBox(n,c,mode){const B=S.B;bMG={type:'gc',n,c,mode};ovMake().classList.remove('big');
const btn=mode==='sell'?'<button class="main" data-m="gcSw">카드 바꾸고 보내기</button><button data-m="gcNo">카드는 그대로, 보내기만</button><button data-m="close">그만두기</button>':mode==='pend'?'<button class="main" data-m="gcSw">새 카드로 바꾸기</button><button data-m="gcNo">지금 카드 그대로</button>':'<button class="main" data-m="gcSw">새 카드로 바꾸기</button><button data-m="close">그대로 두기</button>';
mgBox('<h3>🧬 카드 비교하기 <small>'+MO[c.k].n+' '+(c.sex==='f'?'암컷':'수컷')+' 칸</small></h3><p>초록은 더 좋은 점, 빨강은 못한 점이에요. 카드는 한 칸에 한 장만 둘 수 있어요.</p>'+(mode==='pend'&&gcPend().length>1?'<p class="mgnote">고를 카드가 '+gcPend().length+'장 남았어요.</p>':'')+'<div class="gccmp"><div><h4>지금 카드</h4>'+mimg(c.k)+gcMini(c,n)+'</div><div><h4>'+(mode==='pend'?'새 카드':'이 게코')+'</h4>'+mimg(n.k)+gcMini(n,c)+'</div></div><div class="row">'+btn+'</div>')}
function gcPendNext(){const P=gcPend();while(P.length){const n=P[0],c=gcSlot(n),r=gcCmp(n,c);if(r==='mixed'){gcCmpBox(n,c,'pend');return}P.shift();if(r==='new'||r==='better')gcPut(n)}save();mgClose()}
MG.gcSw=()=>{const m=bMG;if(!m||m.type!=='gc')return;const o=gcSlot(m.n);if(o&&o.free&&!m.n.free)m.n.free=1;gcPut(m.n);sfx('dex');if(m.mode==='pend'){gcPend().shift();toast('카드를 바꿨어요');gcPendNext();return}if(m.mode==='sell'){const g=GB(m.gid);mgClose();if(g)sellDo(g,1);save();renderBreed();return}bmsg='🧬 '+esc(m.n.name)+'로 카드를 바꿨어요.';toast('카드를 바꿨어요');mgClose()};
MG.gcNo=()=>{const m=bMG;if(!m||m.type!=='gc')return;if(m.mode==='pend'){gcPend().shift();gcPendNext();return}if(m.mode==='sell'){const g=GB(m.gid);mgClose();if(g)sellDo(g);save();renderBreed()}};
MG.gcPendGo=()=>gcPendNext();
BA.gcKeep=v=>{const g=GB(+v);if(!g||!g.dna)return;const r=gcStat(g);if(r!=='new'&&r!=='better')return;gcPut(gcOf(g));sfx('dex');bmsg='🧬 '+esc(g.name)+'의 유전자를 카드로 남겼어요. 분양 보내도 현황 탭 아래 유전자 카드에서 다시 데려올 수 있어요.';toast('유전자 카드를 남겼어요')};
BA.gcCmpO=v=>{const g=GB(+v);if(!g||!g.dna)return;const n=gcOf(g),c=gcSlot(n);if(!c)return BA.gcKeep(v);setTimeout(()=>gcCmpBox(n,c,'keep'),0)};
BA.sellK=v=>{const g=GB(+v);if(!g||g.pet||g.first||sellSure!==g.id||!g.dna)return;sellSure=0;clearTimeout(BA.sellT);const n=gcOf(g),c=gcSlot(n),r=gcCmp(n,c);if(r==='mixed'){setTimeout(()=>{gcCmpBox(n,c,'sell');bMG.gid=g.id},0);return}if(r==='new'||r==='better'){gcPut(n);sfx('dex')}sellDo(g,r==='new'||r==='better')};
BA.gcgo=()=>{setTimeout(()=>{const b=document.getElementById('gcBox');if(b)b.scrollIntoView({behavior:'smooth',block:'start'})},60)};
BA.gcr=v=>{gcOpenR[v]=!gcOpenR[v]};
BA.gcPend=()=>{setTimeout(gcPendNext,0)};
BA.gcTake=v=>{const B=S.B,[k,sx]=String(v).split(':'),c=(gcAll()[k]||{})[sx];if(!c)return;const w=gcTakeWhy(c);if(w){bmsg=w+'. 사육장에 빈자리를 만들어 주세요.';return}const g=gcMake(c),pr=c.free?0:value(g);if(B.coins<pr){bmsg='코인이 '+(pr-B.coins)+' 모자라요.';return}if(g.tank<0)return;B.seq++;B.coins-=pr;B.geckos.push(g);const fr=c.free;delete c.free;const rw=addDex(pheno(g.g));sfx('pop');bmsg='🧬 카드로 '+esc(g.name)+'를 데려왔어요! '+tname(g.tank)+'에 있어요.'+(fr?' 처음 한 번은 무료예요.':' 코인 −'+pr)+(rw?' · 도감 등록 +'+rw+'코인':'');toast(g.name+'가 왔어요')};
/* 현황 여러 마리 골라서 분양 */
const lpFix=g=>g.pet?'반려 게코':g.first?'첫 게코':['gravid','lay'].includes(gstat(g))?'알 품는 중':'';
BA.lpick=()=>{lPick=lPick?0:1;lPk.clear();lpSure=0;openId=0};
BA.lpk=v=>{const id=+v,g=GB(id);if(!g||lpFix(g))return;lPk.has(id)?lPk.delete(id):lPk.add(id);lpSure=0};
BA.lpAll=v=>{const ids=String(v).split(',').filter(Boolean).map(Number).filter(id=>{const g=GB(id);return g&&!lpFix(g)});if(ids.length&&ids.every(id=>lPk.has(id)))ids.forEach(id=>lPk.delete(id));else ids.forEach(id=>lPk.add(id));lpSure=0};
BA.lpKeep=()=>{lpKeep=lpKeep?0:1;lpSure=0};
BA.lpGo=()=>{const B=S.B,L=[...lPk].map(GB).filter(g=>g&&!lpFix(g));if(!L.length)return;
if(!lpSure){lpSure=1;clearTimeout(lpT);lpT=setTimeout(()=>{if(lpSure){lpSure=0;if(S.at==='breed'&&!bMG)renderBreed()}},5000);bmsg='정말 '+L.length+'마리를 분양 보낼까요? 보낸 게코는 돌아오지 않아요. 5초 안에 한 번 더 누르면 보내요.';return}
lpSure=0;clearTimeout(lpT);L.sort((a,b)=>value(b)-value(a));let tot=0,cn=0,cu=0,cp=0,nt=0;
L.forEach(g=>{if(lpKeep){if(g.dna){const c=gcOf(g),r0=gcCmp(c,gcSlot(c)),r=gcOffer(c);if(r==='put'){if(r0==='new')cn++;else cu++}if(r==='pend')cp++}else nt++}tot+=value(g);B.geckos=B.geckos.filter(x=>x!==g);if(openId===g.id)openId=0});
B.coins+=tot;lPk.clear();lPick=0;sfx('coin');give('rehome');
bmsg=L.length+'마리가 좋은 주인을 만나러 갔어요. 코인 +'+won(tot)+(cn||cu||cp?'<br>🧬 새 카드 '+cn+'장'+(cu?' · 바꾼 카드 '+cu+'장':'')+(cp?' · 비교해서 고를 카드 '+cp+'장':''):'')+(lpKeep&&nt?'<br>검사 안 한 '+nt+'마리는 카드로 안 남았어요.':'');toast(L.length+'마리 분양 · 코인 +'+won(tot));save();if(cp)setTimeout(gcPendNext,0)};
function lpBar(L){const on=[...lPk].map(GB).filter(g=>g&&!lpFix(g)),sum=on.reduce((a,g)=>a+value(g),0),vis=L.filter(x=>!lpFix(x.g)).map(x=>x.g.id),nd=on.filter(g=>!g.dna).length;
return'<div class="lpbar"><div class="lpb1"><b>체크 '+on.length+'마리 · +'+won(sum)+'코인</b><button data-b="lpAll" data-v="'+vis.join(',')+'">'+(vis.length&&vis.every(id=>lPk.has(id))?'보이는 것 모두 풀기':'보이는 것 모두 체크')+'</button></div><button class="lpk2'+(lpKeep?' on':'')+'" data-b="lpKeep" role="checkbox" aria-checked="'+!!lpKeep+'"><span class="tdyc">'+(lpKeep?'✓':'')+'</span>🧬 검사한 게코는 유전자 카드로 남기기'+(lpKeep&&nd?'<small>검사 안 한 '+nd+'마리는 안 남아요</small>':'')+'</button><div class="row"><button class="main" data-b="lpGo"'+(on.length?'':' disabled')+'>'+(lpSure?'정말 보낼까요? 한 번 더 누르세요':on.length+'마리 분양 보내기 +'+won(sum)+'코인')+'</button><button data-b="lpick">그만 고르기</button></div></div>'}
/* 현황 아래 유전자 카드 칸 (도감처럼 등급별로 접기) */
function GCB(){const A=S.B.gcard||{},P=gcPend(),KS=MK.filter(k=>A[k]&&(A[k].f||A[k].m)),n=gcN();
const head='<div class="box gcbox" id="gcBox"><h3>🧬 유전자 카드 <small>'+n+'장</small></h3><p class="vhelp">분양할 때 유전자를 남기면 카드가 돼요. 카드의 데려오기를 누르면 같은 유전자의 어른 게코가 사육장에 와요. 값은 그 게코 분양가와 같아요. 카드는 계속 쓸 수 있고, 도감 칸마다 암컷 1장·수컷 1장이에요. 검사한 게코만 카드로 남길 수 있어요.</p>'+(P.length?'<button class="main gcpb" data-b="gcPend">🧬 비교해서 고를 카드가 '+P.length+'장 있어요 · 고르기</button>':'');
if(!KS.length)return head+'<p class="note">아직 카드가 없어요. 검사한 게코를 눌러 [🧬 카드로 남기기]를 하거나, 분양할 때 남겨요.</p></div>';
const RS=[...new Set(KS.map(k=>MO[k].r))].sort((a,b)=>b-a),few=n<=6;
return head+RS.map(r=>{const ks=KS.filter(k=>MO[k].r===r),cnt=ks.reduce((a,k)=>a+(A[k].f?1:0)+(A[k].m?1:0),0),op=gcOpenR[r]!=null?gcOpenR[r]:few;
return'<button class="gcrh'+(op?' on':'')+'" data-b="gcr" data-v="'+r+'" aria-expanded="'+!!op+'"><span>'+(op?'▾':'▸')+'</span>'+badge(r)+' <b>'+cnt+'장</b></button>'+(op?'<div class="gcl">'+ks.map(k=>'<div class="gck"><div class="gckh">'+mimg(k)+'<b>'+MO[k].n+'</b></div>'+['f','m'].map(sx=>{const c=A[k][sx];if(!c)return'<div class="gcs no">'+sxl(sx)+' 비어 있어요</div>';const pr=gcPrice(c),w=gcTakeWhy(c);return'<div class="gcs">'+gcMini(c)+'<button class="main" data-b="gcTake" data-v="'+k+':'+sx+'"'+(w||(pr!=null&&S.B.coins<pr)?' disabled':'')+'>'+(w?w:c.free?'무료로 데려오기':'데려오기 '+won(pr)+'코인')+'</button></div>'}).join('')+'</div>').join('')+'</div>':'')}).join('')+'</div>'}
