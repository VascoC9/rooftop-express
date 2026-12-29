# menu em baixo com tudo à vista, botão Jogar direto, Amigos com página própria; gaivotas ladras escuras. Corre depois da v40
import json,re
from v35 import FILES
N=dict(en=['Play','Ranking','Friends','Trophies','Profile','Create a player to add friends, compare scores and see how far they have got.'],pt=['Jogar','Ranking','Amigos','Troféus','Perfil','Cria um jogador para juntares amigos, comparares pontuações e veres até onde eles já chegaram.'],es=['Jugar','Ranking','Amigos','Trofeos','Perfil','Crea un jugador para añadir amigos, comparar puntuaciones y ver hasta dónde han llegado.'],fr=['Jouer','Scores','Amis','Trophées','Profil','Crée un joueur pour ajouter des amis, comparer les scores et voir où ils en sont.'],ko=['플레이','순위','친구','트로피','프로필','플레이어를 만들면 친구를 추가하고 점수와 진행 상황을 비교할 수 있어요.'],ja=['プレイ','順位','フレンド','トロフィー','プロフィール','プレイヤーを作ると、フレンドを追加してスコアや進み具合を比べられます。'],zh=['游戏','排行','好友','奖杯','我的','创建玩家后即可添加好友、比较分数并查看他们的进度。'])
AV=dict(en=['Soon only in the app!','Sign in with Google here to take your progress with you.','Your progress is saved to your account.'],pt=['Em breve, só na app!','Entra aqui com o Google para levares o teu progresso.','O teu progresso já está guardado na conta.'],es=['¡Pronto, solo en la app!','Entra aquí con Google para llevarte tu progreso.','Tu progreso ya está guardado en tu cuenta.'],fr=['Bientôt, seulement dans l’app !','Connecte-toi ici avec Google pour emporter ta progression.','Ta progression est enregistrée sur ton compte.'],ko=['곧 앱에서만 즐길 수 있어요!','여기서 Google로 로그인하면 진행 상황을 옮길 수 있어요.','진행 상황이 계정에 저장되어 있어요.'],ja=['まもなくアプリ限定に！','Googleでログインすると進行状況を引き継げます。','進行状況はアカウントに保存されています。'],zh=['即将仅限 App 游玩！','在此用 Google 登录即可带走你的进度。','你的进度已保存到账号。'])
IC=dict(home='<path d="M3 11.500L12 4l9 7.500M5.500 10v10h13V10M10 20v-5.500h4V20"/>',top='<path d="M9 21V6h6v15M3 21v-9h6M15 21v-6h6v6M2 21h20"/>',fri='<circle cx="9" cy="8.500" r="3.600"/><path d="M2.500 20c.5-3.700 3-5.400 6.500-5.400s6 1.700 6.500 5.400M15.500 5.200a3.500 3.500 0 0 1 0 6.600M17.500 14.900c2.300.6 3.700 2.300 4 5.100"/>',tro='<path d="M7 4h10v5.500c0 3-2 5-5 5s-5-2-5-5zM7 6H3.500c0 3 1.300 4.700 3.800 5M17 6h3.500c0 3-1.300 4.700-3.800 5M12 14.500V18M8 20.500h8"/>',me='<circle cx="12" cy="8" r="4.300"/><path d="M4 20.500c.6-4.300 3.700-6.300 8-6.300s7.400 2 8 6.300"/>')
def fix(s):
    def r(a,b,n=1):
        nonlocal s
        assert s.count(a)==n,(s.count(a),a[:90]); s=s.replace(a,b)
    # estrutura
    r('id="back" data-v="map city tour me tro set may globe top"','id="back" data-v="map city tour set may globe"')
    r('id="rank" data-v="home"','id="rank" data-v="none"');r('id="cup" data-v="home"','id="cup" data-v="none"');r('id="mtab" data-v="me tro set"','id="mtab" data-v="none"')
    r('id="cname" data-v="map city tour me tro set may globe top"','id="cname" data-v="map city tour me tro set may globe top fri"')
    i=s.index('<button class="gear" data-v=');j=s.index('<svg',i);k=s.index('</svg>',j)+6
    s=s[:i]+'<button id="gset" data-v="home top fri tro me">'+s[j:k]+'</button>'+s[i:]
    r('<div class="seg" id="mtab"','<section id="fri" data-v="fri"></section><div class="seg" id="mtab"')
    r('  <div id="modes" data-v="city tour may">','  <nav id="nav" data-v="home top fri tro me"></nav>\n  <div id="modes" data-v="city tour may">')
    # página dos amigos
    r("async function add(){const u=me(),","async function add(){const u=me();if(NET&&!u.nick){$('fri').innerHTML=`<p class=\"no\">${NV[M.lang][5]}</p><button class=\"go\" id=\"fe2\">${ENT(0)}</button>`;$('fe2').onclick=()=>$('ent').onclick();return}const ")
    i=s.index("open_(`<h2>${px(0)}</h2><input id=\"fq\"");j=s.index("`);",i)
    b=s[i:j].replace("open_(`<h2>${px(0)}</h2>","$('fri').innerHTML=(`").replace('<button class="alt" id="nx">${t(\'close\')}</button>','');assert 'nx' not in b
    s=s[:i]+b+s[j:]
    r("code=NET?u.code||(u.code=(await rpc('me').catch(()=>null))?.code):'RX-7K4P2M2M';","code=NET?u.code||(u.code=(await rpc('me').catch(()=>null))?.code):'RX-7K4P2M2M';if(view!=='fri')return;")
    r("$('bi').onclick=()=>{wake();add()}","$('bi').onclick=()=>{wake();view='fri';home();$('start').scrollTop=0}")
    css=[m for m in re.findall(r'(?<=[}>\n])#ci [^{}]*\{[^}]*\}',s)]
    s=s.replace('</style>\n<section id="start"',''.join(re.sub(r'#ci ','#fri ',c) for c in css)+"""
#fri{background:var(--deep);border-radius:20px;padding:10px 18px 18px;margin-top:14px;box-sizing:border-box;text-align:left}#fri p{margin:0;font-size:15px;color:#cfe0e3}#fri .fl{max-height:none}#fri>p.no{padding:8px 0 4px;font-size:16px;text-align:center}
#gset{width:44px;height:44px;flex:none;border-radius:50%;background:var(--deep);display:grid;place-items:center;padding:0;margin-left:auto}#gset svg{width:24px;height:24px;fill:none;stroke:currentColor;stroke-width:2;stroke-linecap:round;stroke-linejoin:round}#gset[hidden]{display:none}
#start>#nav{position:fixed;left:0;right:0;bottom:0;max-width:none;width:auto;z-index:3;display:flex;justify-content:center;background:#0a2a33f7;border-top:2px solid #ffffff1f;padding:5px 6px calc(5px + env(safe-area-inset-bottom)*.7)}#start>#nav[hidden]{display:none}
#nav button{flex:1 1 0;max-width:120px;min-width:0;min-height:54px;padding:4px 1px;background:none;border:0;border-radius:16px;color:#b9cdd0;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:3px;font:700 12px/1.1 var(--body);position:relative}#nav svg{width:25px;height:25px;fill:none;stroke:currentColor;stroke-width:2;stroke-linecap:round;stroke-linejoin:round}#nav [aria-current]{color:#0a2a33;background:var(--sun)}#nav i{position:absolute;top:5px;left:calc(50% + 9px);width:11px;height:11px;border-radius:50%;background:#ff6a50;border:2px solid #0a2a33}
#start>#soon{width:auto;max-width:400px;align-self:center;margin-top:14px;background:#fff6e6;color:#0a2a33;border:0;border-radius:16px;padding:9px 16px;font:500 14px/1.3 var(--body);text-align:center}#soon b{display:block;font-size:16px}#soon[hidden]{display:none}
#start.nv{padding-bottom:calc(92px + env(safe-area-inset-bottom)*.7)}#start.nv #tabs{grid-template-columns:1fr 1fr;padding-left:0;padding-right:0;gap:13px 12px}#tabs #now{grid-column:1/-1;min-height:78px;font-size:27px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:3px;border-radius:32px}#tabs #now small{font:700 15px/1.1 var(--body);opacity:.95}#tabs .go[data-m]{font-size:17px;min-height:56px;padding:0 8px;line-height:1.15}#tabs .go[data-m]:disabled{font-size:14px}
</style>
<section id="start\"""")
    # início
    r("function home(){document.documentElement.lang=M.lang;","const NV="+json.dumps(N,ensure_ascii=False)+",NI="+json.dumps(IC)+""";
/* menu em baixo: sempre no mesmo sítio, com as cinco páginas à vista */
function nextUp(){const c=S.city;S.city=M.city??c;const l=upNext();S.city=c;return l}
function navbar(){const V=['home','top','fri','tro','me'],on_=V.includes(view);if(view==='fri')delete M.nf;if(view==='tro')delete M.nt;$('start').classList.toggle('nv',on_);if(!on_)return;
  $('nav').innerHTML=V.map((k,i)=>`<button data-k="${k}"${view===k?' aria-current="page"':''}><svg viewBox="0 0 24 24" aria-hidden="true">${NI[k]}</svg><span>${NV[M.lang][i]}</span>${k==='fri'&&M.nf||k==='tro'&&M.nt?'<i></i>':''}</button>`).join('')}
function home(){navbar();document.documentElement.lang=M.lang;""")
    r("$('tabs').innerHTML=['career'","$('gset').setAttribute('aria-label',t('options'));$('tabs').innerHTML=`<button class=\"go\" id=\"now\">${NV[M.lang][0]}<small>${title(nextUp())}</small></button>`+['career'")
    r("`<button class=\"go ${['','y','g','v'][i]}\" data-m=","`<button class=\"go ${['y','g','g','v'][i]}\" data-m=")
    r("$('rank').hidden=!(TEST||NET)||view!=='home';","")
    r("$('cname').textContent=view==='top'?t('board'):view==='me'||view==='tro'||view==='set'?t('profile'):","$('cname').textContent=view==='top'?t('board'):view==='me'?t('profile'):view==='tro'?t('trophies'):view==='set'?'':view==='fri'?BOARD.px(0):")
    r("if(view==='me'||view==='tro'||view==='set'){profile();return}","if(view!=='fri')$('fri').innerHTML='';if(view==='me'||view==='tro'||view==='set'){profile();return}if(view==='fri'){BOARD.add();return}")
    r("$('tabs').onclick=e=>{const b=e.target.closest('button');if(!b)return;wake();","$('nav').onclick=e=>{const b=e.target.closest('button');if(!b)return;wake();if(view===b.dataset.k){$('start').scrollTo({top:0,behavior:calm?'auto':'smooth'});return}view=b.dataset.k;home();$('start').scrollTop=0;document.querySelector(`#nav [data-k=${view}]`)?.focus({preventScroll:true})};\n$('gset').onclick=()=>{wake();view='set';home();$('start').scrollTop=0;$('back').focus({preventScroll:true})};\n$('tabs').onclick=e=>{const b=e.target.closest('button');if(!b)return;if(b.id==='now'){M.mode='career';S.city=M.city;keep();$('cont').onclick();return}wake();")
    # aviso no site: o jogo vai passar para a app (na app não aparece)
    r('  <div id="tabs" data-v="home"></div>','  <button id="soon" data-v="home"></button>\n  <div id="tabs" data-v="home"></div>')
    r("function home(){navbar();","const SN="+json.dumps(AV,ensure_ascii=False)+";\nfunction home(){navbar();")
    r("$('gset').setAttribute('aria-label',t('options'));","$('gset').setAttribute('aria-label',t('options'));$('soon').hidden=view!=='home'||!!self.Capacitor?.nativePromise;$('soon').innerHTML=`<b>${SN[M.lang][0]}</b>${M.goo?SN[M.lang][2]:SN[M.lang][1]}`;")
    r("$('gset').onclick=()=>","$('soon').onclick=()=>{if(!M.goo)$('ent').onclick()};\n$('gset').onclick=()=>")
    # pontos de novidade
    r("if(!a.length)return;keep();","if(!a.length)return;M.nt=1;keep();if(S.mode==='start')navbar();")
    r("toasts.push([9,px(0),px(3,safe(q.nick))]);toast()}","toasts.push([9,px(0),px(3,safe(q.nick))]);toast();if(view!=='fri'){M.nf=1;if(S.mode==='start')navbar()}}")
    # gaivota ladra: escura, sem carta, com aura e aviso
    i=s.index("seagull(c,f,T){");j=s.index("\nsleigh(c)",i);g=s[i:j]
    t=g.replace("seagull(","thief(").replace("'#fff');shape(c,'M-13 3Q","'#56636d');shape(c,'M-13 3Q").replace("#dfe8ea","#3a444d").replace("#cfdadd","#3f4a53").replace("#9fb4bb","#2b343c")
    k=t.index("rr(c,0,9,13,9");t=t[:k]+"rr(c,8,-6.500,12,6,3,'#10151a');dot(c,15,-3.500,1.900,'#ff6a50');line(c,'M10.500-8.500L18-6.200','#10151a',2)},"
    s=s[:i]+t+"\n"+s[i:]
    r("""const L=b.vx<0;dot(g,b.x,b.y,22,'#ff8a7066');g.save();""","""const L=b.vx<0;{const q=g.createRadialGradient(b.x,b.y,8,b.x,b.y,38);q.addColorStop(0,'#05090ecc');q.addColorStop(.55,'#05090e99');q.addColorStop(1,'#05090e00');g.fillStyle=q;g.fillRect(b.x-38,b.y-38,76,76)}if(!b.go&&b.x>14&&b.x<W-14)pill(b.x,b.y-25,'!','#ff8a70');g.save();""")
    r("sprite(g,'seagull',0,0,0,1.050,calm?0:clock*1.500);rr(g,8,-6.500,11,5.500,2.500,'#1c2430');dot(g,14.500,-3.800,1.500,'#fff');g.restore()","sprite(g,'thief',0,0,0,1.050,calm?0:clock*1.500);g.restore()")
    r("F('seagull',150,104,1.050);rr(c,158,97.500,11,5.500,2.500,'#1c2430');aro(150,104,'#ff8a70',21);","dot(c,150,104,23,'#05090e88');F('thief',150,104,1.050);")
    return s
if __name__=='__main__':
    for f in FILES:
        s=open(f).read()
        try: open(f,'w').write(fix(s))
        except (AssertionError,ValueError) as e: print(f,repr(e)[:300])
