# listas curtas: troféus que abrem e fecham por país, amigos com "ver todos"; estrela das taças direita; Brighton volta a explicar as gaivotas
import json
from v35 import FILES
A=dict(en=['See all ({0})','Show less','Find a friend'],pt=['Ver todos ({0})','Ver menos','Procurar amigo'],es=['Ver todos ({0})','Ver menos','Buscar amigo'],fr=['Tout voir ({0})','Voir moins','Chercher un ami'],ko=['모두 보기({0})','접기','친구 찾기'],ja=['すべて見る（{0}）','閉じる','フレンドを探す'],zh=['查看全部（{0}）','收起','查找好友'])
def fix(s):
    def r(a,b,n=1):
        nonlocal s
        assert s.count(a)==n,(s.count(a),a[:90]); s=s.replace(a,b)
    # a ponta de cima da estrela entrava na taça: estava inclinada ao contrário
    r("o.prism(star(.25),.08,k,[0,.46,.75],[-.17,0,0])","{const B=[[.6,-.02],[.74,.4],[.8,.95]],R=y=>{const [a,b]=y<.4?[B[0],B[1]]:[B[1],B[2]];return a[0]+(b[0]-a[0])*(y-a[1])/(b[1]-a[1])+.022};const S5=star(.27),lt=[...k.slice(0,3).map(v=>v*.55+.45),.3],P_=(a,b,z)=>{const y=.5+b,w=a/.74,q=R(y)+z;return[Math.sin(w)*q,y,Math.cos(w)*q]};for(let i=0;i<10;i++){const a=S5[i],b=S5[(i+1)%10];o.grid(6,2,(u,v)=>P_((a[0]+(b[0]-a[0])*v)*u,(a[1]+(b[1]-a[1])*v)*u,.035+.05*(1-u)),lt);o.grid(1,1,(u,v)=>P_(a[0]+(b[0]-a[0])*v,a[1]+(b[1]-a[1])*v,.035-.06*u),lt)}}")
    # placas da base: curvas, encostadas
    r("o.box([0,-1.280,.6],[.5,.13,.06],k)","plate(o,.62,-1.285,.14,k)")
    r("o.box([0,-1.205,R*.915],[.5,.11,.05],GOLD)","plate(o,R*.93,-1.205,.11,GOLD)")
    r("o.box([0,-1.170,.66],[.56,.12,.05],[1,.8,.3,.3])","plate(o,.66,-1.170,.11,[1,.8,.3,.3])")
    r("  const foot=(o,top,R=.86)=>","  const plate=(o,R,y,h,k,A=.42)=>{const E=(w,d,q)=>[Math.sin(w)*(R+d),y+q*h/2,Math.cos(w)*(R+d)];o.grid(1,12,(u,v)=>E((v-.5)*2*A,.022,u*2-1),k);for(const q of[-1,1]){o.grid(1,12,(u,v)=>E((v-.5)*2*A,.022*u-.01,q),k);o.grid(1,1,(u,v)=>E(q*A,.022*u-.01,v*2-1),k)}};\n  const foot=(o,top,R=.86)=>")
    # troféus
    r("]].map(([h,L])=>`<li class=\"h\"><b>${h}</b><em>${L.filter(q=>M.tro?.[q.id]).length}/${L.length}</em></li>`+L.map(row).join('')).join('')",
      "]].map(([h,L],i)=>{const d=L.filter(q=>M.tro?.[q.id]).length,o=SHELF.has(i);return`<li class=\"h${d===L.length?' ok':''}\" data-h=\"${i}\" role=\"button\" tabindex=\"0\" aria-expanded=\"${o}\"><b>${h}</b><em>${d}/${L.length}</em><svg viewBox=\"0 0 24 24\" aria-hidden=\"true\"><path d=\"M6 9l6 6 6-6\" fill=\"none\" stroke=\"currentColor\" stroke-width=\"3\" stroke-linecap=\"round\" stroke-linejoin=\"round\"/></svg></li>`+(o?L.map(row).join(''):'')}).join('')")
    r("function shelf(){","/* só um grupo aberto de início: o primeiro país por acabar */\nlet SHELF=null;\nfunction shelf(){if(!SHELF){const i=LAND.findIndex((_,j)=>TRO.some(q=>!M.tro?.[q.id]&&(q.land===j||(q.c!==undefined&&land(q.c)===j))));SHELF=new Set([i<0?LAND.length:i])}")
    r("$('tro').onclick=v=>{const l=v.target.closest('[data-id]');","$('tro').onclick=v=>{const h=v.target.closest('[data-h]');if(h){const i=+h.dataset.h;wake();SHELF.has(i)?SHELF.delete(i):SHELF.add(i);shelf();document.querySelector(`#tro [data-h=\"${i}\"]`)?.focus({preventScroll:true});return}const l=v.target.closest('[data-id]');")
    r("if(e.key==='Enter'&&e.target.dataset?.id)","if(e.key==='Enter'&&(e.target.dataset?.id||e.target.dataset?.h))")
    r("#tro li.h{border-top:0;padding:20px 0 6px;justify-content:space-between}","#tro li.h{border-top:0;padding:0 4px;min-height:54px;cursor:pointer}#tro li.h b{margin-right:auto}#tro li.h.ok b{color:var(--sun)}#tro li.h>svg{width:22px;height:22px;opacity:1;color:#b9cdd0;transition:transform .2s}#tro li.h[aria-expanded=true]>svg{transform:rotate(180deg)}#tro li.h~li.h{border-top:1px solid #ffffff33}")
    # amigos
    r("  const pals_=()=>{const u=me(),L=NET?M.fl||[]:","  const AX="+json.dumps(A,ensure_ascii=False)+",ax=(i,n)=>AX[M.lang][i].replace('{0}',n);let palAll=false,palQ='';\n  const pals_=()=>{const u=me(),all=NET?M.fl||[]:")
    r("lv:12+i*9,inv:i?null:'w'}));if(!$('fl'))return;$('fl').innerHTML=L.length?L.map(","lv:12+i*9,inv:i?null:'w'}));if(!$('fl'))return;const FEW=4,ord=[...all].sort((a,b)=>(b.inv==='w')-(a.inv==='w')||(b.lv||0)-(a.lv||0)),find=palQ?ord.filter(q=>key(q.nick).includes(key(palQ))):ord,L=palAll?find:ord.slice(0,FEW);{const m=$('fm'),f=$('fq');m.hidden=all.length<=FEW;m.textContent=palAll?ax(1):ax(0,all.length);f.hidden=!palAll||all.length<9;f.placeholder=ax(2);f.setAttribute('aria-label',ax(2))}\n    $('fl').innerHTML=all.length?L.map(")
    r("<div class=\"fl\" id=\"fl\"></div><p>${t('codep')}</p>","<input id=\"fq\" type=\"search\" autocomplete=\"off\" hidden><div class=\"fl\" id=\"fl\"></div><button class=\"alt\" id=\"fm\" hidden></button><p>${t('codep')}</p>")
    r("pals();$('fc').oninput=","palAll=false;palQ='';$('fm').onclick=()=>{palAll=!palAll;palQ=$('fq').value='';pals_();$('fl').scrollTop=0};$('fq').oninput=()=>{palQ=$('fq').value.trim();pals_()};pals();$('fc').oninput=")
    r("#ci .er.ok{","#ci #fm{margin:0 auto 6px;min-height:42px}#ci #fq{height:42px;font-size:16px;margin:4px 0 0}#ci #fq[hidden],#ci #fm[hidden]{display:none}#ci .er.ok{")
    # quem já conhecia Brighton volta a ver a explicação, agora com as gaivotas
    r("{const s0=show;show=m=>{s0(m);if(m==='start'||m==='won')BOARD.live()}","if(!M.gv){M.gv=1;if(M.seen)delete M.seen.brighton;keep()}\n{const s0=show;show=m=>{s0(m);if(m==='start'||m==='won')BOARD.live()}")
    return s
if __name__=='__main__':
    for f in FILES:
        s=open(f).read()
        try: open(f,'w').write(fix(s))
        except (AssertionError,ValueError) as e: print(f,e)
