"""Assina a app para a loja e envia-a para a App Store Connect.
Não usa a assinatura na nuvem da Apple: ela estraga nomes com acentos (Caniça) e o envio é recusado (90035).
Cria um certificado só para este envio e anula-o no fim. A Apple volta a assinar a app, por isso as versões enviadas continuam válidas."""
import base64, glob, json, os, plistlib, secrets, shutil, subprocess, sys, time, urllib.error, urllib.request
import jwt
from cryptography import x509
from cryptography.hazmat.primitives import hashes, serialization
from cryptography.hazmat.primitives.asymmetric import rsa
from cryptography.x509.oid import NameOID

KID, ISS, TEAM = (os.environ[k].strip() for k in ('KID', 'ISS', 'TEAM'))
KEY = os.environ['CHAVE'].strip() + '\n'
sys.stdout.reconfigure(line_buffering=True)
BUNDLE = 'com.vascocanica.rooftopexpress'
APP = os.path.abspath(sys.argv[1])
T = os.path.join(os.environ['RUNNER_TEMP'], 'assinar'); os.makedirs(T, mode=0o700, exist_ok=True)
f = lambda n: os.path.join(T, n)

def run(*a, check=True, quiet=False, limite=None):
    p = subprocess.run(a, text=True, capture_output=True, timeout=limite)
    if p.returncode and check: raise SystemExit(f'falhou {a[0]} {a[1]}: {p.stderr[-1500:]}')
    return p

def api(method, path, body=None, soft=False):
    now = int(time.time())
    tok = jwt.encode({'iss': ISS, 'iat': now, 'exp': now + 600, 'aud': 'appstoreconnect-v1'}, KEY, 'ES256', {'kid': KID})
    q = urllib.request.Request('https://api.appstoreconnect.apple.com' + path, json.dumps(body).encode() if body else None, {'Authorization': 'Bearer ' + tok, 'Content-Type': 'application/json'}, method=method)
    try:
        d = urllib.request.urlopen(q, timeout=90).read(); return json.loads(d) if d else None
    except urllib.error.HTTPError as e:
        m = f'{method} {path}: {e.code} {e.read().decode()[:800]}'
        if soft: print(m); return None
        raise SystemExit(m)

