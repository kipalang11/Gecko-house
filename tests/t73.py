import asyncio, json
from playwright.async_api import async_playwright
MOCK=open('/home/claude/t29.py').read().split('MOCK="""')[1].split('"""')[0]
ok=[]
def check(n,c): ok.append(bool(c)); print(('PASS ' if c else 'FAIL ')+n)
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();errs=[]
    pg=await b.new_page(viewport={'width':390,'height':844});pg.on('pageerror',lambda e:errs.append(str(e)));await pg.add_init_script(MOCK);await pg.goto('http://localhost:8765/index.html')
    noon=await pg.evaluate("new Date(2026,11,12,12,30,0).getTime()");await pg.evaluate("v=>localStorage.setItem('__base',String(v))",noon)
    await pg.evaluate("localStorage.setItem('geckohouse.v2',JSON.stringify({at:'breed',step:'done',cards:[],album:[],journal:[]}))");await pg.reload();await pg.wait_for_timeout(300)
    await pg.click('[data-b=pickM][data-v="0"]');await pg.wait_for_timeout(300)
    await pg.evaluate("""()=>{const S=__gh.S(),B=S.B;const all=['normal','hypo','tang','snow','superhypo','supertang','albino','blizzard','pattern','eclipse','supersnow','snowalb','tangelo','snowecl','blazing','raptor','ssalb','totalecl','diablo','jungle','stripe','albjungle','albstripe','snowjungle','tangstripe','redstripe','blknight','carrot'];B.dex=all.slice();B.coins=500;B.shop=null;
      B.geckos.push({id:777,name:'무늬',g:{a:0,b:0,p:1,e:0,s:0,oc:5,hc:5},kn:['p'],sex:'m',bornAt:0,adultAt:0,fedG:0,tank:0});__gh.save()}""")
    await pg.reload();await pg.wait_for_timeout(400)
    await pg.evaluate("[...document.querySelectorAll('[data-b=tab]')].find(b=>b.textContent.includes('입양')).click()");await pg.wait_for_timeout(300)
    rec=await pg.locator('.gc.rec').count();check('추천 칸 보임',rec==1)
    t=await pg.inner_text('.gc.rec') if rec else '';print(' rec text:',t.replace('\n',' / '))
    check('추천 대상이 패턴리스 알비노','패턴리스 알비노' in t)
    L=json.loads(await pg.evaluate("JSON.stringify(__gh.S().B.shop.list.map(o=>({g:o.g,kn:o.kn,rec:o.rec})))"));r=[o for o in L if o.get('rec')][0]
    check('추천 게코: 알비노+패턴리스 헷(바로 완성 아님)',r['g']['a']==2 and r['g']['p']==1 and 'p' in r['kn'])
    if rec: await pg.locator('.gc.rec').screenshot(path='/home/claude/quiz/rec_card.png')
    await pg.evaluate("[...document.querySelectorAll('[data-b=tab]')].find(b=>b.textContent.includes('사육장')).click()");await pg.wait_for_timeout(200)
    await pg.evaluate("document.querySelector('[data-b=open][data-v=\"777\"]').click()");await pg.wait_for_timeout(300)
    await pg.evaluate("document.querySelector('[data-b=sell][data-v=\"777\"]').click()");await pg.wait_for_timeout(300)
    msg=await pg.inner_text('#breedBody .bmsg');print(' msg:',msg[:140])
    check('분양 경고 문구','패턴리스 알비노' in msg and '필요한 유전자' in msg)
    # a normal gecko without useful genes: no warning
    await pg.evaluate("""()=>{const B=__gh.S().B;B.geckos.push({id:778,name:'보통',g:{a:0,b:0,p:0,e:0,s:0,oc:3,hc:3},kn:[],sex:'f',bornAt:0,adultAt:0,fedG:0,tank:0});__gh.save()}""");await pg.reload();await pg.wait_for_timeout(300)
    await pg.evaluate("document.querySelector('[data-b=open][data-v=\"778\"]').click()");await pg.wait_for_timeout(300)
    await pg.evaluate("document.querySelector('[data-b=sell][data-v=\"778\"]').click()");await pg.wait_for_timeout(300)
    msg=await pg.inner_text('#breedBody .bmsg');check('쓸모 없는 게코엔 경고 없음','⚠️' not in msg)
    await pg.reload();await pg.wait_for_timeout(300)
    n=await pg.evaluate("__gh.S().B.shop.list.filter(o=>o.rec).length");check('추천은 하나만',n==1)
    print('errs',errs);print('RESULT',sum(ok),'/',len(ok));await b.close()
asyncio.run(main())
