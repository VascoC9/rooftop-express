# caminho entre cidades no mapa e desafio do dia (com ranking próprio). Corre depois da v41
import json,math
from v35 import FILES
LL=[(-7.93,37.02),(-8.61,41.15),(-9.14,38.72),(-.14,50.82),(-2.24,53.48),(-.13,51.51),(7.26,43.70),(4.84,45.76),(2.35,48.86),(-5.98,37.39),(-3.70,40.42),(2.17,41.39),(11.25,43.77),(12.50,41.90),(12.32,45.44)]
m=lambda f:math.degrees(math.log(math.tan(math.pi/4+math.radians(f)/2)))
# escala do mapa, tirada dos limites dos países desenhados
KX,CX=12.22,161.0;KY=-12.22;CY=364+12.22*m(42.15)
XY=[[round(KX*a+CX,1),round(KY*m(b)+CY,1)] for a,b in LL]
D=dict(
en=['Daily challenge','Today','Three rules mixed together, the same for everyone. How far can you get?','Today’s best','New every day','Changes in {0} h','Nobody has played today’s challenge yet. Be the first!'],
pt=['Desafio do dia','Hoje','Três regras misturadas, iguais para toda a gente. Até onde consegues ir?','Recorde de hoje','Novo todos os dias','Muda daqui a {0} h','Ainda ninguém jogou o desafio de hoje. Sê o primeiro!'],
es=['Desafío del día','Hoy','Tres reglas mezcladas, iguales para todos. ¿Hasta dónde llegas?','Récord de hoy','Nuevo cada día','Cambia en {0} h','Nadie ha jugado aún el desafío de hoy. ¡Sé el primero!'],
fr=['Défi du jour','Du jour','Trois règles mélangées, les mêmes pour tous. Jusqu’où iras-tu ?','Record du jour','Nouveau chaque jour','Change dans {0} h','Personne n’a encore joué le défi du jour. À toi l’honneur !'],
ko=['오늘의 도전','오늘','세 가지 규칙이 섞여 있고 모두에게 똑같아요. 어디까지 갈 수 있나요?','오늘의 기록','매일 새로운 도전','{0}시간 후 변경','아직 아무도 오늘의 도전을 하지 않았어요. 첫 번째가 되어 보세요!'],
ja=['今日のチャレンジ','今日','3つのルールが混ざった、全員同じチャレンジ。どこまで行ける？','今日の記録','毎日新しくなる','あと{0}時間で更新','今日のチャレンジはまだ誰も遊んでいません。一番乗りしよう！'],
zh=['每日挑战','今日','三条规则混在一起，所有人都一样。你能走多远？','今日纪录','每天更新','{0}小时后更换','今天的挑战还没有人玩过。来当第一个吧！'])
def fix(s):
    def r(a,b,n=1):
        nonlocal s
        assert s.count(a)==n,(s.count(a),a[:90]); s=s.replace(a,b)
    # ---------- caminho no mapa
    r("+LAND.map((q,i)=>{const [x,y]=PIN[i],","+route()+LAND.map((q,i)=>{const [x,y]=PIN[i],")
    r('PIN=[[56,404],[150,176],[196,292],[152,404],[304,350]]','PIN=[[53,322],[228,158],[292,232],[238,428],[304,304]]') # nomes ao lado, para se verem as cidades
    r("let view='home',OPT=[]","""/* caminho das entregas: liga as cidades pela ordem da viagem; cheio até onde já se chegou */
const SPOT="""+json.dumps(XY)+""";
function route(){const w=CITY.map((_,i)=>won(i)),now_=cityOf(upNext()),n=w.filter(Boolean).length,fresh_=!calm&&M.rn!==undefined&&n>M.rn;if(M.rn!==n){M.rn=n;keep()}
  const leg=i=>{const [a,b]=SPOT[i],[c,d]=SPOT[i+1],L=Math.hypot(c-a,d-b),k=Math.min(26,L*.2)*(c>=a?1:-1);return`M${a} ${b}Q${(a+c)/2+(d-b)/L*k} ${(b+d)/2-(c-a)/L*k} ${c} ${d}`};
  return'<g class="rt">'+CITY.slice(1).map((_,i)=>`<path class="${w[i]?'on':''}${fresh_&&w[i]&&!w[i+1]?' go_':''}" d="${leg(i)}" pathLength="${w[i]?1:''}"/>`.replace(' pathLength=""','')).join('')+CITY.map((q,i)=>{const [x,y]=SPOT[i];return`<circle class="${w[i]?'on':''}${i===now_&&!w[i]?' me':''}" cx="${x}" cy="${y}" r="${i===now_&&!w[i]?6:4.200}"/>`}).join('')+'</g>'}
let view='home',OPT=[]""")
    r("#map .bg{","#map .rt{pointer-events:none}#map .rt path{fill:none;stroke:#fff6e6;stroke-opacity:.62;stroke-width:2;stroke-linecap:round;stroke-dasharray:.1 5}#map .rt path.on{stroke:#ffd45c;stroke-opacity:1;stroke-width:3.200;stroke-dasharray:1}#map .rt path.go_{animation:rtg 1.400s .35s ease-out both}@keyframes rtg{from{stroke-dashoffset:1}to{stroke-dashoffset:0}}#map .rt circle{fill:#0a2a33;stroke:#fff6e6;stroke-width:1.800}#map .rt circle.on{fill:#ffd45c;stroke:#0a2a33}#map .rt circle.me{fill:#ff6a50;stroke:#fff6e6;stroke-width:2.400}#map .bg{")
    # ---------- desafio do dia: o plano sai da data (UTC), por isso é igual em todo o lado
    r("function sign(){const e=$('ban')","const DT="+json.dumps(D,ensure_ascii=False)+""",dt=(i,n)=>DT[M.lang][i].replace('{0}',n),today=()=>new Date().toISOString().slice(0,10),hrs=()=>24-new Date().getUTCHours(),dayBest=()=>M.day?.d===today()?M.day.p:0,dayOpen=()=>TEST||won(0);
const RULE=k=>`<span><b>${t(MIX[k])}</b>${t(k==='fog'?'mfog':k==='wind'?'mwind':'d'+MIX[k])}</span>`;
function plan(d){const n=Math.round(Date.parse(d)/864e5),q=rng((n*48271)%2147483646+1);for(let i=0;i<5;i++)q();const pan=PAN.map(a=>pick(q,a));while(pan[0]===pan[1]||pan[2]===pan[0])pan[0]=pick(q,PAN[0]);
  const mx=[];while(mx.length<3){const k=pick(q,Object.keys(MIX));if(!mx.includes(k)&&!NOT.some(b=>b.includes(k)&&b.some(x=>x!==k&&mx.includes(x))))mx.push(k)}return{pan,mx,q}}
function daily(){S=fresh();const d=today(),P=plan(d);S.may=true;S.day=d;S.mode='play';S.pan=P.pan;S.rnd=P.q;S.mx=P.mx;if(S.mx.includes('gifts')){S.gw2=6;S.gt=8;S.gu=[]}view='day';fx=[];build();hud();show('play');
  const e=$('ban');e.innerHTML=`<b>${dt(0)}</b><span>${S.mx.map(k=>t(MIX[k])).join(' + ')}</span>`;e.hidden=false;clearTimeout(signT);signT=setTimeout(()=>e.hidden=true,3600)}
/* guarda a pontuação para enviar */
function stash(){const m=S.day?'day':S.may?'may':'tour',o=M.out?.[m];if(!(o&&o.p>=S.score&&!o.o&&o.d===S.day))(M.out??={})[m]={p:S.score,s:Math.ceil(S.T),d:S.day};keep()}
function sign(){const e=$('ban')""")
    i=s.index("function spawn(){");j=s.index("\n}",i) if "\n}" in s[i:i+6000] else i+3000
    k=s.index("S.fl.push({id:S.id++",i);k=s.index("\n",k)
    s=s[:i]+s[i:k].replace("Math.random()","rand()").replace("pick(Math.random,","pick(rand,")+s[k:]
    r("function spawn(){","const rand=()=>(S.rnd||Math.random)();\nfunction spawn(){")
    r("if(S.may){beatUp();if(Math.floor","if(S.day){beatUp();return}if(S.may){beatUp();if(Math.floor")
    r("{const k=S.may?'may':'tour';if(!S.lvl&&S.score>(M.rec[k]||0))","if(S.day){if(M.day?.d!==S.day)M.day={d:S.day,p:0};if(S.score>M.day.p){M.day.p=S.score;isNew=true}}else{const k=S.may?'may':'tour';if(!S.lvl&&S.score>(M.rec[k]||0))")
    r("M.rec[S.may?'may':'tour']||0)):'')","S.day?M.day?.p||0:M.rec[S.may?'may':'tour']||0)):'')")
    r("$('where').textContent=(t(C().id)+","$('where').textContent=((S.day?dt(0):t(C().id))+")
    r("S.mx.map(k=>`<span><b>${t(MIX[k])}</b>${t(k==='fog'?'mfog':k==='wind'?'mwind':'d'+MIX[k])}</span>`)","S.mx.map(RULE)")
    r("if(S.may)mayhem();else begin(S.lvl,S.free)","if(S.day)daily();else if(S.may)mayhem();else begin(S.lvl,S.free)")
    r("return S.may?mayhem():","return S.day?daily():S.may?mayhem():")
    # página
    s=s.replace('data-v="map city tour set may globe"','data-v="map city tour set may day globe"').replace('class="gear" data-v="map city tour may globe"','class="gear" data-v="map city tour may day globe"')
    r('data-v="map city tour me tro set may globe top fri"','data-v="map city tour me tro set may day globe top fri"')
    r('id="tour" data-v="tour may"','id="tour" data-v="tour may day"');r('id="modes" data-v="city tour may"','id="modes" data-v="city tour may day"');r('id="recs" data-v="tour may"','id="recs" data-v="tour may day"')
    r("view==='may'?t('mayhem'):","view==='may'?t('mayhem'):view==='day'?dt(0):")
    r("  if(view==='may'){$('td')","  if(view==='day'){const z=dayBest();$('td').textContent=dt(2);$('tl').innerHTML=`<div class=\"dr\">${plan(today()).mx.map(RULE).join('')}</div>`;label();$('rt').textContent=dt(3);$('rl').innerHTML=`<div><dt>${t(z===1?'pt':'pts')}</dt><dd>${z||'–'}</dd></div><div><dt>${dt(5,hrs())}</dt><dd><button id=\"dtop\">${t('board')}</button></dd></div>`;$('dtop').onclick=()=>{wake();BOARD.pick('day');view='top';home();$('start').scrollTop=0};return}\n  if(view==='may'){$('td')")
    s=s.replace("M.mode!=='mayhem'","M.mode!=='mayhem'&&M.mode!=='daily'").replace("M.mode==='mayhem')&&!lock","M.mode==='mayhem'||M.mode==='daily')&&!lock")
    r("if(M.mode==='mayhem')mayhem();","if(M.mode==='daily')daily();else if(M.mode==='mayhem')mayhem();")
    r("if(M.mode==='mayhem'){view='may';","if(M.mode==='mayhem'||M.mode==='daily'){view=M.mode==='daily'?'day':'may';")
    r("${title(nextUp())}</small></button>`+","${title(nextUp())}</small></button>`+(dayOpen()?`<button class=\"go\" id=\"dly\" data-m=\"daily\"><i class=\"cal\">${+today().slice(8)}</i><span>${dt(0)}<small>${dayBest()?dt(3)+': '+dayBest():dt(4)}</small></span></button>`:'')+")
    # ranking
    r("[['tour','endless'],['may','mayhem']].map(([k,l])=>`<button data-k=\"${k}\" aria-pressed=\"${k===kind}\">${t(l)}</button>`)","[['day',dt(1)],['tour',t('endless')],['may',t('mayhem')]].map(([k,l])=>`<button data-k=\"${k}\" aria-pressed=\"${k===kind}\">${l}</button>`)")
    r('<div class="seg two" id="bk">','<div class="seg" id="bk">')
    r("    $('bt').innerHTML=[['week'","    $('bt').hidden=kind==='day';$('bt').innerHTML=[['week'")
    r("d=await rpc('board',{m:kind,scope:who,week:per==='week'})||","d=await(kind==='day'?rpc('day_board',{d:today(),scope:who}):rpc('board',{m:kind,scope:who,week:per==='week'}))||")
    r("const mode=t(kind==='tour'?'endless':'mayhem'),","const mode=kind==='day'?dt(0):t(kind==='tour'?'endless':'mayhem'),")
    r(":per==='week'?t('noweek',mode):t('noscore',mode);",":per==='week'?t('noweek',mode):t('noscore',mode);if(kind==='day'&&d&&!d.err)$('bh').textContent=dt(5,hrs());")
    r("$('bh').textContent=NET&&!u.nick?'':t('nobody')","$('bh').textContent=NET&&!u.nick?'':kind==='day'?dt(6):t('nobody')")
    r("M.wk?.d===monday()&&M.wk[kind]:M.rec[kind];","M.wk?.d===monday()&&M.wk[kind]:M.rec[kind];if(kind==='day')z=dayBest();".replace(";if",",z_=0;if") if False else "M.wk?.d===monday()&&M.wk[kind]:kind==='day'?dayBest():M.rec[kind];")
    r("const m=S.may?'may':'tour',w=monday();if(M.wk?.d!==w)M.wk={d:w};M.wk[m]=Math.max(M.wk[m]||0,S.score);","const m=S.may?'may':'tour',w=monday();if(!S.day){if(M.wk?.d!==w)M.wk={d:w};M.wk[m]=Math.max(M.wk[m]||0,S.score)}")
    r("if(NET&&!(M.out?.[m]?.p>=S.score&&!M.out[m].o))(M.out??={})[m]={p:S.score,s:Math.ceil(S.T)};keep();","if(NET)stash();else keep();")
    r("if(M.out[m]===q){delete M.out[m];keep()}}}}","if(M.out[m]===q){delete M.out[m];keep()}}}const q=M.out?.day;if(q){if(q.d>=new Date(Date.now()-36e5).toISOString().slice(0,10))await rpc('day_submit',{d:q.d,pts:q.p,secs:q.s});if(M.out.day===q){delete M.out.day;keep()}}}")
    r("return{live,px,","return{pick:k=>{kind=k},live,px,")
    # site: se o alojamento puser um selo por cima do menu, o menu sobe para não ficar tapado
    r("function navbar(){","const OWN=new Set(document.body.children);if(!self.Capacitor)for(const q of[1500,4000,9000])setTimeout(()=>{if(S.mode!=='start')return;let e=document.elementFromPoint(innerWidth-80,innerHeight-36);if(!e||e===document.body||e===document.documentElement)return;while(e.parentElement&&e.parentElement!==document.body)e=e.parentElement;if(!OWN.has(e))document.body.classList.add('nl')},q);\nfunction navbar(){")
    r("</style>\n<section id=\"start\"","""#tabs #dly{grid-column:1/-1;display:flex;align-items:center;gap:13px;text-align:left;background:#fff6e6;color:#0a2a33;box-shadow:0 5px 0 #c9b48f;min-height:66px;padding:6px 16px;border-radius:24px;font-size:20px;line-height:1.1}#dly small{display:block;font:700 14px/1.2 var(--body);opacity:.8;margin-top:3px}#dly .cal{flex:none;width:42px;height:45px;border-radius:9px;background:#fff;border:2px solid #0a2a33;border-top:13px solid #ff6a50;box-sizing:border-box;display:grid;place-items:center;font:400 20px/1 var(--big);font-style:normal}
#tl .dr{display:grid;gap:11px;margin-top:4px}#tl .dr span{font-size:15px;line-height:1.35}#tl .dr b{display:block;color:var(--sun);font-size:16px}#dtop{background:none;color:inherit;font:700 16px/1.2 var(--body);text-decoration:underline;text-underline-offset:4px;padding:4px 8px;border:0}#bt[hidden]{display:none}body.nl #start>#nav{padding-bottom:62px}body.nl #start.nv{padding-bottom:152px}#top #bk button{white-space:normal!important;line-height:1.12;font-size:14px;overflow:visible;text-wrap:balance}
</style>\n<section id="start\"""")
    return s
if __name__=='__main__':
    for f in FILES:
        s=open(f).read()
        try: open(f,'w').write(fix(s))
        except (AssertionError,ValueError) as e: print(f,repr(e)[:300])
