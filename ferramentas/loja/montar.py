import sys,re,os,base64,json
from playwright.sync_api import sync_playwright as P
from textos import T
F=''.join(re.findall(r"@font-face\{[^}]+\}",open('jogo.html',encoding='utf8').read()))
BG=[('#0d3f49','#1f7a78'),('#0e4a63','#2f8fa0'),('#2b3470','#6a5f9e'),('#17305a','#c06a6a'),('#4b2a86','#8a4fc4'),('#1c4f9a','#5aa9dc')]
PAD=os.environ.get('PAD');RAW,FIN,CW,CH=('rawpad','finalpad',2064,2752) if PAD else ('raw','finalandroid',1434,2868) if os.environ.get('AND') else ('raw','final',1320,2868)
SRC=[1,7,2,3,4,5]
LG=sys.argv[1].split(',') if len(sys.argv)>1 else list(T)
cjk={'ko':'"Noto Sans CJK KR"','ja':'"Noto Sans CJK JP"','zh':'"Noto Sans CJK SC"'}
with P() as p:
    b=p.chromium.launch();g=b.new_page(viewport={'width':CW,'height':CH})
    for l in LG:
        os.makedirs(f'{FIN}/{T[l]["loc"]}',exist_ok=True)
        B=lambda n:'data:image/png;base64,'+base64.b64encode(open(f'{RAW}/{l}{n}.png','rb').read()).decode()
        nm=json.load(open(f'{RAW}/{l}.json'))
        for i,c in enumerate(T[l]['cap']):
            L=c.split('|');ff=(cjk[l]+';font-weight:900') if l in cjk else '"Bowlby One"'
            fr='border-radius:92px;border:12px solid #0a2a33;box-shadow:0 30px 90px #0006'
            if i==2:pic=f'<div class="z"><img style="left:-330px;top:-690px;width:1980px" src="{B(2)}"></div>'
            elif i==3:pic=''.join(f'<div class="c" style="left:{60+(k%2)*612}px;top:{600+(k//2)*1120}px"><img style="left:-26px;top:-260px;width:640px" src="{B(q)}"><p><b>{nm[k]}</b>{T[l]["reg"][k]}</p></div>' for k,q in enumerate('plsr'))
            elif i==4:pic=f'<img style="left:70px;top:640px;width:1180px;transform:rotate(-7deg);{fr}" src="{B(4)}">'
            else:pic=f'<img style="left:104px;top:{620 if len(L)==3 else 560}px;width:1088px;{fr}" src="{B({0:1,1:7,5:5}[i])}">'
            if PAD:
                hh=560
                if i==2:pic=f'<div class="z"><img style="left:-320px;top:-560px;width:2900px" src="{B(2)}"></div>'
                elif i==3:pic=''.join(f'<div class="c" style="width:900px;height:1010px;left:{112+(k%2)*940}px;top:{600+(k//2)*1050}px"><img style="left:-24px;top:-236px;width:948px" src="{B(q)}"><p><b>{nm[k]}</b>{T[l]["reg"][k]}</p></div>' for k,q in enumerate('plsr'))
                elif i==4:pic=f'<img style="left:170px;top:680px;width:1720px;transform:rotate(-6deg);{fr}" src="{B(4)}">'
                else:pic=f'<img style="left:212px;top:{620 if len(L)==3 else 560}px;width:1640px;{fr}" src="{B({0:1,1:7,5:5}[i])}">'
            if os.environ.get('AND') and i!=2:pic=f'<div style="position:absolute;left:57px;top:0;width:1320px;height:100%">{pic}</div>'
            g.set_content(f'''<style>{F}*{{margin:0;box-sizing:border-box}}body{{width:{CW}px;height:{CH}px;overflow:hidden;background:linear-gradient({BG[i][0]},{BG[i][1]});position:relative}}img{{position:absolute}}
h1{{position:absolute;top:0;left:60px;right:60px;height:{640 if len(L)==3 else 570}px;display:flex;flex-direction:column;justify-content:center;align-items:center;font-family:{ff};font-size:132px;line-height:1.14;color:#fff6e6;text-shadow:0 8px 0 #0a2a3355;white-space:nowrap;font-weight:{900 if l in cjk else 400};z-index:2}}h1 span{{display:block}}h1 span:last-child{{color:#ffd45c}}
.z{{position:absolute;left:0;right:0;top:570px;bottom:0;overflow:hidden;border-top:14px solid #0a2a33}}.c{{position:absolute;width:588px;height:1090px;border-radius:64px;border:10px solid #0a2a33;overflow:hidden;box-shadow:0 20px 60px #0005}}.c p{{position:absolute;left:0;right:0;bottom:0;background:#0a2a33;color:#fff6e6;font:700 50px/1.25 Figtree,{cjk.get(l,'sans-serif')};text-align:center;padding:26px 10px 32px}}.c p b{{display:block;color:#ffd45c;font-size:40px}}</style><h1>{''.join('<span>'+x+'</span>' for x in L)}</h1>{pic}''')
            g.evaluate(("async()=>{await document.fonts.ready;for(const i of document.images)await i.decode();const h=document.querySelector('h1');for(let z=136;z>50;z-=2){h.style.fontSize=z+'px';if([...h.children].every(e=>{const r=document.createRange();r.selectNodeContents(e);return r.getBoundingClientRect().width<=CWID}))break}}").replace("CWID",str(CW-130)))
            g.screenshot(path=f'{FIN}/{T[l]["loc"]}/{i+1}.png')
    b.close()
