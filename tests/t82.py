import asyncio, sys
sys.path.insert(0,'/home/claude')
from fbmock import FB
from playwright.async_api import async_playwright
U='http://localhost:8766/index.html';fb=FB();ok=[]
def check(n,c): ok.append(bool(c)); print(('PASS ' if c else 'FAIL ')+n)
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();errs=[]
    for W,H,ids in [(390,844,0),(390,664,1),(375,560,1),(1180,820,1),(1194,834,0)]:
      ctx=await b.new_context(viewport={'width':W,'height':H},has_touch=True,is_mobile=True,device_scale_factor=2)
      for pat in ['firestore','identitytoolkit','securetoken']: await ctx.route(f'**/{pat}.googleapis.com/**',fb.route)
      pg=await ctx.new_page();pg.on('pageerror',lambda e:errs.append(str(e)))
      if ids: await ctx.add_init_script("localStorage.setItem('geckohouse.ids',JSON.stringify(['사랑이','봄이','아빠']))")
      await pg.goto(U);await pg.wait_for_timeout(700)
      await pg.tap('#lgName');await pg.wait_for_timeout(500)
      kb=await pg.evaluate("document.getElementById('loginOv').classList.contains('kb')")
      # simulate keyboard: shrink viewport to ~half
      await pg.set_viewport_size({'width':W,'height':int(H*.52)});await pg.wait_for_timeout(600)
      vis=await pg.evaluate("""()=>{const vh=innerHeight,r=e=>document.getElementById(e).getBoundingClientRect();const a=r('lgName'),g=r('lgGo');return [a.top>=0&&a.bottom<=vh, g.top>=0&&g.bottom<=vh, Math.round(g.bottom), vh]}""")
      print(' ',W,H,ids,kb,vis)
      check(f'{W}x{H}: 그림 크기 그대로',await pg.evaluate("getComputedStyle(document.querySelector('.lgbox img')).width")!='96px')
      check(f'{W}x{H}: 아이디 칸·입장 버튼 보임',vis[0] and vis[1])
      await pg.screenshot(path=f'/home/claude/quiz/lg_{H}.png')
      await pg.tap('#lgPin');await pg.wait_for_timeout(400)
      vis=await pg.evaluate("""()=>{const vh=innerHeight,r=e=>document.getElementById(e).getBoundingClientRect();const a=r('lgPin'),g=r('lgGo');return a.top>=0&&a.bottom<=vh&&g.top>=0&&g.bottom<=vh}""")
      check(f'{W}x{H}: 비밀번호 칸·입장 버튼 보임',vis)
      sc=await pg.evaluate("(()=>{const o=document.getElementById('loginOv');return getComputedStyle(o).overflowY})()");check(f'{W}x{H}: 스크롤 가능',sc=='auto')
      await ctx.close()
    print('errs',errs);print('RESULT',sum(ok),'/',len(ok));await b.close()
asyncio.run(main())
