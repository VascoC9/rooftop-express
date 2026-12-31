# bloquear jogadores e denunciar nomes nas tabelas (exigido pela App Store). Corre depois da v47
import json
from v35 import FILES
BX={'en':['Block player','Report name','Blocked players won’t appear in your rankings and can’t add you as a friend. Report a name if it is offensive.','Blocked','Thank you. We’ll review this name, and you won’t see it any more.','Blocked players','Unblock','{0}: block or report'],
'pt':['Bloquear jogador','Denunciar nome','Quem bloqueares deixa de aparecer nas tuas tabelas e não te pode adicionar. Denuncia o nome se for ofensivo.','Bloqueado','Obrigado. Vamos analisar este nome e já não o vais ver.','Jogadores bloqueados','Desbloquear','{0}: bloquear ou denunciar'],
'es':['Bloquear jugador','Denunciar nombre','Quien bloquees no aparecerá en tus clasificaciones ni podrá añadirte. Denuncia el nombre si es ofensivo.','Bloqueado','Gracias. Revisaremos este nombre y ya no lo verás.','Jugadores bloqueados','Desbloquear','{0}: bloquear o denunciar'],
'fr':['Bloquer ce joueur','Signaler ce nom','Un joueur bloqué n’apparaît plus dans tes classements et ne peut plus t’ajouter. Signale le nom s’il est offensant.','Bloqué','Merci. Nous allons examiner ce nom, et tu ne le verras plus.','Joueurs bloqués','Débloquer','{0} : bloquer ou signaler'],
'ko':['플레이어 차단','이름 신고','차단한 플레이어는 순위표에 나타나지 않고 나를 친구로 추가할 수 없어요. 불쾌한 이름이면 신고해 주세요.','차단했어요','고마워요. 이 이름을 검토할게요. 이제 보이지 않아요.','차단한 플레이어','차단 해제','{0}: 차단 또는 신고'],
'ja':['プレイヤーをブロック','名前を報告','ブロックした相手はランキングに表示されず、あなたをフレンドに追加できません。不快な名前は報告してください。','ブロックしました','ありがとうございます。この名前を確認します。今後は表示されません。','ブロック中のプレイヤー','ブロック解除','{0}：ブロックまたは報告'],
'zh':['屏蔽玩家','举报名字','被屏蔽的玩家不会出现在你的排行榜中，也无法加你为好友。如果名字有冒犯性，请举报。','已屏蔽','谢谢。我们会审核这个名字，你不会再看到它。','已屏蔽的玩家','取消屏蔽','{0}：屏蔽或举报']}
def fix(s):
    def r(a,b,n=1):
        nonlocal s
        assert s.count(a)==n,(s.count(a),a[:90]); s=s.replace(a,b)
    r("h+=`<li${q.me?' class=\"me\"':''}>","h+=`<li${q.me?' class=\"me\"':` data-n=\"${safe(q.nick)}\" data-c=\"${q.cc}\" role=\"button\" tabindex=\"0\" aria-label=\"${safe(q.pos+'. '+bx(7,q.nick)+', '+nf(q.points))}\"`}>")
    r("  const tab=(e,f)=>{const b=e.target.closest('button');","  const BX="+json.dumps(BX,ensure_ascii=False)+""",bx=(i,n)=>BX[M.lang][i].replace('{0}',n);
  /* tocar num jogador da tabela: bloquear ou denunciar o nome */
  function other(n,c){const u=me();open_(`<span class="av big" style="background:${hue(n)}">${safe([...n][0].toUpperCase())}</span><h2>${safe(n)} ${flag(c)}</h2><p id="ot_">${bx(2)}</p><p class="er" id="fe" aria-live="polite"></p><button class="go" id="ob">${bx(0)}</button><button class="alt" id="or">${bx(1)}</button><button class="alt" id="nx">${t('close')}</button>`);
    const go=(b,f,i)=>b.onclick=()=>{wake();if(NET&&!u.nick){shut();edit();return}busy(b,async()=>{const r=NET?await rpc(f,{nm:n}):'ok';if(r!=='ok'){$('fe').textContent=t('oops');return}for(const k in memo)delete memo[k];M.fk=null;$('ob').hidden=$('or').hidden=true;$('ot_').textContent=bx(i);$('fe').textContent='';live(true)})};go($('ob'),'mute',3);go($('or'),'report',4)}
  async function shutout(){const e=$('mtd');if(!e||!NET||!me().nick)return;const L=await rpc('muted').catch(()=>[]);if(!e.isConnected||!Array.isArray(L))return;e.innerHTML=L.length?`<p class="tip">${bx(5)}</p><div class="fl">${L.map((n,i)=>`<div><i style="background:${hue(n)}">${safe([...n][0].toUpperCase())}</i><p><b>${safe(n)}</b></p><button data-i="${i}">${bx(6)}</button></div>`).join('')}</div>`:'';
    e.onclick=v=>{const b=v.target.closest('button');if(b)busy(b,async()=>{await rpc('mute',{nm:L[+b.dataset.i],yes:false});for(const k in memo)delete memo[k];await shutout()})}}
  $('bl').onclick=e=>{const l=e.target.closest('li[data-n]');if(l){wake();other(l.dataset.n,l.dataset.c)}};$('bl').onkeydown=e=>{if((e.key==='Enter'||e.key===' ')&&e.target.dataset.n){e.preventDefault();other(e.target.dataset.n,e.target.dataset.c)}};
  const tab=(e,f)=>{const b=e.target.closest('button');""")
    r("${self.Capacitor?' '+gt(15):''}</p>`);","${self.Capacitor?' '+gt(15):''}</p><div id=\"mtd\"></div>`);shutout();")
    r("#bl{list-style:none;","#bl li[data-n]{cursor:pointer}.av.big{width:64px;height:64px;font-size:30px;margin:0 auto 10px;display:grid;place-items:center;border-radius:50%;color:#0a2a33;font-weight:800}#bl{list-style:none;")
    return s
if __name__=='__main__':
    for f in FILES:
        s=open(f).read()
        try: open(f,'w').write(fix(s))
        except (AssertionError,ValueError) as e: print(f,repr(e)[:300])
