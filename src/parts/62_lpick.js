/* 12.31: 현황 정리 돕기 (진국님)
   1) 여러 마리 골라서 분양: 현황에서 직접 체크해 두 번 눌러 한 번에 분양. 반려·알 품은 게코는 체크 안 됨(1.1부터 첫 게코도 됨). 집 게코를 전부 보내는 건 막음.
   2) 품종을 고르면 그 품종 어른 중 유전자가 가장 좋은 암컷 1·수컷 1에 ⭐ 추천, 나머지 어른엔 분양 / 🔍 검사 먼저 표시 (보기만, 자동 분양 없음).
      유전자 순서: 의미 있는 헷 개수(검사로 밝혀진 것, 그 품종이 이미 가진 유전자는 안 셈) → 주황+점 합 → 더 어린 게코 */
let lPick=0,lPk=new Set(),lpSure=0,lpT=null;
const lpFix=g=>g.pet?'반려 게코':['gravid','lay'].includes(gstat(g))?'알 품는 중':'';
const lrHk=g=>HETL.filter(l=>(g.kn||[]).includes(l)&&(g.g[l]===1||h2(g.g,l)));
/* 품종 k 안의 표시: {id: 'rec'|'sell'|'dna'} */
function lrTags(k){const T={_r:{}};if(!k)return T;const A=S.B.geckos.filter(g=>pheno(g.g)===k),R=T._r,sc=g=>g.g.oc+g.g.hc;
const by=(a,b)=>(lrHk(b).length-lrHk(a).length)||(sc(b)-sc(a))||((b.bornAt||0)-(a.bornAt||0));
/* 1.1: 아직 못 만든 모프에 필요한 게코는 분양 표시 대신 🎯 (도감 '지금 도전'이 고른 짝·중간 아기 짝, 분양 경고가 뜨는 마지막 운반자). 1.1: 표시마다 짧은 이유 */
const N=lrNeed(),hn=g=>{const h=lrHk(g);return h.map(l=>HETN[l]).join('·')};
['f','m'].forEach(sx=>{const L=A.filter(g=>(g.sex==='f'?'f':'m')===sx).sort(by),sn=sx==='f'?'암컷':'수컷';L.forEach((g,i)=>{const t=i===0?'rec':lpFix(g)?'':N.has(g.id)?'need':lrRisk(g)?'dna':'sell';T[g.id]=t;
if(t==='rec'){const b=L[1],h=lrHk(g),pre=!b?'이 품종 '+sn+'은 하나뿐 · ':'';R[g.id]=pre+'짝지으면 '+(h.length?h.map(l=>HETN[l]).join('·')+' 헷, ':'')+'주황 '+g.g.oc+'점·점 '+g.g.hc+'점을 아기에게 물려줘요'+(b&&h.length===lrHk(b).length&&sc(g)===sc(b)?' (유전자가 같은 게코 중 '+((g.bornAt||0)>(b.bornAt||0)?'가장 어려요)':'하나예요)'):'')}
else if(t==='need')R[g.id]=N.get(g.id).slice(0,2).map(x=>MO[x].n).join(', ')+' 만들 때 써요';
else if(t==='sell'){const r=L[0],nm=esc(jos(r.name,'이','가'));R[g.id]='⭐ '+(lrHk(g).length<lrHk(r).length?nm+' 헷을 더 많이 물려줘요':sc(g)<sc(r)?nm+' 주황+점을 더 높게 물려줘요':(g.bornAt||0)<(r.bornAt||0)?nm+' 같은 유전자에 더 어려요':esc(jos(r.name,'과','와'))+' 유전자가 같아요')}
else if(t==='dna')R[g.id]='숨은 헷이 있을 수 있어요'})});return T}
/* 1.1: 아기·어린이도 표시(진국님: 필요 없는 아기는 굳이 키울 필요 없음). 검사 안 했어도 숨은 헷이 있을 수 없는 게코(헷일 수도 없음 + 부모 둘 다 검사함)는 분양 표시 */
const lrRisk=g=>!g.dna&&(mayh(g).length>0||![g.pf,g.pm].every(id=>{const p=id&&GB(id);return p&&p.dna}));
function lrNeed(){const B=S.B,N=new Map(),add=(id,k)=>{if(!id)return;const a=N.get(id)||[];if(!a.includes(k))a.push(k);N.set(id,a)};let D={};try{D=dexGuide()}catch(e){}Object.keys(D).forEach(k=>{if(B.dex.includes(k))return;const o=D[k];[o.f,o.m,o.with].forEach(id=>add(id,k))});B.geckos.forEach(g=>sellWarn(g).forEach(k=>add(g.id,k)));return N}
const lrTagH=(t,r)=>{const m={rec:['rec','⭐ 추천'],sell:['sell','분양'],dna:['dna','🔍 검사 먼저'],need:['need','🎯 새 모프에 필요']}[t];return m?'<small class="ltg '+m[0]+'">'+m[1]+'</small>'+(r?'<small class="ltr">'+r+'</small>':''):''};
BA.lpick=()=>{lPick=lPick?0:1;lPk.clear();lpSure=0;openId=0};
BA.lpk=v=>{const id=+v,g=GB(id);if(!g||lpFix(g))return;lPk.has(id)?lPk.delete(id):lPk.add(id);lpSure=0};
BA.lpAll=v=>{const ids=String(v).split(',').filter(Boolean).map(Number).filter(id=>{const g=GB(id);return g&&!lpFix(g)});if(ids.length&&ids.every(id=>lPk.has(id)))ids.forEach(id=>lPk.delete(id));else ids.forEach(id=>lPk.add(id));lpSure=0};
BA.lpGo=()=>{const B=S.B,L=[...lPk].map(GB).filter(g=>g&&!lpFix(g));if(!L.length)return;if(L.length>=B.geckos.length){bmsg='집에 게코가 한 마리는 남아야 해요. 한 마리는 체크를 풀어 주세요.';lpSure=0;return}
if(!lpSure){lpSure=1;clearTimeout(lpT);lpT=setTimeout(()=>{if(lpSure){lpSure=0;if(S.at==='breed'&&!bMG)renderBreed()}},5000);bmsg='정말 '+L.length+'마리를 분양 보낼까요? 보낸 게코는 돌아오지 않아요. 5초 안에 한 번 더 누르면 보내요.';return}
lpSure=0;clearTimeout(lpT);let tot=0;L.forEach(g=>{tot+=value(g);B.geckos=B.geckos.filter(x=>x!==g);if(openId===g.id)openId=0});
B.coins+=tot;lPk.clear();lPick=0;sfx('coin');give('rehome');bmsg=L.length+'마리가 좋은 주인을 만나러 갔어요. 코인 +'+won(tot);toast(L.length+'마리 분양 · 코인 +'+won(tot));save()};
function lpBar(L,T){const on=[...lPk].map(GB).filter(g=>g&&!lpFix(g)),sum=on.reduce((a,g)=>a+value(g),0),vis=L.filter(x=>!lpFix(x.g)).map(x=>x.g.id),sl=L.filter(x=>T[x.g.id]==='sell').map(x=>x.g.id);
return'<div class="lpbar"><div class="lpb1"><b>체크 '+on.length+'마리 · +'+won(sum)+'코인</b><span>'+(sl.length?'<button data-b="lpAll" data-v="'+sl.join(',')+'">'+(sl.every(id=>lPk.has(id))?'분양 표시 풀기':'분양 표시 모두 체크')+'</button>':'')+'<button data-b="lpAll" data-v="'+vis.join(',')+'">'+(vis.length&&vis.every(id=>lPk.has(id))?'보이는 것 모두 풀기':'보이는 것 모두 체크')+'</button></span></div><div class="row"><button class="main" data-b="lpGo"'+(on.length?'':' disabled')+'>'+(lpSure?'정말 보낼까요? 한 번 더 누르세요':on.length+'마리 분양 보내기 +'+won(sum)+'코인')+'</button><button data-b="lpick">그만 고르기</button></div></div>'}
