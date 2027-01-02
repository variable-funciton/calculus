"""数学IIA の発展の演習(問題集の発展問題や大学編入試験でよく扱われる考え方)。問題は自作で, 資料の問題は写していない

REGISTRY_AV1 (1章) 漸近線の決定 / 簡単な導関数になる逆三角関数 / 連続性と微分可能性
REGISTRY_AV2 (2章) 極限値をもつ条件 / 媒介変数と第2次導関数 / 接線の本数 / (ex_mono から)定数の分離と解の個数, 凸性を使う最大・最小
REGISTRY_AV3 (3章) 定積分の漸化式 / 区分求積法 / tan(x/2) = t の置換 / 定積分で表された関数 / (ex_applied から)対称性を使う定積分, 逆関数の定積分 / (ex_mono から)積の形の極限
REGISTRY_AV4 (4章) y 軸のまわりの回転体 / 面積を2等分する直線 / 広義積分と漸化式
Choice.value は検算用の式。meta は検算用。graph は worksheet.py。
"""
from fractions import Fraction
from math import factorial

from topics.courses import IIA
from topics.ex_applied import EXTRA_INT
from topics.ex_core import ProblemType, Retry, lin_tex, render, tex_fr
from topics.ex_dbl1 import num
from topics.ex_invtrig import pi_tex
from topics.ex_mono import EXTRA_APPL, EXTRA_PROD
from topics.ex_ode1 import co1, mk
from topics.ex_part1 import sgn

F = Fraction
LV = "発展"


def xr(a, b):
    return [float(a), float(b)]


# ------------------------------------------------------------
# 1章 微分法
# ------------------------------------------------------------
def g_asym(rng):
    """√(m²x² + px + q) - (ax + b) → 0"""
    m, p, q = rng.choice([1, 2, 3]), sgn(rng, 1, 2, 3, 4, 6, 8), sgn(rng, 1, 2, 3, 5)
    a, b = F(m), F(p, 2 * m)
    Z = lambda u, v: (rf"a={tex_fr(u)},\ b={tex_fr(v)}", f"({u})*x+({v})")                    # noqa: E731
    bad = [(Z(a, 2 * b), "有理化した後の分母は $x\\to\\infty$ のとき, $\\sqrt{\\ }$ と $ax$ の2つ分になる."), (Z(a, F(0)), "$b=0$ とすると, 差は $0$ に近づかない."), (Z(a, -b), "符号を確かめよう."), (Z(a * a, b), "$\\sqrt{m^2x^2}=mx$ $(m>0,\\ x>0)$ である."), (Z(a, F(p)), "有理化して計算しよう.")]
    r = lin_tex([(m * m, "x^2"), (p, "x")], q)
    e = f"sqrt({m * m}*x**2+({p})*x+({q}))-{m}*x"
    return mk("漸近線の決定", LV, f"$\\displaystyle\\lim_{{x\\to\\infty}}\\left\\{{\\sqrt{{{r}}}-(ax+b)\\right\\}}=0$ となるように, 定数 $a,\\ b$ の値を定めよ.", Z(a, b), bad,
              ["まず, $x$ で割って $x\\to\\infty$ とすると $a$ が決まる.", "$b$ は, $\\sqrt{\\ }-ax$ の極限値である. 分子を有理化する."],
              [f"$\\displaystyle a=\\lim_{{x\\to\\infty}}\\dfrac{{\\sqrt{{{r}}}}}{{x}}={m}$.", f"$\\displaystyle b=\\lim_{{x\\to\\infty}}\\left(\\sqrt{{{r}}}-{co1(m)}x\\right)=\\lim_{{x\\to\\infty}}\\dfrac{{{lin_tex([(p, 'x')], q)}}}{{\\sqrt{{{r}}}+{co1(m)}x}}={tex_fr(b)}$."], dict(kind="asym", m=m, p=p, q=q), dict(kind="far", e=e, sign=1, M=10000))


def g_simp(rng):
    a = rng.choice([1, 2, 3, 4, 5])
    A = a * a
    I1, I2 = (r"\dfrac{1}{1+x^2}", "1/(1+x**2)"), (r"\dfrac{2}{1+x^2}", "2/(1+x**2)")
    R = (rf"\dfrac{{1}}{{\sqrt{{{A}-x^2}}}}", f"1/sqrt({A}-x**2)")
    L = [
        (rf"\tan^{{-1}}\dfrac{{x+{a}}}{{1-{co1(a)}x}}", f"atan((x+{a})/(1-{a}*x))", I1, rf"x<{tex_fr(F(1, a))}", r"中の関数の導関数は $\dfrac{%d}{(1-%sx)^2}$ で, $(1-%sx)^2+(x+%d)^2=%s(1+x^2)$." % (1 + A, co1(a), co1(a), a, 1 + A), xr(-4, 0.9 / a)),
        (r"\tan^{-1}\dfrac{2x}{1-x^2}", "atan(2*x/(1-x**2))", I2, "-1<x<1", r"中の関数の導関数は $\dfrac{2(1+x^2)}{(1-x^2)^2}$ で, $(1-x^2)^2+(2x)^2=(1+x^2)^2$.", xr(-0.95, 0.95)),
        (r"\cos^{-1}\dfrac{1-x^2}{1+x^2}", "acos((1-x**2)/(1+x**2))", I2, "x>0", r"中の関数の導関数は $-\dfrac{4x}{(1+x^2)^2}$ で, $\sqrt{1-\left(\dfrac{1-x^2}{1+x^2}\right)^2}=\dfrac{2x}{1+x^2}$.", xr(0.05, 4)),
        (rf"\tan^{{-1}}\dfrac{{x}}{{\sqrt{{{A}-x^2}}}}", f"atan(x/sqrt({A}-x**2))", R, f"-{a}<x<{a}", rf"中の関数の導関数は $\dfrac{{{A}}}{{({A}-x^2)\sqrt{{{A}-x^2}}}}$ で, $1+\dfrac{{x^2}}{{{A}-x^2}}=\dfrac{{{A}}}{{{A}-x^2}}$.", xr(-0.95 * a, 0.95 * a)),
        (r"\log\left(x+\sqrt{x^2+%d}\right)" % a, f"log(x+sqrt(x**2+{a}))", (rf"\dfrac{{1}}{{\sqrt{{x^2+{a}}}}}", f"1/sqrt(x**2+{a})"), None, rf"中の関数の導関数は $1+\dfrac{{x}}{{\sqrt{{x^2+{a}}}}}=\dfrac{{x+\sqrt{{x^2+{a}}}}}{{\sqrt{{x^2+{a}}}}}$.", xr(-4, 4)),
    ]
    f, fe, ok, dom, sol, r = rng.choice(L)
    P = [I1, I2, R, (r"-\dfrac{1}{1+x^2}", "-1/(1+x**2)"), (r"-\dfrac{2}{1+x^2}", "-2/(1+x**2)"), (rf"\dfrac{{{a + 1}}}{{1+x^2}}", f"{a + 1}/(1+x**2)"), (rf"-{R[0]}", f"-{R[1]}"), (rf"\dfrac{{x}}{{\sqrt{{x^2+{a}}}}}", f"x/sqrt(x**2+{a})"), (rf"\dfrac{{1}}{{x+\sqrt{{x^2+{a}}}}}", f"1/(x+sqrt(x**2+{a}))"), (rf"\dfrac{{1}}{{x^2+{a + 1}}}", f"1/(x**2+{a + 1})")]
    key = lambda z: ("sqrt" in z[1]) == ("sqrt" in ok[1])                                   # noqa: E731
    near = [z for z in P if z[0] != ok[0] and key(z)]
    far = [z for z in P if z[0] != ok[0] and not key(z)]
    rng.shuffle(near)
    bad = [(z, "中の関数の導関数をかけてから, 分母を整理しよう.") for z in near + far]
    d = f" $({dom})$" if dom else ""
    return mk("簡単な形になる導関数", LV, f"関数 $y={f}${d} を微分し, できるだけ簡単な形で表せ.", ok, bad, ["合成関数の微分法を使う.", "分母・分子を整理すると, 大部分が約分される."], [sol, f"整理すると $y'={ok[0]}$."], dict(kind="d", f=fe, x=r), dict(kind="deriv", e=fe, d=ok[1], x=r, t=round(r[0] + 0.6 * (r[1] - r[0]), 2)))


