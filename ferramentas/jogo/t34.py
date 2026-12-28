from playwright.sync_api import sync_playwright as P
with P() as p:
    b=p.chromium.launch(); s=open('o.html').read(); a='self.G=()=>'
    old=open('v29base.html').read(); i=old.index('ball(c,f,T){'); OB=old[i:old.index('\n',i)].rstrip(',')
    h=s.replace(a,'self.AU={sprite,DRAW};DRAW.oldb=({'+OB+'}).ball;FIT.oldb=1.14;'+a); open('au3.html','w').write(h)
    g=b.new_page(viewport={'width':390,'height':844},device_scale_factor=2); g.on('pageerror',lambda e:print('ERR',str(e)[:300])); g.route('**/fonts.g*/**',lambda r:r.abort()); g.goto('file:///home/claude/liu/au3.html')
    d=g.evaluate("""()=>{const c=document.createElement('canvas');c.width=1300;c.height=620;const x=c.getContext('2d');x.fillStyle='#9d86b0';x.fillRect(0,0,1300,620);
    ['oldb','ball'].forEach((n,k)=>{for(let i=0;i<6;i++)AU.sprite(x,n,110+i*215,120+k*230,0,4.2,i*.35);for(let i=0;i<12;i++)AU.sprite(x,n,50+i*105,500+k*75,0,1.5,i*.2)});return c.toDataURL()}""")
    import base64; open('b1.png','wb').write(base64.b64decode(d.split(',')[1]))
    g.evaluate("()=>BG(325)"); 
    for _ in range(60):
        g.wait_for_timeout(400)
        if g.evaluate("G().S.fl.some(f=>f.d==='ball'&&f.x>70&&f.x<320)"): break
    g.screenshot(path='b2.png'); b.close()
