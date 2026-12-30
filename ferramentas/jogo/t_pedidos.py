exec(open('k.py').read())
import json as J
ASK=['Sara','Zé Manel'];CALLS=[];n0=net
def net(route):
    u=route.request.url.split('/')[-1].split('?')[0]
    if u=='sync':route.fulfill(status=200,content_type='application/json',body=J.dumps(dict(secs=0,friends=0,days=0,st=3,sd='2026-12-29',asks=ASK,list=[])));return
    if u in('answer_friend','add_friend'):
        d=route.request.post_data_json;CALLS.append((u,d))
        if u=='answer_friend':ASK.remove(d['nm'])
        route.fulfill(status=200,content_type='application/json',body='"ok"' if u=='answer_friend' else '"asked"');return
    n0(route)
g=novo(393,852);g.wait_for_timeout(400);g.evaluate("EV(\"M.seen.mayhem=1;0\")")
print('série do servidor',g.evaluate("EV('JSON.stringify(M.sk)+run_()')"),'ponto vermelho',g.evaluate("EV('M.nf')"))
print(g.evaluate("EV(`(()=>{const c={};for(let i=0;i<700;i++){mayhem();const k=S.mx[0];c[k]=(c[k]||0)+1}menu();return JSON.stringify(c)})()`)"))
g.evaluate("EV(\"view='fri';home()\")");g.wait_for_timeout(500);foto(g,393,852)
g.click('.ask button[data-y]');g.wait_for_timeout(500);print(g.locator('.ask').count(),CALLS);g.fill('#fc','Rita');g.click('#nk');g.wait_for_timeout(300);print(g.inner_text('#fe'));foto(g,393,852)
g.evaluate("EV(\"M.lang='pt';lesson(1);0\")");g.wait_for_timeout(700);foto(g,393,852)
g.evaluate("EV(\"begin(101);show('play')\")");g.wait_for_timeout(2500);foto(g,393,852)
o=Image.new('RGB',(sum(m.width+8 for m in O),640));x=0
for m_ in O:o.paste(m_,(x,0));x+=m_.width+8
o.save('m.png');b.close();p.stop()
