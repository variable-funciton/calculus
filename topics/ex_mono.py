"""発展の演習の追加(漸化式と極限, 定数の分離, 凸性, 積の形の極限). 関数と数値は自作で, 本の問題は写していない

EXTRA_APPL (IIA 2章) 定数の分離と解の個数 / 凸性を使う最大・最小
EXTRA_PROD (IIA 3章) 積の形の極限
EXTRA_REC (IIIA 1章) 1次の漸化式の極限 / 漸化式の極限値 / 数列の近づき方
ex_adv1.py, ex_adv2.py の REGISTRY に加える. Choice.value は検算用の式. graph は worksheet.py.
"""
from fractions import Fraction

from topics.ex_applied import srt
from topics.ex_core import ProblemType, Retry, lin_tex, tex_fr
from topics.ex_dbl1 import num
from topics.ex_ode1 import co1, mk
from topics.ex_phys import area, trace

F = Fraction
LV = "発展"


def line_k(base, x, lo, hi, k0):
    """曲線 base = 0 (y = f(x) の分母をはらった式)と, 動く直線 y = k"""
    return dict(kind="level2", free=True, e="y-k", base=base, view=[float(x[0]), float(x[1]), float(lo), float(hi)], k=dict(name="k", min=float(lo), max=float(hi), init=float(k0)), note="青は曲線 y = f(x), 橙は直線 y = k. k を動かして, 共有点の個数を数えよう.")


def web(e, a, x, r, n=4):
    return dict(kind="cobweb", e=e, a=float(a), x=[float(z) for z in x], r=[float(z) for z in r], n=n)


