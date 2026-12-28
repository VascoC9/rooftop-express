from playwright.sync_api import sync_playwright as P
from PIL import Image
import json
with P() as p:
    b=p.chromium.launch(); im=[]
    def new(F,save,w=360,h=640):
        g=b.new_context(viewport={'width':w,'height':h},locale='pt-PT').new_page(); g.on('pageerror',lambda e:print('ERR',str(e)[:300])); g.route('**/fonts.g*/**',lambda r:r.abort()); g.goto(f'file:///home/claude/liu/{F}.html'); k='liu-test' if F=='t' else 'liu'; g.evaluate("([k,s])=>localStorage.setItem(k,s)",[k,json.dumps(save)]); g.reload(); g.wait_for_timeout(300); return g
    # jogos antigos: ninguém perde cidades abertas
    for nome,done in(('Sara 1 estrela ate 14',{str(i):1 for i in range(1,15)}),('tudo com 1',{str(i):1 for i in [*range(1,36),*range(101,111)]}),('novo',{})):
        g=new('o',dict(lang='pt',tut=True,done=done,rec={'tour':50},seen={},city=0)); print(nome,'| abertas',g.evaluate("(()=>{const o=JSON.parse(localStorage.liu);return JSON.stringify(o.op)})()")); g.click('#tabs button:nth-child(1)'); g.click('#gg'); print('   continuar',g.inner_text('#cont'),g.locator('#pins .s').all_inner_texts()); g.context.close()
    for l in('pt','en','es','fr','ko','ja','zh'):
        g=new('t',dict(lang=l,tut=True,done={'1':3},rec={},seen={})); o=[]
        def chk(n): 
            q=g.evaluate("[...document.querySelectorAll('.ov:not([hidden]) *')].filter(e=>e.offsetParent&&e.scrollWidth>e.clientWidth+1&&e.clientWidth&&!['lv','CANVAS'].includes(e.id||e.tagName)).map(e=>e.id||e.tagName)"); t=g.evaluate("document.body.innerText"); 
            if q or 'undefined' in t: o.append((n,q[:4],'undefined' in t))
        chk('home'); g.click('#tabs button:nth-child(4)'); chk('may'); g.click('#play'); chk('intro'); g.wait_for_timeout(100); g.click('#mgo'); g.wait_for_timeout(200); g.click('#pau'); chk('pausa'); g.click('#mmenu'); g.click('#back'); g.click('#tabs button:nth-child(1)'); chk('globo')
        if l in('fr','ja'): f=f'z{len(im)}.png'; g.screenshot(path=f); im.append(f)
        g.click('#gg'); chk('mapa'); print(l,o or 'ok'); g.context.close()
    g=new('t',dict(lang='pt',tut=True,done={'1':3},rec={},seen={},xm=False),698,538); g.screenshot(path='z2.png'); g.click('#tabs button:nth-child(1)'); g.wait_for_timeout(200); g.screenshot(path='z3.png'); g.click('#back'); g.click('#tabs button:nth-child(4)'); g.click('#play'); g.click('#mgo'); g.wait_for_timeout(3000); g.screenshot(path='z4.png'); g.click('#pau'); g.wait_for_timeout(100); print('pausa horizontal',g.evaluate("[msg.scrollHeight,innerHeight]"))
    I=[Image.open(f) for f in(*im,'z2.png','z3.png','z4.png')]; o=Image.new('RGB',(sum(i.width for i in I),640)); x=0
    for i in I:o.paste(i,(x,0)); x+=i.width
    o.save('novo2.png'); b.close()
