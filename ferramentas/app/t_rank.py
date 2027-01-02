# o World Tour manda o tempo do jogo inteiro, e os recordes recusados voltam a seguir uma vez
exec(open('t_sair.py').read().split("g=abre({})")[0])
SUB=[];n1=net2
def net3(r):
    if r.request.url.endswith('rpc/submit') and r.request.method=='POST':SUB.append(r.request.post_data)
    return n1(r)
net2=net3
h=open('tt.html').read();k='const hot=self.claude?.hot;';i=h.rindex(k);open('tt.html','w').write(h[:i]+"self.Q=()=>S;self.HOP=()=>hop();self.TOUR_=()=>begin(0);"+h[i:])
g=abre({});g.wait_for_timeout(1500);print('recorde antigo:',SUB);SUB.clear()
g.evaluate("TOUR_()");g.wait_for_timeout(300);g.evaluate("show('play')");g.evaluate("Q().T=100;Q().TT=100;Q().score=188;HOP()");g.wait_for_timeout(1500);g.evaluate("show('over')");g.wait_for_timeout(300);print(g.evaluate("[Q().T,Q().TT]"));g.evaluate("document.querySelector('#malt').click()");g.wait_for_timeout(800);print('enviado:',SUB);b.close();p.stop()
