"""Prepara a versão para avaliação. preparar.py ver | preparar.py build N   (escolhe a build e põe a publicação em manual). Não envia nem publica."""
import json, os, sys
sys.argv, args = [sys.argv[0], 'nada'], sys.argv[1:]
import time, urllib.error, urllib.request, jwt
APP = '6853532907'; KID, ISS = (os.environ[k].strip() for k in ('KID', 'ISS')); KEY = os.environ['CHAVE'].strip() + '\n'
def api(m, p, corpo=None, mole=False):
    n = int(time.time()); tok = jwt.encode({'iss': ISS, 'iat': n, 'exp': n + 600, 'aud': 'appstoreconnect-v1'}, KEY, 'ES256', {'kid': KID})
    q = urllib.request.Request('https://api.appstoreconnect.apple.com/' + p, json.dumps(corpo).encode() if corpo else None, {'Authorization': 'Bearer ' + tok, 'Content-Type': 'application/json'}, method=m)
    try: d = urllib.request.urlopen(q).read(); return json.loads(d) if d else {}
    except urllib.error.HTTPError as e:
        t = f'ERRO {m} {p[:90]}: {e.code} {e.read().decode()[:700]}'
        if mole: print(t); return None
        raise SystemExit(t)
v = next(x for x in api('GET', f'v1/apps/{APP}/appStoreVersions')['data'] if x['attributes']['appStoreState'] in ('PREPARE_FOR_SUBMISSION', 'DEVELOPER_REJECTED', 'REJECTED', 'METADATA_REJECTED')); V = v['id']
if args[0] == 'build':
    b = api('GET', f'v1/builds?filter[app]={APP}&filter[version]={args[1]}')['data'][0]; print('build', b['attributes']['version'], b['attributes']['processingState'])
    api('PATCH', f'v1/appStoreVersions/{V}', {'data': {'type': 'appStoreVersions', 'id': V, 'attributes': {'releaseType': 'MANUAL'}, 'relationships': {'build': {'data': {'type': 'builds', 'id': b['id']}}}}})
v = api('GET', f'v1/appStoreVersions/{V}?include=build,appStoreReviewDetail'); a = v['data']['attributes']
print('versão', a['versionString'], a['appStoreState'], 'publicação', a['releaseType'])
for x in v.get('included', []):
    q = x['attributes']; print(' ', x['type'], {k: q[k] for k in q if k in ('version', 'processingState', 'usesNonExemptEncryption')} if x['type'] == 'builds' else {k: ('preenchido' if q[k] else 'vazio') if k.startswith('contact') else q[k] for k in q})
print('  direitos', api('GET', f'v1/apps/{APP}')['data']['attributes'].get('contentRightsDeclaration'))
for c in api('GET', f'v1/apps/{APP}/inAppPurchasesV2')['data']: print('  compra', c['attributes']['name'], c['attributes']['state'], c['id'])
for r in (api('GET', f'v1/reviewSubmissions?filter[app]={APP}', mole=True) or {'data': []})['data']: print('  envio', r['id'], r['attributes'])
