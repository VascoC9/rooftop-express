from playwright.sync_api import sync_playwright as P
from PIL import Image
import json
with P() as p:
    b=p.chromium.launch(args=['--use-gl=swiftshader','--enable-webgl','--ignore-gpu-blocklist']); g=b.new_context(viewport={'width':375,'height':667},locale='pt-PT').new_page(); g.on('pageerror',lambda e:print('ERR',str(e)[:400])); g.on('console',lambda m:print('C',m.text[:200]) if m.type in('error','warning') and 'font' not in m.text.lower() else 0); g.route('**/fonts.g*/**',lambda r:r.abort())
    s=open('o.html').read(); a='self.G=()=>'; open('au.html','w').write(s.replace(a,'self.V3=V3;'+a)); g.goto('file:///home/claude/liu/au.html'); d={str(i):3 for i in [*range(1,21),*range(26,36)]}; g.evaluate("s=>localStorage.setItem('liu',s)",json.dumps(dict(lang='pt',tut=True,done=d,rec={},seen={},tro={'c0':1}))); g.reload(); g.wait_for_timeout(300)
    g.click('#cup'); g.click('#mtab [data-k=tro]'); g.wait_for_timeout(600); g.screenshot(path='k0.png'); print(g.inner_text('#tro header'))
    g.click('#tro [data-id=p0]'); g.wait_for_timeout(2500); g.screenshot(path='k1.png'); print(g.inner_text('#kw')); g.click('#kx'); g.click('#tro [data-id=c0]'); g.wait_for_timeout(100); print(g.inner_text('#kw')); g.click('#kx')
    n=2
    for id in('land:0','land:1','land:2','land:3','land:4','cup:3','cup:0'):
        for yaw in(-.5,.9) if id.startswith('land') else(-.4,):
            u=g.evaluate("([i,y])=>{const e=document.createElement('canvas');e.width=e.height=500;const v=self.V3.make(e);v.draw(i,y,.18,1);return e.toDataURL()}",[id,yaw]); import base64; open(f'k{n}.png','wb').write(base64.b64decode(u.split(',')[1])); n+=1
    o=Image.new('RGB',(2750,1000),'#1d5a73')
    for i in(0,1): o.paste(Image.open(f'k{i}.png').resize((250,445)),(0,i*480))
    o.paste(Image.new('RGB',(1000,500),'#1d5a73'),(750,0)) if 0 else None
    for i in range(2,n):
        q=Image.open(f'k{i}.png').convert('RGBA'); k=i-2; pos=(250+(k//2)*500,(k%2)*500) if k<10 else (0,0)
        o.paste(q,pos,q) if k<10 and k not in(1,3,7) else None
    [o.paste(Image.open(f).convert('RGBA'),q,Image.open(f).convert('RGBA')) for f,q in(('k12.png',(250,500)),('k13.png',(750,500)))]
    o.save('tro3.png'); b.close()
