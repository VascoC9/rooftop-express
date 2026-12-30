exec(open('k.py').read())
g=novo(393,852);foto(g,393,852);g.wait_for_timeout(1200);foto(g,393,852);print('abre sozinha uma vez:',g.is_visible('#crd'),g.evaluate("EV('M.fe')"))
g.click('#fpas');g.wait_for_timeout(300);foto(g,393,852);g.click('.fg [data-f=martinho]');g.wait_for_timeout(200);g.evaluate("self.TESTER=true;EV(\"festCard('santos')\")");g.wait_for_timeout(200);foto(g,393,852);g.click('#ftry');g.wait_for_timeout(500);print(g.evaluate("EV('EV_.id')"));foto(g,393,852)
g.evaluate("EV(\"begin(1);M.seen.faro=1;show('play');0\")");g.wait_for_timeout(5000);foto(g,393,852)
g.evaluate("EV(\"M.fest={santos:19};const f={k:0,d:'ev_santos',x:100,y:400};S.fl.push({...f,id:999,p:[],s:1,in:true});deliver(S.fl.at(-1));0\")");print('carimbo',g.evaluate("EV('JSON.stringify(M.fest)+stamps()')"))
g.evaluate("EV('menu();view=\"tro\";home()')");g.wait_for_timeout(300);foto(g,393,852);g.click('#fpp');g.wait_for_timeout(200);print('passaporte',g.is_visible('.fg'))
for id_,c in(('lunar',201),('halloween',121),('estrelas',26),('diwali',401),('hanami',301)):
    g.evaluate("EV(\"BOARD.shut();EVX='%s';menu();view='home';home();M.seen[CITY[cityOf(%d)].id]=1;begin(%d);show('play');0\")"%(id_,c,c));g.wait_for_timeout(4500);foto(g,393,852)
bad=[]
for l in('en','pt','es','fr','ko','ja','zh'):
    g=novo(375,667,l);g.evaluate("self.TESTER=true")
    for f in g.evaluate("EV('FEST')"):
        g.evaluate("EV(\"festCard('%s')\")"%f);h=g.evaluate("(()=>{const e=document.querySelector('#ci'),r=e.getBoundingClientRect(),n=document.querySelector('#nx').getBoundingClientRect();return[r.top,n.bottom,e.scrollHeight>e.clientHeight+1]})()")
        if h[0]<0 or h[1]>667:bad.append((l,f,h))
print('não cabem',len(bad),bad[:4])
g=novo(375,667,'fr');foto(g,375,667);g.evaluate("EV(\"festCard('santos')\")");foto(g,375,667)
R=[O[:7],O[7:]];w=max(sum(m.width+8 for m in r) for r in R);o=Image.new('RGB',(w,1290))
for j,r in enumerate(R):
    x=0
    for m_ in r:o.paste(m_,(x,j*648));x+=m_.width+8
o.save('m.png');b.close();p.stop()