# ------------------------------------------------------------
# 数学IIA 2章
# ------------------------------------------------------------
def g_sep(rng):
    """f(x) = k の解の個数. 境目の値を B とする"""
    k, a, m = rng.choice(["log", "log", "ex", "xe", "x2e", "ex2"]), rng.choice([1, 2, 3]), rng.choice([1, 2, 3, 4])
    ea = f"e^{{{co1(a)}x}}"
    lo, hi = (lambda t: f"0<k<{t}"), (lambda t: f"k>{t}")
    frac = lambda p, q: rf"\dfrac{{{p}}}{{{q}}}"                                              # noqa: E731
    if k == "log":
        eq, f, n = f"\\log x=k{'x' if m == 1 else f'x^{m}'}", rf"\dfrac{{\log x}}{{{'x' if m == 1 else f'x^{m}'}}}", 2
        B, v, w = frac(1, f"{co1(m)}e"), f"1/({m}*exp(1))", lo
        oth = [(frac(1, "e") if m > 1 else frac(1, "2e"), "1/exp(1)" if m > 1 else "1/(2*exp(1))"), (frac(m, "e") if m > 1 else "e", f"{m}/exp(1)" if m > 1 else "exp(1)")]
        sol = f"$x={'e' if m == 1 else f'e^{{' + chr(92) + f'frac1{m}}}'}$ で極大値 ${B}$ をとり, $x\\to +0$ で $f(x)\\to-\\infty$, $x\\to\\infty$ で $f(x)\\to 0$."
        g = line_k(f"x**{m}*y-log(x)", (0.02, [0, 12, 5, 3.5, 3][m]), -0.5 / m, 0.6 / m, 0.2 / m)
    elif k == "ex":
        eq, f, n, B, v, w = f"{ea}=kx", rf"\dfrac{{{ea}}}{{x}}", 2, f"{co1(a)}e", f"{a}*exp(1)", hi
        oth = [("e" if a > 1 else "2e", "exp(1)" if a > 1 else "2*exp(1)"), (frac("e", a) if a > 1 else frac("e", 2), f"exp(1)/{max(a, 2)}")]
        sol = f"$x<0$ では $f(x)<0$ で減少する. $x>0$ では $x={tex_fr(F(1, a))}$ で極小値 ${B}$ をとり, $x\\to +0$ と $x\\to\\infty$ で $f(x)\\to\\infty$."
        g = line_k(f"x*y-exp({a}*x)", (-3.0 / a, 3.0 / a), -3.0 * a, 8.0 * a, 4.0 * a)
    elif k == "xe":
        eq, f, n, B, v, w = f"x=k{ea}", f"xe^{{-{co1(a)}x}}", 2, frac(1, f"{co1(a)}e"), f"1/({a}*exp(1))", lo
        oth = [(frac(1, "e") if a > 1 else frac(1, "2e"), "1/exp(1)" if a > 1 else "1/(2*exp(1))"), (frac(a, "e") if a > 1 else "e", f"{a}/exp(1)" if a > 1 else "exp(1)")]
        sol = f"$x={tex_fr(F(1, a))}$ で極大値 ${B}$ をとり, $x\\to-\\infty$ で $f(x)\\to-\\infty$, $x\\to\\infty$ で $f(x)\\to 0$."
        g = line_k(f"y-x*exp(-{a}*x)", (-0.5 / a, 6.0 / a), -0.3 / a, 0.5 / a, 0.2 / a)
    elif k == "x2e":
        eq, f, n, w = f"x^2=k{ea}", f"x^2e^{{-{co1(a)}x}}", 3, lo
        c = F(4, a * a)
        B, v = frac(c.numerator, ("" if c.denominator == 1 else str(c.denominator)) + "e^2"), f"{c}/exp(2)"
        oth = [(frac(a if a > 1 else 2, "e^2"), f"{max(a, 2)}/exp(2)"), (frac(1, "e") if a > 1 else frac(4, "e"), "1/exp(1)" if a > 1 else "4/exp(1)")]
        sol = f"$x=0$ で極小値 $0$, $x={tex_fr(F(2, a))}$ で極大値 ${B}$ をとり, $x\\to-\\infty$ で $f(x)\\to\\infty$, $x\\to\\infty$ で $f(x)\\to 0$."
        g = line_k(f"y-x**2*exp(-{a}*x)", (-1.0 / a, 8.0 / a), -0.2 / a ** 2, 0.9 / a ** 2, 0.3 / a ** 2)
    else:
        eq, f, n, w = f"{ea}=kx^2", rf"\dfrac{{{ea}}}{{x^2}}", 3, hi
        c = F(a * a, 4)
        B, v = rf"\dfrac{{{'' if c.numerator == 1 else c.numerator}e^2}}{{{c.denominator}}}" if c.denominator > 1 else f"{co1(c.numerator)}e^2", f"{c}*exp(2)"
        oth = [(rf"\dfrac{{{co1(a)}e}}{{2}}", f"{a}*exp(1)/2"), (f"{co1(a * a)}e^2" if a != 2 else "4e^2", f"{a * a}*exp(2)")]
        sol = f"$x<0$ では増加し, $0$ から $\\infty$ までの値をとる. $x>0$ では $x={tex_fr(F(2, a))}$ で極小値 ${B}$ をとり, $x\\to +0$ と $x\\to\\infty$ で $f(x)\\to\\infty$."
        g = line_k(f"x**2*y-exp({a}*x)", (-4.0 / a, 5.0 / a), -0.5 * a * a, 4.0 * a * a, 2.5 * a * a)
    Z = lambda s, c_, u: (u(s), f"{c_}+{1000 if u is hi else 0}")                               # noqa: E731
    bad = [(Z(B, v, hi if w is lo else lo), "共有点の個数を, グラフでもう一度数えよう."), ((f"k<{B}", f"{v}+5000"), "$k\\leqq 0$ の場合も, グラフで確かめよう."), (Z(*oth[0], w), "極値を計算し直そう."), (Z(*oth[1], w), "極値を計算し直そう.")]
    return mk("定数の分離と解の個数", LV, f"方程式 ${eq}$ が異なる ${n}$ 個の実数解をもつような, 定数 $k$ の値の範囲を求めよ.", Z(B, v, w), bad,
              [f"$f(x)=k$ の形に変形する. ここでは $f(x)={f}$.", "$y=f(x)$ の増減, 極値と, 定義域の端での極限を調べ, 直線 $y=k$ との共有点を数える."], [f"$f(x)={f}$ とおく. {sol}", f"$y=k$ との共有点が ${n}$ 個となるのは ${w(B)}$."], dict(eq=eq, n=n), g)


