const BALL=(()=>{const g=(1+Math.sqrt(5))/2,n=Math.hypot(1,g),V=[];for(const a of[1,-1])for(const b of[g,-g])V.push([0,a/n,b/n],[a/n,b/n,0],[b/n,0,a/n]);
const mul=(p,k)=>p.map(x=>x*k),add=(p,q)=>p.map((x,i)=>x+q[i]),nor=p=>mul(p,1/Math.hypot(...p)),dt=(p,q)=>p[0]*q[0]+p[1]*q[1]+p[2]*q[2],cr=(a,b)=>[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]];
const near=v=>V.filter(w=>dt(v,w)>.3&&dt(v,w)<.9);
const P=V.map(v=>{const x=nor(add(near(v)[0],mul(v,-dt(near(v)[0],v)))),y=cr(v,x);return Array.from({length:30},(_,i)=>{const a=i*TAU/30,r=.325+.017*Math.cos(5*a);return nor(add(mul(v,Math.cos(r)),add(mul(x,Math.sin(r)*Math.cos(a)),mul(y,Math.sin(r)*Math.sin(a)))))})}),E=[];
V.forEach((v,i)=>near(v).forEach(w=>{if(V.indexOf(w)>i)E.push([.31,.4,.5,.6,.69].map(k=>nor(add(mul(v,1-k),mul(w,k)))))}));return{V,P,E}})();
