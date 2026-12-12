import asyncio,json,re
from playwright.async_api import async_playwright
U='http://localhost:8766/index.html'
VER={'v':None}
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); ctx=await b.new_context(viewport={'width':390,'height':844})
        async def fs(route): await route.fulfill(status=404,body='{}')
        await ctx.route('**/firestore.googleapis.com/**',fs)
        async def ver(route):
            if VER['v']: await route.fulfill(status=200,content_type='application/json',body=json.dumps({'v':VER['v']}))
            else: await route.continue_()
        await ctx.route('**/version.json*',ver)
        pg=await ctx.new_page(); errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)))
        await pg.goto(U); await pg.wait_for_timeout(600); print('same ver url', pg.url, 'bar', await pg.locator('.verbar').count())
        VER['v']='99.99 99:99'
        await pg.evaluate("document.dispatchEvent(new Event('visibilitychange'))"); await pg.wait_for_timeout(600)
        print('bar shown', await pg.locator('.verbar').count())
        await pg.screenshot(path='/home/claude/verbar.png')
        await pg.click('.verbar button'); await pg.wait_for_timeout(1500); print('after click url', pg.url)
        # fresh boot with mismatch -> auto redirect once
        pg2=await ctx.new_page(); await pg2.goto(U); await pg2.wait_for_timeout(1500); print('boot url', pg2.url)
        print('errs',errs); await b.close()
asyncio.run(main())
