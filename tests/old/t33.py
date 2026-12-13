import asyncio
from playwright.async_api import async_playwright
U='http://localhost:8765/index.html'
MOCK=open('/home/claude/t29.py').read().split('MOCK="""')[1].split('"""')[0]
async def run(p,vw,vh):
    b=await p.chromium.launch(); ctx=await b.new_context(viewport={'width':vw,'height':vh},timezone_id='Asia/Seoul',has_touch=True); pg=await ctx.new_page(); errs=[]
    pg.on('pageerror',lambda e:errs.append(str(e))); await pg.add_init_script(MOCK); await pg.goto(U)
    noon=await pg.evaluate("new Date(2026,11,12,12,0,0).getTime()")
    await pg.evaluate("v=>localStorage.setItem('__base',String(v))",noon); await pg.reload(); await pg.wait_for_timeout(300)
    ph=await pg.evaluate("__gh.gnow()%__gh.GDAY"); H3=20*60e3; add=0 if ph>=H3 else H3-ph+6e4
    await pg.evaluate("v=>localStorage.setItem('__base',String(v))",noon+add)
    await pg.evaluate("localStorage.setItem('geckohouse.v2',JSON.stringify({at:'breed',step:'done',cards:[],album:[],journal:[]}))"); await pg.reload(); await pg.wait_for_timeout(300)
    await pg.click('[data-b=pickM][data-v="0"]'); await pg.wait_for_timeout(300)
    # open male (not first)
    await pg.locator('.rr .pic').nth(1).click(); await pg.wait_for_timeout(500)
    btn=pg.locator('[data-b=sell]')
    await btn.scroll_into_view_if_needed(); await pg.wait_for_timeout(200)
    def pos(): return pg.evaluate("[scrollY,(document.querySelector('.br')||{}).scrollTop||0,document.querySelector('[data-b=sell]').getBoundingClientRect().top|0]")
    print(vw,'before',await pos())
    await btn.click(); await pg.wait_for_timeout(300)
    print(vw,'after1',await pos(), await btn.inner_text())
    await btn.click(); await pg.wait_for_timeout(300)
    print(vw,'after2',await pg.evaluate("[scrollY,(document.querySelector('.br')||{}).scrollTop||0]"), await pg.inner_text('.bmsg'))
    print('errs',errs); await b.close()
async def main():
    async with async_playwright() as p:
        await run(p,1180,820); await run(p,390,844)
asyncio.run(main())
