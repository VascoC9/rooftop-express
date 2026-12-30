# festas do mundo: 25 por ano, com objeto, enfeites, explicação e carimbo. Corre depois da v45
import json
from v35 import FILES
from festas_txt import F,UI
DES=open('/home/claude/liu/festas_des.js').read()
LS=['en','pt','es','fr','ko','ja','zh']
nb=lambda l,t:t.replace(' !','\u00a0!').replace(' :','\u00a0:') if l=='fr' else t
ON='ano reis lunar carnaval patrick primavera pascoa livro santos verao juillet estrelas tomatina outono halloween martinho natal'.split()
FX={l:{k:[nb(l,x) for x in F[k][l]] for k in ON} for l in LS}
UI={l:[nb(l,x) for x in UI[l]] for l in LS}
JS="const FX="+json.dumps(FX,ensure_ascii=False,separators=(',',':'))+",FU="+json.dumps(UI,ensure_ascii=False,separators=(',',':'))+r""";
const fu=(i,...a)=>FU[M.lang][i].replace(/\{(\d)\}/g,(_,k)=>a[k]),NST=20;
/* datas das festas; as que mudam todos os anos vêm da Páscoa ou de uma tabela (as da lua estão até 2030) */
const easter=y=>{const a=y%19,b=y/100|0,c=y%100,d=b>>2,e=b%4,f=(b+8)/25|0,g=(b-f+1)/3|0,h=(19*a+b-d-g+15)%30,i=c>>2,k=c%4,l=(32+2*e+2*i-h-k)%7,m=(a+11*h+22*l)/451|0,n=h+l-7*m+114;return new Date(y,(n/31|0)-1,n%31+1)};
const MOON={lunar:['2027-02-06','2028-01-26','2029-02-13','2030-02-03'],eid:['2027-03-10','2028-02-27','2029-02-15','2030-02-05'],holi:['2027-03-22','2028-03-11','2029-03-01','2030-03-20'],lua:['2027-09-15','2028-10-03','2029-09-22','2030-09-12'],diwali:['2027-10-29','2028-10-17','2029-11-05','2030-10-26']};
const FIX={ano:[1228,1304],reis:[105,109],patrick:[314,319],hanami:[401,411],songkran:[412,417],livro:[420,425],primavera:[320,327],verao:[621,628],outono:[922,929],santos:[608,629],tanabata:[702,708],juillet:[712,716],inhame:[802,808],estrelas:[809,815],halloween:[1018,1031],muertos:[1101,1104],martinho:[1108,1115],natal:[1201,1226]},
  OFF={lunar:[-2,9],eid:[-1,3],holi:[-1,2],lua:[-4,2],diwali:[-3,1]};
const day_=(d,n)=>new Date(d.getFullYear(),d.getMonth(),d.getDate()+n);
function span(id,y){if(FIX[id]){const [a,b]=FIX[id],D=v=>new Date(y,(v/100|0)-1,v%100);return[D(a),D(b)]}if(id==='carnaval'||id==='pascoa'){const e=easter(y),o=id==='pascoa'?[-5,1]:[-52,-46];return o.map(n=>day_(e,n))}
  if(id==='tomatina'){let d=new Date(y,7,31);while(d.getDay()!==3)d=day_(d,-1);return[day_(d,-3),day_(d,2)]}const s=MOON[id].find(q=>+q.slice(0,4)===y);if(!s)return null;const [Y,m,d]=s.split('-').map(Number),e=new Date(Y,m-1,d);return OFF[id].map(n=>day_(e,n))}
const FEST=['ano','reis','lunar','carnaval','patrick','primavera','pascoa','livro','santos','verao','juillet','estrelas','tomatina','outono','halloween','martinho','natal'];
/* onde se festeja: cidades pela ordem do jogo (3 por país); sem lista é em todo o lado */
const PT_=[0,1,2],EN_=[3,4,5],FR_=[6,7,8],ES_=[9,10,11],IT_=[12,13,14],WH={reis:[...PT_,...FR_,...ES_],lunar:[4,5,8],carnaval:[...PT_,6,...ES_,...IT_],patrick:EN_,livro:[11],santos:PT_,juillet:FR_,estrelas:[...ES_,...IT_],tomatina:ES_,martinho:PT_};
const where=id=>{const L=WH[id];if(!L)return fu(9);const o=[];for(let i=0;i<5;i++){const q=L.filter(c=>(c/3|0)===i);if(q.length===3)o.push(t(LAND[i]));else for(const c of q)o.push(t(CITY[c].id))}return o.join(', ')};
/* festas de hoje; em cada cidade vale primeiro a que é só de lá e depois a que começou mais tarde */
function festAll(n=new Date()){const d=new Date(n.getFullYear(),n.getMonth(),n.getDate()),o=[];for(const id of FEST)for(const y of[d.getFullYear()-1,d.getFullYear()]){const s=span(id,y);if(s&&d>=s[0]&&d<=s[1]&&!o.some(q=>q.id===id))o.push({id,a:s[0],b:s[1]})}return o.sort((a,b)=>!!WH[b.id]-!!WH[a.id]||b.a-a.a)}
const ev=(c=S.may?-1:S.city)=>LIVE.find(q=>!WH[q.id]||WH[q.id].includes(c))||null,swap=()=>!M.nofe&&ev();
/* no passaporte só aparecem as que já começaram desde o lançamento */
const met=id=>{if(UNL||M.fest?.[id])return true;const n=new Date();for(let y=2026;y<=n.getFullYear();y++){const s=span(id,y);if(s&&s[0]<=n&&s[0]>=new Date(2026,11,28))return true}return false};
const nextSpan=id=>{const d=day_(new Date(),0);for(let y=d.getFullYear()-1;y<d.getFullYear()+4;y++){const s=span(id,y);if(s&&s[1]>=d)return s}return null};
let EVX=null,LIVE=festAll();const evd=()=>ev().id==='natal'?'sleigh':'ev_'+ev().id,dm=d=>d.toLocaleDateString(M.lang==='pt'?'pt-PT':M.lang==='zh'?'zh-CN':M.lang,{day:'numeric',month:'long'});
const HUES={primavera:['#ff6fa8','#ffd45c','#8fd06a','petal'],verao:['#ffd45c','#ff7a5c','#4fb4e8','conf'],outono:['#ef7f24','#b5602f','#6a2f8f','leaf'],ano:['#ffd45c','#8fd8ff','#fff6e6','conf'],reis:['#ffd45c','#d8322c','#3f9a5a','spark'],lunar:['#e2322c','#ffd45c','#e2322c','lamp'],carnaval:['#ff5a8a','#ffd45c','#2fc6a0','conf'],eid:['#ffd45c','#2f9e8f','#e2442f','lamp'],patrick:['#37a35c','#fff6e6','#ff9a3a','leaf'],holi:['#ff4f9a','#ffd02e','#7a5cf0','conf'],pascoa:['#ff9ab5','#8fd8ff','#ffe07a','petal'],hanami:['#ffb7cf','#fff0f5','#ff8fb2','petal'],songkran:['#8fdcff','#ffd45c','#4fb4e8','drop'],livro:['#d8242a','#ffd45c','#ff8a70','petal'],flor:['#ff6fa8','#ffd45c','#b07af0','petal'],santos:['#e2442f','#ffd45c','#37a35c','conf'],tanabata:['#e2442f','#ffd45c','#4f8fe0','spark'],juillet:['#2b57a8','#fffaf0','#d8322c','lamp'],inhame:['#d9854a','#3d8a45','#ffd45c','leaf'],estrelas:['#ffd45c','#fffdf6','#8fd8ff','star'],tomatina:['#e0342a','#ff7a5c','#3d9a4a','conf'],lua:['#ffd45c','#e0a04a','#fff3b0','lamp'],vindima:['#6a2f8f','#5aa84f','#c49be0','leaf'],halloween:['#ef7f24','#6a3a9a','#2a1a3a','leaf'],diwali:['#ff9a2e','#ffd45c','#e23a7a','spark'],muertos:['#f28a1c','#d6327a','#7a5cf0','petal'],martinho:['#b5602f','#e0a04a','#7a3a1c','leaf'],natal:['#e2442f','#fff6e6','#37a35c','spark']};
/* corda de enfeites de um lado ao outro */
function garland(c){const h=HUES[ev().id],lamp=h[3]==='lamp'||h[3]==='spark',st=S.mode==='start',y0=H*(st?.262:.572),X=[-10,W*.36,W*.7,W+10];for(let k=0;k<3;k++){const a=X[k],b=X[k+1],sag=20,ya=y0+(k%2?7:0),yb=y0+(k%2?0:7),P=u=>[a+(b-a)*u,ya+(yb-ya)*u+4*sag*u*(1-u)];line(c,`M${a} ${ya}Q${(a+b)/2} ${(ya+yb)/2+sag*2} ${b} ${yb}`,'#fff6e6cc',1.300);const n=6;for(let i=0;i<n;i++){const [x,y]=P((i+.5)/n),q=h[(i+k)%3];if(lamp){dot(c,x,y+7,8.500,q+'33');c.beginPath();c.ellipse(x,y+7,4.800,5.600,0,0,TAU);c.fillStyle=q;c.fill();c.fillStyle='#ffffff66';c.fillRect(x-1,y+3,1.600,7)}else shape(c,`M${x-5.500} ${y}H${x+5.500}L${x} ${y+11}Z`,q)}}}
/* coisas a cair devagar: confetes, pétalas, folhas, gotas, faíscas ou estrelas */
function falling(g){if(calm)return;const h=HUES[ev().id],k=h[3],up=k==='spark'||k==='lamp',n=k==='star'?3:13;for(let i=0;i<n;i++){const r1=(i*.618+.13)%1,r2=(i*.377+.41)%1,v=k==='star'?.16+r2*.1:k==='drop'?.13+r2*.05:.022+r2*.02,u=(clock*v+r2+r1*3)%1;
    if(k==='star'){if(u>.35)continue;const z=u/.35,x=W*(.2+r1*.9)-z*W*.5,y=H*.06+r2*H*.16+z*H*.2;g.globalAlpha=Math.sin(z*Math.PI);line(g,`M${x+34} ${y-14}L${x} ${y}`,'#fff3b0',1.800);dot(g,x,y,2.400,'#fffdf6');continue}
    const y=(up?1-u:u)*H*.74,x=W*r1+Math.sin(clock*.7+i*2)*15;g.globalAlpha=.8*Math.min(1,Math.sin(u*Math.PI)*3);g.save();g.translate(x,y);g.fillStyle=h[i%3];if(up){dot(g,0,0,5,h[i%3]+'44');dot(g,0,0,1.900,'#fff3b0')}else{g.rotate(clock*(k==='conf'?1.600:.6)*(i%2?1:-1)+i);g.beginPath();if(k==='conf')g.rect(-3,-2,6,4);else if(k==='drop')g.ellipse(0,0,1.800,3.600,0,0,TAU);else g.ellipse(0,0,k==='leaf'?5.500:4,k==='leaf'?2.500:2.700,0,0,TAU);g.fill()}g.restore()}g.globalAlpha=1}
const icon_=(e,id,on=true)=>{const c=e.getContext('2d'),z=e.width/64;c.setTransform(z,0,0,z,0,0);c.clearRect(0,0,64,64);if(!on)c.filter='grayscale(1)';sprite(c,id==='natal'?'sleigh':'ev_'+id,32,33,0,1,0)};
const seen_=()=>FEST.filter(met),stamps=()=>FEST.filter(id=>(M.fest?.[id]||0)>=NST).length;
function festCard(id){const [n,o,x]=FX[M.lang][id],live=LIVE.some(q=>q.id===id),q=Math.min(NST,M.fest?.[id]||0),s=nextSpan(id);
  BOARD.open(`<div class="fz"><canvas id="fcv" width="288" height="288"></canvas><h2>${n}</h2><small>${where(id)}${s?`<br>${dm(s[0])} – ${dm(s[1])}`:''}</small><p>${x}</p>${q>=NST?`<p class="fk">★ ${fu(4)}</p>`:`<p class="fk">${live?M.nofe?fu(12,NST):fu(1,o,NST):fu(7,NST)}</p>${live||q?`<div class="fb"><i><s style="width:${q/NST*100}%"></s></i><em>${q}/${NST}</em></div>`:''}`}</div>${UNL?`<button class="alt" id="ftry">${EVX===id?fu(6):fu(5)}</button>`:''}${live?`<button class="tg" id="fof" aria-pressed="${!M.nofe}"><span>${fu(10)}</span><i></i></button>`:''}<button class="go y" id="fpas">${fu(2)}</button><button class="go" id="nx">${t('close')}</button>`);
  icon_($('fcv'),id);$('fpas').onclick=()=>{wake();passport()};if($('fof'))$('fof').onclick=()=>{wake();nofe();festCard(id)};if(UNL)$('ftry').onclick=()=>{wake();EVX=EVX===id?null:id;fresh_ev();BOARD.shut();if(S.mode==='start'){view='home';home()}}}
function nofe(){if(M.nofe)delete M.nofe;else M.nofe=1;AIR=[];keep()}
function passport(){const L=seen_();BOARD.open(`<div class="fz"><h2>${fu(2)}</h2><small>${fu(3,stamps(),L.length)}</small><p>${fu(8)}</p><div class="fg">${L.map(id=>{const ok=(M.fest?.[id]||0)>=NST,s=nextSpan(id);return`<button data-f="${id}" class="${ok?'ok':''}${LIVE.some(q=>q.id===id)?' on':''}"><canvas width="128" height="128"></canvas><b>${FX[M.lang][id][0]}</b><small>${s?dm(s[0]):''}</small></button>`}).join('')}</div></div><button class="go" id="nx">${t('close')}</button>`);
  for(const b of document.querySelectorAll('.fg button')){icon_(b.firstChild,b.dataset.f);b.onclick=()=>{wake();festCard(b.dataset.f)}}const o=document.querySelector('.fg .on');if(o)o.parentNode.scrollTop=o.offsetTop-o.parentNode.offsetTop-60}
function fresh_ev(){const was=ev()?.id;LIVE=EVX?[{id:EVX,a:new Date(),b:new Date()}]:festAll();if(ev()?.id===was)return;AIR=[];if(base&&S.mode==='start')build()}
/* com a troca desligada conta o objeto que está no lugar do da festa */
function festHit(f){const e=ev();if(!e||S.tut)return;const F=C().fly[f.k];if(M.nofe?!(S.may?f.k===0:F.fs):(f.d||F.d)!==evd())return;const n=(M.fest??={})[e.id]=(M.fest[e.id]||0)+1;if(n===NST){toasts.push([2,fu(4),FX[M.lang][e.id][0]]);toast()}}
"""
def fix(s):
    def r(a,b,n=1):
        nonlocal s
        assert s.count(a)==n,(s.count(a),a[:90]); s=s.replace(a,b)
    i=s.index("stork(c,f,T){");s=s[:i]+DES+s[i:]
    r("/* a cor diz a velocidade, em todas as cidades",JS+"/* a cor diz a velocidade, em todas as cidades")
    r("({get d(){return XMAS&&","({get d(){return swap()&&(c==='#f8483c'||c==='#ff9130')?evd():XMAS&&!M.nofe&&")
    r("XMAS&&!k&&rand()<.3?'sleigh'","swap()&&!k&&rand()<.4?evd():XMAS&&!M.nofe&&!k&&rand()<.3?'sleigh'")
    r("const t=(k,...a)=>TXT[M.lang]","const t=(k,...a)=>k.startsWith('ev_')?FX[M.lang][k.slice(3)][1]:TXT[M.lang]")
    r("S.city*7)*77));light()}","S.city*7)*77));if(ev())garland(c);light()}")
    r("const R=rule(),live=S.mode!=='start';\n","const R=rule(),live=S.mode!=='start';if(ev())falling(g);\n")
    r("if(pts!==1)say(q.x,q.y-34,'+'+pts);","festHit(f);if(pts!==1)say(q.x,q.y-34,'+'+pts);")
    r("done free cl best rec seen far op st tro wk tut sd'","done free cl best rec seen far op st tro wk tut sd fest'")
    r("for(const k of['done','free','best','rec'])M[k]=top_","for(const k of['done','free','best','rec','fest'])M[k]=top_")
    # menu: etiqueta da festa, explicação na primeira vez e passaporte nos troféus
    r("<button id=\"soon\" data-v=\"home\"></button>","<button id=\"soon\" data-v=\"home\"></button><button id=\"fes\" data-v=\"home\"><canvas width=\"96\" height=\"96\"></canvas><span></span></button>")
    r("function home(){navbar();","function home(){fresh_ev();navbar();")
    r("$('tabs').innerHTML=`<button class=\"go\" id=\"now\">","festChip();$('tabs').innerHTML=`<button class=\"go\" id=\"now\">")
    r("function home(){fresh_ev();","""function festChip(){const e=$('fes'),A=LIVE[0];e.hidden=view!=='home'||!A||(!self.Capacitor&&innerHeight<780);if(e.hidden)return;const two=LIVE.length>1;e.lastChild.innerHTML=`<b>${LIVE.map(q=>FX[M.lang][q.id][0]).join(' + ')}</b>${EVX?'':two?fu(2):(WH[A.id]?where(A.id)+' · ':'')+fu(0,dm(A.b))}`;icon_(e.firstChild,A.id);e.onclick=()=>{wake();two?passport():festCard(A.id)};
  if(EVX||!M.done?.[3])return;const key=q=>q.id+q.b.getFullYear(),nw=()=>LIVE.find(q=>!(M.fe||'').includes(key(q)));if(!nw())return;setTimeout(()=>{const q=nw();if(q&&view==='home'&&S.mode==='start'&&$('crd').hidden){M.fe=[...(M.fe||'').split(',').filter(Boolean),key(q)].slice(-6).join();keep();festCard(q.id)}},1400)}
function home(){fresh_ev();""")
    r("</header><ul>${row(P)+","</header><button id=\"fpp\"><canvas width=\"96\" height=\"96\"></canvas><span><b>${fu(2)}</b>${fu(3,stamps(),seen_().length)}</span></button><ul>${row(P)+")
    r("else if(view==='tro'){shelf();newDots()}","else if(view==='tro'){shelf();newDots();festRow()}")
    r("function newDots(){","function festRow(){const b=$('fpp');if(!b)return;icon_(b.firstChild,LIVE[0]?.id||seen_().at(-1)||'ano');b.onclick=e=>{e.stopPropagation();wake();passport()}}\nfunction newDots(){")
    r("</style>\n<section id=\"start\"","""#fes{align-self:center;width:auto;max-width:92%;margin-top:12px;display:flex;align-items:center;gap:9px;background:var(--deep);color:var(--ink);border-radius:26px;padding:4px 18px 4px 7px;font:500 14px/1.25 var(--body);text-align:left;min-height:48px;box-shadow:0 0 0 2px var(--sun)}#fes b{display:block;font-size:16px;color:var(--sun)}#fes[hidden]{display:none}#fes canvas,#fpp canvas{width:40px;height:40px;flex:none}
#fpp{display:flex;align-items:center;gap:12px;width:100%;text-align:left;background:#ffffff12;color:#cfe0e3;border-radius:18px;padding:8px 14px;margin:10px 0 2px;font:500 14px/1.3 var(--body)}#fpp b{display:block;color:var(--sun);font-size:17px}
.fz{text-align:center}#ci .fz h2{margin:2px 0}#ci .fz #fcv{width:96px;height:96px;display:block;margin:0 auto}#ci .fz>small{color:var(--sun);font-size:14px;font-weight:700}#ci .fz p{margin:9px 0 0;font-size:16px;line-height:1.42;color:var(--ink)}#ci .fz .fk{font-size:14px;color:#cfe0e3}.fb{display:flex;align-items:center;gap:10px;margin-top:9px}.fb i{flex:1;height:8px;border-radius:8px;background:#ffffff22;overflow:hidden}.fb s{display:block;height:100%;background:var(--sun)}.fb em{font:700 14px/1 var(--body)}
.tg{display:flex;align-items:center;gap:12px;width:100%;margin-top:12px;background:none;color:#cfe0e3;font:700 15px var(--body);text-align:left;min-height:40px;padding:0 4px}.tg span{flex:1}.tg i{width:50px;height:30px;flex:none;border-radius:15px;background:#ffffff33;position:relative}.tg i::after{content:'';position:absolute;left:3px;top:3px;width:24px;height:24px;border-radius:50%;background:#fff6e6;transition:transform .2s}.tg[aria-pressed=true] i{background:#37a35c}.tg[aria-pressed=true] i::after{transform:translateX(20px)}.tg small{display:block;font:500 14px var(--body);color:#b9cdd0}#box .tg{margin-top:16px;padding:0;color:inherit}
.fg{display:flex;flex-wrap:wrap;justify-content:center;gap:9px;max-height:46dvh;overflow:auto;margin:12px 0 0;-webkit-overflow-scrolling:touch}.fg button{width:calc(33.3% - 6px);background:#ffffff0d;border-radius:16px;padding:8px 4px;color:#cfe0e3;font:500 12px/1.25 var(--body)}.fg canvas{width:52px;height:52px;display:block;margin:0 auto 3px;filter:grayscale(1);opacity:.6}.fg .ok canvas,.fg .on canvas{filter:none;opacity:1}.fg b{display:block;font-size:13px;overflow-wrap:anywhere;color:var(--ink)}.fg .ok{box-shadow:inset 0 0 0 2px var(--sun)}.fg .on{background:#ffffff26}#ci #fpas{margin-top:14px}#ci #ftry{margin:12px auto 0}
</style>\n<section id="start\"""")
    return s
if __name__=='__main__':
    for f in FILES:
        s=open(f).read()
        try: open(f,'w').write(fix(s))
        except (AssertionError,ValueError) as e: print(f,repr(e)[:300])
