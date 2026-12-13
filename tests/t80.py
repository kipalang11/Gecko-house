import asyncio, json, hashlib, sys
sys.path.insert(0, '/home/claude')
from fbmock import FB, MOVED
from playwright.async_api import async_playwright
U = 'http://localhost:8766/index.html'
DAY = "(()=>{const D=Date,off=new D(2026,11,12,14,0).getTime()-D.now();class R extends D{constructor(...a){if(a.length)super(...a);else super(D.now()+off)}static now(){return D.now()+off}};window.Date=R})()"
SEED = json.loads(open('/home/claude/seed_breed.json').read())
fb = FB()
ok = []
def check(name, cond):
    ok.append((name, bool(cond))); print(('PASS ' if cond else 'FAIL ') + name)

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(); errs = []
        async def ctxpg(w=1180):
            ctx = await b.new_context(viewport={'width': w, 'height': 820})
            await ctx.route('**/firestore.googleapis.com/**', fb.route)
            await ctx.route('**/identitytoolkit.googleapis.com/**', fb.route)
            await ctx.route('**/securetoken.googleapis.com/**', fb.route)
            await ctx.add_init_script(DAY)
            async def hh(route):
                r = await route.fetch(); body = await r.text(); i = body.rfind('}', 0, body.rfind('</script>')); body = body[:i] + ';window.__t=c=>eval(c);' + body[i:]
                await route.fulfill(response=r, body=body)
            await ctx.route('**/index.html', hh)
            pg = await ctx.new_page(); pg.on('pageerror', lambda e: errs.append(str(e))); await pg.goto(U); await pg.wait_for_timeout(500); return pg
        async def login(pg, name, pin, new=False):
            await pg.fill('#lgName', name); await pg.fill('#lgPin', pin); await pg.click('#lgGo'); await pg.wait_for_timeout(900)
            if new and await pg.locator('#lgYes').is_visible(): await pg.click('#lgYes'); await pg.wait_for_timeout(900)
            return await pg.inner_text('#lgMsg')
        logged = lambda pg: pg.evaluate("__t(`!!curL&&curL.name`)")
        coins = lambda pg: pg.evaluate("__t(`S.B&&S.B.coins`)")
        async def logout(pg):
            await pg.evaluate("__t(`logout()`)"); await pg.wait_for_timeout(700)

        s1 = json.loads(json.dumps(SEED)); oid1, bid1 = fb.seed_old('봄이', '1111', s1)
        s2 = json.loads(json.dumps(SEED)); s2['B']['geckos'].append({'id':801,'name':'햇살','g':{'a':2,'b':0,'p':0,'e':0,'s':0,'oc':60,'hc':90},'kn':[],'sex':'f','bornAt':0,'adultAt':0,'fedG':0,'tank':0})
        oid2, bid2 = fb.seed_old('사랑이', '2222', s2)
        s3 = json.loads(json.dumps(SEED)); fb.seed_old('아빠', '1234', s3)
        p1 = await ctxpg(); await login(p1, '봄이', '1111'); await p1.wait_for_timeout(800)
        p2 = await ctxpg(); await login(p2, '사랑이', '2222'); await p2.wait_for_timeout(800)
        await p2.evaluate("__t(`boardPush(AU.uid,1)`)"); await p1.evaluate("__t(`boardPush(AU.uid,1)`)"); await p2.wait_for_timeout(600)
        b2 = [v for v in fb.db['u_board'].values() if v['n']['stringValue']=='사랑이'][0]['b']['stringValue']
        print(' board b:', b2); check('board b has top gecko 햇살 + total', '|sunglow|햇살|350|0|' in b2 and int(b2.split('|')[5])>350)
        await p1.evaluate("__t(`S.step='done';startBreed(0)`)"); await p1.wait_for_timeout(300)
        await p1.click('#rankBtn'); await p1.wait_for_timeout(1200)
        t = await p1.inner_text('#mgov'); print(' rank:', t.replace('\n',' / ')[:260])
        check('rank banner shows 햇살 (사랑이네)', '가장 비싼 게코' in t and '햇살' in t and '사랑이네' in t)
        check('rank row: total value + top gecko price', t.count('게코 총 가치') >= 2 and '💰 350코인' in t)
        await p1.locator('#mgov .mgbox').screenshot(path='/home/claude/quiz/rank_top.png')
        p5 = await ctxpg(); await login(p5, '아빠', '1234'); await p5.wait_for_timeout(600)
        await p5.click('#admBtn'); await p5.wait_for_timeout(1200); t = await p5.inner_text('#mgov')
        check('admin card shows 햇살 & total', '햇살' in t and '선글로우' in t and '게코 총 가치' in t)
        await p5.locator('#mgov .mgbox').screenshot(path='/home/claude/quiz/adm_top.png')
        await p2.evaluate("__t(`S.step='done';startBreed(0)`)"); await p2.wait_for_timeout(400)
        t = await p2.inner_text('#breedBody .gbox .gbh'); print(' gbox head:', t.replace('\n',' '))
        check('gbox chip shows 햇살', '햇살' in t)
        await p2.locator('#breedBody .gbox .gbh').screenshot(path='/home/claude/quiz/gbox_top.png')
        print('errs', errs); print('RESULT', sum(1 for _, c in ok if c), '/', len(ok))
        await b.close()
asyncio.run(main())
