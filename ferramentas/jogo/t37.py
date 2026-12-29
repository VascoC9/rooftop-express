from playwright.sync_api import sync_playwright as P
import json
with P() as p:
    b=p.chromium.launch()
    def new(f,lang,w,h,rec):
        g=b.new_page(viewport={'width':w,'height':h},locale='pt-PT',device_scale_factor=2); g.on('pageerror',lambda e:print('ERR',str(e)[:300])); g.route('**/fonts.g*/**',lambda r:r.abort()); g.goto('file:///home/claude/liu/'+f)
        for K in('liu','liu-test'): g.evaluate("([k,x])=>localStorage.setItem(k,x)",[K,json.dumps(dict(lang=lang,tut=True,done={'1':3},rec=rec,seen={},tro={}))])
        g.reload(); g.wait_for_timeout(300); return g
    g=new('o.html','pt',390,844,{'tour':212,'may':64}); print('oficial tem botao?',g.is_visible('#rank'))
    g=new('t.html','pt',390,844,{'tour':212,'may':64}); g.screenshot(path='z0.png'); g.click('#rank'); g.wait_for_timeout(200); g.screenshot(path='z1.png')
    g.evaluate("document.querySelector('#bw').click()"); g.fill('#ni','<b>Vasco</b>'); g.screenshot(path='z4.png'); g.click('#nk'); print('nome seguro',g.inner_text('#bl .me').split('\n'),g.locator('#bl .me b').count()); g.evaluate("document.querySelector('#bw').click()"); g.fill('#ni','Vasco'); g.select_option('#nc','FR'); g.click('#nk'); print(g.inner_text('#bs').split('\n')); g.evaluate("document.querySelector('#bw').click()"); g.select_option('#nc','PT'); g.click('#nk')
    g.click('#bi'); g.fill('#fc','abc'); g.click('#nk'); print(g.inner_text('#fe')); g.wait_for_timeout(150); g.screenshot(path='z5.png'); n=g.locator('#bl li').count(); g.fill('#fc','rx-9z2'); g.fill('#fc','rx-9z2q'); g.click('#nk'); print('amigos',n,g.locator('#bl li').count())
    g.click('#bs [data-k=country]'); g.wait_for_timeout(100); g.screenshot(path='z2.png'); g.click('#bs [data-k=world]'); g.wait_for_timeout(100); print(g.inner_text('#bl .me').split('\n')); g.evaluate("document.querySelector('#bl .me').scrollIntoView({block:'end'})"); g.screenshot(path='z3.png')
    g.click('#bk [data-k=may]'); print(g.inner_text('#bl .me').split('\n')); g.click('#back'); print('inicio',g.is_visible('#tabs'))
    for l in('en','es','fr','ko','ja','zh'):
        g=new('t.html',l,360,640,{}); g.click('#rank'); x=g.inner_text('#top'); print(l,'undefined' in x,g.inner_text('#bh'),g.evaluate("[...document.querySelectorAll('#top button,#cname')].filter(e=>e.scrollWidth>e.clientWidth+1).map(e=>e.textContent)")); g.click('#bi'); print('  ','undefined' in g.inner_text('#ci'))
    b.close()
from PIL import Image
o=Image.new('RGB',(6*400,844),'#888')
for i in range(6):
    a=Image.open(f'z{i}.png').convert('RGB');o.paste(a.resize((390,844)),(i*400,0))
o.save('q9.png')
