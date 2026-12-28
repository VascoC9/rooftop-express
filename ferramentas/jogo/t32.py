from playwright.sync_api import sync_playwright as P
import json
with P() as p:
    b=p.chromium.launch(); s=open('o.html').read(); a='self.G=()=>'; open('au.html','w').write(s.replace(a,'self.AU={mayhem,step,paint,TRO,fair,spawn,rule,GL};'+a))
    g=b.new_page(viewport={'width':360,'height':640},locale='pt-PT'); g.on('pageerror',lambda e:print('ERR',str(e)[:300])); g.route('**/fonts.g*/**',lambda r:r.abort()); g.goto('file:///home/claude/liu/au.html')
    # corvos: 40 min de jogo sem tocar em nada; nenhum choque com corvos em quem entrou há menos de 1,6 s
    print(g.evaluate("""()=>{const o={rav:0,cedo:0,entradas:0,juntos:0};for(const mode of['london','mayhem']){if(mode==='mayhem'){G().M.seen.mayhem=1;AU.mayhem();G().S.mx=['ravens','cable']}else BG(130);const S=()=>G().S;let ids=new Set;for(let i=0;i<60*600;i++){const L=S().lives,B=S().fl.map(f=>[f,f.seen||0]);S().mx&&mode==='mayhem'&&(S().mx=['ravens','cable']);AU.step(1/30);S().lives=9;S().mode='play';for(const [f,z] of B)if(f.hit&&!S().fl.some(q=>q.hit)){if(z<1.5)o.cedo++}for(const f of S().fl)if(!ids.has(f.id)){ids.add(f.id);o.entradas++;if(S().rv.some(b=>Math.hypot(b.x-f.x,b.y-f.y)<90))o.juntos++}}}return o}"""))
    g.evaluate("()=>{AU.mayhem();G().S.mx=['fog','ravens','siesta','tide','wind'];G().S.score=23}"); g.click('#pau'); g.wait_for_timeout(200); g.screenshot(path='q0.png'); print('pausa',g.evaluate("[msg.scrollHeight,innerHeight,mp.scrollHeight,mp.clientHeight]")); 
    g.evaluate("()=>{BG(12)}"); g.click('#pau'); print('pausa normal rules?',g.evaluate("mp.className"),g.is_visible('#demo'))
    print('trofeus',g.evaluate("[AU.TRO.length,AU.TRO.at(-1).n,AU.TRO.map(q=>q.id).filter(i=>/^p|visit|world|america|ven/.test(i)).join(' ')]"))
    for l in('en','es','fr','ko','ja','zh'):
        g=b.new_page(viewport={'width':360,'height':640}); g.route('**/fonts.g*/**',lambda r:r.abort()); g.on('pageerror',lambda e:print('ERR',str(e)[:300])); g.goto('file:///home/claude/liu/au.html'); g.evaluate("l=>localStorage.setItem('liu',JSON.stringify({lang:l,tut:true,done:{1:3},rec:{},seen:{},tro:{p0:1798380000000}}))",l); g.reload(); g.click('#cup'); g.click('#mtab [data-k=tro]'); g.click('#tro [data-id=p0]'); g.wait_for_timeout(100); print(l,g.inner_text('#kn'),'|',g.inner_text('#kw'),'|','undefined' in g.inner_text('body')); g.keyboard.press('Escape'); g.click('#back'); g.click('#tabs button:nth-child(1)'); n=[]
        for _ in range(5): n.append(g.inner_text('#gn')); g.click('#gx')
        print('  ',n)
    b.close()
