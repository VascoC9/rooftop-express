from playwright.sync_api import sync_playwright as P
with P() as p:
    b=p.chromium.launch(); h=open('demo/index.html').read().replace('const hot=self.claude?.hot;',"self.A={b:l=>begin(l),s:m=>show(m)};self.G=()=>S;const hot=self.claude?.hot;")
    open('tt.html','w').write(h); g=b.new_page(viewport={'width':393,'height':760},locale='pt-PT'); g.on('pageerror',lambda e:print('ERR',str(e)[:300])); g.goto('file:///home/claude/app/tt.html')
    g.evaluate("localStorage.setItem('liu-test',JSON.stringify({lang:'pt',tut:true,done:{1:3},seen:{porto:1},rec:{},tro:{}}))"); g.reload(); g.wait_for_timeout(500)
    for i in range(3): g.evaluate("A.b(15)"); g.wait_for_timeout(50); g.evaluate("A.s('over')"); g.wait_for_timeout(50)
    g.click('#mad'); g.wait_for_timeout(300); g.screenshot(path='d.png'); g.click('#fk [data-x]'); print(g.evaluate("G().mode")); g.click('#mad'); g.wait_for_timeout(6200); g.click('#fk button'); print(g.evaluate("[G().mode,G().lives]")); g.evaluate("A.s('over')"); g.click('#mgo'); g.wait_for_timeout(6200); print(g.inner_text('#fk')); g.click('#fk button'); print(g.evaluate("G().mode")); b.close()
