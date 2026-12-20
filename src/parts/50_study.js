/* study quiz (한글·수학) */
const LVN={'7':'7살','1':'1학년','2':'2학년','3':'3학년'},LVO=['7','1','2','3'];
const pk=a=>a[Math.floor(Math.random()*a.length)],shuf=a=>a.slice().sort(()=>Math.random()-.5);
function opts(ans,pool,n){const o=[ans];shuf(pool).forEach(x=>{if(o.length<(n||4)&&!o.includes(x))o.push(x)});return shuf(o)}
const W7=[['사과','🍎'],['바나나','🍌'],['포도','🍇'],['딸기','🍓'],['수박','🍉'],['우유','🥛'],['빵','🍞'],['사탕','🍬'],['고양이','🐱'],['강아지','🐶'],['토끼','🐰'],['곰','🐻'],['호랑이','🐯'],['사자','🦁'],['기린','🦒'],['코끼리','🐘'],['돼지','🐷'],['오리','🦆'],['나비','🦋'],['개미','🐜'],['거북이','🐢'],['물고기','🐟'],['고래','🐳'],['문어','🐙'],['달','🌙'],['해','☀️'],['별','⭐'],['구름','☁️'],['눈사람','⛄'],['나무','🌳'],['꽃','🌸'],['버스','🚌'],['기차','🚆'],['비행기','✈️'],['배','🚢'],['자동차','🚗'],['자전거','🚲'],['우산','☂️'],['모자','🧢'],['양말','🧦'],['가방','🎒'],['연필','✏️'],['책','📚'],['시계','⏰'],['열쇠','🔑'],['공','⚽'],['풍선','🎈'],['선물','🎁'],['케이크','🎂'],['집','🏠'],['개구리','🐸'],['병아리','🐥'],['달팽이','🐌'],['무지개','🌈'],['피자','🍕'],['당근','🥕'],['옥수수','🌽'],['토마토','🍅'],['귤','🍊'],['버섯','🍄'],['안경','👓'],['장갑','🧤']];
const CHO='ㄱㄲㄴㄷㄸㄹㅁㅂㅃㅅㅆㅇㅈㅉㅊㅋㅌㅍㅎ',cho=w=>CHO[Math.floor((w.charCodeAt(0)-0xAC00)/588)];
const SP1=[['같이','가치'],['놀이터','노리터'],['먹어요','머거요'],['읽어요','일거요'],['꽃','꼿'],['닭','닥'],['옷','옫'],['부엌','부억'],['무릎','무릅'],['깎아요','깍아요'],['맛있다','마싰다'],['젖소','젓소'],['앉아요','안자요'],['많이','마니'],['괜찮아','괜차나'],['해돋이','해도지'],['국물','궁물'],['낮잠','낟잠'],['숲','숩'],['밭','받'],['떡볶이','떡보끼'],['좋아요','조아요'],['싫어요','시러요'],['짧다','짤다'],['넓다','널다'],['웃어요','우서요'],['굳이','구지'],['밝아요','발가요'],['몫','목'],['흙','흑']];
const SP2=[['깨끗이','깨끗히'],['며칠','몇일'],['설거지','설겆이'],['금세','금새'],['오랜만에','오랫만에'],['할게요','할께요'],['안 돼요','안 되요'],['어떡해','어떻해'],['웬일이야','왠일이야'],['곰곰이','곰곰히'],['베개','배게'],['찌개','찌게'],['눈곱','눈꼽'],['희한하다','희안하다'],['어이없다','어의없다'],['역할','역활'],['돌멩이','돌맹이'],['육개장','육계장'],['어쨌든','어쨋든'],['헷갈리다','햇갈리다'],['일부러','일부로'],['뵈요 말고 봬요','뵈요'].slice(0,0),['봬요','뵈요'],['얼음','어름'],['설레다','설레이다'],['바라요','바래요']].filter(x=>x.length);
const SEN=[['선생님께서 수학을 ___ 주셨어요.','가르쳐','가리켜'],['손가락으로 달을 ___.','가리켰어요','가르쳤어요'],['감기가 다 ___.','나았어요','낳았어요'],['고양이가 새끼를 ___.','낳았어요','나았어요'],['수수께끼 정답을 ___.','맞혔어요','맞췄어요'],['퍼즐 조각을 ___.','맞췄어요','맞혔어요'],['동생 키가 나보다 ___.','작아요','적어요'],['사탕 개수가 나보다 ___.','적어요','작아요'],['약속을 깜빡 ___.','잊어버렸어요','잃어버렸어요'],['길에서 지갑을 ___.','잃어버렸어요','잊어버렸어요'],['나와 친구는 좋아하는 색이 ___.','달라요','틀려요'],['계산이 ___. 다시 해 봐요.','틀렸어요','달랐어요'],['벽에 그림을 ___.','붙였어요','부쳤어요'],['할머니께 편지를 ___.','부쳤어요','붙였어요'],['문을 꼭 ___.','닫았어요','닿았어요'],['손이 천장에 ___.','닿았어요','닫았어요'],['게코가 귀뚜라미를 ___.','먹었어요','머것어요'],['아빠가 장난감을 ___ 주셨어요.','고쳐','곧쳐']];
const ANT=[['크다','작다'],['길다','짧다'],['많다','적다'],['높다','낮다'],['무겁다','가볍다'],['뜨겁다','차갑다'],['빠르다','느리다'],['넓다','좁다'],['밝다','어둡다'],['앞','뒤'],['위','아래'],['안','밖'],['열다','닫다'],['웃다','울다'],['깨끗하다','더럽다'],['쉽다','어렵다'],['두껍다','얇다'],['시작','끝'],['낮','밤'],['여름','겨울'],['기쁘다','슬프다'],['주다','받다'],['사다','팔다'],['비싸다','싸다'],['멀다','가깝다'],['같다','다르다'],['들어가다','나오다'],['왼쪽','오른쪽']];
const SYN=[['기쁘다','즐겁다'],['예쁘다','아름답다'],['고맙다','감사하다'],['낱말','단어'],['무섭다','두렵다'],['아주','매우'],['함께','같이'],['가끔','때때로'],['금방','곧'],['쉬다','휴식하다'],['생각','의견'],['알맞다','적당하다'],['부지런하다','성실하다'],['조용하다','고요하다'],['시작하다','출발하다']];
const HON=[['밥','진지'],['집','댁'],['이름','성함'],['나이','연세'],['말','말씀'],['생일','생신'],['먹다','드시다'],['자다','주무시다'],['있다','계시다'],['주다','드리다'],['묻다','여쭙다'],['아프다','편찮으시다'],['데리고','모시고'],['병','병환']];
const SND=[['🐶','강아지는','멍멍'],['🐱','고양이는','야옹'],['🐥','병아리는','삐약삐약'],['🐷','돼지는','꿀꿀'],['🦆','오리는','꽥꽥'],['🐮','소는','음매'],['🐸','개구리는','개굴개굴'],['⭐','별이','반짝반짝'],['🌧️','비가','주룩주룩'],['🐰','토끼가','깡충깡충'],['⏰','시계가','똑딱똑딱'],['⛈️','천둥이','우르릉 쾅쾅'],['❄️','눈이','펑펑'],['🐝','벌이','윙윙'],['🐍','뱀이','스르르']];
const PUN=[['어디 가니','?'],['와, 정말 멋지다','!'],['나는 학교에 갑니다','.'],['이것은 무엇일까요','?'],['우아, 게코가 알을 낳았다','!'],['오늘은 날씨가 맑습니다','.'],['너는 몇 살이니','?'],['조심해','!'],['게코는 밤에 움직여요','.'],['같이 놀래','?']];
const SPACE=[['동생이 밥을 먹어요.','동생이밥을 먹어요.','동생이 밥을먹어요.'],['학교에 갔어요.','학교 에 갔어요.','학교에갔어요.'],['사과 한 개를 샀어요.','사과한 개를 샀어요.','사과 한개를 샀어요.'],['할 수 있어요.','할수 있어요.','할 수있어요.'],['먹을 것이 많아요.','먹을것이 많아요.','먹을 것이많아요.'],['친구와 함께 놀아요.','친구와함께 놀아요.','친구 와 함께 놀아요.'],['책을 읽고 있어요.','책을읽고 있어요.','책을 읽고있어요.'],['비가 와서 집에 있었어요.','비가와서 집에 있었어요.','비가 와서 집에있었어요.']];
const PRV=[['가는 말이 고와야 오는 말이 곱다','내가 남에게 잘해야 남도 나에게 잘한다'],['티끌 모아 태산','작은 것도 모으면 큰 것이 된다'],['원숭이도 나무에서 떨어진다','잘하는 사람도 실수할 때가 있다'],['낮말은 새가 듣고 밤말은 쥐가 듣는다','아무도 안 듣는 것 같아도 말을 조심해야 한다'],['세 살 버릇 여든까지 간다','어릴 때 버릇은 고치기 어렵다'],['소 잃고 외양간 고친다','일이 잘못된 뒤에 고쳐도 소용없다'],['백지장도 맞들면 낫다','쉬운 일도 함께하면 더 쉽다'],['발 없는 말이 천 리 간다','말은 금방 멀리 퍼진다'],['돌다리도 두들겨 보고 건너라','잘 아는 일도 조심해서 해야 한다'],['우물 안 개구리','넓은 세상을 모르는 사람'],['누워서 떡 먹기','아주 쉬운 일'],['고래 싸움에 새우 등 터진다','힘센 쪽끼리 다투면 약한 쪽이 피해를 본다'],['콩 심은 데 콩 나고 팥 심은 데 팥 난다','한 일에 맞는 결과가 나온다'],['하룻강아지 범 무서운 줄 모른다','멋모르고 겁 없이 덤빈다'],['등잔 밑이 어둡다','가까이 있는 것을 오히려 잘 모른다'],['빈 수레가 요란하다','아는 것이 적은 사람이 더 떠든다'],['개구리 올챙이 적 생각 못 한다','형편이 나아지면 어려웠던 때를 잊는다'],['호랑이도 제 말 하면 온다','남의 이야기를 하면 마침 그 사람이 나타난다']];
const BIG=e=>'<span class="qbig">'+e+'</span>';
const KO={
pic:()=>{const w=pk(W7);return{q:BIG(w[1])+'이 그림은 무엇일까요?',say:'이 그림은 무엇일까요?',o:opts(w[0],W7.map(x=>x[0]),3),a:w[0],ex:'정답은 "'+w[0]+'"예요.'}},
word:()=>{const w=pk(W7);return{q:'<b class="qw">'+w[0]+'</b>그림을 골라요.',say:w[0]+'. 그림을 골라요.',o:opts(w[1],W7.map(x=>x[1]),3),a:w[1],big:1,ex:w[0]+'는 '+w[1]+'예요.'}},
first:()=>{const w=pk(W7.filter(x=>x[0].length>1));const s=w[0][0];return{q:BIG(w[1])+'"'+w[0]+'"의 첫 글자는 무엇일까요?',say:w[0]+'의 첫 글자는 무엇일까요?',o:opts(s,W7.map(x=>x[0][0]),3),a:s,ex:w[0]+'는 "'+s+'"로 시작해요.'}},
cho:()=>{const w=pk(W7);const c=cho(w[0]);return{q:BIG(w[1])+'"'+w[0]+'"는 어떤 소리로 시작할까요?',say:w[0]+'는 어떤 소리로 시작할까요?',o:opts(c,'ㄱㄴㄷㄹㅁㅂㅅㅇㅈㅊㅋㅌㅍㅎ'.split(''),4),a:c,ex:w[0]+'의 첫소리는 '+c+'예요.'}},
sp1:()=>{const p=pk(SP1);return{q:'바르게 쓴 낱말을 골라요.',say:'바르게 쓴 낱말을 골라요.',o:shuf(p),a:p[0],ex:'"'+p[0]+'"이 맞아요. 소리 나는 대로 쓰면 "'+p[1]+'"처럼 틀리기 쉬워요.'}},
ant:()=>{const p=pk(ANT),r=Math.random()<.5,a=r?p[1]:p[0],b=r?p[0]:p[1];return{q:'"<b>'+b+'</b>"의 반대말은 무엇일까요?',say:b+'의 반대말은 무엇일까요?',o:opts(a,ANT.flat().filter(x=>x!==b),3),a,ex:b+' ↔ '+a}},
snd:()=>{const p=pk(SND);return{q:BIG(p[0])+p[1]+' 어떤 말로 흉내 낼까요?',say:p[1]+' 어떤 말로 흉내 낼까요?',o:opts(p[2],SND.map(x=>x[2]),3),a:p[2],ex:p[1]+' "'+p[2]+'"'}},
sen:()=>{const p=pk(SEN);return{q:'빈칸에 알맞은 말을 골라요.<br><b class="qsn">'+p[0]+'</b>',say:'빈칸에 알맞은 말을 골라요. '+p[0].replace('___','무엇'),o:shuf([p[1],p[2]]),a:p[1],ex:p[0].replace('___',p[1])}},
sp2:()=>{const p=pk(SP2);return{q:'맞춤법이 맞는 것을 골라요.',say:'맞춤법이 맞는 것을 골라요.',o:shuf(p),a:p[0],ex:'"'+p[0]+'"가 바른 말이에요.'}},
syn:()=>{const p=pk(SYN),r=Math.random()<.5,a=r?p[1]:p[0],b=r?p[0]:p[1];return{q:'"<b>'+b+'</b>"와 뜻이 비슷한 말은?',say:b+'와 뜻이 비슷한 말은 무엇일까요?',o:opts(a,SYN.flat().filter(x=>x!==b),3),a,ex:b+' ≒ '+a}},
hon:()=>{const p=pk(HON);return{q:'"<b>'+p[0]+'</b>"을(를) 높여 부르는 말은?',say:p[0]+'을 높여 부르는 말은 무엇일까요?',o:opts(p[1],HON.map(x=>x[1]),3),a:p[1],ex:p[0]+' → '+p[1]}},
pun:()=>{const p=pk(PUN);return{q:'알맞은 문장 부호를 골라요.<br><b class="qsn">'+p[0]+' ( )</b>',say:p[0]+'. 알맞은 문장 부호를 골라요.',o:['.','?','!'],a:p[1],ex:p[0]+p[1]}},
spc:()=>{const p=pk(SPACE);return{q:'띄어쓰기가 바른 문장을 골라요.',say:'띄어쓰기가 바른 문장을 골라요.',o:shuf(p),a:p[0],ex:'"'+p[0]+'"'}},
prv:()=>{const p=pk(PRV);return{q:'속담의 뜻을 골라요.<br><b class="qsn">'+p[0]+'</b>',say:p[0]+'. 이 속담의 뜻은 무엇일까요?',o:opts(p[1],PRV.map(x=>x[1]),3),a:p[1],ex:p[0]+': '+p[1]}}};
const KOL={'7':['pic','word','first','cho','snd'],'1':['first','cho','sp1','ant','snd','sen'],'2':['sp1','sp2','sen','ant','syn','hon','pun','spc'],'3':['sp2','sen','syn','hon','spc','prv','prv']};
function clk(h,m){const a=(m/60)*360,b=((h%12)+m/60)*30,R=v=>v*Math.PI/180,L=(ang,l,w,c)=>'<line x1="60" y1="60" x2="'+(60+l*Math.sin(R(ang))).toFixed(1)+'" y2="'+(60-l*Math.cos(R(ang))).toFixed(1)+'" stroke="'+c+'" stroke-width="'+w+'" stroke-linecap="round"/>';
let t='';for(let i=1;i<=12;i++){const r=R(i*30);t+='<text x="'+(60+44*Math.sin(r)).toFixed(1)+'" y="'+(60-44*Math.cos(r)+5).toFixed(1)+'" text-anchor="middle" font-size="13" font-family="Jua" fill="#3E2B1D">'+i+'</text>'}
for(let i=0;i<60;i++){if(i%5)continue}return'<svg class="qclk" viewBox="0 0 120 120"><circle cx="60" cy="60" r="56" fill="#fff" stroke="#8A4612" stroke-width="4"/>'+t+L(b,28,6,'#3E2B1D')+L(a,42,4,'#F28C28')+'<circle cx="60" cy="60" r="4" fill="#3E2B1D"/></svg>'}
const tstr=(h,m)=>h+'시'+(m?' '+m+'분':'');
const coinH=a=>a.map(v=>'<span class="qcoin c'+v+'">'+v+'</span>').join('');
function numQ(q,a,say,ex,near){const o=new Set([a]);const d=near||[1,-1,2,-2,10,-10];let i=0;while(o.size<4&&i<40){const v=a+d[i%d.length]*(1+Math.floor(i/d.length));if(v>=0)o.add(v);i++}return{q,say:say||q.replace(/<[^>]+>/g,' '),o:shuf([...o]).map(String),a:String(a),ex:ex||('정답은 '+a+'이에요.')}}
const MA={
cnt:()=>{const n=RI(2,10),e=pk(['🦗','🍎','⭐','🐥','🎈','🐟']);return numQ(BIG(e.repeat(n))+'모두 몇 개일까요?',n,'모두 몇 개일까요?','하나씩 세어 보면 '+n+'개예요.',[1,-1,2,-2])},
big:()=>{let a=RI(1,20),b=RI(1,20);while(b===a)b=RI(1,20);const m=Math.max(a,b);return{q:'더 큰 수를 골라요.',say:'더 큰 수를 골라요.',o:shuf([String(a),String(b)]),a:String(m),ex:m+'이 더 커요.'}},
padd:()=>{const a=RI(1,5),b=RI(1,4),e=pk(['🦗','🍓','🐣']);return numQ(BIG(e.repeat(a)+' + '+e.repeat(b))+'모두 몇 개일까요?',a+b,'모두 몇 개일까요?',a+' 더하기 '+b+'는 '+(a+b)+'예요.',[1,-1,2])},
psub:()=>{const a=RI(4,9),b=RI(1,a-1);return numQ(BIG('🦗'.repeat(a))+'귀뚜라미 '+a+'마리 중에 '+b+'마리를 게코가 먹었어요. 몇 마리 남았을까요?',a-b,null,a+' 빼기 '+b+'는 '+(a-b)+'예요.',[1,-1,2])},
next:()=>{const s=RI(1,15),st=Math.random()<.7?1:2;return numQ('빈칸에 들어갈 수는?<br><b class="qsn">'+s+', '+(s+st)+', '+(s+2*st)+', □</b>',s+3*st,null,st+'씩 커져요. 정답은 '+(s+3*st)+'이에요.',[1,-1,2])},
shp:()=>{const S=[['⚪','동그라미'],['🔺','세모'],['🟦','네모'],['⭐','별']],p=pk(S);return{q:'<b>'+p[1]+'</b> 모양을 골라요.',say:p[1]+' 모양을 골라요.',o:shuf(S.map(x=>x[0])),a:p[0],big:1,ex:p[1]+'는 '+p[0]+'예요.'}},
a20:()=>{if(Math.random()<.5){const a=RI(2,12),b=RI(1,19-a);return numQ('<b class="qsn">'+a+' + '+b+' = □</b>',a+b,a+' 더하기 '+b+'는?')}const a=RI(8,19),b=RI(1,a-1);return numQ('<b class="qsn">'+a+' − '+b+' = □</b>',a-b,a+' 빼기 '+b+'는?')},
ten:()=>{const a=RI(1,9);return numQ('<b class="qsn">'+a+' + □ = 10</b>',10-a,a+' 더하기 몇은 10일까요?','10을 만들려면 '+(10-a)+'이 필요해요.',[1,-1,2])},
tens:()=>{const t=RI(1,9),o=RI(0,9);return numQ('10개씩 묶음 <b>'+t+'</b>개와 낱개 <b>'+o+'</b>개는 얼마일까요?',t*10+o,null,null,[1,-1,10,-10])},
clk1:()=>{const h=RI(1,12),m=pk([0,30]);const a=tstr(h,m);return{q:clk(h,m)+'몇 시일까요?',say:'시계를 보고 몇 시인지 골라요.',o:opts(a,[tstr(h,m?0:30),tstr(h%12+1,m),tstr((h+10)%12+1,m),tstr(h%12+1,m?0:30)],4),a,ex:'짧은바늘이 시, 긴바늘이 분이에요. '+a+'이에요.'}},
coin:()=>{const c=[];let n=RI(2,5);while(n--)c.push(pk([10,50,100]));c.sort((x,y)=>y-x);const s=c.reduce((x,y)=>x+y,0);return numQ('<div class="qcoins">'+coinH(c)+'</div>모두 얼마일까요?',s,'동전은 모두 얼마일까요?','모두 더하면 '+s+'원이에요.',[10,-10,50,-50])},
wp:()=>{const r=mqGen(pk(['e','h','g']));return{q:r.q,say:r.q,o:r.o.map(String),a:String(r.a),ex:'정답은 '+r.a+'이에요.'}},
a100:()=>{if(Math.random()<.5){const a=RI(15,69),b=RI(15,99-a);return numQ('<b class="qsn">'+a+' + '+b+' = □</b>',a+b,a+' 더하기 '+b+'는?')}const a=RI(30,99),b=RI(11,a-5);return numQ('<b class="qsn">'+a+' − '+b+' = □</b>',a-b,a+' 빼기 '+b+'는?')},
gugu:()=>{const a=RI(2,9),b=RI(1,9);return numQ('<b class="qsn">'+a+' × '+b+' = □</b>',a*b,a+' 곱하기 '+b+'는?',a+'단: '+a+' × '+b+' = '+(a*b),[1,-1,a,-a])},
clk2:()=>{const h=RI(1,12),m=RI(0,11)*5;const a=tstr(h,m);return{q:clk(h,m)+'몇 시 몇 분일까요?',say:'시계를 보고 몇 시 몇 분인지 골라요.',o:opts(a,[tstr(h,(m+5)%60),tstr(h%12+1,m),tstr(h,(m+55)%60),tstr((h+10)%12+1,m)],4),a,ex:'긴바늘이 숫자 '+(m/5||12)+'을 가리키면 '+m+'분이에요. '+a+'이에요.'}},
place:()=>{const n=RI(123,987),s=String(n),i=RI(0,2),d=s[i];if(d==='0')return MA.place();const v=+d*[100,10,1][i];return{q:'<b class="qsn">'+n+'</b>에서 숫자 <b>'+d+'</b>은(는) 얼마를 나타낼까요?',say:n+'에서 숫자 '+d+'은 얼마를 나타낼까요?',o:shuf([String(+d),String(+d*10),String(+d*100)].filter((x,j,A)=>A.indexOf(x)===j)),a:String(v),ex:['백의 자리','십의 자리','일의 자리'][i]+'라서 '+v+'이에요.'}},
change:()=>{const p=RI(2,9)*100;return numQ('1000원으로 <b>'+p+'원</b>짜리 게코 먹이를 샀어요. 거스름돈은 얼마일까요?',1000-p,null,'1000 − '+p+' = '+(1000-p)+'원',[100,-100,50])},
cm:()=>{const a=RI(5,40),b=RI(5,40);return numQ('게코 꼬리가 <b>'+a+'cm</b>, 몸통이 <b>'+b+'cm</b>예요. 모두 몇 cm일까요?',a+b,null,null,[1,-1,10,-10])},
a1000:()=>{if(Math.random()<.5){const a=RI(120,599),b=RI(120,399);return numQ('<b class="qsn">'+a+' + '+b+' = □</b>',a+b,null,null,[10,-10,100,-100,1])}const a=RI(400,999),b=RI(110,a-50);return numQ('<b class="qsn">'+a+' − '+b+' = □</b>',a-b,null,null,[10,-10,100,-100,1])},
mul:()=>{const a=RI(12,49),b=RI(2,6);return numQ('<b class="qsn">'+a+' × '+b+' = □</b>',a*b,null,null,[b,-b,10,-10])},
div:()=>{const b=RI(2,9),a=RI(2,9);return numQ('<b class="qsn">'+(a*b)+' ÷ '+b+' = □</b>',a,null,b+' × '+a+' = '+(a*b)+' 이니까 '+a+'이에요.',[1,-1,2])},
divw:()=>{const b=RI(2,6),a=RI(2,8);return numQ('귀뚜라미 <b>'+(a*b)+'</b>마리를 게코 <b>'+b+'</b>마리가 똑같이 나눠 먹으면 한 마리가 몇 마리씩 먹을까요?',a,null,(a*b)+' ÷ '+b+' = '+a,[1,-1,2])},
frac:()=>{const n=pk([2,3,4,5,6,8]),k=RI(1,n-1);const pie='<div class="qfr">'+Array.from({length:n},(_,i)=>'<i class="'+(i<k?'on':'')+'"></i>').join('')+'</div>';const a=k+'/'+n;return{q:pie+'색칠한 부분은 전체의 얼마일까요?',say:'색칠한 부분은 전체의 얼마일까요?',o:opts(a,[(n-k)+'/'+n,k+'/'+(n+1),n+'/'+k,'1/'+n].filter(x=>x!==a),4),a,ex:'전체 '+n+'칸 중 '+k+'칸이라서 '+a+'이에요.'}},
time:()=>{const h=RI(1,10),m=pk([10,20,30,40]),d=pk([20,30,40,50]);let H=h,M=m+d;if(M>=60){H++;M-=60}const a=tstr(H,M);return{q:'<b>'+tstr(h,m)+'</b>에 게코 밥을 주기 시작해서 <b>'+d+'분</b> 동안 했어요. 끝난 시각은?',say:tstr(h,m)+'에 시작해서 '+d+'분 동안 했어요. 끝난 시각은 언제일까요?',o:opts(a,[tstr(H,(M+10)%60),tstr(H+1,M),tstr(h,(m+d)%60===M?(M+20)%60:(m+d)%60),tstr(H,(M+50)%60)],4),a,ex:tstr(h,m)+' + '+d+'분 = '+a}}};
const MAL={'7':['cnt','big','padd','psub','next','shp'],'1':['a20','ten','tens','clk1','coin','wp','big'],'2':['a100','gugu','gugu','clk2','place','change','cm','wp'],'3':['a1000','mul','div','divw','frac','time','gugu']};
function stuGen(sub,lv){if(sub==='gk')return gkGen();const L=(sub==='ko'?KOL:MAL)[lv]||[],G=sub==='ko'?KO:MA;const m=bMG;for(let i=0;i<12;i++){const t=pk(L),q=G[t]();if(!m.seen.includes(q.q)){m.seen.push(q.q);return q}}return G[pk(L)]()}
function speak(t){try{if(!window.speechSynthesis||!sfxOn)return;speechSynthesis.cancel();const u=new SpeechSynthesisUtterance(t.replace(/[□_]+/g,' 무엇 '));u.lang='ko-KR';u.rate=.9;speechSynthesis.speak(u)}catch(e){}}
const SN=5,SW=4;
function stuStart(){const lv=S.lv;if(!lv){mgBox('<h3>몇 살 / 몇 학년이에요?</h3><p>나에게 맞는 단계를 골라요. 나중에 바꿀 수 있어요.</p><div class="mgpick">'+LVO.map(k=>'<button class="main" data-m="slv" data-v="'+k+'">'+LVN[k]+'</button>').join('')+'</div>');return}
const m=bMG;m.ok=0;m.n=0;m.seen=[];stuQ()}
function stuQ(){const m=bMG;m.cur=stuGen(m.sub,S.lv);const c=m.cur;
mgBox('<h3>'+({ko:'한글 퀴즈',ma:'수학 퀴즈',gk:'상식 퀴즈'}[m.sub])+' <small>'+LVN[S.lv]+' · '+(m.n+1)+' / '+SN+'</small></h3><div class="qdots">'+Array.from({length:SN},(_,i)=>'<i class="'+(i<(m.hist||[]).length?(m.hist[i]?'o':'x'):'')+'"></i>').join('')+'</div>'+(m.fb||'')+'<div class="qq">'+c.q+'</div><button class="qsay" data-m="say" aria-label="읽어 주기">🔊 읽어 주기</button><div class="mgans'+(c.big?' qbigans':'')+(c.o.some(x=>x.length>8)?' qlong':'')+'">'+c.o.map((v,i)=>'<button class="main" data-m="sans" data-v="'+i+'">'+v+'</button>').join('')+'</div>');m.fb='';if(S.lv==='7')setTimeout(()=>speak(c.say),250)}
function stuAns(i){const m=bMG;if(!m||!m.cur||m.wait)return;const c=m.cur,v=c.o[+i],ok=v===c.a;if(m.sub==='gk'&&c.k)gkMark(c.k,ok);m.hist=m.hist||[];m.hist.push(ok);m.n++;if(ok){m.ok++;sfx('coin')}else sfx('no');
m.fb=ok?'<p class="mgok">딩동댕! 맞았어요.</p>':'<p class="mgno">아쉬워요! 정답: <b>'+c.a+'</b>'+(c.ex&&c.ex.indexOf('정답은')!==0?'<br><small>'+c.ex+'</small>':'')+'</p>';
if(m.n>=SN){const okN=m.ok;m.hist=[];if(okN>=SW){if(S.B)msHit('game');return mgWin(SN+'문제 중 '+okN+'개를 맞혔어요!'+(ok?'':' (마지막 문제 정답: '+c.a+')'))}return mgLose(SN+'문제 중 '+okN+'개 맞혔어요. '+SW+'개 이상 맞히면 부스터를 받아요.'+(ok?'':'<br><small>마지막 문제 정답: '+c.a+'</small>'))}
if(!ok){m.wait=1;stuQshow();return}stuQ()}
function stuQshow(){const m=bMG,c=m.cur;mgBox('<h3>'+({ko:'한글 퀴즈',ma:'수학 퀴즈',gk:'상식 퀴즈'}[m.sub])+' <small>'+LVN[S.lv]+' · '+m.n+' / '+SN+'</small></h3>'+m.fb+'<div class="qq">'+c.q+'</div><div class="row"><button class="main" data-m="snext">다음 문제</button></div>');m.fb='';speak('정답은 '+c.a.replace(/[^가-힣0-9 /.?!]/g,'')+'예요')}

