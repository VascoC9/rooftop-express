# choque mostra −1 vida; Mayhem traduzido (pt, es, fr); enfeites de Natal acabam a 26 de dezembro. Corre depois da v35
import re
from v35 import FILES
def fix(s):
    def r(a,b,n=1):
        nonlocal s
        assert s.count(a)==n,(s.count(a),a[:80]); s=s.replace(a,b)
    r("now.getMonth()===11||(now.getMonth()===0&&now.getDate()<7); // enfeites de 1 dez a 6 jan","now.getMonth()===11&&now.getDate()<27; // enfeites de 1 a 26 dez")
    r("if(S.tut){lesson(3,true);return}hud();if(S.lives<=0","if(S.tut){lesson(3,true);return}say(x,y-30,'−1 ❤️');hud();if(S.lives<=0")
    for a,b in(("Consegue 3 estrelas nos 10 níveis","Caos"),("Consigue 3 estrellas en los 10 niveles","Caos"),("Obtenez 3 étoiles dans les 10 niveaux","Chaos")):r(f"'{a}','Mayhem'",f"'{a}','{b}'")
    return s
if __name__=='__main__':
    for f in FILES:
        s=open(f).read(); open(f,'w').write(fix(s))