def g_diffb(rng):
    """x^k sin(1/x^m) または x^k cos(1/x)"""
    k, a = rng.choice([1, 2, 3]), rng.choice([1, 2, 3])
    f = rng.choice(["sin", "cos"])
    S = ["x=0 \\text{ で連続でない}", "x=0 \\text{ で連続であるが, 微分可能でない}", "x=0 \\text{ で微分可能で, } f'(0)=0", "x=0 \\text{ で微分可能で, } f'(0)=1"]
    ok = 1 if k == 1 else 2
    pk = "x" if k == 1 else f"x^{k}"
    why = {0: f"$|f(x)|\\leqq |x|^{k}$ なので, $x\\to 0$ のとき $f(x)\\to 0=f(0)$ である.".replace("^1", ""), 1: f"$\\dfrac{{f(h)-f(0)}}{{h}}$ の極限を調べよう.", 2: "$\\dfrac{f(h)-f(0)}{h}$ が振動しないか確かめよう.", 3: "$\\dfrac{f(h)-f(0)}{h}$ の極限を調べよう."}
    V = lambda i: (S[i], str(i + 1))                                                        # noqa: E731
    q = "" if k == 2 else "h^%d" % (k - 1) if k > 2 else ""
    an = "" if a == 1 else str(a)
    num_ = f"\\dfrac{{{a}}}{{h}}"
    r = f"\\{f} {num_}" if k == 1 else (f"h\\{f} {num_}" if k == 2 else f"{q}\\{f} {num_}")
    sol = [f"$|f(x)|\\leqq |x|{'' if k == 1 else '^' + str(k)}\\to 0$ なので, $x=0$ で連続である.", f"$\\dfrac{{f(h)-f(0)}}{{h}}={r}$. " + ("$h\\to 0$ のとき振動するので, 微分可能でない." if k == 1 else f"絶対値は $|h|{'' if k == 2 else '^' + str(k - 1)}$ 以下なので $0$ に近づく. よって $f'(0)=0$.")]
    e = f"{'x' if k == 1 else f'x**{k}'}*{f}({a}/x)"
    return mk("連続性と微分可能性", LV, f"$f(x)={pk}\\{f}\\dfrac{{{an or 1}}}{{x}}$ $(x\\neq 0)$, $f(0)=0$ で定められる関数 $f(x)$ について, 正しいものを選べ.", V(ok), [(V(i), why[i]) for i in range(4) if i != ok],
              ["$-1\\leqq\\sin u\\leqq 1,\\ -1\\leqq\\cos u\\leqq 1$ を使って, はさみうちにする.", "微分可能かどうかは, 定義 $\\displaystyle\\lim_{h\\to 0}\\dfrac{f(h)-f(0)}{h}$ にもどって調べる."], sol, dict(kind="diff", f=e, k=k), dict(kind="near", e=e, a=0, w=0.6))


