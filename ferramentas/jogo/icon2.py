from playwright.sync_api import sync_playwright as P
from PIL import Image
import base64
JS=r"""(kind)=>{const e=document.createElement('canvas');e.width=e.height=1024;const c=e.getContext('2d');c.scale(2,2);
const sh=(d,f)=>{c.fillStyle=f;c.fill(new Path2D(d))},R=(x,y,w,h,r,f)=>{c.beginPath();c.roundRect(x,y,w,h,r);c.fillStyle=f;c.fill()};
const G={a:['#0a4a6a','#1f9aa8','#ffc06a'],b:['#0a4a6a','#1f9aa8','#ffc06a'],c:['#0a4a6a','#1f9aa8','#ffc06a']}[kind];
const g=c.createLinearGradient(0,0,0,430);g.addColorStop(0,G[0]);g.addColorStop(.42,G[1]);g.addColorStop(.92,G[2]);c.fillStyle=g;c.fillRect(0,0,512,512);
const s=(X,Y,k)=>{c.save();c.translate(X,Y);c.scale(k,k);c.translate(-256,-512);
R(-60,400,190,130,0,'#5f9cb3');sh('M-60 404V352H100L132 404Z','#74392f');R(400,400,180,120,0,'#e0a040');sh('M384 404L414 352H580V404Z','#74392f');
for(const [x,y,k] of[[14,420,'#ffd45c'],[60,420,'#173f4b'],[428,420,'#173f4b'],[472,420,'#ffd45c'],[14,478,'#ffb765'],[60,478,'#ffd45c'],[428,478,'#ffd45c'],[472,478,'#ffb765']]){R(x-4,y-4,36,44,3,'#fff6e6');c.fillStyle=k;c.fillRect(x,y,28,36)}
R(300,262,66,90,3,'#e2402c');c.fillStyle='#96281a';c.fillRect(342,262,24,90);R(286,240,94,32,8,'#fff6e6');
R(108,392,296,140,0,'#f0dfc4');c.fillStyle='#0a2a3322';c.fillRect(338,392,66,140);sh('M80 400L142 318H370L432 400Z','#d8553c');sh('M330 318H370L432 400H358Z','#96341f');c.fillStyle='#fff6e6';c.fillRect(90,394,332,11);
for(const [x,k] of[[142,'#ffd45c'],[226,'#ffd45c'],[310,'#ffc24a']]){R(x-7,424,66,110,6,'#fff6e6');c.fillStyle=k;c.fillRect(x,431,52,100);c.fillStyle='#b5702a55';c.fillRect(x+24,431,4,100)}c.restore()};
const way=(d,col)=>{c.lineCap='round';c.lineJoin='round';c.strokeStyle='#0a2a3366';c.lineWidth=30;c.stroke(new Path2D(d));c.strokeStyle=col;c.lineWidth=20;c.stroke(new Path2D(d))};

const gift=(x,y,k)=>{c.save();c.translate(x,y);c.rotate(.07);c.scale(k,k);c.lineCap='round';c.lineWidth=1.500;c.strokeStyle='#fff6e6';c.stroke(new Path2D('M-15-9L-5 4M0-9V4M15-9L5 4'));sh('M-17-8Q-16-25 0-25Q16-25 17-8Q12-12 6-8Q0-12-6-8Q-12-12-17-8Z','#fff6e6');sh('M-6-8Q-6-20 0-25Q6-20 6-8Q0-12-6-8Z','#e2402c');
 c.translate(0,11);R(-10,-7,20,16,2,'#b45ad0');R(4,-7,6,16,2,'#8a3da5');c.fillStyle='#ffd45c';c.fillRect(-2.200,-7,4.400,16);c.fillRect(-10,-1.200,20,3.600);c.strokeStyle='#ffd45c';c.lineWidth=2;c.stroke(new Path2D('M0-7C-3-13-9-12-7-8.500Q-5-7 0-7C3-13 9-12 7-8.500Q5-7 0-7'));c.restore()};
if(kind==='b'){s(214,540,1.100);gift(296,150,5.8)}
else{const col=kind==='a'?'#ffd45c':'#ff6a50';way('M296 176C430 112 520 170 376 268',col);s(292,524,1.040);c.save();c.translate(kind==='a'?172:178,kind==='a'?172:168);c.rotate(-.1);const k=kind==='a'?6.7:6.9;c.scale(k,k);DR[kind==='a'?'tram':'sardine'](c,false,0);c.restore()}
return e.toDataURL('image/png')}"""
with P() as p:
    b=p.chromium.launch();g=b.new_page();g.route('**/fonts.g*/**',lambda r:r.abort());g.goto('file:///home/claude/liu/test.html');g.wait_for_timeout(300)
    for k in 'abc':open(f'ic_{k}.png','wb').write(base64.b64decode(g.evaluate(JS,k).split(',')[1]))
    b.close()
o=Image.new('RGB',(1560,620),'#fff')
for i,k in enumerate('abc'):
    m=Image.open(f'ic_{k}.png').convert('RGB');o.paste(m.resize((500,500),3),(10+i*520,10));o.paste(m.resize((90,90),3),(10+i*520,520))
o.save('ic.png')
