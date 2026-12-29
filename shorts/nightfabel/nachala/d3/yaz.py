"""Язык надписей в кадре. YAZ=en|de — берёт перевод из d3/nadpisi.tsv (рус, en, de), без YAZ всё как было.

T(s) — перевод строки; W(s) — во сколько раз ужать, чтобы перевод занял место русской надписи.
Русские строки без перевода пишутся в $YAZ_LOG, чтобы ничего не осталось незамеченным.
"""
import os
import re

import kit

YAZ = os.environ.get("YAZ", "")
_T, _N = {}, set()
TESNO = {"ВУДУ": 0.88}  # объёмные вывески в рамке: переводу нужен воздух по краям
SVOB = {"НА", "ПЕНСИЮ"}  # эти строки сцена сама вписывает в место
if YAZ:
    for r in open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "nadpisi.tsv"), encoding="utf8"):
        r = r.rstrip("\n").split("\t")
        if len(r) >= 3 and r[0] and not r[0].startswith("#"):
            _T[r[0]] = r[1 if YAZ == "en" else 2]


def T(s):
    if not YAZ or not isinstance(s, str):
        return s
    if s in _T:
        return _T[s]
    if YAZ == "en":  # деньги по-английски: $300,000
        t = re.sub(r"(\d{1,3}(?:[ \u00a0]\d{3})+|\d+)[ \u00a0]([€$])", lambda m: m[2] + re.sub(r"[ \u00a0]", ",", m[1]), s)
        if t != s:
            return t
    if "№" in s and not re.search("[А-Яа-яЁё]", s):
        return s.replace("№ ", "№").replace("№", "No. " if YAZ == "en" else "Nr. ").strip()
    if s not in _N and re.search("[А-Яа-яЁё]", s):
        _N.add(s)
        p = os.environ.get("YAZ_LOG")
        if p:
            with open(p, "a", encoding="utf8") as f:
                f.write(s.replace("\n", "\\n") + "\n")
    return s


def W(s, f, zapas=1.05):
    t = T(s)
    if t == s or s in SVOB:
        return 1.0
    q = kit.font(f, 100)
    a, b = q.measureText(s), q.measureText(t)
    return min(1.0, a * (zapas if len(s) > 3 else 1.30) / b) if b else 1.0
