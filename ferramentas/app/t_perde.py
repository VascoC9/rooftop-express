exec(open('t_compra.py').read().split("    g=new();print(T(g))")[0]+'''
    g=new();g.evaluate("A.b(15);A.s('over')");g.wait_for_timeout(150);print(g.inner_text('#msg').split('\\n'));g.wait_for_timeout(3000);g.screenshot(path='p.png')
    g.click('#mb');g.wait_for_timeout(150);print('pagou:',g.inner_text('#mad').split('\\n')[0],g.is_visible('#mb'),pg(g));g.click('#mad');g.wait_for_timeout(100);print(g.evaluate("G().S.mode+G().S.lives"),g.evaluate("LOG.includes('showRewardVideoAd')"))
    g=new('self.BAD=1;');g.evaluate("A.b(15);A.s('over')");g.click('#mb');g.wait_for_timeout(100);print('falhou:',g.inner_text('#mbs'),g.is_enabled('#mb'))
    g=new('self.NOP=1;');g.evaluate("A.b(15);A.s('over')");g.wait_for_timeout(100);print('sem produto:',g.is_visible('#mb'),g.is_visible('#mad'))
    for l in('en','es','fr','ko','ja','zh'):g=new(lang=l);g.evaluate("A.b(15);A.s('over')");g.wait_for_timeout(80);print(l,g.inner_text('#mb'))
    b.close()
''')
