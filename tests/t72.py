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

        # seed old accounts
        s1 = dict(SEED); oid1, bid1 = fb.seed_old('봄이', '1111', s1)
        s2 = json.loads(json.dumps(SEED)); s2['B']['coins'] = 222; oid2, bid2 = fb.seed_old('사랑이', '2222', s2)
        s3 = json.loads(json.dumps(SEED)); s3['B']['coins'] = 333; oid3, bid3 = fb.seed_old('아빠', '1234', s3)
        # an old pending gift from 봄이 to 사랑이
        gk = dict(SEED['B']['geckos'][0]); gk['name'] = '옛선물'; gk['id'] = 9999
        fb.db['gifts']['oldg1'] = {'to': {'stringValue': bid2}, 'from': {'stringValue': '봄이|' + bid1}, 'g': {'stringValue': json.dumps(gk)}, 't': {'integerValue': '1'}}

        print('-- 1. migrate 봄이')
        p1 = await ctxpg(); msg = await login(p1, '봄이', '1111')
        check('봄이 logged in', await logged(p1) == '봄이')
        check('coins kept 777', await coins(p1) == 777)
        check('u_names 봄이', '봄이' in fb.names())
        uid1 = fb.names().get('봄이')
        check('u_saves written', uid1 in fb.db['u_saves'])
        check('old save tombstoned', fb.db['saves'][oid1]['s']['stringValue'] == MOVED)
        await p1.wait_for_timeout(600)
        check('u_board row', uid1 in fb.db['u_board'])

        print('-- 2. reload keeps login (refresh token)')
        await p1.reload(); await p1.wait_for_timeout(1200)
        check('still logged after reload', await logged(p1) == '봄이')
        check('coins after reload 777', await coins(p1) == 777)

        print('-- 3. wrong pin / old pin')
        await logout(p1); msg = await login(p1, '봄이', '9999')
        check('wrong pin refused: ' + msg[:20], '맞지 않아요' in msg and not await logged(p1))
        msg = await login(p1, '봄이', '1111'); check('right pin ok', await logged(p1) == '봄이')

        print('-- 4. migrate 사랑이 + old pending gift moves')
        p2 = await ctxpg(); await login(p2, '사랑이', '2222'); uid2 = fb.names().get('사랑이')
        check('사랑이 logged', await logged(p2) == '사랑이' and uid2)
        check('old gift removed', 'oldg1' not in fb.db['gifts'])
        check('gift moved to u_gifts', any(v['to']['stringValue'] == uid2 for v in fb.db['u_gifts'].values()))
        await p2.evaluate("__t(`S.step='done';startBreed(0)`)"); await p2.wait_for_timeout(300)
        await p2.evaluate("__t(`gWait='';gAsk=0;giftPoll()`)"); await p2.wait_for_timeout(900)
        t = await p2.inner_text('#mgov') if await p2.locator('#mgov').count() else ''
        check('gift ask shown', '선물이 왔어요' in t)
        if await p2.locator('[data-m=gacc]').count():
            n0 = await p2.evaluate("__t(`S.B.geckos.length`)"); await p2.click('[data-m=gacc]'); await p2.wait_for_timeout(700)
            check('accepted old gift', await p2.evaluate("__t(`S.B.geckos.length`)") == n0 + 1)
            await p2.evaluate("document.querySelector('#mgov [data-m=gnext]')&&document.querySelector('#mgov [data-m=gnext]').click()"); await p2.wait_for_timeout(300)

        print('-- 5. new account + name squat protection')
        p3 = await ctxpg(); msg = await login(p3, '하늘', '3333', True)
        check('new 하늘', await logged(p3) == '하늘' and '하늘' in fb.names())
        p4 = await ctxpg(); msg = await login(p4, '사랑이', '5555')
        check('사랑이 wrong pin (no new acct): ' + msg[:20], '맞지 않아요' in msg and not await logged(p4))
        msg = await login(p4, '아빠', '0000')
        check('아빠 wrong pin refused', not await logged(p4))

        print('-- 6. new-style gift 봄이 -> 사랑이')
        await p1.evaluate("__t(`S.step='done';startBreed(0)`)"); await p1.wait_for_timeout(300)
        gid = await p1.evaluate("__t(`(()=>{const g=newG({id:S.B.seq++,name:'선물이',g:{a:2},sex:'m'});S.B.geckos.push(g);save();return g.id})()`)")
        await p1.evaluate(f"__t(`BA.gift('{gid}')`)"); await p1.wait_for_timeout(800)
        await p1.locator(".gfl button", has_text="사랑이").click(timeout=3000); await p1.wait_for_timeout(200)
        await p1.click('[data-m=gfgo]'); await p1.wait_for_timeout(800)
        check('gift doc f=봄이', any(v['f']['stringValue'] == uid1 and v['to']['stringValue'] == uid2 for v in fb.db['u_gifts'].values()))
        await p1.evaluate("document.querySelector('#mgov [data-m=close]').click()")
        await p2.evaluate("__t(`gWait='';gAsk=0;giftPoll()`)"); await p2.wait_for_timeout(900)
        if await p2.locator('[data-m=gacc]').count(): await p2.click('[data-m=gacc]'); await p2.wait_for_timeout(700)
        check('gift accepted, none left', not any(v['to']['stringValue'] == uid2 for v in fb.db['u_gifts'].values()))
        check('glog written', len(fb.db['u_glog']) >= 2)

        print('-- 7. admin 아빠 migrate, hide 하늘, see gifts')
        p5 = await ctxpg(); await login(p5, '아빠', '1234')
        check('아빠 logged & admin', await logged(p5) == '아빠' and await p5.evaluate("__t(`isAdm()`)"))
        uid3 = fb.names().get('하늘')
        await p5.evaluate(f"__t(`hidSet(['{uid3[:12]}'])`)"); await p5.wait_for_timeout(400)
        check('hidden list written by admin', 'hidden' in fb.db['u_meta'])
        await p5.click('#gsBtn2'); await p5.wait_for_timeout(1200)
        t = await p5.inner_text('#mgov'); check('admin gift view lists gifts', '봄이 → 사랑이' in t)
        await logout(p3); msg = await login(p3, '하늘', '3333'); check('hidden 하늘 blocked: ' + msg[:16], '쉬고' in msg)

        print('-- 8. attacks from 봄이 page')
        r = await p1.evaluate(f"__t(`afetch(FSBASE+'u_saves/{uid2}').then(r=>r.status)`)"); check('read other save -> 403', r == 403)
        r = await p1.evaluate(f"__t(`afetch(FSBASE+'u_board/{uid2}',{{method:'PATCH',headers:{{'Content-Type':'application/json'}},body:JSON.stringify({{fields:{{n:{{stringValue:'x'}}}}}})}}).then(r=>r.status)`)"); check('write other board -> 403', r == 403)
        r = await p1.evaluate("__t(`hidSet([]).then(()=>'ok',()=>'no')`)"); check('kid cannot change hidden list', r == 'no')
        r = await p1.evaluate("__t(`afetch(FSL).then(r=>r.status)`)"); check('kid cannot read gift log', r == 403)
        r = await p1.evaluate(f"__t(`fetch(FSBASE+'saves/{oid2}?key=x',{{method:'PATCH',headers:{{'Content-Type':'application/json'}},body:JSON.stringify({{fields:{{s:{{stringValue:'hack'}}}}}})}}).then(r=>r.status)`)"); check('old save not writable', r == 403)

        print('-- 9. rename + new pin')
        await p1.evaluate("__t(`pwOpen()`)"); await p1.wait_for_timeout(300)
        await p1.fill('#pw0', '1111'); await p1.fill('#pwN', '봄봄'); await p1.fill('#pw1', '4444'); await p1.fill('#pw2', '4444')
        await p1.click('[data-m=pwgo]'); await p1.wait_for_timeout(1200)
        t = await p1.inner_text('#mgov'); check('rename done: ' + t[:20].replace('\n', ' '), '바꿨어요' in t)
        check('names: 봄봄 yes, 봄이 no', '봄봄' in fb.names() and '봄이' not in fb.names() and fb.names()['봄봄'] == uid1)
        await p1.evaluate("document.querySelector('#mgov [data-m=close]').click()"); await logout(p1)
        msg = await login(p1, '봄봄', '1111'); check('old pin refused for 봄봄', not await logged(p1))
        msg = await login(p1, '봄봄', '4444'); check('봄봄 + new pin ok', await logged(p1) == '봄봄' and await coins(p1) is not None)
        check('board renamed', fb.db['u_board'][uid1]['n']['stringValue'] == '봄봄')
        await logout(p1); msg = await login(p1, '봄이', '1111')
        check('old name 봄이 -> 바뀐 계정 msg: ' + msg[:22], '바뀐 계정' in msg and not await logged(p1))

        print('-- 10. ranking shows new board only')
        await p5.evaluate("document.querySelector('#mgov [data-m=close]')&&document.querySelector('#mgov [data-m=close]').click()")
        await p5.click('#rankBtn'); await p5.wait_for_timeout(900); t = await p5.inner_text('#mgov')
        check('rank has 봄봄 & 사랑이', '봄봄' in t and '사랑이' in t)

        unexpected = [d for d in fb.denied if not (d[1] in ('u_saves', 'u_board', 'u_meta', 'u_glog', 'saves'))]
        print('denied', fb.denied)
        check('no unexpected denials', not unexpected)
        print('errs', errs)
        print('RESULT', sum(1 for _, c in ok if c), '/', len(ok))
        await b.close()
asyncio.run(main())
