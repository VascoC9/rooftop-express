/* app: anúncios. Um a cada 3 jogos, nunca nos primeiros 10 níveis, e um vídeo opcional para continuar */
const ADS=(()=>{
  /* LOJA=true só na versão para a App Store; nos testes usam-se os anúncios de teste da Google, para a conta não ser suspensa */
  const LOJA=false,FULL=LOJA?'ca-app-pub-1489921809971325/9481178157':'ca-app-pub-3940256099942544/4411468910',GIFT=LOJA?'ca-app-pub-1489921809971325/8251856968':'ca-app-pub-3940256099942544/1712485313',EVERY=3,CALM=10;
  const TX={en:['Watch a video and carry on','Carry on with 1 life'],pt:['Ver um vídeo e continuar','Continuar com 1 vida'],es:['Ver un vídeo y continuar','Continuar con 1 vida'],fr:['Voir une vidéo et continuer','Continuer avec 1 vie'],ko:['동영상 보고 이어하기','목숨 1개로 이어하기'],ja:['動画を見て続ける','ライフ1で続ける'],zh:['看视频继续玩','用1条命继续']};
  const C_=self.Capacitor,on=!!C_?.nativePromise,call=(m,o={})=>C_.nativePromise('AdMob',m,o),hear=(e,f)=>C_.nativeCallback('AdMob','addListener',{eventName:e},f);
  const paid=()=>!!M.paid,ready={full:false,gift:false};let allowed=false,busy=false,won=false,end=null,choice=false,heard=false,why='';
  const PV={en:['Ad choices','Privacy'],pt:['Escolha dos anúncios','Privacidade'],es:['Elección de anuncios','Privacidad'],fr:['Choix des publicités','Confidentialité'],ko:['광고 선택','개인정보'],ja:['広告の選択','プライバシー'],zh:['广告选择','隐私']};
  const load=async k=>{if(!allowed||paid()&&k==='full'||ready[k])return;try{await call(k==='full'?'prepareInterstitial':'prepareRewardVideoAd',{adId:k==='full'?FULL:GIFT});ready[k]=true;if(k==='gift')offer()}catch{setTimeout(()=>load(k),60000)}};
  const done=()=>{const f=end;end=null;busy=false;ac?.resume?.();f?.()};
  /* mostra e só devolve o jogo quando o anúncio fecha */
  const play=(k,f)=>{busy=true;won=false;ready[k]=false;end=()=>{f(won);load(k)};ac?.suspend?.();call(k==='full'?'showInterstitial':'showRewardVideoAd').catch(()=>{if(end)done()})};
  /* consentimento (Europa): nunca aparece a meio de um jogo; nos testes finge-se que o iPhone simulado está na Europa */
  const ask=()=>call('requestConsentInfo',LOJA?{}:{debugGeography:+(localStorage.geo||1)}),calm=async()=>{while(S.mode!=='start')await new Promise(r=>setTimeout(r,1000))};
  async function ready_(c){choice=c.privacyOptionsRequirementStatus==='REQUIRED';legal();if(!c.canRequestAds){allowed=false;return}if(!allowed){await call('initialize',{maxAdContentRating:'General'});allowed=true}load('full');load('gift')}
  async function start(){if(!on)return;try{
    if(!heard){heard=true;for(const e of['interstitialAdDismissed','interstitialAdFailedToShow','onRewardedVideoAdDismissed','onRewardedVideoAdFailedToShow'])hear(e,()=>{if(end)done()});hear('onRewardedVideoAdReward',()=>won=true)}
    if(paid())return;let c=await ask();if(c.isConsentFormAvailable&&c.status==='REQUIRED'){await calm();c=await call('showConsentForm')}
    await ready_(c);why='ok'}catch(e){why=String(e?.message||e);setTimeout(start,60000)}}
  /* compra única para tirar os anúncios */
  const BUY={en:['Remove ads','One payment, for good. You can also carry on once per game without a video.','Restore purchase','Ads removed. Thank you!','Waiting for approval. The ads will go as soon as it is approved.','The purchase did not go through. Try again.','No purchase was found on this Apple Account.','Continue without videos or ads'],
    pt:['Tirar os anúncios','Pagas uma vez, para sempre. Também podes continuar uma vez por jogo sem ver o vídeo.','Restaurar compra','Sem anúncios. Obrigado!','À espera de aprovação. Os anúncios saem assim que for aprovada.','A compra não ficou concluída. Tenta outra vez.','Não há nenhuma compra nesta conta da Apple.','Continuar sem vídeos nem anúncios'],
    es:['Quitar los anuncios','Pagas una vez, para siempre. También puedes continuar una vez por partida sin ver el vídeo.','Restaurar compra','Sin anuncios. ¡Gracias!','Pendiente de aprobación. Los anuncios se quitarán en cuanto se apruebe.','La compra no se ha completado. Inténtalo de nuevo.','No hay ninguna compra en esta cuenta de Apple.','Continuar sin vídeos ni anuncios'],
    fr:['Supprimer les pubs','Un seul paiement, pour toujours. Tu peux aussi continuer une fois par partie sans vidéo.','Restaurer l’achat','Plus de pubs. Merci !','En attente d’approbation. Les pubs disparaîtront dès l’accord donné.','L’achat n’a pas abouti. Réessaie.','Aucun achat trouvé sur ce compte Apple.','Continuer sans vidéo ni pub'],
    ko:['광고 제거','한 번만 결제하면 영구 적용됩니다. 게임마다 한 번 동영상 없이 이어할 수도 있습니다.','구매 복원','광고가 제거되었습니다. 감사합니다!','승인을 기다리는 중입니다. 승인되면 광고가 사라집니다.','구매가 완료되지 않았습니다. 다시 시도하세요.','이 Apple 계정에 구매 내역이 없습니다.','동영상과 광고 없이 계속하기'],
    ja:['広告を消す','一度の支払いでずっと有効。1ゲームに1回、動画なしで続けることもできます。','購入を復元','広告なしになりました。ありがとう！','承認待ちです。承認されると広告が消えます。','購入が完了しませんでした。もう一度お試しください。','このAppleアカウントに購入履歴がありません。','動画も広告もなしで続ける'],
    zh:['移除广告','一次付费，永久有效。每局还可免看视频继续一次。','恢复购买','广告已移除，谢谢！','等待批准。批准后广告将消失。','购买未完成，请重试。','此 Apple 账户没有购买记录。','无视频无广告继续玩']};
  const shop=m=>C_.nativePromise('Compras',m,{}),bt=i=>(BUY[M.lang]||BUY.en)[i];let price='',said=0;
  const own=p=>{p=!!p;if(paid()===p)return;if(p)M.paid=true;else delete M.paid;keep();said=0;legal();offer();if(!p&&!allowed)start()};
  const cost=async()=>{if(price||paid())return;try{price=(await shop('preco')).preco||'';legal();offer()}catch{}};
  async function open_shop(){if(!on)return;C_.nativeCallback('Compras','addListener',{eventName:'mudou'},d=>own(d?.paid));try{own((await shop('estado')).paid)}catch{}cost()}
  const deal=async(m,b)=>{if(busy)return;busy=true;said=0;b.disabled=true;try{const z=await shop(m);if(m==='comprar'){if(z.fim==='ok')own(true);else if(z.fim==='espera')said=4}else if(z.paid)own(true);else said=6}catch(e){if(e?.code!=='cancel')said=5}b.disabled=false;busy=false;legal();offer()};
  function store(q){let d=$('by');if(!d){d=document.createElement('div');d.id='by'}q.append(d);d.innerHTML=paid()?`<p class="ok">✓ ${bt(3)}</p>`:price?`<button class="go y" id="bb">${bt(0)} · ${price}</button><p>${bt(1)}</p><button id="br">${bt(2)}</button><p role="status">${said?bt(said):''}</p>`:'';d.hidden=!d.innerHTML;
    if($('bb'))$('bb').onclick=()=>deal('comprar',$('bb'));if($('br'))$('br').onclick=()=>deal('restaurar',$('br'))}
  /* definições: privacidade e mudar a escolha dos anúncios */
  function legal(){const q=$('set');if(!on||!q)return;store(q);let d=$('pv');if(!d){d=document.createElement('div');d.id='pv'}q.append(d);const x=PV[M.lang]||PV.en;d.innerHTML=`${choice&&!paid()?`<button id="pa">${x[0]}</button>`:''}<a href="https://rooftop-express.netlify.app/privacidade.html${M.lang==='pt'?'':'#en'}" target="_blank" rel="noopener">${x[1]}</a>`;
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
  const send=BOARD.post;BOARD.post=()=>{if(can()&&!S.lvl&&!S.skip&&!S.sent&&S.score){const m=S.may?'may':'tour';if(!(M.out?.[m]?.p>=S.score&&!M.out[m].o))(M.out??={})[m]={p:S.score,s:Math.ceil(S.T)};keep()}else send()};
  const leave=()=>{if(S.mode==='over'&&!S.lvl&&!S.tut)send()};
  return{try_:()=>{if(allowed&&ready.full)play('full',()=>{});return JSON.stringify({allowed,...ready,choice,why})},legal,open_shop,cost,start,offer,count,between,leave,get busy(){return busy}}})();
{const s0=show,b0=begin,m0=mayhem,h0=menu;
show=m=>{const was=S.mode;s0(m);if((m==='over'||m==='won')&&was==='play')ADS.count();ADS.offer()};
begin=(l,...a)=>{ADS.leave();ADS.between(l,()=>b0(l,...a))};
mayhem=()=>{ADS.leave();ADS.between(0,m0)};
{const p0=profile;profile=()=>{p0();if(view==='set'){ADS.legal();ADS.cost()}}}
menu=()=>{if(ADS.busy)return;ADS.leave();h0()}}
ADS.open_shop().then(ADS.start);self.ADS_=ADS;
