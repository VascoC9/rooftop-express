from playwright.sync_api import sync_playwright as P
import json
F="""self.LOG=[];self.R={};self.Capacitor={nativeCallback(){},nativePromise:async(p,m,o)=>{if(p==='AdMob')throw 0;if(p!=='Entrar')return;LOG.push([m,o]);if(m==='chave')return{segredo:'SEG',resumo:'RES',hex:'HEX'};const r=R[m];if(r?.code)throw r;return r}};"""
with P() as p:
    b=p.chromium.launch(); h=open('www/index.html').read(); a='const hot=self.claude?.hot;'
    open('tt.html','w').write(h.replace(a,"self.G=()=>M;"+a)); calls=[]; st=dict(exists=False,me={'nick':'Vasco','cc':'PT','code':'RX-AAAAAA'})
    def net(r):
        q=r.request;u=q.url.split('.co')[1];b_=json.loads(q.post_data or 'null');H={'access-control-allow-origin':'*','access-control-allow-headers':'*','content-type':'application/json'}
        if q.method=='OPTIONS':return r.fulfill(status=204,headers=H)
        calls.append((u,b_,q.headers.get('authorization','')));ok=lambda j,s=200:r.fulfill(status=s,headers=H,body=json.dumps(j))
        if 'settings' in u:return ok({'external':{'google':True,'apple':True}})
        if 'identities/authorize' in u:return ok({'url':'https://accounts.google.com/x'})
        if 'id_token' in u or 'pkce' in u:
            if st['exists'] and b_.get('link_identity'):return ok({'error_code':'identity_already_exists','msg':'x'},422)
            return ok(dict(access_token='NEW',refresh_token='R2',expires_in=3600,user={'is_anonymous':False}))
        if u.endswith('rpc/me'):return ok(st['me'])
        if u.endswith('get_save'):return ok(None)
        ok('ok')
    def new(nick='Vasco',ses=True,lang='pt'):
        calls.clear();x=b.new_context(viewport={'width':393,'height':852},device_scale_factor=2);x.route('https://qrmeyouovtpmiqkxzceu.supabase.co/**',net);x.route('**/fonts.g*/**',lambda r:r.abort());g=x.new_page();g.on('pageerror',lambda e:print('ERR',str(e)[:300]));g.add_init_script(F);g.goto('file:///home/claude/app/tt.html')
        M=dict(lang=lang,tut=True,done={'1':3},seen={},rec={'tour':9},tro={},pl=dict(nick=nick,cc='PT',fr=0))
        if ses:M['ses']=dict(a='ANON',r='R1',x=9e12)
        g.evaluate("m=>localStorage.setItem('liu',m)",json.dumps(M));g.reload();g.wait_for_timeout(400);g.evaluate("document.querySelector('#rank').click()");g.wait_for_timeout(200);g.evaluate("document.querySelector('#bw').click()");g.wait_for_timeout(300);return g
    s=lambda g:(g.evaluate("[G().goo,G().pl.nick,G().ses?.a]"),g.inner_text('#fe') if g.is_visible('#crd') else 'fechou')
    k=lambda:[(u,x,h) for u,x,h in calls if 'auth/v1' in u and 'settings' not in u or 'delete' in u]
    g=new();g.screenshot(path='l.png');g.evaluate("R.apple={token:'IDT'}");g.click('[data-w=apple]');g.wait_for_timeout(500);print('apple liga',s(g),k())
    g=new();g.evaluate("R.janela={url:'rooftopexpress://login?code=C1'}");g.click('[data-w=google]');g.wait_for_timeout(500);print('google liga',s(g),k(),g.evaluate("LOG.at(-1)"))
    g=new();g.evaluate("R.apple={code:'cancel'}");g.click('[data-w=apple]');g.wait_for_timeout(300);print('cancelou',s(g))
    st['exists']=True;g=new();g.evaluate("R.apple={token:'IDT'}");g.click('[data-w=apple]');g.wait_for_timeout(500);print('ja existe:',g.inner_text('#gz'));g.click('[data-w=apple]');g.wait_for_timeout(500);print('usa esse',s(g),k())
    g=new();g.evaluate("R.janela={url:'rooftopexpress://login?error=x&error_code=identity_already_exists'}");g.click('[data-w=google]');g.wait_for_timeout(400);print('google ja existe:',g.inner_text('#gz').split('\n'))
    g=new();g.evaluate("R.janela={url:'rooftopexpress://login?error=server_error'}");g.click('[data-w=google]');g.wait_for_timeout(400);print('erro:',s(g))
    st['exists']=False;g=new('',False);g.evaluate("R.apple={token:'IDT'}");g.click('[data-w=apple]');g.wait_for_timeout(500);print('telemovel novo',s(g),k())
    st['me']=None;g=new('',False);g.evaluate("R.apple={token:'IDT'}");g.click('[data-w=apple]');g.wait_for_timeout(500);print('conta nova pede nome:',g.is_visible('#ni'),g.inner_text('#gz').split('\n')); b.close()
