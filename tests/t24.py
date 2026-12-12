import asyncio,json
from playwright.async_api import async_playwright
U='http://localhost:8765/index.html'
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); pg=await b.new_page(viewport={'width':1180,'height':820}); errs=[]
        pg.on('pageerror',lambda e:errs.append(str(e)))
        await pg.goto(U+'#h=14'); await pg.reload()
        st={"at":"home","player":"봄이","name":"노랑이","step":"cert","aff":4,"morph":"normal","cards":[],"album":[],"journal":[]}
        await pg.evaluate("s=>localStorage.setItem('geckohouse.v2',s)",json.dumps(st)); await pg.reload()
        await pg.click('#doorKid'); await pg.click('#certBreed'); await pg.wait_for_timeout(400)
        y0=await pg.evaluate("document.getElementById('scene').getBoundingClientRect().top")
        await pg.mouse.move(950,600); await pg.mouse.wheel(0,2000); await pg.wait_for_timeout(500)
        y1=await pg.evaluate("document.getElementById('scene').getBoundingClientRect().top"); ps=await pg.evaluate("document.getElementById('panel').scrollTop")
        print('pet scene top',round(y0),'->',round(y1),'panel scrolled',ps)
        await pg.screenshot(path='/home/claude/l_pet2.png')
        await pg.click('#homeBtn'); await pg.click('#doorBreed'); await pg.wait_for_timeout(300)
        if await pg.locator('[data-b=pickM]').count(): await pg.click('[data-b=pickM][data-v="0"]'); await pg.wait_for_timeout(300)
        await pg.click('.btabs [data-v=dex]'); await pg.wait_for_timeout(300)
        y0=await pg.evaluate("document.querySelector('.bsc').getBoundingClientRect().top")
        await pg.mouse.move(950,600); await pg.mouse.wheel(0,3000); await pg.wait_for_timeout(500)
        y1=await pg.evaluate("document.querySelector('.bsc').getBoundingClientRect().top"); ps=await pg.evaluate("document.querySelector('.blay .br').scrollTop")
        print('breed scene top',round(y0),'->',round(y1),'right scrolled',ps)
        await pg.screenshot(path='/home/claude/l_breed3.png')
        print('errs',errs); await b.close()
asyncio.run(main())
