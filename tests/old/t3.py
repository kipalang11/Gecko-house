import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); pg=await b.new_page(viewport={'width':1180,'height':860}); errs=[]
        pg.on('pageerror',lambda e:errs.append(str(e)))
        await pg.goto('file:///home/claude/gecko-house/index.html'); await pg.wait_for_timeout(400)
        await pg.screenshot(path='/home/claude/a0.png')
        await pg.fill('#inPlayer','봄이'); await pg.fill('#inName','노랑이'); await pg.click('#startBtn')
        await pg.click('[data-o="0"]'); await pg.wait_for_timeout(200); await pg.screenshot(path='/home/claude/a1.png')
        for o in ['1','0','1','1']:
            await pg.click(f'[data-o="{o}"]'); await pg.wait_for_timeout(1700)
        await pg.click('#goGame'); await pg.wait_for_timeout(300)
        await pg.screenshot(path='/home/claude/a2.png')
        # day1
        await pg.click('#bowl',force=True)
        for _ in range(3): await pg.click('[data-a=tup]')
        await pg.click('[data-a=tok]'); await pg.wait_for_timeout(2700)
        await pg.click('[data-a=watch]'); await pg.wait_for_timeout(4300); await pg.wait_for_timeout(1600)
        await pg.screenshot(path='/home/claude/a3.png')
        await pg.click('#nextBtn'); await pg.wait_for_timeout(200)
        # day2
        await pg.click('[data-a=water]'); await pg.click('[data-a=tup]'); await pg.click('[data-a=tok]'); await pg.click('[data-a=gut]'); await pg.wait_for_timeout(2700)
        await pg.click('[data-a=f1]'); await pg.click('[data-a=f2]'); await pg.click('[data-a=f3]'); await pg.wait_for_timeout(2600)
        await pg.screenshot(path='/home/claude/a4.png')
        await pg.click('[data-a=left]'); await pg.wait_for_timeout(1800); await pg.click('#nextBtn')
        # day3
        await pg.click('[data-a=water]'); await pg.click('[data-a=tok]'); await pg.click('#poop',force=True); await pg.wait_for_timeout(2700)
        await pg.click('[data-a=f1]'); await pg.click('[data-a=f2]'); await pg.click('[data-a=f3]'); await pg.wait_for_timeout(2600); await pg.click('[data-a=left]')
        await pg.click('[data-a=w1]')
        bb=await pg.query_selector('#holdBtn'); box=await bb.bounding_box()
        await pg.mouse.move(box['x']+20,box['y']+10); await pg.mouse.down(); await pg.wait_for_timeout(2700); await pg.mouse.up()
        await pg.wait_for_timeout(200); await pg.screenshot(path='/home/claude/a5.png')
        await pg.click('[data-a=w2]'); await pg.wait_for_timeout(1700)
        print(await pg.evaluate("JSON.stringify(JSON.parse(localStorage.getItem('geckohouse.v2')).journal)"))
        await pg.click('#bookBtn'); await pg.wait_for_timeout(300); await pg.screenshot(path='/home/claude/a6.png',full_page=True)
        print(errs); await b.close()
asyncio.run(main())
