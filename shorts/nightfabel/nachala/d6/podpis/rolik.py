"""Ролик «Подпись» целиком: все сцены по порядку слов."""
import r01, r02, r03, r04, r05, r06, r07, r08, r09, r10, r11, r12, r13

SHOTS = r01.SHOTS + r02.SHOTS + r03.SHOTS + r04.SHOTS[:3] + r05.SHOTS[:1] + r04.SHOTS[3:] + r05.SHOTS[1:]
for m_ in (r06, r07, r08, r09, r10, r11, r12, r13):
    SHOTS = SHOTS + m_.SHOTS
DUR = r13.DUR


def top(c, t):
    """Счётчик 3-2-1 в начале и он же в конце."""
    r02.top(c, t)
    r13.top(c, t)


if __name__ == "__main__":
    for f, a, tr in SHOTS:
        print(f"{a:7.2f}  {f.__name__:6s} {tr}")
    A = [a for _, a, _ in SHOTS]
    assert A == sorted(A), "сцены не по порядку"
    print("длина %.2f, планов %d" % (DUR, len(A)))
