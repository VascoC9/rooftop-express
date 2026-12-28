/* app: anúncios. Um a cada 3 jogos, nunca nos primeiros 10 níveis, e um vídeo opcional para continuar */
const ADS=(()=>{
  /* LOJA=true só na versão para a App Store; nos testes usam-se os anúncios de teste da Google, para a conta não ser suspensa */
  const LOJA=false,FULL=LOJA?'ca-app-pub-1489921809971325/9481178157':'ca-app-pub-3940256099942544/4411468910',GIFT=LOJA?'ca-app-pub-1489921809971325/8251856968':'ca-app-pub-3940256099942544/1712485313',EVERY=3,CALM=10;
  const TX={en:['Watch a video and carry on','Carry on with 1 life'],pt:['Ver um vídeo e continuar','Continuar com 1 vida'],es:['Ver un vídeo y continuar','Continuar con 1 vida'],fr:['Voir une vidéo et continuer','Continuer avec 1 vie'],ko:['동영상 보고 이어하기','목숨 1개로 이어하기'],ja:['動画を見て続ける','ライフ1で続ける'],zh:['看视频继续玩','用1条命继续']};
  const C_=self.Capacitor,on=!!C_?.nativePromise,call=(m,o={})=>C_.nativePromise('AdMob',m,o),hear=(e,f)=>C_.nativeCallback('AdMob','addListener',{eventName:e},f);
  const paid=()=>!!M.paid,ready={full:false,gift:false};let allowed=false,busy=false,won=false,end=null;
  const load=async k=>{if(!allowed||paid()&&k==='full'||ready[k])return;try{await call(k==='full'?'prepareInterstitial':'prepareRewardVideoAd',{adId:k==='full'?FULL:GIFT});ready[k]=true;if(k==='gift')offer()}catch{setTimeout(()=>load(k),60000)}};
  const done=()=>{const f=end;end=null;busy=false;ac?.resume?.();f?.()};
  /* mostra e só devolve o jogo quando o anúncio fecha */
  const play=(k,f)=>{busy=true;won=false;ready[k]=false;end=()=>{f(won);load(k)};ac?.suspend?.();call(k==='full'?'showInterstitial':'showRewardVideoAd').catch(()=>{if(end)done()})};
  async function start(){if(!on||paid())return;try{
    for(const e of['interstitialAdDismissed','interstitialAdFailedToShow','onRewardedVideoAdDismissed','onRewardedVideoAdFailedToShow'])hear(e,()=>{if(end)done()});
    hear('onRewardedVideoAdReward',()=>won=true);
    let c=await call('requestConsentInfo');if(c.isConsentFormAvailable&&c.status==='REQUIRED')c=await call('showConsentForm');if(!c.canRequestAds)return;
    await call('initialize',{maxAdContentRating:'General'});allowed=true;load('full');load('gift')}catch{setTimeout(start,60000)}}
  /* continuar: uma vez por jogo; quem pagou não vê vídeo */
  const can=()=>on&&S.mode==='over'&&!S.tut&&!S.back&&(paid()||ready.gift);
  function offer(){const b=$('mad');b.hidden=!can();if(!b.hidden)b.innerHTML=`<span>${(TX[M.lang]||TX.en)[paid()?1:0]}</span><small>+1 ${HEART}</small>`}
  function again(){S.back=true;S.lives=1;S.fl=[];S.wait=1;fx=[];hud();show('play')}
  $('mad').onclick=()=>{if(busy||!can())return;wake();if(paid()){again();return}play('gift',ok=>{if(ok&&S.mode==='over')again();else offer()})};
  /* entre jogos */
  let n=0;const count=()=>{if(!S.tut&&!(S.lvl&&S.lvl<=CALM))n++};
  const between=(l,f)=>{if(busy)return;if(!on||paid()||n<EVERY||(l&&l<=CALM)||!ready.full){f();return}n=0;play('full',f)};
  /* a pontuação fica guardada e só segue quando se sai do ecrã final, para contar o jogo inteiro */
  const send=BOARD.post;BOARD.post=()=>{if(can()&&!S.lvl&&!S.skip&&!S.sent&&S.score){const m=S.may?'may':'tour';if(!(M.out?.[m]?.p>=S.score&&!M.out[m].o))(M.out??={})[m]={p:S.score,s:Math.ceil(S.T)};keep()}else send()};
  const leave=()=>{if(S.mode==='over'&&!S.lvl&&!S.tut)send()};
  return{try_:()=>{if(allowed&&ready.full)play('full',()=>{});return JSON.stringify({allowed,...ready})},start,offer,count,between,leave,get busy(){return busy}}})();
{const s0=show,b0=begin,m0=mayhem,h0=menu;
show=m=>{const was=S.mode;s0(m);if((m==='over'||m==='won')&&was==='play')ADS.count();ADS.offer()};
begin=(l,...a)=>{ADS.leave();ADS.between(l,()=>b0(l,...a))};
mayhem=()=>{ADS.leave();ADS.between(0,m0)};
menu=()=>{if(ADS.busy)return;ADS.leave();h0()}}
ADS.start();self.ADS_=ADS;
