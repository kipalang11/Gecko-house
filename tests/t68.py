import asyncio
from playwright.async_api import async_playwright
U='http://localhost:8765/index.html'
MOCK=open('/home/claude/t29.py').read().split('MOCK="""')[1].split('"""')[0]
async def run(b,w,h,tag,errs):
    pg=await b.new_page(viewport={'width':w,'height':h},has_touch=False); pg.on('pageerror',lambda e:errs.append(str(e)))
    await pg.add_init_script(MOCK); await pg.goto(U)
    noon=await pg.evaluate("new Date(2026,11,12,12,30,0).getTime()")
    await pg.evaluate("v=>localStorage.setItem('__base',String(v))",noon)
    await pg.evaluate("localStorage.setItem('geckohouse.v2',JSON.stringify({at:'breed',step:'done',cards:[],album:[],journal:[]}))"); await pg.reload(); await pg.wait_for_timeout(300)
    await pg.click('[data-b=pickM][data-v="0"]'); await pg.wait_for_timeout(300)
    await pg.evaluate("(()=>{const B=__gh.S().B;B.tankN=2;__gh.save()})()");await pg.reload();await pg.wait_for_timeout(400)
    sc=pg.locator('#breedBody .bsc'); await sc.scroll_into_view_if_needed()
    await sc.screenshot(path=f'/home/claude/quiz/m_norm_{tag}.png')
    # thermometer tap
    await pg.click('#breedBody .tmeter',force=True); await pg.wait_for_timeout(500)
    msg=await pg.inner_text('#breedBody .bmsg'); print(tag,'temp msg:',msg)
    # edit mode
    await pg.click('#breedBody [data-b=bedit]'); await pg.wait_for_timeout(300)
    await sc.screenshot(path=f'/home/claude/quiz/m_edit_{tag}.png')
    bb=await pg.locator('#breedBody .bsc [data-k=h0]').bounding_box()
    x,y=bb['x']+bb['width']/2,bb['y']+bb['height']/2
    await pg.mouse.move(x,y);await pg.mouse.down();await pg.mouse.move(x+80,y-60,steps=8);await pg.mouse.up();await pg.wait_for_timeout(200)
    bb=await pg.locator('#breedBody .bsc [data-k=tm]').bounding_box()
    x,y=bb['x']+bb['width']/2,bb['y']+bb['height']/2
    await pg.mouse.move(x,y);await pg.mouse.down();await pg.mouse.move(x-int(w*.5),y+40,steps=8);await pg.mouse.up();await pg.wait_for_timeout(200)
    pos=await pg.evaluate("JSON.stringify(__gh.S().B.tanks[0].pos)"); print(tag,'pos',pos)
    await pg.click('#breedBody .edbar .main'); await pg.wait_for_timeout(300)
    await pg.reload(); await pg.wait_for_timeout(400)
    st=await pg.get_attribute('#breedBody .bsc [data-k=h0]','style'); print(tag,'after reload h0',st)
    sc=pg.locator('#breedBody .bsc'); await sc.screenshot(path=f'/home/claude/quiz/m_moved_{tag}.png')
    # hatch
    await pg.evaluate("(()=>{const B=__gh.S().B;B.eggs.forEach(e=>e.readyAt=0);__gh.save()})()"); await pg.reload(); await pg.wait_for_timeout(300)
    await pg.evaluate("document.querySelector('[data-b=tab][data-v=inc]').click()"); await pg.wait_for_timeout(300)
    await pg.evaluate("document.querySelector('[data-b=hatch]').click()"); await pg.wait_for_timeout(3000)
    await pg.locator('.hbox').screenshot(path=f'/home/claude/quiz/m_hatch_{tag}.png')
    await pg.evaluate("document.querySelector('[data-b=hclose]').click()"); await pg.wait_for_timeout(300)
    # view mode
    await pg.evaluate("document.querySelector('[data-b=tab][data-v=room]').click()");await pg.wait_for_timeout(300)
    await pg.click('#breedBody [data-b=bview]'); await pg.wait_for_timeout(600)
    await pg.mouse.click(w//2,h//2);await pg.wait_for_timeout(300)
    await pg.screenshot(path=f'/home/claude/quiz/m_view_{tag}.png')
    await pg.screenshot(path=f'/home/claude/quiz/m_top_{tag}.png',clip={'x':0,'y':0,'width':w,'height':120}) 
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); errs=[]
        await run(b,390,844,'phone',errs); await run(b,1194,834,'ipad',errs)
        print('errs',errs); await b.close()
asyncio.run(main())
