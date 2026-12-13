import asyncio
from playwright.async_api import async_playwright
MOCK=open('/home/claude/t29.py').read().split('MOCK="""')[1].split('"""')[0]
ok=[]
def check(n,c): ok.append(bool(c)); print(('PASS ' if c else 'FAIL ')+n)
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();errs=[]
    for big in (0,1):
      for W,H in [(1194,834),(390,844)]:
        pg=await b.new_page(viewport={'width':W,'height':H});pg.on('pageerror',lambda e:errs.append(str(e)));await pg.add_init_script(MOCK);await pg.goto('http://localhost:8765/index.html')
        night=await pg.evaluate("new Date(2026,11,12,12,30,0).getTime()");await pg.evaluate("v=>localStorage.setItem('__base',String(v))",night)
        await pg.evaluate("localStorage.setItem('geckohouse.v2',JSON.stringify({at:'breed',step:'done',cards:[],album:[],journal:[]}))");await pg.reload();await pg.wait_for_timeout(300)
        await pg.click('[data-b=pickM][data-v="0"]');await pg.wait_for_timeout(200)
        await pg.evaluate("b=>{const S=__gh.S();for(let i=0;i<4;i++)S.B.geckos.push(Object.assign({},S.B.geckos[1],{id:950+i,name:'추가'+i,tank:0}));S.B.tanks[0].eq=b?{big:1}:{};__gh.save()}",big);await pg.reload();await pg.wait_for_timeout(400)
        # sample many animation phases: pause animations at times and measure gecko boxes vs glass edges
        worst=await pg.evaluate("""async()=>{const sc=document.querySelector('#breedBody .bsc'),R=sc.getBoundingClientRect(),G=window.GEOS?null:null;let w=0;
          const gs=[...sc.querySelectorAll('.bgk.walk')];if(!gs.length)return 'nowalk';
          for(let f=0;f<=1;f+=.04){for(const g of gs){g.getAnimations().forEach(a=>{a.pause();const d=a.effect.getComputedTiming().duration;a.currentTime=d*f})}
            await new Promise(r=>requestAnimationFrame(r));
            for(const g of gs){const im=g.querySelector('img'),r=im.getBoundingClientRect();const x0=sc.classList.contains('bigtk')?4:10,x1=sc.classList.contains('bigtk')?96:90;w=Math.min(w,(r.left-R.left)/R.width*100-x0+2,x1+2-(r.right-R.left)/R.width*100)}}
          return w}""")
        check(f'{"넓은" if big else "기본"} {W}px: 걸어도 유리 안 (가장 바깥 {worst if isinstance(worst,str) else round(worst,1)}%)',isinstance(worst,(int,float)) and worst>-1)
        await pg.close()
    print('errs',errs);print('RESULT',sum(ok),'/',len(ok));await b.close()
asyncio.run(main())
