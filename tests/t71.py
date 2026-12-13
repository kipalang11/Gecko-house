import asyncio
from playwright.async_api import async_playwright
MOCK=open('/home/claude/t29.py').read().split('MOCK="""')[1].split('"""')[0]
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();errs=[]
    for W,H,tag in [(390,844,'phone'),(1194,834,'ipad')]:
      pg=await b.new_page(viewport={'width':W,'height':H});pg.on('pageerror',lambda e:errs.append(str(e)));await pg.add_init_script(MOCK);await pg.goto('http://localhost:8765/index.html')
      noon=await pg.evaluate("new Date(2026,11,12,12,30,0).getTime()");await pg.evaluate("v=>localStorage.setItem('__base',String(v))",noon)
      await pg.evaluate("localStorage.setItem('geckohouse.v2',JSON.stringify({at:'breed',step:'done',cards:[],album:[],journal:[]}))");await pg.reload();await pg.wait_for_timeout(300)
      await pg.click('[data-b=pickM][data-v="0"]');await pg.wait_for_timeout(300)
      await pg.evaluate("()=>{const S=__gh.S();for(let i=0;i<3;i++)S.B.geckos.push(Object.assign({},S.B.geckos[0],{id:900+i,name:'추가'+i,tank:0}));__gh.save()}");await pg.reload();await pg.wait_for_timeout(300)
      for big in (0,1):
        await pg.evaluate("b=>{const T=__gh.S().B.tanks[0];T.eq=b?{big:1,thermo:1,moss:1}:{thermo:1,moss:1};T.poop=3;T.floorG=__gh.gnow()-6*__gh.GDAY;__gh.save()}",big);await pg.reload();await pg.wait_for_timeout(500)
        sc=pg.locator('#breedBody .bsc');await sc.scroll_into_view_if_needed();await sc.screenshot(path=f'/home/claude/quiz/g_{tag}_{big}.png')
    print('errs',errs);await b.close()
asyncio.run(main())
