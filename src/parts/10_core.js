{
const $=id=>document.getElementById(id);
const I=n=>'img/'+n+'.webp';
const KM={normal:{n:'노멀',d:'노란 몸에 까만 점',ok:1},tangerine:{n:'탠저린',d:'진한 주황빛',ok:1},albino:{n:'알비노',d:'분홍 눈, 연한 무늬',ok:1},macksnow:{n:'맥스노우',d:'하얀 몸에 까만 점',ok:1}};
const km=()=>(typeof S!=='undefined'&&S.morph)||'normal';
const G=(f,m)=>{m=m||km();if(m==='normal')return f==='hand'?I('gecko_on_hand'):I('gecko_normal_'+f);return I(f==='happy'||f==='idle'?'gecko_'+m:'gecko_'+m+'_'+f)};
const esc=s=>String(s).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const K='geckohouse.v2';
const CARDS={
floor:['바닥재','아기 게코에게는 키친타월이 안전해요. 모래처럼 흩어지는 바닥재는 먹이와 같이 삼킬 수 있어요.'],
heat:['히터는 한쪽에','히터를 한쪽에만 깔아야 따뜻한 쪽과 시원한 쪽이 생겨요. 게코는 두 곳을 오가며 몸 온도를 맞춰요.'],
hides:['은신처 3개','따뜻한 곳, 시원한 곳, 촉촉한 곳에 하나씩 숨을 곳을 만들어 줘요.'],
thermo:['온도계는 바닥에','바닥 온도를 재요. 따뜻한 쪽은 29~32℃, 시원한 쪽은 23~26℃가 좋아요.'],
night:['밤에 깨어나요','레오파드 게코는 낮에는 숨어서 자고, 해질녘부터 활발해져요.'],
settle:['적응 기간','새 집에 온 게코는 며칠 동안 만지지 말고 지켜봐 줘요.'],
water:['매일 새 물','물은 매일 새로 갈아 줘요. 몸을 담글 수 있을 만큼 넉넉한 그릇이 좋아요.'],
gut:['거트로딩','귀뚜라미에게 미리 채소를 먹이면, 그 영양이 게코에게 전해져요.'],
calcium:['칼슘 가루','먹이에 칼슘 가루를 묻혀 주면 뼈가 튼튼해져요. 아기 게코는 매일 먹어요.'],
leftover:['남은 귀뚜라미','다 먹지 않은 귀뚜라미는 꼭 치워요. 남겨 두면 게코를 괴롭힐 수 있어요.'],
hands:['손 씻기','파충류는 살모넬라균을 옮길 수 있어요. 만지기 전과 후에 꼭 손을 씻어요.'],
shed:['탈피','4~8주마다 허물을 벗어요. 끝나면 발가락에 허물이 남지 않았는지 봐요.'],
poop:['게코 똥','똥의 하얀 부분은 소변 성분이라 정상이에요. 똥은 보이면 바로 치워요.'],
tail:['꼬리는 소중해','꼬리에 영양을 저장해요. 잡으면 떨어질 수 있으니 절대 꼬리를 잡지 않아요.'],
vet:['아플 때는','먼저 온도와 먹이를 확인해요. 그래도 기운이 없으면 어른과 함께 동물병원에 가요.'],
clean:['대청소','일주일에 한 번 이상 사육장을 깨끗이 닦고, 바닥재를 새것으로 갈아 줘요.'],
health:['건강 체크','꼬리가 목만큼 통통하고 눈이 맑으면 건강해요. 몸무게를 재면 잘 크는지 알 수 있어요.'],
life:['오래 함께해요','레오파드 게코는 잘 돌보면 10~20년을 살아요. 오래 함께할 친구예요.'],
tsd:['온도로 정해지는 암수','레오파드 게코는 알을 품는 온도로 암수가 정해져요. 낮은 온도에서는 암컷, 높은 온도에서는 수컷이 많아요.'],
het:['숨은 유전자','알비노 유전자는 두 개가 모여야 겉으로 보여요. 하나만 가진 게코는 노멀처럼 보여도 아기에게 물려줄 수 있어요.'],
rehome:['분양은 책임감','아기를 낳기 전에 키울 자리와 좋은 주인을 먼저 생각해요. 교배는 많이 할수록 좋은 게 아니에요.'],
codom:['반만 보이는 유전자','맥스노우 유전자는 하나만 있어도 겉으로 보여요. 두 개가 모이면 더 하얀 슈퍼 스노우가 돼요.'],
line:['골라서 키우기','탠저린이나 하이포처럼 색이 진한 게코끼리 짝지어 주면, 아기도 세대를 거듭할수록 점점 진해져요.'],
combo:['조합 모프','여러 유전자를 한 마리에 모으면 랩터나 디아블로 블랑코 같은 특별한 모프가 돼요.'],
light:['낮과 밤','게코도 하루 리듬이 있어요. 낮에는 밝게, 밤에는 조명을 꺼서 깜깜하게 해 줘요.'],
grow:['자라는 만큼 먹어요','아기 게코는 매일, 청소년은 이틀에 한 번, 다 큰 게코는 2~3일에 한 번 먹어요.'],
morph:['모프','탠저린, 알비노처럼 색과 무늬가 다른 게코를 모프라고 해요. 모습은 달라도 돌보는 법은 똑같아요.'],
ethics:['건강한 번식','어떤 모프는 몸이 아픈 문제가 함께 생겨요. 좋은 브리더는 예쁜 것보다 건강을 먼저 생각해요.']};
const CK=Object.keys(CARDS);
const M={
water:{t:'물 갈기',ic:'bowl_clean',d:'물그릇을 눌러 새 물로 바꿔요.',card:'water'},
temp:{t:'온도 맞추기',ic:'heatmat',d:'온도계 표시가 초록 칸에 오게 히터를 조절해요.'},
gut:{t:'귀뚜라미 밥 주기',ic:'insect_box',d:'오늘 밤 먹을 귀뚜라미 통에 당근을 넣어 줘요.',card:'gut'},
poop:{t:'똥 치우기',ic:'tweezers',d:'바닥에 똥이 있어요. 집게로 치워요.'},
spray:{t:'촉촉하게 만들기',ic:'spray',d:'탈피 중이에요! 습식 은신처에 물을 3번 뿌려요.',card:'shed'},
quizpoop:{t:'똥 살펴보기',ic:'poop',d:'똥을 보면 건강을 알 수 있어요.',card:'poop'},
cause:{t:'왜 기운이 없을까?',ic:null,d:'게코가 아파 보여요. 사육장을 살펴보고 원인을 찾아요.',card:'vet'},
floor:{t:'일주일 대청소',ic:'towel',d:'키친타월에 얼룩이 생겼어요. 헌 타월을 걷고 새것을 깔아요.',card:'clean'},
weigh:{t:'몸무게 재기',ic:'scale',d:'7일 동안 얼마나 컸는지 재 봐요.',card:'health'},
watch:{t:'조용히 지켜보기',ic:null,d:'첫날 밤이에요. 만지지 말고 지켜봐요.',card:'settle'},
feed:{t:'먹이 주기',ic:'cricket',d:'귀뚜라미에 칼슘 가루를 묻혀서 줘요.',card:'calcium'},
leftover:{t:'남은 귀뚜라미 치우기',ic:'tweezers',d:'다 못 먹은 귀뚜라미가 돌아다녀요. 눌러서 치워요.',card:'leftover'},
toes:{t:'발가락 확인',ic:null,d:'허물을 다 벗었어요. 발가락에 허물이 남았는지 봐요.'},
handle:{t:'손 내밀기',ic:null,d:''}};
const HS={1:{t:'손 내밀기 1단계',d:'손을 사육장 바닥에 가만히 놓아요. 게코가 냄새를 맡으러 와요.',ok:'킁킁, 이건 무슨 냄새지?',card:'hands'},
2:{t:'손 내밀기 2단계',d:'손을 게코 옆으로 천천히 가까이 대요. 위에서 덥석 잡으면 안 돼요.',ok:'조금 익숙해졌어요!',card:'tail'},
3:{t:'손 내밀기 3단계',d:'손바닥을 펴고 기다려요. 게코가 스스로 올라오게 해요.',ok:'손이 따뜻해요!',card:'life'}};
const DAYS=[null,
{temp:26,day:['water','temp'],night:['watch'],sd:'입양 첫날이에요! 게코가 낮잠 자는 동안 새 집을 편안하게 만들어 줘요.',sn:'밤이 되자 게코가 깨어 새 집을 둘러봐요. 첫날은 낯설어서 잘 안 먹어요. 오늘은 조용히 지켜봐요.',ph:['surprised','새 집이 신기해요']},
{temp:28,day:['water','temp','gut'],night:['feed','leftover'],sd:'오늘 밤엔 첫 먹이를 줘요. 귀뚜라미에게 먼저 밥을 줘요.',sn:'배고픈 게코가 깨어났어요. 첫 귀뚜라미를 줘 볼까요?',ph:['joy','첫 귀뚜라미 냠냠']},
{temp:30,day:['water','temp','poop'],night:['feed','leftover','handle'],hs:1,sd:'사육장 바닥에 똥이 있어요. 오늘 밤엔 처음으로 손을 보여 줘요.',sn:'손을 내밀기 전에 꼭 손을 씻어요.',ph:['happy','처음 본 손이 궁금해요']},
{temp:29,day:['water','temp','spray'],night:['feed','toes'],sd:'게코 몸이 허옇게 변했어요. 탈피를 시작했어요!',sn:'허물을 다 벗었어요! 반짝반짝 새 옷이에요.',ph:['shedding','허물 벗는 중']},
{temp:31,day:['water','temp','quizpoop'],night:['feed','leftover','handle'],hs:2,sd:'똥을 보면 건강을 알 수 있어요. 오늘은 똥을 살펴봐요.',sn:'오늘은 손을 조금 더 가까이 대 볼 거예요.',ph:['hungry','밥 기다리는 중']},
{temp:24,day:['cause','temp','water'],night:['feed','leftover'],sd:'게코가 기운이 없어요. 무슨 일일까요?',sn:'따뜻해지니 다시 기운이 나요. 밥도 잘 먹을까요?',ph:['sick','아팠다가 다시 힘을 냈어요']},
{temp:30,day:['water','temp','floor','weigh'],night:['feed','handle'],hs:3,sd:'마지막 날이에요! 얼마나 컸는지 몸무게를 재 봐요.',sn:'드디어 손 위에 올려 볼 시간이에요.',ph:['hand','내 손 위에 올라왔어요!']}];
const Q=[
{q:'사육장 바닥에 무엇을 깔까요?',o:[{l:'모래',img:['sand']},{l:'키친타월',img:['towel'],ok:1}],no:'모래는 먹이랑 같이 삼킬 수 있어요. 아기 게코에게는 위험해요!',card:'floor'},
{q:'히터는 어디에 깔까요?',o:[{l:'사육장 한쪽에만',heat:50,ok:1},{l:'바닥 전체에',heat:100}],no:'바닥이 전부 따뜻하면 게코가 쉬러 갈 시원한 곳이 없어요.',card:'heat'},
{q:'은신처는 몇 개 놓을까요?',o:[{l:'1개',img:['hide_log']},{l:'3개 (따뜻한 곳, 시원한 곳, 촉촉한 곳)',img:['hide_log','hide_rock','hide_humid'],ok:1}],no:'하나뿐이면 따뜻한 곳이나 시원한 곳 한쪽에만 숨을 수 있어요.',card:'hides'},
{q:'온도계는 어디에 둘까요?',o:[{l:'벽 높은 곳',th:'top:8%'},{l:'바닥 가까이',th:'bottom:6%',ok:1}],no:'게코는 바닥에서 지내요. 바닥 온도를 재야 해요.',card:'thermo'}];
const fresh=()=>({at:'home',player:'',name:'',step:'start',q:0,day:1,phase:'day',done:{},temp:26,aff:0,cards:[],album:[],journal:[],sprays:0,left:false,quiz:{},dayCards:[],weighed:false,fed:false});
let S=fresh();
try{const s=JSON.parse(localStorage.getItem(K)||'null');if(s&&s.step)S=Object.assign(fresh(),s)}catch(e){}
var booting=1;
const save=()=>{if(!booting)S.savedAt=Date.now();try{localStorage.setItem(K,JSON.stringify(S))}catch(e){}if(typeof cloudPush==='function')cloudPush()};
let flash=null,flashT=0,feedStep=0,H={w1:0,hold:0},watching=0,watchT=0,tab='cards',inBook=0,qfb=null;
const zone=t=>t<29?(t<27?'bad':'warn'):t>32?(t>33?'bad':'warn'):'ok';
const D=()=>DAYS[S.day];
const nm=()=>esc(S.name||'게코');
function view(){
if(S.at==='home')S.at=['start','setup','game','cert'].includes(S.step)?'kid':'breed';const kid=S.at==='kid';
if(S.at==='home')S.at=['start','setup','game','cert'].includes(S.step)?'kid':'breed';
const lk=lockNow();if(lk)inBook=0;
const v=lk?'vLock':inBook?'vBook':S.at==='home'?'vHome':S.at==='breed'?'vBreed':{start:'vStart',setup:'vSetup',game:'vGame',cert:'vCert',pet:'vGame'}[S.step];
['vLock','vHome','vStart','vSetup','vGame','vBook','vCert','vBreed'].forEach(id=>$(id).classList.toggle('hide',id!==v));
const sc=kid&&!lk&&!inBook&&(S.step==='game'||S.step==='pet');
$('days').classList.toggle('hide',!sc);$('pill').classList.toggle('hide',!sc);
$('bookBtn').classList.toggle('hide',S.at==='home'||lk||(kid&&S.step==='start')||inBook);
$('homeBtn').classList.add('hide');
$('bookBtn').innerHTML='기록장<span class="lg"> · 카드</span> '+S.cards.length+'/'+CK.length;
$('sub').textContent=lk?'쿨쿨 잠자는 시간':S.at==='breed'?'브리더 · 게코를 키우고 새 모프를 모아요':S.at==='home'||!S.name?'레오파드 게코 키우기':S.step==='pet'?S.name+'와 함께 사는 중':S.name+'와 함께하는 7일';
if(lk){$('lockImg').src=G('sleeping');$('days').classList.add('hide');$('pill').classList.add('hide')}else if(inBook)book();else if(S.at==='home')home();else if(S.at==='breed')renderBreed();else if(S.step==='setup')setup();else if(S.step==='game'||S.step==='pet')draw();else if(S.step==='cert')cert();
}
function home(){const n=S.name||'게코';
$('kidSub').textContent=lockNow()?'쿨쿨 잠자는 시간 · 아침 7시에 만나요':S.step==='pet'?n+'가 기다려요 · 함께한 지 '+pday()+'일':S.step==='cert'?'수료증을 받았어요! 이제 '+n+'랑 계속 살아요':S.step==='game'?n+'와 '+S.day+'일차 이어서 하기':S.step==='setup'?'사육장 준비 이어서 하기':'새 친구를 데려와 직접 돌봐요';
$('doorKid').firstElementChild.src=G('idle');$('breedSub').textContent=S.B?'도감 '+S.B.dex.length+' / '+MK.length+' · 코인 '+S.B.coins:'유전자를 조합해 여러 모프를 모아요'}
function toast(t){const e=$('toast');e.textContent=t;e.classList.add('on');clearTimeout(toast.t);toast.t=setTimeout(()=>e.classList.remove('on'),2200)}
function give(k){if(!k||S.cards.includes(k))return;S.cards.push(k);S.dayCards.push(k);save();if(S.at==='kid'&&(S.step==='game'||S.step==='pet'))toast('지식 카드 얻음: '+CARDS[k][0]);else if(S.at==='breed')bmsg+='<br>지식 카드 「'+CARDS[k][0]+'」를 얻었어요!'}
function say(f,m,ms){flash={f,m};clearTimeout(flashT);flashT=setTimeout(()=>{flash=null;draw()},ms||2400);draw()}
