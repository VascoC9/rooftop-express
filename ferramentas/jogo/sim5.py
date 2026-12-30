# jogador automático: uma ação a cada REACT s, escolhe a rota com mais folga e desvia quando prevê choque
from playwright.sync_api import sync_playwright as P
JS=r"""
([lvl,react,look,N])=>{const out=[];requestAnimationFrame=()=>0;
const plan=(a,f,pts)=>{const o=[];let x=f.x,y=f.y;for(const q of pts){const d=Math.hypot(q.x-x,q.y-y),n=Math.max(1,Math.ceil(d/8));for(let i=1;i<=n;i++)o.push({x:x+(q.x-x)*i/n,y:y+(q.y-y)*i/n});x=q.x;y=q.y}return o};
const pos=(a,f,p,land,T)=>{let go=a.C().fly[f.k].v*a.rule().m*T*(land?1.25:1),x=f.x,y=f.y;for(const q of p){const d=Math.hypot(q.x-x,q.y-y);if(d>=go)return[x+(q.x-x)*go/(d||1),y+(q.y-y)*go/(d||1)];go-=d;x=q.x;y=q.y}return land?null:[x+Math.cos(f.a)*go,y+Math.sin(f.a)*go]};
const clear=(a,f,p,land)=>{let m=99,tt=99;for(let T=.15;T<look;T+=.2){const u=pos(a,f,p,land,T);if(!u)break;for(const o of a.S.fl){if(o===f)continue;const v=pos(a,o,o.p,o.land,T);if(!v)continue;const d=Math.hypot(u[0]-v[0],u[1]-v[1]);if(d<m){m=d}if(d<42&&tt>98)tt=T}if(a.C().rule==='cable'){const k=a.S.T;a.S.T=k+T;for(const o of a.cabins()){const d=Math.hypot(u[0]-o.x,u[1]-o.y);if(d<m)m=d;if(d<42&&tt>98)tt=T}a.S.T=k}for(const o of a.S.rv){const d=Math.hypot(u[0]-o.x-o.d*80*T,u[1]-o.y);if(d<m)m=d;if(d<36&&tt>98)tt=T}}return[m,tt]};
for(let r=0;r<N;r++){BG(lvl);let t=0,next=0;while(G().S.mode==='play'&&t<1500){t+=1/30;ST(1/30);if((t*30|0)%240===0)PT();if(t>=next&&G().S.mode==='play'){next=t+react*(.7+Math.random()*.6);const a=G();let best=null,bt=99;
 for(const f of a.S.fl){if(!f.in||f.s<.75)continue;const [m,tt]=clear(a,f,f.p,f.land);const pr=m<42?tt:f.land&&(!a.S.map||a.S.map[f.k]===f.z||true)?99:20;if(pr<bt){bt=pr;best=f}}
 if(best){const f=best,q=a.tg[a.Z(f.k)],c=[[q]];for(let i=0;i<14;i++)c.push([{x:30+Math.random()*(a.W-60),y:100+Math.random()*(a.H*.5)},q]);let bs=-1,bp;for(const p of c){const z=plan(a,f,p);if(a.C().rule==='tower'&&z.some(q=>a.inTower(q.x,q.y)))continue;const s=Math.min(60,clear(a,f,z,true)[0])-z.length*.12;if(s>bs){bs=s;bp=z}}if(bp){f.p=bp;f.land=true;f.z=a.Z(f.k);f.s=1}}}}
 out.push([G().S.score,G().S.st+1,Math.round(t)])}
return out}"""
with P() as p:
    b=p.chromium.launch(); g=b.new_page(viewport={'width':390,'height':760}); g.on('pageerror',lambda e:print('ERR',e)); g.route('**/fonts.g*/**',lambda r:r.abort())
    g.goto('file:///home/claude/liu/test.html'); g.wait_for_timeout(300)
    # o desenho da cidade não interessa à simulação
    import sys
    for name,re_,lk in (('normal',1.0,1.4),):
        for l in map(int,sys.argv[1:]):
            o=g.evaluate(JS,[l,re_,lk,12]); print(name,l,'meta',g.evaluate(f"(BG({l}),G().rule().goal)"),sorted(map(tuple,o)),flush=True)
    b.close()
