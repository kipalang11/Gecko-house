import asyncio,json
from playwright.async_api import async_playwright
U='http://localhost:8765/index.html'
MOCK="""(()=>{const D=Date;const base=+(localStorage.getItem('__base')||0);const off=base?base-D.now():0;
class R extends D{constructor(...a){if(a.length)super(...a);else super(D.now()+off)}static now(){return D.now()+off}};window.Date=R})()"""
async def setbase(pg,ms):
    await pg.evaluate("v=>localStorage.setItem('__base',String(v))",ms); await pg.reload(); await pg.wait_for_timeout(300)
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch()
        ctx=await b.new_context(viewport={'width':390,'height':844},timezone_id='Asia/Seoul'); pg=await ctx.new_page(); errs=[]
        pg.on('pageerror',lambda e:errs.append(str(e)))
        await pg.add_init_script(MOCK)
        await pg.goto(U)
        noon=await pg.evaluate("new Date(2026,11,12,12,0,0).getTime()")
        await setbase(pg,noon)
        # find awake time between 12:00 and 18:00
        ph=await pg.evaluate("__gh.gnow()%__gh.GDAY")
        add=0 if ph>=3*3600e3 else (3*3600e3-ph+60e3)
        await setbase(pg,noon+add)
        st={"at":"home","player":"봄이","name":"노랑이","step":"cert","aff":4,"morph":"normal","cards":[],"album":[],"journal":[]}
        await pg.evaluate("s=>localStorage.setItem('geckohouse.v2',s)",json.dumps(st)); await pg.reload()
        await pg.click('#doorKid'); await pg.wait_for_timeout(300); print('views',await pg.evaluate("[...document.querySelectorAll('.view')].filter(v=>!v.classList.contains('hide')).map(v=>v.id).join()"), await pg.evaluate('new Date().toString()'), await pg.evaluate("localStorage.getItem('geckohouse.v2').slice(0,80)"))
        await pg.click('#certBreed'); await pg.wait_for_timeout(400)
        print('awake',await pg.evaluate("__gh.awake()"),'pill',await pg.inner_text('#pill'))
        await pg.click('[data-a=p_add]'); await pg.fill('#pnm','귤이'); await pg.click('[data-a=p_ak][data-v=tangerine]'); await pg.fill('#pnm','귤이'); await pg.click('[data-a=p_new]'); await pg.wait_for_timeout(400)
        print('cur',await pg.evaluate("(S=>S.name+' '+S.morph+' pets '+S.pets.length)(__gh.S())"), 'tasks',await pg.evaluate("__gh.ptasks().join()"))
        await pg.screenshot(path='/home/claude/m_pets.png')
        for nm in ['콩이','별이']:
            await pg.click('[data-a=p_add]'); await pg.fill('#pnm',nm); await pg.click('[data-a=p_new]'); await pg.wait_for_timeout(300)
        await pg.click('[data-a=p_add]'); await pg.wait_for_timeout(200)
        print('full card:', (await pg.inner_text('.mis.notice'))[:20])
        await pg.click('[data-a=p_rh][data-v="2"]'); await pg.click('[data-a=p_rh][data-v="2"]'); await pg.wait_for_timeout(300)
        print('pets',await pg.evaluate("__gh.S().pets.map(p=>p.name).join(',')"))
        await pg.click('[data-a=p_sw][data-v="1"]'); await pg.wait_for_timeout(400)
        print('switched',await pg.evaluate("(S=>S.name+' frozen:'+S.P.frozen+' base:'+S.P.base)(__gh.S())"))
        # hunt
        await pg.evaluate("__gh.S().P.fedAt=__gh.gnow()-__gh.GDAY*1.5;__gh.save()"); await pg.click('#homeBtn'); await pg.click('#doorKid'); await pg.wait_for_timeout(300)
        await pg.click('[data-a=p_cal]'); await pg.wait_for_timeout(1400); await pg.click('[data-a=p_hunt]'); await pg.wait_for_timeout(500)
        for i in range(3):
            await pg.locator('.hunt').first.dispatch_event('click'); await pg.wait_for_timeout(400)
        print('fed', await pg.evaluate("__gh.gnow()-__gh.S().P.fedAt<60000"))
        # lock
        late=await pg.evaluate("new Date(2026,11,12,23,30,0).getTime()")
        await setbase(pg,late); 
        print('home lock sub:',await pg.inner_text('#kidSub'))
        await pg.click('#doorKid'); await pg.wait_for_timeout(300)
        print('lock view visible', await pg.is_visible('#vLock'))
        await pg.screenshot(path='/home/claude/m_lock.png')
        await pg.click('#homeBtn'); await pg.click('#doorBreed'); await pg.wait_for_timeout(300)
        print('breeder ok at night', await pg.is_visible('#vBreed'))
        # landscape breeder & pet
        await setbase(pg,noon+add)
        await pg.set_viewport_size({'width':1180,'height':820})
        await pg.click('#doorBreed'); await pg.wait_for_timeout(300)
        if await pg.locator('[data-b=pickM]').count(): await pg.click('[data-b=pickM][data-v="0"]'); await pg.wait_for_timeout(300)
        await pg.screenshot(path='/home/claude/l_breed.png')
        await pg.click('.btabs [data-v=pair]'); await pg.wait_for_timeout(300); await pg.screenshot(path='/home/claude/l_breed2.png')
        await pg.click('#homeBtn'); await pg.click('#doorKid'); await pg.wait_for_timeout(400); await pg.screenshot(path='/home/claude/l_pet.png')
        print('errs',errs); await b.close()
asyncio.run(main())
