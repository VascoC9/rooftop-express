from playwright.sync_api import sync_playwright as P
with P() as p:
    b=p.chromium.launch()
    for selo in(0,1):
        g=b.new_page(viewport=dict(width=393,height=852));g.on('pageerror',lambda e:print('ERR',e));g.goto('file:///home/claude/liu/rooftop-express/index.html')
        if selo:g.evaluate("()=>{const i=document.createElement('iframe');i.style='position:fixed;right:12px;bottom:12px;width:175px;height:40px;z-index:99;border:0;background:#123';document.body.append(i)}")
        g.wait_for_timeout(1900);print(selo,g.evaluate("document.body.className"),g.evaluate("innerHeight-document.querySelector('#nav button').getBoundingClientRect().bottom"));g.screenshot(path=f'/tmp/s{selo}.png')
