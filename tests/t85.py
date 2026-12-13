import asyncio, sys
from playwright.async_api import async_playwright
MOCK=open('/home/claude/t29.py').read().split('MOCK="""')[1].split('"""')[0]
ok=[]
def check(n,c): ok.append(bool(c)); print(('PASS ' if c else 'FAIL ')+n)
DUR=int(sys.argv[1]) if len(sys.argv)>1 else 26
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();errs=[]
    for big,(W,H) in [(0,(1194,834)),(1,(390,844))]:
      pg=await b.new_page(viewport={'width':W,'height':H});pg.on('pageerror',lambda e:errs.append(str(e)));await pg.add_init_script(MOCK);await pg.goto('http://localhost:8765/index.html')
      night=await pg.evaluate("new Date(2026,11,12,12,30,0).getTime()");await pg.evaluate("v=>localStorage.setItem('__base',String(v))",night)
      await pg.evaluate("localStorage.setItem('geckohouse.v2',JSON.stringify({at:'breed',step:'done',cards:[],album:[],journal:[]}))");await pg.reload();await pg.wait_for_timeout(300)
      await pg.click('[data-b=pickM][data-v="0"]');await pg.wait_for_timeout(200)
      await pg.evaluate("b=>{const S=__gh.S();for(let i=0;i<2;i++)S.B.geckos.push(Object.assign({},S.B.geckos[1],{id:950+i,name:'추가'+i,tank:0,fedG:__gh.gnow()}));S.B.geckos.forEach(g=>g.fedG=__gh.gnow());S.B.tanks[0].eq=Object.assign({castle:1,bowl:1,stone:1,wood:1,mush:1},b?{big:1}:{});__gh.save()}",big);await pg.reload();await pg.wait_for_timeout(500)
      n=await pg.locator('.bsc .bgk.rm').count();check(f'big={big}: 밤에 움직이는 게코 {n}마리',n>=3)
      await pg.evaluate("""()=>{window.__seen={};window.__worst=99;window.__fx={};const sc=document.querySelector('#breedBody .bsc');const big=sc.classList.contains('bigtk'),x0=big?4.5:11.5,x1=big?96:89;
        window.__iv=setInterval(()=>{const sc=document.querySelector('#breedBody .bsc');if(!sc)return;const R=sc.getBoundingClientRect();if(!R.width)return;document.querySelectorAll('.bsc .bgk.rm').forEach(g=>{g.classList.forEach(c=>{if(/^(wk|hid|drink|bask|meet|fl)$|^tk-/.test(c))__seen[c]=(__seen[c]||0)+1});
          const r=g.getBoundingClientRect();window.__worst=Math.min(__worst,(r.left-R.left)/R.width*100-x0+1.5,x1+1.5-(r.right-R.left)/R.width*100)});
          document.querySelectorAll('.bsc .rmfx').forEach(f=>__fx[f.textContent]=1)},200)}""")
      # mid-way: re-render must not jump
      await pg.wait_for_timeout(5000)
      jump=await pg.evaluate("""()=>{const p=()=>[...document.querySelectorAll('.bsc .bgk.rm')].map(g=>{const r=g.getBoundingClientRect();return[g.dataset.v,r.left,r.top]});const a=p();renderBreed();const b=p();let m=0;a.forEach(([v,x,y])=>{const q=b.find(e=>e[0]===v);if(q)m=Math.max(m,Math.abs(q[1]-x),Math.abs(q[2]-y))});return m}""")
      check(f'big={big}: 다시 그려도 제자리 (최대 {jump:.1f}px)',jump<8)
      if big==0: await pg.locator('#breedBody .bsc').screenshot(path='/home/claude/quiz/roam_a.png')
      await pg.wait_for_timeout(DUR*1000)
      seen=await pg.evaluate("__seen");fx=await pg.evaluate("Object.keys(__fx)");worst=await pg.evaluate("__worst");print('  seen',seen);print('  fx',fx)
      check(f'big={big}: 걸어 다님',seen.get('wk',0)>5)
      check(f'big={big}: 유리 안 (가장 바깥 {worst:.1f}%)',worst>-0.5)
      tricks=[k for k in seen if k.startswith('tk-')]+(['look'] if '두리번' in fx else [])
      check(f'big={big}: 귀여운 동작 {len(tricks)}가지',len(tricks)>=1)
      check(f'big={big}: 용품 쓰기 또는 만나기',any(k in seen for k in ('hid','drink','bask','meet')))
      # feeding freezes
      await pg.evaluate("__t=0");await pg.evaluate("BA.bfeed&&BA.bfeed()") if False else None
      await pg.evaluate("()=>{const S=__gh.S();S.B.geckos.forEach(g=>g.fedG=__gh.gnow()-__gh.GDAY*3);__gh.save();renderBreed()}");await pg.wait_for_timeout(300);await pg.evaluate("document.querySelector('[data-b=bhunt]').click()");await pg.wait_for_timeout(300)
      fr=await pg.evaluate("""async()=>{await new Promise(r=>setTimeout(r,500));const p=()=>[...document.querySelectorAll('.bsc .bgk.rm')].map(g=>{const r=g.getBoundingClientRect();return r.left+r.top});const a=p();await new Promise(r=>setTimeout(r,1500));const b=p();return Math.max(...a.map((x,i)=>Math.abs(x-b[i])))}""")
      check(f'big={big}: 먹이 줄 땐 멈춤 ({fr:.1f}px)',fr<3)
      await pg.close()
    # day: no rm, toss/twitch only
    pg=await b.new_page(viewport={'width':1194,'height':834});pg.on('pageerror',lambda e:errs.append(str(e)));await pg.add_init_script(MOCK);await pg.goto('http://localhost:8765/index.html')
    day=await pg.evaluate("new Date(2026,11,12,12,5,0).getTime()");await pg.evaluate("v=>localStorage.setItem('__base',String(v))",day)
    await pg.evaluate("localStorage.setItem('geckohouse.v2',JSON.stringify({at:'breed',step:'done',cards:[],album:[],journal:[]}))");await pg.reload();await pg.wait_for_timeout(300)
    await pg.click('[data-b=pickM][data-v="0"]');await pg.wait_for_timeout(400)
    d=await pg.evaluate("[document.querySelectorAll('.bsc .bgk.day').length,document.querySelectorAll('.bsc .bgk.rm').length]");check(f'낮: 자는 게코는 안 걸어요 {d}',d[0]>0 and d[1]==0)
    dd=await pg.evaluate("(()=>{const d={};for(let i=0;i<400;i++){rmTick();document.querySelectorAll('.bsc .bgk.day').forEach(g=>g.classList.forEach(c=>{if(c==='toss'||c==='twitch')d[c]=1}))}return Object.keys(d)})()");print('  day',dd);check('낮: 가끔 뒤척임',len(dd)>=1)
    print('errs',errs);check('에러 없음',not errs);print('RESULT',sum(ok),'/',len(ok));await b.close()
asyncio.run(main())
