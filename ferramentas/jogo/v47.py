# descanso sem câmara lenta, som que volta sempre, objetos das festas opcionais, modo de teste escondido. Corre depois da v46
from v35 import FILES
def fix(s):
    def r(a,b,n=1):
        nonlocal s
        assert s.count(a)==n,(s.count(a),a[:90]); s=s.replace(a,b)
    # fundo: ao fim de 3 minutos sem mexer abranda durante 3 segundos e para mesmo; o primeiro toque acorda
    r("if(idle>6e4&&ms-last<2000)return;if((odd^=1)&&view!=='globe')return}tick(ms);bad=0}","slow=Math.max(0,1-Math.max(0,idle-18e4)/3000);if(!slow&&ms-last<2000)return;if(ms-last<25&&view!=='globe')return}else slow=1;tick(ms);bad=0}")
    r("touchT=rafT,odd=0,","touchT=rafT,slow=1,")
    r("const dt=Math.min(.05,(ms-last)/1000||0);last=ms;clock+=dt;","const dt=Math.min(.05,(ms-last)/1000||0)*slow;last=ms;clock+=dt;")
    # som: depois de bloquear o telemóvel faz-se um leitor novo; um vigia confirma que o som está mesmo a andar
    i=s.index("\n  if(ac&&ac.state!=='running'&&performance.now()-acT>8000)");j=s.index("\nfunction frame(ms)",i)
    s=s[:i]+"""}
function newAc(why){note(why+(ac?.state||'-')[0]);const a=ac;acT=performance.now();acBad=0;acAt=-1;ac=null;mus=null;now_=null;tune=null;for(const [k,q] of TAPE)if(!q.ok)TAPE.delete(k);try{a?.close()?.catch?.(()=>{})}catch{}wake()}
let acBad=0,acAt=-1;const muted=()=>!ac||hushed||!M.snd||self.ADS_?.busy||(document.hidden&&performance.now()-touchT>4000);
setInterval(()=>{if(muted()){acBad=0;acAt=-1;return}const z=ac.currentTime;acBad=ac.state!=='running'||z===acAt?acBad+1:0;acAt=z;if(APP&&acBad>1&&performance.now()-acT>10000)newAc('s')},1500);
/* num toque o telemóvel deixa sempre abrir o som */
const poke=()=>{if(hushed)return;if(APP&&acBad&&!muted()&&performance.now()-acT>1500)newAc('g');else if(!ac||ac.state!=='running'||!now_)wake()};"""+s[j:]
    r("{if(!ac||ac.state!=='running'||!now_)wake()}); // o telem","poke); // o telem") if "addEventListener(n,()=>{if(!ac||ac.state!=='running'||!now_)wake()});" not in s else r("addEventListener(n,()=>{if(!ac||ac.state!=='running'||!now_)wake()});","addEventListener(n,()=>poke());")
    r("ac?.suspend?.()}else if(ac)wake()});","ac?.suspend?.()}else if(ac&&!hushed){if(APP)setTimeout(()=>{if(!document.hidden&&ac&&!hushed&&!self.ADS_?.busy)newAc('v')},400);else wake()}});")
    r("e.onclick=()=>{M.snd=!M.snd;spk();wake();","e.onclick=()=>{M.snd=!M.snd;spk();if(M.snd&&APP&&ac&&performance.now()-acT>1500)newAc('b');else wake();")
    r("q=compose(id);q.catch(","q=compose(id);q.then(()=>{q.ok=1},()=>{});q.catch(")
    # opções: objetos das festas
    r('<button class="go y" id="oclose"></button></div></section>','<button class="tg" id="fo" aria-pressed="true"><span><b></b><small></small></span><i></i></button><button class="go y" id="oclose"></button></div></section>')
    r("$('cb').setAttribute('aria-pressed',!!M.cb);spk()}","$('cb').setAttribute('aria-pressed',!!M.cb);const o=$('fo');o.setAttribute('aria-pressed',!M.nofe);o.querySelector('b').textContent=fu(10);o.querySelector('small').textContent=fu(11);spk()}")
    r("$('cb').onclick=()=>{","$('fo').onclick=()=>{nofe();options();if(S.mode==='start')home()};\n$('cb').onclick=()=>{")
    # modo de teste (só TestFlight): 5 toques seguidos em "Opções" abre tudo e não guarda nada; mais 5 volta ao normal
    r("const keep=()=>{try","let UNL=false;const keep=()=>{if(!UNL)try")
    r("const cityOpen=i=>TEST||","const cityOpen=i=>TEST||UNL||");r("const open=l=>{if(TEST)return true;","const open=l=>{if(TEST||UNL)return true;")
    r("mayOpen=()=>TEST||","mayOpen=()=>TEST||UNL||")
    r("async function sync(){if(","async function sync(){if(UNL||");r("function post(){soon();if(","function post(){if(UNL)return;soon();if(")
    r("const spk=()=>{","let taps=[];addEventListener('pointerup',e=>{if(!self.TESTER||!e.target.closest?.('#ot'))return;const n=Date.now();taps=[...taps.filter(q=>n-q<3000),n];if(taps.length<5)return;taps=[];if(UNL){location.reload();return}UNL=true;toasts.push([10,'Modo de teste','Tudo aberto, nada fica guardado']);toast()},true);\nconst spk=()=>{")
    r("},c,v,to,...(z===undefined?{}:{z})})","},fs:1,c,v,to,...(z===undefined?{}:{z})})")
    # tocar duas vezes nunca faz zoom, em nenhuma página
    r("</style>\n<section id=\"start\"",":where(*){touch-action:manipulation}#ot{-webkit-user-select:none;user-select:none}\n</style>\n<section id=\"start\"")
    # mapa: Espanha
    r("[224,420]","[186,421]")
    return s
if __name__=='__main__':
    for f in FILES:
        s=open(f).read()
        try: open(f,'w').write(fix(s))
        except (AssertionError,ValueError) as e: print(f,repr(e)[:300])
