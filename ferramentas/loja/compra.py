"""Cria a compra "sem anúncios", a categoria e a classificação etária. Não envia nada para avaliação.
Uso: compra.py ver | compra.py pôr"""
import hashlib, json, os, sys, time, urllib.error, urllib.request
import jwt
from textos import T
AQUI = os.path.dirname(os.path.abspath(__file__)); APP = '6853532907'; PROD = 'com.vascocanica.rooftopexpress.semanuncios'
KID, ISS = (os.environ[k].strip() for k in ('KID', 'ISS')); KEY = os.environ['CHAVE'].strip() + '\n'
def api(m, p, corpo=None, mole=False):
    now = int(time.time()); tok = jwt.encode({'iss': ISS, 'iat': now, 'exp': now + 600, 'aud': 'appstoreconnect-v1'}, KEY, 'ES256', {'kid': KID})
    q = urllib.request.Request(p if p.startswith('http') else 'https://api.appstoreconnect.apple.com/' + p, json.dumps(corpo).encode() if corpo else None, {'Authorization': 'Bearer ' + tok, 'Content-Type': 'application/json'}, method=m)
    try: d = urllib.request.urlopen(q).read(); return json.loads(d) if d else {}
    except urllib.error.HTTPError as e:
        t = f'ERRO {m} {p[:90]}: {e.code} {e.read().decode()[:1500]}'
        if mole: print(t); return None
        raise SystemExit(t)
D = lambda t, i: {'data': {'type': t, 'id': i}}
info = api('GET', f'v1/apps/{APP}/appInfos?include=primaryCategory,primarySubcategoryOne,primarySubcategoryTwo')['data'][0]
age = api('GET', f'v1/appInfos/{info["id"]}/ageRatingDeclaration')['data']
def achar(): return next((x for x in api('GET', f'v1/apps/{APP}/inAppPurchasesV2?limit=50')['data'] if x['attributes']['productId'] == PROD), None)
def ver():
    i = api('GET', f'v1/apps/{APP}/appInfos?include=primaryCategory,primarySubcategoryOne,primarySubcategoryTwo')['data'][0]
    print('categoria', {k: (v.get('data') or {}).get('id') for k, v in i['relationships'].items() if 'Categ' in k or 'ubcat' in k}, 'idade', i['attributes'].get('appStoreAgeRating'))
    print('respostas idade', api('GET', f'v1/appInfos/{info["id"]}/ageRatingDeclaration')['data']['attributes'])
    print('compras', [(x['attributes']['name'], x['attributes']['productId'], x['attributes']['inAppPurchaseType'], x['attributes']['state']) for x in api('GET', f'v1/apps/{APP}/inAppPurchasesV2?limit=50')['data']])
    c = achar()
    if c: print('  línguas', [(l['attributes']['locale'], l['attributes']['name'], l['attributes']['description']) for l in api('GET', f'v2/inAppPurchases/{c["id"]}/inAppPurchaseLocalizations')['data']])
if sys.argv[1] == 'ver': ver(); raise SystemExit
api('PATCH', f'v1/appInfos/{info["id"]}', {'data': {'type': 'appInfos', 'id': info['id'], 'relationships': {'primaryCategory': D('appCategories', 'GAMES'), 'primarySubcategoryOne': D('appCategories', 'GAMES_CASUAL'), 'primarySubcategoryTwo': D('appCategories', 'GAMES_PUZZLE')}}}, True)
SIM = {'advertising'}
NAO = {'datingAndRelationships', 'gambling', 'healthOrWellnessTopics', 'lootBox', 'messagingAndChat', 'parentalControls', 'ageAssurance', 'unrestrictedWebAccess', 'userGeneratedContent', 'socialMedia', 'socialMediaAgeRestricted', 'sharedLocation'}
FORA = {'kidsAgeBand', 'ageRatingOverride', 'ageRatingOverrideV2', 'koreaAgeRatingOverride', 'gracRatingClassificationNumber', 'developerAgeRatingInfoUrl'}
api('PATCH', f'v1/ageRatingDeclarations/{age["id"]}', {'data': {'type': 'ageRatingDeclarations', 'id': age['id'], 'attributes': {k: k in SIM if k in SIM | NAO else 'NONE' for k in age['attributes'] if k not in FORA}}}, True)
for x in api('GET', f'v1/appInfos/{info["id"]}/appInfoLocalizations?limit=50')['data']:
    n = next((d['sub'] for d in T.values() if d['loc'] == x['attributes']['locale']), None)
    if n and n != x['attributes']['subtitle']: api('PATCH', f'v1/appInfoLocalizations/{x["id"]}', {'data': {'type': 'appInfoLocalizations', 'id': x['id'], 'attributes': {'subtitle': n}}}, True); print('línguas: subtítulo', x['attributes']['locale'], x['attributes']['subtitle'], '->', n)