def g_cvx(rng):
    """x + y = s のときの f(x) + f(y)"""
    k, s = rng.choice(["inv", "log", "root", "exp", "pow", "sin"]), rng.choice([2, 3, 4, 5, 6, 8, 10])
    dom, c = "x>0,\\ y>0", f"x+y={s}"
    if k == "inv":
        p = rng.choice([1, 2, 3])
        f, e, mm, ok = rf"\dfrac{{{p}}}{{x}}+\dfrac{{{p}}}{{y}}", f"{p}/x", "最小値", num(F(4 * p, s))
        bad = [(num(F(2 * p, s)), "$x=y$ のときの値は, 2つの項の和である."), (num(F(p, s)), "$x=y=\\dfrac{s}2$ を代入しよう."), (num(F(8 * p, s)), "代入した後の分数の計算を確かめよう."), (num(F(4 * p, s) + 1), "計算を確かめよう.")]
        d2 = "$x>0$ で $\\dfrac1x$ は下に凸"
    elif k == "log":
        L = lambda a, x: (rf"{co1(a)}\log {tex_fr(x)}" if F(x).denominator == 1 else rf"{co1(a)}\log\dfrac{{{F(x).numerator}}}{{{F(x).denominator}}}", f"{a}*log({F(x)})")    # noqa: E731
        if s == 2:
            raise Retry
        f, e, mm, ok = r"\log x+\log y", "log(x)", "最大値", L(2, F(s, 2))
        bad = [(L(1, F(s, 2)), "$x=y$ のときの値は, 2つの項の和である."), (L(2, s), "$x=y=\\dfrac{s}2$ を代入しよう."), (L(1, s), "$\\log x+\\log y$ は $\\log(x+y)$ ではない."), (num(0), "計算を確かめよう.")]
        d2 = "$\\log x$ は上に凸"
    elif k == "root":
        s *= rng.choice([1, 2])
        c = f"x+y={s}"
        n, t = 2 * s, 1
        for q in (2, 3, 5):
            while n % (q * q) == 0:
                n, t = n // (q * q), t * q
        R = lambda z: num(z * t) if n == 1 else srt(z * t, n)                                 # noqa: E731
        f, e, mm, ok = r"\sqrt x+\sqrt y", "sqrt(x)", "最大値", R(1)
        bad = [(R(F(1, 2)), "$x=y$ のときの値は, 2つの項の和である."), (srt(1, s) if s not in (4, 9, 16) else num(int(s ** .5)), "これは $x=0$ または $y=0$ に近づけたときの値である."), (R(2), "計算を確かめよう."), (num(s), "$x=y=\\dfrac{s}2$ を代入しよう.")]
        d2 = "$\\sqrt x$ は上に凸"
    elif k == "exp":
        h = F(s, 2)
        X = lambda a, u: (f"{co1(a)}e" + ("" if u == 1 else f"^{{{u.numerator if u.denominator == 1 else chr(92) + f'frac{{{u.numerator}}}{{{u.denominator}}}'}}}"), f"{a}*exp({u})")    # noqa: E731
        dom, f, e, mm, ok = None, "e^x+e^y", "exp(x)", "最小値", X(2, h)
        bad = [(X(1, h), "$x=y$ のときの値は, 2つの項の和である."), (X(1, F(s)), "$e^x+e^y$ は $e^{x+y}$ ではない."), (X(2, F(s)), "$x=y=\\dfrac{s}2$ を代入しよう."), ((f"1+e^{{{s}}}", f"1+exp({s})"), "これは $x=0$ のときの値である.")]
        d2 = "$e^x$ は下に凸"
    elif k == "pow":
        m = rng.choice([3, 4])
        v = 2 * F(s, 2) ** m
        if v.denominator > 1 or s > 6:
            raise Retry
        f, e, mm, ok = f"x^{m}+y^{m}", f"x**{m}", "最小値", num(v)
        bad = [(num(v / 2), "$x=y$ のときの値は, 2つの項の和である."), (num(s ** m), "これは $x=0$ または $y=0$ に近づけたときの値である."), (num(F(s * s, 2) if F(s * s, 2) != v else v + 2), "指数を確かめよう."), (num(2 * v), "計算を確かめよう.")]
        d2 = f"$x>0$ で $x^{m}$ は下に凸"
    else:
        t, a, r = rng.choice([(r"\dfrac\pi3", "pi/3", (F(1, 1), 1)), (r"\dfrac{2\pi}3", "2*pi/3", (F(1), 3)), (r"\dfrac\pi2", "pi/2", (F(1), 2))])
        p = rng.choice([1, 2, 3, 4])
        V = lambda z: num(z * p * r[0]) if r[1] == 1 else srt(z * p * r[0], r[1])             # noqa: E731
        c, s = f"x+y={t}", None
        q = co1(p)
        f, e, mm, ok = rf"{q}\sin x+{q}\sin y", f"{p}*sin(x)", "最大値", V(1)
        bad = [(V(F(1, 2)), "$x=y$ のときの値は, 2つの項の和である."), (num(2 * p), "$\\sin x=\\sin y=1$ とはできない. 条件を確かめよう."), (V(2), "計算を確かめよう."), (srt(F(p, 2), 3) if r[1] != 3 else num(p), "$\\sin$ の値を確かめよう.")]
        d2 = "$0<x<\\pi$ で $\\sin x$ は上に凸"
        half = {"pi/3": r"\dfrac\pi6", "2*pi/3": r"\dfrac\pi3", "pi/2": r"\dfrac\pi4"}[a]
    S = a.replace("pi", "3.141592653589793") if k == "sin" else str(s)
    Sv = float(eval(S))
    hv = half if k == "sin" else tex_fr(F(s, 2))
    lo, hi = (0.02 * Sv, 0.98 * Sv) if k != "exp" else (Sv / 2 - 2, Sv / 2 + 2)
    g = trace(f"{e}+{e.replace('exp', 'EXP').replace('x', f'({S}-x)').replace('EXP', 'exp')}", (lo, hi), lo + 0.2 * (hi - lo), note="横軸は x (y は条件から決まる). x = y のときに最大・最小になることを確かめよう.")
    return mk("凸性を使う最大・最小", LV, ("" if dom is None else f"${dom}$ とする. ") + f"${c}$ のとき, ${f}$ の{mm}を求めよ.", ok, bad,
              [f"{d2}である.", "下に凸な関数では $\\dfrac{f(x)+f(y)}2\\geqq f\\left(\\dfrac{x+y}2\\right)$, 上に凸な関数では不等号が逆になる."],
              [f"{d2}なので, $x=y={hv}$ のとき{mm}をとる.", f"{mm}は ${ok[0]}$."], dict(k=k), g)


