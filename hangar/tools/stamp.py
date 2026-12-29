"""Метка версии нового сайта: python3 hangar/tools/stamp.py
Пишет ver.txt и в new/index.html адреса файлов с меткой, чтобы браузер не путал старые и новые."""
import hashlib, json, os, re, time
from datetime import datetime
from zoneinfo import ZoneInfo
N = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'new')
h = lambda p: hashlib.md5(open(os.path.join(N, p), 'rb').read()).hexdigest()[:8]
now = int(time.time()); d = datetime.fromtimestamp(now, ZoneInfo('Europe/Berlin'))
js = sorted(f for f in os.listdir(N + '/js') if f.endswith('.js'))
m4 = sorted({f.rsplit('.', 1)[0] for f in os.listdir(N + '/m4') if f.endswith('.bin')})
imp = {f'./js/{f}': f'./js/{f}?v={h("js/" + f)}' for f in js}
m = {n: hashlib.md5((h(f'm4/{n}.bin') + h(f'm4/{n}.json')).encode()).hexdigest()[:8] for n in m4}
m.update({f: h('m4/' + f) for f in sorted(os.listdir(N + '/m4')) if f.endswith('.webp') and f[0] in 'cd' and not f.startswith('d-')})   # листы краски и надписей
s = f"""<!--V-->
<script>window.VKV={{v:{now},t:'{d:%d.%m, %H:%M}'}};window.VKH={json.dumps(m, separators=(',', ':'))}</script>
<script type="importmap">{json.dumps({'imports': imp}, separators=(',', ':'))}</script>
<link rel="stylesheet" href="css/site.css?v={h('css/site.css')}">
<link rel="modulepreload" href="js/data.js?v={h('js/data.js')}">
<!--/V-->"""
p = N + '/index.html'; t = open(p).read()
t = re.sub(r'<!--V-->.*?<!--/V-->', lambda _: s, t, flags=re.S)
t = re.sub(r'src="js/app\.js[^"]*"', f'src="js/app.js?v={h("js/app.js")}"', t)
open(p, 'w').write(t); open(N + '/ver.txt', 'w').write(str(now)); print('версия', f'{d:%d.%m, %H:%M}', now)
