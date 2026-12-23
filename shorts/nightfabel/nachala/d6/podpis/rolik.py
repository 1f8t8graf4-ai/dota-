"""Ролик «Подпись» целиком: все сцены по порядку слов."""
import r01, r02, r03, r04, r05, r06, r07
from baza import TITLES

SHOTS = r01.SHOTS + r02.SHOTS + r03.SHOTS + r04.SHOTS[:3] + r05.SHOTS[:1] + r04.SHOTS[3:] + r05.SHOTS[1:] + r06.SHOTS + r07.SHOTS
DUR = r07.DUR
top = r02.top
if __name__ == "__main__":
    for f, a, tr in SHOTS:
        print(f"{a:7.2f}  {f.__name__:6s} {tr}")
