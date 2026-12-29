"""Põe textos e imagens na página da app (App Store Connect). Não envia nada para avaliação nem publica.
Uso: enviar.py ver | enviar.py pôr [repetir]   (repetir: troca as imagens que lá estejam)"""
import hashlib, json, os, sys, time, urllib.error, urllib.request
import jwt
from textos import T
AQUI = os.path.dirname(os.path.abspath(__file__)); APP = '6853532907'
KID, ISS = (os.environ[k].strip() for k in ('KID', 'ISS')); KEY = os.environ['CHAVE'].strip() + '\n'
SITE = 'https://rooftop-express.netlify.app/'; PRIV = 'https://rooftop-express-2o4.pages.dev/privacidade.html'
def api(m, p, body=None):
    for n in range(4):
        now = int(time.time()); tok = jwt.encode({'iss': ISS, 'iat': now, 'exp': now + 600, 'aud': 'appstoreconnect-v1'}, KEY, 'ES256', {'kid': KID})
        q = urllib.request.Request('https://api.appstoreconnect.apple.com/v1/' + p, json.dumps({'data': body}).encode() if body else None, {'Authorization': 'Bearer ' + tok, 'Content-Type': 'application/json'}, method=m)
        try: d = urllib.request.urlopen(q).read(); return json.loads(d)['data'] if d else None
        except urllib.error.HTTPError as e:
            if e.code >= 500 and m == 'GET' and n < 3: time.sleep(5); continue
            raise SystemExit(f'{m} {p}: {e.code} {e.read().decode()[:1200]}')
def grava(tipo, atual, loc, a, pai_nome, pai_tipo, pai):
    if loc in atual: return api('PATCH', f'{tipo}/{atual[loc]["id"]}', {'type': tipo, 'id': atual[loc]['id'], 'attributes': a})
    return api('POST', tipo, {'type': tipo, 'attributes': {'locale': loc, **a}, 'relationships': {pai_nome: {'data': {'type': pai_tipo, 'id': pai}}}})
ABERTO = ('PREPARE_FOR_SUBMISSION', 'DEVELOPER_REJECTED', 'REJECTED', 'METADATA_REJECTED')
est = lambda x: x['attributes'].get('state') or x['attributes'].get('appStoreState')
info = [x for x in api('GET', f'apps/{APP}/appInfos') if est(x) in ABERTO][0]['id']
ver = [x for x in api('GET', f'apps/{APP}/appStoreVersions') if x['attributes'].get('appStoreState') in ABERTO][0]; V = ver['id']
L1 = {x['attributes']['locale']: x for x in api('GET', f'appInfos/{info}/appInfoLocalizations?limit=50')}
L2 = {x['attributes']['locale']: x for x in api('GET', f'appStoreVersions/{V}/appStoreVersionLocalizations?limit=50')}
def sets(i): return {x['attributes']['screenshotDisplayType']: x['id'] for x in api('GET', f'appStoreVersionLocalizations/{i}/appScreenshotSets')}
def fotos(s): return api('GET', f'appScreenshotSets/{s}/appScreenshots?limit=50')
def ver_tudo():
    print('versão', ver['attributes']['versionString'], ver['attributes']['appStoreState'], '| copyright:', ver['attributes'].get('copyright'))
    for l, x in sorted(L1.items()): print('  info', l, {k: v for k, v in x['attributes'].items() if k in ('name', 'subtitle', 'privacyPolicyUrl')})
    for l, x in sorted(L2.items()):
        a = x['attributes']; f = {t: [(q['attributes']['fileName'], (q['attributes'].get('assetDeliveryState') or {}).get('state')) for q in fotos(s)] for t, s in sets(x['id']).items()}
        print('  página', l, 'descrição', len(a.get('description') or ''), 'palavras', len(a.get('keywords') or ''), 'apoio', a.get('supportUrl'), f)
if sys.argv[1] == 'ver': ver_tudo(); raise SystemExit
rep = 'repetir' in sys.argv
api('PATCH', f'appStoreVersions/{V}', {'type': 'appStoreVersions', 'id': V, 'attributes': {'copyright': '2026 Vasco Caniça'}})
for d in T.values():
    l = d['loc']
    grava('appInfoLocalizations', L1, l, {'name': 'Rooftop Express', 'subtitle': d['sub'], 'privacyPolicyUrl': PRIV}, 'appInfo', 'appInfos', info)
    # criar a língua acima pode criar também a da versão
    L2 = {x['attributes']['locale']: x for x in api('GET', f'appStoreVersions/{V}/appStoreVersionLocalizations?limit=50')}
    x = grava('appStoreVersionLocalizations', L2, l, {'description': d['desc'], 'keywords': d['key'], 'promotionalText': d['promo'], 'supportUrl': PRIV, 'marketingUrl': SITE}, 'appStoreVersion', 'appStoreVersions', V)
    for ecra, pasta in (('APP_IPHONE_67', 'imagens'), ('APP_IPAD_PRO_3GEN_129', 'imagens-ipad')):
        s = sets(x['id']).get(ecra) or api('POST', 'appScreenshotSets', {'type': 'appScreenshotSets', 'attributes': {'screenshotDisplayType': ecra}, 'relationships': {'appStoreVersionLocalization': {'data': {'type': 'appStoreVersionLocalizations', 'id': x['id']}}}})['id']
        ja = fotos(s)
        if ja and not rep: print(l, ecra, 'já lá havia', len(ja), 'imagens, não mexi'); continue
        for q in ja: api('DELETE', f'appScreenshots/{q["id"]}')
        for i in range(1, 7):
            b = open(f'{AQUI}/{pasta}/{l}/{i}.png', 'rb').read()
            r = api('POST', 'appScreenshots', {'type': 'appScreenshots', 'attributes': {'fileName': f'{l}-{i}.png', 'fileSize': len(b)}, 'relationships': {'appScreenshotSet': {'data': {'type': 'appScreenshotSets', 'id': s}}}})
            for o in r['attributes']['uploadOperations']:
                urllib.request.urlopen(urllib.request.Request(o['url'], b[o['offset']:o['offset'] + o['length']], {h['name']: h['value'] for h in o['requestHeaders']}, method=o['method'])).read()
            api('PATCH', f'appScreenshots/{r["id"]}', {'type': 'appScreenshots', 'id': r['id'], 'attributes': {'uploaded': True, 'sourceFileChecksum': hashlib.md5(b).hexdigest()}})
        print(l, ecra, '6 imagens postas')
time.sleep(60)
L1 = {x['attributes']['locale']: x for x in api('GET', f'appInfos/{info}/appInfoLocalizations?limit=50')}
L2 = {x['attributes']['locale']: x for x in api('GET', f'appStoreVersions/{V}/appStoreVersionLocalizations?limit=50')}
ver_tudo()
