import asyncio, json, sys
sys.path.insert(0, '/home/claude')
from fbmock import FB
from playwright.async_api import async_playwright
U='http://localhost:8766/index.html'
DAY="(()=>{const D=Date,off=new D(2026,11,12,14,0).getTime()-D.now();class R extends D{constructor(...a){if(a.length)super(...a);else super(D.now()+off)}static now(){return D.now()+off}};window.Date=R})()"
SEED=json.loads(open('/home/claude/seed_breed.json').read())
fb=FB();ok=[]
def check(n,c): ok.append(bool(c)); print(('PASS ' if c else 'FAIL ')+n)
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();errs=[]
    async def ctxpg(w=1180):
      ctx=await b.new_context(viewport={'width':w,'height':820})
      for pat in ['firestore','identitytoolkit','securetoken']: await ctx.route(f'**/{pat}.googleapis.com/**',fb.route)
      await ctx.add_init_script(DAY)
      async def hh(route):
        r=await route.fetch();body=await r.text();i=body.rfind('}',0,body.rfind('</script>'));body=body[:i]+';window.__t=c=>eval(c);'+body[i:];await route.fulfill(response=r,body=body)
      await ctx.route('**/index.html',hh)
      pg=await ctx.new_page();pg.on('pageerror',lambda e:errs.append(str(e)));await pg.goto(U);await pg.wait_for_timeout(500);return pg
    async def login(pg,name,pin):
      await pg.fill('#lgName',name);await pg.fill('#lgPin',pin);await pg.click('#lgGo');await pg.wait_for_timeout(900)
      await pg.evaluate("__t(`S.step='done';startBreed(0)`)");await pg.wait_for_timeout(300)
    E=lambda pg,c: pg.evaluate("__t(`"+c+"`)")
    async def ov(pg): return await pg.inner_text('#mgov') if await pg.locator('#mgov').count() else ''
    async def store(pg):
      await pg.evaluate("[...document.querySelectorAll('[data-b=tab]')].find(b=>b.textContent.includes('가게')).click()");await pg.wait_for_timeout(300)
    async def send(pg,k,to):
      await store(pg);await pg.click(f'[data-b=giftI][data-v={k}]');await pg.wait_for_timeout(700)
      await pg.locator('#mgov [data-m=gfto]',has_text=to).click();await pg.wait_for_timeout(300)
      t=await ov(pg);await pg.click('#mgov [data-m=gfgo]');await pg.wait_for_timeout(700);t2=await ov(pg)
      await pg.evaluate("document.querySelector('#mgov [data-m=close]')&&document.querySelector('#mgov [data-m=close]').click()");await pg.wait_for_timeout(200);return t,t2
    async def poll(pg):
      await E(pg,"gWait='';gAsk=0;giftPoll()");await pg.wait_for_timeout(1000);return await ov(pg)
    s1=json.loads(json.dumps(SEED));s1['B']['coins']=1000;fb.seed_old('봄이','1111',s1)
    s2=json.loads(json.dumps(SEED));s2['B']['coins']=100;fb.seed_old('사랑이','2222',s2)
    p1=await ctxpg();await login(p1,'봄이','1111');p2=await ctxpg();await login(p2,'사랑이','2222')
    await store(p1);n=await p1.locator('[data-b=giftI]').count();print('  gift buttons',n);check('가게 선물 버튼들',n>=17)
    await p1.locator('#breedBody .box:has(h3:text-matches("꾸미기 소품"))').screenshot(path='/home/claude/quiz/gift_store.png')
    print('-- 1. 미니 성 선물')
    t,t2=await send(p1,'castle','사랑이');print('  ',t.replace('\n',' / ')[:120])
    check('확인창: 30코인',('30' in t) and '미니 성을' in t)
    check('봄이 코인 −30',await E(p1,'S.B.coins')==970)
    check('u_gifts 에 it:castle',any('"it": "castle"' in v['g']['stringValue'] or '"it":"castle"' in v['g']['stringValue'] for v in fb.db['u_gifts'].values()))
    t=await poll(p2);print('  ',t.replace('\n',' / ')[:120]);check('사랑이에게 선물 도착',('미니 성을 보냈어요' in t))
    await p2.screenshot(path='/home/claude/quiz/gift_in.png')
    await p2.click('#mgov [data-m=gacc]');await p2.wait_for_timeout(700);t=await ov(p2);print('  ',t.replace('\n',' / ')[:140])
    check('받음 → 보관',await E(p2,'(S.B.gstash||{}).castle')==1)
    await p2.evaluate("document.querySelector('#mgov [data-m=gnext]')&&document.querySelector('#mgov [data-m=gnext]').click()");await p2.wait_for_timeout(400)
    await store(p2);check('가게에 받은 것 설치 버튼',await p2.locator('[data-b=useStash][data-v=castle]').count()==1)
    await p2.locator('#breedBody .si:has([data-v=castle])').first.screenshot(path='/home/claude/quiz/gift_stash.png')
    c0=await E(p2,'S.B.coins');await p2.click('[data-b=useStash][data-v=castle]');await p2.wait_for_timeout(300)
    check('설치됨, 코인 그대로',await E(p2,'TS(bTk).eq.castle')==1 and await E(p2,'S.B.coins')==c0 and not await E(p2,'(S.B.gstash||{}).castle'))
    print('-- 2. 새 사육장 선물');n0=await E(p2,'S.B.tankN')
    await send(p1,'tank','사랑이');await poll(p2);await p2.click('#mgov [data-m=gacc]');await p2.wait_for_timeout(700)
    check('사랑이 사육장 +1',await E(p2,'S.B.tankN')==n0+1)
    await p2.evaluate("document.querySelector('#mgov [data-m=gnext]')&&document.querySelector('#mgov [data-m=gnext]').click()");await p2.wait_for_timeout(400)
    print('-- 3. 실크웜 안 받기 → 코인 돌아옴');c1=await E(p1,'S.B.coins')
    await send(p1,'silk','사랑이');check('봄이 −25',await E(p1,'S.B.coins')==c1-25)
    t=await poll(p2);check('실크웜 10번을 보냈어요',('실크웜 10번을 보냈어요' in t))
    await p2.click('#mgov [data-m=gdec]');await p2.wait_for_timeout(700)
    await p2.evaluate("document.querySelector('#mgov [data-m=gnext]')&&document.querySelector('#mgov [data-m=gnext]').click()");await p2.wait_for_timeout(400)
    t=await poll(p1);print('  ',t.replace('\n',' / ')[:120]);check('봄이 코인 돌아옴',await E(p1,'S.B.coins')==c1 and '25코인' in t)
    await p1.evaluate("document.querySelector('#mgov [data-m=close]')&&document.querySelector('#mgov [data-m=close]').click()")
    print('-- 4. 해먹 돌려받기');c1=await E(p1,'S.B.coins')
    await send(p1,'hammock','사랑이');await E(p1,'gStat()');await p1.wait_for_timeout(900);t=await ov(p1)
    check('현황에 해먹 기다리는 중',('게코 해먹' in t) and '기다리는 중' in t)
    await p1.locator('#mgov .gsr').first.screenshot(path='/home/claude/quiz/gift_stat.png')
    await p1.click('#mgov [data-m=grec]');await p1.wait_for_timeout(900);t=await ov(p1)
    check('돌려받기 → 코인 돌아옴',await E(p1,'S.B.coins')==c1 and '20코인' in t)
    t=await poll(p2);check('사랑이에겐 안 옴','해먹' not in t)
    await E(p1,'mgClose()');await p1.wait_for_timeout(200)
    print('-- 5. 칼슘 중복 → 코인으로');await E(p2,"S.B.items=S.B.items||{};S.B.items.cal=1");c2=await E(p2,'S.B.coins')
    await send(p1,'cal','사랑이');await poll(p2);await p2.click('#mgov [data-m=gacc]');await p2.wait_for_timeout(700);t=await ov(p2)
    check('이미 있어서 40코인',await E(p2,'S.B.coins')==c2+40 and '40코인으로' in t)
    await p1.set_viewport_size({'width':390,'height':844});await store(p1);await p1.locator('#breedBody .box:has(h3:text-matches("먹이"))').screenshot(path='/home/claude/quiz/gift_phone.png')
    print('errs',errs);check('에러 없음',not errs);print('RESULT',sum(ok),'/',len(ok));await b.close()
asyncio.run(main())
