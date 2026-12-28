from playwright.sync_api import sync_playwright as P
from PIL import Image
with P() as p:
    b=p.chromium.launch(); o=Image.new('RGB',(360*4,640)); n=[0]
    for f,done in(('o',{str(i):3 for i in range(1,11)}),('t',{})):
        g=b.new_page(viewport={'width':360,'height':640},locale='pt-PT'); g.on('pageerror',lambda e:print('ERR',str(e)[:300])); g.route('**/fonts.g*/**',lambda r:r.abort())
        g.goto(f'file:///home/claude/liu/{f}.html'); g.wait_for_timeout(300)
        g.evaluate("d=>{Object.assign(G().M,{tut:true,done:d,rec:{lisboa:127}})}",done)
        def shot(): g.screenshot(path='s.png'); o.paste(Image.open('s.png'),(n[0]*360,0)); n[0]+=1
        shot(); print(f,'botao Natal',g.is_visible('#xm'))
        for m in(1,2):
            g.click(f'#tabs button:nth-child({m})'); g.evaluate("document.getElementById('gg').click()"); g.wait_for_timeout(100)
            L=[]
            for c in range(5):
                g.locator('#pins g[role=button]').nth(c).click(); g.wait_for_timeout(60)
                L.append(''.join('x' if 'path' in h else 'o' for h in g.eval_on_selector_all('#cities button','a=>a.map(e=>e.innerHTML)'))); 
                if m==3 and c==0: g.click('#cities button:nth-child(3)'); print('  Lisboa:',g.inner_text('#play'),g.is_disabled('#play')); shot()
                g.click('#back')
            print('  modo',m,L); g.click('#back'); g.click('#back')
        g.click('#tabs button:nth-child(1)'); g.evaluate("document.getElementById('gg').click()"); print('  continuar',g.inner_text('#cont'))
        g.close()
    o.save('all.png'); b.close()
