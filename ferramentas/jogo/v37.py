# troféu de platina especial; estatísticas sem a data de início. Corre depois da v36
from v35 import FILES
ZOOM=[("'Drag to turn, pinch to zoom'","'Drag to turn'"),("'Arrasta para rodar, afasta dois dedos para aproximar'","'Arrasta para rodar'"),("'Arrastra para girar, separa dos dedos para acercar'","'Arrastra para girar'"),("'Glissez pour tourner, écartez deux doigts pour zoomer'","'Glissez pour tourner'"),("'드래그해서 돌리고 두 손가락으로 확대'","'드래그해서 돌리기'"),("'ドラッグで回転、ピンチで拡大'","'ドラッグで回転'"),("'拖动旋转，双指缩放'","'拖动旋转'")]
MODELO=r"""plat(o){const PT=[.84,.9,1,2],MB=[.07,.09,.13,.35],ring=(R,y,r,k,ro=[0,0,0])=>o.tube(Array.from({length:41},(_,i)=>{const w=i/40*TAU,p=rotv([Math.cos(w)*R,0,Math.sin(w)*R],ro);return[p[0],p[1]+y,p[2]]}),[r,r],k,10,80);
      o.lathe([[0,-1.420],[.8,-1.420],[.8,-1.300],[.74,-1.260],[.66,-1.260],[.66,-1.080],[.6,-1.040],[0,-1.040]],MB,undefined,48);ring(.79,-1.300,.025,GOLD);ring(.65,-1.090,.022,GOLD);o.box([0,-1.170,.66],[.56,.12,.05],[1,.8,.3,.3]);
      o.smooth([[.44,-1.040],[.4,-.99],[.19,-.9],[.1,-.74],[.11,-.66],[.2,-.6],[.11,-.54],[.16,-.48],[.42,-.36],[.6,-.12],[.655,.16],[.7,.34],[.67,.36],[.6,.2],[.4,-.1],[0,-.2]],PT,undefined,56,80);ring(.69,.345,.03,GOLD);ring(.205,-.6,.026,GOLD);
      for(const d of[-1,1]){[[1.200,1.060,0],[1.330,.74,-.04],[1.320,.42,-.09],[1.200,.14,-.13],[1.010,-.08,-.16]].forEach(([x,y,b],i)=>{const z=-.02*i;o.tube([[.5*d,-.18+b*.4,z],[.8*d,-.1+b+y*.12,z],[(x-.12)*d,y*.62+b*.3,z],[x*d,y,z]],[.05,.075,.07,.008],PT,12,24);o.ell([x*d,y,z],[.035,.035,.035],GOLD,undefined,12)})}
      [[RED,-.62],[YEL,0],[BLU,.62]].forEach(([k,a])=>{const R=.625;o.ell([Math.sin(a)*R,-.03,Math.cos(a)*R],[.1,.12,.06],[...k.slice(0,3),.55],[-.12,a,0],24)});for(const a of[1.900,2.600,3.680,4.380])o.ell([Math.sin(a)*.625,-.03,Math.cos(a)*.625],[.07,.09,.05],[1,1,1,2],[0,a,0],20);
      o.lathe([[.12,.1],[.09,.42],[.2,.47],[0,.47]],GOLD);const G=[0,.77,0],r=.31;o.ell(G,[r,r,r],[.1,.42,.72,.4],undefined,40);
      [[.2,.35,.17,.12],[.45,-.25,.1,.17],[-.75,.4,.2,.1],[-1.150,-.3,.11,.15],[1.500,.45,.22,.12],[2.300,.1,.17,.12],[2.700,-.45,.12,.08],[-2.300,.5,.14,.08]].forEach(([a,b,w,h])=>o.ell([Math.cos(b)*Math.sin(a)*r*.93,G[1]+Math.sin(b)*r*.93,Math.cos(b)*Math.cos(a)*r*.93],[w*.8,h*.8,.035],[.3,.78,.42,.2],[-b,a,0],18));
      ring(.47,.77,.022,GOLD,[.42,0,.34]);o.ell([.4,.95,.19],[.055,.055,.055],[1,.3,.2,.5],undefined,14);o.tube([[0,1.070,0],[0,1.140,0]],[.02,.02],GOLD,8,2);o.prism(star(.18),.09,[1,.8,.25,.25],[0,1.265,0])},
    """
