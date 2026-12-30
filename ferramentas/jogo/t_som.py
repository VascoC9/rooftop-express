exec(open('k.py').read())
x=b.new_context(viewport={'width':393,'height':852},device_scale_factor=2);x.route('https://qrmeyouovtpmiqkxzceu.supabase.co/**',net);g=x.new_page();g.on('pageerror',lambda e:print('ERR',str(e)[:300]))
g.add_init_script("self.Capacitor={nativePromise:()=>Promise.reject(1),nativeCallback:()=>{}};self.HID=false;Object.defineProperty(document,'hidden',{get:()=>self.HID});self.vis=h=>{HID=h;document.dispatchEvent(new Event('visibilitychange'))}")
g.goto('file:///home/claude/liu/tp.html');g.evaluate("localStorage.setItem('liu',JSON.stringify({lang:'pt',tut:true,done:{1:3,2:3},seen:{faro:1},gv:1,fe:'ano2027'}))");g.reload();g.wait_for_timeout(800)
st=lambda q:print(q,g.evaluate("EV('(ac?.state)+\" \"+(now_?.id)+\" gravado=\"+(M.snd)+\" \"+diag.join()')"))
g.mouse.click(200,200);g.wait_for_timeout(6000);st('toca')
g.evaluate("vis(true)");g.wait_for_timeout(800);st('bloqueado');g.evaluate("vis(false)");g.wait_for_timeout(2500);st('desbloqueado')
# leitor preso: diz que toca mas o relógio não anda
g.evaluate("EV('acT=-1e5;Object.defineProperty(ac,\"currentTime\",{get:()=>5});0')");g.wait_for_timeout(5500);st('preso, recupera sozinho')
g.evaluate("EV('Object.defineProperty(ac,\"state\",{get:()=>\"interrupted\"});acT=-3000;0')");g.click('#gset') if g.is_visible('#gset') else None
g.wait_for_timeout(400);g.evaluate("EV('view=\"set\";home()')");g.click('#spk2');g.click('#spk2');g.wait_for_timeout(1500);st('desligar e ligar')
# descanso do fundo
g.evaluate("EV('view=\"home\";home()')");c=lambda:g.evaluate("EV('clock')")
def ritmo(n):
    a=c();g.wait_for_timeout(1500);print(n,round((c()-a)/1.5,2))
g.evaluate("EV('touchT=performance.now();0')");ritmo('normal');g.evaluate("EV('touchT=performance.now()-100000;0')");ritmo('100 s parado');g.evaluate("EV('touchT=performance.now()-190000;0')");ritmo('190 s parado');g.mouse.click(200,120);ritmo('depois do toque')
b.close();p.stop()
