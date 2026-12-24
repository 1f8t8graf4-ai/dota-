"""Build the offline, local-only dossier from Andrey's three files and our previews."""

from pathlib import Path
import base64, json, html, re
from inspect_clip import root, file
import cv2 as cv
import numpy as np

out = Path.home() / "Downloads"
src = Path(__file__).resolve().parent
parts = [
    (
        471,
        "Винт и основание",
        "На болте видна резьба. Между ключом, опорной пластиной и бетоном есть ступеньки толщины. Такие стыки переживают приближение камеры.",
    ),
    (
        1515,
        "Трасса провода",
        "Провод поворачивает у потолка, зафиксирован хомутами и приходит в коробку. Когда зелёный свет погаснет, геометрия останется понятной.",
    ),
    (
        1695,
        "Конденсат",
        "Четыре тёмные точки крепежа, бортик и холодное пятно в центре. Крупные капли уравновешены мелким туманом. У касания рукой есть конкретное место.",
    ),
    (
        1770,
        "Вентиляция",
        "Глубина получается из решётки, лопастей за ней, утопленной панели и патрубков. По воздуху видно, в какую сторону работает прибор.",
    ),
    (
        2283,
        "Водяной бак",
        "Опорные лапы, обручи, люк с тёмным уплотнением и шкала. Большой прозрачный объём окружён мелкими жёсткими деталями. Так считывается толщина.",
    ),
    (
        2352,
        "Кронштейн под чашей",
        "Косынка доходит до стены. Внизу видны мотор с проводом и красный вентиль. Синий поток соединяет предметы в систему.",
    ),
    (
        2688,
        "Глубина кухни",
        "Фасад, щель, ручка и тонкий блик на ребре. Столешница нависает. Вентиляция остаётся над новым рядом мебели, сохраняя историю ремонта.",
    ),
    (
        3612,
        "Ванна у окна",
        "Мягкий свет бежит под бортом по рёбрам обшивки. Есть кран, три регулятора, ткань через край и пар. Они дают размер, вес и температуру.",
    ),
]
town = [
    (
        0,
        "Три масштаба сразу",
        "У края — настил и подкос. Ниже — фары, снег и машины. Дальше — высотка в синеве. Разная контрастность отделяет улицу от силуэта героя.",
    ),
    (
        681,
        "Погода касается вещей",
        "Часть снега перекрывает камеру. Часть остаётся на кровати. Появляется причина строить крышу. В нашем начале такую роль играют вода на зеркале и след шин.",
    ),
    (
        876,
        "Рост, вес, риск",
        "Мы видим, на какую ступеньку он опирается. Снег сыпется под ботинками. Внизу движется поток машин. Высоту можно почувствовать без подписи.",
    ),
    (
        1035,
        "Повторный ракурс",
        "У того же входа появились перила, настил и верхний свет. Раньше смотрели на руки и ботинки. Теперь герой может спокойно пройти внутрь.",
    ),
    (
        1941,
        "Просвет",
        "Герой темнее окна. Пол остаётся в тени, пока стекло ещё закрыто полосами. Видно, что освещённость зависит от площади проёма.",
    ),
    (
        2874,
        "Ширина комнаты",
        "Контур створки проходит перед героем. Видны нижняя направляющая и торец стойки. Есть куда отъехать двери и где человеку поставить ногу.",
    ),
    (
        3096,
        "Маленькая роль рук",
        "Локти согнуты. Утка вынесена вперёд и отделяется от тёмной кухни. Реакцию даёт вся поза. Отдельный крупный план каждого пальца был бы лишним.",
    ),
    (
        3561,
        "Возврат к улице",
        "Скрытая комната снова выглядит обычной рекламой над потоком. Та же продольная ось помогает понять, насколько мала она относительно города.",
    ),
]
old = [
    (
        "3D",
        125,
        "Сумка · 00:04,17",
        "Верхняя кромка везде одинаково жёсткая. Девять пачек выложены по рядам. Спрятать нижние под мягкими бортами, сделать сгиб у кольца, оставить оттиск веса на коже кресла.",
    ),
    (
        "3D",
        709,
        "Договор · 00:23,63",
        "Сумма и оттиск читаются хорошо. Но штамп уже ушёл и стол превратился в фон. Начать с прибора рядом с папкой, к оттиску подъехать за движением пера.",
    ),
    (
        "3D",
        1056,
        "Клуб · 00:35,20",
        "Виден путь к картине, но повторяются одинаковые секции. Развести уровни, входы, сервировку, проходы персонала и маршрут к сцене. Оставить за перилами людей для масштаба.",
    ),
    (
        "Ink",
        1312,
        "Гибрид · 00:43,73",
        "Кисть поднята вдоль лица, телефон теряется. Главной формой стал прямоугольник стола. Крупность нужна в момент, когда Вадим понимает цену предложения.",
    ),
]


