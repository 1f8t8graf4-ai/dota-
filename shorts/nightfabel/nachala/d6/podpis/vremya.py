"""Время слов. Пока голоса нет — по расчётному темпу (python vremya.py текст.txt слова.json), потом тот же файл делается из записи.

В сценах: at("тебе двадцать девять") — начало этих слов, to(...) — конец, W_ — все слова подряд.
"""
import json, os, re, sys

HERE_ = os.path.dirname(os.path.abspath(__file__))
FILE = os.environ.get("SLOVA", os.path.join(HERE_, "slova.json"))
VOW = "аеёиоуыэюя"
nrm_ = lambda w: re.sub(r"[^а-яёa-z0-9]", "", w.lower()).replace("ё", "е")


def rate(txt, v=5.71, stop=0.17, lead=0.12):
    """Слова с расчётным временем: [слово, начало, конец]."""
    txt = re.sub(r"\[[^\]]*\]", " ", txt)
    out, t = [], lead
    for w in txt.split():
        if not nrm_(w):  # тире держится за прошлое слово
            t += stop
            out[-1][0] += " —"
            continue
        n = max(1, sum(c in VOW for c in w.lower()))
        d = n / v
        out.append([w, round(t, 3), round(t + d * 0.96, 3)])
        t += d
        if w.rstrip("»\"")[-1:] in ".!?:" or w[-1:] in ".!?:":
            t += stop
    return out


if __name__ == "__main__":
    L = rate(open(sys.argv[1]).read())
    json.dump(L, open(sys.argv[2], "w"), ensure_ascii=False)
    print(len(L), "слов,", L[-1][2], "с")
    sys.exit()

SL = json.load(open(FILE))
_N = [nrm_(w) for w, _, _ in SL]


def find(p, n=1, frm=0):
    q = [nrm_(x) for x in p.split() if nrm_(x)]
    for i in range(frm, len(_N) - len(q) + 1):
        if _N[i : i + len(q)] == q:
            n -= 1
            if n == 0:
                return i, i + len(q) - 1
    raise KeyError(p)


def at(p, n=1):
    return SL[find(p, n)[0]][1]


def to(p, n=1):
    return SL[find(p, n)[1]][2]


END = SL[-1][2]