if (achar() or {'attributes': {'state': ''}})['attributes']['state'] == 'READY_TO_SUBMIT': ver(); raise SystemExit
c = achar() or api('POST', 'v2/inAppPurchases', {'data': {'type': 'inAppPurchases', 'attributes': {'name': 'Remove ads', 'productId': PROD, 'inAppPurchaseType': 'NON_CONSUMABLE', 'familySharable': False, 'reviewNote': 'One-time purchase that removes all ads and gives one free continue per game. Find it in Profile > Settings, or on the game over screen.'}, 'relationships': {'app': D('apps', APP)}}})['data']
C = c['id']; tem = {l['attributes']['locale'] for l in api('GET', f'v2/inAppPurchases/{C}/inAppPurchaseLocalizations')['data']}
for d in T.values():
    if d['loc'] not in tem: api('POST', 'v1/inAppPurchaseLocalizations', {'data': {'type': 'inAppPurchaseLocalizations', 'attributes': {'locale': d['loc'], 'name': d['iap'][0], 'description': d['iap'][1]}, 'relationships': {'inAppPurchaseV2': D('inAppPurchases', C)}}}, True)
terr = [x['id'] for x in api('GET', 'v1/territories?limit=200')['data']]
api('POST', 'v1/inAppPurchaseAvailabilities', {'data': {'type': 'inAppPurchaseAvailabilities', 'attributes': {'availableInNewTerritories': True}, 'relationships': {'inAppPurchase': D('inAppPurchases', C), 'availableTerritories': {'data': [{'type': 'territories', 'id': t} for t in terr]}}}}, True)
u, ponto = f'v2/inAppPurchases/{C}/pricePoints?filter[territory]=PRT&limit=200', None
while u and not ponto:
    r = api('GET', u); ponto = next((x['id'] for x in r['data'] if float(x['attributes']['customerPrice']) == 1.99), None); u = r.get('links', {}).get('next')
r = api('POST', 'v1/inAppPurchasePriceSchedules', {'data': {'type': 'inAppPurchasePriceSchedules', 'relationships': {'inAppPurchase': D('inAppPurchases', C), 'baseTerritory': D('territories', 'PRT'), 'manualPrices': {'data': [{'type': 'inAppPurchasePrices', 'id': '${p}'}]}}}, 'included': [{'type': 'inAppPurchasePrices', 'id': '${p}', 'attributes': {'startDate': None}, 'relationships': {'inAppPurchaseV2': D('inAppPurchases', C), 'inAppPurchasePricePoint': D('inAppPurchasePricePoints', ponto)}}]}, True)
print('preço 1,99 € (base Portugal):', 'posto' if r else 'falhou')
b = open(f'{AQUI}/compra.png', 'rb').read()
s = api('POST', 'v1/inAppPurchaseAppStoreReviewScreenshots', {'data': {'type': 'inAppPurchaseAppStoreReviewScreenshots', 'attributes': {'fileName': 'compra.png', 'fileSize': len(b)}, 'relationships': {'inAppPurchaseV2': D('inAppPurchases', C)}}}, True)
if s:
    for o in s['data']['attributes']['uploadOperations']: urllib.request.urlopen(urllib.request.Request(o['url'], b[o['offset']:o['offset'] + o['length']], {h['name']: h['value'] for h in o['requestHeaders']}, method=o['method'])).read()
    api('PATCH', f'v1/inAppPurchaseAppStoreReviewScreenshots/{s["data"]["id"]}', {'data': {'type': 'inAppPurchaseAppStoreReviewScreenshots', 'id': s['data']['id'], 'attributes': {'uploaded': True, 'sourceFileChecksum': hashlib.md5(b).hexdigest()}}}, True)
time.sleep(20); ver()
