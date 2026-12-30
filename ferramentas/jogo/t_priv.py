import subprocess,time
from playwright.sync_api import sync_playwright as P
v=subprocess.Popen(['python3','-m','http.server','8123','-d','rooftop-express'],stderr=subprocess.DEVNULL)
time.sleep(1)
with P() as p:
    b=p.chromium.launch();x=b.new_context(viewport={'width':393,'height':852},device_scale_factor=2);g=x.new_page();g.on('pageerror',lambda e:print('ERR',str(e)[:200]))
    g.goto('http://localhost:8123/');g.wait_for_timeout(1500);g.reload();g.wait_for_timeout(800);print('jogo',g.title(),g.evaluate("!!navigator.serviceWorker.controller"))
    g.goto('http://localhost:8123/privacidade.html');g.wait_for_timeout(500);print(g.title(),g.evaluate("document.documentElement.scrollWidth"));g.screenshot(path='priv.png')
    v.terminate();v.wait();x.set_offline(True);g.goto('http://localhost:8123/');g.wait_for_timeout(500);print('sem net:',g.title(),g.is_visible('#start') if g.query_selector('#start') else g.query_selector('canvas') is not None);b.close()