/* study v2: harder, no answer leaks */
const jos=(w,a,b)=>{const c=w.charCodeAt(w.length-1);return w+((c>=0xAC00&&c<=0xD7A3&&(c-0xAC00)%28)?a:b)};
const HJ=c=>{const n=c.charCodeAt(0)-0xAC00;return[Math.floor(n/588),Math.floor(n%588/28),n%28]},HC=(a,b,c)=>String.fromCharCode(0xAC00+(a*21+b)*28+c);
const JUNGV=[0,4,8,13,18,20],JUNGN='ㅏㅐㅑㅒㅓㅔㅕㅖㅗㅘㅙㅚㅛㅜㅝㅞㅟㅠㅡㅢㅣ',JONGN=['','ㄱ','ㄲ','ㄳ','ㄴ','ㄵ','ㄶ','ㄷ','ㄹ','ㄺ','ㄻ','ㄼ','ㄽ','ㄾ','ㄿ','ㅀ','ㅁ','ㅂ','ㅄ','ㅅ','ㅆ','ㅇ','ㅈ','ㅊ','ㅋ','ㅌ','ㅍ','ㅎ'],JONGS=[1,4,7,8,16,17,19,21];
const CAT={'과일':['🍎 사과','🍌 바나나','🍇 포도','🍓 딸기','🍉 수박','🍊 귤','🍋 레몬'],'동물':['🐱 고양이','🐶 강아지','🐰 토끼','🐻 곰','🐯 호랑이','🦁 사자','🦒 기린','🐘 코끼리'],'탈것':['🚌 버스','🚆 기차','✈️ 비행기','🚢 배','🚗 자동차','🚲 자전거'],'채소':['🥕 당근','🌽 옥수수','🍅 토마토','🥔 감자','🥬 배추'],'학용품':['✏️ 연필','📚 책','🎒 가방','✂️ 가위','📏 자']};
const ONE=['곰','꽃','별','달','집','책','공','눈','산','강','밤','문','돈','밥','빵','귤','닭','손','발','물','불','봄','숲','옷','컵'];
const JOS=[['나__ 사과를 먹어요.','는',['를','에','와']],['동생이 우유__ 마셔요.','를',['가','에','는']],['우리는 공원__ 갔어요.','에',['를','가','는']],['엄마__ 아빠가 웃어요.','와',['를','에','는']],['게코__ 귀뚜라미를 먹어요.','가',['를','에','와']],['책상 위__ 연필이 있어요.','에',['를','가','와']],['친구__ 같이 놀았어요.','와',['를','가','에']],['나는 빵__ 좋아해요.','을',['이','에','와']],['하늘__ 파래요.','이',['을','에','와']],['학교__ 집으로 왔어요.','에서',['를','가','와']]];
const TEN=[['어제 나는 공원에 ___.','갔어요',['갈 거예요','가요','가고 있어요']],['내일 우리는 소풍을 ___.','갈 거예요',['갔어요','갔었어요','다녀왔어요']],['지금 동생이 그림을 ___.','그리고 있어요',['그렸어요','그릴 거예요','그렸었어요']],['어제 비가 많이 ___.','왔어요',['올 거예요','와요','오고 있어요']],['다음 주에 할머니 댁에 ___.','갈 거예요',['갔어요','다녀왔어요','갔었어요']],['아까 게코에게 밥을 ___.','줬어요',['줄 거예요','주고 있어요','줄게요']]];
const MODQ=[['___ 꽃이 피었어요.','예쁜',['빠르게','크게','조용히']],['거북이가 ___ 걸어요.','느릿느릿',['반짝반짝','쨍쨍','펑펑']],['해가 ___ 비쳐요.','쨍쨍',['주룩주룩','느릿느릿','깡충깡충']],['아기가 ___ 잠을 자요.','새근새근',['쿵쾅쿵쾅','쨍쨍','훨훨']],['나비가 ___ 날아가요.','훨훨',['뒤뚱뒤뚱','쿵쿵','주룩주룩']],['오리가 ___ 걸어가요.','뒤뚱뒤뚱',['훨훨','반짝반짝','쨍쨍']],['___ 바람이 불어요.','시원한',['뜨겁게','천천히','작게']],['도서관에서는 ___ 말해요.','조용히',['크게','시끄럽게','빠르게']]];
const ANT2=[['부지런하다','게으르다'],['넉넉하다','부족하다'],['조용하다','시끄럽다'],['밀다','당기다'],['입다','벗다'],['채우다','비우다'],['이기다','지다'],['더하다','빼다'],['출발','도착'],['입구','출구'],['찬성','반대'],['정답','오답'],['물다','뱉다'],['늘다','줄다']];
Object.assign(KO,{
first:()=>{const w=pk(W7.filter(x=>x[0].length>1));const s=w[0][0];return{q:BIG(w[1])+'이 그림의 이름은 어떤 글자로 시작할까요?',say:'그림의 이름은 어떤 글자로 시작할까요?',o:opts(s,W7.map(x=>x[0][0]),4),a:s,ex:'"'+w[0]+'"라서 "'+s+'"로 시작해요.'}},
cho:()=>{const w=pk(W7);const c=cho(w[0]);return{q:BIG(w[1])+'이 그림의 이름은 어떤 소리로 시작할까요?',say:'그림의 이름은 어떤 소리로 시작할까요?',o:opts(c,'ㄱㄴㄷㄹㅁㅂㅅㅇㅈㅊㅋㅌㅍㅎ'.split(''),4),a:c,ex:'"'+w[0]+'"의 첫소리는 '+c+'예요.'}},
pic:()=>{const w=pk(W7);return{q:BIG(w[1])+'이 그림은 무엇일까요?',say:'이 그림은 무엇일까요?',o:opts(w[0],W7.map(x=>x[0]),4),a:w[0],ex:'"'+w[0]+'"예요.'}},
word:()=>{const w=pk(W7);return{q:'<b class="qw">'+w[0]+'</b>알맞은 그림을 골라요.',say:'글자를 읽고 알맞은 그림을 골라요.',o:opts(w[1],W7.map(x=>x[1]),4),a:w[1],big:1,ex:'"'+w[0]+'"는 '+w[1]+'예요.'}},
snd:()=>{const p=pk(SND);return{q:BIG(p[0])+p[1]+' 어떤 말로 흉내 낼까요?',say:p[1]+' 어떤 말로 흉내 낼까요?',o:opts(p[2],SND.map(x=>x[2]),4),a:p[2],ex:p[1]+' "'+p[2]+'"'}},
cls:()=>{const ks=Object.keys(CAT),k=pk(ks),ot=pk(ks.filter(x=>x!==k)),three=shuf(CAT[k]).slice(0,3),odd=pk(CAT[ot]);return{q:'<b>'+jos(k,'이','가')+'</b> <b>아닌</b> 것을 골라요.',say:jos(k,'이','가')+' 아닌 것을 골라요.',o:shuf([...three,odd]),a:odd,ex:jos(odd.split(' ')[1],'은','는')+' '+jos(ot,'이에요','예요')}},
fill:()=>{let w,i,j;for(let t=0;t<30;t++){w=pk(W7.filter(x=>x[0].length>=2));i=Math.floor(Math.random()*w[0].length);j=HJ(w[0][i]);if(JUNGV.includes(j[1]))break}const a=w[0][i],o=[a];shuf(JUNGV).forEach(v=>{const c=HC(j[0],v,j[2]);if(o.length<4&&!o.includes(c))o.push(c)});const shown=w[0].split('').map((c,k)=>k===i?'□':c).join('');return{q:BIG(w[1])+'빈칸에 알맞은 글자는?<br><b class="qsn">'+shown+'</b>',say:'그림을 보고 빈칸에 알맞은 글자를 골라요.',o:shuf(o),a,ex:'"'+w[0]+'"예요.'}},
comb:()=>{const w=pk(ONE),j=HJ(w),pp=[CHO[j[0]],JUNGN[j[1]],JONGN[j[2]]].filter(Boolean);const o=[w];shuf(JONGS).forEach(v=>{const c=HC(j[0],j[1],v);if(o.length<3&&!o.includes(c))o.push(c)});shuf(JUNGV).forEach(v=>{const c=HC(j[0],v,j[2]);if(o.length<4&&!o.includes(c))o.push(c)});return{q:'글자 조각을 합치면 어떤 글자가 될까요?<br><b class="qsn">'+pp.join(' + ')+'</b>',say:'글자 조각을 합치면 어떤 글자가 될까요?',o:shuf(o),a:w,ex:pp.join(' + ')+' = '+w}},
josa:()=>{const p=pk(JOS);return{q:'빈칸에 알맞은 말을 골라요.<br><b class="qsn">'+p[0]+'</b>',say:p[0].replace('__',' 무엇 ')+' 빈칸에 알맞은 말을 골라요.',o:shuf([p[1],...p[2]]),a:p[1],ex:p[0].replace('__',p[1])}},
tense:()=>{const p=pk(TEN);return{q:'빈칸에 알맞은 말을 골라요.<br><b class="qsn">'+p[0]+'</b>',say:p[0].replace('___',' 무엇 ')+' 빈칸에 알맞은 말을 골라요.',o:shuf([p[1],...p[2]]),a:p[1],ex:p[0].replace('___',p[1])+' (어제·아까는 지난 일, 내일은 앞으로 할 일)'}},
mod:()=>{const p=pk(MODQ);return{q:'빈칸에 가장 잘 어울리는 말은?<br><b class="qsn">'+p[0]+'</b>',say:p[0].replace('___',' 무엇 ')+' 빈칸에 어울리는 말을 골라요.',o:shuf([p[1],...p[2]]),a:p[1],ex:p[0].replace('___',p[1])}},
ant:()=>{const L=(S.lv==='1'||S.lv==='7')?ANT:ANT.concat(ANT2),p=pk(L),r=Math.random()<.5,a=r?p[1]:p[0],b=r?p[0]:p[1];return{q:jos('"<b>'+b+'</b>"','과','와')+' 뜻이 반대인 말은?',say:b+'와 뜻이 반대인 말은 무엇일까요?',o:opts(a,L.flat().filter(x=>x!==b),4),a,ex:b+' ↔ '+a}},
hon:()=>{const p=pk(HON);return{q:jos('"<b>'+p[0]+'</b>"','을','를')+' 웃어른께 높여서 말하면?',say:p[0]+'을 웃어른께 높여서 말하면 무엇일까요?',o:opts(p[1],HON.map(x=>x[1]),4),a:p[1],ex:p[0]+' → '+p[1]}},
syn:()=>{const p=pk(SYN),r=Math.random()<.5,a=r?p[1]:p[0],b=r?p[0]:p[1];return{q:jos('"<b>'+b+'</b>"','과','와')+' 뜻이 비슷한 말은?',say:b+'와 뜻이 비슷한 말은 무엇일까요?',o:opts(a,SYN.flat().filter(x=>x!==b),4),a,ex:b+' ≒ '+a}},
prv:()=>{const p=pk(PRV);return{q:'속담의 뜻을 골라요.<br><b class="qsn">'+p[0]+'</b>',say:p[0]+'. 이 속담의 뜻은 무엇일까요?',o:opts(p[1],PRV.map(x=>x[1]),4),a:p[1],ex:p[0]+': '+p[1]}}});
Object.assign(KOL,{'7':['pic','word','first','cho','snd','cls'],'1':['fill','comb','sp1','ant','josa','cls','snd'],'2':['sp1','sp2','sen','ant','syn','hon','pun','spc','tense','mod','josa'],'3':['sp2','sen','syn','hon','spc','prv','tense','mod','ant']});
Object.assign(MA,{
big:()=>{const lv=S.lv,mx=lv==='7'?20:99,ns=new Set();while(ns.size<4)ns.add(RI(lv==='7'?1:10,mx));const L=[...ns],m=Math.max(...L);return{q:'가장 큰 수를 골라요.',say:'가장 큰 수를 골라요.',o:shuf(L.map(String)),a:String(m),ex:m+'이 가장 커요.'}},
seq:()=>{const st=pk([1,2,5,10,-1]),s=st>0?RI(1,40):RI(20,60);const L=[s,s+st,s+2*st,s+3*st];const k=RI(1,3),a=L[k];return numQ('빈칸에 들어갈 수는?<br><b class="qsn">'+L.map((v,i)=>i===k?'□':v).join(', ')+'</b>',a,null,(st>0?st+'씩 커져요':'1씩 작아져요')+'. 정답은 '+a+'이에요.',[1,-1,st,-st].filter(x=>x))},
odd:()=>{const ev=Math.random()<.5,ns=new Set();const t=RI(1,49)*2+(ev?0:1);ns.add(t);while(ns.size<4){const v=RI(1,99);if((v%2===0)!==ev)ns.add(v)}return{q:(ev?'짝수':'홀수')+'를 골라요.',say:(ev?'짝수':'홀수')+'를 골라요.',o:shuf([...ns].map(String)),a:String(t),ex:t+'는 '+(ev?'둘씩 짝을 지으면 남는 게 없어요.':'둘씩 짝을 지으면 하나가 남아요.')}},
a20:()=>{if(Math.random()<.6){const a=RI(5,9),b=RI(11-a,9);return numQ('<b class="qsn">'+a+' + '+b+' = □</b>',a+b,a+' 더하기 '+b+'는?','10을 먼저 만들어 봐요. '+a+' + '+(10-a)+' = 10, 남은 '+(b-10+a)+'을 더하면 '+(a+b)+'예요.')}const a=RI(11,18),b=RI(a-9,9);return numQ('<b class="qsn">'+a+' − '+b+' = □</b>',a-b,a+' 빼기 '+b+'는?')}});
Object.assign(MAL,{'7':['cnt','big','padd','psub','next','shp'],'1':['a20','a20','ten','tens','clk1','coin','wp','big','seq','odd'],'2':['a100','gugu','gugu','clk2','place','change','cm','wp','seq'],'3':['a1000','mul','div','divw','frac','time','gugu']});

