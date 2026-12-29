"""Prepara uma versão nova do jogo para a app ir buscar sozinha (sem build nem App Store).
novidades.py teste   só para quem tem a app do TestFlight
novidades.py todos   para toda a gente
Põe os ficheiros em site/app/; ficam no ar uns segundos depois do push (Cloudflare Pages, rooftop-express-2o4.pages.dev)."""
import glob, hashlib, json, os, sys
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); canal = sys.argv[1]; assert canal in ('teste', 'todos')
j = json.load(open(R + '/app/www/jogo.json')); h = open(R + '/app/www/index.html', 'rb').read(); D = R + '/site/app'; os.makedirs(D, exist_ok=True)
f = f'jogo-{j["n"]}.html'; open(f'{D}/{f}', 'wb').write(h)
for c in ('teste',) if canal == 'teste' else ('teste', 'todos'): json.dump({**j, 'ficheiro': f, 'sha256': hashlib.sha256(h).hexdigest()}, open(f'{D}/versao-{c}.json', 'w'))
usados = {json.load(open(x))['ficheiro'] for x in glob.glob(D + '/versao-*.json')}
for x in glob.glob(D + '/jogo-*.html'):
    if os.path.basename(x) not in usados: os.remove(x)
print(canal, j)
