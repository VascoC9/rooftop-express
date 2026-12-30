import sys
exec(open('k.py').read())
ids=sys.argv[1:]
g=novo(393,852)
for c in ids:
    g.evaluate("EV(\"M.seen['%s']=1;begin(CITY.find(c=>c.id==='%s').from);show('play');S.fl=C().fly.map((f,k)=>({id:k+1,k,x:W*(.2+.3*k),y:H*.38,a:0,p:[],land:false,s:1,in:true}));S.wait=99;0\")"%(c,c));g.wait_for_timeout(120);foto(g,393,852)
w=sum(m.width+8 for m in O);o=Image.new('RGB',(w,640));x=0
for m_ in O:o.paste(m_,(x,0));x+=m_.width+8
o.save('m.png');b.close();p.stop()
