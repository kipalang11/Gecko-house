/* 코인 쓸 곳: 유전자 검사 · 게코 품평회 · 기념관(트로피·동상) */
const DNA_P=30;
function dnaTest(id){const B=S.B,g=GB(id);if(!g||g.dna)return;if(B.coins<DNA_P){bmsg='유전자 검사는 '+DNA_P+'코인이 들어요.';return}
B.coins-=DNA_P;g.dna=1;g.kn=g.kn||[];const mh=g.mh||{},nw=[],old=[],no=[];['a','b','p','e'].forEach(l=>{if(g.g[l]===1){if(g.kn.includes(l))old.push(HETN[l]+' 헷');else{g.kn.push(l);nw.push(HETN[l]+' 헷')}}else if(mh[l]&&g.g[l]!==2)no.push(HETN[l])});delete g.mh;save();
const res=!nw.length&&!old.length?'<p><b>'+esc(g.name)+'</b>에게는 숨은 유전자가 없어요.<br>겉모습 그대로인 게코예요.</p>':'<p><b>'+esc(g.name)+'</b>의 검사 결과예요.</p><p class="dnag"><span>🔎 새로 찾았어요</span>'+(nw.length?'<b class="dnaok">'+nw.join(', ')+'</b>':'<b class="dnano">알던 것 말고는 없어요</b>')+'</p>'+(old.length?'<p class="dnag"><span>📒 이미 알던 헷</span><b class="dnaold">'+old.join(', ')+'</b></p>':'');
ovMake();mgBox('<h3>🧬 유전자 검사 결과</h3><div class="dnar">'+mimg(pheno(g.g),'',stage(g)==='baby')+'<div>'+res+(no.length?'<p class="dnag"><span>🤔 헷일 수도 있었는데</span><b class="dnano">'+no.join(', ')+' 헷은 아니었어요</b></p>':'')+'</div></div><p class="mgnote">이제 짝짓기 예상과 도감 만드는 방법에 이 결과가 쓰여요. 코인 −'+DNA_P+'</p><button class="main" data-m="close">알겠어요</button>');try{sfx('dex')}catch(e){}}
function dnaBox(g){return g.dna?'<p class="dnab done">🧬 유전자 검사 완료</p>':'<p class="dnab"><button data-b="dna" data-v="'+g.id+'"'+(S.B.coins<DNA_P?' disabled':'')+'>🧬 유전자 검사 · '+DNA_P+'코인</button><small>이미 아는 헷 말고 다른 숨은 유전자를 찾아요.</small></p>'}