# ------------------------------------------------------------
# 数学IIA 3章
# ------------------------------------------------------------
def g_prod(rng):
    k = rng.choice(["fac", "fac", "lin", "lin"])
    if k == "fac":
        a, b = rng.choice([(1, 1), (2, 1), (3, 1), (1, 2), (2, 2), (4, 1)])
        t, up = ("" if a == 1 else str(a)), ("" if b == 1 else str(b))
        st = rf"\lim_{{n\to\infty}}\frac1n\sqrt[n]{{({t}n+1)({t}n+2)\cdots({a + 1}n)}}" if b == 1 else rf"\lim_{{n\to\infty}}\frac1{{n^{b}}}\sqrt[n]{{({t}n+1)({t}n+2)\cdots({a + b}n)}}"
        c = F((a + b) ** (a + b), a ** a)
        P = lambda z, w: (rf"\dfrac{{{F(z).numerator}}}{{{'' if F(z).denominator == 1 else F(z).denominator}e{'' if w == 1 else f'^{w}'}}}", f"({F(z)})*exp(-{w})")      # noqa: E731
        ok, f, up, I = P(c, b), f"log({a}+x)", b, rf"\int_0^{b}\log({a}+x)\,dx"             # noqa: E741
        bad = [(num(c), "$\\displaystyle\\int\\log x\\,dx=x\\log x-x$ の $-x$ の項を忘れている."), (P(F(a + b, a), b), "$x\\log x$ の $x$ を忘れている."), (P((a + b) ** (a + b), b), "下端での値も考えよう." if a > 1 else "計算を確かめよう."), (P(c, b + 1), "積分の範囲を確かめよう."), (num(1), "対数をとって, 区分求積法を使おう.")]
        pre = rf"\frac1n\sum_{{k=1}}^{{{up if b > 1 else ''}n}}\log\left({a}+\frac kn\right)"
        sol = rf"\left[({a}+x)\log({a}+x)-x\right]_0^{b}"
    else:
        c = rng.choice([1, 2, 3, F(1, 2)])
        cf = "" if c == 1 else str(c)
        tm = lambda j: rf"\left(1+\frac{{{'' if c == 1 and j == 'n' else ''}{(cf + j) if c != F(1, 2) else j}}}{{{'2' if c == F(1, 2) else ''}n}}\right)"          # noqa: E731
        t1, t2 = (rf"\left(1+\frac{{{1 if c == F(1, 2) else c}}}{{{'2' if c == F(1, 2) else ''}n}}\right)", rf"\left(1+\frac{{{2 if c == F(1, 2) else 2 * c}}}{{{'2' if c == F(1, 2) else ''}n}}\right)")
        st = rf"\lim_{{n\to\infty}}\sqrt[n]{{{t1}{t2}\cdots{tm('n')}}}"
        V = {1: (r"\dfrac4e", "4*exp(-1)"), 2: (r"\dfrac{3\sqrt3}e", "3*sqrt(3)*exp(-1)"), 3: (r"\dfrac{4\sqrt[3]4}e", "4**(4/3)*exp(-1)"), F(1, 2): (r"\dfrac{27}{8e}", "27/8*exp(-1)")}
        ok = V[c]
        I = rf"\int_0^1\log\left(1+{'x' if c == 1 else r'\frac x2' if c == F(1, 2) else f'{c}x'}\right)dx"                                                    # noqa: E741
        f, up, a, b = f"log(1+{float(c)}*x)", 1, 0, 1
        bad = [V[z] for z in V if z != c]
        bad = [(z, "積分の計算を確かめよう.") for z in bad[:2]] + [(num(1 + c), "積の最後の項だけで決まるわけではない."), (num(1), "対数をとって, 区分求積法を使おう."), (("e", "exp(1)"), "対数の定積分の値を, もとにもどそう.")]
        pre = rf"\frac1n\sum_{{k=1}}^n\log\left(1+\frac{{{'k' if c in (1, F(1, 2)) else f'{c}k'}}}{{{'2' if c == F(1, 2) else ''}n}}\right)"
        sol = None
    return mk("積の形の極限", LV, f"$\\displaystyle {st}$ を求めよ.", ok, bad, ["対数をとると, 積が和になる.", "区分求積法で, 和の極限を定積分で表す. 最後に, 対数をもとにもどす."],
              [f"対数をとると $\\displaystyle {pre}$ となり, $n\\to\\infty$ のとき $\\displaystyle {I}$ に近づく."] + ([f"この値は $\\displaystyle {sol}$."] if sol else []) + [f"もとにもどして ${ok[0]}$."], dict(k=k, a=a, b=b, c=c), area(f, 0, up))


