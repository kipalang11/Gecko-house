/* 12.31: 도감에서 데려오기 (진국님, 유전자 카드는 복잡해서 이렇게 단순하게).
   어른 게코를 분양하면 그 도감 칸·성별에서 지금까지 기억한 것보다 분양가가 높을 때만 유전자를 저절로 기억(숨은 헷도 그대로). 아이가 고를 것 없음.
   도감 칸을 누르면 "♀/♂ 데려오기 N코인". 값 = 기억된 게코 분양가, 어른으로 옴. 예전 보관소 게코도 도감 칸으로(겹치면 분양가 높은 쪽), 보관소에서 온 것은 첫 데려오기 무료 */
let lPick=0,lPk=new Set(),lpSure=0,lpT=null;
const gcSx=s=>s==='f'?'f':'m',gcAll=()=>S.B.gcard||(S.B.gcard={});
function gcOf(g,v){return{k:pheno(g.g),sex:gcSx(g.sex),name:g.name,g:JSON.parse(JSON.stringify(g.g)),kn:(g.kn||[]).slice(),dna:g.dna?1:0,gen:g.gen||1,w:g.w||55,v:Math.max(1,v==null?value(g):v),at:Date.now()}}
const gcSlot=(k,sx)=>(gcAll()[k]||{})[sx]||null;
/* 기억하기: 비었거나 분양가가 더 높을 때만. free(첫 데려오기 무료)는 이어받음 */
function gcRem(c){const A=gcAll(),o=(A[c.k]||{})[c.sex];if(o&&o.v>=c.v){if(c.free)o.free=1;return 0}if(o&&o.free)c.free=1;(A[c.k]=A[c.k]||{})[c.sex]=c;return 1}
const gcSold=g=>{if(stage(g)==='adult')gcRem(gcOf(g))};
function gcMigrate(){const B=S.B;if(!B||!(B.vault||[]).length)return;const n=B.vault.length;B.vault.forEach(v=>{const c=gcOf(v,v.vV||value(v));c.free=1;gcRem(c)});B.vault=[];bmsg='🏦 보관소에 맡겼던 게코 '+n+'마리는 이제 도감에 있어요. 도감에서 그 모프를 누르면 처음 한 번은 무료로 데려와요.';save()}
/* 행사 선물인데 자리가 없을 때: 도감에 기억 (첫 데려오기 무료) */
function gcGift(g){const c=gcOf(g);c.free=1;gcRem(c)}
function gcMake(c){const B=S.B,g=newG({id:B.seq,name:c.name,g:JSON.parse(JSON.stringify(c.g)),kn:(c.kn||[]).slice(),sex:c.sex,gen:c.gen||1,w:c.w||55});if(c.dna)g.dna=1;g.tank=tankOK(g,bTk)?bestTank(g):bTk;return g}
function gcTakeWhy(c){if(free()<1)return'사육장 자리가 없어요';if(!canHouse(c.sex==='m'))return c.sex==='m'?maleWhy():'빈자리가 있는 사육장이 없어요';return''}
function gcTake(k,sx){const B=S.B,c=gcSlot(k,sx);if(!c)return'';const w=gcTakeWhy(c);if(w)return w+'. 사육장에 빈자리를 만들어 주세요.';const pr=c.free?0:c.v;if(B.coins<pr)return'코인이 '+(pr-B.coins)+' 모자라요.';const g=gcMake(c);if(g.tank<0)return'빈자리가 있는 사육장이 없어요.';
B.seq++;B.coins-=pr;B.geckos.push(g);const fr=c.free;delete c.free;addDex(pheno(g.g));sfx('pop');bmsg='📖 도감에서 '+esc(g.name)+'를 데려왔어요! '+tname(g.tank)+'에 있어요.'+(fr?' 처음 한 번은 무료예요.':' 코인 −'+pr);toast(g.name+'가 왔어요');save();return'ok'}
/* 도감 칸 창에 붙는 데려오기 줄 */
function gcDexHTML(k,msg){const A=gcAll()[k]||{};if(!A.f&&!A.m)return'';return'<div class="gcdx"><h4>📖 다시 데려오기</h4><p class="mgnote">전에 분양 보낸 게코 중 가장 비싼 게코예요. 같은 유전자의 어른 게코가 와요.</p>'+(msg?'<p class="gcmsg">'+msg+'</p>':'')+'<div class="row">'+['f','m'].filter(sx=>A[sx]).map(sx=>{const c=A[sx],w=gcTakeWhy(c),pr=c.free?0:c.v;return'<button class="main" data-m="gcTake" data-v="'+k+':'+sx+'"'+(w||S.B.coins<pr?' disabled':'')+'>'+sxl(sx)+' '+esc(c.name)+' 데려오기 '+(c.free?'(무료)':won(pr)+'코인')+(w?'<small>'+w+'</small>':'')+'</button>'}).join('')+'</div></div>'}
MG.gcTake=v=>{const[k,sx]=String(v).split(':'),r=gcTake(k,sx);if(!r)return;dexOpen(k,r==='ok'?'🎉 '+(S.B.geckos[S.B.geckos.length-1].name)+'가 사육장에 왔어요!':r);renderBreed()};
/* 현황 여러 마리 골라서 분양 */
const lpFix=g=>g.pet?'반려 게코':g.first?'첫 게코':['gravid','lay'].includes(gstat(g))?'알 품는 중':'';
BA.lpick=()=>{lPick=lPick?0:1;lPk.clear();lpSure=0;openId=0};
BA.lpk=v=>{const id=+v,g=GB(id);if(!g||lpFix(g))return;lPk.has(id)?lPk.delete(id):lPk.add(id);lpSure=0};
BA.lpAll=v=>{const ids=String(v).split(',').filter(Boolean).map(Number).filter(id=>{const g=GB(id);return g&&!lpFix(g)});if(ids.length&&ids.every(id=>lPk.has(id)))ids.forEach(id=>lPk.delete(id));else ids.forEach(id=>lPk.add(id));lpSure=0};
BA.lpGo=()=>{const B=S.B,L=[...lPk].map(GB).filter(g=>g&&!lpFix(g));if(!L.length)return;
if(!lpSure){lpSure=1;clearTimeout(lpT);lpT=setTimeout(()=>{if(lpSure){lpSure=0;if(S.at==='breed'&&!bMG)renderBreed()}},5000);bmsg='정말 '+L.length+'마리를 분양 보낼까요? 보낸 게코는 돌아오지 않아요. 5초 안에 한 번 더 누르면 보내요.';return}
lpSure=0;clearTimeout(lpT);L.sort((a,b)=>value(b)-value(a));let tot=0;
L.forEach(g=>{gcSold(g);tot+=value(g);B.geckos=B.geckos.filter(x=>x!==g);if(openId===g.id)openId=0});
B.coins+=tot;lPk.clear();lPick=0;sfx('coin');give('rehome');
bmsg=L.length+'마리가 좋은 주인을 만나러 갔어요. 코인 +'+won(tot)+'<br>📖 어른 게코는 도감에서 다시 데려올 수 있어요.';toast(L.length+'마리 분양 · 코인 +'+won(tot));save()};
function lpBar(L){const on=[...lPk].map(GB).filter(g=>g&&!lpFix(g)),sum=on.reduce((a,g)=>a+value(g),0),vis=L.filter(x=>!lpFix(x.g)).map(x=>x.g.id);
return'<div class="lpbar"><div class="lpb1"><b>체크 '+on.length+'마리 · +'+won(sum)+'코인</b><button data-b="lpAll" data-v="'+vis.join(',')+'">'+(vis.length&&vis.every(id=>lPk.has(id))?'보이는 것 모두 풀기':'보이는 것 모두 체크')+'</button></div><div class="row"><button class="main" data-b="lpGo"'+(on.length?'':' disabled')+'>'+(lpSure?'정말 보낼까요? 한 번 더 누르세요':on.length+'마리 분양 보내기 +'+won(sum)+'코인')+'</button><button data-b="lpick">그만 고르기</button></div></div>'}
