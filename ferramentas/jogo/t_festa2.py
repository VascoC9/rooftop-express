exec(open('k.py').read())
g=novo(393,852);g.evaluate("EV('delete M.fe;home()')");g.wait_for_timeout(1700);foto(g,393,852);print('abre uma vez',g.is_visible('#crd'),g.evaluate("EV('M.fe')"))
g.click('#fpas');g.wait_for_timeout(300);foto(g,393,852);print('passaporte',g.evaluate("document.querySelector('.fz').innerText"));g.evaluate("EV('BOARD.shut()')")
print('sem botao de experimentar',g.query_selector('#ftry') is None)
g.evaluate("EV('view=\"map\";home()')");g.wait_for_timeout(300);foto(g,393,852)
D="(()=>{const R=Date;self.RD=R;self.Date=class extends R{constructor(...a){a.length?super(...a):super('%sT12:00')}static now(){return R.now()}}})()"
g.evaluate(D%'2027-06-23');g.evaluate("EV('view=\"home\";M.fe=\"santos2027,verao2027\";home()')");g.wait_for_timeout(300);foto(g,393,852);print(g.inner_text('#fes'))
print('Porto/Londres/Madrid',g.evaluate("EV('[1,5,10].map(c=>ev(c)?.id).join()')"),'objetos',g.evaluate("EV('CITY.map(c=>c.fly.map(f=>f.d).find(d=>d.startsWith(\"ev_\"))).join()')"))
g.evaluate("EV(\"festCard('santos')\")");g.wait_for_timeout(300);foto(g,393,852)
g.click('#fof');g.wait_for_timeout(200);foto(g,393,852);print('desligado',g.evaluate("EV('S.city=1;CITY[1].fly.map(f=>f.d).join()+M.nofe')"))
g.evaluate("EV(\"BOARD.shut();M.fest={santos:18};begin(11);M.seen.porto=1;show('play');for(const k of[0,1,2]){S.fl.push({k,d:C().fly[k].d,x:100,y:400,id:900+k,p:[],s:1,in:true});deliver(S.fl.at(-1))}0\")");print('conta so 1',g.evaluate("EV('JSON.stringify(M.fest)')"))
g.evaluate("EV('menu();view=\"set\";home()')");g.wait_for_timeout(300);foto(g,393,852)
g.evaluate("self.TESTER=true");a=g.evaluate("localStorage.liu");
for i in range(5):g.click('#ot')
g.wait_for_timeout(300);print('modo teste',g.evaluate("EV('UNL+\" \"+cityOpen(8)+seen_().length')"));g.evaluate("EV('M.lang=\"en\";keep()')");print('nada guardado',a==g.evaluate("localStorage.liu"))
bad=[]
for l in('en','pt','es','fr','ko','ja','zh'):
    g=novo(375,667,l);g.evaluate(D%'2027-06-23');g.evaluate("EV('fresh_ev();M.nofe=1')")
    for f in g.evaluate("EV('FEST')"):
        g.evaluate("EV(\"LIVE=[{id:'%s',a:new Date(),b:new Date()}];festCard('%s')\")"%(f,f));h=g.evaluate("(()=>{const e=document.querySelector('#ci'),r=e.getBoundingClientRect(),n=document.querySelector('#nx').getBoundingClientRect();return[r.top,n.bottom,e.scrollHeight>e.clientHeight+1]})()")
        if h[0]<0 or h[1]>667:bad.append((l,f,h))
print('não cabem',len(bad),bad[:4])
R=[O[:4],O[4:]];w=max(sum(m.width+8 for m in r) for r in R);o=Image.new('RGB',(w,1290))
for j,r in enumerate(R):
    x=0
    for m_ in r:o.paste(m_,(x,j*648));x+=m_.width+8
o.save('m.png');b.close();p.stop()
