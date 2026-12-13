import asyncio
from playwright.async_api import async_playwright
MOCK=open('/home/claude/t29.py').read().split('MOCK="""')[1].split('"""')[0]
ok=[]
def check(n,c): ok.append(bool(c)); print(('PASS ' if c else 'FAIL ')+n)
CASES=[('알비노 헷×헷',{'a':1},{'a':1},'albino',.25),('알비노×헷',{'a':2},{'a':1},'albino',.5),('맥스노우×노멀',{'s':1},{},'snow',.5),
('맥스노우×맥스노우 → 슈퍼',{'s':1},{'s':1},'supersnow',.25),('스노우알비노 2단계',{'s':1,'a':1},{'a':2},'snowalb',.25),('스노우알비노×알비노',{'s':1,'a':2},{'a':2},'snowalb',.5),
('패턴리스알비노 2단계',{'a':1,'p':1},{'a':1,'p':1},'patalb',.0625),('패턴리스알비노 빠른길',{'a':2,'p':1},{'a':2,'p':1},'patalb',.25),
('스노우이클립스 2단계',{'s':1,'e':1},{'e':2},'snowecl',.25),('스노우이클립스×이클립스',{'s':1,'e':2},{'e':2},'snowecl',.5),
('슈퍼스노우알비노',{'s':1,'a':2},{'s':1,'a':2},'ssalb',.25),('슈퍼스노우알비노×스노우알비노',{'s':2,'a':2},{'s':1,'a':2},'ssalb',.5),
('토탈이클립스',{'s':1,'e':2},{'s':1,'e':2},'totalecl',.25),('디아블로 2단계',{'a':2,'b':1,'e':1},{'a':2,'b':1,'e':1},'diablo',.0625),('디아블로 빠른길',{'a':2,'b':2,'e':1},{'a':2,'b':2,'e':1},'diablo',.25),
('엠버 2단계',{'a':2,'p':1,'e':1},{'a':2,'p':1,'e':1},'ember',.0625),('엠버 빠른길',{'a':2,'e':2,'p':1},{'a':2,'e':2,'p':1},'ember',.25),
('슈퍼랩터 2단계',{'s':1,'a':2,'e':1},{'s':1,'a':2,'e':1},'sraptor',.0625),('슈퍼랩터 빠른길',{'s':1,'a':2,'e':2},{'s':1,'a':2,'e':2},'sraptor',.25),
('슈퍼랩터 1단계 아기',{'s':2,'a':2},{'a':2,'e':2},'snowalb',1.0),('디아블로 1단계 아기=알비노',{'a':2,'b':2},{'a':2,'e':2},'albino',1.0)]
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();errs=[];pg=await b.new_page(viewport={'width':1194,'height':834});pg.on('pageerror',lambda e:errs.append(str(e)));await pg.add_init_script(MOCK);await pg.goto('http://localhost:8765/index.html')
    await pg.evaluate("localStorage.setItem('geckohouse.v2',JSON.stringify({at:'breed',step:'done',cards:[],album:[],journal:[]}))");await pg.reload();await pg.wait_for_timeout(300)
    await pg.click('[data-b=pickM][data-v="0"]');await pg.wait_for_timeout(200)
    for n,f,m,k,want in CASES:
      got=await pg.evaluate("([f,m,k])=>{const mk=o=>{const g=Object.assign({a:0,b:0,p:0,e:0,s:0,oc:5,hc:5},o);return{g,kn:Object.keys(o).filter(l=>o[l]===1&&l!=='s')}};const r=predict(mk(f),mk(m));const x=r.find(e=>e[0]===k);return x?x[1]:0}",[f,m,k])
      check(f'{n}: {k} {got*100:.2f}% (설명 {want*100:g}%)',abs(got-want)<.005)
    # dex UI
    await pg.evaluate("[...document.querySelectorAll('[data-b=tab]')].find(b=>b.textContent.includes('도감')).click()");await pg.wait_for_timeout(300)
    await pg.click('[data-b=dexI][data-v=diablo]');await pg.wait_for_timeout(300);t=await pg.inner_text('#mgov')
    check('못 만난 모프: 이름 숨김 + 단계',('???' in t) and ('디아블로' not in t) and ('1단계' in t) and ('이 모프' in t))
    await pg.locator('#mgov .mgbox, #mgov > div').first.screenshot(path='/home/claude/quiz/dex_locked.png')
    await pg.evaluate("mgClose()");await pg.click('[data-b=dexI][data-v=normal]');await pg.wait_for_timeout(300);t=await pg.inner_text('#mgov');check('만난 모프: 만드는 방법',('만드는 방법' in t))
    await pg.evaluate("mgClose()");await pg.click('[data-b=dexI][data-v=albino]');await pg.wait_for_timeout(300)
    await pg.locator('#mgov .mgbox, #mgov > div').first.screenshot(path='/home/claude/quiz/dex_albino.png')
    await pg.evaluate("mgClose()");await pg.click('[data-b=dexI][data-v=cloud]');await pg.wait_for_timeout(300);t=await pg.inner_text('#mgov');check('상상 모프는 힌트',('힌트' in t))
    print('errs',errs);check('에러 없음',not errs);print('RESULT',sum(ok),'/',len(ok));await b.close()
asyncio.run(main())
