# versão jogável no Claude com anúncios a fingir
s=open('/home/claude/liu/teste/index.html').read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
r('<button class="go" id="mgo">','<button class="go y" id="mad" hidden></button><button class="go" id="mgo">')
css="#mad{min-height:60px;padding:8px 24px;line-height:1.15}#mad small{display:flex;align-items:center;justify-content:center;gap:4px;font:700 15px/1.2 var(--body)}#mad svg{width:16px;height:16px}#mad:not([hidden])+.go{margin-top:14px}#fk{position:fixed;inset:0;z-index:99;background:#15181c;color:#fff;display:grid;place-content:center;gap:14px;text-align:center;font:700 22px/1.3 system-ui;padding:24px}#fk p{margin:0;font-size:16px;font-weight:400;color:#c9d0d6}#fk button{min-height:50px;border:0;border-radius:25px;background:#fff;color:#15181c;font:700 17px system-ui;padding:0 24px}#fk button:disabled{background:#3a4148;color:#fff}"
r('</head>' if '</head>' in s else '<body>','<style>'+css+'</style>'+('</head>' if '</head>' in s else '<body>'))
fake="""const FK={};function fakeAd(gift){const d=document.createElement('div');d.id='fk';let n=5;d.innerHTML=`<div>Anúncio a fingir</div><p>${gift?'Vídeo para ganhar 1 vida':'Entre jogos'}</p><button disabled></button>${gift?'<button data-x>Fechar sem ver</button>':''}`;document.body.append(d);const b=d.querySelector('button'),end=ok=>{clearInterval(h);d.remove();if(ok&&gift)FK.onRewardedVideoAdReward();FK[gift?'onRewardedVideoAdDismissed':'interstitialAdDismissed']()},tick=()=>{b.disabled=n>0;b.textContent=n?`Podes fechar daqui a ${n--} s`:'Fechar'},h=setInterval(tick,1000);tick();b.onclick=()=>end(true);const x=d.querySelector('[data-x]');if(x)x.onclick=()=>end(false)}
self.Capacitor={nativeCallback:(p,m,o,f)=>{FK[o.eventName]=f},nativePromise:async(p,m)=>{if(m==='requestConsentInfo')return{canRequestAds:true};if(m==='showInterstitial')fakeAd(false);if(m==='showRewardVideoAd')fakeAd(true);return{}}};
"""
r('const hot=self.claude?.hot;',fake+open('ads.js').read()+'const hot=self.claude?.hot;')
import os; os.makedirs('demo',exist_ok=True); open('demo/index.html','w').write(s)
