import asyncio
from playwright.async_api import async_playwright
MOCK=open('/home/claude/t29.py').read().split('MOCK="""')[1].split('"""')[0]
ok=[]
def check(n,c): ok.append(bool(c)); print(('PASS ' if c else 'FAIL ')+n)
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();errs=[]
    pg=await b.new_page(viewport={'width':1194,'height':834});pg.on('pageerror',lambda e:errs.append(str(e)));await pg.add_init_script(MOCK);await pg.goto('http://localhost:8765/index.html')
    await pg.evaluate("localStorage.setItem('geckohouse.v2',JSON.stringify({at:'breed',step:'done',cards:[],album:[],journal:[]}))");await pg.reload();await pg.wait_for_timeout(300)
    await pg.click('[data-b=pickM][data-v="0"]');await pg.wait_for_timeout(200)
    print('-- 넓은 사육장 6마리')
    await pg.evaluate("()=>{const S=__gh.S(),B=S.B;B.coins=9999;B.tanks[0].eq={big:1};const f=B.geckos.find(g=>g.sex==='f');for(let i=0;i<3;i++)B.geckos.push(Object.assign({},f,{id:970+i,name:'암컷'+i,tank:0,sex:'f'}));__gh.save()}");await pg.reload();await pg.wait_for_timeout(400)
    st=await pg.evaluate("[__gh.S().B.geckos.filter(g=>g.tank===0).length,document.querySelector('.bhead,.pill')&&[...document.querySelectorAll('.pill')].map(e=>e.textContent).join('|')]");print(' ',st)
    check('5마리 들어 있음',st[0]==5);check('자리 5 / 6',('자리 5 / 6' in st[1]))
    await pg.evaluate("[...document.querySelectorAll('[data-b=tab]')].find(b=>b.textContent.includes('입양')).click()");await pg.wait_for_timeout(300)
    can=await pg.evaluate("[...document.querySelectorAll('[data-b=adopt]')].filter(b=>!b.disabled).length");check(f'입양 가능 ({can})',can>=1)
    fem=await pg.evaluate("__gh.S().B.shop&&__gh.S().B.shop.list.findIndex(o=>o.sex==='f')")
    if fem is not None and fem>=0:
      await pg.click(f'[data-b=adopt][data-v="{fem}"]');await pg.wait_for_timeout(300)
      check('6마리째 입양됨',await pg.evaluate("__gh.S().B.geckos.filter(g=>g.tank===0).length")==6)
      can=await pg.evaluate("[...document.querySelectorAll('[data-b=adopt]')].filter(b=>!b.disabled).length");check('7마리째는 못 들어감',can==0)
    await pg.evaluate("()=>{const B=__gh.S().B;B.tanks[0].eq={};__gh.save()}");await pg.reload();await pg.wait_for_timeout(300)
    check('기본 사육장은 4마리 기준 (자리 n / 4)',await pg.evaluate("[...document.querySelectorAll('.pill')].some(e=>/자리 \\d+ \\/ 4/.test(e.textContent))"))
    print('-- 허물')
    await pg.evaluate("()=>{const B=__gh.S().B;B.tanks[0].eq={big:1};B.geckos=B.geckos.slice(0,6);B.geckos.forEach(g=>{g.tank=0;delete g.shedG});__gh.save()}");await pg.reload();await pg.wait_for_timeout(300)
    s=await pg.evaluate("__gh.S().B.geckos.map(g=>g.shedG!=null&&g.shedG>__gh.gnow())");check(f'허물 날짜가 생김 {s}',all(s))
    await pg.evaluate("()=>{const B=__gh.S().B;B.geckos[0].shedG=__gh.gnow()-1000;__gh.save()}");await pg.reload();await pg.wait_for_timeout(400)
    check('사육장에 허물 표시',await pg.locator('.bsc .bgk.shed').count()==1 and await pg.locator('.bsc .hbub.shd').count()==1)
    check('목록에 허물 칩',await pg.locator('.ti.shd').count()>=1)
    await pg.locator('.bsc .bgk.shed').screenshot(path='/home/claude/quiz/shed_tank.png')
    gid=await pg.evaluate("__gh.S().B.geckos[0].id")
    await pg.evaluate(f"document.querySelector('[data-b=open][data-v=\"{gid}\"]').click()");await pg.wait_for_timeout(300)
    for i in range(3):
      await pg.click(f'[data-b=bspray][data-v="{gid}"]');await pg.wait_for_timeout(250)
      if await pg.locator('#mgov [data-m=close]').count(): await pg.click('#mgov [data-m=close]');await pg.wait_for_timeout(200)
    r=await pg.evaluate("(()=>{const g=__gh.S().B.geckos[0];return[g.sheds||0,g.shedG>__gh.gnow()]})()");check(f'분무 3번 → 허물 벗음 {r}',r[0]==1 and r[1])
    check('허물 표시 사라짐',await pg.locator('.bsc .bgk.shed').count()==0)
    print('errs',errs);check('에러 없음',not errs);print('RESULT',sum(ok),'/',len(ok));await b.close()
asyncio.run(main())
