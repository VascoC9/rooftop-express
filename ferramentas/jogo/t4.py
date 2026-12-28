from playwright.sync_api import sync_playwright as P
import subprocess,time
srv=subprocess.Popen(['python3','-m','http.server','8765','-d','rooftop-express'],stderr=subprocess.DEVNULL); time.sleep(1)
try:
  with P() as p:
    b=p.chromium.launch(); c=b.new_context(viewport={'width':390,'height':760},locale='pt-PT'); g=c.new_page(); g.on('pageerror',lambda e:print('ERR',e))
    g.goto('http://localhost:8765/'); g.wait_for_function("navigator.serviceWorker.controller"); g.wait_for_timeout(400)
    srv.terminate(); srv.wait(); g.reload(); g.wait_for_timeout(500); print('offline:',g.inner_text('h1'),'|',g.inner_text('#tabs').split()); g.screenshot(path='off.png')
    b.close()
finally: srv.kill()
