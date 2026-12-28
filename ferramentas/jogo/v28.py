import re,json,subprocess
s=open('v28base.html').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:110]); s=s.replace(a,b)
# ===== corvos e teleférico justos
r("const S_=","const S_=") if False else None
r("  if(on('ravens')){S.rt-=dt;if(S.rt<=0){","  if(on('ravens')){S.rt-=dt;if(S.rt<=0&&S.fl.some(f=>!fair(f)))S.rt=.25;if(S.rt<=0){ // só avançam quando não há ninguém a entrar\n    ")
r("for(const f of S.fl)if(!f.hit&&f.s>.75&&Math.hypot(f.x-b.x","for(const f of S.fl)if(!f.hit&&fair(f)&&f.s>.75&&Math.hypot(f.x-b.x")
r("if(f.hit||!f.in||f.s<=.75)continue;const d=Math.hypot(f.x-b.x","if(f.hit||!fair(f)||f.s<=.75)continue;const d=Math.hypot(f.x-b.x")
r("function spawn(){","/* quem acabou de entrar ainda não pode ser apanhado por corvos nem pelo teleférico: é preciso tempo para o desviar */\nconst fair=f=>(f.seen||0)>1.600,flock=()=>on('ravens')&&(S.rt<1.500||S.rv.some(b=>b.d>0?b.x<70:b.x>W-70));\nfunction spawn(){")
r("if(!L&&S.wait<=0&&S.fl.length<R.cap){","for(const f of S.fl)if(f.in||(f.x>16&&f.x<W-16))f.seen=(f.seen||0)+dt;if(!L&&S.wait<=0&&S.fl.length<R.cap&&!flock()){")
# ===== entradas limpas: ninguém aparece em cima de quem já lá está
i=s.index("  const N=C().fly.length,k=S.id<N?"); j=s.index("const d=S.may?(k===1",i)
s=s[:i]+"""  const N=C().fly.length,k=S.id<N?S.id%N:Math.random()*N|0,E=C().k?44:24,V=C().fly[k].v*rule().m,ahead=(f,T)=>{let go=C().fly[f.k].v*rule().m*T*(f.land?1.250:1),x=f.x,y=f.y;for(const q of f.p){const d=Math.hypot(q.x-x,q.y-y);if(d>=go)return[x+(q.x-x)*go/d,y+(q.y-y)*go/d];go-=d;x=q.x;y=q.y}return f.land?[x,y]:[x+Math.cos(f.a)*go,y+Math.sin(f.a)*go]};
  let L,y,a,n=0,ok=false; // procura uma entrada em que, nos próximos 2 segundos, não haja ninguém no caminho
  while(!ok&&n++<40){L=Math.random()<.5;y=112+Math.random()*(H*.5-112);a=(Math.random()-.5)*.7;ok=true;for(let T=0;ok&&T<=2.600;T+=.4){const x=(L?-E:W+E)+(L?1:-1)*Math.cos(a)*V*T,z=y+Math.sin(a)*V*T*(L?1:1);for(const f of S.fl){const q=ahead(f,T);if(Math.hypot(q[0]-x,q[1]-z)<62){ok=false;break}}}}
  if(!ok&&S.fl.length>2)return false;"""+s[j:]
