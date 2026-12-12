import asyncio,json,copy
from playwright.async_api import async_playwright
U='http://localhost:8765/index.html#fast'
MOCK="""(()=>{const D=Date;const base=+(localStorage.getItem('__base')||0);const off=base?base-D.now():0;
class R extends D{constructor(...a){if(a.length)super(...a);else super(D.now()+off)}static now(){return D.now()+off}};window.Date=R})()"""
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); ctx=await b.new_context(viewport={'width':390,'height':844},timezone_id='Asia/Seoul'); pg=await ctx.new_page(); errs=[]
        pg.on('pageerror',lambda e:errs.append(str(e))); await pg.add_init_script(MOCK)
        await pg.goto(U); noon=await pg.evaluate("new Date(2026,11,12,12,0,0).getTime()")
        await pg.evaluate("v=>localStorage.setItem('__base',String(v))",noon); await pg.reload()
        ph=await pg.evaluate("__gh.gnow()%__gh.GDAY"); H3=20*60e3; add=0 if ph>=H3 else H3-ph+6e4
        await pg.evaluate("v=>localStorage.setItem('__base',String(v))",noon+add); await pg.reload()
        await pg.evaluate("(()=>{let s=JSON.parse(localStorage.getItem('geckohouse.v2')||'{}');if(s.step!=='done'||s.at!=='breed'){s=Object.assign(s,{at:'breed',step:'done',cards:s.cards||[],album:s.album||[],journal:s.journal||[]});localStorage.setItem('geckohouse.v2',JSON.stringify(s))}})()"); await pg.reload(); await pg.wait_for_timeout(300); await pg.click('[data-b=pickM][data-v="0"]'); await pg.wait_for_timeout(300)
        # make hungry + dirty
        await pg.evaluate("(()=>{const S=__gh.S();S.B.geckos.forEach(g=>g.fedG=__gh.gnow()-__gh.GDAY*3);S.B.tanks=[{poop:2,poopG:__gh.gnow()+9e9,waterDay:-1,tempDay:-1,temp:27,tday:Math.floor(__gh.gnow()/__gh.GDAY),floorG:__gh.gnow()}];__gh.save()})()")
        await pg.click('.btabs [data-v=pair]'); await pg.click('.btabs [data-v=room]'); await pg.wait_for_timeout(300)
        await pg.screenshot(path='/home/claude/c1.png',full_page=True)
        print('chores:', (await pg.inner_text('.chores'))[:120].replace('\n',' | '))
        await pg.click('.chores [data-b=bwater]'); await pg.wait_for_timeout(200)
        for _ in range(3): await pg.click('[data-b=btu]'); await pg.wait_for_timeout(100)
        await pg.click('[data-b=bto]'); await pg.wait_for_timeout(200)
        await pg.locator('.bsc [data-b=bpoop]').first.dispatch_event('click'); await pg.wait_for_timeout(200)
        await pg.click('.chores [data-b=bpoop]'); await pg.wait_for_timeout(200)
        await pg.click('[data-b=bcal]'); await pg.wait_for_timeout(200); await pg.click('.chores [data-b=bhunt]'); await pg.wait_for_timeout(400)
        n=await pg.locator('.bgk.feed').count(); print('feedable',n)
        for i in range(n):
            if not await pg.locator('.bgk.feed').count(): break
            await pg.locator('.bgk.feed').nth(i).dispatch_event('click'); await pg.wait_for_timeout(350)
        if await pg.locator('[data-b=bhstop]').count(): await pg.click('[data-b=bhstop]')
        await pg.wait_for_timeout(900)
        print('after:', (await pg.inner_text('.chores'))[:80].replace('\n',' | '), '| msg', (await pg.inner_text('.bmsg'))[:40])
        await pg.locator('.bgk').first.dispatch_event('click'); await pg.wait_for_timeout(300)
        await pg.click('[data-b=bhand]'); await pg.wait_for_timeout(300); await pg.click('#mgov [data-m=close]'); await pg.wait_for_timeout(200)
        if not await pg.locator('#detBox').count(): await pg.locator('.bgk').first.dispatch_event('click'); await pg.wait_for_timeout(300)
        await pg.click('[data-b=bweigh]'); await pg.wait_for_timeout(300); await pg.click('#mgov [data-m=close]'); await pg.wait_for_timeout(200)
        if not await pg.locator('#detBox').count(): await pg.locator('.bgk').first.dispatch_event('click'); await pg.wait_for_timeout(300)
        print('price:', (await pg.inner_text('.pbox'))[:150].replace('\n',' | '))
        await pg.screenshot(path='/home/claude/c3.png',full_page=True)
        # pairing & hatch with overlay
        await pg.click('.btabs [data-v=pair]'); await pg.click('[data-b=pair]'); await pg.wait_for_timeout(2500)
        await pg.click('[data-b=temp][data-v="29"]'); await pg.click('.btabs [data-v=inc]')
        for i in range(60):
            if await pg.locator('[data-b=hatch]').count(): break
            await pg.wait_for_timeout(1000)
        await pg.click('[data-b=hatch]'); await pg.wait_for_timeout(2800)
        await pg.screenshot(path='/home/claude/c4.png')
        print('overlay', await pg.locator('.hatchov').count())
        await pg.fill('#hnm','꼬마'); await pg.click('[data-b=hname]'); await pg.wait_for_timeout(300); await pg.click('[data-b=hclose]'); await pg.wait_for_timeout(300)
        print('named', await pg.evaluate("__gh.S().B.geckos.map(g=>g.name).join(',')"), 'overlay', await pg.locator('.hatchov').count())
        print('errs',errs); await b.close()
asyncio.run(main())