# ------------------------------------------------------------
# 数学IIIA 1章: 漸化式
# ------------------------------------------------------------
def rec1(p, q):
    return "a_{n+1}=" + lin_tex([(p, "a_n")], q)


def g_rlin(rng):
    p = rng.choice([F(1, 2), F(1, 3), F(2, 3), F(-1, 2), F(-1, 3), F(3, 4), F(1, 4), F(-2, 3)])
    al = F(rng.choice([2, 3, 4, 5, 6, -2, -3, 8]))
    q = al * (1 - p)
    a1 = al + rng.choice([-4, -3, -2, -1, 1, 2, 3, 4, 6])
    bad = [(num(q), "$p=0$ のときの値である. $\\alpha=p\\alpha+q$ を解こう."), (num(q / (1 + p)), "$\\alpha=p\\alpha+q$ を移項するときの符号を確かめよう."), (num(0), "定数の項があるので, $0$ には近づかない."), (num(a1), "これは初項である."), (num(a1 * p + q), "これは第 $2$ 項である."), (num(-al), "符号を確かめよう.")]
    lo, hi = min(float(al), float(a1), 0) - 1.5, max(float(al), float(a1), 0) + 1.5
    d = a1 - al
    return mk("1次の漸化式の極限", LV, f"$a_1={tex_fr(a1)},\\ {rec1(p, q)}$ で表される数列 $\\{{a_n\\}}$ の極限値を求めよ.", num(al), bad, [f"$\\alpha={lin_tex([(p, chr(92) + 'alpha')], q)}$ を満たす $\\alpha$ を求める.", "$a_{n+1}-\\alpha=p(a_n-\\alpha)$ と変形すると, $a_n-\\alpha$ は等比数列になる."],
              [f"$\\alpha={tex_fr(al)}$.", f"$a_n={tex_fr(al)}{'+' if d > 0 else '-'}{'' if abs(d) == 1 else tex_fr(abs(d)) + chr(92) + 'cdot '}\\left({tex_fr(p)}\\right)^{{n-1}}$ で, $\\left|{tex_fr(p)}\\right|<1$ より ${tex_fr(al)}$ に収束する."], dict(p=p, q=q, a1=a1), web(f"({float(p)!r})*x+({float(q)!r})", a1, (lo, hi), (lo, hi)))


