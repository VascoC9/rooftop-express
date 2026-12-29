from playwright.sync_api import sync_playwright as P
import json
exec(open('t_ads.py').read().split('with P() as p:')[0])
F=F.replace("if(p!=='AdMob')return;","if(p==='Compras'){LOG.push(m);if(m==='estado')return{paid:!!self.OWN};if(m==='preco'){if(self.NOP)throw{code:'vazio'};return{preco:'1,99 €'}}if(m==='comprar'){if(self.BAD)throw{code:'erro'};return{fim:self.FIM||'ok'}}if(m==='restaurar')return{paid:!!self.OLD};return}if(p!=='AdMob')return;")
with P() as p:
    b=p.chromium.launch();h=open('www/index.html').read();a='const hot=self.claude?.hot;'
    for k,v in(('top','59px'),('bottom','34px'),('left','0px'),('right','0px')):h=h.replace(f'env(safe-area-inset-{k})',v)
    open('tt.html','w').write(h.replace(a,"self.G=()=>({S,M});self.A={b:l=>begin(l),s:m=>show(m),set(){view='set';home()}};"+a))
    def new(pre='',lang='pt',paid=None):
        x=b.new_context(viewport={'width':393,'height':852},device_scale_factor=2);x.route('**/*.co/**',lambda r:r.abort());g=x.new_page();g.on('pageerror',lambda e:print('ERR',str(e)[:300]));g.add_init_script(F+pre);g.goto('file:///home/claude/app/tt.html')
        M=dict(lang=lang,tut=True,done={'1':3,'15':3},seen={'porto':1},rec={},tro={})
        if paid:M['paid']=True
        g.evaluate("m=>localStorage.setItem('liu',m)",json.dumps(M));g.reload();g.wait_for_timeout(500);g.evaluate("A.set()");g.wait_for_timeout(200);return g
    T=lambda g:g.inner_text('#by').replace('\n',' | ') if g.is_visible('#by') else '(escondido)'
    pg=lambda g:g.evaluate("!!G().M.paid")
    g=new();print(T(g));g.wait_for_timeout(3500);g.locator('#pv').scroll_into_view_if_needed();g.screenshot(path='c.png');g.click('#bb');g.wait_for_timeout(100);print('comprou',T(g),pg(g),g.query_selector('#pa'))
    g.evaluate("for(let i=0;i<4;i++){A.b(15);A.s('over')}");g.click('#mgo');g.wait_for_timeout(300);print('anuncios depois de pagar:',g.evaluate("LOG.filter(x=>x.startsWith('show')&&x!=='showConsentForm')"))
    for q,n in(("FIM='cancel';",'cancelou'),("FIM='espera';",'espera'),("BAD=1;",'falhou')):g=new('self.'+q);g.click('#bb');g.wait_for_timeout(100);print(n,T(g).split(' | ')[-1],pg(g))
    g=new();g.click('#br');g.wait_for_timeout(100);print('restaurar vazio:',T(g).split(' | ')[-1])
    g=new('self.OLD=1;');g.click('#br');g.wait_for_timeout(100);print('restaurar:',T(g))
    g=new('self.OWN=1;');print('telemovel novo com a mesma conta Apple:',T(g),g.evaluate("LOG.includes('requestConsentInfo')"))
    g=new('',paid=True);print('reembolsada:',pg(g),g.evaluate("LOG.includes('requestConsentInfo')"))
    g=new('self.NOP=1;');print('sem produto:',T(g))
    for l in('en','es','fr','ko','ja','zh'):g=new(lang=l);print(l,T(g),g.evaluate("document.querySelector('#bb').scrollWidth<=document.querySelector('#bb').clientWidth"))
    b.close()