def media(raw, mime):
    return "data:" + mime + ";base64," + base64.b64encode(raw).decode("ascii")


def pic(im):
    return media(
        cv.imencode(".jpg", im, [cv.IMWRITE_JPEG_QUALITY, 94])[1], "image/jpeg"
    )


def card(url, title, text, at=None):
    item = f'<img style="aspect-ratio:9/16" src="{url}" alt="{html.escape(title)}">'
    if at is not None:
        item = f'<button class="jump" data-jump="{at/30}">{item}<time>▶ {at//1800:02d}:{(at//30)%60:02d}.{at%30//3}</time></button>'
    return (
        "<figure>"
        + item
        + "<figcaption><strong>"
        + title
        + "</strong>"
        + text
        + "</figcaption></figure>"
    )


def grab(path, indices):
    result = {}
    cap = cv.VideoCapture(str(path))
    assert cap.isOpened() and abs(cap.get(cv.CAP_PROP_FPS) - 30) < 0.001, path
    for i in range(max(indices) + 1):
        assert cap.grab(), (path, i)
        if i in indices:
            ok, frame = cap.retrieve()
            assert ok
            result[i] = pic(cv.resize(frame, (480, 854), interpolation=cv.INTER_AREA))
    cap.release()
    return result


def make():
    beats = [
        s.split("|") for s in (src / "beats.txt").read_text("utf8").splitlines() if s
    ]
    for b in beats:
        b[0] = float(b[0])
        assert len(b) == 5
    assert len(beats) == 34 and all(a[0] < b[0] for a, b in zip(beats, beats[1:]))
    ref = grab(file, {0, 24, *(e[0] for e in parts + town)})
    past = {
        k: grab(out / f"Zavtra-{k}.mp4", {n for name, n, *_ in old if name == k})
        for k in ("3D", "Ink")
    }
    bars = []
    measures = []
    for label, series in zip(
        ("Билборд", "Reel · слева", "Reel · справа"),
        json.loads((root / "motion.json").read_text()),
    ):
        frames = [x for x in series if 0 < x[0] < 60]
        values = [x[1] for x in frames if x[1] is not None]
        assert len(frames) == 599
        med = np.median(values)
        if not bars:
            high = med
        bars.append(
            f'<div style="--w:{med/high*100:.1f}%">{label}<b>'
            + f"{med:.2f}".replace(".", ",")
            + "%</b></div>"
        )
        measures.append(f"{label} — {len(values)} пар")
    fields = dict(
        P0=ref[0],
        START=ref[24],
        RUSH=grab(src.parent / "rush/Zavtra-Rush.mp4", {24})[24],
        REEL=grab(out / "Zavtra-3D.mp4", {24})[24],
        OPENING=(src / "opening.html").read_text("utf8"),
        DATA=json.dumps(beats, ensure_ascii=False).replace("</", "<\\/"),
        JS=(root / "study.js").read_text("utf8"),
        PARTS="".join(card(ref[i], t, s, i) for i, t, s in parts),
        TOWN="".join(card(ref[i], t, s, i) for i, t, s in town),
        OLD="".join(card(past[k][i], t, s) for k, i, t, s in old),
        BARS="".join(bars),
        STATS=", ".join(measures) + ".",
    )
    for key, path in [
        ("VIDEO", file),
        ("TRAVEL", out / "NF-Desk.mp4"),
        ("INK", out / "NF-Call.mp4"),
        ("PAIR", root / "opening.mp4"),
    ]:
        fields[key] = media(path.read_bytes(), "video/mp4")
    for k, n in [
        ("CALL", "call.png"),
        ("DESK", "detail.png"),
        ("OFFICE", "office.png"),
        ("GRIP", "grip.jpg"),
    ]:
        im = cv.imread(str(root / n))
        fields[k] = pic(im)
    s = (
        (src / "report.html")
        .read_text("utf8")
        .replace("@@OPENING@@", fields["OPENING"])
    )
    result = re.sub(r"@@([A-Z0-9]+)@@", lambda m: fields[m[1]], s)
    target = out / "Billboard-Study.html"
    target.write_text(result, encoding="utf8")
    print(target, target.stat().st_size)


if __name__ == "__main__":
    make()
