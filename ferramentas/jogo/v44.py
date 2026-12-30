# presente ao 7.º dia bem à vista, troféu da semana, finais de Paris e Barcelona mais justos. Corre depois da v43
import json
from v35 import FILES
X=dict(
en=['Play the challenge every day. On the 7th day in a row you get a gift: 1 day without ads. Miss a day and you start again.','Play the challenge 7 days in a row and win the Full Week trophy. Miss a day and you start again.','Full Week','Play the daily challenge 7 days in a row'],
pt=['Joga o desafio todos os dias. Ao 7.º dia seguido tens um presente: 1 dia sem anúncios. Se falhares um dia, voltas ao início.','Joga o desafio 7 dias seguidos e ganhas o troféu Semana em cheio. Se falhares um dia, voltas ao início.','Semana em cheio','Joga o desafio do dia 7 dias seguidos'],
es=['Juega el desafío todos los días. Al 7.º día seguido tienes un regalo: 1 día sin anuncios. Si fallas un día, vuelves a empezar.','Juega el desafío 7 días seguidos y gana el trofeo Semana completa. Si fallas un día, vuelves a empezar.','Semana completa','Juega el desafío del día 7 días seguidos'],
fr=['Joue le défi chaque jour. Au 7e jour d’affilée, un cadeau : 1 jour sans pub. Si tu rates un jour, tu recommences.','Joue le défi 7 jours d’affilée et gagne le trophée Semaine parfaite. Si tu rates un jour, tu recommences.','Semaine parfaite','Joue le défi du jour 7 jours d’affilée'],
ko=['매일 도전을 플레이하세요. 7일 연속이면 선물로 하루 동안 광고가 없어요. 하루라도 빠지면 처음부터 다시 시작해요.','도전을 7일 연속 플레이하고 완벽한 일주일 트로피를 받으세요. 하루라도 빠지면 처음부터예요.','완벽한 일주일','오늘의 도전을 7일 연속 플레이하기'],
ja=['毎日チャレンジを遊ぼう。7日連続でプレゼント：1日広告なし。1日でも休むと最初から。','チャレンジを7日連続で遊ぶと「皆勤の一週間」トロフィーがもらえるよ。1日でも休むと最初から。','皆勤の一週間','今日のチャレンジを7日連続で遊ぶ'],
zh=['每天来玩挑战。连续第 7 天有礼物：1 天无广告。漏掉一天就要重新开始。','连续 7 天玩挑战，赢得“圆满一周”奖杯。漏掉一天就要重新开始。','圆满一周','连续 7 天玩每日挑战'])
GIFT='<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 11h16v9.500H4zM2.800 7.200h18.400V11H2.800zM12 7.200v13.300M12 7C9 7 6.500 6 6.500 4.200 6.500 1.500 11 1.800 12 7c1-5.200 5.500-5.500 5.500-2.800C17.500 6 15 7 12 7z"/></svg>'
def fix(s):
    def r(a,b,n=1):
        nonlocal s
        assert s.count(a)==n,(s.count(a),a[:90]); s=s.replace(a,b)
    r("paris:.55,barcelona:.55,","paris:.12,barcelona:.15,")
    r("gt=(i,n)=>GT[M.lang][i].replace('{0}',n)","GX="+json.dumps(X,ensure_ascii=False)+",PRES='"+GIFT+"',gt=(i,n)=>(i===1||i===2?GX[M.lang][i-1]:i>15?GX[M.lang][i-14]:GT[M.lang][i]).replace('{0}',n)")
    r("`<i class=\"${i<=n?'on':''}\">${i}</i>`","`<i class=\"${i<=n?'on':''}\">${i===7?PRES:i}</i>`")
    r("M.sk={n:M.sk?.d===dayBefore(S.day)?M.sk.n+1:1,d:S.day};","M.sk={n:M.sk?.d===dayBefore(S.day)?M.sk.n+1:1,d:S.day};M.skb=Math.max(M.skb||0,M.sk.n);")
    r("M.sk={n:z.st,d:z.sd};","M.sk={n:z.st,d:z.sd};M.skb=Math.max(M.skb||0,z.st||0);")
    r("const n=(M.sk.n-1)%7+1;if(n===7&&noAds()","const n=(M.sk.n-1)%7+1;if(n===7)setTimeout(award,1600);if(n===7&&noAds()")
    r("v:()=>TRO.filter(q=>q.m<3&&M.tro?.[q.id]).length});","v:()=>TRO.filter(q=>q.m<3&&q.id!=='wk'&&M.tro?.[q.id]).length});")
    i=s.index("\nconst MET=");s=s[:i]+"TRO.splice(-1,0,{id:'wk',m:1,n:7,v:()=>Math.min(7,M.skb||0)});"+s[i:]
    r("tname=q=>","tname=q=>q.id==='wk'?gt(16):");r("tdesc=q=>","tdesc=q=>q.id==='wk'?gt(17):")
    r(":dt(4)}</small></span></button>`",":dt(4)}</small></span>${PRES}</button>`")
    r("</style>\n<section id=\"start\"",""".pips svg{width:62%;fill:none;stroke:currentColor;stroke-width:2;stroke-linejoin:round}.pips i:last-child{color:var(--sun)}.pips i.on,.pips i.on:last-child{color:#0a2a33!important}#tabs #dly>svg{position:absolute;right:20px;top:50%;width:30px;height:30px;margin:-15px 0 0;fill:none;stroke:#c23a2b;stroke-width:1.900;stroke-linejoin:round}
</style>\n<section id="start\"""")
    return s
if __name__=='__main__':
    for f in FILES:
        s=open(f).read()
        try: open(f,'w').write(fix(s))
        except (AssertionError,ValueError) as e: print(f,repr(e)[:300])
