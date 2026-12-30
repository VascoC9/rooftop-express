exec(open('k.py').read())
import json as J
AL="(()=>{const c=document.getElementById('c');return c.getContext('2d').getImageData(6,6,1,1).data[3]})()"
x=b.new_context(viewport={'width':393,'height':852},device_scale_factor=2);x.route('https://qrmeyouovtpmiqkxzceu.supabase.co/**',net);g=x.new_page();g.on('pageerror',lambda e:print('ERR',str(e)[:300]))
# app a fingir; o sistema deixa de pedir imagens e diz que está escondida
g.add_init_script("self.Capacitor={nativePromise:()=>Promise.reject(1),nativeCallback:()=>{}};self.PARA=true;const R=requestAnimationFrame.bind(self);self.requestAnimationFrame=f=>self.PARA?(self.FILA=f,0):R(f);Object.defineProperty(document,'hidden',{get:()=>self.PARA});")
g.goto('file:///home/claude/liu/tp.html');g.evaluate("localStorage.setItem('liu',JSON.stringify({lang:'pt',tut:true,done:{1:3,2:3},seen:{faro:1},gv:1}))");g.reload();g.wait_for_timeout(1500);print('antes',g.evaluate(AL));g.wait_for_timeout(2500);print('depois',g.evaluate(AL),g.evaluate("EV('diag.join()+!!spare')"))
g.click('#now');g.wait_for_timeout(600);a=g.evaluate("EV('S.T')");g.wait_for_timeout(1000);print('jogo anda',g.evaluate("EV('S.T')")-a,g.evaluate("EV('S.mode')"))
g.evaluate("self.PARA=false;requestAnimationFrame(FILA)");g.wait_for_timeout(500);print('volta ao normal, reserva desligada:',g.evaluate("EV('spare===null')"))
g.evaluate("EV('menu();touchT-=70000;0')");g.wait_for_timeout(300);h=g.evaluate("EV('clock')");g.wait_for_timeout(1500);print('descanso: relógio avança',round(g.evaluate("EV('clock')")-h,3));g.mouse.click(200,300);g.wait_for_timeout(700);print('acorda',round(g.evaluate("EV('clock')")-h,2))
b.close();p.stop()
