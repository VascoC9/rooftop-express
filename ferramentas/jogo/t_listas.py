from playwright.sync_api import sync_playwright as P
from PIL import Image
import json
F=[dict(nick=n,cc='PT',code='RX-AAAA%02d'%i,lv=(i*37)%150,inv='w' if i==9 else None,days=0) for i,n in enumerate('Sara Rita Tiago Leo Max Inês Hugo Vera Ana Teste Bruno Carla Duarte Eva'.split())]
def net(r):
    H={'access-control-allow-origin':'*','access-control-allow-headers':'*','content-type':'application/json'}
    if r.request.method=='OPTIONS':return r.fulfill(status=204,headers=H)
    u=r.request.url.split('/')[-1];r.fulfill(status=200,headers=H,body=json.dumps({'rows':[]} if u in('board','day_board') else dict(days=0,secs=0,friends=0,list=F) if u=='sync' else 'ok'))
with P() as p:
    b=p.chromium.launch(args=['--use-gl=swiftshader','--enable-webgl','--ignore-gpu-blocklist']);g=b.new_page(viewport={'width':393,'height':852},device_scale_factor=2);g.on('pageerror',lambda e:print('ERR',str(e)[:300]));g.route('https://qrmeyouovtpmiqkxzceu.supabase.co/**',net)
    s=open('/home/claude/app/www/index.html',encoding='utf8').read();a='const hot=self.claude?.hot;';open('tp.html','w').write(s.replace(a,"self.EV=c=>eval(c);"+a));g.goto('file:///home/claude/liu/tp.html')
    g.evaluate("m=>localStorage.setItem('liu',m)",json.dumps(dict(lang='pt',tut=True,done={str(i):3 for i in range(1,31)},seen={'brighton':1},rec={},tro={**{k+str(i):1 for k in 'cs' for i in range(3)},'p0':1,'g':1},pl=dict(nick='Vasco',cc='PT',code='RX-FC9KEW'),ses=dict(a='A',r='R',x=9e15),goo=True)));g.reload();g.wait_for_timeout(9000);n=[]
    print('brighton volta a explicar:',g.evaluate("EV('!M.seen.brighton')"))
    def foto():n.append(f'l{len(n)}.png');g.screenshot(path=n[-1])
    g.evaluate("EV(\"view='tro';home()\")");g.wait_for_timeout(900);foto();g.click('#tro [data-h="0"]');g.wait_for_timeout(300);foto()
    g.evaluate("EV(\"view='top';home();BOARD.add()\")");g.wait_for_timeout(500);foto();g.click('#fm');g.wait_for_timeout(200);foto();g.fill('#fq','car');g.wait_for_timeout(150);print('procura:',g.inner_text('#fl').replace('\n',' '));g.click('#nx')
    for i,m in enumerate((0,1,2)):
        g.evaluate(f"EV(\"openCase(TRO.find(q=>q.m==={m}&&q.land===undefined).id);CASE.id='cup:{m}';CASE.sp=0;CASE.yaw={(-.5,.0,.6)[i]}\")");g.wait_for_timeout(250);foto()
    b.close()
o=Image.new('RGB',(len(n)*400,852))
for i,f in enumerate(n):o.paste(Image.open(f).convert('RGB').resize((393,852)),(i*400,0))
o.save('l.png')
