import re,base64
from playwright.sync_api import sync_playwright as P
from PIL import Image,ImageDraw,ImageFont
s=open('icon2.py').read();JS=re.search(r'JS=r"""(.*?)"""',s,re.S)[1]
i=JS.index("if(kind==='b')");j=JS.index("return e.toDataURL")
JS=JS[:i]+r"""
const tram=(x,y,k,a)=>{c.save();c.translate(x,y);c.rotate(a);c.scale(k,k);DR.tram(c,false,0);c.restore()};
const thin=(d,w=9)=>{c.lineCap='round';c.lineJoin='round';c.strokeStyle='#0a2a33';c.lineWidth=w+7;c.stroke(new Path2D(d));c.strokeStyle='#ffd45c';c.lineWidth=w;c.stroke(new Path2D(d))};
const lit=(x,y)=>{const q=c.createRadialGradient(x,y,10,x,y,210);q.addColorStop(0,'#ffe9a0dd');q.addColorStop(1,'#ffe9a000');c.fillStyle=q;c.fillRect(0,0,512,512)};


const house=(x,w,y,W,r,rd,lit,ch)=>{ // parede, telhado, janelas, chaminé
 R(x+w*ch-22,y-104,44,70,2,rd);c.fillStyle=r;c.fillRect(x+w*ch-22,y-104,28,70);R(x+w*ch-31,y-120,62,22,6,'#fff6e6');
 R(x,y,w,300,0,W);c.fillStyle='#0a2a331c';c.fillRect(x+w*.74,y,w*.26,300);
 sh(`M${x-14} ${y}L${x+24} ${y-62}H${x+w-24}L${x+w+14} ${y}Z`,r);sh(`M${x+w-62} ${y-62}H${x+w-24}L${x+w+14} ${y}H${x+w-42}Z`,rd);R(x-10,y-5,w+20,11,3,'#fff6e6');
 const n=2,ww=38,g=(w-n*ww)/(n+1);for(let a=0;a<n;a++)for(let b=0;b<3;b++){const X=x+g+a*(ww+g),Y=y+30+b*76;R(X-6,Y-6,ww+12,62,5,'#fff6e6');c.fillStyle=lit[b*2+a]?'#fff2b3':'#173f4b';c.fillRect(X,Y,ww,50)}};
const row=(d,o)=>{house(-12,176,372+d,o?'#ef6a52':'#f3dcc4','#e2402c','#9c2a1b',[1,0,1,1,1,1],.24);house(348,176,384+d,o?'#6fb6e6':'#dbe8ee','#3d9be0','#22659c',[0,1,1,1,1,1],.76);house(160,192,398+d,o?'#ffd257':'#f8e6c0','#f2b01e','#b97a0e',[1,1,1,1,1,1],.8)};
if(kind==='1'){row(6,1);tram(256,158,6.5,-.1)}
if(kind==='2'){row(6,0);tram(256,128,6.4,-.1)}
if(kind==='3'){row(34,1);tram(256,140,6.9,-.1)}
"""+JS[j:]
JS=JS.replace("}[kind];","}.a;")
with P() as p:
    b=p.chromium.launch();g=b.new_page();g.route('**/fonts.g*/**',lambda r:r.abort());g.goto('file:///home/claude/liu/test.html');g.wait_for_timeout(300)
    for k in '12':open(f'ie_{k}.png','wb').write(base64.b64decode(g.evaluate(JS,k).split(',')[1]))
    b.close()
o=Image.new('RGB',(1040,640),'#fff');d=ImageDraw.Draw(o);f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',44)
for i,k in enumerate('12'):
    X,Y=20+i*520,20;m=Image.open(f'ie_{k}.png').convert('RGB')
    for z,x,y in((480,X,Y),(110,X,Y+492)):
        q=Image.new('L',(z,z));ImageDraw.Draw(q).rounded_rectangle((0,0,z,z),int(z*.225),fill=255);o.paste(m.resize((z,z),3),(x,y),q)
    d.text((X+135,Y+520),k,fill='#0a2a33',font=f)
o.save('/home/claude/loja/Icones do eletrico.png')
