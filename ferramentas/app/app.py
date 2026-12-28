# faz a app de iPhone a partir do jogo oficial; não mexe em nada do Netlify
import re,os,shutil,subprocess,plistlib,glob
from PIL import Image
L='/home/claude/liu/'
s=open(L+'rooftop-express/index.html').read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:70]); s=s.replace(a,b)
s,n=re.subn(r"<script>if\('serviceWorker'.*?</script>\n?","",s); assert n==1
s,n=re.subn(r'<link rel="(apple-touch-icon|icon|manifest)"[^>]*>\n',"",s); assert n==3
r('content="width=device-width,initial-scale=1"','content="width=device-width,initial-scale=1,viewport-fit=cover"')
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
# anúncios (só na app)
r('<button class="go" id="mgo">','<button class="go y" id="mad" hidden></button><button class="go" id="mgo">')
r('</style>\n<script>\n/* app: vib','#mad{min-height:60px;padding:8px 24px;line-height:1.15}#mad small{display:flex;align-items:center;justify-content:center;gap:4px;font:700 15px/1.2 var(--body)}#mad svg{width:16px;height:16px}#mad:not([hidden])+.go{margin-top:14px}\n</style>\n<script>\n/* app: vib')
r('const hot=self.claude?.hot;',open('ads.js').read()+'const hot=self.claude?.hot;')
os.makedirs('www',exist_ok=True); open('www/index.html','w').write(s)
env={**os.environ,'PATH':os.getcwd()+'/node_modules/.bin:'+os.environ['PATH']}
subprocess.run(['npx','cap','sync','ios'],env=env,check=True,stdout=subprocess.DEVNULL)
A='ios/App/App/'
ic=Image.open(L+'icon-natal.png').convert('RGB'); ic.save(A+'Assets.xcassets/AppIcon.appiconset/AppIcon-512@2x.png')
for f in glob.glob(A+'Assets.xcassets/Splash.imageset/*.png'): Image.new('RGB',(2732,2732),'#0a2a33').save(f)
p=plistlib.load(open(A+'Info.plist','rb')); p['UIStatusBarStyle']='UIStatusBarStyleLightContent'; p['UIRequiredDeviceCapabilities']=['arm64']; p['CFBundleLocalizations']=['pt-PT','en','es','fr','ko','ja','zh-Hans']; p['ITSAppUsesNonExemptEncryption']=False; p['GADApplicationIdentifier']='ca-app-pub-3940256099942544~1458002511'  # código de teste da Google
plistlib.dump(p,open(A+'Info.plist','wb'))
# pasta para o Mac: só o que o Xcode precisa
D='out/Rooftop-Express-iPhone'; shutil.rmtree('out',ignore_errors=True); os.makedirs(D+'/node_modules/@capacitor')
shutil.copytree('ios',D+'/ios'); shutil.copytree('node_modules/@capacitor/haptics',D+'/node_modules/@capacitor/haptics'); shutil.copytree('node_modules/@capacitor-community/admob',D+'/node_modules/@capacitor-community/admob')
shutil.make_archive('Rooftop-Express-iPhone','zip','out','Rooftop-Express-iPhone')
