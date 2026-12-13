import asyncio
from playwright.async_api import async_playwright
MOCK=open('/home/claude/t29.py').read().split('MOCK="""')[1].split('"""')[0]
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();errs=[]
    pg=await b.new_page(viewport={'width':390,'height':844});pg.on('pageerror',lambda e:errs.append(str(e)));await pg.add_init_script(MOCK);await pg.goto('http://localhost:8765/index.html')
    noon=await pg.evaluate("new Date(2026,11,12,12,30,0).getTime()");await pg.evaluate("v=>localStorage.setItem('__base',String(v))",noon)
    await pg.evaluate("localStorage.setItem('geckohouse.v2',JSON.stringify({at:'breed',step:'done',cards:[],album:[],journal:[]}))");await pg.reload();await pg.wait_for_timeout(300)
    await pg.click('[data-b=pickM][data-v="0"]');await pg.evaluate("(()=>{const B=__gh.S().B;B.tankN=2;__gh.save()})()");await pg.reload();await pg.wait_for_timeout(400)
    await pg.screenshot(path='/home/claude/quiz/h_phone.png',full_page=True,clip={'x':0,'y':0,'width':390,'height':1000})
    print('errs',errs);await b.close()
asyncio.run(main())
