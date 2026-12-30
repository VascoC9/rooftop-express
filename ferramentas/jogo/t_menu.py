from playwright.sync_api import sync_playwright as P
from PIL import Image
import json
exec(open('t_listas.py').read().split('with P()')[0])
with P() as p:
    b=p.chromium.launch(args=['--use-gl=swiftshader','--enable-webgl','--ignore-gpu-blocklist']);s=open('/home/claude/app/www/index.html',encoding='utf8').read();a='const hot=self.claude?.hot;';open('tp.html','w').write(s.replace(a,"self.EV=c=>eval(c);"+a));O=[]
    def novo(w,h,l='pt',nick='Vasco',done=30):
        x=b.new_context(viewport={'width':w,'height':h},device_scale_factor=2);x.route('https://qrmeyouovtpmiqkxzceu.supabase.co/**',net);g=x.new_page();g.on('pageerror',lambda e:print('ERR',str(e)[:300]));g.goto('file:///home/claude/liu/tp.html')
        d=dict(lang=l,tut=done>0,done={str(i):3 for i in range(1,done+1)},seen={},rec={},tro={**{k+str(i):1 for k in 'cs' for i in range(3)},'p0':1,'g':1} if done else {},gv=1,hf=1,fe='ano2027')
        if nick:d.update(pl=dict(nick=nick,cc='PT',code='RX-FC9KEW'),ses=dict(a='A',r='R',x=9e15),goo=True)
        g.evaluate("m=>localStorage.setItem('liu',m)",json.dumps(d));g.reload();g.wait_for_timeout(700);g.evaluate("EV('toasts=[];toastT=1;$(\"toast\").style.display=\"none\"')");return g
    def foto(g,w,h):g.screenshot(path='/tmp/x.png');O.append(Image.open('/tmp/x.png').convert('RGB').resize((round(w*640/h),640)))
    g=novo(393,852)
    for k in(None,'top','fri','tro','me'):
        if k:g.click(f'#nav [data-k={k}]');g.wait_for_timeout(500)
        foto(g,393,852)
    g.click('#gset');g.wait_for_timeout(300);foto(g,393,852);g.click('#back');g.wait_for_timeout(200);print('voltar das opções:',g.evaluate("EV('view')"))
    g.click('#tabs [data-m=career]');g.wait_for_timeout(300);print('viagem:',g.evaluate("EV('view')"),'barra visível',g.is_visible('#nav'));g.click('#back');g.click('#now');g.wait_for_timeout(500);print('jogar:',g.evaluate("EV('S.mode+S.lvl')"))
    g=novo(375,667);foto(g,375,667);g=novo(393,852,nick='',done=0);foto(g,393,852);g.click('#nav [data-k=fri]');g.wait_for_timeout(300);foto(g,393,852);g.click('#fe2');g.wait_for_timeout(300);print('login abre:',g.is_visible('#crd'))
    g=novo(683,911);foto(g,683,911)
    g=novo(393,852);g.evaluate("EV(\"begin(108);show('play');S.wait=9;S.gt=9;S.gu=[{x:W*.55,y:H*.35,t:9,vx:-9,vy:0},{x:W*.2,y:H*.5,t:9,vx:9,vy:0}];S.gf={x:W*.8,y:H*.4,a:0,q:0,t:14};S.fl=[{id:1,k:2,x:W*.6,y:H*.2,a:0,p:[],land:false,s:1,in:true}]\")");g.wait_for_timeout(150);foto(g,393,852)
    for l in('en','es','fr','ko','ja','zh'):
        g=novo(360,740,l);r=g.evaluate("[...document.querySelectorAll('#nav span,#tabs button')].filter(e=>e.scrollWidth>e.clientWidth+1).map(e=>e.textContent)") ;print(l,r,g.evaluate("[...document.querySelectorAll('#nav button')].map(e=>e.querySelector('span').getBoundingClientRect().width>e.clientWidth)"))
    b.close()
R=[O[:6],O[6:]];w=max(sum(m.width+8 for m in r) for r in R);o=Image.new('RGB',(w,1290))
for j,r in enumerate(R):
    x=0
    for m in r:o.paste(m,(x,j*648));x+=m.width+8
o.save('m.png')
