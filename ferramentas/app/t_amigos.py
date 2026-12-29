from playwright.sync_api import sync_playwright as P
from PIL import Image
import json
st=dict(days=0,secs=0,friends=0,list=[]);calls=[]
def net(r):
    q=r.request;H={'access-control-allow-origin':'*','access-control-allow-headers':'*','content-type':'application/json'}
    if q.method=='OPTIONS':return r.fulfill(status=204,headers=H)
    u=q.url.split('/')[-1];b=q.post_data;calls.append((u,b));j='ok'
    if u=='board':j={'rows':[]}
    if u=='sync':j=st
    if u=='add_friend':
        c=json.loads(b)['cd'];j='badcode' if c=='ZZZZZZ' else 'ok'
        if j=='ok':st['list'].append(dict(nick='Rita',cc='PT',code='RX-'+c,lv=31,inv=None,days=0))
    r.fulfill(status=200,headers=H,body=json.dumps(j))
exec(open('t_ads.py').read().split('with P() as p:')[0].split('F=')[0]) if 0 else None
F=open('t_ads.py').read().split('with P() as p:')[0];ns={};exec(F,ns);F=ns['F'].replace("if(p!=='AdMob')return;","if(p==='Compras'){if(m==='estado')return{paid:false};if(m==='preco')return{preco:'1,99 €'};return}if(p!=='AdMob')return;")
with P() as p:
    b=p.chromium.launch();s=open('www/index.html').read();a='const hot=self.claude?.hot;';open('tt.html','w').write(s.replace(a,"self.EV=c=>eval(c);"+a))
    n=[]
    def foto():f=f'am{len(n)}.png';g.screenshot(path=f);n.append(f)
    x=b.new_context(viewport={'width':393,'height':852},device_scale_factor=2);x.route('https://qrmeyouovtpmiqkxzceu.supabase.co/**',net);g=x.new_page();g.on('pageerror',lambda e:print('ERR',str(e)[:300]));g.add_init_script(F);g.goto('file:///home/claude/app/tt.html')
    g.evaluate("m=>localStorage.setItem('liu',m)",json.dumps(dict(lang='pt',tut=True,done={str(i):3 for i in range(1,9)},seen={'faro':1},rec={},tro={},pl=dict(nick='Vasco',cc='PT',code='RX-FC9KEW'),ses=dict(a='A',r='R',x=9e15),goo=True)));g.reload();g.wait_for_timeout(8000)
    print('sync',[c for c in calls if c[0]=='sync'][:2])
    g.evaluate("document.querySelector('#rank').click()");g.wait_for_timeout(500);foto();g.click('#bi');g.wait_for_timeout(300);foto()
    g.fill('#fc','RX-ZZZZZZ');g.click('#nk');g.wait_for_timeout(200);print('errado:',g.inner_text('#fe'))
    g.fill('#fc','RX-AAAAAA');g.click('#nk');g.wait_for_timeout(400);print('certo:',g.inner_text('#fe'));g.fill('#fc','RX-AAAAAA');g.click('#nk');g.wait_for_timeout(200);print('repetido:',g.inner_text('#fe'))
    st['list'].append(dict(nick='Teste',cc='PT',code='RX-P6J5Z9',lv=3,inv='w',days=0));g.evaluate("document.dispatchEvent(new Event('visibilitychange'))");g.wait_for_timeout(700);print('aviso:',g.inner_text('#toast'));foto()
    st['list'][-1].update(inv='d',lv=5,days=5);st.update(days=5,secs=430000,friends=1);g.evaluate("document.dispatchEvent(new Event('visibilitychange'))");g.wait_for_timeout(3800);print('aviso2:',g.inner_text('#toast'));foto();g.wait_for_timeout(3500);print('aviso3:',g.inner_text('#toast'));
    g.click('#nx');g.click('#back');g.evaluate("document.querySelector('#cup').click()");g.evaluate("document.querySelector('#mtab [data-k=set]')?.click()");g.wait_for_timeout(300);g.locator('#rep').scroll_into_view_if_needed();foto();print(g.get_attribute('#rep a','href')[:400]);
    g.evaluate("EV('M.adf=0;M.inv=0;M.invd=0;ADS.legal()')");g.wait_for_timeout(200);g.locator('#by').scroll_into_view_if_needed();foto()
    for l in('en','es','fr','ko','ja','zh'):
        g.evaluate(f"EV(\"M.lang='{l}';labels?.()\")") if 0 else g.evaluate(f"EV(\"M.lang='{l}'\")");g.evaluate("EV(\"view='top';home();BOARD.add()\")");g.wait_for_timeout(200);w=g.evaluate("[document.documentElement.scrollWidth,$('ci')?.scrollWidth-$('ci')?.clientWidth]") if 0 else g.evaluate("EV(\"[$('ci').scrollWidth-$('ci').clientWidth,$('bi').scrollWidth-$('bi').clientWidth]\")");print(l,w)
    b.close()
o=Image.new('RGB',(len(n)*400,852))
for i,f in enumerate(n):o.paste(Image.open(f).convert('RGB').resize((393,852)),(i*400,0))
o.save('am.png')
