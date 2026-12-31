exec(open('k.py').read())
g=novo(1024,500);g.wait_for_timeout(500)
print(g.evaluate("EV('[W,H,D,K].join()')"))
g.evaluate("""EV(`(()=>{const e=document.createElement('canvas');e.id='capa';e.width=2048;e.height=1000;e.style='position:fixed;inset:0;z-index:9999;width:1024px;height:500px';document.body.append(e);const c=e.getContext('2d');
const w=W,h=H;c.scale(2,2);W=1024;H=560;S.city=2;c.save();c.translate(0,-60);SCENE[C().id](c,rng(77));c.restore();
const s=(d,x,y,r,z)=>{c.save();sprite(c,d,x,y,r,z,1.2);c.restore()};
s('tram',165,120,-.1,2.3);s('nata',860,105,.1,2);s('bus',905,265,.08,1.9);s('sardine',120,275,-.12,1.8);
W=w;H=h})()`)""")
g.evaluate("""(()=>{const d=document.createElement('div');d.style='position:fixed;left:0;top:0;width:1024px;height:400px;z-index:10000;display:grid;place-items:center;text-align:center;font:400 96px/1.02 \"Bowlby One\";color:#fff6e6;text-shadow:0 5px 0 #0a2a33,0 0 26px #0a2a3399;font-family:'+getComputedStyle(document.querySelector('#logo')).fontFamily;d.innerHTML='<div>Rooftop<br>Express</div>';document.body.append(d)})()""")
g.wait_for_timeout(300);g.screenshot(path='/home/claude/loja/capa.png',clip=dict(x=0,y=0,width=1024,height=500),scale='css');b.close();p.stop()
