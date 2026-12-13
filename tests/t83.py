import asyncio
from playwright.async_api import async_playwright
MOCK=open('/home/claude/t29.py').read().split('MOCK="""')[1].split('"""')[0]
ok=[]
def check(n,c): ok.append(bool(c)); print(('PASS ' if c else 'FAIL ')+n)
NEW=['hide','bowl','hammock','vine','mush','castle']
async def tv(pg):
  await pg.evaluate("[...document.querySelectorAll('[data-b=tab]')].find(b=>b.textContent.includes('현황')).click()");await pg.wait_for_timeout(250)
  t=await pg.inner_text('.lsum');await pg.evaluate("[...document.querySelectorAll('[data-b=tab]')].find(b=>b.textContent.includes('가게')).click()");await pg.wait_for_timeout(250);return t
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();errs=[]
    pg=await b.new_page(viewport={'width':1194,'height':834});pg.on('pageerror',lambda e:errs.append(str(e)));await pg.add_init_script(MOCK);await pg.goto('http://localhost:8765/index.html')
    await pg.evaluate("localStorage.setItem('geckohouse.v2',JSON.stringify({at:'breed',step:'done',cards:[],album:[],journal:[]}))");await pg.reload();await pg.wait_for_timeout(300)
    await pg.click('[data-b=pickM][data-v="0"]');await pg.wait_for_timeout(200)
    await pg.evaluate("()=>{__gh.S().B.coins=5000;__gh.save()}");await pg.reload();await pg.wait_for_timeout(300)
    v0=await tv(pg)
    await pg.evaluate("[...document.querySelectorAll('[data-b=tab]')].find(b=>b.textContent.includes('가게')).click()");await pg.wait_for_timeout(300)
    check('가게에 소품 6개',await pg.locator('#breedBody [data-b=buyI]').evaluate_all("bs=>"+str(NEW)+".every(k=>bs.some(b=>b.dataset.v===k))"))
    await pg.locator('.box:has(h3:text-matches("꾸미기 소품"))').screenshot(path='/home/claude/quiz/deco_store.png')
    for k in NEW:
      await pg.click(f'[data-b=buyI][data-v={k}]');await pg.wait_for_timeout(150)
    msg=await pg.inner_text('#breedBody .bmsg');print(' ',msg)
    check('을/를 맞게',"미니 성을 샀어요" in msg)
    eq=await pg.evaluate("JSON.stringify(__gh.S().B.tanks?__gh.S().B.tanks[0].eq:{})");print(' ',eq)
    v1=await tv(pg);print(" ",v0,v1);check('가치 그대로',v0==v1)
    for big in [0,1]:
      await pg.evaluate(f"()=>{{const T=__gh.S().B.tanks[0];T.eq.plant=1;T.eq.wood=1;T.eq.stone=1;T.eq.big={big};__gh.save()}}");await pg.reload();await pg.wait_for_timeout(500)
      n=await pg.evaluate(f"{NEW}.filter(k=>document.querySelector('#breedBody .bsc img[src*=\"item_'+k+'\"]')).length")
      check(f'사육장에 6개 보임 big={big}',n==6)
      await pg.locator('#breedBody .bsc').screenshot(path=f'/home/claude/quiz/deco_tank{big}.png')
      await pg.evaluate("document.querySelector('[data-b=bedit]').click()");await pg.wait_for_timeout(300)
      mv=await pg.evaluate(f"{NEW}.filter(k=>document.querySelector('#breedBody .mv[data-k='+k+']')).length");check(f'6개 모두 옮기기 가능 big={big}',mv==6)
      el=pg.locator('.mv[data-k=castle]');bb=await el.bounding_box();x,y=bb['x']+bb['width']/2,bb['y']+bb['height']/2
      await pg.mouse.move(x,y);await pg.mouse.down();await pg.mouse.move(x-60,y+40,steps=6);await pg.mouse.up();await pg.wait_for_timeout(200)
      check(f'성 옮겨짐 big={big}',await pg.evaluate("!!(__gh.S().B.tanks[0].pos||{}).castle"))
      await pg.evaluate("document.querySelector('[data-b=bedit]').click()");await pg.wait_for_timeout(200)
    print('errs',errs);check('에러 없음',not errs);print('RESULT',sum(ok),'/',len(ok));await b.close()
asyncio.run(main())
