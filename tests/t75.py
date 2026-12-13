import asyncio
from playwright.async_api import async_playwright
MOCK=open('/home/claude/t29.py').read().split('MOCK="""')[1].split('"""')[0]
SPY="""(()=>{const A=window.AudioContext;window.__nodes=0;class B extends A{createOscillator(){window.__nodes++;return super.createOscillator()}createBufferSource(){window.__nodes++;return super.createBufferSource()}};window.AudioContext=B;window.webkitAudioContext=B})()"""
ok=[]
def check(n,c): ok.append(bool(c)); print(('PASS ' if c else 'FAIL ')+n)
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required']);errs=[]
    pg=await b.new_page();pg.on('pageerror',lambda e:errs.append(str(e)));await pg.add_init_script(MOCK);await pg.add_init_script(SPY)
    await pg.goto('http://localhost:8765/index.html');await pg.wait_for_timeout(300)
    for n in ['yum','coin','pop','fan','whoosh','no','water','heart','crack','hatch','dex','sparkle']:
      c=await pg.evaluate("n=>{const a=window.__nodes;sfx(n);return window.__nodes-a}",n)
      check(f'{n:8} 소리 노드 {c}개',c>0)
    # actions wired: water, pair, floor, hatch play sounds
    await pg.evaluate("localStorage.setItem('geckohouse.v2',JSON.stringify({at:'breed',step:'done',cards:[],album:[],journal:[]}))");await pg.reload();await pg.wait_for_timeout(300)
    await pg.click('[data-b=pickM][data-v="0"]');await pg.wait_for_timeout(300)
    c=await pg.evaluate("()=>{const a=window.__nodes;const w=document.querySelector('[data-b=bwater]');if(w)w.click();return window.__nodes-a}");check('물 갈기 소리',c>0)
    print('errs',errs);print('RESULT',sum(ok),'/',len(ok));await b.close()
asyncio.run(main())
