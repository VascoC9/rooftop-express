exec(open('k.py').read())
g=novo(393,852);g.evaluate("EV('view=\"map\";home()')");g.wait_for_timeout(700);g.screenshot(path='mapa.png');print(g.evaluate("document.querySelector('#start').innerText.slice(0,300)"));b.close();p.stop()
