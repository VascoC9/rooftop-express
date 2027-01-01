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
TV = api('GET', f'v1/apps/{APP}/appStoreVersions')['data']
v = TV[0] if args[0] == 'ver' else next(x for x in TV if x['attributes']['appStoreState'] in ('PREPARE_FOR_SUBMISSION', 'DEVELOPER_REJECTED', 'REJECTED', 'METADATA_REJECTED')); V = v['id']
if args[0] == 'build':
    b = api('GET', f'v1/builds?filter[app]={APP}&filter[version]={args[1]}')['data'][0]; print('build', b['attributes']['version'], b['attributes']['processingState'])
    d = api('GET', f'v1/appStoreVersions/{V}/appStoreReviewDetail')['data']['id']; n = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../loja/resposta-apple.txt'), encoding='utf8').read()
    api('PATCH', f'v1/appStoreReviewDetails/{d}', {'data': {'type': 'appStoreReviewDetails', 'id': d, 'attributes': {'notes': n}}}); print('notas atualizadas')
    api('PATCH', f'v1/appStoreVersions/{V}', {'data': {'type': 'appStoreVersions', 'id': V, 'attributes': {'releaseType': 'MANUAL'}, 'relationships': {'build': {'data': {'type': 'builds', 'id': b['id']}}}}})
v = api('GET', f'v1/appStoreVersions/{V}?include=build,appStoreReviewDetail'); a = v['data']['attributes']
print('versão', a['versionString'], a['appStoreState'], 'publicação', a['releaseType'])
for x in v.get('included', []):
    q = x['attributes']; print(' ', x['type'], {k: q[k] for k in q if k in ('version', 'processingState', 'usesNonExemptEncryption')} if x['type'] == 'builds' else {k: ('preenchido' if q[k] else 'vazio') if k.startswith('contact') else q[k] for k in q})
print('  direitos', api('GET', f'v1/apps/{APP}')['data']['attributes'].get('contentRightsDeclaration'))
for c in api('GET', f'v1/apps/{APP}/inAppPurchasesV2')['data']: print('  compra', c['attributes']['name'], c['attributes']['state'], c['id'])
for r in (api('GET', f'v1/reviewSubmissions?filter[app]={APP}', mole=True) or {'data': []})['data']: print('  envio', r['id'], r['attributes'])
if args[0] == 'enviar':
    import base64, hashlib
    from cryptography.fernet import Fernet
    tel = Fernet(base64.urlsafe_b64encode(hashlib.sha256(os.environ['SELO'].strip().encode()).digest())).decrypt(os.environ['CONTACTO'].encode()).decode()
    for x in (tel, tel.replace(' ', ''), tel.split(' ', 1)[-1]): print('::add-mask::' + x, flush=True)
    d = next((x for x in v.get('included', []) if x['type'] == 'appStoreReviewDetails'), None) or (api('GET', f'v1/appStoreVersions/{V}/appStoreReviewDetail', mole=True) or {}).get('data')
    q = {'contactFirstName': 'Vasco', 'contactLastName': 'Caniça', 'contactEmail': 'rooftop.express.game@gmail.com', 'contactPhone': tel, 'demoAccountRequired': False, 'notes': (
        'No account is needed: tap Play to start. Sign in with Apple or Google is optional and only saves progress and friends.\n'
        'Remove ads (one-time purchase): tap the gear icon at the top right of the main menu, then "Remove ads". "Restore purchase" is right below it.\n'
        'Ads: an interstitial may appear between games after the first 10 levels; a rewarded video can be watched after losing, to continue once.\n'
        'Leaderboards show a player name chosen by the user, checked by a filter. There is no chat. To delete the player and all its data: Profile, tap the player card, Delete my player.')}
    if d: api('PATCH', f'v1/appStoreReviewDetails/{d["id"]}', {'data': {'type': 'appStoreReviewDetails', 'id': d['id'], 'attributes': q}})
    else: api('POST', 'v1/appStoreReviewDetails', {'data': {'type': 'appStoreReviewDetails', 'attributes': q, 'relationships': {'appStoreVersion': {'data': {'type': 'appStoreVersions', 'id': V}}}}})
    print('contacto e notas postos')
    api('PATCH', f'v1/apps/{APP}', {'data': {'type': 'apps', 'id': APP, 'attributes': {'contentRightsDeclaration': 'DOES_NOT_USE_THIRD_PARTY_CONTENT'}}}); print('direitos postos')
    S = next((r for r in api('GET', f'v1/reviewSubmissions?filter[app]={APP}')['data'] if r['attributes']['state'] == 'READY_FOR_REVIEW'), None) or api('POST', 'v1/reviewSubmissions', {'data': {'type': 'reviewSubmissions', 'attributes': {'platform': 'IOS'}, 'relationships': {'app': {'data': {'type': 'apps', 'id': APP}}}}})['data']
    ja = len(api('GET', f'v1/reviewSubmissions/{S["id"]}/items')['data']); print('rascunho de envio', S['id'], 'com', ja, 'itens')
    def junta(rel, tipo, i): return api('POST', 'v1/reviewSubmissionItems', {'data': {'type': 'reviewSubmissionItems', 'relationships': {'reviewSubmission': {'data': {'type': 'reviewSubmissions', 'id': S['id']}}, rel: {'data': {'type': tipo, 'id': i}}}}}, True)
    C = api('GET', f'v1/apps/{APP}/inAppPurchasesV2')['data'][0]['id']; w = api('GET', f'v2/inAppPurchases/{C}/versions', mole=True); print('versões da compra', [(x['id'], x['attributes']) for x in (w or {}).get('data', [])])
    ok = ja >= 2 or bool(junta('appStoreVersion', 'appStoreVersions', V) and w and w['data'] and junta('inAppPurchaseVersion', 'inAppPurchaseVersions', w['data'][0]['id']))
    print('itens', len(api('GET', f'v1/reviewSubmissions/{S["id"]}/items')['data']))
    if not ok: raise SystemExit('NÃO ENVIADO: falta juntar a app ou a compra')
    r = api('PATCH', f'v1/reviewSubmissions/{S["id"]}', {'data': {'type': 'reviewSubmissions', 'id': S['id'], 'attributes': {'submitted': True}}})
    print('ENVIADO', r['data']['attributes'])
if args[0] == 'ver':
    for g in (api('GET', f'v1/betaGroups?filter[app]={APP}', mole=True) or {'data': []})['data']:
        q = g['attributes']; print('  grupo', q['name'], 'interno' if q['isInternalGroup'] else 'externo', 'link público' if q.get('publicLinkEnabled') else 'sem link', len(api('GET', f'v1/betaGroups/{g["id"]}/betaTesters?limit=200')['data']), 'pessoas', 'todas as builds' if q.get('hasAccessToAllBuilds') else '')
        print('    builds', [b['attributes']['version'] for b in api('GET', f'v1/betaGroups/{g["id"]}/builds?limit=50')['data']])
    for b in api('GET', f'v1/builds?filter[app]={APP}&sort=-uploadedDate&limit=4&include=betaAppReviewSubmission,buildBetaDetail').get('included', []): print('   ', b['type'], {k: x for k, x in b['attributes'].items() if 'tate' in k})
