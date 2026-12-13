import asyncio, json
from playwright.async_api import async_playwright
MOCK=open('/home/claude/t29.py').read().split('MOCK="""')[1].split('"""')[0]
ok=[]
def check(n,c): ok.append(bool(c)); print(('PASS ' if c else 'FAIL ')+n)
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();errs=[];miss=[]
    pg=await b.new_page(viewport={'width':1194,'height':834});pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.on('response',lambda r: miss.append(r.url.split('/')[-1]) if r.status==404 else None)
    await pg.add_init_script(MOCK);await pg.goto('http://localhost:8765/index.html')
    noon=await pg.evaluate("new Date(2026,11,12,12,30,0).getTime()");await pg.evaluate("v=>localStorage.setItem('__base',String(v))",noon)
    await pg.evaluate("localStorage.setItem('geckohouse.v2',JSON.stringify({at:'breed',step:'done',cards:[],album:[],journal:[]}))");await pg.reload();await pg.wait_for_timeout(300)
    await pg.click('[data-b=pickM][data-v="0"]');await pg.wait_for_timeout(300)
    cases={'sraptor':{'a':2,'s':2,'e':2},'ember':{'a':2,'p':2,'e':2},'sunglow':{'a':2,'hc':90,'oc':50},'diablo':{'a':2,'b':2,'e':2},'raptor':{'a':2,'e':2},'tangelo':{'a':2,'oc':50},'patalb':{'a':2,'p':2},'totalecl':{'s':2,'e':2}}
    for k,g in cases.items():
      r=await pg.evaluate("g=>pheno(Object.assign({a:0,b:0,p:0,e:0,s:0,oc:0,hc:0},g))",g);check(f'pheno {k} -> {r}',r==k)
    # old save already has dexV? simulate an old account: remove dexV, add a super-raptor gecko
    await pg.evaluate("""()=>{const B=__gh.S().B;delete B.dexV;B.dex=B.dex.filter(k=>k!=='sraptor');B.geckos.push({id:901,name:'하양',g:{a:2,b:0,p:0,e:2,s:2,oc:5,hc:5},kn:[],sex:'f',bornAt:0,adultAt:0,fedG:0,tank:0});B.geckos.push({id:902,name:'햇살',g:{a:2,b:0,p:0,e:0,s:0,oc:55,hc:90},kn:[],sex:'f',bornAt:Date.now(),adultAt:Date.now()+9e9,fedG:0,tank:0});__gh.save()}""")
    await pg.reload();await pg.wait_for_timeout(1500)
    dex=await pg.evaluate("__gh.S().B.dex");check('dex synced: sraptor & sunglow',('sraptor' in dex) and ('sunglow' in dex))
    msg=await pg.inner_text('#breedBody .bmsg');print(' msg:',msg[:90]);check('발견 메시지','새 모프' in msg)
    await pg.wait_for_timeout(500)
    imgs=await pg.evaluate("[...document.querySelectorAll('#breedBody .bsc img')].map(i=>i.src.split('/').pop())")
    check('scene shows sraptor + baby sunglow images',any('sraptor' in i for i in imgs) and any('gecko_baby_sunglow' in i for i in imgs))
    await pg.evaluate("[...document.querySelectorAll('[data-b=tab]')].find(b=>b.textContent.includes('도감')).click()");await pg.wait_for_timeout(500)
    n=await pg.evaluate("document.querySelectorAll('#breedBody .dex .dx').length");check(f'도감 칸 {n}개',n==31)
    await pg.locator('#breedBody .dex').screenshot(path='/home/claude/quiz/dex31.png')
    # night: hungry images exist for new morphs
    for k in ['sunglow','ember','sraptor']:
      for suf in ['','_sleeping','_hungry','_pet']:
        r=await pg.evaluate("u=>fetch(u).then(r=>r.status)",'img/gecko_'+k+suf+'.webp');check(f'img gecko_{k}{suf}',r==200)
      r=await pg.evaluate("u=>fetch(u).then(r=>r.status)",'img/gecko_baby_'+k+'.webp');check(f'img baby_{k}',r==200)
    print('404',miss);print('errs',errs);print('RESULT',sum(ok),'/',len(ok));await b.close()
asyncio.run(main())