def g_rnon(rng):
    k = rng.choice(["root", "root", "frac", "frac", "newton"])
    if k == "root":
        al, be = rng.choice([2, 3, 4, 5, 6]), rng.choice([0, 1, 2, 3, 4])
        p, q = al - be, al * be
        if p < 1:
            raise Retry
        a1 = rng.choice([1, al + 1, al + 3, al - 1])
        r = rf"\sqrt{{{lin_tex([(p, 'a_n')], q)}}}"
        e, ok = f"sqrt({p}*x+{q})", num(al)
        bad = [(num(-be), "2乗して解いた値は, もとの式を満たすか確かめよう. この数列の項は負にならない." if be else "すべての項が正で, $0$ には近づかない."), (num(p), "$\\alpha=\\sqrt{p\\alpha+q}$ の両辺を2乗して解こう."), (srt(1, q) if q not in (0, 4, 9, 16, 1) else num(q), "根号の中の $a_n$ の項も考えよう."), (num(al + be if be else al + 1), "2次方程式の解を確かめよう."), (num(al * 2), "2次方程式の解を確かめよう.")]
        eq = f"$\\alpha^2={lin_tex([(p, chr(92) + 'alpha')], q)}$ より $(\\alpha-{al}){'(' + chr(92) + f'alpha+{be})' if be else chr(92) + 'alpha'}=0$."
    elif k == "frac":
        al, be, g = rng.choice([1, 2, 3, 4, 5]), rng.choice([1, 2, 3, 4]), rng.choice([1, 2, 3, 4, 5])
        A, B = g + al - be, al * be                      # (A x + B)/(x + g) = x → x² + (g - A)x - B = 0 の解が al, -be
        if A < 0 or g <= be:
            raise Retry
        a1 = rng.choice([z for z in (1, 2, al + 2, al + 1) if z != al])
        r = rf"\dfrac{{{lin_tex([(A, 'a_n')], B) if A else B}}}{{a_n+{g}}}"
        e, ok = f"({A}*x+{B})/(x+{g})", num(al)
        bad = [(num(-be), "すべての項が正なので, 負の値には近づかない."), (num(A), "$a_n$ が大きくなるとは限らない. $\\alpha$ の方程式を解こう."), (num(F(B, g)), "$a_n=0$ のときの値ではない. $\\alpha$ の方程式を解こう."), (num(al + be), "2次方程式の解を確かめよう."), (num(al + 1), "2次方程式の解を確かめよう.")]
        eq = f"分母をはらって整理すると $(\\alpha-{al})(\\alpha+{be})=0$."
    else:
        c, t = rng.choice([2, 3, 5, 6, 7, 10]), rng.choice([1, 1, 3])
        a1 = rng.choice([1, 2, 3])
        r = rf"\dfrac12\left(a_n+\dfrac{{{c}}}{{a_n}}\right)" if t == 1 else rf"\dfrac14\left(3a_n+\dfrac{{{c}}}{{a_n}}\right)"
        e, ok = f"({t}*x+{c}/x)/{t + 1}", srt(1, c)
        bad = [(srt(-1, c), "すべての項が正なので, 負の値には近づかない."), (num(c), "$\\alpha^2$ の値ではなく, $\\alpha$ の値を答えよう."), (num(F(c, 2)), "$\\alpha$ の方程式の両辺に $\\alpha$ をかけて解こう."), (num(a1 if a1 != c else c + 1), "$\\alpha$ の方程式を解こう.")]
        bad[0] = ((f"-\\sqrt{{{c}}}", f"-sqrt({c})"), bad[0][1])
        eq = f"整理すると $\\alpha^2={c}$."
    top = max(float(a1), eval(ok[1], {"sqrt": lambda z: z ** .5})) + 2
    return mk("漸化式の極限値", LV, f"$a_1={a1},\\ a_{{n+1}}={r}$ で表される数列 $\\{{a_n\\}}$ は収束する. 極限値を求めよ.", ok, bad, ["極限値を $\\alpha$ とすると, 漸化式の両辺の極限から $\\alpha=f(\\alpha)$ が成り立つ.", "$\\alpha$ の方程式の解のうち, 数列の項の符号に合うものを選ぶ."],
              [f"極限値 $\\alpha$ は $\\alpha={r.replace('a_n', chr(92) + 'alpha ')}$ を満たす.", eq, f"すべての項が正なので $\\alpha={ok[0]}$."], dict(k=k, e=e, a1=a1), web(e, a1, (0, top), (0.1, top)))


