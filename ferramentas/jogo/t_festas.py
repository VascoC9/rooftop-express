import json
exec(open('k.py').read())
g=novo(393,852)
print(g.evaluate("EV(`(()=>{const o=[];for(const [nm,c] of[['Porto',1],['Londres',5],['Nice',6],['Paris',8],['Madrid',10],['Barcelona',11],['Veneza',14],['Caos',-1]])for(const y of[2027,2028]){let last='',L=[];for(let i=0;i<366;i++){const d=new Date(y,0,1+i);if(d.getFullYear()!==y)break;LIVE=festAll(d);const f=ev(c)?.id||'-';if(f!==last){L.push(d.getDate()+'/'+(d.getMonth()+1)+' '+f);last=f}}o.push(nm+' '+y+': '+L.join(', '))}LIVE=festAll();return o.join('\\\\n')})()`)"))
print(g.evaluate("EV(`(()=>{const R=Date,o=[];for(const s of['2026-12-30','2027-01-06','2027-03-16','2027-08-01']){self.Date=class extends R{constructor(...a){a.length?super(...a):super(s+'T12:00')}};o.push(s+' '+seen_().join())}self.Date=R;return o.join('\\\\n')})()`)"))
g.evaluate("EV(`(()=>{const e=document.createElement('canvas');e.id='folha';e.width=1500;e.height=640;e.style='position:fixed;inset:0;z-index:999;width:750px;height:320px;background:#4a90b8';document.body.append(e);const c=e.getContext('2d');c.scale(2,2);FEST.forEach((id,i)=>{c.save();sprite(c,id==='natal'?'sleigh':'ev_'+id,65+(i%7)*105,55+(i/7|0)*108,0,1.5,0);c.restore()})})()`)")
g.set_viewport_size(dict(width=750,height=450));g.locator('#folha').screenshot(path='folha.png');b.close();p.stop()
