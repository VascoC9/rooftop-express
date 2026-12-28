from playwright.sync_api import sync_playwright as P
import json
with P() as p:
    b=p.chromium.launch(); s=open('o.html').read(); a='self.G=()=>'; open('au.html','w').write(s.replace(a,'self.AU={step,crash,deliver,TRO,CITY,rule,begin};'+a))
    def new(st,w=390,h=844,loc='pt-PT'):
        g=b.new_page(viewport={'width':w,'height':h},locale=loc,device_scale_factor=2); g.on('pageerror',lambda e:print('ERR',str(e)[:300])); g.route('**/fonts.g*/**',lambda r:r.abort()); g.goto('file:///home/claude/liu/au.html'); g.evaluate("x=>localStorage.setItem('liu',x)",json.dumps(st)); g.reload(); g.wait_for_timeout(300); return g
    old=dict(lang='pt',tut=True,done={str(i):3 for i in range(1,30)},rec={'tour':212,'may':64},far=8,seen={},st={'d':1043,'nm':171,'g':83,'rv':6},tro={'d':1798380000000})
    g=new(old); g.screenshot(path='q0.png'); g.click('#cup'); g.wait_for_timeout(200); g.screenshot(path='q1.png'); print(g.inner_text('#me'))
    g.click('#mtab [data-k=tro]'); g.wait_for_timeout(700); g.screenshot(path='q2.png'); print(g.inner_text('#tro header')); print([x for x in g.inner_text('#tro').split('\n') if 'entregas' in x or '/1820' in x or '/3640' in x])
    g.click('#mtab [data-k=set]'); g.wait_for_timeout(200); g.screenshot(path='q3.png')
    g.select_option('#lang','en'); print(g.inner_text('#cname'),g.inner_text('#mtab').split('\n'),g.is_visible('#oclose')); g.select_option('#lang','pt')
    g.click('#back'); print('inicio',g.is_visible('#tabs')); g.click('#tabs button:nth-child(1)'); g.click('#bar .gear'); print('engrenagem',g.is_visible('#opt #box'),g.is_visible('#oclose')); g.click('#oclose')
    # contagens a sério
    g.evaluate("()=>{for(const c of AU.CITY)G().M.seen[c.id]=1;AU.begin(12)}"); g.wait_for_timeout(2500); print('tempo',g.evaluate("G().M.st.t")); g.evaluate("()=>{const S=G().S;while(S.fl.length<2)AU.step(.1);AU.crash(S.fl[0],S.fl[1])}"); print('x',g.evaluate("JSON.stringify(G().M.st)"),g.evaluate("G().M.sd>0"))
    n=new(dict(lang='pt',tut=True,done={},rec={},seen={})); n.click('#cup'); print('novo aviso?', 'desde' in n.inner_text('#me'))
    for l in('en','es','fr','ko','ja','zh'):
        g=new({**old,'lang':l},360,640); g.click('#cup'); x=g.inner_text('#start'); print(l,'undefined' in x,g.evaluate("[...document.querySelectorAll('#mtab button,#me dt,#me dd')].filter(e=>e.scrollWidth>e.clientWidth+1).map(e=>e.textContent)")); 
        if l in('fr','ja'):g.screenshot(path=f'q4{l}.png')
    b.close()
