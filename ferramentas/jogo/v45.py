# o iPhone às vezes julga a app escondida: relógio de reserva, descanso do fundo, cores por ordem nas cidades. Corre depois da v44
from v35 import FILES
def fix(s):
    def r(a,b,n=1):
        nonlocal s
        assert s.count(a)==n,(s.count(a),a[:90]); s=s.replace(a,b)
    # ---------- relógio de reserva e descanso
    r("function frame(ms){requestAnimationFrame(frame);try{tick(ms);bad=0}","""let rafT=performance.now(),touchT=rafT,odd=0,spare=null,diag=[];const APP=!!self.Capacitor?.nativePromise;
const note=k=>{diag.push(k);if(diag.length>12)diag.shift()};
/* se o ecrã está à vista mas o sistema deixou de pedir imagens, um relógio à parte continua a desenhar */
function spareOn(why){if(spare||!APP)return;note(why+(document.hidden?'h':'v')+(ac?.state||'-')[0]);cv.style.transform=cv.style.transform?'':'translateZ(0)';healT=0;last=performance.now();
  try{const u=URL.createObjectURL(new Blob(['setInterval(()=>postMessage(0),17)'],{type:'text/javascript'}));spare=new Worker(u);spare.onmessage=()=>beat(performance.now());spare.onerror=()=>{spare?.terminate?.();const id=setInterval(()=>beat(performance.now()),33);spare={terminate:()=>clearInterval(id)}}}catch{const id=setInterval(()=>beat(performance.now()),33);spare={terminate:()=>clearInterval(id)}}}
const late=()=>performance.now()-rafT>1200;
addEventListener('pointerdown',()=>{touchT=performance.now();if(late())spareOn('t');hush(false)},true);
setTimeout(()=>{if(late())spareOn('a')},2500);
setInterval(()=>{if(late()&&!spare&&(!document.hidden||performance.now()-touchT<4000))spareOn('i')},1500);
/* som: ao fim de 5 minutos parado descansa; se o sistema o deixar preso, faz-se outro */
let hushed=false,acT=0;function hush(on){if(on){if(!hushed&&ac&&S.mode!=='play'){hushed=true;ac.suspend?.()}return}if(hushed){hushed=false;wake()}
  if(ac&&ac.state!=='running'&&performance.now()-acT>8000){const a=ac;acT=performance.now();setTimeout(()=>{if(ac===a&&a.state!=='running'&&!hushed){note('s'+a.state[0]);try{a.close()}catch{}ac=null;mus=null;now_=null;tune=null;TAPE.clear();wake()}},1500)}}
function frame(ms){requestAnimationFrame(frame);rafT=performance.now();if(spare){spare.terminate();spare=null}beat(ms)}
function beat(ms){try{const idle=performance.now()-touchT;if(S.mode!=='play'){if(idle>3e5)hush(true);if(idle>6e4&&ms-last<2000)return;if((odd^=1)&&view!=='globe')return}tick(ms);bad=0}""")
    r("function blank(){if(document.hidden||!cv.width)return false;","function blank(){if((document.hidden&&!spare)||!cv.width)return false;")
    r("BOARD.px(12)+'\\n'+[","BOARD.px(12)+'\\n'+[...diag,")
    # ---------- cores por ordem: vermelho, amarelo, azul da esquerda para a direita
    def tail(cid,f):
        nonlocal s
        i=s.index('\n'+cid+'(c,r){');i=s.index('tg=[',i);j=s.index('];',i)+2;k=s.index('\n',j);s=s[:j]+f(s[j:k])+s[k:]
    def swap(a,b): return lambda t:t.replace('tg[%d]'%a,'\0').replace('tg[%d]'%b,'tg[%d]'%a).replace('\0','tg[%d]'%b)
    tail('manchester',swap(1,2));tail('london',swap(0,1));tail('seville',swap(0,2));tail('venice',swap(1,2))
    r("{d:'teapot',c:'#8fd8ff',v:48,to:'bluech'},{d:'bee',c:'#ffd45c',v:36,to:'hive'}","{d:'bee',c:'#ffd45c',v:36,to:'hive'},{d:'teapot',c:'#8fd8ff',v:48,to:'bluech'}")
    r("SL('cab','#ffd45c','yellowch',undefined,36),{d:'bus',c:'#f8483c',v:26,to:'stop'}","SL('bus','#f8483c','stop',undefined,26),{d:'cab',c:'#ffd45c',v:36,to:'yellowch'}")
    r("SL('fan','#8fd8ff','bluech',undefined,47),{d:'guitar',c:'#ffd45c',v:35,to:'cafe'},{d:'dancer',c:'#f8483c',v:26,to:'tablao'}","SL('dancer','#f8483c','tablao',undefined,26),{d:'guitar',c:'#ffd45c',v:35,to:'cafe'},{d:'fan',c:'#8fd8ff',v:47,to:'bluech'}")
    r("{d:'gondola',c:'#2fe0a2',v:48,to:'pier'},{d:'marklion',c:'#ffd45c',v:35,to:'cafe'}","{d:'marklion',c:'#ffd45c',v:35,to:'cafe'},{d:'gondola',c:'#8fd8ff',v:48,to:'pier'}")
    r("{d:'ball',c:'#2fe0a2',v:50,to:'goal'}","{d:'ball',c:'#8fd8ff',v:50,to:'goal'}")
    r("{d:'boat',c:'#2fe0a2',v:35,to:'pier'},{d:'seagull'","{d:'ferry',c:'#ffd45c',v:35,to:'pier'},{d:'seagull'")
    r("{d:'boat',c:'#2fe0a2',v:35,to:'yacht'}","{d:'ferry',c:'#ffd45c',v:35,to:'yacht'}")
    r("{d:'rabelo',c:'#f8483c',v:29,to:'redch'}","{d:'rabelo',c:'#f8483c',v:27,to:'redch'}");r("SL('seagull','#f8483c','redch',0,37)","SL('seagull','#f8483c','redch',0,31)")
    r("aro(170,82,'#2fe0a2')","aro(170,82,'#ffd45c')");r("way('M60 40Q110 40 152 66','#2fe0a2')","way('M60 40Q110 40 152 66','#ffd45c')")
    r("[['porto','lisboa','brighton','paris','madrid','barcelona','florence','rome','venice'],['faro','brighton','venice'],","[['porto','lisboa','brighton','paris','madrid','barcelona','florence','rome','venice'],['faro','brighton'],")
    r("S.may?'#d9981f':'#1d9a72'","S.may?'#d9981f':{faro:'#1d9a72',venice:'#2d86c4'}[C().id]||'#d9981f'",2)
    # barco amarelo (Brighton e Nice); em Faro continua verde, para não se confundir com o laranja
    i=s.index("boat(c){line(c,'M5-3V-22'");j=s.index("\nstork(c",i);b=s[i:j];assert '#1d9a72' in b
    s=s[:i]+b+'\n'+b.replace('boat(c)','ferry(c)',1).replace('#1d9a72','#f0b429')+s[j:]
    r("const t=(k,...a)=>TXT[M.lang][KEYS.indexOf(k)]","const t=(k,...a)=>TXT[M.lang][KEYS.indexOf(k==='ferry'?'boat':k)]")
    # ---------- mapa: nomes mais perto dos países
    r("PIN=[[53,322],[228,158],[292,232],[238,428],[304,304]]","PIN=[[53,339],[213,157],[262,229],[224,420],[308,303]]")
    # ---------- troféu novo com ponto vermelho, que sai depois de visto
    r("if(!a.length)return;M.nt=1;","if(!a.length)return;M.nt=1;(M.tn??=[]).push(...a.map(q=>q.id));")
    r("SHELF=new Set([i<0?LAND.length:i])}","SHELF=new Set([i<0?LAND.length:i])}for(const id of M.tn||[]){const q=TRO.find(q=>q.id===id);if(q&&q.m!==3&&!NEWS.has(id)){NEWS.add(id);SHELF.add(q.land??(q.c!==undefined?land(q.c):LAND.length))}}")
    r("let SHELF=null;","let SHELF=null;const NEWS=new Set();\n/* o ponto vermelho sai 3 segundos depois de aparecer no ecrã, ou ao mudar de página */\nconst seenNew=id=>{NEWS.delete(id);M.tn=(M.tn||[]).filter(x=>x!==id);if(!M.tn.length)delete M.tn;keep()},eye=self.IntersectionObserver&&new IntersectionObserver(L=>{for(const e of L)if(e.isIntersecting&&!e.target.dataset.w){e.target.dataset.w=1;setTimeout(()=>{e.target.classList.add('out');seenNew(e.target.dataset.n)},3000)}},{threshold:1});\nfunction newDots(){const L=[...document.querySelectorAll('#tro [data-n]')];for(const e of L)eye?.observe(e);const f=L[0]?.closest('li');if(f&&f.getBoundingClientRect().bottom>innerHeight-100)f.scrollIntoView({block:'center'})}")
    r("<div><b>${tname(q)}</b><span>${tdesc(q)}</span>","<div><b>${tname(q)}${M.tn?.includes(q.id)?`<u data-n=\"${q.id}\"></u>`:''}</b><span>${tdesc(q)}</span>")
    r("else if(view==='tro')shelf();","else if(view==='tro'){shelf();newDots()}")
    r("if(view==='tro')delete M.nt;","if(view==='tro')delete M.nt;else if(M.tn&&!M.nt){delete M.tn;NEWS.clear();keep()}")
    # ---------- perfil: tempo de jogo cabe
    r("[t('stime'),hours(M.st?.t||0)]","[t('stime'),(m=>m<60?m+' min':Math.floor(m/60)+'h '+String(m%60).padStart(2,'0'))(Math.floor((M.st?.t||0)/60))]")
    r("</style>\n<section id=\"start\"","""#me dl.big dd{white-space:nowrap;font-size:clamp(17px,5.700vw,25px)}#tro u[data-n]{display:inline-block;width:10px;height:10px;border-radius:50%;background:#f8483c;margin-left:7px;vertical-align:2px;transition:opacity .5s}#tro u.out{opacity:0}#rep small{display:block;color:#b9cdd0;font-size:12px;padding:0 0 10px}
</style>\n<section id="start\"""")
    return s
if __name__=='__main__':
    for f in FILES:
        s=open(f).read()
        try: open(f,'w').write(fix(s))
        except (AssertionError,ValueError) as e: print(f,repr(e)[:300])
