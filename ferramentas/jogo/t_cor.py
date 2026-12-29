from playwright.sync_api import sync_playwright as P
from PIL import Image
import json
s=open('index.html').read();a='const hot=self.claude?.hot;'
if s.count(a)!=1:a='self.G=()=>'
open('tc.html','w').write(s.replace(a,"self.Z_={b:l=>begin(l),m:()=>mayhem(),S:()=>S,go:()=>show('play'),POOL,on};"+a))
with P() as p:
    b=p.chromium.launch();fs=[]
    def shot(js,n,cb=False,pre=''):
        g=b.new_page(viewport={'width':393,'height':800},device_scale_factor=2,locale='pt-PT');g.on('pageerror',lambda e:print('ERR',str(e)[:200]));g.route('**/fonts.g*/**',lambda r:r.abort());g.goto('file:///home/claude/liu/tc.html')
        g.evaluate("m=>localStorage.setItem('liu',m)",json.dumps(dict(lang='pt',tut=True,cb=cb,done={str(l):3 for l in list(range(1,36))+list(range(101,131))+list(range(201,231))+list(range(301,331))+list(range(401,431))},seen=dict(rome=1,mayhem=1,barcelona=1,lyon=1),rec={},tro={})));g.reload();g.wait_for_timeout(400);g.evaluate(js);g.wait_for_timeout(200)
        g.evaluate("""()=>{const S=Z_.S();S.wait=99;S.fl=[];const put=(d,k,x,y,h)=>S.fl.push({id:S.id++,k,d,x,y,a:0,p:[],land:false,s:1,in:true,...(h?{hot:h,hot0:20}:{})});%s}"""%pre);g.wait_for_timeout(250);g.screenshot(path=n);fs.append(n);g.close()
    may="put('dragon',0,80,180);put('narrowboat',0,200,150);put('mask',0,320,200);put('pizza',1,90,300,14);put('paella',1,210,280);put('pizza',1,320,330,4);put('lantern',1,80,420);put('plane',2,200,410);put('teapot',2,320,450)"
    shot('Z_.m()','c1.png',pre=may);shot('Z_.m()','c2.png',True,may)
    shot('Z_.b(415)','c3.png',pre="put('vespa',0,80,200);put('pizza',1,200,260,13);put('pizza',1,320,200,4);put('eagle',2,100,360)")
    b.close()
o=Image.new('RGB',(1200,800))
for i,n in enumerate(fs):o.paste(Image.open(n).convert('RGB').resize((393,800)),(i*400,0))
o.save('c.png')
