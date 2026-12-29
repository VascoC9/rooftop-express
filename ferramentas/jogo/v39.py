# Brighton: gaivotas ladras; troféus por país; cores certas na explicação do Caos. Corre depois da v38
from v35 import FILES
D={ # antes: (descrição nova, explicação nova)
'Sea and sunshine, with parcels drifting two at a time.':'Parcels drifting two at a time, and thieving seagulls after them.',
'Catch both if you can: every 5 parcels restore a lost life.':'Every 5 parcels restore a lost life. Masked seagulls steal them: tap a gull to scare it away!',
'Mar e sol, com encomendas à deriva aos pares.':'Encomendas à deriva aos pares e gaivotas ladras atrás delas.',
'Apanha as duas, se conseguires: cada 5 encomendas repõem uma vida perdida.':'Cada 5 encomendas repõem uma vida perdida. As gaivotas mascaradas roubam-nas: toca-lhes para as espantar!',
'Mar y sol, con paquetes a la deriva de dos en dos.':'Paquetes a la deriva de dos en dos y gaviotas ladronas tras ellos.',
'Atrapa los dos si puedes: cada 5 paquetes devuelven una vida perdida.':'Cada 5 paquetes devuelven una vida perdida. Las gaviotas enmascaradas los roban: ¡tócalas para espantarlas!',
'Mer et soleil, avec des colis qui dérivent par deux.':'Des colis qui dérivent par deux, et des mouettes voleuses à leurs trousses.',
'Attrapez les deux si possible : 5 colis rendent une vie perdue.':'5 colis rendent une vie perdue. Les mouettes masquées les volent : touche-les pour les faire fuir !',
'바다와 햇살, 소포가 두 개씩 떠다녀요.':'소포가 두 개씩 떠다니고, 도둑 갈매기가 뒤쫓아요.',
'둘 다 잡아 보세요. 소포 5개마다 잃은 생명 1개를 되찾아요.':'소포 5개마다 잃은 생명 1개를 되찾아요. 복면 갈매기가 훔쳐 가니 톡 쳐서 쫓아내세요!',
'海と太陽。小包がふたつずつ漂うよ。':'小包がふたつずつ漂い、どろぼうカモメがねらってくるよ。',
'できれば両方とろう。5個で失ったライフが1つ戻るよ。':'5個で失ったライフが1つ戻るよ。覆面カモメが盗みにくるから、タップして追い払おう！',
'大海与阳光，包裹成双飘来。':'包裹成双飘来，小偷海鸥紧追不舍。',
'尽量两个都接到：每 5 个包裹恢复一条失去的命。':'每 5 个包裹恢复一条失去的命。蒙面海鸥会来偷包裹：点一下就能赶走它！'}
W=dict(en=['Stolen!','Shoo!','More trophies'],pt=['Roubada!','Xô!','Outros troféus'],es=['¡Robado!','¡Fuera!','Otros trofeos'],fr=['Volé !','Ouste !','Autres trophées'],ko=['도둑맞았어요!','저리 가!','다른 트로피'],ja=['盗まれた！','しっしっ！','その他のトロフィー'],zh=['被偷了！','走开！','其他奖杯'])
import json
def fix(s):
    def r(a,b,n=1):
        nonlocal s
        assert s.count(a)==n,(s.count(a),a[:90]); s=s.replace(a,b)
    for a,b in D.items():r("'"+a+"'","'"+b+"'")
    r("function special(dt,R){\n  if(on('gifts'))present(dt,'gf2','gw2');","const GW="+json.dumps(W,ensure_ascii=False)+""";
/* gaivotas ladras: vão atrás das encomendas, no ar ou já apanhadas; um toque espanta-as */
function thieves(dt,R){const G=S.gu??=[];S.gt=(S.gt??9)-dt;
  if(S.gt<=0){S.gt=13-R.u*4;const n=R.u>.55?2:1,L=Math.random()<.5;for(let i=0;i<n;i++)G.push({x:(L!==!!i)?-40:W+40,y:H*(.2+Math.random()*.28),t:12,vx:0,vy:0});tone(880,0,.12,.05,'triangle','near');tone(660,.1,.18,.05,'triangle','near')}
  for(const b of G){b.t-=dt;let T=null;if(!b.go&&b.t>0){let d=1e9;for(const p of[S.gf,S.gf2])if(p){const z=Math.hypot(p.x-b.x,p.y-b.y);if(z<d){d=z;T=p}}for(const f of S.fl)if(f.g>0&&f.s>.75&&fair(f)){const z=Math.hypot(f.x-b.x,f.y-b.y)*.8;if(z<d){d=z;T=f}}}else b.go=true;
    const v=b.go?170:64+R.u*26,tx=b.go?(b.x<W/2?-90:W+90):T?T.x:b.x+(b.vx>=0?60:-60),ty=b.go?b.y-120:T?T.y:H*.3+Math.sin(b.t*2)*30,q=Math.hypot(tx-b.x,ty-b.y)||1,e=Math.min(1,dt*3);b.vx+=((tx-b.x)/q*v-b.vx)*e;b.vy+=((ty-b.y)/q*v-b.vy)*e;b.x+=b.vx*dt;b.y+=b.vy*dt;
    if(T&&Math.hypot(T.x-b.x,T.y-b.y)<26){b.go=b.loot=true;if(T===S.gf)S.gf=null,S.gw=4;else if(T===S.gf2)S.gf2=null,S.gw2=4;else T.g--;say(b.x,b.y-30,GW[M.lang][0]);tone(240,0,.22,.08,'sawtooth','near');tone(180,.12,.25,.08,'sawtooth','near')}}
  S.gu=G.filter(b=>!b.go||(b.x>-70&&b.x<W+70&&b.y>-70))}
function special(dt,R){
  if(on('gifts')){present(dt,'gf2','gw2');thieves(dt,R)}""")
    r("  for(const b of S.rv){dot(g,b.x,b.y,21,","""  for(const b of S.gu||[]){const L=b.vx<0;dot(g,b.x,b.y,22,'#ff8a7066');g.save();g.translate(b.x,b.y);if(L)g.scale(-1,1);sprite(g,'seagull',0,0,0,1.050,calm?0:clock*1.500);rr(g,8,-6.500,11,5.500,2.500,'#1c2430');dot(g,14.500,-3.800,1.500,'#fff');g.restore();if(b.loot){g.save();g.translate(b.x,b.y+20);g.scale(.8,.8);box(g,0,0,1);g.restore()}if(b.x<-10||b.x>W+10){if(!b.go)pill(b.x<0?18:W-18,b.y+5,'!','#ff8a70')}}
  for(const b of S.rv){dot(g,b.x,b.y,21,""")
    r("let f,d=46;for(const o of S.fl){const z=Math.hypot(o.x-q.x,o.y-q.y);if(z<d){d=z;f=o}}","let f,d=46;for(const o of S.fl){const z=Math.hypot(o.x-q.x,o.y-q.y);if(z<d){d=z;f=o}}\n  {const b=(S.gu||[]).find(b=>!b.go&&Math.hypot(b.x-q.x,b.y-q.y)<Math.min(44,d));if(b){b.go=true;say(b.x,b.y-30,GW[M.lang][1]);tone(1175,0,.1,.08);tone(1568,.07,.14,.07);buzz(12);return}}")
    r("if(k==='gifts')S.gw2=2;","if(k==='gifts'){S.gw2=2;S.gt=8;S.gu=[]}")
    r("if(k==='ravens')S.rv=[];","if(k==='ravens')S.rv=[];if(k==='gifts')S.gu=[];")
    r("function size(){S.rv=[];","function size(){S.rv=[];S.gu=[];")
    # demonstração
    i=s.index("  gifts(){F(n[2],60,64,1.200);"); j=s.index("\n",i); L=s[i:j]; assert L.endswith("}},") or L.endswith("},")
    s=s[:i]+L[:-2]+"F('seagull',150,104,1.050);rr(c,158,97.500,11,5.500,2.500,'#1c2430');aro(150,104,'#ff8a70',21);line(c,'M176 96L190 82','#ff8a70',3)},"+s[j:]
    r("['#2fe0a2',64,'boat',1.200]","['#ffd45c',64,'tram',1.200]")
    # Caos: a torre de Paris passa a travar os objetos; nunca com o teleférico de Barcelona
    r("if(C().rule!=='tower')return false;const u=","if(!on('tower'))return false;const u=")
    r("function stir(first){const p=Object.keys(MIX).filter(k=>!S.mx.includes(k)&&k!==S.was),","const NOT=[['tower','cable']];\nfunction stir(first){const left=S.mx.length>=5?S.mx.slice(1):S.mx,p=Object.keys(MIX).filter(k=>!S.mx.includes(k)&&k!==S.was&&!NOT.some(b=>b.includes(k)&&b.some(x=>x!==k&&left.includes(x)))),")
    r("S.gu=[]}S.mx.push(k);","S.gu=[]}S.mx.push(k);if(k==='tower')for(const f of S.fl){let a=f;const p=[];for(const q of f.p){if(inTower(q.x,q.y))continue;if(crosses(a,q))p.push(...detour(a,q));p.push(q);a=q}f.p=p}")
    # troféus por país
    r("[P,...TRO.filter(q=>q.land!==undefined),...TRO.filter(q=>q.c===undefined&&q.land===undefined&&q!==P),...TRO.filter(q=>q.c!==undefined)].map(row).join('')",
      "row(P)+[...LAND.map((k,i)=>[t(k),TRO.filter(q=>q.land===i||(q.c!==undefined&&land(q.c)===i)).sort((a,b)=>(a.c??-1)-(b.c??-1))]),[GW[M.lang][2],TRO.filter(q=>q.c===undefined&&q.land===undefined&&q!==P)]].map(([h,L])=>`<li class=\"h\"><b>${h}</b><em>${L.filter(q=>M.tro?.[q.id]).length}/${L.length}</em></li>`+L.map(row).join('')).join('')")
    r("#tro ul{list-style:none","#tro li.h{border-top:0;padding:20px 0 6px;justify-content:space-between}#tro li.h b{font:400 20px/1.2 var(--big);color:var(--ink)}#tro li.h em{font-size:15px;color:var(--sun)}#tro li.h+li{border-top:2px solid #ffffff33}#tro ul{list-style:none")
    return s
if __name__=='__main__':
    for f in FILES:
        s=open(f).read()
        try: open(f,'w').write(fix(s))
        except (AssertionError,ValueError) as e: print(f,e)
