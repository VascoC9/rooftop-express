import sys
from playwright.sync_api import sync_playwright as P
src=sys.argv[1] if len(sys.argv)>1 else 'index.html'; out=sys.argv[2] if len(sys.argv)>2 else 'cores.png'
s=open(src).read(); a='const hot=self.claude?.hot;'
if s.count(a)!=1: a='self.G=()=>' if s.count('self.G=()=>')==1 else None
with P() as p:
    b=p.chromium.launch(); g=b.new_page(viewport={'width':1300,'height':1000}); g.on('pageerror',lambda e:print('ERR',e)); g.route('**/fonts.g*/**',lambda r:r.abort())
    s=s.replace('XMAS?','(!self.NOX&&XMAS)?');open('cc.html','w').write(s.replace(a,"self.Q={DRAW,POOL,FIT,CITY,MAY};"+a)); g.add_init_script('self.NOX=1');g.goto('file:///home/claude/liu/cc.html'); g.wait_for_timeout(400)
    g.evaluate('''()=>{const c=document.createElement('canvas');c.width=1300;c.height=1000;c.style='position:fixed;inset:0;z-index:999';document.body.append(c);const x=c.getContext('2d');x.fillStyle='#2b6470';x.fillRect(0,0,1300,1000);x.font='13px sans-serif';x.textAlign='center';
    let y=0;const cell=(d,i,col,row)=>{const X=60+i*92,Y=60+row*105;x.save();x.translate(X,Y);x.scale(1.25,1.25);x.scale(Q.FIT[d]||1,Q.FIT[d]||1);Q.DRAW[d](x,false,1.2);x.restore();x.strokeStyle=col;x.lineWidth=5;x.beginPath();x.moveTo(X-30,Y+42);x.lineTo(X+30,Y+42);x.stroke();x.fillStyle='#fff';x.fillText(d,X,Y+58)};
    Q.POOL.forEach((r,k)=>{r.forEach((d,i)=>cell(d,i,Q.MAY.fly[k].c,k))});
    let n=0;for(const q of Q.CITY){q.fly.forEach((f,k)=>{const col=n%14,row=3.4+(n/14|0)*1.2;n++;cell(f.d,col,f.c,row)})}}''')
    g.screenshot(path=out); b.close()
