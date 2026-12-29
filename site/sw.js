// guarda o jogo no telemóvel para abrir sem internet
const V='rx-350fc621',F=['./'];
self.addEventListener('install',e=>e.waitUntil(caches.open(V).then(c=>c.addAll(F)).then(()=>self.skipWaiting())));
self.addEventListener('activate',e=>e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(x=>/^(liu|rx)-/.test(x)&&x!==V).map(x=>caches.delete(x)))).then(()=>self.clients.claim())));
self.addEventListener('fetch',e=>{if(e.request.method!=='GET'||/\.(png|webmanifest)$/.test(new URL(e.request.url).pathname))return; // ícones: sempre direto do site
  if(e.request.mode==='navigate'&&!/^\/(index\.html)?$/.test(new URL(e.request.url).pathname))return; // outras páginas (privacidade): não se misturam com o jogo guardado
  if(e.request.mode==='navigate')e.respondWith(fetch(e.request).then(r=>{if(r.ok){const q=r.clone();e.waitUntil(caches.open(V).then(c=>c.put('./',q)))}return r}).catch(()=>caches.match('./')));
  else e.respondWith(caches.match(e.request).then(r=>r||fetch(e.request)))});
