import json,sys,os
from playwright.sync_api import sync_playwright as P
s=open('/home/claude/app/www/index.html',encoding='utf8').read();a='const hot=self.claude?.hot;';assert s.count(a)==1
JS=r"""self.EV=c=>eval(c);self.CENA=(id,lv,p,L,may)=>{const Q=i=>CITY.findIndex(c=>c.id===i);
 if(may)mayhem();else begin(CITY[Q(id)].from+lv);S.wait=99;S.gw=S.gw2=99;S.fl=[];fx=[];if(!may){S.score=Math.round(rule().goal*p)}else S.score=p;light();show('play');clearTimeout(signT);$('ban').hidden=true;
 const curve=(q,bend=0)=>{const z=tg[Z(q.k)],mx=(q.x+z.x)/2+bend,my=Math.min(q.y,z.y)+Math.abs(z.y-q.y)*.25,r=[];for(let i=1;i<=26;i++){const u=i/26;r.push({x:(1-u)**2*q.x+2*(1-u)*u*mx+u*u*z.x,y:(1-u)**2*q.y+2*(1-u)*u*my+u*u*z.y})}return r};
 for(const [k,x,y,a,b,d] of L){const q={id:S.id++,k,x:x*W,y:y*H,a:a||0,p:[],land:false,s:1,in:true};if(d)q.d=d;if((d||C().fly[k]?.d)==='pizza')q.hot=q.hot0=20,q.hot=13;S.fl.push(q);if(b!==undefined&&b!==null){q.p=curve(q,b);q.land=true;q.z=Z(q.k)}else if(b===null){q.p=curve(q,40).slice(0,15)}}};
self.MENU=v=>{view=v;home();$('start').scrollTop=0};"""
open('jogo.html','w',encoding='utf8').write(s.replace(a,JS+a))
LG=sys.argv[1].split(',') if len(sys.argv)>1 else ['en','pt','es','fr','ko','ja','zh']
CC=dict(en='US',pt='PT',es='ES',fr='FR',ko='KR',ja='JP',zh='CN')
N=dict(en=['Emma','Max','Olivia','Leo','Grace'],pt=['Sara','Max','Inês','Leo','Tiago'],es=['Lucía','Max','Mateo','Vera','Hugo'],fr=['Chloé','Max','Louis','Léa','Hugo'],ko=['지우','Max','민준','하린','도윤'],ja=['さくら','Max','はると','ゆい','れん'],zh=['小雨','Max','子轩','欣怡','浩然'])
C=[("lisboa",6,.62,[[0,.2,.2,.3,30],[1,.8,.2,2.8,None],[2,.13,.42,-.3,60],[1,.52,.34,1.2,-30],[0,.84,.45,3,-40]]),
 ("paris",7,.7,[[1,.2,.2,.3,40],[2,.78,.23,2.8,None],[0,.48,.3,2,-60],[2,.14,.42,-.4,50],[0,.86,.44,3,-30]]),
 ("venice",7,.55,[[0,.18,.2,.3,40],[1,.8,.22,2.9,-20],[2,.45,.3,0,None],[0,.85,.42,3,-30],[1,.15,.44,0,40]])]
with P() as p:
    b=p.chromium.launch()
    def net(l):
        def h(r):
            q=r.request;H={'access-control-allow-origin':'*','access-control-allow-headers':'*','content-type':'application/json'}
            if q.method=='OPTIONS':return r.fulfill(status=204,headers=H)
            u=q.url;pts=[412,376,341,298,255];rows=[dict(pos=i+1,nick=n,cc=CC[l] if i!=1 else 'GB',points=pts[i],me=i==2) for i,n in enumerate(N[l])]
            j={'rows':rows} if 'board' in u else {'external':{'google':True,'apple':True}} if 'settings' in u else {'secs':0,'friends':0,'days':0} if 'perks' in u else 'ok'
            r.fulfill(status=200,headers=H,body=json.dumps(j))
        return h
    for l in LG:
        x=b.new_context(viewport={'width':393,'height':852},device_scale_factor=3,is_mobile=True,has_touch=True);x.route('https://qrmeyouovtpmiqkxzceu.supabase.co/**',net(l));g=x.new_page();g.on('pageerror',lambda e:print('ERR',str(e)[:200]));g.clock.install(time='2027-05-12T15:00:00')
        g.goto('file:///home/claude/loja/jogo.html')
        lv=[*range(1,31),*range(101,125),*range(201,222),*range(301,318),*range(401,416)]
        T=1778000000000
        D=dict(lang=l,tut=True,done={str(i):3 if i%4 else 2 for i in lv},seen={k:1 for k in 'faro porto lisboa london bath edinburgh paris lyon nice seville madrid barcelona rome florence venice mayhem'.split()},rec={'tour':341,'may':87},tro={},st=dict(t=31400,d=2140,c=163),pl=dict(nick=N[l][2],cc=CC[l],fr=3),ses=dict(a='A',r='R',x=9e15),goo=True)
        g.evaluate("m=>localStorage.setItem('liu',m)",json.dumps(D));g.reload();g.clock.run_for(600)
        if l==LG[0]:print(g.evaluate("EV('JSON.stringify([CITY.map(c=>c.id+c.from),W,H,Object.keys(T_??{}).length])')") if 0 else g.evaluate("EV('CITY.map(c=>c.id+c.from).join()')"))
        def snap(n):g.clock.run_for(50);g.screenshot(path=f'raw/{l}{n}.png')
        os.makedirs('raw',exist_ok=True)
        g.evaluate("([a,b,c,d])=>CENA(a,b,c,d)",C[0]);g.clock.run_for(12000)
        for n,(c,lv_,pr,L) in enumerate(C):g.evaluate("([a,b,c,d])=>CENA(a,b,c,d)",[c,lv_,pr,L]);snap(n+1)
        g.evaluate("L=>CENA(0,0,34,L,true)",[[0,.2,.18,.3,40,'dragon'],[1,.52,.2,1,None,'paella'],[2,.82,.2,2.8,-40,'plane'],[0,.35,.32,0,-30,'tram'],[1,.78,.36,3,30,'nata'],[2,.13,.42,0,50,'teapot'],[0,.88,.48,3,-40,'vespa'],[1,.48,.45,1.3,20,'pizza']]);snap(4)
        g.evaluate("EV('keep()')");g.reload();g.clock.run_for(600);g.evaluate("MENU('top')");g.clock.run_for(900);snap(5)
        g.evaluate("MENU('tro')");g.clock.run_for(300);snap(6)
        g.evaluate("MENU('map')");g.clock.run_for(1500);snap(7)
        x.close()
