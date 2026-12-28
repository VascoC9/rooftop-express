import re,json,subprocess
s=open('v30base.html').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]); s=s.replace(a,b)
s,n=re.subn(r"const HARD=\{[^}]*\}","const HARD="+open('hard.txt').read().strip(),s); assert n==1
# ===== troféus das entregas: metade e total das metas dos 150 níveis
r("['d',1,1000],","['d',0,1000],['dh',1,1820],['dt',2,3640],"); r("({id,m,n,v:()=>ST(id)})","({id,m,n,v:()=>ST(id[0]==='d'?'d':id)})"); r("51 troféus","53 troféus")
# ===== o que se conta
r("if(!S.tut){stat('d');","if(!S.tut){stat('d');stat('sr');if(ST('sr')>ST('bs'))M.st.bs=M.st.sr;")
r("function crash(a,b){a.hit=b.hit=true;","function crash(a,b){a.hit=b.hit=true;if(!S.tut){stat('x');M.st.sr=0}")
r("if(S.mode==='play')step(dt);else if","if(S.mode==='play'){stat('t',dt);step(dt)}else if")
r("if(!M.op){","if(M.sd===undefined){M.sd=M.st?.d?Date.now():0;keep()} // quem já jogava só tem tempo e choques a partir daqui\nif(!M.op){")
# ===== perfil
i=s.index('<button id="cup"'); j=s.index('</button>',i)+9; s=s[:i]+'<button id="cup" data-v="home"><svg viewBox="0 0 24 24"><circle cx="12" cy="8" r="4.300"/><path d="M4 20.500c.6-4.300 3.700-6.300 8-6.300s7.400 2 8 6.300"/></svg></button>'+s[j:]
r('<button class="gear">','<button class="gear" data-v="map city tour may globe">')
r('data-v="map city tour tro may globe"','data-v="map city tour me tro set may globe"',2)
r('<section id="tro" data-v="tro"></section>','<div class="seg" id="mtab" data-v="me tro set"></div><section id="me" data-v="me"></section><section id="tro" data-v="tro"></section><section id="set" data-v="set"></section>')
r("#cup:not([hidden])+.gear{margin-left:8px}","""#mtab{margin-top:12px}#mtab button{font-size:15px;font-weight:700}#me{background:var(--deep);border-radius:20px;padding:14px 16px 6px;margin-top:14px;text-align:left}#me .big{display:flex;margin:0}#me .big div{flex:1;text-align:center;padding:0 4px;min-width:0}#me .big div+div{border-left:1px solid #ffffff2e}#me .big dt{font-size:14px;line-height:1.3;color:#b9cdd0}#me .big dd{margin:0;font:400 24px/1.25 var(--big);color:var(--sun);white-space:nowrap}#me h3{margin:18px 0 2px;font:700 16px/1.3 var(--body);color:var(--sun)}#me .row{margin:0}#me .row div{display:flex;justify-content:space-between;gap:14px;padding:9px 0;border-top:1px solid #ffffff1f}#me .row dt{color:var(--ink)}#me .row dd{margin:0;font-weight:700;white-space:nowrap}#me p{font-size:14px;color:#b9cdd0;margin:8px 0 10px}#set #box{max-width:none;border:0;margin-top:14px;border-radius:20px;box-sizing:border-box}#set #oclose{display:none}""")
r("function shelf(){","""const hours=s=>{const m=Math.floor(s/60);return m<60?m+' min':Math.floor(m/60)+' h '+m%60+' min'},when=d=>new Date(d).toLocaleDateString(M.lang==='pt'?'pt-PT':M.lang,{day:'numeric',month:'long',year:'numeric'});
function stats(){const nf=n=>n.toLocaleString(M.lang==='pt'?'pt-PT':M.lang),row=a=>a.map(([k,v])=>`<div><dt>${k}</dt><dd>${v}</dd></div>`).join(''),lv=CITY.reduce((a,_,i)=>a+either(i),0);
  $('me').innerHTML=`<dl class="big">${row([[t('stime'),hours(M.st?.t||0)],[t('sdel'),nf(ST('d'))],[t('scol'),nf(ST('x'))]])}</dl><h3>${t('sprog')}</h3><dl class="row">${row([[t('single'),lv+'/'+CITY.length*10],[t('sstar'),starsAll()+'/'+CITY.length*30],[t('trophies'),TRO.filter(q=>M.tro?.[q.id]).length+'/'+TRO.length]])}</dl><h3>${t('srec')}</h3><dl class="row">${row([[t('endless'),M.rec.tour?nf(M.rec.tour):'–'],[t('mayhem'),M.rec.may?nf(M.rec.may):'–'],[t('srun'),nf(ST('bs'))]])}</dl><h3>${t('ssky')}</h3><dl class="row">${row([[t('snear'),nf(ST('nm'))],[t('spar'),nf(ST('g'))],[t('slife'),nf(ST('rv'))]])}</dl>${M.sd?`<p>${t('since',when(M.sd))}</p>`:''}`}
function profile(){$('mtab').innerHTML=['me','tro','set'].map(k=>`<button data-k="${k}" aria-pressed="${view===k}">${t({me:'stats',tro:'trophies',set:'options'}[k])}</button>`).join('');if(view==='me')stats();else if(view==='tro')shelf();else{$('set').append($('box'));options()}}
function shelf(){""")
r("if(view==='tro'){shelf();return}","if(view==='me'||view==='tro'||view==='set'){profile();return}")
r("$('cname').textContent=view==='tro'?t('trophies')","$('cname').textContent=view==='me'||view==='tro'||view==='set'?t('profile')")
r("$('cup').setAttribute('aria-label',t('trophies'))","$('cup').setAttribute('aria-label',t('profile'))")
r("$('cup').onclick=()=>{wake();view='tro';","$('mtab').onclick=e=>{const b=e.target.closest('button');if(!b)return;wake();view=b.dataset.k;home();document.querySelector(`#mtab [data-k=${view}]`).focus({preventScroll:true})};\n$('cup').onclick=()=>{wake();view='me';")
r("e.onclick=()=>{wake();options();$('opt').hidden=false;","e.onclick=()=>{wake();$('opt').append($('box'));options();$('opt').hidden=false;")
# ===== textos
kk=re.search(r"const KEYS='([^']*)'",s); KEYS=kk[1].split(' '); NEWK='profile stats stime sdel scol sprog sstar srun ssky snear spar slife since t_dh u_dh t_dt u_dt srec'.split(); assert not set(NEWK)&set(KEYS); s=s.replace(kk[0],kk[0][:-1]+' '+' '.join(NEWK)+"'")
ADD=dict(
en=['Profile','Stats','Play time','Deliveries','Crashes','Progress','Stars','Longest run without a crash','In the sky','Near misses dodged','Parcels collected','Lives restored','Time, crashes and longest run counted since {0}.','Halfway there','Make 1820 deliveries','Everything delivered','Make 3640 deliveries, as many as all the levels ask for','Records'],
pt=['Perfil','Estatísticas','Tempo de jogo','Entregas','Colisões','Progresso','Estrelas','Mais entregas sem colidir','No céu','Quase-choques evitados','Encomendas apanhadas','Vidas recuperadas','Tempo, colisões e entregas sem colidir contam desde {0}.','A meio da rota','Faz 1820 entregas','Tudo entregue','Faz 3640 entregas, tantas quantas pedem todos os níveis','Recordes'],
es=['Perfil','Estadísticas','Tiempo de juego','Entregas','Choques','Progreso','Estrellas','Más entregas sin chocar','En el cielo','Choques evitados por poco','Paquetes recogidos','Vidas recuperadas','Tiempo, choques y entregas sin chocar cuentan desde el {0}.','A mitad de ruta','Haz 1820 entregas','Todo entregado','Haz 3640 entregas, tantas como piden todos los niveles','Récords'],
fr=['Profil','Stats','Temps de jeu','Livraisons','Collisions','Progression','Étoiles','Plus longue série sans collision','Dans le ciel','Collisions évitées de peu','Colis attrapés','Vies récupérées','Temps, collisions et série comptés depuis le {0}.','À mi-parcours','Faites 1820 livraisons','Tout est livré','Faites 3640 livraisons, autant que dans tous les niveaux','Records'],
ko=['프로필','통계','플레이 시간','배달','충돌','진행 상황','별','무충돌 최다 연속 배달','하늘에서','아슬아슬하게 피한 횟수','모은 소포','되찾은 목숨','플레이 시간, 충돌, 연속 배달은 {0}부터 집계됩니다.','절반의 여정','1820번 배달하기','모두 배달 완료','3640번 배달하기 (모든 레벨의 목표 합계)','기록'],
ja=['プロフィール','統計','プレイ時間','配達','衝突','進み具合','星','衝突なしの最多連続配達','空の上','ニアミス回避','集めた小包','取り戻したライフ','プレイ時間・衝突・連続配達は{0}から記録しています。','道のり半ば','1820回配達する','すべて配達完了','3640回配達する（全レベルの目標の合計）','記録'],
zh=['个人资料','统计','游戏时间','送达','碰撞','进度','星星','无碰撞最长连续送达','天空中','惊险避开','收集的包裹','恢复的生命','游戏时间、碰撞和连续送达从{0}开始统计。','半程','完成1820次送达','全部送达','完成3640次送达，相当于所有关卡的目标总和','纪录'])
open('_v.js','w').write("const s=require('fs').readFileSync('v30base.html','utf8');const i=s.indexOf('const LANG='),j=s.indexOf('</script>',i);const f=new Function(s.slice(i,j)+';return{TXT}')();console.log(JSON.stringify(f.TXT))")
TXT=json.loads(subprocess.check_output(['node','_v.js']))
for l in ADD:
    a=TXT[l]+ADD[l]; assert len(ADD[l])==len(NEWK) and not any("'" in x for x in a) and len(TXT[l])==len(KEYS),(l,len(TXT[l]),len(KEYS))
    m=re.search(r"^%s:\[.*?\](?=,?$|\};?$)"%l,s,re.M); s=s.replace(m[0],l+":["+",".join("'%s'"%x for x in a)+"]")
rest="open('index.html','w').write(s)"+open('v13.py').read().split("open('index.html','w').write(s)",1)[1]
exec(rest)
t7=open('v7.py').read(); exec(t7[t7.index("ks=re.search"):])
q=open('test.html').read(); a='self.BG=(l,f)=>{for(const c of CITY)M.seen[c.id]=1;'; assert q.count(a)==1; open('test.html','w').write(q.replace(a,a+'M.seen.mayhem=1;if(l===-1){mayhem();return}'))
