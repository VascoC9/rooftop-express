from playwright.sync_api import sync_playwright as P
import json
with P() as p:
    b=p.chromium.launch();g=b.new_page(viewport={'width':393,'height':852});g.on('pageerror',lambda e:print('ERR',str(e)[:300]));g.route('**/*.co/**',lambda r:r.abort())
    s=open('/home/claude/app/www/index.html',encoding='utf8').read();a='const hot=self.claude?.hot;';open('tp.html','w').write(s.replace(a,"self.EV=c=>eval(c);"+a));g.goto('file:///home/claude/liu/tp.html');g.evaluate("m=>localStorage.setItem('liu',m)",json.dumps(dict(lang='pt',tut=True,done={},seen={'mayhem':1},rec={},tro={})));g.reload();g.wait_for_timeout(300)
    # muitas partidas: nunca torre+teleférico; e com a torre ninguém fica lá dentro
    print(g.evaluate("""EV(`(()=>{let bad=0,tow=0,cab=0,dentro=0,passos=0;for(let n=0;n<150;n++){mayhem();for(let i=0;i<30;i++){stir();if(S.mx.includes('tower')&&S.mx.includes('cable'))bad++;tow+=S.mx.includes('tower');cab+=S.mx.includes('cable')}}
     for(let n=0;n<12;n++){mayhem();S.mx=['gifts'];for(let i=0;i<300;i++){S.lives=3;step(1/30)}S.fl.forEach(f=>{f.p=[{x:W*.9,y:H*.45}];if(f.x>W/2)f.p=[{x:W*.1,y:H*.45}]});const m=Math.random;let c=0;while(!S.mx.includes('tower')&&c++<200){stir()}for(let i=0;i<600;i++){S.lives=3;S.mt=99;step(1/30);if(S.mx.includes('tower'))for(const f of S.fl){passos++;if(inTower(f.x,f.y,-4))dentro++}}}
     return JSON.stringify({bad,tow,cab,passos,dentro})})()`)"""));b.close()