const LG={town:{n:'동네 대회',ic:'🎀',fee:20,pz:[80,40,25],M:50,sg:.7,lv:'보통 레어·에픽 게코가 나와요'},city:{n:'도시 대회',ic:'🏅',fee:60,pz:[240,120,70],M:380,lv:'에픽·레전더리 게코가 많아요'},nation:{n:'전국 대회',ic:'🏆',fee:150,pz:[600,300,180],M:950,lv:'레전더리·미틱 게코가 겨뤄요'}};
const LGK=['town','city','nation'],MED=['🥇','🥈','🥉'];
const CON_OWN=['옆집 민지','윗집 준호','게코 할아버지','파충류 카페','동물원 사육사','과학반 친구들','브리더 수아','반짝 농장','도마뱀 박사님','이웃 마을 하준'];
function dayKey(){const d=new Date();return d.getFullYear()+'-'+(d.getMonth()+1)+'-'+d.getDate()}
const CSEL={};document.addEventListener('change',e=>{const t=e.target;if(t&&t.id&&t.id.indexOf('cSel_')===0)CSEL[t.id.slice(5)]=t.value});
function conState(){const B=S.B,k=dayKey();if(!B.con||B.con.day!==k)B.con={day:k,done:{}};return B.con}
function conNpc(lg){const L=LG[lg],sc=Math.max(20,Math.round(L.M*Math.exp(gauss()*(L.sg||.42)))),pool=MK.filter(k=>!MO[k].fan&&PRICE[MO[k].r]<=sc&&sc<=PRICE[MO[k].r]*4.5);const k=pool.length?rmPick(pool):'normal';return{own:rmPick(CON_OWN),n:rmPick(NAMES),k,sc}}
function conEnter(lg){const B=S.B,L=LG[lg],cs=conState();if(!L||cs.done[lg])return;const sel=$('cSel_'+lg),g=sel&&GB(+sel.value);if(!g||stage(g)!=='adult'){bmsg='어른 게코를 골라 주세요.';return}
if(B.coins<L.fee){bmsg=L.n+' 참가비는 '+L.fee+'코인이에요.';return}B.coins-=L.fee;
const me={own:'우리 집',n:g.name,k:pheno(g.g),sc:Math.max(1,Math.round(value(g)*(.9+Math.random()*.2))),me:1,id:g.id};const all=[me];for(let i=0;i<7;i++)all.push(conNpc(lg));all.sort((a,b)=>b.sc-a.sc);
const rank=all.indexOf(me)+1,prize=rank<=3?L.pz[rank-1]:0;B.coins+=prize;cs.done[lg]={rank,prize,list:all.map(x=>({own:x.own,n:x.n,k:x.k,sc:x.sc,me:x.me?1:0}))};
if(rank<=3){B.troph=B.troph||[];B.troph.unshift({lg,rank,n:g.name,k:me.k,d:cs.day});if(B.troph.length>60)B.troph.length=60}save();conShow(lg,1)}
function conShow(lg,fresh){const L=LG[lg],r=conState().done[lg];if(!r)return;ovMake();
mgBox('<h3>'+L.ic+' '+L.n+' 결과</h3>'+(fresh?'<p class="conhd">'+(r.rank<=3?MED[r.rank-1]+' <b>'+r.rank+'등</b>! 상금 <b>'+r.prize+'코인</b>'+(r.rank===1?' · 기념관에 금 트로피가 생겼어요':r.rank===2?' · 기념관에 은 트로피가 생겼어요':' · 기념관에 동 트로피가 생겼어요'):'<b>'+r.rank+'등</b>이에요. 다음엔 더 잘할 수 있어요!')+'</p>':'')+
'<ol class="conl">'+r.list.map((x,i)=>'<li class="'+(x.me?'me':'')+'"><span class="cr">'+(i<3?MED[i]:(i+1))+'</span>'+mimg(x.k)+'<span class="cn"><b>'+esc(x.n)+'</b><small>'+esc(x.own)+' · '+MO[x.k].n+'</small></span><span class="cs">'+x.sc+'점</span></li>').join('')+'</ol><p class="mgnote">심사 점수는 게코 가치에서 나와요. 정성·순함·몸무게를 챙기면 점수가 올라요.</p><button class="main" data-m="close">닫기</button>');if(fresh){try{sfx(r.rank<=3?'dex':'pop')}catch(e){}}}

