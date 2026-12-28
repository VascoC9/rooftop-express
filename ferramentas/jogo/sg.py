# mestre: reage depressa, vê mais longe, conta com o vento e apanha encomendas; mede vitórias com 3 estrelas
import re,sys
from playwright.sync_api import sync_playwright as P
s=open('sc.py').read(); JS=re.search(r'JS=r"""(.*?)"""',s,re.S)[1]
def r(a,b):
    global JS
    assert JS.count(a)==1,(JS.count(a),a); JS=JS.replace(a,b)
r("i<14","i<26"); r("const z=plan(a,f,p);","const z=plan(a,f,p);const gg=[a.S.gf,a.S.gf2].find(x=>x);const pick=gg&&z.some(q=>Math.hypot(q.x-gg.x,q.y-gg.y)<24)?(a.S.lives<3?26:12):0;")
r("for(const p of c){","for(const x of[a.S.gf,a.S.gf2])if(x)c.push([{x:x.x,y:x.y},q]);for(const p of c){")
r("-z.length*.12;","-z.length*.12+pick;")
r("out.push([G().S.score,G().S.mode==='won'?1:0,Math.round(t)])","out.push([G().S.score,G().S.mode==='won'?1:0,Math.round(t),G().S.lives,G().S.lost||0])")
# maré: quem chega a um telhado inundado fica à espera a 72 px; dá voltas largas até a água descer
r("let go=a.C().fly[f.k].v*a.rule().m*T*(land?1.25:1),x=f.x,y=f.y;","let go=a.C().fly[f.k].v*a.rule().m*T*(land?1.25:1),x=f.x,y=f.y;const wet=land&&a.C().rule==='tide'&&SHUT(a.Z(f.k));if(wet){let L=0,X=x,Y=y;for(const q of p){L+=Math.hypot(q.x-X,q.y-Y);X=q.x;Y=q.y}go=Math.min(go,Math.max(0,L-72))}")
r("let bs=-1,bp;","const tide=a.C().rule==='tide',sp=a.C().fly[f.k].v*a.rule().m*1.25,td=a.S.td;if(tide)for(let i=0;i<30;i++)c.push([...Array.from({length:2+i%3},()=>({x:30+Math.random()*(a.W-60),y:100+Math.random()*(a.H*.42)})),q]);const bad=z=>{if(!tide||!LOW(a.Z(f.k)))return 0;const eta=z.length*8/sp;const from=td.ph?0:td.t+.3,to=td.ph?td.t+1.4:td.t+9.4+1;return eta>from&&eta<to?45:0};let bs=-1e9,bp;")
r("+pick;","+pick-bad(z);")
react,look,N=float(sys.argv[1]),float(sys.argv[2]),int(sys.argv[3])
h=open('test.html').read(); a='self.G=()=>'; assert h.count(a)==1
open('sg.html','w').write(h.replace(a,'self.SHUT=shut;self.LOW=z=>H*(1.010-.285)<tg[z].y+14;'+a))
with P() as p:
    b=p.chromium.launch(); g=b.new_page(viewport={'width':390,'height':760}); g.on('pageerror',lambda e:print('ERR',e)); g.route('**/fonts.g*/**',lambda r:r.abort()); g.goto('file:///home/claude/liu/sg.html'); g.wait_for_timeout(300)
    if sys.argv[4]=='goals':
        x=g.evaluate("()=>{const o={};for(const [a,b] of [[1,10],[11,20],[26,35],[101,130],[201,230],[301,330],[401,430]])for(let l=a;l<=b;l++){BG(l);const k=l<100?'Portugal':(l/100|0);o[k]=(o[k]||0)+G().rule().goal}return o}"); print(x,sum(x.values())); print(g.evaluate("[TX('d')]") if 0 else ''); sys.exit()
    for l in map(int,sys.argv[4:]):
        o=g.evaluate(JS,[l,react,look,N]); w=[x for x in o if x[1]]
        print('nivel',l,'ganhou',len(w),'/',N,'| 3 estrelas',sum(x[3]>=3 for x in w),'| sem choque',sum(x[4]==0 for x in w),'| perdas',sorted(x[4] for x in o),'seg',sorted(x[2] for x in o)[N//2],flush=True)
    b.close()
