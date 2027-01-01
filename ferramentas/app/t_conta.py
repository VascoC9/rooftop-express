# a compra sem anúncios pertence à conta do jogo
exec(open('t_sair.py').read().split("g=abre({})")[0])
A0=F
F=F+"\n"  # a loja falsa
SHOP="""{const C=self.Capacitor,o=C.nativePromise;C.nativePromise=async(p,m,a)=>{if(p==='Compras'){if(m==='estado')return{paid:!!self.OWN};if(m==='preco')return{preco:'1,99 €'};if(m==='comprar')return{fim:'ok'};if(m==='restaurar')return{paid:!!self.OWN};return}if(p==='AdMob'){if(/ConsentInfo/.test(m))return{status:'NOT_REQUIRED',isConsentFormAvailable:false,canRequestAds:true,privacyOptionsRequirementStatus:'NOT_REQUIRED'};return{}}return o.call(C,p,m,a)}}"""
F=A0+"\nself.OWN=sessionStorage.own==='1';"+SHOP
def lo(g,own):g.evaluate("o=>sessionStorage.own=o",own);g.reload();g.wait_for_timeout(2500)
P_=lambda g:{k:L(g).get(k) for k in('paid','own','po','rv','goo')}
def sai(g):cartao(g);g.click('#no');g.wait_for_timeout(1500)
def entra(g,nick):
    st['me']={'nick':nick,'cc':'PT','code':'RX-AAAAAA'};cartao(g);g.evaluate("R.apple={token:'IDT'}");g.click('[data-w=apple]');g.wait_for_timeout(1500)
def op(g):
    g.evaluate("document.querySelector('#nav [data-v=set]')?.click()") ;g.wait_for_timeout(300)
g=abre({});lo(g,'1');g.wait_for_timeout(500);print('com conta, comprou:',P_(g),'na conta',SAVE[0].get('paid'))
dono=SAVE[0]
sai(g);print('saiu:',P_(g),'na conta',SAVE[0].get('paid'));dono=SAVE[0]
lo(g,'1');print('reabriu sem conta:',P_(g))
SAVE[0]=None;entra(g,'Amigo');lo(g,'1');print('amigo entrou:',P_(g),'na conta dele',SAVE[0].get('paid'));sai(g);print('amigo saiu:',P_(g))
SAVE[0]=dono;entra(g,'Vasco');print('dono voltou:',P_(g));lo(g,'1');print('  e reabriu:',P_(g))
lo(g,'0');g.wait_for_timeout(500);print('reembolso:',P_(g),'na conta',SAVE[0].get('paid'))
SAVE[0]=dono;g=abre({});lo(g,'0');g.wait_for_timeout(500);print('outro telemóvel, mesma conta do jogo:',P_(g));lo(g,'0');print('  reabriu:',P_(g))
sai(g);lo(g,'1');a=P_(g);g.evaluate("show('start')");g.evaluate("view='set';home()");g.wait_for_timeout(300);g.evaluate("document.querySelector(\"#br\").click()");g.wait_for_timeout(300);print('sem conta',a,'-> restaurar',P_(g));lo(g,'1');print('  reabriu',P_(g))
b.close();p.stop()
