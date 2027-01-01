# terminar sessão ou apagar a conta deixa o telemóvel limpo (o progresso fica guardado na conta). Corre depois da v48
from v35 import FILES
def fix(s):
    def r(a,b,n=1):
        nonlocal s
        assert s.count(a)==n,(s.count(a),a[:90]); s=s.replace(a,b)
    r("await rpc('put_save',{d:TEST?","return await rpc('put_save',{d:TEST?")
    r("  let late,first_=true;async function sync(){","""  /* volta ao início neste telemóvel; ficam só as opções, a compra e o que já foi explicado */
  function wipe(){const q={};for(const k of 'lang snd vol cb nofe paid tut gv sv2 hf fe'.split(' '))if(M[k]!==undefined)q[k]=M[k];UNL=true;localStorage.setItem('liu',JSON.stringify(q));location.reload()}
  let late,first_=true;async function sync(){""")
    r("if(NET)await rpc('delete_me');delete M.ses;","if(NET)await rpc('delete_me');if(M.goo){wipe();return}delete M.ses;")
    return s
if __name__=='__main__':
    for f in FILES:
        s=open(f).read()
        try: open(f,'w').write(fix(s))
        except (AssertionError,ValueError) as e: print(f,repr(e)[:300])