r("spawn();S.wait=S.id<2?1.500:R.wait","S.wait=spawn()===false?.35:S.id<2?1.500:R.wait")
r("if(a.hit||b.hit||a.s<.75||b.s<.75)continue;","if(a.hit||b.hit||a.s<.75||b.s<.75||(!L&&((a.seen||0)<.6||(b.seen||0)<.6)))continue;")
# ===== dificuldade sobe de país para país
r("const HARD={lisboa:.15,london:.03,paris:.34,barcelona:.4,venice:.06};","const HARD=@@H@@; // os finais vão ficando mais duros de país para país")
s=s.replace("@@H@@",open('hard.txt').read().strip())
r("  if(S.lvl&&K===2){const h=1+HARD[c.id]*o.u;o.m*=h;o.wait/=h;if(o.u>.5&&HARD[c.id]>.1)o.cap++} // iguala os finais das difíceis","  if(S.lvl&&K){const h=(K===2?HARD[c.id]:[.07,.03,.08,-.12,.2][land(S.city)])*o.u;o.m*=1+h*.65;o.wait/=1+h*1.350;o.cap+=Math.round(h*3)} // mais gente no céu, mais do que mais velocidade")
r("{goal:10,m:1.200+j*.055,wait:2.250-j*.11,","{goal:10,m:1.240+j*.06,wait:2.050-j*.11,"); r("{goal:12,m:1.300+j*.06,wait:1.950-j*.09,","{goal:12,m:1.400+j*.07,wait:1.700-j*.09,"); r("m:1.550+q*.015,wait:Math.max(.35,1.600*.98**q)","m:1.700+q*.017,wait:Math.max(.35,1.350*.98**q)")
# ===== pausa do Mayhem: regras ativas
r("$('mp').textContent=S.may?S.mx.map(k=>t(MIX[k])).join(' + '):","$('mp').classList.toggle('rules',S.may);if(S.may){$('demo').hidden=$('mp2').hidden=true;$('mp').innerHTML=S.mx.map(k=>`<span><b>${t(MIX[k])}</b>${t(k==='fog'?'mfog':k==='wind'?'mwind':'d'+MIX[k])}</span>`).join('')}else $('mp').textContent=")
r("function show(m){S.mode=m;","function show(m){S.mode=m;$('mp').classList.remove('rules');")
# ===== cinco continentes
r("['asia','namer','samer','africa','ocean'].map(","['asia','africa','america','ocean'].map(")
r("ocean:[136,-24],namer:[-100,44],samer:[-61,-16],africa:[19,4]}","ocean:[136,-24],america:[-84,14],africa:[19,4]},grp=id=>id==='namer'||id==='samer'?'america':id")
r(":id===sel?'#c3d6cf'",":grp(id)===sel?'#c3d6cf'"); r("c.strokeStyle=id===sel?'#ffd45c':'#155468';c.lineWidth=w*(id===sel?","c.strokeStyle=grp(id)===sel?'#ffd45c':'#155468';c.lineWidth=w*(grp(id)===sel?")
# ===== troféus novos, datas e vitrine
r("  {id:'clean',m:2,n:CITY.length*10,","  ...LAND.map((_,j)=>({id:'p'+j,land:j,m:2,n:30,v:()=>[0,1,2].reduce((a,q)=>a+either(j*3+q),0)})),{id:'visit',m:2,n:CITY.length,v:()=>CITY.filter((_,i)=>either(i)>=10).length},{id:'clean',m:2,n:CITY.length*10,")
r("const stars3=i=>","const either=i=>{let n=0;for(let l=CITY[i].from;l<=CITY[i].to;l++)if(M.done?.[l]||M.free?.[l])n++;return n}; // níveis passados, na Viagem ou em Níveis\nconst stars3=i=>")
r("tname=q=>q.c===undefined?","tname=q=>q.land!==undefined?t('tl'+q.land):q.c===undefined?"); r("tdesc=q=>q.c===undefined?","tdesc=q=>q.land!==undefined?t('ucount',t(LAND[q.land])):q.c===undefined?")
r("M.tro[q.id]=1;a.push(q)","M.tro[q.id]=Date.now();a.push(q)")
r("return`<li class=\"${ok?'ok':''}\">${trophy(MET[q.m])}<div>","return`<li class=\"${ok?'ok':''}\"${ok||TEST?` data-id=\"${q.id}\" role=\"button\" tabindex=\"0\"`:''}>${q.land!==undefined&&thumb(q.land)?`<img src=\"${thumb(q.land)}\" alt=\"\">`:trophy(MET[q.m])}<div>")
r("[P,...TRO.filter(q=>q.c===undefined&&q!==P),","[P,...TRO.filter(q=>q.land!==undefined),...TRO.filter(q=>q.c===undefined&&q.land===undefined&&q!==P),")
r("function shelf(){",open('v3.js').read()+"\nfunction shelf(){")
r('<section id="opt" class="ov"','<section id="case" class="ov" hidden role="dialog" aria-modal="true" aria-labelledby="kn"><button id="kx" aria-label="×">×</button><canvas id="v3"></canvas><h2 id="kn"></h2><p id="kd"></p><p id="kw"></p><p id="kh"></p></section>\n<section id="opt" class="ov"')
r("#tour{background:var(--deep)","#case{z-index:5;justify-content:center;background:radial-gradient(circle at 50% 38%,#24627a,#0a2a33 68%)}#v3{display:block;width:min(100%,calc(100dvh - 290px),460px);min-width:220px;aspect-ratio:1;touch-action:none;cursor:grab}#case h2{font-size:32px;margin-top:4px}#case p{margin:8px 0 0;max-width:340px}#kw{font-weight:700;color:var(--sun)}#kh{font-size:14px;color:#b9cdd0}#kx{position:absolute;right:16px;top:12px;width:44px;height:44px;border-radius:50%;background:var(--deep);font-size:28px;line-height:1;padding:0 0 3px}#tro li[data-id]{cursor:pointer}#tro li>img{width:46px;height:46px;flex:none;margin:-4px -6px}#tro li:not(.ok)>img{filter:brightness(0) invert(.42)}\n#msg .rules{text-align:left;max-height:52dvh;overflow:auto;width:100%;max-width:340px}#msg .rules span{display:block;padding:6px 0;border-top:1px solid #ffffff1f;font-size:15px;line-height:1.3}#msg .rules b{display:block;color:var(--sun)}\n#tour{background:var(--deep)")
r("if(!$('opt').hidden){if(e.key==='Escape')shutOpt();return}","if(!$('case').hidden){if(e.key==='Escape')$('kx').click();return}if(e.key==='Enter'&&e.target.dataset?.id){e.target.click();return}if(!$('opt').hidden){if(e.key==='Escape')shutOpt();return}")
r("45 troféus","51 troféus")
# ===== textos
kk=re.search(r"const KEYS='([^']*)'",s); KEYS=kk[1].split(' '); NEWK='america t_america t_visit u_visit tl0 tl1 tl2 tl3 tl4 ucount wonon wonold spinit'.split(); s=s.replace(kk[0],kk[0][:-1]+' '+' '.join(NEWK)+"'")
REP=dict(en=('Olympian','Go around all five continents'),pt=('Olímpico','Dá a volta aos cinco continentes'),es=('Olímpico','Da la vuelta a los cinco continentes'),fr=('Olympien','Faites le tour des cinq continents'),ko=('올림피언','다섯 대륙을 모두 일주하기'),ja=('オリンピアン','5つの大陸をすべて一周する'),zh=('奥林匹亚','环游全部五大洲'))
ADD=dict(en=['Americas','Around the Americas','Traveller','Finish all 10 levels in every city','Barcelos Rooster','Red Telephone Box','Eiffel Tower','Spanish Bull','Tower of Pisa','Finish all 30 levels in {0}','Won on {0}','Won before dates were kept','Drag to turn, pinch to zoom'],
pt=['América','Volta à América','Viajante','Acaba os 10 níveis de todas as cidades','Galo de Barcelos','Cabine telefónica','Torre Eiffel','Touro espanhol','Torre de Pisa','Acaba os 30 níveis: {0}','Ganho a {0}','Ganho antes de o jogo guardar as datas','Arrasta para rodar, afasta dois dedos para aproximar'],
es=['América','Vuelta a América','Viajero','Completa los 10 niveles de todas las ciudades','Gallo de Barcelos','Cabina telefónica','Torre Eiffel','Toro español','Torre de Pisa','Completa los 30 niveles: {0}','Conseguido el {0}','Conseguido antes de guardar las fechas','Arrastra para girar, separa dos dedos para acercar'],
fr=['Amérique','Tour d’Amérique','Voyageur','Terminez les 10 niveaux de toutes les villes','Coq de Barcelos','Cabine téléphonique','Tour Eiffel','Taureau espagnol','Tour de Pise','Terminez les 30 niveaux : {0}','Gagné le {0}','Gagné avant l’enregistrement des dates','Glissez pour tourner, écartez deux doigts pour zoomer'],
ko=['아메리카','아메리카 일주','여행자','모든 도시의 레벨 10개를 모두 깨기','바르셀루스 수탉','빨간 전화 부스','에펠탑','스페인 황소','피사의 사탑','레벨 30개 모두 깨기: {0}','획득: {0}','날짜를 저장하기 전에 획득','드래그해서 돌리고 두 손가락으로 확대'],
ja=['アメリカ','アメリカ一周','旅人','すべての都市の10レベルをクリア','バルセロスの雄鶏','赤い電話ボックス','エッフェル塔','スペインの雄牛','ピサの斜塔','30レベルをすべてクリア：{0}','獲得日 {0}','日付の記録前に獲得','ドラッグで回転、ピンチで拡大'],
zh=['美洲','环游美洲','旅行者','完成所有城市的10个关卡','巴塞罗斯公鸡','红色电话亭','埃菲尔铁塔','西班牙公牛','比萨斜塔','完成全部30个关卡：{0}','获得于 {0}','在开始记录日期之前获得','拖动旋转，双指缩放'])
open('_v.js','w').write("const s=require('fs').readFileSync('v28base.html','utf8');const i=s.indexOf('const LANG='),j=s.indexOf('</script>',i);const f=new Function(s.slice(i,j)+';return{TXT}')();console.log(JSON.stringify(f.TXT))")
TXT=json.loads(subprocess.check_output(['node','_v.js']))
for l in ADD:
    a=TXT[l]; a[KEYS.index('t_world')],a[KEYS.index('u_world')]=REP[l]; a=a+ADD[l]; assert len(ADD[l])==len(NEWK) and not any("'" in x for x in a)
    m=re.search(r"^%s:\[.*?\](?=,?$|\};?$)"%l,s,re.M); s=s.replace(m[0],l+":["+",".join("'%s'"%x for x in a)+"]")
rest="open('index.html','w').write(s)"+open('v13.py').read().split("open('index.html','w').write(s)",1)[1]
exec(rest)
t7=open('v7.py').read(); exec(t7[t7.index("ks=re.search"):])
q=open('test.html').read(); a='self.BG=(l,f)=>{for(const c of CITY)M.seen[c.id]=1;'; assert q.count(a)==1; open('test.html','w').write(q.replace(a,a+'M.seen.mayhem=1;if(l===-1){mayhem();return}'))