def fix(s):
    def r(a,b,n=1):
        nonlocal s
        assert s.count(a)==n,(s.count(a),a[:90]); s=s.replace(a,b)
    r("${M.sd?`<p>${t('since',when(M.sd))}</p>`:''}","")
    r("const MODEL={\n    cup(o,k)","const MODEL={\n    "+MODELO+"cup(o,k)")
    r("m[0]==='cup'?MODEL.cup(o,CUPS[+m[1]]):","m[0]==='cup'?MODEL.cup(o,CUPS[+m[1]]):m[0]==='plat'?MODEL.plat(o):")
    r("gl_FragColor=vec4(mix(a,b,c.a),1.);","if(c.a>1.5)b=b*.92+(.5+.5*cos(6.283*(r.x*.55+r.y*.45+vec3(0.,.33,.67))))*.26*(.35+f*2.);gl_FragColor=vec4(mix(a,b,min(c.a,1.)),1.);")
    r("mix(28.,70.,c.a)","mix(28.,70.,min(c.a,1.))")
    r("'land:'+q.land:'cup:'+q.m","'land:'+q.land:q.m===3?'plat:0':'cup:'+q.m")
    r("THUMB.push(e.toDataURL())}v.g","THUMB.push(e.toDataURL())}v.draw('plat:0',-.3,.12,1.080);THUMB.push(e.toDataURL());v.g")
    r("${q.land!==undefined&&thumb(q.land)?`<img src=\"${thumb(q.land)}\" alt=\"\">`:trophy(MET[q.m])}","${pic(q)?`<img src=\"${pic(q)}\" alt=\"\">`:trophy(MET[q.m])}")
    r("/* ver um troféu de perto:","const pic=q=>q.land!==undefined?thumb(q.land):q.m===3?thumb(LAND.length):'';\n/* ver um troféu de perto:")
    r("e.innerHTML=trophy(MET[m])+`<p>","e.className=m===3?'pt':'';const im=m===3&&thumb(LAND.length);e.innerHTML=(im?`<img src=\"${im}\" alt=\"\">`:trophy(MET[m]))+`<p>")
    r("$('case').hidden=false;CASE.id=","$('case').classList.toggle('pt',q.m===3);$('case').hidden=false;CASE.id=")
    r("#tro ul{list-style:none","#tro li.pt{background:linear-gradient(110deg,#3a4d78,#6a86b8 45%,#8f7fc0 70%,#3f6f86);border:2px solid #dcecff;border-radius:18px;padding:12px 14px;margin:4px 0 12px}#tro li.pt+li{border-top:0}#tro li.pt>img{width:74px;height:74px;margin:-6px -4px}#tro li.pt b,#tro li.pt.ok b{color:#fff;font:400 20px/1.2 var(--big)}#tro li.pt span,#tro li.pt em{color:#eef5ff}#tro li.pt s{background:linear-gradient(90deg,#fff,#a9dcff)}#tro li.pt:not(.ok)>img{filter:brightness(0) invert(.12);opacity:.75}#toast.pt{border-color:#dcecff;background:linear-gradient(110deg,#2c3c62,#5a76a8 55%,#7567a8)}#toast.pt img{width:64px;height:64px;flex:none}#case.pt{background:radial-gradient(circle at 50% 36%,#8fa8e0,#4a4a90 34%,#0a2a33 74%)}#tro ul{list-style:none")
    r("if(P.size===2){const k=gap();zoom(k/(CASE.gap||k));CASE.gap=k;return}","if(P.size>1)return;")
    r("e.onwheel=v=>{v.preventDefault();zoom(v.deltaY>0?.92:1.080)};","")
    r("if(P.size===2)CASE.gap=gap()","")
    r(",zoom=k=>CASE.z=Math.max(.8,Math.min(2.600,CASE.z*k)),gap=()=>{const [a,b]=[...P.values()];return Math.hypot(a.x-b.x,a.y-b.y)};",";")
    for a,b in ZOOM:r(a,b)
    r("return`<li class=\"${ok?'ok':''}\"","return`<li class=\"${ok?'ok':''}${q.m===3?' pt':''}\"")
    return s
if __name__=='__main__':
    for f in FILES:
        s=open(f).read(); open(f,'w').write(fix(s))
