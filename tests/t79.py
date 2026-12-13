import asyncio
from playwright.async_api import async_playwright
MOCK=open('/home/claude/t29.py').read().split('MOCK="""')[1].split('"""')[0]
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();errs=[]
    for W,H,sch,tag in [(1194,834,'dark','ipad'),(390,844,'light','phone')]:
      ctx=await b.new_context(viewport={'width':W,'height':H},color_scheme=sch);pg=await ctx.new_page();pg.on('pageerror',lambda e:errs.append(str(e)));await pg.add_init_script(MOCK);await pg.goto('http://localhost:8765/index.html')
      await pg.evaluate("localStorage.setItem('geckohouse.v2',JSON.stringify({at:'breed',step:'done',cards:[],album:[],journal:[]}))");await pg.reload();await pg.wait_for_timeout(300)
      await pg.click('[data-b=pickM][data-v="0"]');await pg.wait_for_timeout(200)
      await pg.evaluate("""()=>{const S=__gh.S(),B=S.B;B.tankN=5;const base=B.geckos[1];const ks=[{s:1},{a:2},{p:2},{s:2},{e:2},{oc:60},{hc:70},{s:1,e:2},{a:2,b:2}];let id=960;for(let t=0;t<5;t++)for(let i=0;i<3;i++){const g=Object.assign({},base,{id:id++,name:'게코'+id,tank:t,sex:i?'f':'m',g:Object.assign({a:0,b:0,p:0,e:0,s:0,oc:5,hc:5},ks[(t*3+i)%ks.length])});B.geckos.push(g)}B.eggs=[{id:99,g:{a:0,b:0,p:0,e:0,s:0,oc:0,hc:0},kn:[],sex:'f',temp:29,readyAt:0}];__gh.save()}""")
      await pg.reload();await pg.wait_for_timeout(500)
      bx=pg.locator('#breedBody .gbox');await bx.scroll_into_view_if_needed();await bx.screenshot(path=f'/home/claude/quiz/gbox_{tag}.png')
      h=await bx.evaluate("e=>e.getBoundingClientRect().height");print(tag,'height',round(h))
      # tank chip switches tank
      await pg.evaluate("document.querySelectorAll('#breedBody .tc')[2].click()");await pg.wait_for_timeout(300)
      print(tag,'now viewing', await pg.inner_text('#breedBody .gsub'))
      await ctx.close()
    print('errs',errs);await b.close()
asyncio.run(main())
