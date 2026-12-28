import re
s=open('v27base.html').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:110]); s=s.replace(a,b)
# ===== cores = velocidade: vermelho/laranja lento, amarelo, verde, azul rápido
r("const SL=(d,c,to,z,v=25)=>({get d(){return XMAS?'sleigh':d},c,get v(){return XMAS?25:v},to,","/* a cor diz a velocidade, em todas as cidades: vermelho e laranja são lentos, depois amarelo, verde e, o mais rápido, azul */\nconst SL=(d,c,to,z,v=25)=>({get d(){return XMAS?'sleigh':d},c,v,to,")
r("{d:'stork',c:'#ff6f91',v:47,to:'nest'}","{d:'stork',c:'#8fd8ff',v:47,to:'nest'}")
r("{d:'cabin',c:'#8fd8ff',v:40,to:'bluech'},SL('seagull','#ff6a50','redch',0,50)","{d:'cabin',c:'#8fd8ff',v:48,to:'bluech'},SL('seagull','#ff6a50','redch',0,37)")
r("{d:'seagull',c:'#ffd45c',v:47,to:'nest'}","{d:'seagull',c:'#8fd8ff',v:47,to:'nest'}",2)
r("{d:'teapot',c:'#8fd8ff',v:36,to:'bluech'},{d:'bee',c:'#ffd45c',v:48,to:'hive'}","{d:'teapot',c:'#8fd8ff',v:48,to:'bluech'},{d:'bee',c:'#ffd45c',v:36,to:'hive'}")
r("SL('cab','#ffd45c','yellowch'),{d:'bus',c:'#ff6a50',v:35,to:'stop'}","SL('cab','#ffd45c','yellowch',undefined,36),{d:'bus',c:'#ff6a50',v:26,to:'stop'}")
r("SL('fan','#8fd8ff','bluech'),{d:'guitar',c:'#ffd45c',v:35,to:'cafe'},{d:'dancer',c:'#ff6a50',v:46,to:'tablao'}","SL('fan','#8fd8ff','bluech',undefined,47),{d:'guitar',c:'#ffd45c',v:35,to:'cafe'},{d:'dancer',c:'#ff6a50',v:26,to:'tablao'}")
r("{d:'gondola',c:'#2fe0a2',v:35,to:'pier'},{d:'marklion',c:'#ffd45c',v:48,to:'cafe'}","{d:'gondola',c:'#2fe0a2',v:48,to:'pier'},{d:'marklion',c:'#ffd45c',v:35,to:'cafe'}")
# ===== regras: on(k) serve a cidade ou o Mayhem
s=re.sub(r"C\(\)\.rule===('(?:tower|drift|smoke|tide|siesta|combo|swap|cable|pizza)')",r"on(\1)",s)
i=s.index("function special(dt,R){const k=C().rule;"); j=s.index("const left=f=>",i); b=s[i:j].replace("{const k=C().rule;","{",1); b=re.sub(r"if\(k===('\w+')\)",r"if(on(\1))",b); assert "k==='" not in b; s=s[:i]+b+s[j:]
r("t(C().rule==='tide'?'flood':'smoky')","t(on('tide')&&!(on('smoke')&&S.sm.i===f.z)?'flood':'smoky')") if "t(C().rule==='tide'?'flood':'smoky')" in s else r("t(on('tide')?'flood':'smoky')","t(on('tide')&&!(on('smoke')&&S.sm.ph===2&&S.sm.i===f.z)?'flood':'smoky')")
r("shut=z=>on('smoke')?S.sm.ph===2&&S.sm.i===z:on('tide')&&waterY()<tg[z].y+14;","shut=z=>(on('smoke')&&S.sm.ph===2&&S.sm.i===z)||(on('tide')&&waterY()<tg[z].y+14);")
r("const C=()=>CITY[S.city],COL=","""const C=()=>S.may?MAY:CITY[S.city],on=k=>C().rule===k||(!!S.may&&S.mx.includes(k)),COL=""")
r("let S=fresh();","""/* ---------- Mayhem: tudo misturado ---------- */
const MAY={id:'mayhem',k:2,rule:'mayhem',tint:['#6a5fb0','#ff9f86',.55],fly:[{d:'bus',c:'#ff6a50',v:25,to:'redch'},{d:'boat',c:'#2fe0a2',v:36,to:'pier'},{d:'plane',c:'#8fd8ff',v:49,to:'bluech'}]};
const POOL=[['bus','dancer','lantern','beret','flowers','narrowboat','mask','dragon','vespa','icevan','carnation','rabelo'],['boat','gondola','tram','guitar','pizza','croissant','funicular','churros','paella','gelato','cab'],['plane','umbrella','cabin','stork','eagle','pigeon','teapot','bull','ball','machine','nata','seagull']];
const MIX={gifts:'brighton',smoke:'manchester',ravens:'london',drift:'nice',swap:'lyon',tower:'paris',siesta:'seville',rush:'madrid',cable:'barcelona',combo:'florence',pizza:'rome',tide:'venice',wind:'lisboa',fog:'porto'}; // regra: cidade de onde vem
const PAN=[['porto','lisboa','brighton','paris','madrid','barcelona','florence','rome','venice'],['faro','brighton','venice'],['london','madrid','florence']];
let S=fresh();""")
r("wd:{t:7,ph:0,dx:1,dy:0,vx:0,vy:0}});","wd:{t:7,ph:0,dx:1,dy:0,vx:0,vy:0},may:false,mx:[],mt:0,pan:null,was:''});")
r("  const c=C(),K=c.k,n=S.n;let o;\n","""  const c=C(),K=c.k,n=S.n;let o;
  if(S.may)return{goal:70,m:1.050+Math.min(1.200,n*.006),wait:Math.max(.5,2.700*.989**n),cap:5+(n/11|0),u:Math.min(1,.25+n*.01),fog:on('fog')?3:0,cloud:0,veil:0,wind:on('wind')?1:0}; // Mayhem
""")
r("S.fl.push({id:S.id++,k,x:L?-E:W+E,","const d=S.may?(k===1&&on('pizza')&&Math.random()<.6?'pizza':XMAS&&!k&&Math.random()<.3?'sleigh':pick(Math.random,POOL[k])):C().fly[k].d;S.fl.push({id:S.id++,k,d,x:L?-E:W+E,")
r("...(C().fly[k].d==='pizza'?","...(d==='pizza'&&on('pizza')?")
r("sprite(g,C().fly[f.k].d,f.x,","sprite(g,f.d||C().fly[f.k].d,f.x,")
r("let signT;\n","""let signT;
/* a cada 7 entregas entra mais uma regra; com cinco ativas, sai a mais antiga */
function stir(first){const p=Object.keys(MIX).filter(k=>!S.mx.includes(k)&&k!==S.was),k=pick(Math.random,first?p.filter(k=>['gifts','siesta','smoke','ravens','swap'].includes(k)):p),n=fresh();
  if(S.mx.length>=5)quit(S.mx.shift());const set={smoke:['sm'],ravens:['rt'],siesta:['si'],swap:['sw'],rush:['ru'],tide:['td'],combo:['co'],gifts:['gw2'],wind:['wd'],fog:['sky']}[k]||[];for(const q of set)S[q]=n[q];
  if(k==='smoke')S.sm.t=2;if(k==='ravens')S.rt=3;if(k==='siesta')S.si.t=4;if(k==='swap')S.sw=5;if(k==='rush')S.ru=5;if(k==='tide')S.td.t=3;if(k==='wind')S.wd.t=1;if(k==='gifts')S.gw2=2;S.mx.push(k);if(!first)[0,2,4].forEach((n,i)=>bell(SCALE[n],.15+i*.12));
  const e=$('ban');e.innerHTML=`<b>+ ${t(MIX[k])}</b><span>${t(k==='fog'?'mfog':k==='wind'?'mwind':'d'+MIX[k])}</span>`;e.hidden=false;clearTimeout(signT);signT=setTimeout(()=>e.hidden=true,3600)}
function quit(k){S.was=k;const n=fresh();if(k==='siesta')S.si=n.si;if(k==='smoke')S.sm=n.sm;if(k==='swap')S.map=null;if(k==='wind')S.wd=n.wd;if(k==='fog')S.sky=[];if(k==='ravens')S.rv=[];if(k==='combo')S.co=[];if(k==='tide')S.td=n.td;if(k==='drift')tg[1].x=tg[1].x0;if(k==='pizza')for(const f of S.fl){delete f.hot;delete f.hot0}}
function mayhem(){S=fresh();S.may=true;S.mode='play';S.pan=PAN.map(a=>pick(Math.random,a));while(S.pan[0]===S.pan[1]||S.pan[2]===S.pan[0])S.pan[0]=pick(Math.random,PAN[0]);view='may';fx=[];build();hud();if(!M.seen.mayhem)show('intro');else{show('play');stir(true)}}
""")
r("if(!S.lvl&&!S.tut){beatUp();if(S.leg>=rule().goal","if(S.may){beatUp();if(Math.floor(S.n/7)>S.mt){S.mt++;stir()}return}if(!S.lvl&&!S.tut){beatUp();if(S.leg>=rule().goal")
r("v:()=>Math.max(M.rec.tour||0,S.lvl||S.tut?0:S.score)","v:()=>Math.max(M.rec.tour||0,S.lvl||S.tut||S.may?0:S.score)")
r("if(!S.lvl&&S.score>(M.rec.tour||0)){M.rec.tour=S.score;isNew=true}","{const k=S.may?'may':'tour';if(!S.lvl&&S.score>(M.rec[k]||0)){M.rec[k]=S.score;isNew=true}}")
r("const pace=()=>S.mode==='start'||S.lvl||S.tut?1:","const pace=()=>S.mode==='start'||S.lvl||S.tut?1:S.may?1+Math.min(.4,S.n*.005):")
r("(S.lvl?t('level')+' '+num(S.lvl):S.st+1+'/'+TOUR.length)}","(S.lvl?t('level')+' '+num(S.lvl):S.may?'':S.st+1+'/'+TOUR.length)).replace(/ · $/,'')}")
r("say(tg[k].x,tg[k].y-36,t('here')","if(!S.may)say(tg[k].x,tg[k].y-36,t('here')")
r("if((k==='siesta'&&S.si.k!==undefined)||(k==='rush'&&S.ru<1.800))pill(W/2,112,t(k)+(k==='siesta'?': '+t(C().fly[S.si.k].d):''),'#ffd45c');\n    if(k==='combo')","if(on('siesta')&&S.si.k!==undefined)pill(W/2,on('combo')?142:112,t('siesta')+(S.may?'':': '+t(C().fly[S.si.k].d)),S.may?COL(S.si.k):'#ffd45c');else if(on('rush')&&S.ru<1.800)pill(W/2,on('combo')?142:112,t('rush'),'#ffd45c');\n    if(on('combo'))")
r("if(live&&S.mode!=='intro'){const k=C().rule;","if(live&&S.mode!=='intro'){")
r("(k==='rush'&&S.ru","") if False else None
# corda do teleférico com postes, torre e cais no Mayhem
r("  const x0=W*.5,yt=H*TOP,yb=H*FOOT,P=(u,d)","  tower(c);\n  @@T@@  const x0=W*.5,yt=H*TOP,yb=H*FOOT,P=(u,d)")
i=s.index("@@T@@"); j=s.index("  const pal=['#efe4cf'",i); body=s[i+5:j]; s=s[:i].rstrip(' ')+s[j:]
r("const SCENE={\n","function tower(c){\n"+body+"}\nlet TW=null;\nconst SCENE={\nmayhem(c,r){ // três cidades coladas em diagonal, sorteadas em cada jogo\n  const X=[-.05,.3,.655,1.050],T=[],inn=(x,y,j)=>{const e=k=>W*(X[k]+(k%3?.05*(.5-y/H):0));return x>=e(j)&&x<e(j+1)};S.pan.forEach((id,j)=>{const a=wins,b=bulbs;wins=[];bulbs=[];c.save();c.beginPath();const e=(k,y)=>W*(X[k]+(k%3?.05*(.5-y):0));c.moveTo(e(j,0),0);c.lineTo(e(j+1,0),0);c.lineTo(e(j+1,1),H);c.lineTo(e(j,1),H);c.closePath();c.clip();SCENE[id](c,r);c.restore();T[j]={...tg[j]};wins=[...a,...wins.filter(w=>inn(w.x,w.y,j)&&inn(w.x+w.w,w.y,j))];const top=bulbs.top;bulbs=[...b,...bulbs.filter(w=>inn(w.x,w.y,j))];bulbs.top=b.top||(top&&inn(top.x,top.y,j)?top:undefined)});\n  tg=T;tg[1].x0=tg[1].x;stars=[];for(const k of[1,2])line(c,`M${W*(X[k]+.025)} -5L${W*(X[k]-.025)} ${H+5}`,'#fff6e6',5)},\n")
r("  if(on('drift'))yacht(g,tg[1]);","  if(S.may&&on('tower')){if(!TW||TW.width!==cv.width||TW.height!==cv.height){TW=sheet();const c=TW.getContext('2d');c.scale(D*K,D*K);tower(c)}g.drawImage(TW,0,0,W,H)}\n  if(on('drift'))yacht(g,tg[1]);")
r("  if(on('cable')){line(g,","  if(on('cable')){if(S.may){lattice(g,W*.06,ropeY(0),H*.66,6,11,'#54646f');lattice(g,W*.94,ropeY(1),H*.66,5,11,'#54646f')}line(g,")
r("(S.city<3?S.city:S.city*7)*77)","(S.may?20+S.pan.join('').length:S.city<3?S.city:S.city*7)*77)")
r("  siesta(){dot(c,140,64,31","  mayhem(){[['#ff6a50',26,'lantern',.7],['#2fe0a2',64,'boat',1.200],['#8fd8ff',103,'plane',1.900]].forEach(([k,y,d,z])=>{dot(c,60,y,20,k+'44');F(d,60,y,.75);for(let i=0;i<4*z;i++)arrow(108+i*20,y,.8)})},\n  siesta(){dot(c,140,64,31")
r("  o.fog=c.veil==='fog'?o.veil:0;","  if(S.lvl&&K===2){const h=1+HARD[c.id]*o.u;o.m*=h;o.wait/=h;if(o.u>.5&&HARD[c.id]>.1)o.cap++} // iguala os finais das difíceis\n  o.fog=c.veil==='fog'?o.veil:0;")
r("function rule(){","const HARD={lisboa:.15,london:.03,paris:.34,barcelona:.4,venice:.06};\nfunction rule(){")
# ===== encomendas depois do Natal
r("function box(c,x,y,z){c.save();c.translate(x,y);c.scale(z,z);","function box(c,x,y,z){c.save();c.translate(x,y);c.scale(z,z);if(!XMAS){rr(c,-9,-7,18,15,2,'#c9935a');rr(c,3,-7,6,15,2,'#a87440');c.fillStyle='#f0d9a8';c.fillRect(-2.500,-7,5,15);rr(c,-7,2,5,4,1,'#fff6e6');c.restore();return}")
# ===== estrelas abrem cidades
r("const road=i=>i%3?!!M.done[CITY[i-1].to]:i===0||!!M.done[CITY[i-3].to]; // na carreira, acabar a fácil abre a média e a fácil do país seguinte","""const NEED=15,before=i=>i%3?i-1:i-3,starsIn=i=>{let n=0;for(let l=CITY[i].from;l<=CITY[i].to;l++)n+=M.done[l]||0;return n},starsAll=()=>CITY.reduce((a,_,i)=>a+starsIn(i),0);
const road=i=>i===0||!!M.op?.[i]||won(i)||starsIn(before(i))>=NEED; // metade das estrelas da cidade anterior abre a seguinte; a fácil abre também a fácil do país seguinte
if(!M.op){M.op={};CITY.forEach((_,i)=>{if(i&&M.done[CITY[before(i)].to])M.op[i]=1});keep()} // o que já estava aberto continua aberto
const MAYN=100,mayOpen=()=>TEST||starsAll()>=MAYN;""")
r("if(i<0)i=S.city;const c=CITY[i];for(let l=c.from;l<=c.to;l++)if(!M.done[l])return l;return c.from}","if(i<0){let b=null;CITY.forEach((c,j)=>{if(road(j))for(let l=c.from;l<=c.to;l++)if(!b||(M.done[l]||0)<(M.done[b]||0))b=l});return b}const c=CITY[i];for(let l=c.from;l<=c.to;l++)if(!M.done[l])return l;return c.from}")
r("t('locked',t(CITY[i%3?i-1:i-3].id))","t('locked',t(CITY[before(i)].id),NEED-starsIn(before(i)))")
r("a=[0,1,2].reduce((n,j)=>n+done(i*3+j,fr),0),b=[0,1,2].reduce((n,j)=>n+CITY[i*3+j].to-CITY[i*3+j].from+1,0)","a=[0,1,2].reduce((n,j)=>n+starsIn(i*3+j),0),b='90 ★'")
r("const o=bag(S.free);o[S.lvl]=","const o=bag(S.free),was=CITY.map((_,i)=>road(i)),mo=mayOpen();o[S.lvl]=")
r("keep();show('won');award()}","S.nu=CITY.map((_,i)=>i).filter(i=>road(i)&&!was[i]);if(S.nu.length)for(const i of S.nu)M.op[i]=1;S.nm=!mo&&mayOpen();keep();show('won');award()}")
r("OPT=W_&&last&&!S.free?[i%3<2?i+1:-1,i%3===0&&CITY[i+3]?i+3:-1].filter(j=>j>=0):[];const end=W_&&last&&!OPT.length;","cand=[i%3<2?i+1:-1,i%3===0&&CITY[i+3]?i+3:-1].filter(j=>j>=0),shutC=cand.filter(j=>!road(j));OPT=W_&&last&&!S.free?cand.filter(j=>road(j)&&done(j)<10):[];const end=W_&&last&&!OPT.length;")
r("W_?(end&&!S.free?t('cdone',t(LAND[land(i)])):OPT.length&&!S.free?t('unlocked',OPT.map(j=>t(CITY[j].id)).join(' + ')):t('lit'))","W_?(S.nu?.length||S.nm?t('unlocked',[...(S.nu||[]).map(j=>t(CITY[j].id)),...(S.nm?[t('mayhem')]:[])].join(' + ')):end&&!S.free&&shutC.length?t('need',NEED-starsIn(i),t(CITY[i].id),t(CITY[shutC[0]].id)):end&&!S.free&&i%3===2?t('cdone',t(LAND[land(i)])):t('lit'))")
# ===== pausa explica a regra
r('<p id="mp2" hidden></p><p id="mp"></p>','<p id="mp2" hidden></p><p id="mp"></p><p id="mp3" hidden></p>')
r("$('demo').hidden=$('mp2').hidden=m!=='intro';","{const x=m==='pause'&&!S.tut;$('mp3').hidden=!x;$('mp2').hidden=m!=='intro'&&!x;$('demo').hidden=m!=='intro'&&!(x&&(C().rule||C().id!=='faro'))}")
r("S.lvl?`${S.score} ${t('of')} ${rule().goal}`:`${t(C().id)} · ${S.st+1}/${TOUR.length} · `+p+","S.lvl?`${S.score} ${t('of')} ${rule().goal}`:(S.may?'':`${t(C().id)} · ${S.st+1}/${TOUR.length} · `)+p+")
r("t('rec',M.rec.tour||0)):'');","t('rec',M.rec[S.may?'may':'tour']||0)):'');\n  if(m==='pause'&&!S.tut){const c=C();$('mp3').textContent=(S.may?'':t(c.id)+' · ')+$('mp').textContent;$('mp2').textContent=t('d'+c.id);$('mp').textContent=S.may?S.mx.map(k=>t(MIX[k])).join(' + '):c.id==='faro'?t('ifaro'):t('i'+c.id);if(!$('demo').hidden)demo()}")
r("if(S.mode==='intro'){M.seen[C().id]=1;keep();show('play');","if(S.mode==='intro'){M.seen[C().id]=1;keep();show('play');if(S.may){stir(true);return}")
r("else if(S.mode==='over')begin(S.lvl,S.free);","else if(S.mode==='over'){if(S.may)mayhem();else begin(S.lvl,S.free)}")
r("$('malt').onclick=()=>S.tut?lesson(1):","$('malt').onclick=()=>S.may?mayhem():S.tut?lesson(1):")
r("$('play').onclick=()=>{wake();if(M.mode==='endless')begin(0);","$('play').onclick=()=>{wake();if(M.mode==='mayhem')mayhem();else if(M.mode==='endless')begin(0);")
# ===== troféu
r("{id:'clean',m:2,n:30,v:()=>Math.max(...LAND.map((_,j)=>[0,1,2].reduce((a,q)=>a+inCity(j*3+q,M.cl),0)))}","{id:'clean',m:2,n:CITY.length*10,v:()=>CITY.reduce((a,_,i)=>a+stars3(i),0)}")
# ===== modos no início, globo
r("['career','single','endless'].map((k,i)=>`<button class=\"go ${['','y','g'][i]}\" data-m=\"${k}\">${t(k)}</button>`)","['career','single','endless','mayhem'].map((k,i)=>`<button class=\"go ${['','y','g','v'][i]}\" data-m=\"${k}\"${k==='mayhem'&&!mayOpen()?' disabled':''}>${k==='mayhem'&&!mayOpen()?LOCK+t(k)+` · ${starsAll()}/${MAYN} ★`:t(k)}</button>`)")
r(".go.g{background",".go.v{background:#7a4fc4;box-shadow:0 5px 0 #472a7d}#tabs .go:disabled{background:#33525aee;box-shadow:none;font-size:16px}#tabs .go svg{width:13px;height:14px;margin-right:6px;vertical-align:-1px}.go.g{background")
r("view=M.mode==='endless'?'tour':'map';build();home();","if(M.mode==='mayhem'){view='may';home();$('back').focus({preventScroll:true});return}view='globe';GL.go('europe',true);home();")
r("$('back').onclick=()=>{view=view==='city'?'map':'home';","$('back').onclick=()=>{view=view==='city'?'map':view==='map'||view==='tour'?'globe':'home';")
r("t(view==='city'?'map':'menu')","t(view==='city'?'map':view==='map'||view==='tour'?'worldb':'menu')")
r("$('cname').textContent=view==='tro'?t('trophies'):","$('start').classList.toggle('sp',view==='globe');$('cname').textContent=view==='tro'?t('trophies'):view==='may'?t('mayhem'):")
r("if(view==='tro'){shelf();return}","if(view==='tro'){shelf();return}if(view==='globe'){GL.text();return}\n  if(view==='may'){$('td').textContent=t('imayhem');$('tl').innerHTML='';label();$('rt').textContent=t('recs');const z=M.rec.may;$('rl').innerHTML=`<div><dt>${t(z===1?'pt':'pts')}</dt><dd>${z||'–'}</dd></div>`;return}")
r("const lock=M.mode!=='endless'&&!cityOpen(S.city)","const lock=M.mode!=='endless'&&M.mode!=='mayhem'&&!cityOpen(S.city)")
r("M.mode==='endless'&&!lock?t('play')","(M.mode==='endless'||M.mode==='mayhem')&&!lock?t('play')")
r('data-v="map city tour tro"','data-v="map city tour tro may globe"',2); r('id="tour" data-v="tour"','id="tour" data-v="tour may"'); r('id="modes" data-v="city tour"','id="modes" data-v="city tour may"'); r('id="recs" data-v="tour"','id="recs" data-v="tour may"')
r('  <div id="tabs" data-v="home"></div>','  <div id="tabs" data-v="home"></div>\n  <section id="globe" data-v="globe"><canvas id="gl"></canvas><h3 id="gn" aria-live="polite"></h3><p id="gs"></p><div><button id="gp" aria-label="‹">‹</button><button class="go" id="gg"></button><button id="gx" aria-label="›">›</button></div></section>')
r("#tour{background","#start.sp{background:radial-gradient(circle at 50% 42%,#1d5a73,#0a2a33 72%)}#globe{margin:auto 0!important}#gl{display:block;width:min(100%,calc(100dvh - 330px),380px);min-width:220px;aspect-ratio:1;margin:6px auto 0;touch-action:none;cursor:grab}#gn{margin:12px 0 0;font:400 30px/1.1 var(--big)}#gs{margin-top:4px;font-weight:700;color:var(--sun)}#globe div{display:flex;gap:12px;justify-content:center;align-items:center;margin:14px 0 12px}#globe div>button:not(.go){width:50px;height:50px;flex:none;border-radius:50%;background:var(--deep);border:2px solid #ffffff2e;font-size:26px;line-height:1;padding:0 0 4px}#gg{min-width:180px}#mp3{font-size:15px!important;color:#b9cdd0}#cb{display:flex;align-items:center;gap:12px;width:100%;background:none;padding:0;margin-top:16px;text-align:left;min-height:44px}#cb span{flex:1}#cb small{display:block;font:500 14px var(--body);color:#b9cdd0}#cb i{width:50px;height:30px;flex:none;border-radius:15px;background:#ffffff33;position:relative}#cb i::after{content:'';position:absolute;left:3px;top:3px;width:24px;height:24px;border-radius:50%;background:var(--ink);transition:left .15s}#cb[aria-pressed=true] i{background:var(--sun)}#cb[aria-pressed=true] i::after{left:23px}\n@media (max-height:600px){#tabs{gap:9px;padding:10px 24px 12px}#tabs .go{min-height:48px;font-size:18px}#logo{font-size:min(15vw,44px);margin-top:4px}}\n#tour{background")
GEO=open('/home/claude/geo/globe.txt').read()
r("function frame(ms){","""/* ---------- globo (contornos: Natural Earth, domínio público) ---------- */
const GL=(()=>{const raw="""+GEO+""",L=Object.entries(raw).map(([id,v])=>[id,v.split('|').map(q=>{const a=q.split(' ').map(Number),o=[];for(let i=0;i<a.length;i+=2)o.push([a[i]*TAU/360,a[i+1]*TAU/360]);return o})]);
  const AT={europe:[14,50],asia:[92,38],ocean:[136,-24],namer:[-100,44],samer:[-61,-16],africa:[19,4]},IDS=Object.keys(AT),e=$('gl'),c=e.getContext('2d');let lon=14,lat=30,to=null,sel='europe',down=null,spin=0;
  const pr=(a,b)=>{const p=lat*TAU/360,l=a-lon*TAU/360,q=Math.cos(b);return[q*Math.sin(l),-(Math.cos(p)*Math.sin(b)-Math.sin(p)*q*Math.cos(l)),Math.sin(p)*Math.sin(b)+Math.cos(p)*q*Math.cos(l)]},wrap=a=>((a+540)%360+360)%360-180,near=()=>{let b=-2,k;for(const i of IDS){const z=pr(AT[i][0]*TAU/360,AT[i][1]*TAU/360)[2];if(z>b){b=z;k=i}}return k};
  const text=()=>{const ok=sel==='europe';$('gn').textContent=t(sel);$('gs').textContent=ok?`★ ${starsAll()}/${CITY.length*30}`:t('comingsoon');$('gg').textContent=ok?t('choosec'):t('comingsoon');$('gg').disabled=!ok;$('gg').style.visibility=ok?'':'hidden'};
  const go=(id,now)=>{sel=id;to=AT[id];spin=0;if(now||calm){[lon,lat]=to;to=null}text()};
  const step=d=>go(IDS[(IDS.indexOf(sel)+d+IDS.length)%IDS.length]);
  e.onpointerdown=v=>{e.setPointerCapture(v.pointerId);down={x:v.clientX,y:v.clientY,m:0};to=null;spin=0};
  e.onpointermove=v=>{if(!down)return;const k=100/e.clientWidth,dx=v.clientX-down.x,dy=v.clientY-down.y;down.m+=Math.abs(dx)+Math.abs(dy);down.x=v.clientX;down.y=v.clientY;lon=wrap(lon-dx*k*1.300);lat=Math.max(-55,Math.min(65,lat+dy*k*1.300));spin=-dx*k*1.300;const n=near();if(n!==sel){sel=n;text();tone(660,0,.08,.03)}};
  e.onpointerup=e.onpointercancel=v=>{if(!down)return;const tap=down.m<8;down=null;if(tap){const b=e.getBoundingClientRect(),x=(v.clientX-b.left)/b.width*2-1,y=(v.clientY-b.top)/b.height*2-1;let d=9,k;for(const i of IDS){const p=pr(AT[i][0]*TAU/360,AT[i][1]*TAU/360),q=Math.hypot(p[0]*.9-x,p[1]*.9-y);if(p[2]>0&&q<d){d=q;k=i}}if(k&&d<.5)go(k);return}
    lon=wrap(lon+Math.max(-50,Math.min(50,spin*7)));const n=near();lon=wrap(lon-Math.max(-50,Math.min(50,spin*7)));go(n)};
  const draw=dt=>{if(to){const dl=wrap(to[0]-lon),u=Math.min(1,dt*6);lon=wrap(lon+dl*u);lat+=(to[1]-lat)*u;if(Math.abs(dl)<.05&&Math.abs(to[1]-lat)<.05)to=null}
    const w=Math.round(e.clientWidth*Math.min(3,devicePixelRatio||1));if(!w)return;if(e.width!==w)e.width=e.height=w;const R=w*.45;c.setTransform(1,0,0,1,w/2,w/2);c.clearRect(-w,-w,w*2,w*2);
    const h=c.createRadialGradient(0,0,R*.9,0,0,R*1.110);h.addColorStop(0,'#8fd8ff66');h.addColorStop(1,'#8fd8ff00');c.fillStyle=h;c.beginPath();c.arc(0,0,R*1.110,0,TAU);c.fill();const o=c.createRadialGradient(-R*.35,-R*.4,R*.1,0,0,R);o.addColorStop(0,'#4fb4cc');o.addColorStop(1,'#1c6a86');c.fillStyle=o;c.beginPath();c.arc(0,0,R,0,TAU);c.fill();
    c.lineJoin='round';for(const [id,P] of L){c.beginPath();for(const q of P){let vis=false;const o=q.map(([a,b])=>{const p=pr(a,b);if(p[2]>0){vis=true;return p}const m=Math.hypot(p[0],p[1])||1;return[p[0]/m,p[1]/m]});if(!vis)continue;o.forEach((p,i)=>i?c.lineTo(p[0]*R,p[1]*R):c.moveTo(p[0]*R,p[1]*R));c.closePath()}
      c.fillStyle=id==='antar'?'#eef6f6':id==='europe'?'#ffd9a0':id===sel?'#c3d6cf':'#9db9b1';c.fill();c.strokeStyle=id===sel?'#ffd45c':'#155468';c.lineWidth=w*(id===sel?.009:.004);c.stroke()}
    const s=c.createRadialGradient(-R*.4,-R*.45,R*.3,0,0,R*1.020);s.addColorStop(0,'#fff6e61f');s.addColorStop(.6,'#0a2a3300');s.addColorStop(1,'#0a2a3399');c.fillStyle=s;c.beginPath();c.arc(0,0,R,0,TAU);c.fill();
    for(const id of IDS){const p=pr(AT[id][0]*TAU/360,AT[id][1]*TAU/360);if(p[2]<.25)continue;c.save();c.globalAlpha=Math.min(1,(p[2]-.25)*4);c.translate(p[0]*R,p[1]*R);const z=w/380*(id===sel?1.250:.95);c.scale(z,z);if(id==='europe'){c.beginPath();for(let i=0;i<10;i++){const q=i%2?6:14,a=-Math.PI/2+i*Math.PI/5;c.lineTo(Math.cos(a)*q,Math.sin(a)*q)}c.closePath();c.lineWidth=5;c.strokeStyle='#0a2a33';c.stroke();c.fillStyle='#ffd45c';c.fill()}else{dot(c,0,0,15,'#0a2a33');rr(c,-6.500,-2,13,9,2,'#fff6e6');line(c,'M-4-2V-5a4 4 0 0 1 8 0V-2','#fff6e6',2.200)}c.restore()}
    const a=(calm?.8:clock*.35)%TAU,x=Math.cos(a)*R*1.040,y=Math.sin(a)*R*.3-R*.1;if(Math.sin(a)>-.25||Math.abs(x)>R*.96){c.save();c.scale(w/380,w/380);sprite(c,XMAS?'sleigh':'plane',x*380/w,y*380/w,Math.sin(a)>0?Math.PI:0,.8,0);c.restore()}};
  $('gp').onclick=()=>step(-1);$('gx').onclick=()=>step(1);$('gg').onclick=()=>{wake();view=M.mode==='endless'?'tour':'map';build();home();$('back').focus({preventScroll:true})};
  return{draw,go,text}})();
function frame(ms){if(S.mode==='start'&&view==='globe')GL.draw(Math.min(.05,(ms-last)/1000||0));""")
# ===== símbolos para daltónicos
r("/* ---------- pintar ---------- */\n","""/* ---------- pintar ---------- */
/* símbolos: quadrado (vermelho, laranja), triângulo (amarelo), círculo (verde), losango (azul) */
const SHAPE={'#ff6a50':0,'#ff9130':0,'#ffd45c':1,'#2fe0a2':2,'#8fd8ff':3},glyph=c=>'■▲●◆'[SHAPE[c]??0];
function mark(x,y,col,z=1){const n=SHAPE[col]??0;g.save();g.translate(x,y);g.scale(z,z);dot(g,0,0,11,'#0a2a33');g.fillStyle='#fff6e6';g.beginPath();if(n===0)g.rect(-5,-5,10,10);else if(n===1){g.moveTo(0,-6.500);g.lineTo(6.500,5);g.lineTo(-6.500,5);g.closePath()}else if(n===2)g.arc(0,0,5.600,0,TAU);else{g.moveTo(0,-7);g.lineTo(6,0);g.lineTo(0,7);g.lineTo(-6,0);g.closePath()}g.fill();g.restore()}
""")
r("if(f.g)box(g,f.x+21,f.y-20,.8*f.s)}","if(f.g)box(g,f.x+21,f.y-20,.8*f.s);if(M.cb&&f.s>.7)mark(f.x-21,f.y-20,COL(f.k))}")
r("g.strokeStyle=col;g.lineWidth=want?4:2.800;g.stroke();g.globalAlpha=1});","g.strokeStyle=col;g.lineWidth=want?4:2.800;g.stroke();if(M.cb)mark(q.x+22,q.y-22,col,1.150);g.globalAlpha=1});")
r('<i style="background:${f.c}"></i>${t(f.to)}','${M.cb?glyph(f.c)+" ":""}<i style="background:${f.c}"></i>${t(f.to)}')
r('<button class="go y" id="oclose">','<button id="cb" aria-pressed="false"><span><b data-t="cbt"></b><small data-t="cbs"></small></span><i></i></button><button class="go y" id="oclose">')
r(";spk()}\nconst shutOpt",";$('cb').setAttribute('aria-pressed',!!M.cb);spk()}\nconst shutOpt")
r("document.querySelectorAll('.spk').forEach(e=>e.onclick","$('cb').onclick=()=>{M.cb=!M.cb;$('cb').setAttribute('aria-pressed',M.cb);keep();if(S.mode==='start')home()};\ndocument.querySelectorAll('.spk').forEach(e=>e.onclick")
# ===== textos
kk=re.search(r"const KEYS='([^']*)'",s); KEYS=kk[1].split(' '); NEWK='mayhem dmayhem imayhem mfog mwind ifaro need cbt cbs europe asia namer samer africa ocean comingsoon choosec worldb'.split()
s=s.replace(kk[0],kk[0][:-1]+' '+' '.join(NEWK)+"'")
REP=dict(
en=dict(lit='All delivered! Every stop lit up the city.',tut1='Every delivery lights up the city. Tap and drag to the rooftop with the same colour.',tut3='Fly over the parcel before you deliver: +2 points. Every 5 parcels restore a lost life.',tut3b='You missed the parcel. Draw the route through it.',locked='{1} more ★ in {0} to unlock',dbrighton='Sea and sunshine, with parcels drifting two at a time.',ibrighton='Catch both if you can: every 5 parcels restore a lost life.',t_g='Parcel hunter',u_g='Collect 100 parcels',u_tri='Deliver someone carrying 3 parcels',u_clean='Get 3 stars in every level of every country',speed='That’s it! Fastest to slowest: {0}. Colours help: red is slow, blue is fast.'),
pt=dict(lit='Tudo entregue! Cada entrega acendeu mais um bocado da cidade.',tut1='Cada entrega acende a cidade. Toca e arrasta até ao telhado da mesma cor.',tut3='Passa pela encomenda antes de entregar: +2 pontos. Cada 5 encomendas repõem uma vida perdida.',tut3b='Falhaste a encomenda. Desenha a rota por cima dela.',locked='Faltam {1} ★ em {0} para desbloquear',dbrighton='Mar e sol, com encomendas à deriva aos pares.',ibrighton='Apanha as duas, se conseguires: cada 5 encomendas repõem uma vida perdida.',t_g='Caça-encomendas',u_g='Apanha 100 encomendas',u_tri='Entrega alguém que leve 3 encomendas',u_clean='Consegue 3 estrelas em todos os níveis de todos os países',speed='É esse! Do mais rápido ao mais lento: {0}. A cor ajuda: vermelho é lento, azul é rápido.'),
es=dict(lit='¡Todo entregado! Cada entrega encendió un poco más la ciudad.',tut1='Cada entrega enciende la ciudad. Toca y arrastra hasta el tejado del mismo color.',tut3='Pasa por el paquete antes de entregar: +2 puntos. Cada 5 paquetes devuelven una vida perdida.',tut3b='Se te escapó el paquete. Dibuja la ruta por encima.',locked='Faltan {1} ★ en {0} para desbloquear',dbrighton='Mar y sol, con paquetes a la deriva de dos en dos.',ibrighton='Atrapa los dos si puedes: cada 5 paquetes devuelven una vida perdida.',t_g='Cazapaquetes',u_g='Atrapa 100 paquetes',u_tri='Entrega a alguien que lleve 3 paquetes',u_clean='Consigue 3 estrellas en todos los niveles de todos los países',speed='¡Ese es! Del más rápido al más lento: {0}. El color ayuda: rojo es lento, azul es rápido.'),
fr=dict(lit='Tout est livré ! Chaque livraison a éclairé la ville.',tut1='Chaque livraison éclaire la ville. Touchez et glissez jusqu’au toit de la même couleur.',tut3='Passez sur le colis avant de livrer : +2 points. 5 colis rendent une vie perdue.',tut3b='Colis manqué. Tracez la route par-dessus.',locked='Encore {1} ★ à {0} pour débloquer',dbrighton='Mer et soleil, avec des colis qui dérivent par deux.',ibrighton='Attrapez les deux si possible : 5 colis rendent une vie perdue.',t_g='Chasseur de colis',u_g='Attrapez 100 colis',u_tri='Livrez quelqu’un qui porte 3 colis',u_clean='Obtenez 3 étoiles dans tous les niveaux de tous les pays',speed='C’est ça ! Du plus rapide au plus lent : {0}. La couleur aide : rouge lent, bleu rapide.'),
ko=dict(lit='모두 배달 완료! 배달할 때마다 도시가 밝아졌어요.',tut1='배달할 때마다 도시에 불이 켜져요. 누른 채 같은 색 지붕까지 끌어 주세요.',tut3='배달 전에 소포 위를 지나가면 +2점. 소포 5개마다 잃은 생명 1개를 되찾아요.',tut3b='소포를 놓쳤어요. 소포 위로 경로를 그려 보세요.',locked='{0}에서 ★ {1}개 더 모으면 열려요',dbrighton='바다와 햇살, 소포가 두 개씩 떠다녀요.',ibrighton='둘 다 잡아 보세요. 소포 5개마다 잃은 생명 1개를 되찾아요.',t_g='소포 사냥꾼',u_g='소포 100개 모으기',u_tri='소포 3개를 든 친구 배달하기',u_clean='모든 나라의 모든 레벨에서 별 3개 받기',speed='맞아요! 빠른 순서: {0}. 빨간색은 느리고 파란색은 빨라요.'),
ja=dict(lit='すべて配達完了！届けるたびに街が明るくなった。',tut1='配達するたびに街に明かりがともる。タッチして、同じ色の屋根までドラッグしよう。',tut3='届ける前に小包の上を通ると +2点。5個で失ったライフが1つ戻る。',tut3b='小包を逃した。その上を通るように描こう。',locked='{0}であと★{1}で解放',dbrighton='海と太陽。小包がふたつずつ漂うよ。',ibrighton='できれば両方とろう。5個で失ったライフが1つ戻るよ。',t_g='小包ハンター',u_g='小包を100個集める',u_tri='小包を3個持った仲間を届ける',u_clean='すべての国の全レベルで星3つをとる',speed='正解！速い順：{0}。色がヒント：赤は遅く、青は速い。'),
zh=dict(lit='全部送达！每次送达都点亮了城市。',tut1='每次送达都会点亮城市。按住并拖到相同颜色的屋顶。',tut3='送达前先经过包裹：+2 分。每 5 个包裹恢复一条失去的命。',tut3b='错过了包裹。让路线从它上面经过。',locked='在{0}再得{1}颗★即可解锁',dbrighton='大海与阳光，包裹成双飘来。',ibrighton='尽量两个都接到：每 5 个包裹恢复一条失去的命。',t_g='包裹猎人',u_g='收集100个包裹',u_tri='送达一个带着3个包裹的伙伴',u_clean='在所有国家的所有关卡获得3颗星',speed='答对了！由快到慢：{0}。看颜色：红色慢，蓝色快。'))
ADD=dict(
en=['Mayhem','Every city’s rules, all mixed up.','Three cities in one and objects from everywhere. Colour is speed: red slow, green medium, blue fast. A new rule joins in every 7 deliveries.','Fog rolls in. Watch for the red rings.','Gusts push flyers and bend routes.','Draw each route to the matching rooftop, and don’t let them crash.','{0} more ★ in {1} to unlock {2}. Replay a level to earn them.','Symbols on colours','Helps if you are colour-blind','Europe','Asia','North America','South America','Africa','Oceania','Coming soon','Choose','World'],
pt=['Mayhem','As regras de todas as cidades, tudo misturado.','Três cidades numa só e objetos de todo o lado. A cor é a velocidade: vermelho lento, verde médio, azul rápido. A cada 7 entregas entra mais uma regra.','Chegou o nevoeiro. Atenção aos aros vermelhos.','Rajadas empurram quem voa e entortam as rotas.','Desenha cada rota até ao telhado da mesma cor e não os deixes chocar.','Faltam {0} ★ em {1} para abrir {2}. Repete um nível para as ganhares.','Símbolos nas cores','Ajuda quem é daltónico','Europa','Ásia','América do Norte','América do Sul','África','Oceânia','Em breve','Escolher','Mundo'],
es=['Mayhem','Las reglas de todas las ciudades, todo mezclado.','Tres ciudades en una y objetos de todas partes. El color es la velocidad: rojo lento, verde medio, azul rápido. Cada 7 entregas entra otra regla.','Llega la niebla. Atención a los aros rojos.','Las ráfagas empujan a quien vuela y tuercen las rutas.','Dibuja cada ruta hasta el tejado del mismo color y no los dejes chocar.','Faltan {0} ★ en {1} para abrir {2}. Repite un nivel para ganarlas.','Símbolos en los colores','Ayuda a las personas daltónicas','Europa','Asia','América del Norte','América del Sur','África','Oceanía','Próximamente','Elegir','Mundo'],
fr=['Mayhem','Les règles de toutes les villes, mélangées.','Trois villes en une et des objets de partout. La couleur, c’est la vitesse : rouge lent, vert moyen, bleu rapide. Une règle de plus toutes les 7 livraisons.','Le brouillard arrive. Attention aux cercles rouges.','Les rafales poussent les objets et tordent les routes.','Tracez chaque route jusqu’au toit de la même couleur, sans collision.','Encore {0} ★ à {1} pour ouvrir {2}. Rejouez un niveau pour les gagner.','Symboles sur les couleurs','Aide les personnes daltoniennes','Europe','Asie','Amérique du Nord','Amérique du Sud','Afrique','Océanie','Bientôt','Choisir','Monde'],
ko=['대혼란','모든 도시의 규칙이 한데 섞여요.','세 도시가 하나로, 물건은 온 세상에서. 색이 곧 속도예요: 빨강 느림, 초록 보통, 파랑 빠름. 7번 배달할 때마다 규칙이 하나씩 늘어요.','안개가 와요. 빨간 고리를 조심하세요.','돌풍이 밀어내고 길을 휘게 해요.','같은 색 지붕까지 길을 그리고, 부딪치지 않게 하세요.','{2} 열기: {1}에서 ★ {0}개 더. 레벨을 다시 해서 모으세요.','색에 기호 표시','색각 이상이 있을 때 도움이 돼요','유럽','아시아','북아메리카','남아메리카','아프리카','오세아니아','곧 공개','선택','세계'],
ja=['大混乱','すべての都市のルールがまぜこぜ。','3つの都市がひとつに、いろんな仲間が登場。色は速さ：赤は遅い、緑はふつう、青は速い。7回配達するたびにルールが増える。','霧が出た。赤い輪に注意。','突風が仲間を押し、ルートを曲げる。','同じ色の屋根までルートを描こう。ぶつからないように。','{2}の解放まで{1}であと★{0}。レベルをやり直して集めよう。','色に記号をつける','色の見分けが難しい人に','ヨーロッパ','アジア','北アメリカ','南アメリカ','アフリカ','オセアニア','近日公開','選ぶ','世界'],
zh=['大混乱','所有城市的规则全部混在一起。','三座城市合为一体，物品来自各地。颜色代表速度：红慢、绿中、蓝快。每7次送达就多一条规则。','起雾了。留意红色圆圈。','阵风会推动飞行物并弯曲路线。','把每条路线画到相同颜色的屋顶，别让它们相撞。','在{1}再得{0}颗★即可开启{2}。重玩关卡来获得。','为颜色加上符号','方便色觉障碍者','欧洲','亚洲','北美洲','南美洲','非洲','大洋洲','敬请期待','选择','世界'])
import subprocess,json
open('_v.js','w').write("const s=require('fs').readFileSync('v27base.html','utf8');const i=s.indexOf('const LANG='),j=s.indexOf('</script>',i);const f=new Function(s.slice(i,j)+';return{TXT}')();console.log(JSON.stringify(f.TXT))")
TXT=json.loads(subprocess.check_output(['node','_v.js']))
for l in REP:
    assert len(ADD[l])==len(NEWK)
    a=TXT[l]; assert len(a)==len(KEYS),(l,len(a),len(KEYS))
    for k,v in REP[l].items(): a[KEYS.index(k)]=v
    a=a+ADD[l]; assert not any("'" in x for x in a)
    m=re.search(r"^%s:\[.*?\](?=,?$|\};?$)"%l,s,re.M); assert m,l
    s=s.replace(m[0],l+":["+",".join("'%s'"%x for x in a)+"]")
r("$('where').textContent=t(C().id)+' · '+(S.lvl","$('where').textContent=(t(C().id)+' · '+(S.lvl")
rest="open('index.html','w').write(s)"+open('v13.py').read().split("open('index.html','w').write(s)",1)[1]
exec(rest)
t7=open('v7.py').read(); exec(t7[t7.index("ks=re.search"):])

q=open('test.html').read(); a='self.BG=(l,f)=>{for(const c of CITY)M.seen[c.id]=1;'; assert q.count(a)==1; open('test.html','w').write(q.replace(a,a+'M.seen.mayhem=1;if(l===-1){mayhem();return}'))
