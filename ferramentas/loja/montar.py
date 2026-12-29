import sys,re,os,base64
from playwright.sync_api import sync_playwright as P
from textos import T
F=''.join(re.findall(r"@font-face\{[^}]+\}",open('jogo.html',encoding='utf8').read()))
BG=[('#0d3f49','#1f7a78'),('#0e4a63','#2f8fa0'),('#2b3470','#6a5f9e'),('#17305a','#c06a6a'),('#4b2a86','#8a4fc4'),('#1c4f9a','#5aa9dc')]
SRC=[1,7,2,3,4,5]
LG=sys.argv[1].split(',') if len(sys.argv)>1 else list(T)
cjk={'ko':'"Noto Sans CJK KR"','ja':'"Noto Sans CJK JP"','zh':'"Noto Sans CJK SC"'}
with P() as p:
    b=p.chromium.launch();g=b.new_page(viewport={'width':1320,'height':2868})
    for l in LG:
        os.makedirs(f'final/{T[l]["loc"]}',exist_ok=True)
        for i,c in enumerate(T[l]['cap']):
            x,y=c.split('|');im=base64.b64encode(open(f'raw/{l}{SRC[i]}.png','rb').read()).decode()
            ff=(cjk[l]+';font-weight:900') if l in cjk else '"Bowlby One"'
            g.set_content(f'''<style>{F}*{{margin:0}}body{{width:1320px;height:2868px;overflow:hidden;background:linear-gradient({BG[i][0]},{BG[i][1]});position:relative}}
h1{{position:absolute;top:0;left:60px;right:60px;height:560px;display:flex;flex-direction:column;justify-content:center;align-items:center;font-family:{ff};font-size:132px;line-height:1.12;color:#fff6e6;text-shadow:0 8px 0 #0a2a3355;white-space:nowrap;font-weight:{900 if l in cjk else 400}}}h1 b{{font-weight:inherit;color:#ffd45c}}h1 span,h1 b{{display:block}}
img{{position:absolute;left:104px;top:560px;width:1088px;border-radius:92px;border:12px solid #0a2a33;box-shadow:0 30px 90px #0006}}</style><h1><span>{x}</span><b>{y}</b></h1><img src="data:image/png;base64,{im}">''')
            g.evaluate("async()=>{await document.fonts.ready;await document.images[0].decode();const h=document.querySelector('h1');for(let z=132;z>60;z-=2){h.style.fontSize=z+'px';if([...h.children].every(e=>e.scrollWidth<=1200&&e.getBoundingClientRect().width<=1200))break}}")
            g.screenshot(path=f'final/{T[l]["loc"]}/{i+1}.png')
    b.close()
