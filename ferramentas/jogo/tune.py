# mede com HARD temporário: python3 tune.py react N "lisboa:-.3,london:1" niveis...
import re,sys,subprocess
s=open('sg.html').read()
for kv in sys.argv[3].split(','):
    if ':' in kv:
        k,v=kv.split(':'); s,n=re.subn(r'(const HARD=\{[^}]*\b%s:)[^,}]*'%k,r'\g<1>'+v,s); assert n==1
f='tn_%s.html'%re.sub(r'\W','_',sys.argv[3]); open(f,'w').write(s)
src=open('sg.py').read().replace("open('sg.html','w')","open('/dev/null','w')").replace("liu/sg.html","liu/"+f); src=src.replace("with P() as p:","print('"+sys.argv[3]+"',flush=True)\nwith P() as p:",1)
open(f+'.py','w').write(src); subprocess.run(['python3',f+'.py',sys.argv[1],'2',sys.argv[2],*sys.argv[4:]])
