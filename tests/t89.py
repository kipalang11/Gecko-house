import asyncio
from playwright.async_api import async_playwright
MOCK=open('/home/claude/t29.py').read().split('MOCK="""')[1].split('"""')[0]
ok=[]
def check(n,c): ok.append(bool(c)); print(('PASS ' if c else 'FAIL ')+n)
C=[('정글×노멀',{'j':1},{},'jungle',.5),('정글×정글→스트라이프',{'j':1},{'j':1},'stripe',.25),('정글×정글→정글',{'j':1},{'j':1},'jungle',.5),('스트라이프×노멀',{'j':2},{},'jungle',1),
('스트라이프×정글',{'j':2},{'j':1},'stripe',.5),('알비노정글 2단계',{'j':1,'a':1},{'a':2},'albjungle',.25),('알비노정글×알비노',{'j':1,'a':2},{'a':2},'albjungle',.5),
('알비노스트라이프',{'j':1,'a':2},{'j':1,'a':2},'albstripe',.25),('알비노스트라이프×알비노정글',{'j':2,'a':2},{'j':1,'a':2},'albstripe',.5),
('스노우정글: 맥스노우×정글',{'s':1},{'j':1},'snowjungle',.25),('스노우정글×정글',{'s':1,'j':1},{'j':1},'snowjungle',.375),('스노우정글끼리',{'s':1,'j':1},{'s':1,'j':1},'snowjungle',.5625),
('블랙나이트 헷끼리',{'n':1},{'n':1},'blknight',.25),('블랙나이트×헷',{'n':2},{'n':1},'blknight',.5),('블랙나이트끼리',{'n':2},{'n':2},'blknight',1),
('캐럿테일끼리(주황70)',{'c':2,'oc':70},{'c':2,'oc':70},'carrot',.99),('캐럿 헷끼리(주황70)',{'c':1,'oc':70},{'c':1,'oc':70},'carrot',.2475),
('탠저린스트라이프 1단계=정글',{'j':2,'oc':40},{'oc':80},'jungle',1),('레드스트라이프(주황90끼리)',{'j':2,'oc':92},{'j':2,'oc':92},'redstripe',.9)]
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();errs=[];pg=await b.new_page(viewport={'width':1194,'height':834});pg.on('pageerror',lambda e:errs.append(str(e)));await pg.add_init_script(MOCK);await pg.goto('http://localhost:8765/index.html')
    await pg.evaluate("localStorage.setItem('geckohouse.v2',JSON.stringify({at:'breed',step:'done',cards:[],album:[],journal:[]}))");await pg.reload();await pg.wait_for_timeout(300)
    await pg.click('[data-b=pickM][data-v="0"]');await pg.wait_for_timeout(200)
    for n,f,m,k,want in C:
      got=await pg.evaluate("([f,m,k])=>{const mk=o=>{const g=Object.assign({a:0,b:0,p:0,e:0,s:0,j:0,n:0,c:0,oc:5,hc:5},o);return{g,kn:Object.keys(o).filter(l=>o[l]===1&&['a','b','p','e','n','c'].includes(l))}};const r=predict(mk(f),mk(m));const x=r.find(e=>e[0]===k);return x?x[1]:0}",[f,m,k])
      tol=.02 if want in (.99,.9,.2475,.5) and 'oc' in f else .005
      check(f'{n}: {k} {got*100:.1f}% (설명 {want*100:g}%)',abs(got-want)<=max(tol,.005) or (want>=.9 and got>=want-.06))
    ph=await pg.evaluate("(()=>{const t=o=>pheno(Object.assign({a:0,b:0,p:0,e:0,s:0,oc:5,hc:5},o));return[t({}),t({a:2}),t({a:2,n:2}),t({s:1,n:2}),t({n:2,j:2}),t({c:2,oc:20}),t({c:2,oc:50}),t({j:1,oc:60}),t({a:2,j:1,oc:60}),t({a:2,p:2,j:1})]})()")
    print(' ',ph);check('우선순위',ph==['normal','albino','albino','snow','blknight','normal','carrot','jungle','albjungle','patalb'])
    # existing saves unaffected: old gecko object without j/n/c
    check('옛 게코 그대로',await pg.evaluate("pheno({a:2,b:0,p:0,e:2,s:0,oc:10,hc:10})")=='raptor')
    # images exist for all new
    miss=await pg.evaluate("""(async()=>{const ks=['jungle','stripe','albjungle','albstripe','snowjungle','tangstripe','redstripe','blknight','carrot'],bad=[];for(const k of ks)for(const n of ['gecko_'+k,'gecko_'+k+'_sleeping','gecko_'+k+'_hungry','gecko_'+k+'_pet','gecko_baby_'+k]){const r=await fetch('img/'+n+'.webp');if(!r.ok)bad.push(n)}return bad})()""");check(f'그림 45장 {miss}',not miss)
    # tank with new geckos
    night=await pg.evaluate("new Date(2026,11,12,12,30,0).getTime()")
    await pg.evaluate("()=>{const B=__gh.S().B;const f=B.geckos[1];const L=[{j:1},{j:2},{a:2,j:1},{a:2,j:2},{s:1,j:1},{j:2,oc:60},{j:2,oc:90},{n:2},{c:2,oc:60}];B.tankN=3;B.tanks[0].eq={big:1};L.forEach((x,i)=>B.geckos.push(Object.assign({},f,{id:700+i,name:'새친구'+i,tank:Math.floor(i/4),sex:i%2?'f':'m',g:Object.assign({a:0,b:0,p:0,e:0,s:0,j:0,n:0,c:0,oc:10,hc:10},x)})));__gh.save()}")
    await pg.reload();await pg.wait_for_timeout(500)
    await pg.evaluate("[...document.querySelectorAll('[data-b=tab]')].find(b=>b.textContent.includes('현황')).click()");await pg.wait_for_timeout(400)
    names=await pg.evaluate("[...document.querySelectorAll('.lrow')].map(r=>r.textContent)");got=set(k for k in ['정글','스트라이프','알비노 정글','알비노 스트라이프','스노우 정글','탠저린 스트라이프','레드 스트라이프','블랙 나이트','캐럿테일'] if any(k in t for t in names));check(f'현황에 9종 {len(got)}',len(got)==9)
    await pg.evaluate("[...document.querySelectorAll('[data-b=tab]')].find(b=>b.textContent.includes('사육장')).click()");await pg.wait_for_timeout(400)
    await pg.locator('#breedBody .bsc').screenshot(path='/home/claude/quiz/new9_tank.png')
    await pg.evaluate("[...document.querySelectorAll('[data-b=tab]')].find(b=>b.textContent.includes('도감')).click()");await pg.wait_for_timeout(400)
    await pg.click('[data-b=dexI][data-v=carrot]');await pg.wait_for_timeout(300);t=await pg.inner_text('#mgov');check('도감 캐럿테일 설명',('만드는 방법' in t) and ('캐럿테일 헷' in t))
    await pg.evaluate("mgClose()")
    print('errs',errs);check('에러 없음',not errs);print('RESULT',sum(ok),'/',len(ok));await b.close()
asyncio.run(main())