# ------------------------------------------------------------
# 2章 微分の応用
# ------------------------------------------------------------
def g_coef(rng):
    """x → 0 の極限が有限になる b と, その値"""
    a = rng.choice([1, 2, 3, -1, -2])
    k = rng.choice(["exp", "log", "rt"])
    if k == "exp":
        f, fe, b, c = rf"e^{{{co1(a)}x}}-1", f"exp({a}*x)-1", F(a), F(a * a, 2)
    elif k == "log":
        f, fe, b, c = rf"\log(1{'+' if a > 0 else '-'}{'' if abs(a) == 1 else abs(a)}x)", f"log(1+({a})*x)", F(a), F(-a * a, 2)
    else:
        a = rng.choice([2, 4, -2, -4])
        f, fe, b, c = rf"\sqrt{{1{'+' if a > 0 else '-'}{abs(a)}x}}-1", f"sqrt(1+({a})*x)-1", F(a, 2), F(-a * a, 8)
    Z = lambda u, v: (rf"b={tex_fr(u)},\ c={tex_fr(v)}", f"({u})*x+({v})")                    # noqa: E731
    bad = [(Z(b, 2 * c), "分母 $x^2$ を2回微分すると $2$ である."), (Z(b, -c), "符号を確かめよう."), (Z(-b, c), "$b$ の符号を確かめよう."), (Z(b, F(0)), "分子を2回微分して確かめよう."), (Z(2 * b, c), "分子を微分して $x=0$ とした値が $0$ になる条件を考える.")]
    rng.shuffle(bad)
    e = f"({fe}-({b})*x)/x**2"
    return mk("極限値をもつ条件", LV, f"$\\displaystyle\\lim_{{x\\to 0}}\\dfrac{{{f}-bx}}{{x^2}}=c$ が成り立つように, 定数 $b,\\ c$ の値を定めよ.", Z(b, c), bad, ["ロピタルの定理を1回使った後の分子も, $x\\to 0$ のとき $0$ に近づかなければならない.", "もう一度ロピタルの定理を使う."],
              [f"分子を $g(x)$ とおく. $\\displaystyle\\lim_{{x\\to 0}}\\dfrac{{g'(x)}}{{2x}}$ が有限な値になるには $g'(0)=0$ が必要で, $b={tex_fr(b)}$.", f"このとき $c=\\dfrac{{g''(0)}}{{2}}={tex_fr(c)}$."], dict(kind="coef", f=fe), dict(kind="near", e=e, a=0, w=0.2))


def g_par2(rng):
    """媒介変数の d²y/dx²"""
    k = rng.choice(["poly", "ell", "exp"])
    if k == "poly":
        a, b, t = rng.choice([1, 2, 3]), rng.choice([1, 2, 3]), rng.choice([1, 2, -1])
        xs, ys = (f"{co1(a)}t^2", f"{a}*t**2"), (f"{co1(b)}t^3", f"{b}*t**3")
        d1, v, w1, w2 = rf"\dfrac{{{3 * b}t}}{{{2 * a}}}" if F(3 * b, 2 * a).denominator > 1 else lin_tex([(F(3 * b, 2 * a), "t")]), F(3 * b, 4 * a * a * t), F(3 * b, 2 * a), F(6 * b * t, 2 * a)
        dxs, st_ = lin_tex([(2 * a, "t")]), f"t={t}"
        T = F(3 * b, 2 * a) * t
    elif k == "ell":
        a, b = rng.choice([1, 2, 3, 4]), rng.choice([1, 2, 3, 4])
        xs, ys = (rf"{co1(a)}\cos t", f"{a}*cos(t)"), (rf"{co1(b)}\sin t", f"{b}*sin(t)")
        t = "pi/2"
        v, w1, w2, T = F(-b, a * a), F(b, a), F(b, a), F(0)
        d1, dxs, st_ = rf"-\dfrac{{{co1(F(b, a).numerator)}\cos t}}{{{co1(F(b, a).denominator)}\sin t}}", rf"-{co1(a)}\sin t", r"t=\dfrac{\pi}{2}"
    else:
        m, n = rng.choice([(1, 2), (1, 3), (2, 1), (2, 3), (1, -1), (2, -1)])
        xs, ys, t = (f"e^{{{co1(m)}t}}", f"exp({m}*t)"), (f"e^{{{co1(n)}t}}", f"exp({n}*t)"), 0
        r = F(n, m)
        v, w1, w2, T = r * (r - 1), r * (n - m), F(n * n, m * m), r
        d1, dxs, st_ = lin_tex([(r, f"e^{{{co1(n - m)}t}}")]), lin_tex([(m, f"e^{{{co1(m)}t}}")]), "t=0"
    bad = [(num(w1), "$\\dfrac{dy}{dx}$ を $t$ で微分した後, $\\dfrac{dx}{dt}$ で割る必要がある."), (num(w2), "$\\dfrac{d^2y}{dt^2}$ を $\\dfrac{d^2x}{dt^2}$ や $\\left(\\dfrac{dx}{dt}\\right)^2$ で割ったものではない."), (num(T), "これは $\\dfrac{dy}{dx}$ の値である."), (num(-v), "符号を確かめよう."), (num(2 * v), "計算を確かめよう."), (num(v + 1), "計算を確かめよう.")]
    g = dict(kind="pcurve", fx=xs[1], fy=ys[1], t=[-2.0, 2.0] if k == "poly" else [0.0, 6.2831853] if k == "ell" else [-1.0, 1.0], t0=1.5707963 if k == "ell" else float(t))
    return mk("媒介変数と第2次導関数", LV, f"$x={xs[0]},\\ y={ys[0]}$ のとき, ${st_}$ における $\\dfrac{{d^2y}}{{dx^2}}$ の値を求めよ.", num(v), bad, ["$\\dfrac{d^2y}{dx^2}=\\dfrac{d}{dt}\\left(\\dfrac{dy}{dx}\\right)\\div\\dfrac{dx}{dt}$ である.", f"まず $\\dfrac{{dy}}{{dx}}$ を $t$ の式で表す."],
              [f"$\\dfrac{{dy}}{{dx}}={d1}$, $\\dfrac{{dx}}{{dt}}={dxs}$.", f"$\\dfrac{{dy}}{{dx}}$ を $t$ で微分して $\\dfrac{{dx}}{{dt}}$ で割り, ${st_}$ とすると ${tex_fr(v)}$."], dict(kind="par2", x=xs[1], y=ys[1], t=t), g)


