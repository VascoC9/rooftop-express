/* app: anúncios. Um a cada 3 jogos, nunca nos primeiros 10 níveis, e um vídeo opcional para continuar */
const ADS=(()=>{
  /* a app diz se é a versão da App Store; nos testes usam-se os anúncios de teste da Google, para a conta não ser suspensa */
  let LOJA=false;const DROID=self.Capacitor?.getPlatform?.()==='android',APPID='6853532907',FULL=()=>DROID?LOJA?'ca-app-pub-1489921809971325/8682854389':'ca-app-pub-3940256099942544/1033173712':LOJA?'ca-app-pub-1489921809971325/9481178157':'ca-app-pub-3940256099942544/4411468910',GIFT=()=>DROID?LOJA?'ca-app-pub-1489921809971325/4116923413':'ca-app-pub-3940256099942544/5224354917':LOJA?'ca-app-pub-1489921809971325/8251856968':'ca-app-pub-3940256099942544/1712485313',EVERY=3,CALM=10;
  const TX={en:['Watch a video and carry on','Carry on with 1 life'],pt:['Ver um vídeo e continuar','Continuar com 1 vida'],es:['Ver un vídeo y continuar','Continuar con 1 vida'],fr:['Voir une vidéo et continuer','Continuer avec 1 vie'],ko:['동영상 보고 이어하기','목숨 1개로 이어하기'],ja:['動画を見て続ける','ライフ1で続ける'],zh:['看视频继续玩','用1条命继续']};
  const C_=self.Capacitor,on=!!C_?.nativePromise,call=(m,o={})=>C_.nativePromise('AdMob',m,o),hear=(e,f)=>C_.nativeCallback('AdMob','addListener',{eventName:e},f);
  const owned=()=>!!M.paid,gifted=()=>(M.adf||0)>Date.now(),paid=()=>owned()||gifted(),ready={full:false,gift:false};let allowed=false,busy=false,won=false,end=null,choice=false,heard=false,why='';
  const PV={en:['Ad choices','Privacy'],pt:['Escolha dos anúncios','Privacidade'],es:['Elección de anuncios','Privacidad'],fr:['Choix des publicités','Confidentialité'],ko:['광고 선택','개인정보'],ja:['広告の選択','プライバシー'],zh:['广告选择','隐私']};
  const load=async k=>{if(!allowed||paid()&&k==='full'||ready[k])return;try{await call(k==='full'?'prepareInterstitial':'prepareRewardVideoAd',{adId:k==='full'?FULL():GIFT(),npa:true});ready[k]=true;if(k==='gift')offer()}catch{setTimeout(()=>load(k),60000)}};
  const done=()=>{const f=end;end=null;busy=false;ac?.resume?.();f?.()};
  /* mostra e só devolve o jogo quando o anúncio fecha */
  const play=(k,f)=>{busy=true;won=false;ready[k]=false;end=()=>{f(won);load(k)};ac?.suspend?.();call(k==='full'?'showInterstitial':'showRewardVideoAd').catch(()=>{if(end)done()})};
  /* consentimento (Europa): nunca aparece a meio de um jogo; nos testes finge-se que o iPhone simulado está na Europa */
  const ask=()=>call('requestConsentInfo',LOJA?{}:{debugGeography:+(localStorage.geo||1)}),calm=async()=>{while(S.mode!=='start')await new Promise(r=>setTimeout(r,1000))};
  async function ready_(c){choice=c.privacyOptionsRequirementStatus==='REQUIRED';legal();if(!c.canRequestAds){allowed=false;return}if(!allowed){await call('initialize',{maxAdContentRating:'General'});allowed=true}load('full');load('gift')}
  let going=true;const ensure=()=>{if(on&&!paid()&&!allowed&&!going)start()};
  async function start(){if(!on)return;going=true;try{
    if(!heard){heard=true;for(const e of['interstitialAdDismissed','interstitialAdFailedToShow','onRewardedVideoAdDismissed','onRewardedVideoAdFailedToShow'])hear(e,()=>{if(end)done()});hear('onRewardedVideoAdReward',()=>won=true)}
    if(paid()){going=false;return}let c=await ask();if(c.isConsentFormAvailable&&c.status==='REQUIRED'){await calm();c=await call('showConsentForm')}
    await ready_(c);why='ok';going=false}catch(e){why=String(e?.message||e);setTimeout(start,60000)}}
  /* compra única para tirar os anúncios */
  const BUY={en:['Remove ads','One payment, for good. You can also carry on once per game without a video.','Restore purchase','Ads removed. Thank you!','Waiting for approval. The ads will go as soon as it is approved.','The purchase did not go through. Try again.','No purchase was found on this Apple Account.','Continue without videos or ads'],
    pt:['Tirar os anúncios','Pagas uma vez, para sempre. Também podes continuar uma vez por jogo sem ver o vídeo.','Restaurar compra','Sem anúncios. Obrigado!','À espera de aprovação. Os anúncios saem assim que for aprovada.','A compra não ficou concluída. Tenta outra vez.','Não há nenhuma compra nesta conta da Apple.','Continuar sem vídeos nem anúncios'],
    es:['Quitar los anuncios','Pagas una vez, para siempre. También puedes continuar una vez por partida sin ver el vídeo.','Restaurar compra','Sin anuncios. ¡Gracias!','Pendiente de aprobación. Los anuncios se quitarán en cuanto se apruebe.','La compra no se ha completado. Inténtalo de nuevo.','No hay ninguna compra en esta cuenta de Apple.','Continuar sin vídeos ni anuncios'],
    fr:['Supprimer les pubs','Un seul paiement, pour toujours. Tu peux aussi continuer une fois par partie sans vidéo.','Restaurer l’achat','Plus de pubs. Merci !','En attente d’approbation. Les pubs disparaîtront dès l’accord donné.','L’achat n’a pas abouti. Réessaie.','Aucun achat trouvé sur ce compte Apple.','Continuer sans vidéo ni pub'],
    ko:['광고 제거','한 번만 결제하면 영구 적용됩니다. 게임마다 한 번 동영상 없이 이어할 수도 있습니다.','구매 복원','광고가 제거되었습니다. 감사합니다!','승인을 기다리는 중입니다. 승인되면 광고가 사라집니다.','구매가 완료되지 않았습니다. 다시 시도하세요.','이 Apple 계정에 구매 내역이 없습니다.','동영상과 광고 없이 계속하기'],
    ja:['広告を消す','一度の支払いでずっと有効。1ゲームに1回、動画なしで続けることもできます。','購入を復元','広告なしになりました。ありがとう！','承認待ちです。承認されると広告が消えます。','購入が完了しませんでした。もう一度お試しください。','このAppleアカウントに購入履歴がありません。','動画も広告もなしで続ける'],
    zh:['移除广告','一次付费，永久有效。每局还可免看视频继续一次。','恢复购买','广告已移除，谢谢！','等待批准。批准后广告将消失。','购买未完成，请重试。','此 Apple 账户没有购买记录。','无视频无广告继续玩']};
  const shop=m=>C_.nativePromise('Compras',m,{}),bt=i=>{const x=(BUY[M.lang]||BUY.en)[i];return DROID?x.replace('Apple','Google'):x};let price='',said=0;
  /* a compra é da conta do jogo (vai no progresso guardado). own = a loja deste telemóvel confirmou-a; só nesse caso, ou sem conta, um reembolso a tira */
  self.SHOP=()=>setTimeout(()=>{said=0;legal();offer();ensure()});
  const own=(p,asked)=>{if(p){if(asked)delete M.po;else if(M.po&&!M.paid)return;M.own=1;if(!M.paid){M.paid=true;M.goo&&BOARD.back()}}else{if(!M.paid||M.goo&&!M.own)return;delete M.paid;delete M.own;if(M.goo){M.rv=1;BOARD.back()}}delete(p?M:{}).rv;keep();SHOP()};
  const cost=async()=>{if(price||owned())return;try{price=(await shop('preco')).preco||'';legal();offer()}catch{}};
  /* versão nova do jogo: dizer que esta arrancou bem e procurar a próxima */
  async function hello(){if(!on)return;try{const z=await C_.nativePromise('Novidades','estado',{});LOJA=z.loja===true;self.TESTER=!LOJA;self.VER=z.build+' · '+z.n;setTimeout(()=>C_.nativePromise('Novidades','pronto',{}).catch(()=>{}),4000);if(view==='set')profile()}catch{}}
  async function open_shop(){await hello();if(!on)return;C_.nativeCallback('Compras','addListener',{eventName:'mudou'},d=>own(d?.paid));try{own((await shop('estado')).paid)}catch{}cost()}
  const deal=async(m,b)=>{if(busy)return;busy=true;said=0;b.disabled=true;try{const z=await shop(m);if(m==='comprar'){if(z.fim==='ok')own(true,1);else if(z.fim==='espera'){delete M.po;keep();said=4}}else if(z.paid)own(true,1);else said=6}catch(e){if(e?.code!=='cancel')said=5}b.disabled=false;busy=false;legal();offer()};
  function store(q){let d=$('by');if(!d){d=document.createElement('div');d.id='by'}q.append(d);d.innerHTML=owned()?`<p class="ok">✓ ${bt(3)}</p>`:`${gifted()?`<p class="ok">✓ ${iv(4,till())}</p>`:''}${price?`<button class="go y" id="bb">${bt(0)} · ${price}</button><p>${bt(1)}</p><button id="br">${bt(2)}</button><p role="status">${said?bt(said):''}</p>`:''}<button class="go" id="bv">🎁 ${askf()}</button>`;if($('bv'))$('bv').onclick=pals;
    if($('bb'))$('bb').onclick=()=>deal('comprar',$('bb'));if($('br'))$('br').onclick=()=>deal('restaurar',$('br'))}
  /* convites: quem traz um amigo novo ganha dias sem anúncios quando ele chega ao nível 5; as contas são feitas no servidor */
  const LINK=()=>LOJA&&DROID?'https://play.google.com/store/apps/details?id=com.vascocanica.rooftopexpress':LOJA?'https://apps.apple.com/app/id'+APPID:'https://rooftop-express.netlify.app';
  const INV={en:['Bring a new friend. When they finish 5 levels, you get 5 days without ads. Each extra friend gives you 2 more days, up to 14 a month.','Your friend made it!','{0} days without ads','Good company','No ads until {0}','Come play Rooftop Express with me!\n{1}\nThen add me with my friend code: {0}','Bring a new friend who finishes 5 levels. It doesn’t count towards Platinum.'],
    pt:['Traz um amigo novo. Quando ele acabar 5 níveis, ganhas 5 dias sem anúncios. Cada amigo a mais dá-te 2 dias, até 14 por mês.','O teu amigo chegou lá!','{0} dias sem anúncios','Bem acompanhado','Sem anúncios até {0}','Joga Rooftop Express comigo!\n{1}\nDepois adiciona-me com o meu código de amigo: {0}','Traz um amigo novo que acabe 5 níveis. Não conta para a Platina.'],
    es:['Trae a un amigo nuevo. Cuando termine 5 niveles, ganas 5 días sin anuncios. Cada amigo más te da 2 días, hasta 14 al mes.','¡Tu amigo lo ha logrado!','{0} días sin anuncios','Bien acompañado','Sin anuncios hasta el {0}','¡Juega a Rooftop Express conmigo!\n{1}\nLuego añádeme con mi código de amigo: {0}','Trae a un amigo nuevo que termine 5 niveles. No cuenta para el Platino.'],
    fr:['Invite un nouvel ami. Quand il termine 5 niveaux, tu gagnes 5 jours sans pub. Chaque ami de plus te donne 2 jours, jusqu’à 14 par mois.','Ton ami a réussi !','{0} jours sans pub','En bonne compagnie','Sans pub jusqu’au {0}','Joue à Rooftop Express avec moi !\n{1}\nEnsuite, ajoute-moi avec mon code ami : {0}','Invite un nouvel ami qui termine 5 niveaux. Ne compte pas pour le Platine.'],
    ko:['새 친구를 초대하세요. 친구가 레벨 5개를 완료하면 5일 동안 광고가 사라집니다. 친구가 늘 때마다 2일씩, 한 달에 최대 14일까지 받을 수 있습니다.','친구가 해냈어요!','{0}일 동안 광고 없음','좋은 친구','{0}까지 광고 없음','나와 함께 Rooftop Express를 플레이해요!\n{1}\n설치한 뒤 내 친구 코드를 추가해 주세요: {0}','레벨 5개를 완료하는 새 친구를 초대하세요. 플래티넘에는 포함되지 않습니다.'],
    ja:['新しい友だちを招待しよう。友だちが5レベルをクリアすると、5日間広告なしに。さらに1人増えるごとに2日、月に最大14日まで。','友だちが達成！','{0}日間広告なし','よき仲間','{0}まで広告なし','いっしょに Rooftop Express で遊ぼう！\n{1}\nそのあと、フレンドコードで追加してね：{0}','5レベルをクリアする新しい友だちを招待する。プラチナには含まれません。'],
    zh:['邀请一位新朋友。对方完成5关后，你可享5天无广告。每多一位朋友再加2天，每月最多14天。','你的朋友做到了！','{0}天无广告','有朋相伴','无广告至{0}','来和我一起玩 Rooftop Express！\n{1}\n然后用我的好友码添加我：{0}','邀请一位完成5关的新朋友。不计入白金奖杯。']};
  const ASK={"en": "Bring a friend: 5 days without ads", "pt": "Traz um amigo: 5 dias sem anúncios", "es": "Trae a un amigo: 5 días sin anuncios", "fr": "Invite un ami : 5 jours sans pub", "ko": "친구 초대: 5일 동안 광고 없음", "ja": "友だちを招待：5日間広告なし", "zh": "邀请好友：5天无广告"},askf=()=>(ASK[M.lang]||ASK.en).replace('5',M.inv?2:5);
  const iv=(i,...a)=>(INV[M.lang]||INV.en)[i].replace(/\{(\d)\}/g,(_,k)=>a[k]),till=()=>new Date(M.adf).toLocaleDateString(M.lang==='zh'?'zh-CN':M.lang,{day:'numeric',month:'long'});
  self.IVD=n=>iv(2,n);self.ONLIVE=z=>{const was=M.invd,add=z.days-(was??z.days);M.adf=z.secs?Date.now()+z.secs*1000:0;M.inv=z.friends;M.invd=z.days;keep();if(add>0){toasts.push([10,iv(1),owned()?BOARD.px(6):iv(2,add)]);toast()}award();legal();offer();ensure()};
  const why_=()=>owned()?t('codep'):iv(0),tease=()=>!on||paid()?'':`<small>${askf()}</small>`,pals=()=>{wake();view='fri';home();$('start').scrollTop=0};
  const hint=()=>{if(on&&!M.hf&&!paid()&&!M.inv&&CITY.reduce((q,_,i)=>q+either(i),0)>=8){M.hf=1;keep();toasts.push([10,BOARD.px(0),askf()]);toast()}};
  const invite=code=>iv(5,code,LINK());
  /* definições: privacidade e mudar a escolha dos anúncios */
  function legal(){const q=$('set');if(!on||!q)return;store(q);let d=$('pv');if(!d){d=document.createElement('div');d.id='pv'}q.append(d);const x=PV[M.lang]||PV.en;d.innerHTML=`${choice&&!paid()?`<button id="pa">${x[0]}</button>`:''}<a href="https://rooftop-express-2o4.pages.dev/privacidade.html${M.lang==='pt'?'':'#en'}" target="_blank" rel="noopener">${x[1]}</a>`;
    if($('pa'))$('pa').onclick=async()=>{const b=$('pa');b.disabled=true;try{await call('showPrivacyOptionsForm');ready.full=ready.gift=false;await ready_(await ask())}catch{}if($('pa'))$('pa').disabled=false}}
  /* continuar: uma vez por jogo; quem pagou não vê vídeo */
  const can=()=>on&&S.mode==='over'&&!S.tut&&!S.back&&(paid()||ready.gift);
  function offer(){const b=$('mad');b.hidden=!can();if(!b.hidden)b.innerHTML=`<span>${(TX[M.lang]||TX.en)[paid()?1:0]}</span><small>+1 ${HEART}</small>`;sell()}
  /* ao perder: também se pode pagar logo para tirar os anúncios (e continuar já, sem vídeo) */
  function sell(){const b=$('mb'),ok=on&&S.mode==='over'&&!S.tut&&!paid()&&!!price;b.hidden=!ok;$('mbs').hidden=!ok||!said;if(!ok)return;b.innerHTML=`${bt(S.back?0:7)} · ${price}`;$('mbs').textContent=said?bt(said):'';b.onclick=()=>deal('comprar',b)}
  function again(){S.back=true;S.lives=1;S.fl=[];S.wait=1;fx=[];hud();show('play')}
  $('mad').onclick=()=>{if(busy||!can())return;wake();if(paid()){again();return}play('gift',ok=>{if(ok&&S.mode==='over')again();else offer()})};
  /* entre jogos */
  let n=0;const count=()=>{if(!S.tut&&!(S.lvl&&S.lvl<=CALM))n++};
  const between=(l,f)=>{if(busy)return;if(!on||paid()||n<EVERY||(l&&l<=CALM)||!ready.full){f();return}n=0;play('full',f)};
  /* a pontuação fica guardada e só segue quando se sai do ecrã final, para contar o jogo inteiro */
  const send=BOARD.post;BOARD.post=()=>{if(can()&&!S.lvl&&!S.skip&&!S.sent&&S.score)stash();else send()};
  const leave=()=>{if(S.mode==='over'&&!S.lvl&&!S.tut)send()};
  return{iv,invite,why_,tease,hint,ensure,try_:()=>{if(allowed&&ready.full)play('full',()=>{});return JSON.stringify({allowed,...ready,choice,why})},legal,open_shop,cost,start,offer,count,between,leave,get busy(){return busy}}})();
{const s0=show,b0=begin,m0=mayhem,d0=daily,h0=menu;
show=m=>{const was=S.mode;s0(m);if(m==='start'||m==='won'){ADS.ensure();if(m==='won')ADS.hint()}if((m==='over'||m==='won')&&was==='play')ADS.count();ADS.offer()};
begin=(l,...a)=>{ADS.leave();ADS.between(l,()=>b0(l,...a))};
mayhem=()=>{ADS.leave();ADS.between(0,m0)};
daily=()=>{ADS.leave();ADS.between(0,d0)};
{const p0=profile;profile=()=>{p0();if(view==='set'){ADS.legal();ADS.cost()}}}
menu=()=>{if(ADS.busy)return;ADS.leave();h0()}}
ADS.open_shop().then(ADS.start);self.ADS_=ADS;
/* botão de voltar do Android: fecha o que estiver aberto, pausa o jogo ou recua uma página; no menu principal devolve false e sai */
self.VOLTAR=()=>{if(ADS.busy)return true;const up=k=>!$(k).hidden;if(up('crd'))BOARD.shut();else if(up('case'))$('kx').click();else if(up('opt'))$('oclose').click();else if(S.mode==='play')show('pause');else if(S.mode==='pause')$('mgo').click();else if(S.mode!=='start')menu();else if(view==='home')return false;else if(!$('back').hidden)$('back').click();else{view='home';home()}return true};

