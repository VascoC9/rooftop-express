import re
s=open('index.html').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]); s=s.replace(a,b)
r(" seagull speed'.split"," seagull speed fastest slower'.split")
tx={'en':['Each one has its own speed. Tap the fastest one!','That one is slower'],'pt':['Cada um tem a sua velocidade. Toca no mais rápido!','Esse é mais lento'],'es':['Cada uno tiene su velocidad. ¡Toca el más rápido!','Ese es más lento'],'fr':['Chacun a sa vitesse. Touchez le plus rapide !','Celui-ci est plus lent'],'ko':['저마다 속도가 달라요. 가장 빠른 것을 눌러 보세요!','그건 더 느려요'],'ja':['スピードはそれぞれ違うよ。いちばん速いものをタッチ！','それはもっと遅いよ'],'zh':['它们速度各不相同。点一下最快的那个！','这个比较慢']}
for k,v in tx.items():
    m=re.search(r"\n%s:\[(.*?)\](,|\};)\n"%k,s); s=s[:m.end(1)]+","+",".join("'"+x+"'" for x in v)+s[m.end(1):]
for a,b in (("Each one has its own speed. Fastest to slowest:","That’s it! Fastest to slowest:"),("Cada um tem a sua velocidade. Do mais rápido ao mais lento:","É esse! Do mais rápido ao mais lento:"),("Cada uno tiene su velocidad. Del más rápido al más lento:","¡Ese es! Del más rápido al más lento:"),("Chacun a sa vitesse. Du plus rapide au plus lent :","C’est ça ! Du plus rapide au plus lent :"),("저마다 속도가 달라요. 빠른 순서:","맞아요! 빠른 순서:"),("スピードはそれぞれ違うよ。速い順：","正解！速い順："),("它们速度各不相同。由快到慢：","答对了！由快到慢：")): r(a,b)
r('<button id="skip"></button></div>','<button id="skip"></button><button id="ok" class="go y" hidden>OK</button></div>')
r("#skip{background:none;","#ok{min-height:46px;padding:0 20px}#skip{background:none;")
order="[...C().fly].sort((a,b)=>b.v-a.v)"
r("$('tt').textContent=n===2?t('speed',"+order+".map(q=>t(q.d)).join(', ')):","S.told=false;$('ok').hidden=true;$('skip').hidden=false;$('tt').textContent=n===2?t('fastest'):")
# a corrida repete-se ate a pessoa tocar no mais rapido e confirmar
r("if(L===2&&S.T>4.600)lesson(3);else if(L&&!S.fl.length)","if(L===2){if(S.fl.some(f=>f.x>=W-43)){if(S.T>.7)for(const f of S.fl)f.x=W*.12}else S.T=0}\n  else if(L&&!S.fl.length)")
r("if(S.mode!=='play'||S.tut===2)return;e.preventDefault();const q=at(e);let f,d=46;","if(S.mode!=='play')return;e.preventDefault();const q=at(e);let f,d=46;")
r("  if(!f)return;try{cv.setPointerCapture","  if(!f)return;if(S.tut===2){guess(f);return}try{cv.setPointerCapture")
r("function graduate(){","""function guess(f){if(S.told)return;const o=[...C().fly].sort((a,b)=>b.v-a.v);if(C().fly[f.k]!==o[0]){tone(220,0,.25,.1,'triangle');say(f.x,f.y-38,t('slower'));return}
  S.told=true;bell(784);bell(1047,.1);buzz(12);ring(f.x,f.y,16,70,.8,[COL(f.k),'#fff3b0']);$('tt').textContent=t('speed',o.map(q=>t(q.d)).join(', '));$('skip').hidden=true;$('ok').hidden=false}
function graduate(){""")
r("$('skip').onclick=()=>graduate();","$('skip').onclick=()=>graduate();$('ok').onclick=()=>lesson(3);")
open('index.html','w').write(s)
open('test.html','w').write(s.replace('/*TEST*/','self.G=()=>({get S(){return S},W,H,K,tg,M,rule,C,Z});'))
