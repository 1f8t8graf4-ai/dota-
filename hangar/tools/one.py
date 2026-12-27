"""Весь код сайта одним файлом HTML: показать кому‑нибудь или отдать на разбор.
Открывается двойным щелчком. Картинки, модели, звуки и таблицы берёт из репозитория, поэтому нужен интернет.
Запуск: python3 tools/one.py <файл.html> [коммит]   (коммит должен быть уже отправлен на GitHub)"""
import os, re, subprocess, sys

S = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + '/'
rd = lambda f: open(S + f, encoding='utf-8').read()

ABOUT = """<!--
ВЫКАТКА. Сайт про самолёты War Thunder: справочник и тренажёр в браузере, без сборщиков, на чистом JavaScript и three.js.

Для кого: новичок. 428 машин (все премиумные самолёты, СССР с 6 по 9 ранг и вертолёты), 512 ракет, бомб и торпед, 123 пушки.
Разделы: Техника, Оружие, Уроки, Словарь, Кнопки, поиск.
Адреса: #home, #planes, #p/<самолёт>, #arms/<группа>, #w/<оружие>, #v/<танк>, #e/<мотор>, #engines, #vint/mi, #f/<фирма>, #learn, #l/<урок>, #dict/<слово>, #keys

Что где в этом файле, по порядку:
  1. стили
  2. разметка страницы: шапка и подвал, всё остальное рисует код
  3. ядро и страницы: %(pages)s
  4. тексты: %(texts)s
  5. грузится, только когда нужно (3D, уроки, радар): %(lazy)s

Картинок, моделей, звуков и таблиц с цифрами самолётов внутри нет, они подгружаются по ссылкам.
Цифры и картинки самолётов: файлы War Thunder, © Gaijin Games.
-->
"""


def main():
    out = sys.argv[1]
    sha = sys.argv[2] if len(sys.argv) > 2 else 'HEAD'
    if not re.fullmatch('[0-9a-f]{40}', sha):
        sha = subprocess.check_output(['git', '-C', S, 'rev-parse', sha], text=True).strip()
    base = 'https://raw.githubusercontent.com/1f8t8graf4-ai/dota-/' + sha + '/hangar/'
    links = lambda t: re.sub(r'(?<![\w/.\-])((?:img/(?:s/|b/|w/|v/|top/|h/|eng/|ground\.)|m/(?:v/|t/|g/|s/|meta\.)|snd/))', lambda m: base + m.group(1), t)

    page = rd('index.html')
    first = re.findall(r'<script src="([^"]+)" defer></script>\n', page)
    go = [f for f in first if f == 'js/go.js']
    texts = [f for f in first if f.startswith('data/')]
    pages = [f for f in first if f not in go + texts]
    lazy = ['js/' + f for f in ('v3d.js', 'inside.js', 'ord.js', 'tank.js', 'snd.js', 'world.js', 'fly.js', 'lessons.js', 'game.js', 'tour.js', 'fit.js', 'sys.js', 'live.js', 'mech.js', 'm-jet.js', 'm-rot.js', 'm-rad.js', 'm-vee.js', 'm-etc.js')] + ['data/ordspec.js']

    def code(f):
        t = links(rd(f))
        if f == 'js/core.js':
            a = re.search(r'X\.js = function \(u\).*?\n', t).group(0)
            t = t.replace(a, "X.js = function (u) { return js[u] = js[u] || new Promise(function (ok, no) { var e = D.querySelector('script[data-src=\"' + u + '\"]'); (e ? Promise.resolve(e.textContent) : fetch('" + base + "' + u).then(function (r) { if (!r.ok) throw new Error(u); return r.text(); })).then(function (t) { var s = D.createElement('script'); s.textContent = t; D.head.appendChild(s); ok(); }).catch(function (e) { delete js[u]; no(e); }); }); };\n")
            b = "fetch(u + '?' + V)"
            assert t.count(b) == 1
            t = t.replace(b, "fetch((/^https:/.test(u) ? '' : '" + base + "') + u)")
        if f == 'js/tour.js':
            t = t.replace('new Image()', "Object.assign(new Image(), { crossOrigin: 'anonymous' })")
        assert '</script' not in t and '<!--' not in t, f
        return t.strip() + '\n'

    css = re.sub(r'url\(\.\./fonts/', 'url(' + base + 'fonts/', rd('css/fonts.css')) + '\n' + links(rd('css/app.css'))
    head = {'pages': ', '.join(os.path.basename(f) for f in pages + go), 'texts': ', '.join(os.path.basename(f) for f in texts), 'lazy': ', '.join(os.path.basename(f) for f in lazy)}
    page = re.sub(r'<link rel="preload"[^>]*>\n', '', page)
    page = page.replace('<link rel="stylesheet" href="css/fonts.css">\n<link rel="stylesheet" href="css/app.css">\n', '<style>\n' + css.strip() + '\n</style>\n')
    page = re.sub(r'<script src="[^"]+" defer></script>\n', '', page)
    assert 'stylesheet' not in page.split('</style>')[1]
    tag = lambda f, a='': '\n<script%s>\n/* ===== %s ===== */\n%s</script>\n' % (a, f, code(f))
    body = ''.join(tag(f, ' type="text/plain" data-src="' + f + '"') for f in lazy)
    page = page.replace('</body>', ''.join(tag(f) for f in pages if f != 'js/keys.js') + ''.join(map(tag, texts)) + tag('js/keys.js') + body + ''.join(map(tag, go)) + '</body>')
    page = page.replace('<!doctype html>\n', '<!doctype html>\n' + ABOUT % head, 1)
    open(out, 'w', encoding='utf-8').write(page)
    print(out, os.path.getsize(out) // 1024, 'КБ,', len(page), 'знаков, коммит', sha[:7])


main()
