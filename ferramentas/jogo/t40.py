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
    b=p.chromium.launch()
    def pg(f,M):
        s=open(f).read().replace('/*TEST*/',"self.G=()=>({get S(){return S},M});self.AU={show,BOARD};")
        c=b.new_context(viewport={'width':390,'height':844},locale='pt-PT');g=c.new_page();g.on('pageerror',lambda e:print('ERR',str(e)[:300]));g.route('**/fonts.g*/**',lambda r:r.abort());g.route('https://qrmeyouovtpmiqkxzceu.supabase.co/**',h);g.route('https://jogo.test/**',lambda r:r.fulfill(status=200,content_type='text/html',body=s))
        g.goto('https://jogo.test/');K='liu-test' if f=='online.html' else 'liu';g.evaluate("([k,x])=>localStorage.setItem(k,x)",[K,json.dumps({**dict(lang='pt',tut=True,seen={},tro={},rec={}),**M})]);g.reload();g.wait_for_timeout(300);return g
    D['google']=True
    g=pg('online.html',dict(done={'401':1,'430':3},rec={'may':38}));g.click('#rank');g.evaluate("document.querySelector('#bw').click()");g.fill('#ni','Vasco');g.click('#nk');g.wait_for_timeout(300);g.evaluate("document.querySelector('#bw').click()");g.wait_for_timeout(200);g.click('#ng');g.wait_for_timeout(1200);print('testes ->',D['save'].keys(),D['save']['test']['done'])
    D['gme']=D['me'];n=pg('oficial-online.html',dict(done={str(i):3 for i in [*range(1,21),*range(26,36)]},rec={'tour':212,'may':64},tro={'d':1798380000000}));print('versao de testes visivel?',n.locator('#tv').count());n.click('#rank');n.evaluate("document.querySelector('#bw').click()");n.wait_for_timeout(200);n.click('#ng');n.wait_for_timeout(1500)
    print('oficial ->',n.evaluate("[G().M.pl.nick,Object.keys(G().M.done).length,G().M.done[430]??'sem niveis dos testes',G().M.rec]"));print('na conta',len(D['save']['done']),D['save']['test']['done'],D['save']['tro'].get('d'))
    g.reload();g.wait_for_timeout(800);print('testes depois',g.evaluate("G().M.done"),len(D['save']['done']))
    o=pg('oficial-online.html',{});o.click('#rank');o.evaluate("document.querySelector('#bw').click()");o.wait_for_timeout(200);o.click('#ng');o.wait_for_timeout(1500);print('telemovel novo no oficial',o.evaluate("[G().M.pl.nick,Object.keys(G().M.done).length,G().M.done[430]??'limpo']"));b.close()
