# faz a app de iPhone a partir do jogo oficial; não mexe em nada do Netlify
import re,json,os,shutil,subprocess,plistlib,glob
from PIL import Image
L='/home/claude/liu/'
s=open(L+'rooftop-express/index.html').read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:70]); s=s.replace(a,b)
s,n=re.subn(r"<script>if\('serviceWorker'.*?</script>\n?","",s); assert n==1
s,n=re.subn(r'<link rel="(apple-touch-icon|icon|manifest)"[^>]*>\n',"",s); assert n==3
r('content="width=device-width,initial-scale=1"','content="width=device-width,initial-scale=1,maximum-scale=1,user-scalable=no,viewport-fit=cover"')
r("const at=e=>({x:e.clientX/K,y:e.clientY/K})","const at=e=>{const b=cv.getBoundingClientRect();return{x:(e.clientX-b.left)/K,y:(e.clientY-b.top)/K}}")
r("</head>" if "</head>" in s else "<body>","""<style>
/* app: o jogo fica abaixo da câmara e do relógio */
body{position:fixed;top:env(safe-area-inset-top);left:env(safe-area-inset-left);right:env(safe-area-inset-right);bottom:0;height:auto;transform:translateZ(0)}
.ov{padding-bottom:calc(18px + env(safe-area-inset-bottom))}
</style>
<script>
/* app: vibração do próprio telemóvel */
{const go=(m,o)=>{try{self.Capacitor?.nativePromise?.('Haptics',m,o)?.catch?.(()=>{})}catch{}};
Object.defineProperty(navigator,'vibrate',{configurable:true,value:n=>{if(Array.isArray(n))go('notification',{type:'WARNING'});else go('impact',{style:n>15?'MEDIUM':'LIGHT'});return true}})}
</script>
"""+("</head>" if "</head>" in s else "<body>"))
# login (só na app): Google numa janela do sistema, Apple com o botão nativo
W=eval(open('login_txt.py').read())
r("throw Object.assign(Error(j?.msg||j?.message||r.status),{status:r.status})","throw Object.assign(Error(j?.msg||j?.message||r.status),{status:r.status,code:j?.error_code})")
s,n=re.subn(r"  const canGoogle=async.*?\n  async function back\(\)\{.*?\n(?=  function post\(\))",lambda m:open('login.js').read().replace('/*W*/',json.dumps(W,ensure_ascii=False)),s,flags=re.S); assert n==1
s,n=re.subn(r"    if\(NET\)\{const z=\$\('gz'\);if\(M\.goo\).*?\n.*?\.catch\(\(\)=>\{\}\)\}\n","    if(NET)doors(why);\n",s,flags=re.S); assert n==1
r('</style>\n<script>\n/* app: vib','#ci .go.w,#ci .go.k{width:100%;margin-top:10px;font:600 18px/1.2 -apple-system,system-ui,sans-serif}#ci .go.k{background:#000;color:#fff;box-shadow:0 0 0 1px #ffffff40}\n</style>\n<script>\n/* app: vib')
# convites a amigos (só na app)
r("TRO.push({id:'plat',m:3,n:TRO.length,v:()=>TRO.filter(q=>q.m<3&&q.id!=='wk'&&M.tro?.[q.id]).length});","TRO.push({id:'plat',m:3,n:TRO.length,v:()=>TRO.filter(q=>q.m<3&&q.id!=='wk'&&q.id!=='inv'&&M.tro?.[q.id]).length});TRO.splice(-1,0,{id:'inv',m:1,n:1,v:()=>M.inv||0});")
r("tname=q=>","tname=q=>q.id==='inv'?ADS.iv(3):")
r("tdesc=q=>","tdesc=q=>q.id==='inv'?ADS.iv(6):")
r("const m=t('sharet',code);","const m=ADS.invite(code);")
r("try{if(navigator.share)","try{if(self.Capacitor?.getPlatform?.()==='android')await self.Capacitor.nativePromise('Entrar','partilhar',{texto:m});else if(navigator.share)")
r("<p>${t('codep')}</p>","<p>${ADS.why_()}</p>")
r("$('bi').textContent=px(0);","$('bi').innerHTML=px(0)+ADS.tease();")
r('</style>\n<script>\n/* app: vib','#bi small{display:block;font:700 14px/1.2 var(--body);margin-top:2px}#by #bv{width:100%;margin-top:12px;font-size:17px;line-height:1.2}\n</style>\n<script>\n/* app: vib')
# anúncios (só na app)
r('<button class="go" id="mgo">','<button class="go y" id="mad" hidden></button><button class="go" id="mgo">')
r('<button class="alt" id="malt"','<button class="alt" id="mb" hidden></button><p id="mbs" role="status" hidden></p><button class="alt" id="malt"')
r('</style>\n<script>\n/* app: vib','#pv{display:flex;flex-wrap:wrap;justify-content:center;gap:4px 24px;margin:14px 0 4px;padding:6px 16px;background:var(--deep);border-radius:20px}#pv button,#pv a{display:inline-flex;align-items:center;min-height:44px;padding:0 6px;background:none;border:0;color:var(--ink);font:700 16px/1.2 var(--body);text-decoration:underline;text-underline-offset:4px}#by{margin-top:14px;padding:16px;background:var(--deep);border-radius:20px;text-align:center}#by .go{width:100%;margin:0}#by p{margin:10px 0 0;font-size:15px;line-height:1.4}#by p:empty{display:none}#by .ok{margin:0;font-weight:700}#by #br{min-height:44px;padding:0 8px;background:none;border:0;color:var(--ink);font:700 16px/1.2 var(--body);text-decoration:underline;text-underline-offset:4px}#mad{min-height:60px;padding:8px 24px;line-height:1.15}#mad small{display:flex;align-items:center;justify-content:center;gap:4px;font:700 15px/1.2 var(--body)}#mad svg{width:16px;height:16px}#mad:not([hidden])+.go{margin-top:14px}#mb[hidden],#mbs[hidden]{display:none}#mbs{font-size:15px;margin:2px 0 0}\n</style>\n<script>\n/* app: vib')
r('D=Math.min(2.500,devicePixelRatio||1)','D=Math.min(2.500,(devicePixelRatio||1)*(innerWidth>=600?1.300:1))')
# ecrãs grandes (iPad): a página fica mais pequena por dentro e é ampliada, para os menus terem bom tamanho
r('</style>\n<script>\n/* app: vib','''</style>\n<script>
{const m=document.querySelector('meta[name=viewport]'),d=m.content;let was='';self.VP=(w,h)=>{const z=Math.min(w,h)<700?1:Math.max(1,Math.min(1.6,w/620,h/890)),c=z>1.02?`width=${Math.round(w/z)},initial-scale=${z.toFixed(4)},minimum-scale=${z.toFixed(4)},maximum-scale=${z.toFixed(4)},viewport-fit=cover`:d;if(c!==was){was=c;m.content=c}};if(self.Capacitor?.nativePromise)VP(innerWidth,innerHeight)}
/* app: vib''')
r('const hot=self.claude?.hot;',open('ads.js').read()+'const hot=self.claude?.hot;')
os.makedirs('www',exist_ok=True); open('www/index.html','w').write(s)
import time; json.dump({'n':int(time.strftime('%y%m%d%H%M')),'api':1},open('www/jogo.json','w')) # número desta versão do jogo e o que precisa da parte do iPhone
env={**os.environ,'PATH':os.getcwd()+'/node_modules/.bin:'+os.environ['PATH']}
subprocess.run(['npx','cap','sync','ios'],env=env,check=True,stdout=subprocess.DEVNULL)
A='ios/App/App/'
ic=Image.open(L+'icon-28.png').convert('RGB'); ic.save(A+'Assets.xcassets/AppIcon.appiconset/AppIcon-512@2x.png')
for f in glob.glob(A+'Assets.xcassets/Splash.imageset/*.png'): Image.new('RGB',(2732,2732),'#0a2a33').save(f)
p=plistlib.load(open(A+'Info.plist','rb')); p['UIStatusBarStyle']='UIStatusBarStyleLightContent'; p['UIRequiredDeviceCapabilities']=['arm64']; p['CFBundleLocalizations']=['pt-PT','en','es','fr','ko','ja','zh-Hans']; p['ITSAppUsesNonExemptEncryption']=False; p['CFBundleName']='Rooftop Express'; p['UISupportedInterfaceOrientations']=['UIInterfaceOrientationPortrait']; p['GADApplicationIdentifier']='ca-app-pub-1489921809971325~8503138400'
plistlib.dump(p,open(A+'Info.plist','wb'))
# pasta para o Mac: só o que o Xcode precisa
D='out/Rooftop-Express-iPhone'; shutil.rmtree('out',ignore_errors=True); os.makedirs(D+'/node_modules/@capacitor')
shutil.copytree('ios',D+'/ios'); shutil.copytree('node_modules/@capacitor/haptics',D+'/node_modules/@capacitor/haptics'); shutil.copytree('node_modules/@capacitor-community/admob',D+'/node_modules/@capacitor-community/admob')
shutil.make_archive('Rooftop-Express-iPhone','zip','out','Rooftop-Express-iPhone')
