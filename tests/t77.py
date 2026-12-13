import asyncio
from playwright.async_api import async_playwright
MOCK=open('/home/claude/t29.py').read().split('MOCK="""')[1].split('"""')[0]
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();errs=[]
    for W,H,scheme,tag in [(1194,834,'dark','ipad_dark'),(390,844,'light','phone_light'),(390,844,'dark','phone_dark')]:
      ctx=await b.new_context(viewport={'width':W,'height':H},color_scheme=scheme);pg=await ctx.new_page();pg.on('pageerror',lambda e:errs.append(str(e)))
      await pg.add_init_script(MOCK);await pg.goto('http://localhost:8765/index.html')
      await pg.evaluate("localStorage.setItem('geckohouse.v2',JSON.stringify({at:'breed',step:'done',cards:[],album:[],journal:[]}))");await pg.reload();await pg.wait_for_timeout(300)
      await pg.click('[data-b=pickM][data-v="0"]');await pg.wait_for_timeout(300)
      await pg.evaluate("[...document.querySelectorAll('[data-b=tab]')].find(b=>b.textContent.includes('입양')).click()");await pg.wait_for_timeout(500)
      box=await pg.locator('#breedBody .box',has_text='입양 센터').bounding_box()
      await pg.locator('.gc.rec').screenshot(path=f'/home/claude/quiz/rec_{tag}.png')
      ov=await pg.evaluate("(()=>{const c=document.querySelector('.gc.rec');if(!c)return'none';const r=c.getBoundingClientRect();return [...c.querySelectorAll('*')].filter(e=>e.getBoundingClientRect().right>r.right+1).length})()")
      print(tag,'overflowing children:',ov)
      await ctx.close()
    print('errs',errs);await b.close()
asyncio.run(main())
