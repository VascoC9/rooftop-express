from playwright.sync_api import sync_playwright as P
with P() as p:
    b=p.chromium.launch(); s=open('o.html').read(); a='self.G=()=>'
    s=s.replace(a,'self.AU={mayhem,step};'+a).replace("function crash(a,b){","function crash(a,b){(self.CR=self.CR||[]).push([a===b?1:0,a.seen||0,b.seen||0]);",1)
    open('au2.html','w').write(s)
    g=b.new_page(viewport={'width':360,'height':640}); g.on('pageerror',lambda e:print('ERR',str(e)[:300])); g.route('**/fonts.g*/**',lambda r:r.abort()); g.goto('file:///home/claude/liu/au2.html')
    print(g.evaluate("""()=>{const o={};for(const mode of['london','mayhem']){self.CR=[];if(mode==='mayhem'){G().M.seen.mayhem=1;AU.mayhem()}else BG(130);for(let i=0;i<60*1800;i++){if(mode==='mayhem')G().S.mx=['ravens','cable'];AU.step(1/30);G().S.lives=9;G().S.mode='play'}
    const R=CR.filter(c=>c[0]),N=CR.filter(c=>!c[0]);o[mode]={corvos:R.length,corvosMin:Math.min(...R.map(c=>c[1])),normais:N.length,normaisMin:Math.min(...N.map(c=>Math.min(c[1],c[2]))),cedo:N.filter(c=>Math.min(c[1],c[2])<1.5).length}}return o}"""))
    b.close()