cert_id = prof_id = None
kc = f('loja.keychain-db')
try:
    b = [x for x in api('GET', f'/v1/bundleIds?filter[identifier]={BUNDLE}')['data'] if x['attributes']['identifier'] == BUNDLE][0]['id']
    print('Apple ID da app:', [x['id'] for x in api('GET', f'/v1/apps?filter[bundleId]={BUNDLE}')['data']])
    k = rsa.generate_private_key(65537, 2048)
    csr = x509.CertificateSigningRequestBuilder().subject_name(x509.Name([x509.NameAttribute(NameOID.COMMON_NAME, 'Rooftop Express CI')])).sign(k, hashes.SHA256())
    c = api('POST', '/v1/certificates', {'data': {'type': 'certificates', 'attributes': {'certificateType': 'DISTRIBUTION', 'csrContent': csr.public_bytes(serialization.Encoding.PEM).decode()}}})['data']
    cert_id = c['id']; der = base64.b64decode(c['attributes']['certificateContent']); crt = x509.load_der_x509_certificate(der)
    print('certificado criado; emissor:', crt.issuer.get_attributes_for_oid(NameOID.ORGANIZATIONAL_UNIT_NAME)[0].value)
    p = api('POST', '/v1/profiles', {'data': {'type': 'profiles', 'attributes': {'name': f'Rooftop Express CI {int(time.time())}', 'profileType': 'IOS_APP_STORE'}, 'relationships': {'bundleId': {'data': {'type': 'bundleIds', 'id': b}}, 'certificates': {'data': [{'type': 'certificates', 'id': cert_id}]}}}})['data']
    prof_id = p['id']; prof = base64.b64decode(p['attributes']['profileContent']); open(f('p.mobileprovision'), 'wb').write(prof)
    allowed = plistlib.loads(subprocess.check_output(['security', 'cms', '-D', '-i', f('p.mobileprovision')], stderr=subprocess.DEVNULL))['Entitlements']
    assert allowed.get('com.apple.developer.applesignin'), 'o perfil não tem o Sign In with Apple'
    ent = {'application-identifier': f'{TEAM}.{BUNDLE}', 'com.apple.developer.team-identifier': TEAM, 'com.apple.developer.applesignin': ['Default'], 'get-task-allow': False, 'beta-reports-active': True}
    plistlib.dump(ent, open(f('e.plist'), 'wb'))
    # chaveiro temporário
    pw = secrets.token_hex(16)
    open(f('k.pem'), 'wb').write(k.private_bytes(serialization.Encoding.PEM, serialization.PrivateFormat.TraditionalOpenSSL, serialization.NoEncryption())); os.chmod(f('k.pem'), 0o600)
    open(f('c.cer'), 'wb').write(der)
    run('security', 'create-keychain', '-p', pw, kc); run('security', 'set-keychain-settings', '-lut', '3600', kc); run('security', 'unlock-keychain', '-p', pw, kc)
    ou = crt.issuer.get_attributes_for_oid(NameOID.ORGANIZATIONAL_UNIT_NAME)[0].value
    run('curl', '-fsSo', f('w.cer'), f'https://www.apple.com/certificateauthority/AppleWWDRCA{ou}.cer')
    run('security', 'import', f('w.cer'), '-k', kc)
    run('security', 'import', f('k.pem'), '-k', kc, '-T', '/usr/bin/codesign'); run('security', 'import', f('c.cer'), '-k', kc)
    run('security', 'set-key-partition-list', '-S', 'apple-tool:,apple:', '-s', '-k', pw, kc)
    old = [x.strip().strip('"') for x in run('security', 'list-keychains', '-d', 'user').stdout.splitlines()]
    run('security', 'list-keychains', '-d', 'user', '-s', kc, *old)
    sha = crt.fingerprint(hashes.SHA1()).hex().upper()
    def sign(path, extra=()):
        i = plistlib.load(open(path + '/Info.plist', 'rb'))['CFBundleIdentifier']
        r = f'=designated => anchor apple generic and identifier "{i}" and certificate leaf[subject.OU] = "{TEAM}" and certificate 1[field.1.2.840.113635.100.6.2.1] exists'
        run('codesign', '-f', '-s', sha, '--keychain', kc, '--timestamp=none', '-r', r, *extra, path)
        v = run('codesign', '--verify', '--strict', '-vv', path, check=False); print(os.path.basename(path), v.stderr.strip().replace(path, '').replace('\n', ' |'))
        assert v.returncode == 0
    shutil.copy(f('p.mobileprovision'), APP + '/embedded.mobileprovision')
    for x in sorted(glob.glob(APP + '/Frameworks/*.framework')): sign(x)
    sign(APP, ('--entitlements', f('e.plist')))
    os.makedirs(f('i/Payload')); run('cp', '-R', APP, f('i/Payload/'))
    subprocess.check_call(['zip', '-qry', f('app.ipa'), 'Payload'], cwd=f('i'))
    d = os.path.expanduser('~/.appstoreconnect/private_keys'); os.makedirs(d, exist_ok=True); kp = f'{d}/AuthKey_{KID}.p8'
    open(kp, 'w').write(KEY); os.chmod(kp, 0o600)
    u = run('xcrun', 'altool', '--upload-app', '-f', f('app.ipa'), '-t', 'ios', '--apiKey', KID, '--apiIssuer', ISS, check=False, limite=900)
    os.remove(kp); print((u.stdout + u.stderr)[-3500:])
    if u.returncode: raise SystemExit('ENVIO RECUSADO')
    print('ENVIADA')
finally:
    shutil.rmtree(os.path.expanduser('~/.appstoreconnect'), ignore_errors=True)
    if prof_id: api('DELETE', f'/v1/profiles/{prof_id}', soft=True)
    if cert_id: api('DELETE', f'/v1/certificates/{cert_id}', soft=True)
    run('security', 'delete-keychain', kc, check=False)
    shutil.rmtree(T, ignore_errors=True)
