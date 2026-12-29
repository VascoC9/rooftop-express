from playwright.sync_api import sync_playwright as P
from PIL import Image
import json
with P() as p:
    b=p.chromium.launch(args=['--use-gl=swiftshader','--enable-webgl','--ignore-gpu-blocklist']);g=b.new_page(viewport={'width':393,'height':600},device_scale_factor=2);g.on('pageerror',lambda e:print('ERR',str(e)[:300]));g.route('**/*.co/**',lambda r:r.abort())
    s=open('/home/claude/app/www/index.html',encoding='utf8').read();a='const hot=self.claude?.hot;';open('tp.html','w').write(s.replace(a,"self.EV=c=>eval(c);"+a));g.goto('file:///home/claude/liu/tp.html');o=Image.new('RGB',(5*330,3*330))
    for r,y in enumerate((-.55,0,.9)):
        for c,i in enumerate(('cup:0','cup:1','cup:2','plat:0','land:1')):
            g.evaluate(f"EV(\"openCase('s0');CASE.id='{i}';CASE.sp=0;CASE.yaw={y}\")");g.wait_for_timeout(200);g.locator('#v3').screenshot(path='/tmp/x.png');o.paste(Image.open('/tmp/x.png').convert('RGB').resize((326,326)),(c*330,r*330))
    o.save('l.png');b.close()
