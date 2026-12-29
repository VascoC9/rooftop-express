# servidor a fingir, com as mesmas respostas do verdadeiro
from playwright.sync_api import sync_playwright as P
import json,re
DB=dict(users=0,players={'kim':dict(nick='Kim',cc='KR')},calls=[],scores={},friends=[],down=False,tok=0)
def h(r):
    q=r.request; u=q.url; b=json.loads(q.post_data or '{}'); A=q.headers.get('authorization','')
    if q.method=='OPTIONS': return r.fulfill(status=204,headers={'access-control-allow-origin':'*','access-control-allow-headers':'*','access-control-allow-methods':'*'})
    def ok(x,s=200): r.fulfill(status=s,headers={'access-control-allow-origin':'*','content-type':'application/json'},body=json.dumps(x))
    if DB['down']: return r.abort()
    DB['calls'].append((u.split('.co')[1],b))
    assert q.headers['apikey'].startswith('sb_publishable_')
    if '/settings' in u: return ok({'external':{'google':False}})
    if '/signup' in u: DB['users']+=1; return ok(dict(access_token='T1',refresh_token='R1',expires_in=DB.get('exp',3600)))
    if 'refresh_token' in u: DB['tok']+=1; return ok(dict(access_token='T2',refresh_token='R2',expires_in=3600))
    f=u.split('/')[-1]; assert A.startswith('Bearer T'),A
    if f=='set_player':
        if b['n'].lower() in('kim','vásco'): return ok('taken')
        DB['me']=dict(nick=b['n'],cc=b['c']); return ok('ok')
    if f=='me': return ok({**DB.get('me',{}),'code':'RX-4RJ36X'} if DB.get('me') else None)
    if f=='submit': DB['scores'][(b['m'],b['old'])]=b; return ok('ok')
    if f=='board':
        rows=[dict(pos=1,nick='Kim',cc='KR',points=300,me=False)]
        if DB.get('me'): rows.append(dict(pos=2,**DB['me'],points=212,me=True))
        return ok(dict(total=2,rows=rows))
    if f=='add_friend': return ok('ok' if b['cd']=='ABCDEF' else 'badcode')
    if f=='list_friends': return ok([dict(code='RX-ABCDEF',nick='Kim',cc='KR')])
    ok('ok')
with P() as p:
    b=p.chromium.launch(); s=open('online.html').read(); hook="self.G=()=>({get S(){return S},M});self.AU={mayhem,show,BOARD,begin};"; assert s.count('/*TEST*/')==1; open('on.html','w').write(s.replace('/*TEST*/',hook))
    c=b.new_context(viewport={'width':390,'height':844},locale='pt-PT'); g=c.new_page(); g.on('pageerror',lambda e:print('ERR',str(e)[:300])); g.route('**/fonts.g*/**',lambda r:r.abort()); g.route('https://qrmeyouovtpmiqkxzceu.supabase.co/**',h)
    g.goto('file:///home/claude/liu/on.html'); g.evaluate("x=>localStorage.setItem('liu-test',x)",json.dumps(dict(lang='pt',tut=True,done={'1':3},rec={'tour':212},seen={'mayhem':1,'faro':1},tro={}))); g.reload(); g.wait_for_timeout(300)
    g.click('#rank'); g.wait_for_timeout(200); print('sem nome:',g.inner_text('#bh'),'| contas criadas',DB['users'],'| pedidos',len(DB['calls'])); g.evaluate("document.querySelector('#bw').click()"); g.fill('#ni','Kim'); g.click('#nk'); g.wait_for_timeout(200); print(g.inner_text('#fe')); g.screenshot(path='y0.png')
    g.fill('#ni','Vasco'); g.click('#nk'); g.wait_for_timeout(400); print('entrou:',g.inner_text('#bl').split('\n'),'| contas',DB['users'],'| antigos',DB['scores']); g.screenshot(path='y1.png')
    g.click('#bi'); g.wait_for_timeout(200); g.fill('#fc','zzzzzz'); g.click('#nk'); g.wait_for_timeout(100); print(g.inner_text('#fe')); g.screenshot(path='y2.png'); g.fill('#fc','rx-abcdef'); g.click('#nk'); g.wait_for_timeout(200); print('fechou',not g.is_visible('#crd'))
    # sem rede: guarda e envia depois
    DB['down']=True; DB['scores'].clear(); g.evaluate("()=>{AU.mayhem();const S=G().S;S.score=77;S.T=60;AU.show('over')}"); g.wait_for_timeout(200); print('guardado',g.evaluate("G().M.out")); g.click('#mmenu'); g.wait_for_timeout(200)
    g.evaluate("()=>{AU.begin(0,false,5);G().S.score=99;AU.show('over')}"); print('comecar a meio nao conta',g.evaluate("G().M.out")); g.click('#mmenu')
    if not g.is_visible('#rank'): g.click('#back')
    while not g.is_visible('#rank'): g.click('#back')
    g.click('#rank'); g.wait_for_timeout(300); print('sem rede:',g.inner_text('#bh')); DB['down']=False; g.click('#bk [data-k=may]'); g.wait_for_timeout(300); print('enviou',DB['scores'],g.evaluate("G().M.out"))
    g.evaluate("()=>{G().M.ses.x=0}"); g.click('#bs [data-k=world]'); g.wait_for_timeout(300); print('renovou sessao',DB['tok'],g.locator('#bl li').count())
    g.evaluate("document.querySelector('#bw').click()"); g.click('#nd'); print(g.inner_text('#nd')); g.click('#nd'); g.wait_for_timeout(200); print('apagado',g.evaluate("[G().M.pl.nick,G().M.ses??null]"))
    g=b.new_page(viewport={'width':390,'height':844}); g.on('pageerror',lambda e:print('ERR',str(e)[:300])); g.route('**/fonts.g*/**',lambda r:r.abort()); g.goto('file:///home/claude/liu/t.html'); g.evaluate("x=>localStorage.setItem('liu-test',x)",json.dumps(dict(lang='pt',tut=True,done={'1':3},rec={'tour':212},seen={},tro={}))); g.reload(); g.click('#rank'); print('inventados:',g.inner_text('#bh')); g.evaluate("document.querySelector('#bw').click()"); g.fill('#ni','GAIVOTA vip'); g.click('#nk'); print(g.inner_text('#fe')); g.fill('#ni','Vasco'); g.click('#nk'); g.click('#bt [data-k=ever]'); g.wait_for_timeout(100); g.screenshot(path='y3.png'); b.close()
from PIL import Image
o=Image.new('RGB',(1600,844),'#888')
for i in range(4):o.paste(Image.open(f'y{i}.png').convert('RGB'),(i*400,0))
o.save('q9.png')
