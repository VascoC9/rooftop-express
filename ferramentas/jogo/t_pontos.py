exec(open('k.py').read())
g=novo(393,852);g.evaluate("EV(\"M.tn=['c0','rv'];M.nt=1;M.tro.rv=1;M.st={t:3900,d:2731,x:62};home()\")");foto(g,393,852)
g.click('#nav [data-k=tro]');g.wait_for_timeout(600);print('pontos',g.locator('#tro u').count());foto(g,393,852);g.wait_for_timeout(3600);print('por ver',g.evaluate("EV('JSON.stringify(M.tn)')"))
g.click('#nav [data-k=me]');g.wait_for_timeout(300);print('ao mudar',g.evaluate("EV('JSON.stringify(M.tn)+!!M.nt')"));foto(g,393,852)
g.evaluate("EV(\"M.mode='career';view='map';home()\")");g.wait_for_timeout(300);foto(g,393,852)
g=novo(360,740,'fr');g.evaluate("EV(\"M.mode='career';view='map';home()\")");g.wait_for_timeout(300);foto(g,360,740)
o=Image.new('RGB',(sum(m.width+8 for m in O),640));x=0
for m_ in O:o.paste(m_,(x,0));x+=m_.width+8
o.save('m2.png');b.close();p.stop()
