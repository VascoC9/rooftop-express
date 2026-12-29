import re,os,shutil,json,hashlib
exec(open('/home/claude/pack.py').read().split("s=open(")[0]); n='/home/claude/f/node_modules/'
import glob,base64
def b(p): return base64.b64encode(open(glob.glob(n+p)[0],'rb').read()).decode()
s=open('oficial-online.html').read()
css="<style>\n"+"".join("@font-face{font-family:'%s';font-weight:%s;src:url(data:font/woff2;base64,%s) format('woff2')}\n"%x for x in(("Bowlby One","400",b("@fontsource/bowlby-one/files/bowlby-one-latin-400-normal.woff2")),("Figtree","300 900",b("@fontsource-variable/figtree/files/figtree-latin-wght-normal.woff2"))))+"</style>"
s,k=re.subn(r'<link rel="stylesheet" href="https://fonts[^>]*>',lambda m:'<meta name="theme-color" content="#0a2a33"><meta name="mobile-web-app-capable" content="yes">\n'+css,s); assert k==1
s=s.replace('<meta charset="utf-8">','<meta charset="utf-8">\n<link rel="apple-touch-icon" sizes="180x180" href="/apple-touch-icon.png">\n<link rel="icon" type="image/png" sizes="192x192" href="/icon-192.png">\n<link rel="manifest" href="/manifest.webmanifest">\n<meta name="apple-mobile-web-app-capable" content="yes">\n<meta name="apple-mobile-web-app-title" content="Rooftop Express">',1)
s=s.replace('/*TEST*/\n','').replace('</body>',"<script>if('serviceWorker' in navigator&&location.protocol.startsWith('http'))navigator.serviceWorker.register('sw.js').catch(()=>{})</script>\n</body>")
d='rooftop-express'; shutil.rmtree(d,ignore_errors=True); os.mkdir(d)
open(d+'/index.html','w').write(s)
json.dump({"name":"Rooftop Express","short_name":"Rooftop Express","start_url":"./","scope":"./","display":"standalone","orientation":"portrait","background_color":"#0a2a33","theme_color":"#0a2a33","icons":[{"src":"icon-192.png","sizes":"192x192","type":"image/png"},{"src":"icon-512.png","sizes":"512x512","type":"image/png"},{"src":"icon-512.png","sizes":"512x512","type":"image/png","purpose":"maskable"}]},open(d+'/manifest.webmanifest','w'))
v=hashlib.sha1(s.encode()).hexdigest()[:8]
open(d+'/sw.js','w').write("""// guarda o jogo no telemóvel para abrir sem internet
const V='rx-%s',F=['./'];
self.addEventListener('install',e=>e.waitUntil(caches.open(V).then(c=>c.addAll(F)).then(()=>self.skipWaiting())));
self.addEventListener('activate',e=>e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(x=>/^(liu|rx)-/.test(x)&&x!==V).map(x=>caches.delete(x)))).then(()=>self.clients.claim())));
self.addEventListener('fetch',e=>{if(e.request.method!=='GET'||/\\.(png|webmanifest)$/.test(new URL(e.request.url).pathname))return; // ícones: sempre direto do site
  if(e.request.mode==='navigate'&&!/^\\/(index\\.html)?$/.test(new URL(e.request.url).pathname))return; // outras páginas (privacidade): não se misturam com o jogo guardado
  if(e.request.mode==='navigate')e.respondWith(fetch(e.request).then(r=>{if(r.ok){const q=r.clone();e.waitUntil(caches.open(V).then(c=>c.put('./',q)))}return r}).catch(()=>caches.match('./')));
  else e.respondWith(caches.match(e.request).then(r=>r||fetch(e.request)))});
"""%v)
from PIL import Image
ICON='icon-28.png' # elétrico; no Natal pode voltar a 'icon-natal.png'
for f,z in(('apple-touch-icon.png',180),('apple-touch-icon-precomposed.png',180),('icon-192.png',192),('icon-512.png',512)):Image.open(ICON).convert('RGB').resize((z,z),3).save(d+'/'+f)
shutil.copy('privacidade.html',d+'/privacidade.html'); open(d+'/app-ads.txt','w').write('google.com, pub-1489921809971325, DIRECT, f08c47fec0942fa0\n')
if os.path.exists('Rooftop-Express.zip'):os.remove('Rooftop-Express.zip')
shutil.make_archive('Rooftop-Express','zip','.',d)