def g_ntan(rng):
    """曲線 y = x³ + cx に点 (p, α) から3本の接線が引ける α の範囲"""
    c, p = rng.choice([0, 1, 2, -1, -2, -3, 3]), rng.choice([1, 2, -1, -2])
    u, v = c * p, p ** 3 + c * p
    lo, hi = min(u, v), max(u, v)
    R = lambda a, b: (rf"{a}<\alpha<{b}", f"{a}+{b}*x")                                     # noqa: E731
    f = lin_tex([(1, "x^3"), (c, "x")])
    bad = [(R(min(0, p ** 3), max(0, p ** 3)), f"接線の方程式で, $x$ の1次の項 ${lin_tex([(c, 'x')])}$ の分を確かめよう.") if c else (R(min(0, 2 * p ** 3), max(0, 2 * p ** 3)), "$t$ の3次関数の極値を計算しなおそう."), (R(-hi, -lo), "符号を確かめよう."), ((rf"\alpha<{lo},\ {hi}<\alpha", f"{hi}-{lo}*x+77"), "このとき, 接線は1本しか引けない."), (R(lo, hi + abs(p)), "極大値と極小値を計算しなおそう."), (R(lo - 1, hi), "極大値と極小値を計算しなおそう.")]
    eq = lin_tex([(-2, "t^3"), (3 * p, "t^2")], c * p)
    return mk("接線の本数", LV, f"曲線 $y={f}$ に, 点 $({p},\\ \\alpha)$ から異なる3本の接線が引けるような, 定数 $\\alpha$ の値の範囲を求めよ.", R(lo, hi), bad, [f"接点の $x$ 座標を $t$ とおいて接線の方程式を作り, 点 $({p},\\ \\alpha)$ を通る条件を $t$ の方程式で表す.", "接線の本数は, $t$ の方程式の異なる実数解の個数に等しい."],
              [f"点 $(t,\\ {f.replace('x', 't')})$ における接線が点 $({p},\\ \\alpha)$ を通る条件は $\\alpha={eq}$.", f"右辺は $t=0,\\ {p}$ で極値 ${u},\\ {v}$ をとる. 3つの異なる実数解をもつのは ${lo}<\\alpha<{hi}$ のとき."], dict(kind="ntan", c=c, p=p), dict(kind="level", e=f"-2*x**3+({3 * p})*x**2+({c * p})", x=xr(-1.2 * abs(p) if p < 0 else -0.9 * abs(p), 1.7 * abs(p) if p > 0 else 0.9 * abs(p)) if p > 0 else xr(-1.7 * abs(p), 0.9 * abs(p)), lo=lo, hi=hi))


# ------------------------------------------------------------
# 3章 積分法
# ------------------------------------------------------------
def g_rec(rng):
    a = rng.choice([1, 2, 3, -1, -2])
    k = rng.choice(["xe", "log", "tan", "pow"])
    V = lambda t, i: (t, str(i))                                                            # noqa: E731
    I, J = "I_n", "I_{n-1}"
    if k == "xe":
        f, e, lo, hi = rf"x^ne^{{{co1(a)}x}}", f"x**n*exp({a}*x)", "0", "1"
        E = "e" if a == 1 else f"e^{{{a}}}"
        h = E if a == 1 else f"-{E}" if a == -1 else rf"{'-' if a < 0 else ''}\dfrac{{{E}}}{{{abs(a)}}}"
        q = "n" if abs(a) == 1 else rf"\dfrac{{n}}{{{abs(a)}}}"
        s, o = ("-", "+") if a > 0 else ("+", "-")
        ok = V(f"{I}={h}{s}{q}{J}", 1)
        bad = [(V(f"{I}={h}{o}{q}{J}", 2), "部分積分の符号を確かめよう."), (V(f"{I}={s if s == '-' else ''}{q}{J}", 3), "$\\Bigl[\\ \\Bigr]_0^1$ の部分は $0$ にならない."), (V(f"{I}={h}{s}{q.replace('n', '1') if abs(a) > 1 else ''}{J}", 4), "$x^n$ を微分すると $nx^{n-1}$ である.")]
        sol = [f"$I_n=\\left[\\dfrac{{x^ne^{{{co1(a)}x}}}}{{{a}}}\\right]_0^1-\\dfrac{{n}}{{{a}}}\\displaystyle\\int_0^1x^{{n-1}}e^{{{co1(a)}x}}\\,dx$." if a != 1 else "$I_n=\\Bigl[x^ne^x\\Bigr]_0^1-n\\displaystyle\\int_0^1x^{n-1}e^x\\,dx$."]
    elif k == "log":
        f, e, lo, hi = r"(\log x)^n", "log(x)**n", "1", "e"
        ok = V(f"{I}=e-n{J}", 1)
        bad = [(V(f"{I}=e+n{J}", 2), "部分積分の符号を確かめよう."), (V(f"{I}=1-n{J}", 3), "$\\Bigl[x(\\log x)^n\\Bigr]_1^e$ の値を確かめよう."), (V(f"{I}=e-{J}", 4), "$(\\log x)^n$ の導関数は $n(\\log x)^{n-1}\\cdot\\dfrac1x$ である.")]
        sol = ["$(\\log x)^n=1\\cdot(\\log x)^n$ とみて部分積分すると $I_n=\\Bigl[x(\\log x)^n\\Bigr]_1^e-\\displaystyle\\int_1^ex\\cdot n(\\log x)^{n-1}\\cdot\\dfrac1x\\,dx$."]
    elif k == "tan":
        f, e, lo, hi = r"\tan^nx", "tan(x)**n", "0", r"\frac{\pi}{4}"
        ok = V(r"I_n=\dfrac{1}{n-1}-I_{n-2}", 1)
        bad = [(V(r"I_n=\dfrac{1}{n-1}+I_{n-2}", 2), "$\\tan^2x=\\dfrac{1}{\\cos^2x}-1$ の $-1$ の分を確かめよう."), (V(r"I_n=\dfrac{1}{n}-I_{n-2}", 3), "$\\tan^{n-2}x\\cdot\\dfrac{1}{\\cos^2x}$ の積分は $\\dfrac{\\tan^{n-1}x}{n-1}$ である."), (V(r"I_n=1-I_{n-2}", 4), "$\\tan^{n-2}x$ の積分の係数を確かめよう.")]
        sol = ["$\\tan^nx=\\tan^{n-2}x\\left(\\dfrac{1}{\\cos^2x}-1\\right)$ と変形し, $t=\\tan x$ とおくと $\\displaystyle\\int_0^{\\frac{\\pi}{4}}\\tan^{n-2}x\\cdot\\dfrac{1}{\\cos^2x}\\,dx=\\int_0^1t^{n-2}\\,dt$."]
    else:
        m = rng.choice([1, 2])
        f, e, lo, hi = (r"x^n\sqrt{1-x}", "x**n*sqrt(1-x)", "0", "1") if m == 1 else (r"(1-x^2)^n", "(1-x**2)**n", "0", "1")
        if m == 1:
            ok = V(r"I_n=\dfrac{2n}{2n+3}I_{n-1}", 1)
            bad = [(V(r"I_n=\dfrac{2n}{3}I_{n-1}", 2), "部分積分の後, $(1-x)^{\\frac32}=(1-x)\\sqrt{1-x}$ と変形する."), (V(r"I_n=\dfrac{2n}{2n+1}I_{n-1}", 3), "係数を計算しなおそう."), (V(r"I_n=\dfrac{2n+3}{2n}I_{n-1}", 4), "分母と分子が逆になっていないか. $n$ が大きいほど $I_n$ は小さい.")]
            sol = ["部分積分して $I_n=\\dfrac{2n}{3}\\displaystyle\\int_0^1x^{n-1}(1-x)\\sqrt{1-x}\\,dx=\\dfrac{2n}{3}(I_{n-1}-I_n)$."]
        else:
            ok = V(r"I_n=\dfrac{2n}{2n+1}I_{n-1}", 1)
            bad = [(V(r"I_n=2nI_{n-1}", 2), "部分積分の後, $x^2=1-(1-x^2)$ と変形する."), (V(r"I_n=\dfrac{2n}{2n-1}I_{n-1}", 3), "$I_n$ を左辺に移項するときの符号を確かめよう."), (V(r"I_n=\dfrac{2n-1}{2n}I_{n-1}", 4), "これは $\\sin^nx$ の積分の形に似ているが, 異なる.")]
            sol = ["部分積分して $I_n=2n\\displaystyle\\int_0^1x^2(1-x^2)^{n-1}\\,dx=2n(I_{n-1}-I_n)$."]
    n0 = 2 if k == "tan" else 1
    g = dict(kind="area", e=e.replace("**n", "**3"), a=float({"0": 0, "1": 1}[lo]), b={"1": 1.0, "e": 2.7182818, r"\frac{\pi}{4}": 0.7853981}[hi], x=[-0.1, 1.2] if hi == "1" and "sqrt" not in e else [-0.1, 1.0] if hi == "1" else [0.9, 3.0] if hi == "e" else [-0.1, 1.0], area=False)
    return mk("定積分の漸化式", LV, f"$I_n=\\displaystyle\\int_{{{lo}}}^{{{hi}}}{f}\\,dx$ とする. $n\\geqq {n0}$ のとき成り立つ漸化式を選べ.", ok, bad, ["部分積分法を使う." if k != "tan" else "$\\tan^2x=\\dfrac{1}{\\cos^2x}-1$ を使う.", "$n=1$ や $n=2$ の場合に, 直接計算した値と比べて確かめてもよい."], sol + [f"整理して ${ok[0]}$."], dict(kind="rec", k=k, e=e, lo=lo, hi=hi, a=a), g)


