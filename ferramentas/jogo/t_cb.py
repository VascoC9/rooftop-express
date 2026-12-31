exec(open('k.py').read())
x=b.new_context(viewport={'width':393,'height':852},has_touch=True,is_mobile=True);x.route('https://qrmeyouovtpmiqkxzceu.supabase.co/**',net);g=x.new_page()
g.goto('file:///home/claude/app/www/index.html' if 0 else 'file:///home/claude/liu/tp.html');g.wait_for_timeout(900)
print('novo:',g.evaluate("EV('[M.cb,M.nofe,localStorage.liu].join()')"),'botao',g.get_attribute('#cb','aria-pressed'))
g.evaluate("EV('view=\"set\";home()')");g.wait_for_timeout(300);print('opcoes',g.evaluate("EV('M.cb')"),g.get_attribute('#cb','aria-pressed'));g.locator('#cb').screenshot(path='c0.png');g.tap('#cb');g.wait_for_timeout(400);g.locator('#cb').screenshot(path='c1.png');print('ligado',g.evaluate("EV('M.cb')"),g.get_attribute('#cb','aria-pressed'));g.reload();g.wait_for_timeout(700);print('reabre',g.evaluate("EV('M.cb')"),g.get_attribute('#cb','aria-pressed'))
b.close();p.stop()
from PIL import Image
a,c=Image.open('c0.png'),Image.open('c1.png');o=Image.new('RGB',(a.width,a.height*2+6));o.paste(a,(0,0));o.paste(c,(0,a.height+6));o.save('c.png')
