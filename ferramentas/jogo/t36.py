from playwright.sync_api import sync_playwright as P
import json,sys
with P() as p:
    b=p.chromium.launch()
    s=open('o.html').read(); a='self.G=()=>'; assert s.count(a)==1; open('au.html','w').write(s.replace(a,'self.AU={show,begin,goalOf,home,menu,deliver};'+a))
    def new(lang,w,h):
        g=b.new_page(viewport={'width':w,'height':h},locale='pt-PT',device_scale_factor=2); g.on('pageerror',lambda e:print('ERR',str(e)[:300])); g.route('**/fonts.g*/**',lambda r:r.abort()); g.goto('file:///home/claude/liu/au.html')
        g.evaluate("x=>localStorage.setItem('liu',x)",json.dumps(dict(lang=lang,tut=True,done={str(i):3-i%2 for i in [*range(1,21),*range(26,35)]},city=2,rec={},seen={'lisboa':1,'london':1},tro={},st={}))); g.reload(); g.wait_for_timeout(300); return g
    g=new('pt',390,844); print('meta 35',g.evaluate("AU.goalOf(35)"))
    vai="()=>document.querySelector('#pins g[data-i=\"0\"]').dispatchEvent(new MouseEvent('click',{bubbles:true}))"
    def ir(g): g.click('#tabs button:nth-child(1)'); g.evaluate("document.getElementById('gg').click()"); g.evaluate(vai); g.wait_for_timeout(200)
    ir(g); print('nunca tentado:',g.inner_text('#aim'),'|',g.inner_text('#play')); g.screenshot(path='r0.png')
    # perde com 50, depois com 41, depois desiste a meio com 56
    def joga(n,sair=False):
        g.evaluate("()=>AU.begin(35)"); g.evaluate("([n,q])=>{G().S.score=n;AU.show(q?'pause':'over')}",[n,sair]); g.wait_for_timeout(150); r=g.inner_text('#mp'); return r
    print(joga(50)); g.screenshot(path='r1.png'); print(joga(41)); joga(56,True); g.click('#mmenu'); g.wait_for_timeout(200); print('menu',g.inner_text('#aim'),g.evaluate("document.querySelector('#lv [data-l=\"35\"]').innerText.replace('\\n',' ')")); g.screenshot(path='r2.png')
    g.click('#lv [data-l="33"]'); print('ganho',g.inner_text('#aim'),g.locator('#aim svg:not(.off)').count()); g.screenshot(path='r3.png')
    print(g.evaluate("()=>{AU.begin(35);G().S.score=69;const f={k:0,x:9,y:9,p:[]};G().S.fl=[f];AU.deliver(f);return [G().S.mode,G().M.done[35],G().M.best]}")); g.evaluate('AU.menu()'); g.wait_for_timeout(150); g.click('#lv [data-l="35"]'); print('depois de ganhar',g.inner_text('#aim'))
    for l in('en','es','fr','ko','ja','zh'):
        g=new(l,360,640); g.evaluate("()=>{G().M.best={35:50}}"); ir(g); g.wait_for_timeout(100); print(l,g.inner_text('#aim'),g.evaluate("(()=>{const e=document.querySelector('#play').getBoundingClientRect();return [e.bottom<=innerHeight,document.querySelector('#start').scrollHeight]})()"))
    g.screenshot(path='r4.png'); b.close()
from PIL import Image
o=Image.new('RGB',(5*400,844),'#888')
for i in range(5):
    a=Image.open(f'r{i}.png').convert('RGB');o.paste(a.resize((a.width//2,a.height//2)),(i*400,0))
o.save('q9.png')