QUAD = [  # 和の TeX, 第 k 項の式, 積分 f(x), 値
    lambda a: (rf"\sum_{{k=1}}^n\dfrac{{n}}{{n^2+k^2}}", "n/(n*n+k*k)", (r"\dfrac{1}{1+x^2}", "1/(1+x**2)"), (r"\dfrac{\pi}{4}", "pi/4")),
    lambda a: (rf"\sum_{{k=1}}^n\dfrac{{1}}{{n+{co1(a)}k}}", f"1/(n+{a}*k)", (rf"\dfrac{{1}}{{1+{co1(a)}x}}", f"1/(1+{a}*x)"), ((r"\log 2" if a == 1 else rf"\dfrac{{\log {a + 1}}}{{{a}}}"), f"log({a + 1})/{a}")),
    lambda a: (rf"\dfrac{{1}}{{n^{a + 1}}}\sum_{{k=1}}^nk^{a}".replace("k^1", "k"), f"k**{a}/n**{a + 1}", (f"x^{a}".replace("x^1", "x"), f"x**{a}"), (rf"\dfrac{{1}}{{{a + 1}}}", f"1/{a + 1}")),
    lambda a: (rf"\dfrac1n\sum_{{k=1}}^n\sin\dfrac{{k\pi}}{{{2 if a == 1 else 1 if a == 2 else 2}n}}".replace("{1n}", "{n}"), f"sin(k*pi/({1 if a == 2 else 2}*n))/n", (r"\sin \pi x" if a == 2 else r"\sin\dfrac{\pi x}{2}", "sin(pi*x)" if a == 2 else "sin(pi*x/2)"), (r"\dfrac{2}{\pi}", "2/pi")),
    lambda a: (rf"\dfrac1n\sum_{{k=1}}^ne^{{\frac{{{co1(a)}k}}{{n}}}}", f"exp({a}*k/n)/n", (f"e^{{{co1(a)}x}}", f"exp({a}*x)"), (("e-1" if a == 1 else rf"\dfrac{{e^{a}-1}}{{{a}}}"), f"(exp({a})-1)/{a}")),
    lambda a: (r"\sum_{k=1}^n\dfrac{1}{\sqrt{n^2+nk}}", "1/sqrt(n*n+n*k)", (r"\dfrac{1}{\sqrt{1+x}}", "1/sqrt(1+x)"), (r"2(\sqrt2-1)", "2*(sqrt(2)-1)")),
]


def g_quad(rng):
    a = rng.choice([1, 2, 3])
    S, term, f, ok = rng.choice(QUAD)(a)
    pool = [(r"\dfrac{\pi}{4}", "pi/4"), (r"\log 2", "log(2)"), ("1", "1"), ("0", "0"), (r"\dfrac12", "1/2"), (r"\dfrac{2}{\pi}", "2/pi"), (r"\dfrac{\pi}{2}", "pi/2"), ("e-1", "exp(1)-1"), (r"\sqrt2-1", "sqrt(2)-1"), (r"\dfrac13", "1/3")]
    rng.shuffle(pool)
    why = lambda z: {"0": "各項は $0$ に近づくが, 項の数が限りなく増えるので, 和は $0$ とは限らない.", "1": "項の大きさが一定ではない."}.get(z[0], f"定積分 $\\displaystyle\\int_0^1{f[0]}\\,dx$ を計算しよう.")       # noqa: E731
    return mk("区分求積法", LV, f"極限値 $\\displaystyle\\lim_{{n\\to\\infty}}{S}$ を求めよ.", ok, [(z, why(z)) for z in pool], ["$\\dfrac1n$ をくくり出し, 残りを $\\dfrac kn$ の式で表す.", "$\\displaystyle\\lim_{n\\to\\infty}\\dfrac1n\\sum_{k=1}^nf\\left(\\dfrac kn\\right)=\\int_0^1f(x)\\,dx$."],
              [f"$\\dfrac1n\\displaystyle\\sum_{{k=1}}^nf\\left(\\dfrac kn\\right)$, $f(x)={f[0]}$ の形である.", f"$\\displaystyle\\int_0^1{f[0]}\\,dx={ok[0]}$."], dict(kind="quad", term=term), dict(kind="riemann", e=f[1].replace("pi", "PI"), a=0.0, b=1.0, n=4, r=1))


