import asyncio,json
from playwright.async_api import async_playwright
async def hold(pg):
    await pg.click('[data-a=w1]'); bb=await pg.query_selector('#holdBtn'); box=await bb.bounding_box()
    await pg.mouse.move(box['x']+20,box['y']+10); await pg.mouse.down(); await pg.wait_for_timeout(2700); await pg.mouse.up(); await pg.click('[data-a=w2]')
async def feed(pg):
    await pg.click('[data-a=f1]'); await pg.click('[data-a=f2]'); await pg.click('[data-a=f3]'); await pg.wait_for_timeout(2600)
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); pg=await b.new_page(viewport={'width':1180,'height':860}); errs=[]
        pg.on('pageerror',lambda e:errs.append(str(e)))
        await pg.goto('file:///home/claude/gecko-house/index.html')
        st={"player":"봄이","name":"노랑이","step":"game","q":4,"day":4,"phase":"day","done":{},"temp":29,"aff":2,"cards":["floor","heat","hides","thermo"],"album":[],"journal":[{"day":1,"m":[],"w":12},{"day":2,"m":[]},{"day":3,"m":[]}],"sprays":0,"left":False,"quiz":{},"dayCards":[],"weighed":False,"fed":False}
        await pg.evaluate("s=>localStorage.setItem('geckohouse.v2',s)",json.dumps(st)); await pg.reload(); await pg.wait_for_timeout(300)
        await pg.screenshot(path='/home/claude/b4.png')
        await pg.click('[data-a=water]'); await pg.click('[data-a=tok]')
        for _ in range(3): await pg.click('[data-a=spray]')
        await pg.wait_for_timeout(2700); await feed(pg); await pg.click('[data-a=toes]'); await pg.wait_for_timeout(1800); await pg.click('#nextBtn')
        await pg.click('[data-a=water]'); await pg.click('[data-a=tok]'); await pg.click('[data-a=qp][data-v="1"]'); await pg.click('[data-a=poop2]'); await pg.wait_for_timeout(2700)
        await feed(pg); await pg.click('[data-a=left]'); await hold(pg); await pg.wait_for_timeout(1800); await pg.click('#nextBtn')
        await pg.screenshot(path='/home/claude/b6.png')
        await pg.click('[data-a=cz][data-v="1"]')
        for _ in range(5): await pg.click('[data-a=tup]')
        await pg.click('[data-a=tok]'); await pg.click('[data-a=water]'); await pg.wait_for_timeout(2700)
        await feed(pg); await pg.click('[data-a=left]'); await pg.wait_for_timeout(1800); await pg.click('#nextBtn')
        await pg.click('[data-a=water]'); await pg.click('[data-a=tok]'); await pg.click('[data-a=weigh]'); await pg.wait_for_timeout(2700)
        await feed(pg); await pg.click('[data-a=w1]'); bb=await pg.query_selector('#holdBtn'); box=await bb.bounding_box()
        await pg.mouse.move(box['x']+20,box['y']+10); await pg.mouse.down(); await pg.wait_for_timeout(2700); await pg.mouse.up(); await pg.wait_for_timeout(300)
        await pg.screenshot(path='/home/claude/b7.png')
        await pg.click('[data-a=w2]'); await pg.wait_for_timeout(1800); await pg.screenshot(path='/home/claude/b7e.png'); await pg.click('#nextBtn'); await pg.wait_for_timeout(500)
        await pg.screenshot(path='/home/claude/cert.png')
        await pg.click('#certBook'); await pg.click('[data-tab=album]'); await pg.wait_for_timeout(300); await pg.screenshot(path='/home/claude/album.png',full_page=True)
        print(errs); await b.close()
asyncio.run(main())
