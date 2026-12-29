from playwright.sync_api import sync_playwright as P
import json,hashlib,base64,re
from urllib.parse import urlparse,parse_qs
D=dict(google=False,ch=None,save=None,calls=[],me=None,exists=False,link=None)
H={'access-control-allow-origin':'*','access-control-allow-headers':'*','access-control-allow-methods':'*'}
def h(r):
    q=r.request;u=urlparse(q.url);a=q.headers.get('authorization','');b=json.loads(q.post_data or '{}');n=u.path.split('/')[-1];Q={k:v[0] for k,v in parse_qs(u.query).items()}
    ok=lambda x:r.fulfill(status=200,headers={**H,'content-type':'application/json'},body=json.dumps(x))
    if q.method=='OPTIONS':return r.fulfill(status=204,headers=H)
    D['calls'].append((n,a[-5:]))
    if n=='settings':return ok({'external':{'google':D['google']}})
    if n=='authorize':
        D['ch']=Q['code_challenge'];D['link']='identities' in u.path;assert Q['redirect_to']=='https://jogo.test/'
        if D['link']:return ok({'url':'https://jogo.test/?error=x&error_code=identity_already_exists' if D['exists'] else 'https://jogo.test/?code=C1'})
        return r.fulfill(status=200,content_type='text/html',body="<script>location.replace('https://jogo.test/?code=C2')</script>")
    if n=='signup':return ok(dict(access_token='ANON1',refresh_token='Ra',expires_in=3600,user=dict(is_anonymous=True)))
    if Q.get('grant_type')=='pkce':
        assert base64.urlsafe_b64encode(hashlib.sha256(b['code_verifier'].encode()).digest()).decode().rstrip('=')==D['ch'],'pkce'
        return ok(dict(access_token='GOOG1',refresh_token='Rg',expires_in=3600,user=dict(is_anonymous=False)))
    if n=='set_player':D['me']=dict(nick=b['n'],cc=b['c'],code='RX-AAAAAA');return ok('ok')
    if n=='me':return ok(D['me'] if a.endswith('ANON1') or not D.get('gme') else D['gme'])
    if n=='get_save':return ok(D['save'])
    if n=='put_save':D['save']=b['d'];return ok('ok')
    if n=='board':return ok(dict(total=0,rows=[]))
    if n=='list_friends':return ok([])
    ok('ok')
with P() as p:
    b=p.chromium.launch();s=open('online.html').read().replace('/*TEST*/',"self.G=()=>({get S(){return S},M});self.AU={show,BOARD};")
    def pg(M):
        c=b.new_context(viewport={'width':390,'height':844},locale='pt-PT');g=c.new_page();g.on('pageerror',lambda e:print('ERR',str(e)[:300]));g.route('**/fonts.g*/**',lambda r:r.abort());g.route('https://qrmeyouovtpmiqkxzceu.supabase.co/**',h);g.route('https://jogo.test/**',lambda r:r.fulfill(status=200,content_type='text/html',body=s))
        g.goto('https://jogo.test/');g.evaluate("x=>localStorage.setItem('liu-test',x)",json.dumps({**dict(lang='pt',tut=True,seen={},tro={},rec={}),**M}));g.reload();g.wait_for_timeout(300);return g
    g=pg(dict(done={'1':3,'2':1},rec={'may':38}));g.click('#rank');g.evaluate("document.querySelector('#bw').click()");g.wait_for_timeout(200);print('google desligado, botao?',g.locator('#ng').count());g.click('#nx');D['google']=True
    g.reload();g.wait_for_timeout(200);g.click('#rank');g.evaluate("document.querySelector('#bw').click()");g.fill('#ni','Vasco');g.click('#nk');g.wait_for_timeout(300);g.evaluate("document.querySelector('#bw').click()");g.wait_for_timeout(200);g.screenshot(path='x0.png');g.click('#ng');g.wait_for_timeout(1200)
    print('ligou',D['link'],g.url,g.evaluate("[G().M.goo,G().M.pl.nick]"),'| guardado',D['save']['done'],D['save']['rec']);g.evaluate("document.querySelector('#bw').click()");g.wait_for_timeout(100);g.screenshot(path='x1.png');print(g.inner_text('#gz').split('\n'))
    # telemovel novo: entra e recupera
    D['gme']=D['me'];n=pg(dict(done={'2':3,'3':1}));n.click('#rank');n.evaluate("document.querySelector('#bw').click()");n.wait_for_timeout(200);n.click('#ng');n.wait_for_timeout(1200);print('novo telemovel',D['link'],n.evaluate("[G().M.pl.nick,G().M.done,G().M.rec]"))
    # telemovel com outro jogador e conta que ja tem
    D['exists']=True;D['calls'].clear();m=pg(dict(done={'4':2}));m.click('#rank');m.evaluate("document.querySelector('#bw').click()");m.fill('#ni','Outro');m.click('#nk');m.wait_for_timeout(300);m.evaluate("document.querySelector('#bw').click()");m.wait_for_timeout(200);m.click('#ng');m.wait_for_timeout(1000);m.screenshot(path='x2.png');print(m.inner_text('#gz').split('\n'));m.click('#ng');m.wait_for_timeout(1200);print('trocou',m.evaluate("[G().M.pl.nick,G().M.done]"),'apagou o antigo',[c for c in D['calls'] if c[0]=='delete_me'])
    m.evaluate("()=>{const S=G().S;G().M.done[9]=3;AU.BOARD.soon()}");m.wait_for_timeout(3000);print('sincroniza ao ganhar',D['save']['done']);print('segredos no save?',[k for k in D['save'] if k in('ses','pl','goo')]);b.close()
from PIL import Image
o=Image.new('RGB',(1200,844),'#888')
for i in range(3):o.paste(Image.open(f'x{i}.png').convert('RGB'),(i*400,0))
o.save('q9.png')
