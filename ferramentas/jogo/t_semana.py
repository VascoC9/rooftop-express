exec(open('k.py').read())
g=novo(393,852);g.evaluate("EV(\"M.sk={n:3,d:today()};home()\")");foto(g,393,852);g.click('#dly');foto(g,393,852)
g.evaluate("EV(\"M.sk={n:2,d:dayBefore(today())};daily();S.score=5;show('over')\")");g.wait_for_timeout(1300);foto(g,393,852);g.click('#nx')
g.evaluate("EV(\"M.sk={n:6,d:dayBefore(today())};daily();S.score=5;show('over')\")");g.wait_for_timeout(1300);foto(g,393,852);print(g.inner_text('#ci p'));g.wait_for_timeout(900);print('troféu',g.evaluate("EV('!!M.tro.wk')"));g.click('#nx')
g.evaluate("EV(\"menu();view='tro';home()\")");g.wait_for_timeout(300);g.evaluate("[...document.querySelectorAll('#tro [data-h]')].at(-1).click()");g.wait_for_timeout(300);g.evaluate("document.querySelector('[data-id=wk]')?.scrollIntoView({block:'center'})");print(g.locator('[data-id=wk]').count());foto(g,393,852)
for l in('en','es','fr','ko','ja','zh'):
    g=novo(360,740,l);g.evaluate("EV(\"M.sk={n:3,d:today()};home()\")");print(l,g.evaluate("(()=>{const a=document.querySelector('#dly span').getBoundingClientRect(),b=document.querySelector('#dly>svg').getBoundingClientRect(),c=document.querySelector('.cal').getBoundingClientRect();return[a.right<=b.left,a.left>=c.right]})()"))
o=Image.new('RGB',(sum(m.width+8 for m in O),640));x=0
for m_ in O:o.paste(m_,(x,0));x+=m_.width+8
o.save('m.png');b.close();p.stop()
