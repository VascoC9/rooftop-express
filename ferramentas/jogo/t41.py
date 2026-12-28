# atualização por cima do jogo oficial: o progresso antigo mantém-se, com e sem servidor
from playwright.sync_api import sync_playwright as P
import json
old=dict(lang='pt',tut=True,done={str(i):3-i%2 for i in [*range(1,21),*range(26,36)]},rec={'tour':212,'may':64},far=9,city=2,seen={'faro':1},st={'d':1500,'x':40,'t':9000},tro={'d':1798380000000},best={'101':20},sv2=1,op={},sd=5,vol={'mus':3},cb=True)
with P() as p:
    b=p.chromium.launch()
    for nome,f in(('antes','/home/claude/online-28dez/rooftop-express/index.html'),('depois','/home/claude/liu/rooftop-express/index.html')):
        g=b.new_page(viewport={'width':390,'height':844}); g.on('pageerror',lambda e:print('ERR',str(e)[:300])); g.route('https://qrmeyouovtpmiqkxzceu.supabase.co/**',lambda r:r.abort()); s=open(f).read()
        g.route('https://j.test/**',(lambda B:(lambda r:r.fulfill(status=200,content_type='text/html',body=B)))(s)); g.goto('https://j.test/'); g.evaluate("x=>{localStorage.setItem('liu',x)}",json.dumps(old)); g.reload(); g.wait_for_timeout(500)
        g.click('#cup'); g.wait_for_timeout(200); x=g.inner_text('#me'); m=json.loads(g.evaluate("localStorage.getItem('liu')")); print(nome,{k:m.get(k)==old[k] for k in old},'pódio',g.locator('#rank').count()); 
        if nome=='antes': a=x
        else: print('estatisticas iguais',a==x)
    g.click('#back'); g.click('#rank'); g.wait_for_timeout(300); print('sem servidor:',g.inner_text('#bh')); g.screenshot(path='r0.png'); g.click('#back'); g.click('#tabs button:nth-child(1)'); print('joga na mesma',g.is_visible('#gg')); b.close()
