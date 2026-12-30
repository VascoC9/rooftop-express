exec(open('k.py').read())
g=novo(393,852)
print(g.evaluate("EV('JSON.stringify(EV_)')"))
print(g.evaluate("EV(`(()=>{const o=[];for(const y of[2027,2028,2029,2030]){let last='',L=[];for(let i=0;i<366;i++){const d=new Date(y,0,1+i);if(d.getFullYear()!==y)break;const f=festNow(d)?.id||'-';if(f!==last){L.push((d.getMonth()+1)+'/'+d.getDate()+' '+f);last=f}}o.push(y+': '+L.join(', ')+' | faltam '+FEST.filter(q=>!L.join().includes(q)))}return o.join('\\\\n')})()`)"))
# folha com os objetos
g.evaluate("EV(`(()=>{const e=document.createElement('canvas');e.id='folha';e.width=1500;e.height=900;e.style='position:fixed;inset:0;z-index:999;width:750px;height:450px;background:#4a90b8';document.body.append(e);const c=e.getContext('2d');c.scale(2,2);FEST.forEach((id,i)=>{c.save();sprite(c,id==='natal'?'sleigh':'ev_'+id,65+(i%7)*105,55+(i/7|0)*108,0,1.5,0);c.restore()})})()`)")
g.set_viewport_size(dict(width=750,height=450));g.locator('#folha').screenshot(path='folha.png');b.close();p.stop()
