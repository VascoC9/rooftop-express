# fundo que se cura sozinho, dias seguidos no desafio, amigos pelo nome, botões com cor. Corre depois da v42
import json,re
from v35 import FILES
G=dict(
en=['Day {0} of 7','Play the challenge every day. On the 7th day in a row you get 1 day without ads. Miss a day and you start again.','Play the challenge every day and make it 7 in a row. Miss a day and you start again.','7 days in a row!','You’ve won 1 day without ads. Tomorrow a new run begins.','Well done! Tomorrow a new run begins.','{0} of 7 days in a row','Friend’s code or name','Nobody found with that code or name.','Request sent. You’ll be friends once {0} accepts.','{0} wants to be your friend','Accept','Decline','You’ve won 1 day without ads!','RX-000000 or name','A new player who does this gets 1 day without ads.'],
pt=['Dia {0} de 7','Joga o desafio todos os dias. Ao 7.º dia seguido ganhas 1 dia sem anúncios. Se falhares um dia, voltas ao início.','Joga o desafio todos os dias e completa 7 seguidos. Se falhares um dia, voltas ao início.','7 dias seguidos!','Ganhaste 1 dia sem anúncios. Amanhã começa uma nova série.','Parabéns! Amanhã começa uma nova série.','{0} de 7 dias seguidos','Código ou nome do amigo','Não encontrei ninguém com esse código ou nome.','Pedido enviado. Ficam amigos quando {0} aceitar.','{0} quer ser teu amigo','Aceitar','Recusar','Ganhaste 1 dia sem anúncios!','RX-000000 ou nome','Se for um jogador novo, ganha 1 dia sem anúncios.'],
es=['Día {0} de 7','Juega el desafío todos los días. Al 7.º día seguido ganas 1 día sin anuncios. Si fallas un día, vuelves a empezar.','Juega el desafío todos los días y completa 7 seguidos. Si fallas un día, vuelves a empezar.','¡7 días seguidos!','Has ganado 1 día sin anuncios. Mañana empieza una nueva racha.','¡Enhorabuena! Mañana empieza una nueva racha.','{0} de 7 días seguidos','Código o nombre del amigo','No hay nadie con ese código o nombre.','Solicitud enviada. Seréis amigos cuando {0} acepte.','{0} quiere ser tu amigo','Aceptar','Rechazar','¡Has ganado 1 día sin anuncios!','RX-000000 o nombre','Si es un jugador nuevo, gana 1 día sin anuncios.'],
fr=['Jour {0} sur 7','Joue le défi chaque jour. Au 7e jour d’affilée, tu gagnes 1 jour sans pub. Si tu rates un jour, tu recommences.','Joue le défi chaque jour, 7 fois d’affilée. Si tu rates un jour, tu recommences.','7 jours d’affilée !','Tu as gagné 1 jour sans pub. Une nouvelle série commence demain.','Bravo ! Une nouvelle série commence demain.','{0} jours sur 7 d’affilée','Code ou nom de l’ami','Personne avec ce code ou ce nom.','Demande envoyée. Vous serez amis quand {0} acceptera.','{0} veut devenir ton ami','Accepter','Refuser','Tu as gagné 1 jour sans pub !','RX-000000 ou nom','Un nouveau joueur gagne ainsi 1 jour sans pub.'],
ko=['7일 중 {0}일째','매일 도전을 플레이하세요. 7일 연속이면 하루 동안 광고가 없어요. 하루라도 빠지면 처음부터 다시 시작해요.','매일 도전을 플레이해 7일 연속을 채워 보세요. 하루라도 빠지면 처음부터예요.','7일 연속 달성!','하루 동안 광고가 없어요. 내일 새로운 연속 기록이 시작돼요.','축하해요! 내일 새로운 연속 기록이 시작돼요.','연속 {0}/7일','친구 코드 또는 이름','그 코드나 이름의 플레이어가 없어요.','요청을 보냈어요. {0} 님이 수락하면 친구가 돼요.','{0} 님이 친구가 되고 싶어 해요','수락','거절','하루 광고 없음 획득!','RX-000000 또는 이름','새 플레이어라면 하루 동안 광고가 없어요.'],
ja=['7日中{0}日目','毎日チャレンジを遊ぼう。7日連続で1日広告なし。1日でも休むと最初から。','毎日チャレンジを遊んで7日連続をめざそう。1日でも休むと最初から。','7日連続達成！','1日広告なしをゲット。明日から新しい記録が始まるよ。','おめでとう！明日から新しい記録が始まるよ。','連続{0}/7日','フレンドのコードか名前','そのコードや名前の人は見つかりません。','申請を送りました。{0}さんが承認するとフレンドになります。','{0}さんからフレンド申請','承認','拒否','1日広告なしをゲット！','RX-000000 か名前','新しいプレイヤーなら1日広告なしになります。'],
zh=['第 {0} 天，共 7 天','每天来玩挑战，连续 7 天可获得 1 天无广告。漏掉一天就要重新开始。','每天来玩挑战，连续完成 7 天。漏掉一天就要重新开始。','连续 7 天！','你获得了 1 天无广告。明天开始新的一轮。','恭喜！明天开始新的一轮。','连续 {0}/7 天','好友代码或名字','没有找到这个代码或名字的玩家。','已发送请求，{0} 接受后你们就是好友了。','{0} 想加你为好友','接受','拒绝','你获得了 1 天无广告！','RX-000000 或名字','新玩家可获得 1 天无广告。'])
BR={'Every 5 parcels restore a lost life. ':'','Cada 5 encomendas repõem uma vida perdida. ':'','Cada 5 paquetes devuelven una vida perdida. ':'','5 colis rendent une vie perdue. ':'','소포 5개마다 잃은 생명 1개를 되찾아요. ':'','5個で失ったライフが1つ戻るよ。':'','每 5 个包裹恢复一条失去的命。蒙面':'蒙面'}
def fix(s):
    def r(a,b,n=1):
        nonlocal s
        assert s.count(a)==n,(s.count(a),a[:90]); s=s.replace(a,b)
    # ---------- o desenho nunca para e cura-se se o telemóvel lhe tirar a memória
    r("function frame(ms){if(S.mode==='start'&&view==='globe')","let bad=0,ill=0,healT=0;\nfunction frame(ms){requestAnimationFrame(frame);try{tick(ms);bad=0}catch(e){if(++bad===20){console.error(e);heal();bad=0}}}\nfunction tick(ms){if(S.mode==='start'&&view==='globe')")
    r("fx=fx.filter(p=>p.l>0)}paint();requestAnimationFrame(frame)}","fx=fx.filter(p=>p.l>0)}if(prev&&fade<=0){if(prev!==city)prev.width=0;prev=null}paint();if(ms-healT>2000){healT=ms;blank()?heal():ill=0;if(S.mode==='start'){const e=$('start'),o=e.scrollHeight>e.clientHeight+1?'auto':'hidden';if(e.style.overflowY!==o)e.style.overflowY=o}}}\n"
"const probe=document.createElement('canvas').getContext('2d',{willReadFrequently:true});\n"
"/* o desenho enche sempre o ecrã: se um ponto estiver transparente, o telemóvel apagou-o */\n"
"function blank(){if(document.hidden||!cv.width)return false;probe.clearRect(0,0,1,1);probe.drawImage(cv,4,4,2,2,0,0,1,1);return probe.getImageData(0,0,1,1).data[3]===0}\n"
"function heal(){ill++;if(ill>2&&S.mode==='start'){let q=0;try{q=+sessionStorage.heal||0}catch{}if(Date.now()-q>30000){try{sessionStorage.heal=Date.now()}catch{}location.reload();return}}const a=cv.width,b=cv.height;cv.width=cv.height=1;cv.width=a;cv.height=b;TW=null;prev=null;fade=0;try{build()}catch{}}\n"
"document.addEventListener('visibilitychange',()=>{if(!document.hidden)healT=0});cv.addEventListener('contextrestored',()=>{healT=0})")
    r("base=sheet();const c=base.getContext('2d')","if(base)base.width=0;base=sheet();const c=base.getContext('2d')")
    r("  city=sheet();const c=city.getContext('2d')","  if(city&&city!==prev)city.width=0;city=sheet();const c=city.getContext('2d')")
    r("function roam(){prev=","function roam(){if(prev&&prev!==city)prev.width=0;prev=")
    # ---------- cores e textos
    s=s.replace('#ff6a50','#f8483c')
    for a,b in BR.items(): r(a,b)
    r(".go.g{background:var(--deep)","#tabs .go.b{background:#2a7394;box-shadow:0 5px 0 #17465c}#tabs .go.n{background:#2c7a55;box-shadow:0 5px 0 #184a33}.go.g{background:var(--deep)")
    r("${['y','g','g','v'][i]}","${['y','b','n','v'][i]}")
    r("#tabs #dly{grid-column:1/-1;display:flex;align-items:center;gap:13px;text-align:left;","#tabs #dly{grid-column:1/-1;position:relative;display:flex;align-items:center;justify-content:center;text-align:center;")
    r("#dly .cal{flex:none;","#dly .cal{position:absolute;left:16px;top:50%;transform:translateY(-50%);")
    r("padding:6px 16px;border-radius:24px;font-size:20px","padding:6px 64px;border-radius:24px;font-size:20px")
    # Caos: pode começar com qualquer regra
    r("first?p.filter(k=>['gifts','siesta','smoke','ravens','swap'].includes(k)):p)","p)")
    # em Faro o lento é laranja
    for a,b in (('Colours help: red is slow, blue is fast.','Colours help: orange and red are slow, blue is fast.'),('A cor ajuda: vermelho é lento, azul é rápido.','A cor ajuda: laranja e vermelho são lentos, azul é rápido.'),('El color ayuda: rojo es lento, azul es rápido.','El color ayuda: naranja y rojo son lentos, azul es rápido.'),('La couleur aide : rouge lent, bleu rapide.','La couleur aide : orange et rouge lents, bleu rapide.'),('빨간색은 느리고 파란색은 빨라요.','주황과 빨강은 느리고 파랑은 빨라요.'),('色がヒント：赤は遅く、青は速い。','色がヒント：オレンジと赤は遅く、青は速い。'),('看颜色：红色慢，蓝色快。','看颜色：橙色和红色慢，蓝色快。')): r(a,b)
    # ---------- dias seguidos
    r("/* guarda a pontuação para enviar */","const GT="+json.dumps(G,ensure_ascii=False)+""",gt=(i,n)=>GT[M.lang][i].replace('{0}',n),noAds=()=>!!self.Capacitor?.nativePromise&&!M.paid;
const dayBefore=(d,n=1)=>new Date(Date.parse(d)-n*864e5).toISOString().slice(0,10),run_=()=>M.sk&&M.sk.d>=dayBefore(today())?(M.sk.n-1)%7+1:0,pips=n=>`<div class="pips" aria-hidden="true">${[1,2,3,4,5,6,7].map(i=>`<i class="${i<=n?'on':''}">${i}</i>`).join('')}</div>`;
/* primeira vez que joga o desafio neste dia: mostra em que dia vai */
function streak(){if(!S.day||!S.score||(M.sk&&M.sk.d>=S.day))return;M.sk={n:M.sk?.d===dayBefore(S.day)?M.sk.n+1:1,d:S.day};const n=(M.sk.n-1)%7+1;if(n===7&&noAds()&&!M.pl?.nick)M.adf=Math.max(M.adf||0,Date.now())+864e5;keep();
  setTimeout(()=>{if(!$('crd').hidden)return;BOARD.open(`<h2>${n===7?gt(3):gt(0,n)}</h2>${pips(n)}<p>${n===7?gt(noAds()?4:5):gt(noAds()?1:2)}</p><button class="go" id="nx">${t('close')}</button>`);if(n===7){[0,2,4,7].forEach((q,i)=>bell(SCALE[q%SCALE.length],i*.12))}},calm?0:900);if(n===7)setTimeout(()=>BOARD.live(true),6000)}
/* guarda a pontuação para enviar */""")
    r("{const s0=show;show=m=>{s0(m);","{const s0=show;show=m=>{s0(m);if(m==='over')streak();")
    r("<small>${dayBest()?dt(3)+': '+dayBest():dt(4)}</small>","<small>${run_()?gt(6,run_()):dt(4)}</small>")
    r("$('td').textContent=dt(2);$('tl').innerHTML=`<div class=\"dr\">","$('td').textContent=dt(2);$('tl').innerHTML=`<div class=\"wk\">${pips(run_())}<p>${gt(noAds()?1:2)}</p></div><div class=\"dr\">")
    r("return{pick:k=>{kind=k},","return{open:open_,pick:k=>{kind=k},")
    # ---------- amigos pelo nome
    r("<label>${t('fcode')}<input id=\"fc\" maxlength=\"9\" autocomplete=\"off\" autocapitalize=\"characters\" spellcheck=\"false\" placeholder=\"RX-000000\">","<label>${gt(7)}<input id=\"fc\" maxlength=\"14\" autocomplete=\"off\" autocapitalize=\"off\" autocorrect=\"off\" spellcheck=\"false\" placeholder=\"${gt(14)}\">")
    r("<p class=\"tip\">${px(13)}</p>`)","<p class=\"tip\">${px(13)}${self.Capacitor?' '+gt(15):''}</p>`)")
    r("<input id=\"fq\" type=\"search\" autocomplete=\"off\" hidden>","<div id=\"fk\"></div><input id=\"fq\" type=\"search\" autocomplete=\"off\" hidden>")
    i=s.index("const v=$('fc').value.trim().toUpperCase()");j=s.index("return}(M.fk??=[]).push('RX-'+v);await live(true)}",i);k=j+len("return}(M.fk??=[]).push('RX-'+v);await live(true)}")
    s=s[:i]+"""const raw=$('fc').value.trim(),v=raw.toUpperCase().replace(/^RX-?/,''),say_=(x,ok)=>{$('fe').className=ok?'er ok':'er';$('fe').textContent=x};if(raw.length<2||'RX-'+v===code||key(raw)===key(me().nick||'')){say_(gt(8));return}const same=q=>q.code==='RX-'+v||key(q.nick)===key(raw),had=NET&&(M.fl||[]).find(same);if(had){say_(px(2,had.nick));return}if(NET){const r=await rpc('add_friend',{cd:raw});if(r==='asked'){$('fc').value='';say_(gt(9,raw),true);return}if(r!=='ok'){say_(r==='full'?px(8):r==='badcode'||r==='self'?gt(8):t('net'));return}M.fk=null;await live(true)}"""+s[k:]
    r("const q=NET?(M.fl||[]).find(q=>q.code==='RX-'+v):{nick:PALS[3+u.fr]};","const q=NET?(M.fl||[]).find(same):{nick:PALS[3+u.fr]};")
    r("const pals_=()=>{const u=me(),","""const asks_=()=>{const e=$('fk');if(!e)return;e.innerHTML=(M.asks||[]).map((n,i)=>`<div class="ask"><b>${safe(gt(10,n))}</b><span><button data-y="1" data-i="${i}">${gt(11)}</button><button data-i="${i}">${gt(12)}</button></span></div>`).join('');e.onclick=v=>{const b=v.target.closest('button');if(b)busy(b,async()=>{await rpc('answer_friend',{nm:M.asks[+b.dataset.i],yes:!!b.dataset.y});if(b.dataset.y)M.fk=null;await live(true);asks_()})}};
  const pals_=()=>{asks_();const u=me(),""")
    r("keep();self.ONLIVE?.(z);","""if(z.sd&&(!M.sk||z.sd>M.sk.d||(z.sd===M.sk.d&&z.st>M.sk.n)))M.sk={n:z.st,d:z.sd};
      for(const n of z.asks||[])if(!(M.asks||[]).includes(n)){toasts.push([9,px(0),safe(gt(10,n))]);toast();if(view!=='fri'){M.nf=1;if(S.mode==='start')navbar()}}M.asks=z.asks||[];
      const a0=M.adf||0,i0=M.invd;keep();self.ONLIVE?.(z);if(i0!==undefined&&z.days===i0&&(M.adf||0)>Math.max(a0,Date.now())+7e7&&noAds()&&!(M.sk?.d===today()&&M.sk.n%7===0)){toasts.push([10,px(0),gt(13)]);toast()}""")
    r("</style>\n<section id=\"start\"",""".pips{display:grid;grid-template-columns:repeat(7,minmax(0,1fr));gap:6px;margin:12px auto;max-width:300px}.pips i{aspect-ratio:1;border-radius:50%;display:grid;place-items:center;font:700 15px/1 var(--body);background:#ffffff14;color:#cfe0e3}.pips i.on{background:var(--sun);color:#0a2a33}.pips i:last-child{box-shadow:0 0 0 2px var(--sun)}#ci p:has(+#nx){margin:0 0 14px}
#tl .wk{margin:2px 0 14px;padding-bottom:12px;border-bottom:1px solid #ffffff1f}#tl .wk p{font-size:14px;line-height:1.35;color:#cfe0e3}
#fri .ask{padding:10px 0 12px;border-bottom:1px solid #ffffff1f;font-size:16px}#fri .ask b{display:block;overflow-wrap:anywhere}#fri .ask span{display:grid;grid-template-columns:1fr 1fr;gap:10px;margin-top:8px}#fri .ask button{min-height:44px;border-radius:14px;background:#ffffff1f;color:var(--ink);font:700 16px/1 var(--body)}#fri .ask button[data-y]{background:var(--sun);color:#0a2a33}
</style>\n<section id="start\"""")
    return s
if __name__=='__main__':
    for f in FILES:
        s=open(f).read()
        try: open(f,'w').write(fix(s))
        except (AssertionError,ValueError) as e: print(f,repr(e)[:300])
