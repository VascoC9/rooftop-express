import re
s=open('v29base.html').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:80]); s=s.replace(a,b)
# bola: esfera a sério, gomos curvos e macios que rolam
i=s.index("ball(c,f,T){"); j=s.index("\n",i)
s=s[:i]+"""ball(c,f,T){const a=T*1.900,ca=Math.cos(a),sa=Math.sin(a),R=19,q=p=>{const x=p[0]*ca+p[2]*sa,z=p[2]*ca-p[0]*sa,y=p[1];return[x*.9-y*.436,x*.436+y*.9,z]};
  dot(c,0,0,20,'#aebbc2');dot(c,0,0,R,'#fff');c.save();c.beginPath();c.arc(0,0,R,0,TAU);c.clip();dot(c,3.500,4.500,20,'#e3eaed');dot(c,-3,-3.500,18.500,'#fff');
  c.lineCap=c.lineJoin='round';c.strokeStyle='#b3c0c6';c.lineWidth=1.100;c.beginPath();for(const e of BALL.E){const m=e.map(q);if(m[2][2]<.05)continue;m.forEach((p,i)=>i?c.lineTo(p[0]*R,p[1]*R):c.moveTo(p[0]*R,p[1]*R))}c.stroke();
  BALL.V.forEach((v,i)=>{if(q(v)[2]<-.3)return;c.beginPath();for(const p of BALL.P[i]){const m=q(p),h=m[2]<0?1/Math.hypot(m[0],m[1]):1;c.lineTo(m[0]*h*R,m[1]*h*R)}c.closePath();c.fillStyle=PCOL(i);c.fill()});
  c.beginPath();c.arc(-5,-6,26,0,TAU);c.arc(0,0,40,0,TAU,true);c.fillStyle='#0a2a3330';c.fill();c.restore()},""".replace("PCOL(i)","'#2b3a43'")+s[j:]
k=s.rindex("\n",0,s.index("ball(c,f,T){")); m=re.search(r"\nconst \w+=\{[^\n]*\n(?:(?!\nconst ).|\n)*?ball\(c,f,T\)",s)
r("const FIT={",open('ball.js').read()+"const FIT={")
open('v29t.txt','w').write('ok')
rest="open('index.html','w').write(s)"+open('v13.py').read().split("open('index.html','w').write(s)",1)[1]
exec(rest)
t7=open('v7.py').read(); exec(t7[t7.index("ks=re.search"):])
q=open('test.html').read(); a='self.BG=(l,f)=>{for(const c of CITY)M.seen[c.id]=1;'; assert q.count(a)==1; open('test.html','w').write(q.replace(a,a+'M.seen.mayhem=1;if(l===-1){mayhem();return}'))