WAY = {0: r"\text{一方から近づき, 収束する}", 1: r"\text{両側を行き来しながら近づき, 収束する}", 2: r"\text{一方に限りなくはなれていき, 発散する}", 3: r"\text{両側を行き来しながらはなれていき, 発散する}"}


def g_rway(rng):
    p = rng.choice([F(1, 2), F(2, 3), F(3, 4), F(-1, 2), F(-2, 3), F(-3, 4), F(3, 2), F(2), F(-3, 2), F(-2), F(5, 4), F(-4, 3)])
    al = rng.choice([1, 2, 3, 4])
    q, a1 = al * (1 - p), al + rng.choice([-1, 1, 2, -2])
    i = (0 if p > 0 else 1) if abs(p) < 1 else (2 if p > 0 else 3)
    Z = lambda j: (WAY[j], str(j))                                                            # noqa: E731
    W = {0: "傾きが負だと, 差の符号が1項ごとに変わる." if p < 0 else "傾きの絶対値が $1$ より大きいと, 差が大きくなっていく.", 1: "傾きが正のとき, 差の符号は変わらない." if p > 0 else "傾きの絶対値が $1$ より大きいと, 差が大きくなっていく.",
         2: "傾きの絶対値が $1$ より小さいと, 差は $0$ に近づく." if abs(p) < 1 else "傾きが負だと, 差の符号が1項ごとに変わる.", 3: "傾きの絶対値が $1$ より小さいと, 差は $0$ に近づく." if abs(p) < 1 else "傾きが正のとき, 差の符号は変わらない."}
    lo, hi = al - 5, al + 5
    return mk("数列の近づき方", LV, f"$a_1={tex_fr(a1)},\\ {rec1(p, q)}$ で表される数列 $\\{{a_n\\}}$ は, 値 $\\alpha={al}$ に対してどのように動くか.", Z(i), [(Z(j), W[j]) for j in range(4) if j != i],
              [f"$a_{{n+1}}-{al}=p(a_n-{al})$ の形に変形する.", "差 $a_n-\\alpha$ に毎回かかる数の符号と, 絶対値を調べる."], [f"$a_{{n+1}}-{al}={'' if p >= 0 else ''}{tex_fr(p)}(a_n-{al})$.", f"差は毎回 ${tex_fr(p)}$ 倍になる. {'符号は変わらず' if p > 0 else '符号が1項ごとに変わり'}, 絶対値は{'小さくなって $0$ に近づく' if abs(p) < 1 else '限りなく大きくなる'}."], dict(p=p, q=q, a1=a1, al=al), web(f"({float(p)!r})*x+({float(q)!r})", a1, (lo, hi), (al - 3, al + 3)))


def _reg(*a):
    return [ProblemType(k, n, LV, f) for k, n, f in a]


EXTRA_APPL = _reg(("av_sep", "定数の分離と解の個数", g_sep), ("av_cvx", "凸性を使う最大・最小", g_cvx))
EXTRA_PROD = _reg(("av_prod", "積の形の極限", g_prod))
EXTRA_REC = _reg(("av_rlin", "1次の漸化式の極限", g_rlin), ("av_rnon", "漸化式の極限値", g_rnon), ("av_rway", "数列の近づき方", g_rway))
