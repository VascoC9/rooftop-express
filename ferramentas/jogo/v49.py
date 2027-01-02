# a compra sem anúncios pertence à conta do jogo; terminar sessão ou apagar a conta deixa o telemóvel limpo (o progresso fica guardado na conta). Corre depois da v48
from v35 import FILES
def fix(s):
    def r(a,b,n=1):
        nonlocal s
        assert s.count(a)==n,(s.count(a),a[:90]); s=s.replace(a,b)
    r("await rpc('put_save',{d:TEST?","return await rpc('put_save',{d:TEST?")
    r("  let late,first_=true;async function sync(){","""  /* volta ao início neste telemóvel; ficam só as opções e o que já foi explicado. po = a loja deste telemóvel tem a compra, mas ela saiu com a conta: só volta ao entrar ou com Restaurar */
  function wipe(out){const q={};for(const k of 'lang snd vol cb nofe tut gv sv2 hf fe po'.split(' '))if(M[k]!==undefined)q[k]=M[k];if(out&&M.paid)q.po=1;UNL=true;localStorage.setItem('liu',JSON.stringify(q));location.reload()}
  let late,first_=true;async function sync(){""")
    r("if(NET)await rpc('delete_me');delete M.ses;","if(NET)await rpc('delete_me');if(M.goo){wipe();return}delete M.ses;")
    r("wk tut sd fest'.split(' ')","wk tut sd fest paid'.split(' ')")
    r("  function merge(c){if(!c)return;","  function merge(c){if(!c)return;if(c.paid&&!M.paid&&!M.rv){M.paid=true;self.SHOP?.()}")
    r("return await rpc('put_save',{d:TEST?{...real,test:mine}:{...mine,...(test?{test}:{})}})","const z=await rpc('put_save',{d:TEST?{...real,test:mine}:{...mine,...(test?{test}:{})}});if(z==='ok'&&M.rv){delete M.rv;keep()}return z")
    # o tempo enviado com a pontuação é o do jogo inteiro (S.T volta a zero em cada cidade do World Tour e o servidor recusava)
    r("S.T+=dt;if(!L)weather","S.T+=dt;S.TT=(S.TT||0)+dt;if(!L)weather")
    r("s:Math.ceil(S.T),","s:Math.ceil(S.TT||S.T),")
    # uma vez: volta a enviar os recordes que o servidor possa ter recusado
    r("keep()}}}const q=M.out?.day;","keep()}}}if(!M.ro){for(const m of['tour','may'])if(M.rec[m])await rpc('submit',{m,pts:M.rec[m],secs:0,old:true});M.ro=1;keep()}const q=M.out?.day;")
    return s
if __name__=='__main__':
    for f in FILES:
        s=open(f).read()
        try: open(f,'w').write(fix(s))
        except (AssertionError,ValueError) as e: print(f,repr(e)[:300])
