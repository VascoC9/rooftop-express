exec(open('k.py').read())
AL="(()=>{const c=document.getElementById('c');return c.getContext('2d').getImageData(6,6,1,1).data[3]})()"
g=novo(393,852)
print(g.evaluate("EV('typeof key+typeof safe+BOARD.open.length')") if 0 else 'ok')
foto(g,393,852)
# o telemóvel apaga o desenho
g.evaluate("EV('city.width=0;base.width=0;cv.width=cv.width;0')");print('apagado',g.evaluate(AL));g.wait_for_timeout(1500);print('curado',g.evaluate(AL))
g.evaluate("EV('const P0=paint;paint=()=>{};setTimeout(()=>paint=P0,2600);cv.width=cv.width;0')");g.wait_for_timeout(5200);print('curado 2',g.evaluate(AL))
g.evaluate("EV('for(let i=0;i<12;i++)roam();0')");g.wait_for_timeout(1800);print('depois de rodar',g.evaluate(AL),'anterior solta',g.evaluate("EV('prev===null')"))
# opções sem deslizar
g.click('#gset');g.wait_for_timeout(2300);print('opções',g.evaluate("getComputedStyle(document.getElementById('start')).overflowY"));g.click('#back')
g.click('#dly');g.wait_for_timeout(200);foto(g,393,852)
g.click('#play');g.wait_for_timeout(600);foto(g,393,852);g.evaluate("EV(\"S.score=9;S.n=9;S.T=60;show('over')\")");g.wait_for_timeout(1300);foto(g,393,852);print(g.inner_text('#ci'),g.evaluate("EV('JSON.stringify(M.sk)')"));g.click('#nx');foto(g,393,852)
g.evaluate("EV(\"M.sk={n:6,d:dayBefore(today())};S.score=9;daily();S.score=5;show('over')\")");g.wait_for_timeout(1300);foto(g,393,852);print(g.inner_text('#ci'));g.click('#nx');g.evaluate("EV('menu()')")
print('perdeu um dia',g.evaluate("EV(\"M.sk={n:4,d:dayBefore(today(),2)};run_()\")"),g.evaluate("EV(\"M.sk={n:4,d:dayBefore(today())};run_()\")"))
g.evaluate("EV(\"M.asks=['Sara','<b>Zé'];view='fri';home()\")");g.wait_for_timeout(500);g.evaluate("EV(\"M.asks=['Sara','<b>Zé'];0\")");foto(g,393,852);print(g.inner_text('#fri')[:300])
for v in('Vasco','a','Pessoa Nova'):
    g.fill('#fc',v);g.click('#nk');g.wait_for_timeout(300);print(v,'→',g.inner_text('#fe'))
import collections;print(g.evaluate("EV(`(()=>{const c={};for(let i=0;i<600;i++){mayhem();const k=S.mx[0];c[k]=(c[k]||0)+1}return JSON.stringify(c)})()`)"))
g=novo(375,667);foto(g,375,667);g.click('#dly');foto(g,375,667)
for l in('en','es','fr','ko','ja','zh'):
    g=novo(360,740,l);print(l,g.evaluate("[...document.querySelectorAll('#tabs button,#tabs span')].filter(e=>e.scrollWidth>e.clientWidth+1).map(e=>e.textContent)"))
    if l=='fr':g.evaluate("EV(\"M.sk={n:3,d:today()};home()\")");foto(g,360,740)
R=[O[:6],O[6:]];w=max(sum(m.width+8 for m in r) for r in R);o=Image.new('RGB',(w,1290))
for j,r in enumerate(R):
    x=0
    for m_ in r:o.paste(m_,(x,j*648));x+=m_.width+8
o.save('m.png');b.close();p.stop()
