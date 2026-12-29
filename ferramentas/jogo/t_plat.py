from playwright.sync_api import sync_playwright as P
from PIL import Image
import json
with P() as p:
    b=p.chromium.launch(args=['--use-gl=swiftshader','--enable-webgl','--ignore-gpu-blocklist']);g=b.new_page(viewport={'width':393,'height':852},device_scale_factor=2);g.on('pageerror',lambda e:print('ERR',str(e)[:300]));g.route('**/*.co/**',lambda r:r.abort())
    s=open('/home/claude/app/www/index.html',encoding='utf8').read();a='const hot=self.claude?.hot;';open('tp.html','w').write(s.replace(a,"self.EV=c=>eval(c);"+a));g.goto('file:///home/claude/liu/tp.html')
    n=[]
    for won in(0,1):
        g.evaluate("m=>localStorage.setItem('liu',m)",json.dumps(dict(lang='pt',tut=True,done={'1':3},seen={},rec={},tro={'plat':1798500000000,'g':1,'l0':1} if won else {},sd=1798000000000)));g.reload();g.wait_for_timeout(500)
        g.evaluate("EV(\"view='tro';home()\")");g.wait_for_timeout(1500);g.screenshot(path=f'pl{won}.png');n.append(f'pl{won}.png')
    for yaw,k in((-.35,'a'),(2.6,'b')):
        g.evaluate("EV(\"openCase('plat')\")");g.evaluate(f"EV('CASE.sp=0;CASE.yaw={yaw}')");g.wait_for_timeout(500);g.screenshot(path=f'pl{k}.png');n.append(f'pl{k}.png')
    g.evaluate("EV(\"$('case').hidden=true;toasts.push([3,t('newtr'),tname(TRO.at(-1))]);toast()\")");g.wait_for_timeout(900);g.screenshot(path='plt.png');n.append('plt.png')
    g.evaluate("EV(\"view='me';home()\")");g.wait_for_timeout(300);print(g.inner_text('#me')[-120:]);b.close()
o=Image.new('RGB',(5*400,852))
for i,f in enumerate(n):o.paste(Image.open(f).convert('RGB').resize((393,852)),(i*400,0))
o.save('plat.png')
