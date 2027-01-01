exec(open('t_login.py').read().split("    s=lambda g:")[0].replace("with P() as p:","p=P().start()\nif 1:"))
SAVE=[None];PUT=['ok'];n0=net
def net2(r):
    q=r.request;u=q.url;H={'access-control-allow-origin':'*','access-control-allow-headers':'*','content-type':'application/json'}
    if q.method!='OPTIONS':
        if u.endswith('put_save'):
            if PUT[0] is None:return r.abort()
            SAVE[0]=json.loads(q.post_data)['d'];return r.fulfill(status=200,headers=H,body=json.dumps(PUT[0]))
        if u.endswith('get_save'):return r.fulfill(status=200,headers=H,body=json.dumps(SAVE[0]))
    return n0(r)
def abre(extra):
    x=b.new_context(viewport={'width':393,'height':852});x.route('https://qrmeyouovtpmiqkxzceu.supabase.co/**',net2);x.route('**/fonts.g*/**',lambda r:r.abort());g=x.new_page();g.on('pageerror',lambda e:print('ERR',str(e)[:300]));g.add_init_script(F);g.goto('file:///home/claude/app/tt.html')
    g.evaluate("m=>localStorage.setItem('liu',m)",json.dumps(dict(dict(lang='pt',tut=True,gv=1,sv2=1,fe='ano2027',snd=False,cb=True,done={'1':3,'2':2,'12':3},seen={'faro':1},rec={'tour':90},best={'1':9},tro={'x':1},far={'faro':3},st={'d':50},fest={'ano':12},pl=dict(nick='Vasco',cc='PT',fr=0),ses=dict(a='T',r='R1',x=9e12),goo=1),**extra)));g.reload();g.wait_for_timeout(600);return g
def cartao(g):g.evaluate("document.querySelector('#rank').click()");g.wait_for_timeout(200);g.evaluate("document.querySelector('#bw').click()");g.wait_for_timeout(300)
L=lambda g:json.loads(g.evaluate("localStorage.liu"))
g=abre({});cartao(g);PUT[0]=None;g.click('#no');g.wait_for_timeout(500);print('sem rede: fica',bool(L(g).get('goo')),len(L(g)['done']),g.inner_text('#fe'))
PUT[0]='ok';g.click('#no');g.wait_for_timeout(1200);l=L(g);print('saiu',{k:l.get(k) for k in('done','tro','rec','goo','ses','pl','snd','cb','lang','fest')},'| na conta',sorted(SAVE[0]),len(SAVE[0]['done']));g.screenshot(path='l.png')
st['me']={'nick':'Vasco','cc':'PT','code':'RX-AAAAAA'};cartao(g);g.evaluate("R.apple={token:'IDT'}");g.click('[data-w=apple]');g.wait_for_timeout(900);l=L(g);print('voltou a entrar',l['pl']['nick'],l['done'],l['tro'],l['fest'],l['rec'])
g=abre({});cartao(g);g.click('#nd');g.click('#nd');g.wait_for_timeout(1200);print('apagou',L(g).get('done'),L(g).get('goo'))
g=abre(dict(goo=None));cartao(g);g.click('#nd');g.click('#nd');g.wait_for_timeout(600);print('apagou sem conta: progresso fica',L(g)['done']);b.close();p.stop()