def g_half(rng):
    """∫_0^{π/2} dx/(p + p cos x + r sin x) = (1/r) log((p + r)/p)"""
    p, r = rng.choice([1, 2, 3, 4]), rng.choice([1, 2, 3, 4, 5])
    L = lambda c, q: ("0" if q == 1 else f"{'' if c == 1 else tex_fr(c)}\\log {tex_fr(q) if F(q).denominator == 1 else rf'{tex_fr(q)}'}", f"({F(c)})*log({F(q)})")        # noqa: E731
    q = F(p + r, p)
    ok = L(F(1, r), q)
    d = lin_tex([(p, r"\cos x"), (r, r"\sin x")], 0)
    den = f"{p}+{d}"
    bad = [(L(F(2, r), q), "$\\dfrac{2}{1+t^2}$ の $2$ は, 分母の式と約分される."), (L(F(1), q), "$\\log$ の中の1次式の係数で割る."), (L(F(1, r), F(p + r)), "$t=0$ のときの値を引くのを忘れていないか."), (L(F(1, r), q * 2), "$t$ の積分の端を確かめよう. $x=\\dfrac{\\pi}{2}$ のとき $t=1$."), (L(F(1, p), q), "$\\log$ の中の1次式の係数で割る.")]
    b2 = lin_tex([(r, "t")], p)
    return mk("tan(x/2) = t の置換", LV, f"$t=\\tan\\dfrac x2$ とおいて, 定積分 $\\displaystyle\\int_0^{{\\frac{{\\pi}}{{2}}}}\\dfrac{{1}}{{{den}}}\\,dx$ の値を求めよ.", ok, bad, ["$\\sin x=\\dfrac{2t}{1+t^2},\\ \\cos x=\\dfrac{1-t^2}{1+t^2},\\ dx=\\dfrac{2}{1+t^2}\\,dt$ となる.", "$x$ が $0$ から $\\dfrac{\\pi}{2}$ まで動くとき, $t$ は $0$ から $1$ まで動く."],
              [f"分母は $\\dfrac{{{lin_tex([(2 * r, 't')], 2 * p)}}}{{1+t^2}}$ となるので, $\\displaystyle\\int_0^1\\dfrac{{1}}{{{b2}}}\\,dt$.", f"$={'' if r == 1 else tex_fr(F(1, r))}\\Bigl[\\log({b2})\\Bigr]_0^1={ok[0]}$."], dict(kind="int", f=f"1/({p}+{p}*cos(x)+{r}*sin(x))", a="0", b="pi/2"), dict(kind="area", e=f"1/({p}+{p}*cos(x)+{r}*sin(x))", a=0.0, b=1.5707963, x=[-0.2, 1.8], area=False))


FT = [("e^{-t^2}", "exp(-({0})**2)"), (r"\sin t^2", "sin(({0})**2)"), (r"\sqrt{1+t^4}", "sqrt(1+({0})**4)"), (r"\dfrac{1}{1+t^3}", "1/(1+({0})**3)")]


def g_lim(rng):
    """F(x) = ∫_x^{g(x)} f(t) dt の導関数"""
    f, fv = rng.choice(FT)
    a = rng.choice([2, 3])
    k = rng.choice(["ax", "x2"])
    g, gv, dg = (f"{a}x", f"{a}*x", (str(a), str(a))) if k == "ax" else ("x^2", "x**2", ("2x", "2*x"))
    P = {("ax", 2): f"{a * a}x^2", ("x2", 2): "x^4", ("ax", 3): f"{a ** 3}x^3", ("x2", 3): "x^6", ("ax", 4): f"{a ** 4}x^4", ("x2", 4): "x^8"}

    def val(w):
        if f.startswith("e"):
            return f"e^{{-{P[k, 2] if w else 'x^2'}}}"
        if f.startswith(r"\sin"):
            return rf"\sin {P[k, 2] if w else 'x^2'}"
        if "sqrt" in f:
            return rf"\sqrt{{1+{P[k, 4] if w else 'x^4'}}}"
        return rf"\dfrac{{1}}{{1+{P[k, 3] if w else 'x^3'}}}"
    U, Lw = (val(1), fv.format(gv)), (val(0), fv.format("x"))
    c = lambda d, z: (rf"{d[0]}{z[0]}" if not z[0].startswith(r"\dfrac") else z[0].replace("{1}", "{" + d[0] + "}", 1), f"{d[1]}*({z[1]})")                       # noqa: E731
    M = c(dg, U)
    ok = (f"{M[0]}-{Lw[0]}", f"{M[1]}-({Lw[1]})")
    bad = [((f"{U[0]}-{Lw[0]}", f"({U[1]})-({Lw[1]})"), "上の端が $x$ の関数なので, 合成関数の微分法で, その導関数をかける."), ((f"{M[0]}+{Lw[0]}", f"{M[1]}+({Lw[1]})"), "下の端が $x$ のときは, 符号が変わる."), (M, "下の端にも $x$ が含まれている."), ((Lw[0], Lw[1]), "上の端は $x$ ではない.")]
    return mk("定積分で表された関数", LV, f"$F(x)=\\displaystyle\\int_x^{{{g}}}{f}\\,dt$ $(x>0)$ を $x$ で微分せよ.", ok, bad, [f"$f(t)={f}$ の原始関数の1つを $G(t)$ とすると, $F(x)=G({g})-G(x)$ である.", "$G(t)$ を求める必要はない. $G'(t)=f(t)$ と合成関数の微分法を使う."],
              [f"$F'(x)=G'({g})\\cdot({g})'-G'(x)$.", f"よって $F'(x)={ok[0]}$."], dict(kind="dint", f=fv.format("x"), g=gv), None)