const STM={b:{n:'동상',x:4,c:'bronze'},s:{n:'은상',x:10,c:'silver'},g:{n:'금상',x:25,c:'gold'}};
const stP=(k,m)=>Math.max(40,PRICE[MO[k].r]*STM[m].x);
function stBuy(v){const B=S.B,[k,m]=String(v).split('|');if(!MO[k]||!STM[m]||!B.dex.includes(k))return;B.stat=B.stat||{};const id=k+'|'+m;if(B.stat[id])return;const p=stP(k,m);if(B.coins<p){bmsg=p+'코인이 있어야 만들 수 있어요.';return}
B.coins-=p;B.stat[id]=dayKey();save();bmsg=MO[k].n+' '+STM[m].n+'을 기념관에 세웠어요! 코인 −'+p;try{sfx('sparkle')}catch(e){}}
let fameSort='own';
function FAMEB(){const B=S.B,cs=conState(),ad=B.geckos.filter(g=>stage(g)==='adult').map(g=>({g,v:value(g)})).sort((a,b)=>b.v-a.v),T=B.troph||[],ST=B.stat||{};
const lgCard=lg=>{const L=LG[lg],r=cs.done[lg];return'<div class="conc"><div class="conh"><span class="coni">'+L.ic+'</span><div><b>'+L.n+'</b><small>참가비 '+L.fee+'코인 · 상금 1등 '+L.pz[0]+' · 2등 '+L.pz[1]+' · 3등 '+L.pz[2]+'</small><small>'+L.lv+'</small></div></div>'+
(r?'<div class="conr">오늘은 '+(r.rank<=3?MED[r.rank-1]+' ':'')+r.rank+'등을 했어요. 내일 또 나갈 수 있어요. <button data-b="conSee" data-v="'+lg+'">결과 보기</button></div>':
ad.length?'<div class="conr"><label class="sr" for="cSel_'+lg+'">나갈 게코</label><select id="cSel_'+lg+'">'+ad.map(x=>'<option value="'+x.g.id+'"'+(String(x.g.id)===CSEL[lg]?' selected':'')+'>'+esc(x.g.name)+' · '+MO[pheno(x.g.g)].n+' · 가치 '+won(x.v)+'</option>').join('')+'</select><button class="main" data-b="conGo" data-v="'+lg+'"'+(B.coins<L.fee?' disabled':'')+'>참가하기</button></div>':'<div class="conr"><small>어른 게코가 있어야 나갈 수 있어요.</small></div>')+'</div>'};
const tcard=t=>'<div class="tph"><span class="tphi">'+MED[t.rank-1]+'</span>'+mimg(t.k)+'<b>'+esc(t.n)+'</b><small>'+LG[t.lg].n+' '+t.rank+'등<br>'+t.d.replace(/^\d+-/,'').replace('-','월 ')+'일</small></div>',tcnt=[1,2,3].map(r=>T.filter(t=>t.rank===r).length);
const tro=T.length?'<p class="trsum">'+MED.map((m,i)=>m+' '+tcnt[i]+'개').join(' · ')+'</p><div class="trs">'+T.slice(0,8).map(tcard).join('')+'</div>'+(T.length>8?'<details class="trmore"><summary>트로피 모두 보기 ('+T.length+'개)</summary><div class="trs">'+T.slice(8).map(tcard).join('')+'</div></details>':''):'<p><small>대회에서 3등 안에 들면 트로피가 여기에 놓여요.</small></p>';
const owned=Object.keys(ST).filter(id=>MO[id.split('|')[0]]).sort((a,b)=>'gsb'.indexOf(a.split('|')[1])-'gsb'.indexOf(b.split('|')[1])||MO[b.split('|')[0]].r-MO[a.split('|')[0]].r);
const gal=owned.length?'<div class="sts">'+owned.map(id=>{const [k,m]=id.split('|');return'<div class="st '+STM[m].c+'"><div class="stp">'+mimg(k)+'</div><div class="stb"></div><b>'+MO[k].n+'</b><small>'+STM[m].n+'</small></div>'}).join('')+'</div>':'<p><small>아직 세운 동상이 없어요. 도감에서 만난 모프로 동상을 만들 수 있어요.</small></p>';
const dexK=B.dex.filter(k=>MO[k]).sort((a,b)=>MO[a].r-MO[b].r);
const shop='<details class="stshop"><summary>🗿 동상 만들기 (도감에서 만난 모프 '+dexK.length+'종)</summary><div class="stlist">'+dexK.map(k=>'<div class="stl">'+mimg(k)+'<span><b>'+MO[k].n+'</b> '+badge(MO[k].r)+'</span><span class="stbtn">'+['b','s','g'].map(m=>{const id=k+'|'+m,p=stP(k,m);return'<button class="'+STM[m].c+'" data-b="stBuy" data-v="'+id+'"'+(ST[id]||B.coins<p?' disabled':'')+'>'+(ST[id]?STM[m].n+' ✓':STM[m].n+' '+won(p))+'</button>'}).join('')+'</span></div>').join('')+'</div></details>';
return'<div class="box"><h3>🏆 게코 품평회</h3><p>대회마다 하루에 한 번 나갈 수 있어요. 어른 게코만 나가요. 심사 점수는 게코 가치로 정해지고, 그날 컨디션에 따라 조금 달라져요.</p>'+LGK.map(lgCard).join('')+'</div>'+
'<div class="box"><h3>🏛️ 기념관</h3><h4>트로피 '+T.length+'개</h4>'+tro+'<h4>동상 '+owned.length+'개</h4>'+gal+shop+'</div>'}
