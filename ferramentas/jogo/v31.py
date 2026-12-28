import re,json,subprocess
s=open('v31base.html').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]); s=s.replace(a,b)
# ===== melhor tentativa de cada nível, até o passar
r("function save(){isNew=false;","const goalOf=l=>{const o=S;S={...S,may:false,lvl:l,city:cityOf(l),n:0};const g=rule().goal;S=o;return g},bestOf=l=>Math.min(M.best?.[l]||0,goalOf(l)-1);\nfunction save(){isNew=false;if(S.lvl&&!S.lit&&S.score>(M.best?.[S.lvl]||0)){(M.best??={})[S.lvl]=S.score;isNew=true}")
r("<small>${'★'.repeat(bag(M.mode==='single')[l]||0)}</small>","<small${M.done[l]||!bestOf(l)?'':' class=\"b\"'}>${M.done[l]?'★'.repeat(M.done[l]):bestOf(l)?bestOf(l)+'/'+goalOf(l):''}</small>")
r('<div id="lv" data-v="city"></div>','<div id="lv" data-v="city"></div><p id="aim" data-v="city" aria-live="polite"></p>')
r("#lv [aria-pressed=true]{","#lv .b{font-size:12px;letter-spacing:-.3px;color:#cfe0e3}#lv [aria-pressed=true] .b{color:#3c5a62!important}#aim{margin-top:6px!important;font-weight:700;background:var(--deep);border-radius:14px;padding:6px 12px}#aim svg{width:20px;height:20px;vertical-align:-4px;margin-right:2px}#aim svg.off{opacity:.25}#aim span{margin-left:8px}\n#lv [aria-pressed=true]{",1)
r("function label(){","function label(){if(view==='city'){const w=M.done[sel],g=goalOf(sel),b=bestOf(sel);$('aim').innerHTML=w?many(STAR,w,3)+`<span>${t('goal1',g)}</span>`:b?t('best1',b+'/'+g):t('goal1',g)}")
r("S.lvl?`${S.score} ${t('of')} ${rule().goal}`:","S.lvl?`${S.score} ${t('of')} ${rule().goal}`+(m==='over'?'. '+(isNew?t('newrec'):t('rec',bestOf(S.lvl))):''):")
kk=re.search(r"const KEYS='([^']*)'",s); KEYS=kk[1].split(' '); NEWK=['goal1','best1']; assert not set(NEWK)&set(KEYS); s=s.replace(kk[0],kk[0][:-1]+' '+' '.join(NEWK)+"'")
ADD=dict(en=['Goal: {0}','Best: {0}'],pt=['Objetivo: {0}','Melhor: {0}'],es=['Objetivo: {0}','Mejor: {0}'],fr=['Objectif : {0}','Meilleur : {0}'],ko=['목표: {0}','최고: {0}'],ja=['目標：{0}','ベスト：{0}'],zh=['目标：{0}','最佳：{0}'])
open('_v.js','w').write("const s=require('fs').readFileSync('v31base.html','utf8');const i=s.indexOf('const LANG='),j=s.indexOf('</script>',i);const f=new Function(s.slice(i,j)+';return{TXT}')();console.log(JSON.stringify(f.TXT))")
TXT=json.loads(subprocess.check_output(['node','_v.js']))
for l in ADD:
    a=TXT[l]+ADD[l]; assert len(ADD[l])==len(NEWK) and not any("'" in x for x in a) and len(TXT[l])==len(KEYS),(l,len(TXT[l]),len(KEYS))
    m=re.search(r"^%s:\[.*?\](?=,?$|\};?$)"%l,s,re.M); s=s.replace(m[0],l+":["+",".join("'%s'"%x for x in a)+"]")
rest="open('index.html','w').write(s)"+open('v13.py').read().split("open('index.html','w').write(s)",1)[1]
exec(rest)
t7=open('v7.py').read(); exec(t7[t7.index("ks=re.search"):])
q=open('test.html').read(); a='self.BG=(l,f)=>{for(const c of CITY)M.seen[c.id]=1;'; assert q.count(a)==1; open('test.html','w').write(q.replace(a,a+'M.seen.mayhem=1;if(l===-1){mayhem();return}'))
