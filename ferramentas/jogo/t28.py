from playwright.sync_api import sync_playwright as P
from PIL import Image
import json
s=open('o.html').read(); a="self.G=()=>"; open('au.html','w').write(s.replace(a,"self.AU={award,TRO,tname};"+a))
with P() as p:
    b=p.chromium.launch(); n=0
    for loc in('pt','en','es','fr','ko','ja','zh'):
        g=b.new_page(viewport={'width':360,'height':640}); g.on('pageerror',lambda e:print('ERR',e)); g.route('**/fonts.g*/**',lambda r:r.abort()); g.goto('file:///home/claude/liu/au.html')
        d={str(i):3 for i in range(1,11)}; d.update({str(i):(3 if i<16 else 2) for i in range(11,21)})
        g.evaluate("s=>localStorage.setItem('liu',s)",json.dumps(dict(lang=loc,tut=True,done=d,free={'17':3},rec={},seen={},tro={'c0':1}))); g.reload(); g.wait_for_timeout(300)
        if loc=='pt': print('total',g.evaluate("[AU.TRO.length,AU.TRO.at(-1).n,[0,1,2,3].map(m=>AU.TRO.filter(q=>q.m===m).length).join('/'),new Set(AU.TRO.map(q=>q.id)).size]"),'ganhos',g.evaluate("Object.keys(G().M.tro)"),'porto estrelas',g.evaluate("AU.TRO.find(q=>q.id==='s1').v()"))
        g.click('#cup'); g.click('#mtab [data-k=tro]'); print(loc,[g.evaluate(f"AU.tname(AU.TRO.find(q=>q.id==='{i}'))") for i in('c0','s0')],'undefined' in g.inner_text('#tro'),'transborda',g.evaluate("[...document.querySelectorAll('#tro *')].filter(e=>e.scrollWidth>e.clientWidth+1&&e.clientWidth).length"))
        if loc=='pt':
            g.wait_for_timeout(7500); g.evaluate("[...document.querySelectorAll('#tro li')][15].scrollIntoView()"); g.screenshot(path='tro.png')
        if loc=='en':
            print('platina',g.evaluate("()=>{const M=G().M;M.st={};for(const c of G().CITY)for(let l=c.from;l<=c.to;l++){M.done[l]=2;(M.cl??={})[l]=1}M.rec.tour=200;M.far=14;for(const k of['g','d','nm','six','last','tri','rv','nap','pz','co','owl'])M.st[k]=3640;AU.award();const a=[Object.keys(M.tro).length,!!M.tro.plat];for(const l in M.done)M.done[l]=3;AU.award();AU.award();return[a,Object.keys(M.tro).length,!!M.tro.plat]}"))
        g.close()
    b.close()
