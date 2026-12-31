# Corre no GitHub, dentro do telemóvel Android simulado: abre o jogo, carrega nalguns sítios e fotografa
P=com.vascocanica.rooftopexpress
foto(){ adb exec-out screencap -p > $1.png; python3 -c "
from PIL import Image;i=Image.open('$1.png').convert('RGB');i.thumbnail((1000,1000));i.save('$1.jpg',quality=72)"; echo "FOTO-INICIO $1"; base64 -w 200 $1.jpg; echo FOTO-FIM; }
pip install -q pillow websocket-client 2>/dev/null
js(){ python3 - "$1" <<'Q'
import json,sys,urllib.request,websocket,subprocess
pid=subprocess.run(['adb','shell','pidof','com.vascocanica.rooftopexpress'],capture_output=True,text=True).stdout.strip()
subprocess.run(['adb','forward','tcp:9222','localabstract:webview_devtools_remote_'+pid],stdout=subprocess.DEVNULL)
try:
    t=[x for x in json.load(urllib.request.urlopen('http://localhost:9222/json')) if x['type']=='page' and 'localhost' in x['url']][0]
    w=websocket.create_connection(t['webSocketDebuggerUrl'],suppress_origin=True,timeout=20)
    w.send(json.dumps(dict(id=1,method='Runtime.evaluate',params=dict(expression=sys.argv[1],awaitPromise=True,returnByValue=True))))
    r=json.loads(w.recv())['result'];print('JS',sys.argv[1][:70],'=>',json.dumps(r.get('exceptionDetails',{}).get('exception') or r['result'].get('value'),ensure_ascii=False)[:600])
except Exception as e:print('JS falhou',repr(e)[:200])
Q
}
adb install -r android/app/build/outputs/apk/debug/app-debug.apk; adb logcat -c
adb shell am start -W -n $P/.MainActivity; sleep 25; foto a1
js "[location.href,innerWidth,innerHeight,devicePixelRatio,navigator.userAgent.match(/Chrome\/\d+/)[0],getComputedStyle(document.body).top,Capacitor.getPlatform(),self.VER].join(' ')"
js "Capacitor.nativePromise('Novidades','estado',{}).then(JSON.stringify)"
js "Capacitor.nativePromise('Entrar','chave',{}).then(JSON.stringify)"
js "Capacitor.nativePromise('Compras','estado',{}).then(JSON.stringify,e=>'erro '+e.code+e.message)"
js "Capacitor.nativePromise('Compras','preco',{}).then(JSON.stringify,e=>'erro '+e.code+e.message)"
js "ADS_.try_()"; sleep 20; foto a2
js "localStorage.setItem('liu',JSON.stringify({lang:'pt',tut:true,done:{1:3,2:3,3:3,4:3},seen:{faro:1},gv:1,fe:'ano2027',hd:1}));location.reload();1"; sleep 9; foto a3
js "document.querySelector('#now').click();1"; sleep 9; foto a4
adb shell input keyevent 4; sleep 2; foto a5
js "document.querySelector('#msg').hidden+' pausa'"
js "Capacitor.nativePromise('Novidades','pronto',{}).then(JSON.stringify)"
adb shell am force-stop $P; adb shell am start -W -n $P/.MainActivity; sleep 12
js "Capacitor.nativePromise('Novidades','estado',{}).then(JSON.stringify)"; js "localStorage.liu.length"
adb shell input keyevent 4; sleep 2; adb shell dumpsys activity activities | grep -m1 -i "topResumedActivity"
adb shell input keyevent 3; adb shell am start -W -n $P/.MainActivity; sleep 3
js "Capacitor.nativePromise('Entrar','janela',{url:'https://qrmeyouovtpmiqkxzceu.supabase.co/auth/v1/authorize?provider=google&redirect_to=rooftopexpress%3A%2F%2Flogin&code_challenge=abcabcabcabcabcabcabcabcabcabcabcabcabcabcabc&code_challenge_method=s256'}).then(r=>self.VOLTOU=r.url,e=>self.VOLTOU='erro '+e.code);1"; sleep 15; foto a6
adb shell am start -a android.intent.action.VIEW -d "rooftopexpress://login?code=teste"; sleep 5; js "self.VOLTOU"; foto a7
adb logcat -d | grep -E "AndroidRuntime|FATAL|chromium.*(Uncaught|Error)|Ads *:|Capacitor.*(E|rror)" | cut -c1-240 | tail -30
exit 0
