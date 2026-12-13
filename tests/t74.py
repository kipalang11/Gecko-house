import asyncio,os
from playwright.async_api import async_playwright
MOCK=open('/home/claude/t29.py').read().split('MOCK="""')[1].split('"""')[0]
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch()
    for label,setup in [('breeder',"localStorage.setItem('geckohouse.v2',JSON.stringify({at:'breed',step:'done',cards:[],album:[],journal:[]}))"),('first',"localStorage.clear()")]:
      ctx=await b.new_context(viewport={'width':390,'height':844});pg=await ctx.new_page();await pg.add_init_script(MOCK)
      await pg.goto('http://localhost:8765/version.txt');await pg.evaluate(setup)
      got={}
      pg.on('response',lambda r:got.__setitem__(r.url.split('/')[-1],1) if '/img/' in r.url else None)
      await pg.goto('http://localhost:8765/index.html');await pg.wait_for_timeout(2500)
      if label=='breeder':
        await pg.click('[data-b=pickM][data-v="0"]');await pg.wait_for_timeout(2000)
      tot=sum(os.path.getsize('/home/claude/gecko-house/img/'+f) for f in got if os.path.exists('/home/claude/gecko-house/img/'+f))
      big=sorted(((os.path.getsize('/home/claude/gecko-house/img/'+f),f) for f in got if os.path.exists('/home/claude/gecko-house/img/'+f)),reverse=True)[:8]
      print(label,len(got),'images',round(tot/1e6,2),'MB',[(round(s/1e3),f) for s,f in big])
      await ctx.close()
    await b.close()
asyncio.run(main())