# ------------------------------------------------------------
# 4章 積分の応用
# ------------------------------------------------------------
def g_yrev(rng):
    a, n, c = rng.choice([1, 2, 3]), rng.choice([1, 2, 3, 4]), rng.choice([1, 2, 3])
    up = rng.random() < 0.5                                                                 # True: 曲線と x 軸の間, False: 曲線の上側
    if n == 4 and a > 2:
        raise Retry
    f = f"{co1(c)}x" if n == 1 else f"{co1(c)}x^{n}"
    h = c * a ** n
    cyl = F(a * a * h)
    under = F(2 * c * a ** (n + 2), n + 2)                                                  # 2π∫x f dx / π
    v, o = (under, cyl - under) if up else (cyl - under, under)
    Z = lambda z: (pi_tex(z), f"({F(z)})*pi")                                                # noqa: E731
    reg = f"曲線 $y={f}$ $(x\\geqq 0)$, $x$ 軸, 直線 $x={a}$ で囲まれた図形" if up else f"曲線 $y={f}$ $(x\\geqq 0)$, $y$ 軸, 直線 $y={h}$ で囲まれた図形"
    bad = [(Z(o), "どちら側の図形を回転するか, 図をかいて確かめよう."), (Z(F(c * c * a ** (2 * n + 1), 2 * n + 1)), "これは $x$ 軸のまわりの回転体の体積である."), (Z(cyl), "これは円柱全体の体積である."), (Z(v * 2), "計算を確かめよう."), (Z(v / 2), "計算を確かめよう."), (Z(v + 1), "計算を確かめよう.")]
    inv = "y" if c == 1 else rf"\dfrac{{y}}{{{c}}}"
    x2 = {1: rf"\left({inv}\right)^2" if c > 1 else "y^2", 2: inv, 3: rf"\left({inv}\right)^{{\frac23}}" if c > 1 else r"y^{\frac23}", 4: rf"\sqrt{{{inv}}}"}[n]
    s = f"$\\pi\\displaystyle\\int_0^{{{h}}}{x2}\\,dy={pi_tex(cyl - under)}$"
    return mk("y 軸のまわりの回転体", LV, f"{reg}を, $y$ 軸のまわりに1回転してできる立体の体積を求めよ.", Z(v), bad, ["$y$ 軸に垂直な平面で切ると, 切り口は円(または円環)になる. $x^2$ を $y$ の式で表して $y$ で積分する.", "図形が $y$ 軸に接していないときは, 円柱の体積から引く."],
              ([f"曲線の上側の部分を回転した体積は {s}.", f"円柱の体積 $\\pi\\cdot {a}^2\\cdot {h}={pi_tex(cyl)}$ から引いて ${pi_tex(v)}$."] if up else [f"$x^2={x2}$ なので {s}."]), dict(kind="yrev", f=f"{c}*x**{n}", a=a, up=up), dict(kind="area", e=f"2*PI*x*({c}*x**{n})" if up else f"2*PI*x*({h}-{c}*x**{n})", a=0.0, b=float(a), x=[-0.1 * a, 1.15 * a], area=False, note="半径 x, 高さが図形の縦の長さの円筒の側面積をかいた. 0 から端まで積分しても, 同じ体積になる."))


def g_half2(rng):
    c, k = rng.choice([2, 3, 4, 5, 6]), rng.choice([2, 2, 3, 4, 8])
    # 放物線 y = x(c - x) と x 軸の面積を, 直線 y = mx が 1 : (k-1) に分ける(放物線と直線の間が 1/k)
    r = {2: r"\sqrt[3]{2}", 3: r"\sqrt[3]{3}", 4: r"\sqrt[3]{4}", 8: "2"}[k]

    def Z(num_, den, v):
        return f"m={num_}" if den is None else rf"m={num_}\left(1-\dfrac{{1}}{{{den}}}\right)", v
    cc = "" if c == 1 else c
    ok = Z(cc, r, f"{c}*(1-{k}**(-1/3))") if k < 8 else (f"m={tex_fr(F(c, 2))}", f"{F(c, 2)}")
    s2 = {2: r"\sqrt2", 3: r"\sqrt3", 4: "2", 8: r"2\sqrt2"}[k]
    bad = [(Z(cc, k, f"{c}*(1-1/{k})"), "面積は, 交点の $x$ 座標の3乗に比例する."), (Z(cc, s2, f"{c}*(1-{k}**(-1/2))"), "面積は, 交点の $x$ 座標の2乗ではなく3乗に比例する."), ((rf"m=\dfrac{{{c}}}{{{r}}}", f"{c}*{k}**(-1/3)"), "これは交点の $x$ 座標である. 傾きを求める."), ((f"m={tex_fr(F(c, k))}", f"{F(c, k)}"), "傾きと面積は比例しない.")]
    f = f"{co1(c)}x-x^2"
    what = "2等分する" if k == 2 else f" $1:{k - 1}$ に分ける(直線の上側の部分が $1$)"
    return mk("面積を分ける直線", LV, f"放物線 $y={f}$ と $x$ 軸で囲まれた図形の面積を, 直線 $y=mx$ が{what}とき, 定数 $m$ の値を求めよ.", ok, bad, [f"放物線と直線の交点の $x$ 座標は $0,\\ {c}-m$ である.", "$\\displaystyle\\int_0^\\beta x(\\beta-x)\\,dx=\\dfrac{\\beta^3}{6}$ を使う."],
              [f"全体の面積は $\\dfrac{{{c}^3}}{{6}}$, 放物線と直線の間の面積は $\\dfrac{{({c}-m)^3}}{{6}}$.", f"$({c}-m)^3=\\dfrac{{{c}^3}}{{{k}}}$ より ${c}-m=\\dfrac{{{c}}}{{{r}}}$. よって ${ok[0]}$."], dict(kind="half", c=c, k=k), dict(kind="params", curve="a*x", base=f"{c}*x-x**2", view=[-0.2 * c, 1.2 * c, -0.05 * c * c, 0.35 * c * c], params=[dict(name="a", min=0, max=c, step=0.05, init=round(c / 2, 2))], note="直線 y = ax の傾き a を動かして, 面積がどう分かれるか見よう."))


