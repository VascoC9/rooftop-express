from playwright.sync_api import sync_playwright as P
import json
exec(open('t_ads.py').read().split('with P() as p:')[0])
F=F.replace("if(p!=='AdMob')return;","if(p==='Compras')return m==='preco'?{preco:'1,99 €'}:{paid:false};if(p!=='AdMob')return;")+"navigator.share=async x=>{self.SH=x.text};"
with P() as p:
    b=p.chromium.launch();h=open('www/index.html').read();a='const hot=self.claude?.hot;'
    open('tt.html','w').write(h.replace(a,"self.G=()=>({S,M,TRO});self.A={b:l=>begin(l),s:m=>show(m),set(){view='set';home()},menu:()=>menu()};"+a)); st={};C=[]
    def net(r):
        q=r.request;H={'access-control-allow-origin':'*','access-control-allow-headers':'*','content-type':'application/json'}
        if q.method=='OPTIONS':return r.fulfill(status=204,headers=H)
        u=q.url;C.append((u.split('/')[-1],q.post_data)); j='ok'
        if u.endswith('perks'):j=st['perks']
        elif u.endswith('rpc/me'):j={'nick':'Vasco','cc':'PT','code':'RX-ABC234'}
        elif 'friends' in u or 'board' in u:j=[]
        r.fulfill(status=200,headers=H,body=json.dumps(j))
    def new(M,lang='pt'):
        C.clear();x=b.new_context(viewport={'width':393,'height':852},device_scale_factor=2);x.route('https://qrmeyouovtpmiqkxzceu.supabase.co/**',net);x.route('**/fonts.g*/**',lambda r:r.abort());g=x.new_page();g.on('pageerror',lambda e:print('ERR',str(e)[:200]));g.add_init_script(F);g.goto('file:///home/claude/app/tt.html')
        D=dict(lang=lang,tut=True,done={'1':3},seen={'faro':1,'porto':1},rec={},tro={},pl=dict(nick='Vasco',cc='PT',fr=0),ses=dict(a='A',r='R',x=9e12));D.update(M);g.evaluate("m=>localStorage.setItem('liu',m)",json.dumps(D));g.reload();g.wait_for_timeout(900);return g
    pk=lambda:[d for u,d in C if u=='perks']
    st['perks']={'secs':0,'friends':0,'days':0};g=new({'done':{str(i):3 for i in range(1,5)}});print('antes do 5:',pk());C.clear();g.evaluate("A.b(5);G().M.done[5]=3;A.s('won')");g.wait_for_timeout(300);print('chegou ao 5:',pk())
    st['perks']={'secs':432000,'friends':1,'days':5};g=new({'inv':0,'invd':0,'done':{str(i):3 for i in range(1,16)}});g.wait_for_timeout(300);print('aviso:',g.inner_text('#ban') if g.is_visible('#ban') else '-');g.screenshot(path='i0.png');print('trofeu:',g.evaluate("!!G().M.tro.inv"))
    for i in range(4):g.evaluate("A.b(15)");g.evaluate("A.s('over')")
    g.wait_for_timeout(200);print('anuncios:',g.evaluate("LOG.filter(x=>x==='showInterstitial').length"),g.inner_text('#mad').split('\n')[0],g.is_visible('#mb'));g.evaluate("A.menu();A.set()");g.wait_for_timeout(200);print(g.inner_text('#by').replace('\n',' | '))
    g.evaluate("G().M.adf=Date.now()-1;A.menu()");g.wait_for_timeout(300);print('acabou o premio, anuncios voltam:',g.evaluate("LOG.includes('prepareInterstitial')"))
    print('platina',g.evaluate("(()=>{const T=G().TRO,q=T.at(-1);return[T.length,q.id,q.n]})()"))
    for l in('pt','en','es','fr','ko','ja','zh'):
        g=new({},l);g.evaluate("document.querySelector('#rank').click()");g.wait_for_timeout(150);g.click('#bi');g.wait_for_timeout(300);g.click('#ns');g.wait_for_timeout(100);print(l,repr(g.evaluate('SH')),'undefined' in g.inner_text('#crd'))
        if l=='pt':g.screenshot(path='i1.png')
    b.close()
from PIL import Image
o=Image.new('RGB',(800,852));[o.paste(Image.open(f'i{i}.png').convert('RGB').resize((393,852)),(i*405,0)) for i in(0,1)];o.save('i.png')