/* 상식 퀴즈: 문제는 51_gk_bank.js의 GKB[나이]에서 (나이별 200문제, 매주 교체). 반은 새 문제, 반은 복습.
   S.gq.h[문제 id]=[지난번에 틀렸으면 1, 푼 순서]. 은행에서 빠진 문제 기록은 지워요(복습에서도 빠짐). */
const gkKey=t=>{let h=5381;for(let i=0;i<t.length;i++)h=(h*33+t.charCodeAt(i))|0;return(h>>>0).toString(36)};
let gkIds=null;
function gkSt(){const g=S.gq&&typeof S.gq==='object'?S.gq:(S.gq={});if(!g.h||typeof g.h!=='object')g.h={};g.n=g.n||0;g.r=g.r||0;
if(!gkIds){gkIds={};Object.values(GKB).forEach(L=>L.forEach(x=>{gkIds[x[0]]=1}))}
if(g.v!==2){const M={};Object.values(GKB).forEach(L=>L.forEach(x=>{M[gkKey(x[3])]=x[0]}));const h={};for(const k in g.h){if(gkIds[k])h[k]=g.h[k];else if(M[k])h[M[k]]=g.h[k]}g.h=h;g.v=2}
for(const k in g.h)if(!gkIds[k])delete g.h[k];return g}
function gkGen(){const P=GKB[S.lv]||GKB['1'],m=bMG,g=gkSt(),K=x=>x[0];if(!m.n)g.r++;
const A=P.filter(x=>!m.seen.includes(x[0])),NEW=A.filter(x=>!g.h[K(x)]),OLD=A.filter(x=>g.h[K(x)]),wantOld=(m.n+g.r)%2===1;let it,tag;
if(OLD.length&&(wantOld||!NEW.length)){const W=OLD.filter(x=>g.h[K(x)][0]);if(W.length){it=pk(W);tag='w'}else{it=pk(OLD.slice().sort((a,b)=>g.h[K(a)][1]-g.h[K(b)][1]).slice(0,3));tag='o'}}
else if(NEW.length){it=pk(NEW);tag='n'}else{it=pk(A.length?A:P);tag='o'}
m.seen.push(it[0]);const o=shuf([it[4],...it[5]]),tg=tag==='n'?'<span class="gktag n">✨ 새 문제</span>':'<span class="gktag">🔁 복습'+(tag==='w'?' · 지난번에 틀린 문제':'')+'</span>';
return{q:tg+BIG(it[2])+it[3],say:it[3]+(S.lv==='7'?' '+o.join(', '):''),o,a:it[4],ex:it[6],k:K(it)}}
function gkMark(k,ok){const g=gkSt();g.n++;g.h[k]=[ok?0:1,g.n];save()}

