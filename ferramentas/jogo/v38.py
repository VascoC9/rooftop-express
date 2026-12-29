# lista de amigos com progresso e convites, avisos ao juntar, contacto por email, sem zoom ao tocar duas vezes. Corre depois da v37
import json
from v35 import FILES
P=dict(
en=['Friends','Added! You and {0} are now friends.','You and {0} are already friends.','{0} added you','{0} of 150 levels','Invite: {0} of 5 levels','Invite complete','No friends yet. Share your code with someone.','You have reached the friend limit.','Report a problem or share an idea','Rooftop Express: problem or idea','Write here what happened, or your idea:','This helps me find the problem, please keep it:','Whoever enters your code becomes your friend right away.'],
pt=['Amigos','Adicionado! Tu e {0} já são amigos.','Tu e {0} já eram amigos.','{0} juntou-se aos teus amigos','{0} de 150 níveis','Convite: {0} de 5 níveis','Convite completo','Ainda não tens amigos. Partilha o teu código com alguém.','Chegaste ao limite de amigos.','Reportar um erro ou dar uma ideia','Rooftop Express: erro ou ideia','Escreve aqui o que aconteceu, ou a tua ideia:','Isto ajuda a encontrar o erro, não apagues:','Quem escrever o teu código fica logo teu amigo.'],
es=['Amigos','¡Añadido! Tú y {0} ya sois amigos.','Tú y {0} ya erais amigos.','{0} te ha añadido','{0} de 150 niveles','Invitación: {0} de 5 niveles','Invitación completa','Aún no tienes amigos. Comparte tu código con alguien.','Has llegado al límite de amigos.','Informar de un error o dar una idea','Rooftop Express: error o idea','Escribe aquí qué ha pasado, o tu idea:','Esto ayuda a encontrar el error, no lo borres:','Quien escriba tu código será tu amigo al momento.'],
fr=['Amis','Ajouté ! Toi et {0} êtes maintenant amis.','Toi et {0} étiez déjà amis.','{0} t’a ajouté','{0} niveaux sur 150','Invitation : {0} niveaux sur 5','Invitation réussie','Pas encore d’amis. Partage ton code avec quelqu’un.','Tu as atteint la limite d’amis.','Signaler un problème ou proposer une idée','Rooftop Express : problème ou idée','Écris ici ce qui s’est passé, ou ton idée :','Ceci aide à trouver le problème, ne l’efface pas :','Celui qui saisit ton code devient aussitôt ton ami.'],
ko=['친구','추가했어요! 이제 {0} 님과 친구입니다.','{0} 님과는 이미 친구입니다.','{0} 님이 나를 추가했어요','150개 중 {0}개 레벨','초대: 5개 중 {0}개 레벨','초대 완료','아직 친구가 없습니다. 코드를 공유해 보세요.','친구 수가 한도에 도달했습니다.','문제 신고 또는 아이디어 보내기','Rooftop Express: 문제 또는 아이디어','무슨 일이 있었는지, 또는 아이디어를 적어 주세요:','문제를 찾는 데 도움이 되니 지우지 마세요:','내 코드를 입력한 사람은 바로 친구가 됩니다.'],
ja=['フレンド','追加しました！{0}さんとフレンドになりました。','{0}さんとはもうフレンドです。','{0}さんがあなたを追加しました','150レベル中{0}','招待：5レベル中{0}','招待達成','まだフレンドがいません。コードを共有しよう。','フレンドの上限に達しました。','不具合の報告・アイデアを送る','Rooftop Express：不具合・アイデア','起きたこと、またはアイデアを書いてください：','原因を調べるための情報です。消さないでください：','あなたのコードを入力した人は、すぐにフレンドになります。'],
zh=['好友','添加成功！你和{0}已成为好友。','你和{0}已经是好友了。','{0}添加了你','已完成{0}/150关','邀请：已完成{0}/5关','邀请完成','还没有好友，把你的好友码分享给别人吧。','好友数量已达上限。','报告问题或提出建议','Rooftop Express：问题或建议','请写下发生了什么，或你的建议：','以下信息有助于查找问题，请勿删除：','输入你好友码的人会立即成为你的好友。'])
assert all(len(v)==14 for v in P.values())
def fix(s):
    def r(a,b,n=1):
        nonlocal s
        assert s.count(a)==n,(s.count(a),a[:90]); s=s.replace(a,b)
    r("  async function add(){const u=me()","""  const PX="""+json.dumps(P,ensure_ascii=False)+""",px=(i,...a)=>PX[M.lang][i].replace(/\\{(\\d)\\}/g,(_,k)=>a[k]);
  /* amigos: conta ao servidor quantos níveis já fiz e traz a lista, o progresso de cada um e os convites */
  const mine=()=>CITY.reduce((a,_,i)=>a+either(i),0);let liveT=0,liveN=-1,liveP=null;
  const live=force=>{const n=mine();if(!NET||!M.ses||!me().nick)return Promise.resolve(null);if(!force&&n===liveN&&Date.now()-liveT<60000)return Promise.resolve(null);
    return liveP??=(async()=>{try{const five=!!(M.done?.[5]||M.free?.[5]),z=await rpc('sync',{five,lv:n});if(!z)return null;liveT=Date.now();liveN=n;const L=z.list||[],old=M.fk;M.fl=L;M.fk=L.map(q=>q.code);
      if(old)for(const q of L)if(!old.includes(q.code)){for(const k in memo)delete memo[k];toasts.push([9,px(0),px(3,safe(q.nick))]);toast()}
      keep();self.ONLIVE?.(z);if($('fl'))pals_();if($('fr')&&view==='me')stats();return z}catch{return null}finally{liveP=null}})()};
  const pals_=()=>{const u=me(),L=NET?M.fl||[]:PALS.slice(4,4+u.fr).map((n,i)=>({nick:n,cc:'PT',code:'RX-FAKE0'+i,lv:12+i*9,inv:i?null:'w'}));if(!$('fl'))return;$('fl').innerHTML=L.length?L.map(q=>`<div><i style="background:${hue(q.nick)}">${safe([...q.nick][0].toUpperCase())}</i><p><b>${safe(q.nick)} ${flag(q.cc)}</b><small>${px(4,q.lv||0)}</small>${q.inv?`<small class="iv${q.inv==='d'?' ok':''}">${q.inv==='d'?'✓ '+px(6)+(self.IVD&&q.days?' · '+IVD(q.days):''):px(5,Math.min(5,q.lv||0))}</small>`:''}</p><button data-c="${safe(q.code)}">${t('remove')}</button></div>`).join(''):`<p class="no">${px(7)}</p>`};
  async function add(){const u=me()""")
    r("<h2>${t('addfr')}</h2><p>${t('codep')}</p>","<h2>${px(0)}</h2><div class=\"fl\" id=\"fl\"></div><p>${t('codep')}</p>")
    r("""<button class="go" id="nk">${t('add')}</button><div class="fl" id="fl"></div>""","""<button class="go" id="nk">${t('add')}</button><p class="tip">${px(13)}</p>""")
    i=s.index("    const pals=async()=>{const L=NET?await rpc('list_friends')");j=s.index("pals();\n",i)+7
    s=s[:i]+"    const pals=async()=>{pals_();await live(true)};pals();$('fc').oninput=()=>{$('fe').textContent='';$('fe').className='er'};"+s[j:]
    a="if(r!=='ok'){$('fe').textContent=t(r==='badcode'?'nofr':'net');return}}else u.fr=Math.min(3,u.fr+1);keep();for(const k in memo)delete memo[k];shut();bell(784);bell(1047,.1)})}"
    r(a,"if(r!=='ok'){$('fe').textContent=r==='full'?px(8):t(r==='badcode'?'nofr':'net');return}(M.fk??=[]).push('RX-'+v);await live(true)}else u.fr=Math.min(3,u.fr+1);keep();for(const k in memo)delete memo[k];pals_();const q=NET?(M.fl||[]).find(q=>q.code==='RX-'+v):{nick:PALS[3+u.fr]};$('fc').value='';$('fe').className='er ok';$('fe').textContent=px(1,q?.nick||v);bell(784);bell(1047,.1);buzz?.(12)})}")
    r("{$('fe').textContent=t('badcode');return}if(NET){const r=await rpc('add_friend'","{$('fe').className='er';$('fe').textContent=t('badcode');return}const had=NET&&(M.fl||[]).find(q=>q.code==='RX-'+v);if(had){$('fe').className='er';$('fe').textContent=px(2,had.nick);return}if(NET){const r=await rpc('add_friend'")
    r("$('bi').textContent=t('addfr');","$('bi').textContent=px(0);")
    r("return{card,draw,shut,","return{live,px,add,card,draw,shut,")
    # página de contacto nas opções
    r("else{$('set').append($('box'));options()}}","else{$('set').append($('box'));options();let d=$('rep');if(!d){d=document.createElement('div');d.id='rep'}$('set').append(d);d.innerHTML=`<a href=\"mailto:rooftop.express.game@gmail.com?subject=${encodeURIComponent(BOARD.px(10))}&body=${encodeURIComponent(BOARD.px(11)+'\\n\\n\\n\\n'+BOARD.px(12)+'\\n'+[self.Capacitor?.nativePromise?'app '+(self.VER||''):'site',M.lang,M.pl?.code||'-',innerWidth+'x'+innerHeight,(navigator.userAgent.match(/\\(([^)]*)\\)/)||[])[1]].join(' | '))}\">${BOARD.px(9)}</a>`}}")
    r("im?`<img src=\"${im}\" alt=\"\">`:trophy(MET[m])","im?`<img src=\"${im}\" alt=\"\">`:m>8?`<span class=\"em\">${m===9?'👋':'🎁'}</span>`:trophy(MET[m])")
    r("const hot=self.claude?.hot;","{const s0=show;show=m=>{s0(m);if(m==='start'||m==='won')BOARD.live()};document.addEventListener('visibilitychange',()=>{if(!document.hidden)BOARD.live(true)});BOARD.live(true)}\nconst hot=self.claude?.hot;")
    r("#ci .fl{max-height:26dvh;","#ci .fl i{width:34px;height:34px;flex:none;border-radius:50%;display:grid;place-items:center;font:400 16px/1 var(--big);color:#0a2a33}#ci .fl div>p{flex:1;min-width:0;color:var(--ink);padding:7px 0}#ci .fl b,#ci .fl small{display:block;line-height:1.3}#ci .fl small{font-size:13px;font-weight:400;color:#b9cdd0}#ci .fl small.iv{color:var(--sun);font-weight:700}#ci .fl small.iv.ok{color:#7ff0c0}#ci .fl p.no,#ci p.tip{font-size:14px;color:#b9cdd0;padding:4px 0}#ci p.tip{text-align:center;margin-top:8px}#ci .er.ok{color:#7ff0c0}#toast .em{font-size:32px;line-height:1}#rep{margin:14px 0 4px;background:var(--deep);border-radius:20px;padding:4px 16px;text-align:center}#rep a{display:inline-flex;align-items:center;min-height:48px;color:var(--ink);font:700 16px/1.25 var(--body);text-underline-offset:4px}html,body,button,a,.ov,#hud{touch-action:manipulation}#ci .fl{max-height:34dvh;")
    return s
if __name__=='__main__':
    for f in FILES:
        s=open(f).read()
        try: open(f,'w').write(fix(s))
        except AssertionError as e: print(f,e)
