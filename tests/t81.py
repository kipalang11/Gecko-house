import asyncio
from playwright.async_api import async_playwright
MOCK=open('/home/claude/t29.py').read().split('MOCK="""')[1].split('"""')[0]
ok=[]
def check(n,c): ok.append(bool(c)); print(('PASS ' if c else 'FAIL ')+n)
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();errs=[]
    for W,H,sch,tag in [(1194,834,'dark','ipad'),(390,844,'light','phone')]:
      ctx=await b.new_context(viewport={'width':W,'height':H},color_scheme=sch);pg=await ctx.new_page();pg.on('pageerror',lambda e:errs.append(str(e)));await pg.add_init_script(MOCK);await pg.goto('http://localhost:8765/index.html')
      await pg.evaluate("localStorage.setItem('geckohouse.v2',JSON.stringify({at:'breed',step:'done',cards:[],album:[],journal:[]}))");await pg.reload();await pg.wait_for_timeout(300)
      await pg.click('[data-b=pickM][data-v="0"]');await pg.wait_for_timeout(200)
      await pg.evaluate("""()=>{const S=__gh.S(),B=S.B;B.tankN=3;const base=B.geckos[1];const ks=[{s:1},{a:2},{p:2},{s:2},{a:2,e:2},{oc:60},{hc:90,a:2,oc:55}];let id=960;ks.forEach((k,i)=>{B.geckos.push(Object.assign({},base,{id:id++,name:'게코'+i,tank:i%3,sex:i%2?'f':'m',g:Object.assign({a:0,b:0,p:0,e:0,s:0,oc:5,hc:5},k)}))});__gh.save()}""")
      await pg.reload();await pg.wait_for_timeout(400)
      await pg.evaluate("[...document.querySelectorAll('[data-b=tab]')].find(b=>b.textContent.includes('현황')).click()");await pg.wait_for_timeout(400)
      n=await pg.locator('.lrow').count();tot=await pg.evaluate("__gh.S().B.geckos.length");check(f'{tag}: 줄 수 = 게코 수 ({n})',n==tot)
      vals=await pg.evaluate("[...document.querySelectorAll('.lrow .lv')].map(e=>parseInt(e.textContent.replace(/[^0-9]/g,'')))");check(f'{tag}: 비싼 순 정렬',vals==sorted(vals,reverse=True))
      s=await pg.inner_text('.lsum');print(' ',s.replace('\n',' / '))
      check(f'{tag}: 총 가치 = 합',str(f"{sum(vals):,}") in s)
      await pg.locator('.lbox').screenshot(path=f'/home/claude/quiz/list_{tag}.png')
      await pg.click('[data-b=lsort][data-v=n]');await pg.wait_for_timeout(300)
      names=await pg.evaluate("[...document.querySelectorAll('.lrow .lnm b')].map(e=>e.textContent)");print(' ',names[:4])
      await pg.click('.lrow >> nth=0');await pg.wait_for_timeout(500)
      check(f'{tag}: 누르면 자세히 보기',await pg.locator('#detBox').count()==1)
      await ctx.close()
    print('errs',errs);print('RESULT',sum(ok),'/',len(ok));await b.close()
asyncio.run(main())
