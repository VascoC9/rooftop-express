exec(open('t_menu.py').read().split("    g=novo(393,852)\n")[0].replace("with P() as p:","p=P().start()\nif 1:"))
def seed(g,js):g.evaluate("EV(%s)"%json.dumps(js))
g=novo(393,852)
_n=net
g.click('#tabs [data-m=career]');g.wait_for_timeout(300);g.evaluate("EV(\"view='map';home()\")");g.wait_for_timeout(300);foto(g,393,852)
g.evaluate("EV(\"for(let i=31;i<=70;i++)M.done[i]=3;home()\")");g.wait_for_timeout(1000);foto(g,393,852);g.wait_for_timeout(1200);foto(g,393,852)
g.click('#back');g.click('#back') if g.is_visible('#back') else 0;g.wait_for_timeout(200)
g.click('#dly');g.wait_for_timeout(300);foto(g,393,852);print('pag',g.evaluate("EV('view')"),g.inner_text('#tl')[:400])
g.click('#play');g.wait_for_timeout(1500);foto(g,393,852);print(g.evaluate("EV('S.mode+S.day+S.mx+\"|\"+S.pan')"),g.inner_text('#where'))
g.evaluate("EV(\"S.score=12;S.n=12;S.T=60;show('pause')\")");g.wait_for_timeout(200);foto(g,393,852);g.evaluate("EV(\"show('play');show('over')\")");g.wait_for_timeout(300);foto(g,393,852);print('fim',g.inner_text('#mt'),g.inner_text('#mp'),g.evaluate("EV('JSON.stringify([M.day,M.out,M.rec,M.wk])')"))
g.click('#mgo');g.wait_for_timeout(300);print('outra vez',g.evaluate("EV('S.mode+S.day')"));g.evaluate("EV('menu()')");g.wait_for_timeout(200);print(g.evaluate("EV('view')"));g.click('#dtop');g.wait_for_timeout(500);foto(g,393,852);print(g.evaluate("EV('view')"))
g=novo(375,667);foto(g,375,667);g.evaluate("EV(\"M.mode='career';view='map';home()\")");g.wait_for_timeout(200);foto(g,375,667)
g=novo(683,911);foto(g,683,911);g=novo(393,852,done=0,nick='');print('novo jogador vê?',g.locator('#dly').count())
print(g.evaluate("EV(`(()=>{const c={},bad=[];for(let i=0;i<730;i++){const d=new Date(Date.UTC(2026,11,29)+i*864e5).toISOString().slice(0,10),p=plan(d);p.mx.forEach(k=>c[k]=(c[k]||0)+1);if(JSON.stringify(p.mx)!==JSON.stringify(plan(d).mx))bad.push(d)}return JSON.stringify([c,bad])})()`)"))
for l in('en','es','fr','ko','ja','zh'):
    g=novo(360,740,l);a=g.evaluate("[...document.querySelectorAll('#tabs button,#tabs span')].filter(e=>e.scrollWidth>e.clientWidth+1).map(e=>e.textContent)");g.evaluate("EV(\"view='top';BOARD.pick('day');home()\")");g.wait_for_timeout(200);print(l,a,g.evaluate("[...document.querySelectorAll('#bk button')].filter(e=>e.scrollWidth>e.clientWidth+1||e.clientHeight>60).map(e=>e.textContent)"))
R=[O[:6],O[6:]];w=max(sum(m.width+8 for m in r) for r in R);o=Image.new('RGB',(w,1290))
for j,r in enumerate(R):
    x=0
    for m_ in r:o.paste(m_,(x,j*648));x+=m_.width+8
o.save('m.png');b.close();p.stop()