def g_gam(rng):
    n, a = rng.choice([1, 2, 3, 4]), rng.choice([1, 2, 3, F(1, 2)])
    k = rng.choice(["exp", "log"])
    if k == "exp":
        v = F(factorial(n)) / F(a) ** (n + 1)
        ax = {1: "x", F(1, 2): r"\frac x2"}.get(a, f"{a}x")
        f, e = f"{'x' if n == 1 else f'x^{n}'}e^{{-{ax}}}", f"x**{n}*exp(-{F(a)}*x)"
        lo, hi = "0", r"\infty"
        bad = [(num(F(factorial(n)) / F(a) ** n), f"$x$ で積分するたびに ${tex_fr(a)}$ で割る. 割る回数を確かめよう."), (num(1 / F(a) ** (n + 1)), "部分積分のたびに, $x$ の累乗の指数が前に出る."), (num(F(factorial(n + 1)) / F(a) ** (n + 1)), "漸化式の係数を確かめよう."), (num(F(n) / F(a) ** (n + 1)), "部分積分を, $x$ の累乗がなくなるまでくり返す."), (num(-v), "符号を確かめよう."), (num(v * 2), "計算を確かめよう."), (num(v + 1), "計算を確かめよう.")]
        h = ["部分積分を使い, 指数を1つ小さくした積分で表す(漸化式を作る).", "$x^ne^{-ax}\\to 0$ $(x\\to\\infty)$ を使う."]
        q = "" if a == 1 else tex_fr(a)
        sol = [f"$I_n=\\displaystyle\\int_0^\\infty x^ne^{{-{ax}}}\\,dx$ とおくと, 部分積分から $I_n={'nI_{n-1}' if a == 1 else r'2nI_{n-1}' if a == F(1, 2) else rf'{chr(92)}dfrac{{n}}{{{q}}}I_{{n-1}}'}$.", f"$I_0={tex_fr(1 / F(a))}$ より $I_{n}={tex_fr(v)}$."]
        g = dict(kind="area", e=e, a=0.0, b=float(min(30, (n + 8) / F(a))), x=[-0.5, float(min(30, (n + 8) / F(a)))], area=False)
    else:
        m = rng.choice([0, 1, 2])
        v = F((-1) ** n * factorial(n), (m + 1) ** (n + 1))
        f, e = f"{'' if m == 0 else 'x' if m == 1 else 'x^2'}{r'(\log x)' + ('' if n == 1 else f'^{n}') if n > 1 else r'\log x'}", f"{'' if m == 0 else f'x**{m}*'}log(x)**{n}"
        lo, hi = "0", "1"
        bad = [(num(-v), "部分積分のたびに符号が変わる."), (num(F((-1) ** n * factorial(n), (m + 1) ** n)) if m else num(F((-1) ** n * n)), "係数を確かめよう."), (num(F((-1) ** n, (m + 1) ** (n + 1))), "部分積分のたびに, $\\log x$ の累乗の指数が前に出る."), (num(0), "$0<x<1$ で $\\log x<0$ である. 符号は変わらないので, 値は $0$ にならない."), (num(v * 2), "計算を確かめよう."), (num(v + 1), "計算を確かめよう.")]
        h = ["$x=0$ の近くでは $\\log x\\to-\\infty$ となるので, 広義積分として考える.", "部分積分を使う. $p>0$ のとき $x^p(\\log x)^n\\to 0$ $(x\\to+0)$ である."]
        pw = "x" if m == 0 else f"\\dfrac{{x^{m + 1}}}{{{m + 1}}}"
        sol = [f"$I_n=\\displaystyle\\int_0^1{'' if m == 0 else 'x' if m == 1 else 'x^2'}(\\log x)^n\\,dx$ とおくと, $I_n=\\left[{pw}(\\log x)^n\\right]_0^1-{'nI_{n-1}' if m == 0 else rf'{chr(92)}dfrac{{n}}{{{m + 1}}}I_{{n-1}}'}$ で, はじめの項は $0$.", f"$I_0={tex_fr(F(1, m + 1))}$ より $I_{n}={tex_fr(v)}$."]
        g = None
    return mk("広義積分と漸化式", LV, f"広義積分 $\\displaystyle\\int_{{{lo}}}^{{{hi}}}{f}\\,dx$ の値を求めよ.", num(v), bad, h, sol, dict(kind="int", f=e, a=lo, b="inf" if k == "exp" else "1"), g)


REGISTRY_AV1 = [ProblemType("av_asym", "漸近線の決定", LV, g_asym), ProblemType("av_simp", "簡単な形になる導関数", LV, g_simp), ProblemType("av_diff", "連続性と微分可能性", LV, g_diffb)]
REGISTRY_AV2 = [ProblemType("av_coef", "極限値をもつ条件", LV, g_coef), ProblemType("av_par2", "媒介変数と第2次導関数", LV, g_par2), ProblemType("av_ntan", "接線の本数", LV, g_ntan)] + EXTRA_APPL
REGISTRY_AV3 = [ProblemType("av_rec", "定積分の漸化式", LV, g_rec), ProblemType("av_quad", "区分求積法", LV, g_quad), ProblemType("av_half", "tan(x/2) = t の置換", LV, g_half), ProblemType("av_dint", "定積分で表された関数", LV, g_lim)] + EXTRA_INT + EXTRA_PROD
REGISTRY_AV4 = [ProblemType("av_yrev", "y 軸のまわりの回転体", LV, g_yrev), ProblemType("av_cut", "面積を分ける直線", LV, g_half2), ProblemType("av_gam", "広義積分と漸化式", LV, g_gam)]


def tab_diff():
    render("adv1", REGISTRY_AV1, "演習 — 微分法(発展)", IIA)


def tab_appl():
    render("adv2", REGISTRY_AV2, "演習 — 微分の応用(発展)", IIA)


def tab_int():
    render("adv3", REGISTRY_AV3, "演習 — 積分法(発展)", IIA)


def tab_area():
    render("adv4", REGISTRY_AV4, "演習 — 積分の応用(発展)", IIA)
