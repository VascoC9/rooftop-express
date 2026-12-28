# mesma classificação da v32, agora com semana, nomes únicos e ligação ao servidor
import re
src=open('v32.py').read()
def e(a,b,n=1):
    global src
    assert src.count(a)==n,(src.count(a),a[:90]); src=src.replace(a,b)
e('<button id="bw"></button><div id="bh"></div>','<button id="bw"></button><div class="seg two" id="bt"></div><div id="bh"></div>')
e("#bs{margin-top:8px}","#bs,#bt{margin-top:8px}#ci .gk{margin-top:16px;padding-top:14px;border-top:1px solid #ffffff1f}#ci .go.w{background:#fff;color:#1f1f1f;box-shadow:0 5px 0 #9fb0b5;font-size:18px;margin-top:10px}#ci .fl{max-height:26dvh;overflow:auto;margin-top:12px}#ci .fl div{display:flex;align-items:center;gap:8px;border-top:1px solid #ffffff1f;min-height:46px;font-weight:700}#ci .fl button{margin-left:auto;background:none;border:0;color:#ffb09f;font:700 15px/1.1 var(--body);min-height:44px;padding:0 4px;text-decoration:underline;text-underline-offset:3px}")
# motor
i=src.index("/* classificação: por agora"); j=src.index("function shelf(){\"\"\")",i)
assert src[:i].endswith('"""'); src=src[:i-3]+'r"""'+open('board.js').read()+src[j:]
e("# ===== textos\n","""r("const TEST=false;","const TEST=false;const NET='',NKEY='';")
r("if(m==='pause'||m==='over'){save();award()}","if(m==='pause'||m==='over'){save();award()}if(m==='over')BOARD.post();if(m==='won')BOARD.soon();")
r("award();requestAnimationFrame(frame);","award();requestAnimationFrame(frame);BOARD.back();")
r("$('mmenu').onclick=menu;","$('mmenu').onclick=()=>{if(S.mode==='pause')BOARD.post();menu()};")
r("$('malt').onclick=()=>S.may?","$('malt').onclick=()=>{if(S.mode==='pause')BOARD.post();return S.may?")
r("CITY[OPT[1]].from:S.lvl,S.free);","CITY[OPT[1]].from:S.lvl,S.free)};",1)
r("S.st=l?0:st;","S.st=l?0:st;S.skip=!l&&st>0;")
# ===== textos
""")
e("$('rank').hidden=!TEST||view!=='home'","$('rank').hidden=!(TEST||NET)||view!=='home'")
src=src.replace('RX-7K4P','RX-7K4P2M')
e("sharet copied fcode add badcode'","sharet copied fcode add badcode week ever weekp noweek taken nshort nchars nblocked net remove delp delp2 loading nobody nofr need1 goog googp googok gout ghas gsw gerr oops'")
T=dict(
en=['This week','All time','Starts again every Monday.','No score this week yet. Play {0}!','That name is taken. Try {0}.','Use 2 to 14 letters or numbers.','Only letters, numbers, spaces, dots and hyphens.','That name isn’t allowed.','No connection. Try again.','Remove','Delete my player','Tap again to delete everything','Loading…','Nobody here yet. Be the first!','That code doesn’t exist.','Choose a name to join the leaderboard.'],
pt=['Esta semana','Sempre','Recomeça todas as segundas-feiras.','Ainda sem pontuação esta semana. Joga o modo {0}!','Esse nome já está ocupado. Experimenta {0}.','Usa entre 2 e 14 letras ou números.','Usa só letras, números, espaços, pontos e hífenes.','Esse nome não é permitido.','Sem ligação. Tenta outra vez.','Tirar','Apagar o meu jogador','Toca outra vez para apagar tudo','A carregar…','Ainda não há ninguém. Sê o primeiro!','Esse código não existe.','Escolhe um nome para entrares na tabela.'],
es=['Esta semana','Siempre','Vuelve a empezar cada lunes.','Aún sin puntos esta semana. ¡Juega al modo {0}!','Ese nombre ya está ocupado. Prueba {0}.','Usa entre 2 y 14 letras o números.','Solo letras, números, espacios, puntos y guiones.','Ese nombre no está permitido.','Sin conexión. Inténtalo otra vez.','Quitar','Borrar mi jugador','Toca otra vez para borrarlo todo','Cargando…','Aún no hay nadie. ¡Sé el primero!','Ese código no existe.','Elige un nombre para entrar en la tabla.'],
fr=['Cette semaine','Toujours','Repart à zéro chaque lundi.','Pas encore de score cette semaine. Joue au mode {0} !','Ce nom est déjà pris. Essaie {0}.','Utilise 2 à 14 lettres ou chiffres.','Seulement lettres, chiffres, espaces, points et tirets.','Ce nom n’est pas autorisé.','Pas de connexion. Réessaie.','Retirer','Supprimer mon joueur','Touche encore pour tout supprimer','Chargement…','Personne pour l’instant. Sois le premier !','Ce code n’existe pas.','Choisis un nom pour entrer dans le classement.'],
ko=['이번 주','전체 기간','매주 월요일에 새로 시작합니다.','이번 주 기록이 없습니다. {0} 모드를 플레이하세요!','이미 사용 중인 이름입니다. {0}은(는) 어때요?','2~14자의 글자나 숫자를 사용하세요.','글자, 숫자, 공백, 점, 하이픈만 사용할 수 있습니다.','사용할 수 없는 이름입니다.','연결되지 않았습니다. 다시 시도하세요.','삭제','내 플레이어 삭제','모두 삭제하려면 다시 누르세요','불러오는 중…','아직 아무도 없습니다. 첫 번째가 되어 보세요!','존재하지 않는 코드입니다.','이름을 정하면 순위표에 참여할 수 있습니다.'],
ja=['今週','全期間','毎週月曜日にリセットされます。','今週の記録はまだありません。{0}をプレイしよう！','その名前は使われています。{0}はどうですか？','2～14文字の文字か数字を使ってください。','文字、数字、スペース、点、ハイフンだけ使えます。','その名前は使えません。','接続できません。もう一度お試しください。','外す','プレイヤーを削除','もう一度押すとすべて削除します','読み込み中…','まだ誰もいません。一番乗りしよう！','そのコードは存在しません。','名前を決めるとランキングに参加できます。'],
zh=['本周','全部时间','每周一重新开始。','本周还没有成绩。来玩{0}吧！','这个名字已被使用。试试{0}。','请使用2到14个文字或数字。','只能使用文字、数字、空格、点和连字符。','不允许使用这个名字。','无法连接，请重试。','移除','删除我的玩家','再点一次即可全部删除','加载中…','还没有人，来当第一名吧！','这个代码不存在。','取个名字即可加入排行榜。'])
N={'en': ['Continue with Google', 'Keep your player and progress if you change phones.', 'Saved with Google', 'Sign out', 'That Google account already has a player. This phone’s player will be replaced by it; your progress is combined.', 'Use that player', 'Sign-in didn’t finish. Try again.','Something went wrong on our side. Try again later.'], 'pt': ['Entrar com Google', 'Para não perderes o jogador nem o progresso se mudares de telemóvel.', 'Guardado com Google', 'Sair da conta', 'Essa conta Google já tem um jogador. O deste telemóvel é trocado por esse, e o progresso dos dois junta-se.', 'Usar esse jogador', 'O login não ficou concluído. Tenta outra vez.','Algo falhou do nosso lado. Tenta mais tarde.'], 'es': ['Entrar con Google', 'Para no perder tu jugador ni tu progreso si cambias de móvil.', 'Guardado con Google', 'Cerrar sesión', 'Esa cuenta de Google ya tiene un jugador. Sustituirá al de este móvil y se unirá el progreso de ambos.', 'Usar ese jugador', 'El inicio de sesión no terminó. Inténtalo otra vez.','Algo falló por nuestra parte. Inténtalo más tarde.'], 'fr': ['Continuer avec Google', 'Pour garder ton joueur et ta progression si tu changes de téléphone.', 'Enregistré avec Google', 'Se déconnecter', 'Ce compte Google a déjà un joueur. Il remplacera celui de ce téléphone et les progressions seront réunies.', 'Utiliser ce joueur', 'La connexion n’a pas abouti. Réessaie.','Un problème est survenu de notre côté. Réessaie plus tard.'], 'ko': ['Google로 계속하기', '휴대폰을 바꿔도 플레이어와 진행 상황이 유지됩니다.', 'Google에 저장됨', '로그아웃', '이 Google 계정에는 이미 플레이어가 있습니다. 이 휴대폰의 플레이어는 그 플레이어로 바뀌고 진행 상황은 합쳐집니다.', '그 플레이어 사용', '로그인이 완료되지 않았습니다. 다시 시도하세요.','문제가 발생했습니다. 나중에 다시 시도하세요.'], 'ja': ['Googleで続ける', '機種変更してもプレイヤーと進行状況を引き継げます。', 'Googleに保存済み', 'ログアウト', 'このGoogleアカウントにはすでにプレイヤーがいます。この端末のプレイヤーと入れ替わり、進行状況は統合されます。', 'そのプレイヤーを使う', 'ログインが完了しませんでした。もう一度お試しください。','問題が発生しました。しばらくしてからお試しください。'], 'zh': ['使用Google继续', '更换手机时可保留玩家和进度。', '已保存到Google', '退出登录', '该Google账号已有玩家。它将替换此手机上的玩家，两边的进度会合并。', '使用该玩家', '登录未完成，请重试。','出了点问题，请稍后再试。']}
for l in N:T[l]+=N[l]
# junta os textos novos ao dicionário da v32
src=src.replace("v31=open('v31.py').read();","for l in T:ADD[l]+=T[l]\nv31=open('v31.py').read();")
exec(compile(src,'v33','exec'),{'T':T,'__name__':'x'})
# ===== terceira versão: testes ligados ao servidor (para um segundo site no Netlify)
t=open('teste/index.html').read(); a="NET='',NKEY='';"; assert t.count(a)==1
t=t.replace(a,"NET='https://qrmeyouovtpmiqkxzceu.supabase.co',NKEY='sb_publishable_tQ1IlEPkwqrUXO6kKMUiWA_TvFFmIl1';")
open('online.html','w').write(t)

# ===== versão oficial com tabelas (só segue para o Netlify quando ele disser)
o=open('index.html').read(); assert o.count(a)==1 and 'const TEST=false;' in o
o=o.replace(a,"NET='https://qrmeyouovtpmiqkxzceu.supabase.co',NKEY='sb_publishable_tQ1IlEPkwqrUXO6kKMUiWA_TvFFmIl1';")
open('oficial-online.html','w').write(o)
