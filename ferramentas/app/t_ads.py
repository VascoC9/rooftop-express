from playwright.sync_api import sync_playwright as P
import json
F="""self.LOG=[];self.L={};self.AUTO=true;self.REWARD=true;
self.Capacitor={nativeCallback:(p,m,o,f)=>{if(m==='addListener')L[o.eventName]=f},nativePromise:async(p,m,o)=>{if(p!=='AdMob')return;LOG.push(m);
if(m==='requestConsentInfo')return{isConsentFormAvailable:true,status:self.OK_?'OBTAINED':'REQUIRED',canRequestAds:!!self.OK_,privacyOptionsRequirementStatus:'REQUIRED'};if(m==='showConsentForm'||m==='showPrivacyOptionsForm'){OK_=1;return{status:'OBTAINED',canRequestAds:true,privacyOptionsRequirementStatus:'REQUIRED'}}
if(m==='showInterstitial')setTimeout(()=>L.interstitialAdDismissed({}),150);
if(m==='showRewardVideoAd'){setTimeout(()=>{if(REWARD)L.onRewardedVideoAdReward({});setTimeout(()=>L.onRewardedVideoAdDismissed({}),50)},100);return new Promise(()=>{})}return{}}};"""
with P() as p:
    b=p.chromium.launch(); h=open('www/index.html').read()
    for k,v in(('top','59px'),('bottom','34px'),('left','0px'),('right','0px')):h=h.replace(f'env(safe-area-inset-{k})',v)
    a='const hot=self.claude?.hot;'; assert h.count(a)==1
    h=h.replace(a,"self.G=()=>({S,M});self.A={get begin(){return begin},get mayhem(){return mayhem},get show(){return show},get menu(){return menu},set(){view='set';home()}};"+a); open('tt.html','w').write(h)
    x=b.new_context(viewport={'width':393,'height':852},locale='pt-PT',device_scale_factor=2); sent=[]
    def net(r):
        if 'submit' in r.request.url: sent.append(json.loads(r.request.post_data)['pts'])
        r.fulfill(status=200,headers={'access-control-allow-origin':'*','access-control-allow-headers':'*','content-type':'application/json'},body='"ok"')
    x.route('https://qrmeyouovtpmiqkxzceu.supabase.co/**',net); x.route('**/fonts.g*/**',lambda r:r.abort())
    def new(M):
        g=x.new_page(); g.on('pageerror',lambda e:print('ERR',str(e)[:300])); g.add_init_script(F); g.goto('file:///home/claude/app/tt.html'); g.evaluate("m=>localStorage.setItem('liu',m)",json.dumps(M)); g.reload(); g.wait_for_timeout(500); return g
    base=dict(lang='pt',tut=True,done={str(i):3 for i in range(1,31)},seen={'faro':1,'porto':1,'lisboa':1,'mayhem':1},rec={},tro={},ses=dict(a='T',r='R',e=9e12,x=9e12),nick='Vasco',me=dict(nick='Vasco',cc='PT',code='X'))
    ev=lambda g,s:g.evaluate(s); n=lambda g,k:ev(g,f"LOG.filter(q=>q==='{k}').length")
    def over(g): ev(g,"A.show('over')"); g.wait_for_timeout(60)
    g=new(base)
    for l in(1,2,3,4,5): ev(g,f"A.begin({l})"); over(g)
    ev(g,"A.begin(6)"); print('niveis 1-10 sem anuncio:',n(g,'showInterstitial')==0)
    for i in range(3): ev(g,"A.begin(15)"); over(g)
    print('antes do 4.o jogo:',n(g,'showInterstitial')); g.click('#mgo'); g.wait_for_timeout(40); print('ainda nao comecou:',ev(g,"G().S.mode")=='over'); g.wait_for_timeout(300); print('depois:',n(g,'showInterstitial'),ev(g,"G().S.mode"),ev(g,"G().S.lvl"))
    ev(g,"G().S.score=4;G().S.lives=0"); over(g); g.wait_for_timeout(200); g.screenshot(path='r1.png'); print('oferta',g.is_visible('#mad'),g.inner_text('#mad'))
    g.click('#mad'); g.wait_for_timeout(400); print('continuou',ev(g,"[G().S.mode,G().S.lives,G().S.score,G().S.lvl]")); g.wait_for_timeout(200); g.screenshot(path='r2.png'); over(g); print('so uma vez:',not g.is_visible('#mad'))
    ev(g,"REWARD=false;A.begin(16)"); over(g); g.wait_for_timeout(100); g.click('#mad'); g.wait_for_timeout(400); print('fechou a meio, nao ganha:',ev(g,"G().S.mode")); print('volta a poder',g.is_visible('#mad'))
    ev(g,"REWARD=true;A.menu()"); ev(g,"A.mayhem()"); g.wait_for_timeout(300); ev(g,"G().S.score=50;G().S.T=60"); over(g); g.wait_for_timeout(100); s1=list(sent); g.click('#mad'); g.wait_for_timeout(400); ev(g,"G().S.score=80;G().S.T=90"); over(g); g.wait_for_timeout(300); print('tabela: durante a oferta',s1,'no fim',sent,ev(g,"G().M.out"))
    g=new({**base,'paid':True}); ev(g,"A.begin(15)"); over(g); print('pagou:',g.inner_text('#mad'),n(g,'initialize')); g.click('#mad'); g.wait_for_timeout(100); print(ev(g,"G().S.mode"))
    for l in('en','es','fr','ko','ja','zh'):
        g=new({**base,'lang':l}); ev(g,"A.begin(15)"); over(g); g.wait_for_timeout(100); print(l,g.inner_text('#mad').replace('\n',' '),g.evaluate("document.querySelector('#mad').scrollWidth<=document.querySelector('#mad').clientWidth"))
    g=new(base); g.click('#me_') if g.query_selector('#me_') else ev(g,"A.set()"); g.wait_for_timeout(200); print('definicoes:',g.inner_text('#pv').split('\n')); g.screenshot(path='pv.png'); g.click('#pa'); g.wait_for_timeout(100); print(ev(g,'LOG.slice(-6)'),ev(g,'ADS_.try_()'))
    b.close()
from PIL import Image
o=Image.new('RGB',(800,852));[o.paste(Image.open(f'r{i+1}.png').convert('RGB').resize((393,852)),(i*405,0)) for i in(0,1)];o.save('r.png')
