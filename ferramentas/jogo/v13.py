import re
s=open('v13base.html').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:120]); s=s.replace(a,b)
r("const now=new Date();let XMAS=","const TEST=false; // true só na versão de testes: tudo aberto e botão do Natal\nconst now=new Date();let XMAS=")
r("if(typeof M.xm==='boolean')XMAS=M.xm; // M.xm: botão provisório de teste","if(TEST&&typeof M.xm==='boolean')XMAS=M.xm;")
r("localStorage.getItem('liu')","localStorage.getItem(KEY)"); r("localStorage.setItem('liu',","localStorage.setItem(KEY,")
r("let M={lang:'',","const KEY=TEST?'liu-test':'liu';\nlet M={lang:'',")
r('<button id="xm" data-v="home"></button>','<button id="xm" data-v="home" hidden></button>')
r("$('xm').textContent='Natal: '+(XMAS?'sim':'não');","$('xm').hidden=!TEST||view!=='home';$('xm').textContent='Natal: '+(XMAS?'sim':'não');")
r("const cityOpen=i=>M.mode==='endless'||(M.mode==='single'?won(i):road(i));","const cityOpen=i=>TEST||(M.mode==='single'?won(i):road(i)); // o Sem fim abre com a carreira")
r("const open=l=>{if(M.mode==='single')","const open=l=>{if(TEST)return true;if(M.mode==='single')")
r("S.free&&!M.done[S.lvl+1]","S.free&&!TEST&&!M.done[S.lvl+1]"); r("(!S.free||M.done[S.lvl+1])","(!S.free||TEST||M.done[S.lvl+1])")
r("M.mode==='single'&&!M.done[1]?","M.mode==='single'&&!TEST&&!M.done[1]?")
r("if(open(l)&&(M.mode==='single'||!M.done[l]))return l;return c.from}","if(open(l)&&((M.mode==='single'&&!TEST)||!M.done[l]))return l;return c.from}")
r("M.mode==='endless'?t('play'):lock?","M.mode==='endless'&&!lock?t('play'):lock?")
open('index.html','w').write(s)
import os; os.makedirs('teste',exist_ok=True)
t=s.replace("const TEST=false;","const TEST=true;").replace("<title>Rooftop Express</title>","<title>Rooftop Express (testes)</title>").replace('<h1 id="logo" data-v="home">Rooftop Express</h1>','<h1 id="logo" data-v="home">Rooftop Express</h1><p id="tv" data-v="home">Versão de testes</p>').replace("#xm{height:44px;","#tv{align-self:center;width:auto!important;margin-top:12px!important;background:var(--sun);color:#0a2a33;font-weight:700;border-radius:14px;padding:3px 14px}#xm{height:44px;").replace('name="claude:search" content="','name="claude:search" content="Versão de testes, com todas as cidades e níveis abertos. ')
assert t.count('Versão de testes')==2 and t.count("const TEST=true;")==1
open('teste/index.html','w').write(t)
hook="self.G=()=>({get S(){return S},W,H,K,tg,M,rule,C,Z,CITY,inTower});self.BG=(l,f)=>{for(const c of CITY)M.seen[c.id]=1;begin(l,f)};self.B0=begin;"
open('o.html','w').write(s.replace('/*TEST*/',hook)); open('t.html','w').write(t.replace('/*TEST*/',hook))
