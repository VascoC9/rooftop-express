"""Trata do Google Play pela API oficial.
google_play.py ver                 mostra o que lá está, sem mudar nada
google_play.py linguas             põe textos e imagens nas 7 línguas
google_play.py app FICHEIRO FAIXA  envia a app para uma faixa de teste (internal ou alpha)"""
import glob, json, os, re, sys, time
import jwt, requests
P = 'com.vascocanica.rooftopexpress'; A = f'https://androidpublisher.googleapis.com/androidpublisher/v3/applications/{P}'; U = A.replace('.com/androidpublisher', '.com/upload/androidpublisher')
L = os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../loja/google'); k = json.loads(os.environ['CHAVE']); n = int(time.time())
def certo(r):
    if r.status_code >= 300: sys.exit(f'{r.request.method} {r.url.split("?")[0][-90:]}: {r.status_code} {r.text[:600]}')
    return r.json() if r.text else {}
t = certo(requests.post('https://oauth2.googleapis.com/token', data={'grant_type': 'urn:ietf:params:oauth:grant-type:jwt-bearer', 'assertion': jwt.encode({'iss': k['client_email'], 'scope': 'https://www.googleapis.com/auth/androidpublisher', 'aud': 'https://oauth2.googleapis.com/token', 'iat': n, 'exp': n + 3000}, k['private_key'], algorithm='RS256')}))['access_token']
s = requests.Session(); s.headers['Authorization'] = 'Bearer ' + t
e = certo(s.post(A + '/edits', json={}))['id']; E, V = f'{A}/edits/{e}', f'{U}/edits/{e}'
def fecha():
    r = s.post(E + ':commit')
    if r.status_code >= 300: print('commit', r.status_code, r.text[:300]); print('validar', s.post(E + ':validate').text[:500]); r = s.post(E + ':commit', params={'changesNotSentForReview': 'true'})
    certo(r); print('gravado')
if sys.argv[1] == 'ver':
    for x in certo(s.get(E + '/listings')).get('listings', []): print(x['language'], x['title'], '|', x.get('shortDescription'), '|', len(x.get('fullDescription', '')), *(f"{c}:{len(certo(s.get(f'{E}/listings/{x['language']}/{c}')).get('images', []))}" for c in ('icon', 'featureGraphic', 'phoneScreenshots', 'sevenInchScreenshots', 'tenInchScreenshots')))
    print(json.dumps(certo(s.get(E + '/tracks')), ensure_ascii=False)[:3000]); s.delete(E)
elif sys.argv[1] == 'linguas':
    for f in sorted(glob.glob(L + '/*/textos.txt')):
        l = f.split('/')[-2]; m = re.fullmatch(r'NOME\n(.*?)\n\nDESCRICAO CURTA\n(.*?)\n\nDESCRICAO COMPLETA\n(.*)', open(f, encoding='utf8').read(), re.S)
        certo(s.put(f'{E}/listings/{l}', json={'language': l, 'title': m[1].strip(), 'shortDescription': m[2].strip(), 'fullDescription': m[3].strip()}))
        for c, g in (('icon', [L + '/icone.png']), ('featureGraphic', [L + '/capa.png']), ('phoneScreenshots', sorted(glob.glob(f'{L}/{l}/telemovel/*'))), ('sevenInchScreenshots', sorted(glob.glob(f'{L}/{l}/tablet/*'))), ('tenInchScreenshots', sorted(glob.glob(f'{L}/{l}/tablet/*')))):
            if len(certo(s.get(f'{E}/listings/{l}/{c}')).get('images', [])) == len(g) and 'tudo' not in sys.argv: continue  # já lá está
            certo(s.delete(f'{E}/listings/{l}/{c}'))
            for i in g: certo(s.post(f'{V}/listings/{l}/{c}', params={'uploadType': 'media'}, data=open(i, 'rb').read(), headers={'Content-Type': 'image/png' if i.endswith('png') else 'image/jpeg'}))
        print(l, 'pronta', flush=True)
    fecha()
else:
    f, faixa = sys.argv[2:4]; assert faixa in ('internal', 'alpha')
    v = certo(s.post(V + '/bundles', params={'uploadType': 'media'}, data=open(f, 'rb').read(), headers={'Content-Type': 'application/octet-stream'}, timeout=600))['versionCode']
    certo(s.put(f'{E}/tracks/{faixa}', json={'track': faixa, 'releases': [{'versionCodes': [str(v)], 'status': os.environ.get('ESTADO', 'completed')}]})); print('build', v, '→', faixa); fecha()
