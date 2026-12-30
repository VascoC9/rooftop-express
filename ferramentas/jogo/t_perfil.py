from playwright.sync_api import sync_playwright as P
from PIL import Image
import json,sys
f=sys.argv[1] if len(sys.argv)>1 else 'oficial-online.html'
with P() as p:
    b=p.chromium.launch();fs=[]
    def net(r):
        q=r.request;H={'access-control-allow-origin':'*','access-control-allow-headers':'*','content-type':'application/json'}
        if q.method=='OPTIONS':return r.fulfill(status=204,headers=H)
        u=q.url;j={'rows':[{'pos':1,'nick':'Sara','cc':'PT','points':120,'me':False},{'pos':2,'nick':'Vasco','cc':'PT','points':88,'me':True}]} if 'board' in u else {'external':{'google':True,'apple':False}} if 'settings' in u else 'ok'
        r.fulfill(status=200,headers=H,body=json.dumps(j))
    for l,nick in(('pt',''),('pt','Vasco'),('en',''),('fr',''),('ko',''),('ja','')):
        x=b.new_context(viewport={'width':393,'height':800});x.route('https://qrmeyouovtpmiqkxzceu.supabase.co/**',net);x.route('**/fonts.g*/**',lambda r:r.abort());g=x.new_page();g.on('pageerror',lambda e:print('ERR',str(e)[:200]));g.goto(f'file:///home/claude/liu/{f}')
        D=dict(lang=l,tut=True,done={'1':3},seen={},rec={'tour':88},tro={},pl=dict(nick=nick,cc='PT',fr=0));D.update({'ses':dict(a='A',r='R',x=9e12)} if nick else {});g.evaluate("m=>localStorage.setItem('liu',m)",json.dumps(D));g.reload();g.wait_for_timeout(400)
        g.evaluate("document.querySelector('#rank').click()");g.wait_for_timeout(400);print(l,nick or '-','tabela:',g.is_visible('#ent') and g.inner_text('#ent'),'jogador visível:',g.is_visible('#bw'))
        if l=='pt':n=f'pf{len(fs)}.png';g.screenshot(path=n);fs.append(n)
        if not nick:g.click('#ent')
        else:g.click('#back');g.evaluate("document.querySelector('#cup').click()")
        g.wait_for_timeout(300);
        if not nick:print('   abre o login:',g.is_visible('#crd'),g.is_visible('#ni'));g.click('#nx')
        g.wait_for_timeout(150);print('   perfil:',g.inner_text('#bw').replace('\n',' '),g.evaluate("document.documentElement.scrollWidth"))
        if l=='pt':n=f'pf{len(fs)}.png';g.screenshot(path=n);fs.append(n)
        g.evaluate("document.querySelector('#mtab [data-k=tro]')?.click()");assert not g.is_visible('#bw')
    b.close()
o=Image.new('RGB',(1600,800))
for i,n in enumerate(fs):o.paste(Image.open(n).convert('RGB'),(i*400,0))
o.save('pf.png')
