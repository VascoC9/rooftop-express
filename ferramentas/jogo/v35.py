# coerência de cores: cada objeto parece-se com a cor que conta. Corre depois da v34, sobre os quatro ficheiros
import re,shutil
FILES=['o.html','t.html','test.html','index.html','teste/index.html','online.html','oficial-online.html']
def body(s,k):
    m=re.search(r'\n\s*'+k+r'\(c[^)]*\)\{',s);i=m.end();d=1
    while d:d+={'{':1,'}':-1}.get(s[i],0);i+=1
    return m.start()+1,i
PAINT={
 'narrowboat':{'#1f5a45':'#b5301f','#d93d29':'#e8604a'},
 'dragon':{'#4fae4a':'#d9402c','#8ed05a':'#ff9a6a','#2f8f45':'#a32a1c','#3f9f47':'#c5301f','#6cc04f':'#f28a2e','#5cbfe8':'#ffb066','#8ed8f2':'#ffd0a0','#3d9ed8':'#e5402f','#2a64c8':'#c5301f','#3d86de':'#e5583a','#1f4fa8':'#962417'},
 'mask':{'#4f94cc':'#ff8a70','#4fb858':'#ff8a70','#fff6e6':'#e2503a','#efd9a8':'#c5301f'},
 'flowers':{'#ffd45c':'#ff8a70','#ff8a3a':'#e2442f','#c98bea':'#e2442f'},
 'icevan':{'#ffc2d1':'#ee5a45','#ff8fae':'#d93d29'},
 'rabelo':{'#fff6e6':'#d93d29','#dccbb0':'#b5301f','#a02c3c':'#fff6e6'},
 'plane':{'#d93d29':'#2d6fb8','#b5301f':'#1f4f8f','#f3e3c0':'#9fd0f2','#d9bf8c':'#5a9ad6'},
 'paella':{'#c5301f':'#e0a030','#e2442f':'#ff9130','#ff7a4a':'#ffa84a'},
 'nata':{'#fdfdf8':'#3f86cc','#2d6fb8':'#dff0fb'},
 'gondola':{'#d93d29':'#22a574'},
 'gelato':{'#ff9fb4':'#ffd45c','#a8e0b8':'#ffe9a8'},
 'churros':{'#e2442f':'#ffc23a','#d93d29':'#ffc23a'},
}
def fix(s):
    def r(a,b,n=1):
        nonlocal s
        assert s.count(a)==n,(s.count(a),a[:80]); s=s.replace(a,b)
    for k,m in PAINT.items():
        i,j=body(s,k);t=s[i:j];hit=0
        t=re.sub('|'.join(map(re.escape,m)),lambda q:m[q[0]],t)
        assert t!=s[i:j],k
        s=s[:i]+t+s[j:]
    # no Natal o trenó (vermelho) só ocupa lugares vermelhos ou laranja
    r("({get d(){return XMAS?'sleigh':d}","({get d(){return XMAS&&(c==='#ff6a50'||c==='#ff9130')?'sleigh':d}")
    # Lyon: o funicular é vermelho e a lanterna é amarela
    r("fly:[SL('lantern','#ff6a50','anyroof'),{d:'funicular',","fly:[SL('funicular','#ff6a50','anyroof'),{d:'lantern',")
    # Mayhem: vermelho, amarelo e azul, com objetos dessas cores
    r("{d:'boat',c:'#2fe0a2',v:36,to:'pier'}","{d:'tram',c:'#ffd45c',v:36,to:'pier'}");r("q.y-25,10,'#1d9a72')","q.y-25,10,S.may?'#d9981f':'#1d9a72')",2)
    i=s.index('const POOL=[');j=s.index('\n',i)
    s=s[:i]+"const POOL=[['bus','dancer','beret','flowers','narrowboat','mask','dragon','vespa','icevan','carnation','rabelo','funicular'],['tram','guitar','pizza','croissant','churros','paella','gelato','lantern','bee','marklion'],['plane','umbrella','cabin','stork','pigeon','teapot','ball','seagull']];"+s[j:]
    for a,b in(('red slow, green medium, blue fast','red slow, yellow medium, blue fast'),('vermelho lento, verde médio, azul rápido','vermelho lento, amarelo médio, azul rápido'),('rojo lento, verde medio, azul rápido','rojo lento, amarillo medio, azul rápido'),('rouge lent, vert moyen, bleu rapide','rouge lent, jaune moyen, bleu rapide'),('빨강 느림, 초록 보통, 파랑 빠름','빨강 느림, 노랑 보통, 파랑 빠름'),('赤は遅い、緑はふつう、青は速い','赤は遅い、黄色はふつう、青は速い'),('红慢、绿中、蓝快','红慢、黄中、蓝快')):r(a,b)
    # anel da cor do jogo à volta de quem voa; o tempo da pizza usa a mesma cor e pisca a branco no fim
    r("g.fillStyle=f.warn?'#e2442f88':COL(f.k)+'44';g.fill();if(f.warn){g.strokeStyle='#fff6e6';g.lineWidth=3;g.stroke()}}","g.fillStyle=f.warn?'#e2442f88':COL(f.k)+'4d';g.fill();if(f.warn){g.strokeStyle='#fff6e6';g.lineWidth=3;g.stroke()}else if(!f.hot0){g.strokeStyle=COL(f.k);g.lineWidth=2.600;g.stroke()}}")
    r("if(f.hot0){g.beginPath();g.arc(f.x,f.y,32,-Math.PI/2,-Math.PI/2+TAU*f.hot/f.hot0);g.strokeStyle=f.hot/f.hot0<.3?'#ff5a40':'#ffd45c';g.lineWidth=4.500;","if(f.hot0){g.beginPath();g.arc(f.x,f.y,32,0,TAU);g.strokeStyle='#0a2a3399';g.lineWidth=4.500;g.stroke();g.beginPath();g.arc(f.x,f.y,32,-Math.PI/2,-Math.PI/2+TAU*f.hot/f.hot0);g.strokeStyle=f.hot/f.hot0<.3&&(calm||Math.sin(clock*12)>0)?'#fff6e6':COL(f.k);")
    # o login e o jogador passam para o perfil; na classificação fica só o convite para entrar
    r('<div class="seg" id="bs"></div><button id="bw"></button>','<div class="seg" id="bs"></div>')
    r('<div class="seg two" id="bt"></div><div id="bh"></div>','<div class="seg two" id="bt"></div><button class="go" id="ent" hidden></button><div id="bh"></div>')
    r('<section id="me" data-v="me"></section>','<div data-v="me"><button id="bw"></button></div><section id="me" data-v="me"></section>')
    i=s.index("    $('bw').innerHTML=");j=s.index('\n',i);line=s[i:j]
    a=s.index("  function draw(){const u=me(),n=++seq;")
    assert a<i
    k=line.index("</small>`;")+len("</small>`;");head,rest=line[:k].strip(),line[k:]
    head=head.replace("${u.nick?safe(u.nick):t('pick')} ${flag(u.cc)}","${u.nick?safe(u.nick)+' '+flag(u.cc):ENT(0)}")
    assert 'ENT(0)' in head
    head=head.replace("<small>${t('edit')}</small>","${u.nick?`<small>${t('edit')}</small>`:''}"); assert 'u.nick?`<small>' in head
    L=dict(en=['Sign in or create a player','Sign in to record your scores'],pt=['Entrar ou criar jogador','Entra para registares as tuas pontuações'],es=['Entrar o crear jugador','Entra para registrar tus puntuaciones'],fr=['Se connecter ou créer un joueur','Connecte-toi pour enregistrer tes scores'],ko=['로그인 또는 플레이어 만들기','로그인하고 점수를 기록하세요'],ja=['ログインまたはプレイヤー作成','ログインしてスコアを記録しよう'],zh=['登录或创建玩家','登录即可记录你的成绩'])
    import json
    s=s[:i]+"    card();$('ent').hidden=!NET||!!u.nick;$('ent').textContent=ENT(1);"+rest.strip()+s[j:]
    s=s[:a]+"  const ENT=i=>("+json.dumps(L,ensure_ascii=False)+")[M.lang][i];\n  function card(){const u=me();$('bw').hidden=!(TEST||NET);"+head+"}\n"+s[a:]
    r("NET&&!u.nick?t('need1'):per==='week'?","NET&&!u.nick?'':per==='week'?")
    r("$('bh').textContent=NET&&!u.nick?t('need1'):t('nobody')","$('bh').textContent=NET&&!u.nick?'':t('nobody')")
    r("$('crd').hidden=true;draw();","$('crd').hidden=true;if(view==='top')draw();else card();")
    r("$('bw').onclick=()=>{wake();edit()};","$('bw').onclick=()=>{wake();edit()};$('ent').onclick=()=>{wake();view='me';home();$('start').scrollTop=0;edit()};")
    r("    view='top';home();const e=g('error_code')","    view='me';home();const e=g('error_code')")
    r("return{draw,shut,","return{card,draw,shut,")
    r("function stats(){","function stats(){BOARD.card();")
    r("#bl{list-style:none","#ent{width:100%;margin:10px 0 2px;font-size:18px;line-height:1.2}#ent[hidden],#bw[hidden]{display:none}#bl{list-style:none")
    return s
if __name__=='__main__':
  for f in FILES:
    s=open(f).read(); assert "'#e2442f88':COL(f.k)+'4d'" not in s,'já feito: corre primeiro a v34'
    open(f,'w').write(fix(s))
