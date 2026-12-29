from playwright.sync_api import sync_playwright as P
from PIL import Image
import json
with P() as p:
    b=p.chromium.launch();g=b.new_page(viewport={'width':393,'height':852},device_scale_factor=2);g.on('pageerror',lambda e:print('ERR',str(e)[:300]));g.route('**/*.co/**',lambda r:r.abort())
    s=open('/home/claude/app/www/index.html',encoding='utf8').read();a='const hot=self.claude?.hot;';open('tp.html','w').write(s.replace(a,"self.EV=c=>eval(c);"+a));g.goto('file:///home/claude/liu/tp.html')
    g.evaluate("m=>localStorage.setItem('liu',m)",json.dumps(dict(lang='pt',tut=True,done={str(i):3 for i in range(1,12)},seen={},rec={},tro={'c0':1,'s0':1,'p0':1})));g.reload();g.wait_for_timeout(400);n=[]
    def foto():n.append(f'g{len(n)}.png');g.screenshot(path=n[-1])
    g.evaluate("EV('begin(105)')");g.wait_for_timeout(400);print(g.inner_text('#msg')[:300]);foto();g.evaluate("EV(\"show('play');S.gt=.1;S.gf={x:W*.6,y:H*.35,a:0,q:0,t:14};S.gf2={x:W*.4,y:H*.3,a:0,q:0,t:14}\")");
    g.wait_for_timeout(1500);foto();r=0
    for i in range(80):
        g.wait_for_timeout(100)
        if g.evaluate("EV('S.gu.some(b=>b.loot)')"):r=1;break
    print('roubou',r);g.wait_for_timeout(250);foto()
    g.evaluate("EV('S.gu=[{x:W/2,y:H*.4,t:9,vx:0,vy:0}];S.fl=[];S.wait=9')");g.wait_for_timeout(80);k=g.evaluate("EV('K')");g.mouse.click(393/2,852*.4);g.wait_for_timeout(100);print('espantou',g.evaluate("EV('!!S.gu[0]?.go')"));foto()
    g.evaluate("EV('M.seen={faro:1};mayhem()')");g.wait_for_timeout(400);foto()
    g.evaluate("EV(\"view='tro';home()\")");g.wait_for_timeout(1200);foto();g.evaluate("$=document.querySelector('#start');$.scrollTop=700");g.wait_for_timeout(200);foto()
    # simulação: 3 min de jogo sem erros
    print(g.evaluate("EV(\"begin(110);show('play');let x=0,m=0;for(let i=0;i<9000&&S.mode==='play';i++){S.lives=3;step?.(1/30);m=Math.max(m,S.gu.length)}[S.mode,m].join()\")") if g.evaluate("EV('typeof step')")=='function' else 'sem step')
    b.close()
o=Image.new('RGB',(len(n)*300,640))
for i,f in enumerate(n):o.paste(Image.open(f).convert('RGB').resize((295,640)),(i*300,0))
o.save('g.png')
