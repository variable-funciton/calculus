"""数学IIIA 1章 1節 の演習(1. 多項式による近似(1), 2. 多項式による近似(2), 3. 数列の極限, 4. 級数, 5. べき級数とマクローリン展開, 6. オイラーの公式)

REGISTRY_T1 基本:1次近似式 / 2次近似式　標準:近似値
REGISTRY_T2 基本:3次近似式 / 係数　標準:極値の判定
REGISTRY_SQ 基本:分数の形 / 等比数列　標準:根号の差 / 等比数列をふくむ式
REGISTRY_SR 基本:等比級数 / 循環小数　標準:部分分数 / 収束と発散の判定
REGISTRY_PW 基本:収束する範囲と和 / マクローリン展開　標準:テイラー展開 / 積の展開の係数
REGISTRY_EU 基本:e^{p+iq} の値 / 極形式 / 導関数　標準:ド・モアブルの公式 / 微分方程式を満たす λ
Choice.value は検算用。graph は worksheet.py。
"""
from fractions import Fraction
from math import atan2, factorial, gcd, pi, sqrt

from topics.courses import IIIA
from topics.ex_core import INF, Choice, Problem, ProblemType, Retry, lin_tex, nz, pick, render, tex_fr
from topics.ex_curve import co
from topics.ex_int1 import ch, cm
from topics.ex_intapp2 import quad_angle, sq_tex
from topics.ex_invtrig import pi_tex

F = Fraction


# ------------------------------------------------------------
# 展開の係数
# ------------------------------------------------------------
def binom(p, k):
    v = F(1)
    for j in range(k):
        v = v * (F(p) - j) / (j + 1)
    return v


def coefs(kind, a, n):
    """x = 0 での展開の係数(x^0 から x^n まで)。kind: exp, sin, cos, log, geo(1/(1-ax)), (1+ax)^p の p"""
    a, out = F(a), []
    for k in range(n + 1):
        if kind == "exp":
            c = F(1, factorial(k))
        elif kind == "sin":
            c = F([0, 1, 0, -1][k % 4], factorial(k))
        elif kind == "cos":
            c = F([1, 0, -1, 0][k % 4], factorial(k))
        elif kind == "log":
            c = F(0) if k == 0 else F((-1) ** (k - 1), k)
        elif kind == "geo":
            c = F(1)
        else:
            c = binom(kind, k)
        out.append(c * a ** k)
    return out


def asc(c, u="x"):
    """次数の低い順にならべた整式の TeX。u は "x" か "(x-1)" など"""
    s = ""
    for k, a in enumerate(c):
        if a == 0:
            continue
        a = F(a)
        b = "" if k == 0 else u if k == 1 else f"{u}^{k}"
        m = "" if abs(a) == 1 and k else tex_fr(abs(a))
        s += ("-" if a < 0 else "+" if s else "") + m + b
    return s or "0"


def val(c, a="0"):
    """検算用の式"""
    return "+".join(f"({F(z)})*(x-({a}))**{k}" for k, z in enumerate(c))


def fun(kind, a):
    """(TeX, 式)"""
    ax, axe = lin_tex([(F(a), "x")]), f"({F(a)}*x)"
    if kind in ("exp", "sin", "cos"):
        return (f"e^{{{ax}}}" if kind == "exp" else rf"\{kind} {ax}"), f"{kind}{axe}"
    one, onee = f"1{'' if a < 0 else '+'}{ax}", f"(1+{axe})"
    if kind == "log":
        return rf"\log({one})", f"log{onee}"
    if kind == "geo":
        return rf"\dfrac{{1}}{{1{lin_tex([(1, '@'), (-F(a), 'x')])[1:]}}}", f"1/(1-{axe})"
    p = F(kind)
    b = {F(1, 2): rf"\sqrt{{{one}}}", F(-1, 2): rf"\dfrac{{1}}{{\sqrt{{{one}}}}}", F(1, 3): rf"\sqrt[3]{{{one}}}", F(3, 2): rf"\sqrt{{({one})^3}}"}.get(p)
    if b is None:
        b = rf"\dfrac{{1}}{{({one})^{-p}}}" if p < -1 else rf"\dfrac{{1}}{{{one}}}"
    return b, f"{onee}**({float(p)})"


def tgraph(e_, c, a, x, **k):
    """もとの関数と, n 次までの式"""
    return dict(kind="taylor", e=e_, c=[float(z) for z in c], a=float(a), x=[float(z) for z in x], **k)


def polys(ok, cands, u="x", a="0"):
    """係数の列の4択"""
    return ch((asc(ok, u), val(ok, a)), [(asc(c, u), w, val(c, a)) for c, w in cands])


RNG = {"exp": (-2.5, 2), "sin": (-5, 5), "cos": (-5, 5), "log": (-0.95, 2.5), "geo": (-2, 0.9)}


def xr(kind, a):
    """図の横の範囲"""
    lo, hi = RNG.get(kind, (-0.95, 2.5))
    a = float(a)
    return tuple(sorted((lo / a, hi / a)))


# ------------------------------------------------------------
# 1. 多項式による近似(1)
# ------------------------------------------------------------
def g_lin1(rng):
    kind, m = rng.choice(["sqrt", "inv", "pow", "log", "exp", "sin", "cos", "tan", "xroot"]), rng.randint(2, 5)
    if kind == "sqrt":
        a, f, fe, c = m * m, r"\sqrt x", "sqrt(x)", [F(m), F(1, 2 * m)]
    elif kind == "inv":
        a, f, fe, c = m, r"\dfrac1x", "1/x", [F(1, m), F(-1, m * m)]
    elif kind == "pow":
        a, n = rng.randint(1, 3), rng.choice([3, 4, 5])
        f, fe, c = f"x^{n}", f"x**{n}", [F(a ** n), F(n * a ** (n - 1))]
    elif kind == "xroot":
        m = rng.randint(1, 3)
        a, f, fe, c = m * m, r"\dfrac{1}{\sqrt x}", "1/sqrt(x)", [F(1, m), F(-1, 2 * m ** 3)]
    elif kind == "log":
        k = rng.randint(1, 4)
        a, f, fe, c = 1, co(k) + r"\log x", f"{k}*log(x)", [F(0), F(k)]
    elif kind == "tan":
        k = rng.randint(1, 4)
        a, f, fe, c = F(0), rf"\tan {co(k)}x", f"tan({k}*x)", [F(0), F(k)]
    else:
        k = nz(rng, -4, 5)
        a, (f, fe) = 0, fun(kind, k)
        c = coefs(kind, k, 1)
        if kind == "cos":
            f, fe, c = f"{f}+{fun('sin', k)[0]}" if k > 0 else f"e^x{fun('cos', 1)[0]}", f"{fe}+{fun('sin', k)[1]}" if k > 0 else "exp(x)*cos(x)", [F(1), F(k) if k > 0 else F(1)]
    u = "x" if a == 0 else f"(x-{a})"
    c0, c1 = c
    cands = [([c0, -c1], "微分係数の符号を確かめよう."), ([c1, c0] if c0 != c1 and c0 else [F(0), 2 * c1], "$f(a)$ と $f'(a)$ が逆になっていないか." if c0 != c1 and c0 else "微分係数の値を確かめよう."), ([F(0), c1] if c0 else [F(1), c1], "$f(a)$ の値を確かめよう."), ([c0, 2 * c1], "微分係数の値を確かめよう."), ([c0, c1 + 1], "微分係数の値を確かめよう.")]
    w = 1.5 if a == 0 else float(a) * 0.9
    return Problem("1次近似式", "基本", rf"関数 $f(x)={f}$ の $x={a}$ における1次近似式を求めよ.", polys(c, cands, u, a), hints=[r"1次近似式は $f(a)+f'(a)(x-a)$.", rf"$f({a})={tex_fr(c0)}$."],
                   solution=[rf"$f({a})={tex_fr(c0)}$, $f'({a})={tex_fr(c1)}$.", rf"よって ${asc(c, u)}$."], meta=dict(kind="taylor", f=fe, a=str(a), n=1), graph=tgraph(fe, c, a, (a - w, a + w) if kind != "tan" else (a - 1.3 / c1, a + 1.3 / c1)))


def bad_taylor(c, a_scale):
    """近似式の典型的な間違い"""
    n = len(c) - 1
    return [([z * factorial(k) for k, z in enumerate(c)], r"$f^{(k)}(a)$ を $k!$ で割るのを忘れていないか."), ([z * (-1) ** k for k, z in enumerate(c)], "符号を確かめよう."),
            ([z / F(a_scale) ** (k - 1) if k else z for k, z in enumerate(c)], rf"微分するたびに, $x$ の係数 ${tex_fr(F(a_scale))}$ が出る."), ([z * (2 if k == n else 1) for k, z in enumerate(c)], "最後の項の係数を確かめよう."), ([z * (-1 if k == n else 1) for k, z in enumerate(c)], "最後の項の符号を確かめよう."),
            ([z * (-1 if k == 1 else 1) for k, z in enumerate(c)], "1次の項の符号を確かめよう."), ([z * (F(1, 2) if k == n else 1) for k, z in enumerate(c)], "最後の項の係数を確かめよう.")]


def near(rng, title, n, kinds):
    kind = rng.choice(kinds)
    a = rng.choice([1, 2, 3, -1, -2, -3, 4])
    if kind not in ("exp", "sin", "cos", "log", "geo"):
        a = rng.choice([1, -1, 2, -2, 3]) if F(kind) != F(1, 3) else rng.choice([1, -1, 3])
    c = coefs(kind, a, n)
    f, fe = fun(kind, a)
    D = [c[k] * factorial(k) for k in range(n + 1)]
    nm = ["f(0)", "f'(0)", "f''(0)", "f'''(0)"]
    pr = Problem(title, "基本", rf"関数 $f(x)={f}$ の $x=0$ における{n}次近似式を求めよ.", polys(c, bad_taylor(c, a)), hints=[{2: r"2次近似式は $f(0)+f'(0)x+\dfrac{f''(0)}{2}x^2$.", 3: r"3次近似式は $f(0)+f'(0)x+\dfrac{f''(0)}{2!}x^2+\dfrac{f'''(0)}{3!}x^3$."}[n], "順に微分して, $x=0$ での値を求める."],
                 solution=[", ".join(f"${nm[k]}={tex_fr(D[k])}$" for k in range(n + 1)) + ".", rf"よって ${asc(c)}$."], meta=dict(kind="taylor", f=fe, a="0", n=n), graph=tgraph(fe, coefs(kind, a, 8), 0, xr(kind, a)))
    return pr


def g_quad2(rng):
    return near(rng, "2次近似式", 2, ["exp", "cos", "log", "geo", F(1, 2), F(-1, 2), F(-2), F(1, 3)])


def g_cub3(rng):
    return near(rng, "3次近似式", 3, ["exp", "sin", "log", "geo", F(1, 2), F(-1, 2), F(-2), F(3, 2)])


def dec(v):
    """有限小数の文字列"""
    v, k = F(v), 0
    while (v * 10 ** k).denominator != 1:
        k += 1
        if k > 8:
            raise Retry
    s = str(abs(int(v * 10 ** k))).rjust(k + 1, "0")
    return ("-" if v < 0 else "") + (s if k == 0 else s[:-k] + "." + s[-k:])


def g_apv(rng):
    kind = rng.choice([F(1, 2), F(-1, 2), F(1, 2), "exp", "log", F(-1), F(3, 2)])
    x = rng.choice([F(1, 10), F(-1, 10), F(1, 5), F(-1, 5), F(1, 25), F(1, 20), F(3, 10)])
    c = coefs(kind, 1, 2)
    f, _ = fun(kind, 1)
    t = dec(1 + x)
    what = {"exp": f"e^{{{dec(x)}}}", "log": rf"\log {t}", F(1, 2): rf"\sqrt{{{t}}}", F(-1, 2): rf"\dfrac{{1}}{{\sqrt{{{t}}}}}", F(-1): rf"\dfrac{{1}}{{{t}}}", F(3, 2): rf"\sqrt{{{t}^3}}"}[kind]
    P = lambda b: sum(z * x ** k for k, z in enumerate(b))   # noqa: E731
    v = P(c)
    cands = [(P(c[:2]), "それは1次近似式による値. 2次の項も加える."), (P([c[0], c[1], 2 * c[2]]), r"2次の項の係数は $\dfrac{f''(0)}{2}$."), (P([c[0], c[1], -c[2]]), "2次の項の符号を確かめよう."), (P([c[0], -c[1], c[2]]), "1次の項の符号を確かめよう.")]
    return Problem("近似値", "標準", rf"$f(x)={f}$ の $x=0$ における2次近似式を用いて, ${what}$ の近似値を求めよ.", pick(v, cands, dec), hints=[rf"2次近似式は ${asc(c)}$.", rf"$x={dec(x)}$ を代入する."], solution=[rf"2次近似式は ${asc(c)}$.", rf"$x={dec(x)}$ を代入して ${dec(v)}$."],
                   meta=dict(kind="apv", f=fun(kind, 1)[1], x=str(x), c=[str(z) for z in c]), graph=tgraph(fun(kind, 1)[1], coefs(kind, 1, 4), 0, (-0.9, 1.5) if kind != "exp" else (-2, 2)))


# ------------------------------------------------------------
# 2. 多項式による近似(2)
# ------------------------------------------------------------
def g_co(rng):
    kind, a = rng.choice(["exp", "exp", "sin", "cos", "log", "geo"]), rng.choice([2, 3, -2, -3, 2, -1])
    n = {"sin": rng.choice([3, 5]), "cos": rng.choice([2, 4]), "exp": rng.randint(3, 5)}.get(kind, rng.randint(3, 5))
    if kind in ("sin", "cos"):
        a = abs(a) + (a == -1)
    if kind == "geo" and a == -1:
        a = 2
    v = coefs(kind, a, n)[n]
    one = coefs(kind, 1, n)[n]
    cands = [(v * factorial(n), rf"$f^{{({n})}}(0)$ を ${n}!$ で割るのを忘れていないか.") if kind in ("exp", "sin", "cos") else (v * n if kind == "log" else v / n, "展開の公式を確かめよう."), (-v, "符号を確かめよう."), (one * a, rf"$x$ の係数 ${a}$ も ${n}$ 乗する."), (one, rf"$x$ の係数 ${a}$ を忘れていないか."), (v * factorial(n) / n if kind in ("exp", "sin", "cos") else v * factorial(n), rf"${n}!$ と ${n}$ を取りちがえていないか."), (2 * v, "計算を確かめよう.")]
    f, fe = fun(kind, a)
    return Problem("近似式の係数", "基本", rf"関数 $f(x)={f}$ の $x=0$ における ${n}$ 次近似式の, $x^{n}$ の係数を求めよ.", pick(v, cands), hints=[rf"$x^{n}$ の係数は $\dfrac{{f^{{({n})}}(0)}}{{{n}!}}$.", f"知っている近似式の $x$ を ${lin_tex([(F(a), 'x')])}$ におきかえてもよい."],
                   solution=[rf"$f^{{({n})}}(0)={tex_fr(v * factorial(n))}$.", rf"${n}!={factorial(n)}$ で割って ${tex_fr(v)}$."], meta=dict(kind="coef", f=fe, n=n), graph=tgraph(fe, coefs(kind, a, 9), 0, xr(kind, a)))


def g_exm(rng):
    kind, k = rng.choice(["xlog", "logx", "expk", "xexp", "inv", "xinv"]), rng.randint(2, 6)
    L = lambda s, n: f"{s}{k if n == 1 else n}" + rf"\log {k}"                       # noqa: E731
    if kind == "xlog":
        f, fe, a, ae, v, ve, mn = rf"x-{k}\log x", f"x-{k}*log(x)", str(k), str(k), f"{k}" + L("-", 1), f"{k}-{k}*log({k})", True
        d2, w, we = rf"\dfrac{{{k}}}{{x^2}}", L("", 1), f"{k}*log({k})"
    elif kind == "logx":
        f, fe, a, ae, v, ve, mn = rf"{k}\log x-x", f"{k}*log(x)-x", str(k), str(k), L("", 1) + f"-{k}", f"{k}*log({k})-{k}", False
        d2, w, we = rf"-\dfrac{{{k}}}{{x^2}}", L("", 1), f"{k}*log({k})"
    elif kind == "expk":
        f, fe, a, ae, v, ve, mn = f"e^x-{k}x", f"exp(x)-{k}*x", rf"\log {k}", f"log({k})", f"{k}" + L("-", 1), f"{k}-{k}*log({k})", True
        d2, w, we = "e^x", str(k), str(k)
    elif kind == "xexp":
        f, fe, a, ae, v, ve, mn = f"xe^{{-{k}x}}", f"x*exp(-{k}*x)", rf"\dfrac{{1}}{{{k}}}", f"1/{k}", rf"\dfrac{{1}}{{{k}e}}", f"exp(-1)/{k}", False
        d2, w, we = f"({k * k}x-{2 * k})e^{{-{k}x}}", r"\dfrac1e", "exp(-1)"
    elif kind == "inv":
        f, fe, a, ae, v, ve, mn = rf"x+\dfrac{{{k * k}}}{{x}}\ (x>0)", f"x+{k * k}/x", str(k), str(k), str(2 * k), str(2 * k), True
        d2, w, we = rf"\dfrac{{{2 * k * k}}}{{x^3}}", str(k * k + 1), str(k * k + 1)
    else:
        k = rng.randint(1, 3)
        f, fe, a, ae, v, ve, mn = rf"x^2+\dfrac{{{2 * k ** 3}}}{{x}}", f"x**2+{2 * k ** 3}/x", str(k), str(k), str(3 * k * k), str(3 * k * k), True
        d2, w, we = rf"2+\dfrac{{{4 * k ** 3}}}{{x^3}}", str(k * k), str(k * k)
    nm, ot = ("極小", "極大") if mn else ("極大", "極小")
    T = lambda s, z: rf"x={a}\ \text{{で{s}値}}\ {z}"        # noqa: E731
    C = [Choice(T(nm, v), True, value=(nm, ve)), Choice(T(ot, v), why=f"$f''(a){'>' if mn else '<'}0$ のときは{nm}になる.", value=(ot, ve)), Choice(T(nm, w), why="極値は, もとの関数 $f(x)$ に代入して求める.", value=(nm, we)), Choice(T(ot, w), why="$f''(a)$ の符号と, 極値の計算を確かめよう.", value=(ot, we))]
    x = {"xlog": (0.3, 2.5 * k), "logx": (0.3, 2.5 * k), "expk": (-1, 3.2), "xexp": (-0.3 / k, 5 / k), "inv": (0.3 * k, 3 * k)}.get(kind, (0.4 * k, 2.5 * k))
    return Problem("極値の判定", "標準", rf"関数 $f(x)={f}$ は $x={a}$ で $f'(x)=0$ となる. 第2次導関数を用いて, 極大か極小かを判定し, 極値を求めよ.", C, hints=[rf"$f''(x)={d2}$.", "$f''(a)>0$ ならば極小, $f''(a)<0$ ならば極大."],
                   solution=[rf"$f''(x)={d2}$ なので, $x={a}$ のとき $f''(x){'>' if mn else '<'}0$. よって{nm}.", rf"極値は $f\left({a}\right)={v}$."], meta=dict(kind="ext", f=fe, a=ae, v=ve, mn=mn), graph=dict(kind="concave", e=fe, x=[float(z) for z in x], t=float(x[0] + 0.25 * (x[1] - x[0]))))


# ------------------------------------------------------------
# 3. 数列の極限
# ------------------------------------------------------------
def pn(c):
    return lin_tex([(c[k], "n" if k == 1 else f"n^{k}") for k in range(len(c) - 1, 0, -1)], c[0])


def pe(c):
    return "+".join(f"({a})*n**{k}" for k, a in enumerate(c))


def sgraph(e_, L=None, **k):
    return dict(kind="seq", e=e_, **({} if L is None else {"L": float(L)}), **k)


def lim_tex(t):
    return rf"\displaystyle\lim_{{n\to\infty}}{t}"


def g_srat(rng):
    p = rng.choice([1, 2, 2, 3])
    q = rng.choice([p, p, p + 1, p - 1]) or 1
    num = [rng.randint(-6, 6) for _ in range(p)] + [rng.randint(1, 7)]
    den = [rng.randint(1, 7)] + [rng.randint(0, 5) for _ in range(q - 1)] + [rng.randint(1, 7)]
    if num[0] == 0 and p == 1:
        raise Retry
    a, b = num[-1], den[-1]
    r = F(a, b)
    if p == q:
        v = r
        cands = [(F(num[0], den[0]), "定数項ではなく, 最も次数の高い項の係数を比べる."), (F(0), "分母と分子の次数が同じときは, $0$ にはならない."), (INF, r"$\dfrac{\infty}{\infty}$ の形のままでは決まらない. 分母の最高次の項で割る."), (1 / r, "分母と分子が逆になっていないか.")]
    else:
        v = F(0) if p < q else INF
        cands = [(r, "分母と分子の次数が違うときは, 係数の比にはならない."), (INF if p < q else F(0), "分母の最高次の項で, 分母と分子を割ってみよう."), (F(num[0], den[0]), "定数項の比ではない."), (1 / r, "分母の最高次の項で, 分母と分子を割ってみよう."), (F(1), "分母の最高次の項で, 分母と分子を割ってみよう."), (-r, "分母の最高次の項で, 分母と分子を割ってみよう.")]
    t = rf"\dfrac{{{pn(num)}}}{{{pn(den)}}}"
    nq = "n" if q == 1 else f"n^{q}"
    return Problem("分数の形の数列の極限", "基本", rf"極限 ${lim_tex(t)}$ を求めよ.", pick(v, cands), hints=[rf"分母の最も次数の高い項 ${nq}$ で, 分母と分子を割る.", r"$\dfrac1n\to 0$ である."], solution=[rf"分母と分子を ${nq}$ で割ると, 分母は ${b}$ に, 分子は " + (f"${a}$" if p == q else "$0$" if p < q else r"$\infty$") + " に近づく.", rf"よって, 極限は ${v if isinstance(v, str) else tex_fr(v)}$."],
                   meta=dict(kind="lim", f=f"({pe(num)})/({pe(den)})", v=v), graph=sgraph(f"({pe(num)})/({pe(den)})", None if v == INF else v))


def g_srt(rng):
    kind, a, b = rng.choice(["q", "q", "d", "z", "m"]), nz(rng, -6, 8), rng.randint(0, 5)
    if kind == "q":
        in_ = lin_tex([(1, "n^2"), (a, "n")], b)
        t, e_, v = rf"\left(\sqrt{{{in_}}}-n\right)", f"sqrt(n**2+({a})*n+{b})-n", F(a, 2)
        cands = [(F(a), r"分母は $\sqrt{\ }+n$ で, $n$ で割ると $2$ に近づく."), (F(0), r"$\infty-\infty$ は $0$ とは限らない. 有理化しよう."), (INF, r"$\infty-\infty$ の形のままでは決まらない. 有理化しよう."), (-v, "符号を確かめよう.")]
        s = rf"\dfrac{{{lin_tex([(a, 'n')], b)}}}{{\sqrt{{{in_}}}+n}}"
    elif kind == "d":
        c = nz(rng, -6, 6)
        if c == a:
            raise Retry
        i1, i2 = lin_tex([(1, "n^2"), (a, "n")]), lin_tex([(1, "n^2"), (c, "n")])
        t, e_, v = rf"\left(\sqrt{{{i1}}}-\sqrt{{{i2}}}\right)", f"sqrt(n**2+({a})*n)-sqrt(n**2+({c})*n)", F(a - c, 2)
        cands = [(F(a - c), "分母を $n$ で割ると $2$ に近づく."), (F(0), r"$\infty-\infty$ は $0$ とは限らない. 有理化しよう."), (F(a + c, 2), "有理化したときの分子の符号を確かめよう."), (INF, r"$\infty-\infty$ の形のままでは決まらない. 有理化しよう."), (-v, "符号を確かめよう.")]
        s = rf"\dfrac{{{lin_tex([(a - c, 'n')])}}}{{\sqrt{{{i1}}}+\sqrt{{{i2}}}}}"
    elif kind == "z":
        a = rng.randint(1, 8)
        t, e_, v = rf"\left(\sqrt{{n+{a}}}-\sqrt n\right)", f"sqrt(n+{a})-sqrt(n)", F(0)
        cands = [(F(a, 2), "有理化したあとの分母は限りなく大きくなる."), (INF, r"$\infty-\infty$ の形のままでは決まらない. 有理化しよう."), (F(a), "有理化したあとの分母は限りなく大きくなる."), (F(1), "有理化して確かめよう.")]
        s = rf"\dfrac{{{a}}}{{\sqrt{{n+{a}}}+\sqrt n}}"
    else:
        a = rng.randint(1, 8)
        t, e_, v = rf"\sqrt n\left(\sqrt{{n+{a}}}-\sqrt n\right)", f"sqrt(n)*(sqrt(n+{a})-sqrt(n))", F(a, 2)
        cands = [(F(a), r"分母は $\sqrt{n+a}+\sqrt n$ で, $\sqrt n$ で割ると $2$ に近づく."), (F(0), r"$\infty\times 0$ の形のままでは決まらない. 有理化しよう."), (INF, r"$\infty\times 0$ の形のままでは決まらない. 有理化しよう."), (F(a, 4), "計算を確かめよう."), (F(1), "有理化して確かめよう.")]
        s = rf"\dfrac{{{co(a)}\sqrt n}}{{\sqrt{{n+{a}}}+\sqrt n}}"
    return Problem("根号をふくむ数列の極限", "標準", rf"極限 ${lim_tex(t)}$ を求めよ.", pick(v, cands), hints=["分子を有理化する. 分母と分子に, 根号の和の式をかける.", rf"${s}$ の形になる."], solution=[rf"有理化すると ${s}$.", ("分母が限りなく大きくなるので" if kind == "z" else ("分母と分子を " + (r"$\sqrt n$" if kind == "m" else "$n$") + " で割ると")) + rf", 極限は ${tex_fr(v)}$."],
                   meta=dict(kind="lim", f=e_, v=v), graph=sgraph(e_, v))


def g_sgeo(rng):
    p, q = rng.randint(2, 7), rng.randint(2, 7)
    R = [(rf"\left(\dfrac{{{p}}}{{{q}}}\right)^n", p / q, f"({p}/{q})**n"), (rf"\left(-\dfrac{{{p}}}{{{q}}}\right)^n", -p / q, f"(-{p}/{q})**n"), (rf"\dfrac{{{p}^n}}{{(\sqrt{{{q}}})^n}}", p / sqrt(q), f"({p}/sqrt({q}))**n"), (rf"\left(\dfrac{{\sqrt{{{p}}}}}{{{q}}}\right)^n", sqrt(p) / q, f"(sqrt({p})/{q})**n"),
         (rf"\left(\dfrac{{1}}{{1-\sqrt{{{p}}}}}\right)^n", 1 / (1 - sqrt(p)), f"(1/(1-sqrt({p})))**n"), (rf"\left(-\dfrac{{\sqrt{{{p}}}}}{{{q}}}\right)^n", -sqrt(p) / q, f"(-sqrt({p})/{q})**n")]
    t, r, e_ = rng.choice(R)
    if abs(abs(r) - 1) < 1e-9 and r > 0 or abs(r) > 4 or (p == q and "dfrac{" + str(p) in t):
        raise Retry
    Z, O, I_, V = r"0\ \text{に収束する}", r"1\ \text{に収束する}", r"\infty\ \text{に発散する}", r"\text{振動する}"
    ok = I_ if r > 1 else Z if r > -1 + 1e-9 else V
    wy = {Z: "公比の絶対値が $1$ より小さいかどうかを確かめよう.", O: "公比が $1$ のときだけ $1$ に収束する.", I_: "公比が $1$ より大きいときだけ $\\infty$ に発散する.", V: "公比が $-1$ 以下のときだけ振動する(発散する)."}
    if ok == Z and r < 0:
        wy[V] = "正負は交互に変わるが, 絶対値は $0$ に近づく."
    rt = t[:-2] if t.startswith(r"\left") else rf"\dfrac{{{p}}}{{\sqrt{{{q}}}}}"
    return Problem("等比数列の極限", "基本", rf"第 $n$ 項が ${t}$ である数列の極限を調べよ.", [Choice(z, z == ok, why="" if z == ok else wy[z], value=z) for z in (Z, O, I_, V)], hints=["公比が, $1$ より大きいか, $-1$ と $1$ の間か, $-1$ 以下かを調べる.", f"公比はおよそ ${r:.3f}$."],
                   solution=[rf"公比は ${rt}$ で, およそ ${r:.3f}$.", ("公比が $1$ より大きいので, $\\infty$ に発散する." if ok == I_ else "公比が $-1$ と $1$ の間にあるので, $0$ に収束する." if ok == Z else "公比が $-1$ 以下なので, 振動する.")], meta=dict(kind="geo", r=r, ok={Z: 0, I_: 1, V: -1}[ok]), graph=sgraph(e_, 0 if ok == Z else None, N=20))


def g_sfr(rng):
    p = rng.randint(3, 7)
    q = rng.choice([z for z in range(-p + 1, p) if abs(z) > 1])
    a, b, c, d = nz(rng, -5, 6), nz(rng, -4, 4), rng.randint(1, 5), nz(rng, -3, 3)
    up = rng.random() < 0.5
    T = lambda k, z: co(k) + (r"\cdot " if abs(k) != 1 else "") + (str(z) if z > 0 else f"({z})") + "^n"           # noqa: E731
    j = lambda s, t: s + ("" if t.startswith("-") else "+") + t                      # noqa: E731
    P1 = (co(a) + (r"\cdot " if abs(a) != 1 else "") + f"{p}^{{n+1}}", F(a * p)) if up else (T(a, p), F(a))
    den = j(T(c, p), T(d, q) if rng.random() < 0.6 else str(d))
    dq = "^n" in den[len(T(c, p)):]
    t = rf"\dfrac{{{j(P1[0], T(b, q))}}}{{{den}}}"
    e_ = f"(({P1[1]})*{p}**n+({b})*({q})**n)/({c}*{p}**n+({d})" + (f"*({q})**n)" if dq else ")")
    v = P1[1] / c
    if dq and c + d == 0 and abs(q) == p:
        raise Retry
    cands = [(F(b, d), rf"絶対値の最も大きい ${p}$ の累乗で, 分母と分子を割る."), (F(a, c) if up else F(a * p, c), rf"${p}^{{n+1}}={p}\cdot {p}^n$ である." if up else "計算を確かめよう."), (F(0), rf"分母と分子の両方に ${p}^n$ がある."), (INF, rf"${p}^n$ で, 分母と分子を割ってみよう."), (F(a + b, c + d) if c + d else F(1), "$n$ が大きいときに残る項を考える.")]
    return Problem("等比数列をふくむ式の極限", "標準", rf"極限 ${lim_tex(t)}$ を求めよ.", pick(v, cands), hints=[rf"絶対値の最も大きい ${p}$ の累乗に注目し, ${p}^n$ で分母と分子を割る.", r"$|r|<1$ のとき $r^n\to 0$."], solution=[rf"${p}^n$ で割ると, 分子は ${tex_fr(P1[1])}$, 分母は ${c}$ に近づく.", f"よって, 極限は ${tex_fr(v)}$."],
                   meta=dict(kind="lim", f=e_, v=v), graph=sgraph(e_, v, N=20))


# ------------------------------------------------------------
# 4. 級数
# ------------------------------------------------------------
def terms(a, r, n=4):
    s = ""
    for k in range(n):
        z = a * r ** k
        s += ("-" if z < 0 else "+" if s else "") + tex_fr(abs(z))
    return s + r"+\cdots"


DIV = r"\text{発散する}"


def g_rgeo(rng):
    a, r = F(rng.randint(1, 6)), rng.choice([F(1, 2), F(1, 3), F(2, 3), F(3, 4), F(1, 4), F(2, 5), F(3, 5)]) * rng.choice([1, 1, -1])
    if rng.random() < 0.2:
        r, a = rng.choice([F(3, 2), F(-3, 2), F(2), F(-2), F(4, 3)]), F(rng.randint(1, 4))
        v = DIV
        cands = [(a / (1 - r), r"公式 $\dfrac{a}{1-r}$ が使えるのは $|r|<1$ のときだけである."), (a / (1 + abs(r)), "公比の絶対値を確かめよう."), (F(0), "各項は $0$ に近づかない."), (a, "部分和がどうなるかを調べよう.")]
        sol = [f"公比は ${tex_fr(r)}$ で, 絶対値が $1$ 以上なので発散する."]
    else:
        v = a / (1 - r)
        cands = [(a / (1 + r), r"和は $\dfrac{a}{1-r}$. 公比の符号を確かめよう."), (DIV, f"公比は ${tex_fr(r)}$ で, 絶対値は $1$ より小さい."), (1 / (1 - r), "初項をかけるのを忘れていないか."), (a * r / (1 - r), "初項を確かめよう."), (v + 1, "計算を確かめよう.")]
        sol = [f"公比は ${tex_fr(r)}$ で, 絶対値が $1$ より小さいので収束する.", rf"和は $\dfrac{{a}}{{1-r}}={tex_fr(v)}$."]
    return Problem("等比級数の和", "基本", rf"等比級数 ${terms(a, r)}$ の収束・発散を調べ, 収束するときは和を求めよ.", pick(v, cands), hints=["公比 $r$ を求める.", r"$|r|<1$ のときに限り収束し, 和は $\dfrac{a}{1-r}$."], solution=sol, meta=dict(kind="sum", a=str(a), r=str(r), v=v),
                   graph=sgraph(f"({a})*({r})**(n-1)", None if v == DIV else v, sum=1, N=20))


def g_rrep(rng):
    k = rng.choice([1, 2, 2])
    d = rng.randint(1, 8) if k == 1 else rng.randint(12, 98)
    if k == 2 and d % 11 == 0:
        raise Retry
    lead = rng.randint(1, 9) if rng.random() < 0.35 else 0   # 0.a のあとに循環
    S = str(d)
    N = 10 ** k - 1
    if lead:
        if S[-1] == str(lead):
            raise Retry
        v = F(lead, 10) + F(d, 10 * N)
        t, a, sh = f"0.{lead}{S * (3 if k == 1 else 2)}" + r"\cdots", F(d, 10 ** (k + 1)), rf"\dfrac{{{lead}}}{{10}}+"
    else:
        v, t, a, sh = F(d, N), f"0.{S * 3}" + r"\cdots", F(d, 10 ** k), ""
    r = F(1, 10 ** k)
    cands = [(F(d, N + 1) if not lead else F(int(f"{lead}{S}"), 10 ** (k + 1)), rf"公比は ${tex_fr(r)}$. 和の公式の分母は $1-r$ である."), (F(d, N + 2) if not lead else F(int(f"{lead}{S}"), 10 ** (k + 1) - 1), "どの部分がくり返されているかを確かめよう."), (F(d, N * 10) if not lead else F(lead, 10) + F(d, N), "初項を確かめよう."), (v + F(1, 10), "計算を確かめよう."), (v * 2, "計算を確かめよう.")]
    return Problem("循環小数を分数で表す", "基本", rf"循環小数 ${t}$ を, 等比級数の和を用いて分数で表せ. ${S}$ がくり返されるものとする.", pick(v, cands), hints=[rf"${sh.rstrip('+')}$ と, 等比級数の和に分ける." if lead else "等比級数とみる.", rf"くり返しの部分は, 初項 ${tex_fr(a)}$, 公比 ${tex_fr(r)}$ の等比級数."],
                   solution=[rf"くり返しの部分は, 初項 ${tex_fr(a)}$, 公比 ${tex_fr(r)}$ の等比級数.", rf"${sh}\dfrac{{a}}{{1-r}}={tex_fr(v)}$."], meta=dict(kind="rep", lead=lead, d=S, v=v), graph=sgraph(f"({a})*({r})**(n-1)", a / (1 - r), sum=1, N=8))


def g_rtel(rng):
    if rng.random() < 0.5:
        k, m = rng.choice([2, 3, 1, 2]), rng.randint(0, 3)
        u, w = lin_tex([(1, "n")], m), lin_tex([(1, "n")], m + k)
        A = [F(1, m + j) for j in range(1, k + 1)]
        v, D, ue, we = sum(A) / k, k, f"(n+{m})", f"(n+{m + k})"
        first = sum(A)
    else:
        a = rng.randint(2, 4)
        b = rng.randint(1 - a, 3)
        if a + b <= 0 or gcd(a, abs(b)) > 1 or b == 0:
            raise Retry
        u, w = lin_tex([(a, "n")], b), lin_tex([(a, "n")], a + b)
        v, D, ue, we = F(1, a * (a + b)), a, f"({a}*n+({b}))", f"({a}*n+({a + b}))"
        first = F(1, a + b)
    c = rng.choice([1, 1, D, 2])
    v *= c
    br_ = lambda s: s if s == "n" else f"({s})"              # noqa: E731
    t = rf"\dfrac{{{c}}}{{{br_(u)}{br_(w)}}}"
    if c == D and D > 1 and rng.random() < 0.3:
        raise Retry
    cands = [(v * D, rf"部分分数に分解したときの係数 $\dfrac{{1}}{{{D}}}$ を忘れていないか.") if D > 1 else (v * 2, "計算を確かめよう."), (DIV, "部分分数に分解すると, 途中の項が打ち消し合う."), (v / D if D > 1 else v / 2, "計算を確かめよう."), (F(c, 1) / D * F(1, D) if F(c, D * D) != v else v * 3, "残る項を確かめよう."), (F(0), "それは $a_n$ の極限. 部分和の極限を求める.")]
    dt = rf"\dfrac{{1}}{{{u}}}-\dfrac{{1}}{{{w}}}"
    cf = F(c, D)
    return Problem("部分分数に分解して求める級数の和", "標準", rf"級数 $\displaystyle\sum_{{n=1}}^\infty {t}$ の和を求めよ.", pick(v, cands), hints=[rf"${t}={'' if cf == 1 else tex_fr(cf)}\left({dt}\right)$.", "部分和を書き並べて, 打ち消し合う項を調べる."],
                   solution=[rf"${t}={'' if cf == 1 else tex_fr(cf)}\left({dt}\right)$.", rf"部分和で打ち消し合わずに残り, $0$ に近づかない項の和は ${tex_fr(first)}$. よって, 級数の和は ${tex_fr(v)}$."], meta=dict(kind="tel", f=f"{c}/({ue}*{we})", v=str(v)), graph=sgraph(f"{c}/({ue}*{we})", v, sum=1, N=40))


def g_rdiv(rng):
    a, b, c = rng.randint(1, 5), rng.randint(1, 5), rng.randint(1, 6)
    S = lambda t: rf"\displaystyle\sum_{{n=1}}^\infty {t}"   # noqa: E731
    r1, r2 = rng.choice([F(2, 3), F(3, 4), F(-1, 2), F(-4, 5), F(5, 6)]), rng.choice([F(3, 2), F(-5, 4), F(-1), F(4, 3)])
    g = lambda r: rf"\left({tex_fr(r)}\right)^n"             # noqa: E731
    con = [(S(g(r1)), f"公比 ${tex_fr(r1)}$ の等比級数で, 収束する.", f"({r1})**n", "r"), (S(rf"\dfrac{{{c}}}{{n(n+1)}}"), f"部分分数に分解すると, 和は ${c}$ になる.", f"{c}/(n*(n+1))", "t"), (S(rf"\dfrac{{{a}}}{{{b + 1}^n}}"), rf"公比 $\dfrac{{1}}{{{b + 1}}}$ の等比級数で, 収束する.", f"{a}/{b + 1}**n", "r"), (S(rf"\dfrac{{1}}{{(2n-1)(2n+1)}}"), r"部分分数に分解すると, 和は $\dfrac12$ になる.", "1/((2*n-1)*(2*n+1))", "t")]
    div = [(S(rf"\dfrac{{{co(a)}n}}{{{co(b)}n+{c}}}"), rf"$a_n\to{tex_fr(F(a, b))}\neq 0$ なので発散する.", f"{a}*n/({b}*n+{c})", "l"), (S(rf"\dfrac{{{c}}}{{n}}"), r"$a_n\to 0$ だが, 調和級数の定数倍なので発散する.", f"{c}/n", "h"), (S(g(r2)), f"公比 ${tex_fr(r2)}$ の等比級数で, 発散する.", f"({r2})**n", "g"),
           (S(r"\left(\sqrt{n+1}-\sqrt n\right)"), r"$a_n\to 0$ だが, 部分和は $\sqrt{n+1}-1$ で, $\infty$ に発散する.", "sqrt(n+1)-sqrt(n)", "s"), (S(rf"(-1)^n\cdot {c + 1}"), "$a_n$ が $0$ に近づかないので発散する.", f"(-1)**n*{c + 1}", "o")]
    pos = rng.random() < 0.55
    A, B = (con, div) if pos else (div, con)
    ok, ot = rng.choice(A), rng.sample(B, 3)
    return Problem("級数の収束と発散", "標準", f"次の級数のうち, {'収束' if pos else '発散'}するものを選べ.", [Choice(ok[0], True, value=(ok[2], pos))] + [Choice(z[0], why=z[1], value=(z[2], not pos)) for z in ot], hints=[r"まず $\displaystyle\lim_{n\to\infty}a_n=0$ かどうかを調べる. $0$ でなければ発散する.", "$a_n\\to 0$ でも, 収束するとは限らない. 等比級数か, 部分和が計算できる形かを調べる."],
                   solution=[f"${ok[0]}$: {ok[1]}", f"ほかの3つは, どれも{'発散' if pos else '収束'}する."], meta=dict(kind="conv"), graph=sgraph(ok[2], None, sum=1, N=40))


# ------------------------------------------------------------
# 5. べき級数とマクローリン展開
# ------------------------------------------------------------
def g_wrn(rng):
    k = rng.choice([2, 3, 4, 5, F(1, 2), F(1, 3), F(1, 4), F(2, 3)])
    s = rng.choice([1, -1])
    sq = rng.random() < 0.3 and F(k) in (4, F(1, 4))
    b = s * F(k)
    X = "x^2" if sq else "x"
    ser = asc([b ** j for j in range(4)], "x") if not sq else "1" + "".join(("-" if b ** j < 0 else "+") + tex_fr(abs(b ** j)) + f"x^{2 * j}" for j in range(1, 4))
    R = 1 / F(k) if not sq else (F(1, 2) if k == 4 else F(2))
    bot = f"1{'-' if b > 0 else '+'}{cm(abs(b), X)}"
    bo2 = f"1{'+' if b > 0 else '-'}{cm(abs(b), X)}"
    T = lambda r, d: rf"|x|<{tex_fr(r)},\ \ \dfrac{{1}}{{{d}}}"                      # noqa: E731
    R2 = 1 / R
    be, be2 = f"1/(1-({b})*{'x**2' if sq else 'x'})", f"1/(1+({b})*{'x**2' if sq else 'x'})"
    C = [Choice(T(R, bot), True, value=(str(R), be)), Choice(T(R2, bot), why=rf"公比の絶対値 $\left|{cm(b, X)}\right|$ が $1$ より小さくなる $x$ の範囲を求める.", value=(str(R2), be)), Choice(T(R, bo2), why=r"公比の符号を確かめよう. 和は $\dfrac{1}{1-r}$.", value=(str(R), be2)), Choice(T(R2, bo2), why="公比の符号と, 収束する範囲を確かめよう.", value=(str(R2), be2))]
    c = [b ** j for j in range(11)] if not sq else [b ** (j // 2) if j % 2 == 0 else F(0) for j in range(17)]
    return Problem("べき級数の収束する範囲と和", "基本", rf"べき級数 ${ser}+\cdots$ が収束する $x$ の範囲と, そのときの和を求めよ.", C, hints=["等比級数とみて, 公比を求める.", rf"公比は ${cm(b, X)}$."], solution=[rf"公比 ${cm(b, X)}$ の等比級数なので, $\left|{cm(b, X)}\right|<1$ すなわち $|x|<{tex_fr(R)}$ のときに限り収束する.", rf"和は $\dfrac{{1}}{{1-r}}=\dfrac{{1}}{{{bot}}}$."],
                   meta=dict(kind="pws", c=[str(z) for z in c[:8]], R=str(R), f=be), graph=tgraph(be, c, 0, (-2.2 * R, 2.2 * R), R=float(R)))


def pw(a, e_):
    """a^n などの TeX(分数や負の数には括弧)"""
    a = F(a)
    if a == 1:
        return ""
    t = tex_fr(a)
    return (rf"\left({t}\right)" if a < 0 or a.denominator > 1 else t) + f"^{e_}"


def gen_tex(kind, a, sgn=True, fac=True):
    """一般項の TeX(Σ の中身)。sgn=False: (-1)^n を落とす, fac=False: 階乗を n などにする"""
    A = abs(F(a))
    if kind == "exp":
        return rf"\dfrac{{{pw(a if sgn else -a, 'n') or 1}}}{{{'n!' if fac else 'n'}}}x^n", "n=0" if fac else "n=1"
    if kind in ("sin", "cos"):
        m = "2n+1" if kind == "sin" else "2n"
        pa = "" if A == 1 else f"{tex_fr(A)}^{{{m}}}"
        top = (("(-1)^n" + (rf"\cdot {pa}" if pa else "")) if sgn else (pa or "1"))
        return rf"\dfrac{{{top}}}{{{f'({m})!' if fac else m}}}x^{{{m}}}", "n=0" if fac or kind == "sin" else "n=1"
    if kind == "log":
        neg = a < 0                                          # log(1-Ax) = -Σ A^n x^n / n
        pa = pw(A, "n")
        if neg:
            return ("-" if sgn else "") + rf"\dfrac{{{pa or 1}}}{{{'n' if fac else 'n!'}}}x^n", "n=1"
        top = ("(-1)^{n-1}" + (rf"\cdot {pa}" if pa else "")) if sgn else (pa or "1")
        return rf"\dfrac{{{top}}}{{{'n' if fac else 'n!'}}}x^n", "n=1"
    return (pw(a if sgn else -a, "n")) + "x^n" if fac else rf"\dfrac{{{pw(a, 'n') or 1}}}{{n!}}x^n", "n=0"


def gen_coef(kind, a, sgn, fac, n=7):
    """gen_tex と同じ規則で計算した係数(検算用)"""
    A, out = abs(F(a)), []
    for k in range(n):
        if kind == "exp":
            c = (F(a) if sgn else -F(a)) ** k * (F(1, factorial(k)) if fac else (F(1, k) if k else 0))
        elif kind in ("sin", "cos"):
            o = 1 if kind == "sin" else 0
            c = F(0) if k % 2 != o or (not fac and k == 0) else A ** k * ((-1) ** (k // 2) if sgn else 1) * (F(1, factorial(k)) if fac else F(1, k))
        elif kind == "log":
            d = F(0) if k == 0 else A ** k * (F(1, k) if fac else F(1, factorial(k)))
            c = (-d if sgn else d) if a < 0 else d * ((-1) ** (k - 1) if sgn else 1)
        else:
            c = (F(a) if sgn else -F(a)) ** k if fac else F(a) ** k / factorial(k)
        out.append(str(F(c)))
    return out


def g_wmc(rng):
    kind, a = rng.choice(["exp", "sin", "cos", "log", "geo"]), rng.choice([2, 3, 4, -1, -2, -3, F(1, 2), 5])
    if kind in ("sin", "cos"):
        a = rng.choice([2, 3, 4, 5, F(1, 2)])
    if kind == "geo" and a == F(1, 2):
        a = -4
    S = lambda s, g: (lambda t: rf"\displaystyle\sum_{{{t[1]}}}^\infty {t[0]}")(gen_tex(kind, a, s, g))             # noqa: E731
    f, fe = fun(kind, a)
    V = lambda s, g: gen_coef(kind, a, s, g)                 # noqa: E731
    w1 = "符号を確かめよう. はじめの数項を書き出してみるとよい."
    w2 = {"log": r"$\log(1+x)$ の展開の分母は, 階乗ではなく $n$ である.", "geo": "分母に階乗はつかない. 等比級数の和の形である."}.get(kind, "分母は階乗である.")
    C = ch((S(True, True), V(True, True)), [(S(False, True), w1, V(False, True)), (S(True, False), w2, V(True, False)), (S(False, False), "符号と分母を確かめよう.", V(False, False)) if kind != "geo" else (rf"\displaystyle\sum_{{n=0}}^\infty {tex_fr(F(a))}x^n" if a != -1 else r"\displaystyle\sum_{n=0}^\infty nx^n", rf"公比は ${cm(a, 'x')}$ である." if a != -1 else "はじめの数項を確かめよう.", [str(F(a))] * 7 if a != -1 else [str(k) for k in range(7)])])
    base = {"exp": r"$e^x=\displaystyle\sum_{n=0}^\infty\dfrac{x^n}{n!}$", "sin": r"$\sin x=\displaystyle\sum_{n=0}^\infty\dfrac{(-1)^n}{(2n+1)!}x^{2n+1}$", "cos": r"$\cos x=\displaystyle\sum_{n=0}^\infty\dfrac{(-1)^n}{(2n)!}x^{2n}$", "log": r"$\log(1+x)=\displaystyle\sum_{n=1}^\infty\dfrac{(-1)^{n-1}}{n}x^n$", "geo": r"$\dfrac{1}{1-x}=\displaystyle\sum_{n=0}^\infty x^n$"}[kind]
    c = coefs(kind, a, 12)
    R = f"$|x|<{tex_fr(1 / abs(F(a)))}$" if kind in ("log", "geo") else None
    return Problem("マクローリン展開", "基本", rf"関数 ${f}$ のマクローリン展開を選べ." + (f" ただし {R} とする." if R else ""), C, hints=[base + " を利用する.", f"$x$ を ${cm(a, 'x')}$ におきかえる."], solution=[base + f" の $x$ を ${cm(a, 'x')}$ におきかえる.", rf"はじめの項は ${asc(c[:5])}$ となる."], meta=dict(kind="mac", f=fe), graph=tgraph(fe, c, 0, xr(kind, a)))


def g_wty(rng):
    kind, m = rng.choice(["inv", "inv", "log", "exp", "ge"]), rng.randint(2, 5)
    if kind == "inv":
        f, fe, a, c, R = r"\dfrac1x", "1/x", m, [F((-1) ** k, m ** (k + 1)) for k in range(9)], m
        s = rf"$\dfrac1x=\dfrac{{1}}{{{m}+(x-{m})}}=\dfrac{{1}}{{{m}}}\cdot\dfrac{{1}}{{1+\frac{{x-{m}}}{{{m}}}}}$ と変形して, 等比級数の和の公式を使う."
        bad = [([abs(z) for z in c], "符号を確かめよう."), ([F((-1) ** k, m ** k) for k in range(9)], rf"$\dfrac{{1}}{{{m}}}$ をくくり出すのを忘れていないか."), ([F((-1) ** k, m) for k in range(9)], rf"公比は $-\dfrac{{x-{m}}}{{{m}}}$ である.")]
        pre = ""
    elif kind == "log":
        k_ = m
        f, fe, a, c, R = r"\log x", "log(x)", 1, coefs("log", 1, 8), 1
        s = r"$\log x=\log\{1+(x-1)\}$ と変形して, $\log(1+x)$ の展開を使う."
        bad = [([abs(z) for z in c], "符号を確かめよう."), ([z * (F(j, factorial(j)) if j else 1) for j, z in enumerate(c)], "分母は階乗ではない."), ([F(1)] + c[1:], r"$\log 1=0$ なので, 定数項は $0$.")]
        pre = ""
        if rng.random() < 0.5:                               # log(kx) は 1/k のまわり → かわりに k log x
            f, fe, c = rf"{k_}\log x", f"{k_}*log(x)", [k_ * z for z in c]
            bad = [([k_ * z for z in q] if j < 2 else [F(k_)] + c[1:], w) for j, (q, w) in enumerate(bad)]
            s = rf"${k_}\log x={k_}\log\{{1+(x-1)\}}$ と変形して, $\log(1+x)$ の展開を使う."
    elif kind == "exp":
        a, R = rng.choice([1, 2, 3, -1]), None
        f, fe = "e^x", "exp(x)"
        c = [F(1, factorial(k)) for k in range(9)]
        s = rf"$e^x=e^{{{a}}}\cdot e^{{x-{a if a > 0 else f'({a})'}}}$ と変形する."
        pre = "e" if a == 1 else f"e^{{{a}}}"
        bad = [([F(1)] * 9, "階乗で割るのを忘れていないか."), ([F(1)] + [F(1, k) for k in range(1, 9)], "分母は階乗である."), ([F((-1) ** k, factorial(k)) for k in range(9)], "符号を確かめよう.")]
    else:
        a = rng.choice([1, 2, 3])
        q = a + 1
        f, fe, c, R = rf"\dfrac{{1}}{{{q}-x}}", f"1/({q}-x)", [F(1)] * 9, 1
        s = rf"$\dfrac{{1}}{{{q}-x}}=\dfrac{{1}}{{1-(x-{a})}}$ と変形して, 等比級数の和の公式を使う."
        pre = ""
        bad = [([F((-1) ** k) for k in range(9)], "公比の符号を確かめよう."), ([F(1, factorial(k)) for k in range(9)], "階乗はつかない. $f^{(n)}(a)=n!$ である."), ([F(k + 1) for k in range(9)], "$f^{(n)}(a)$ の値を確かめよう.")]
    u = f"(x{-a:+d})"
    T = lambda z: (rf"{pre}\left\{{{asc(z[:4], u)}+\cdots\right\}}" if pre else asc(z[:4], u) + r"+\cdots", ("E**(%d)*(" % a if pre else "(") + val(z[:4], str(a)) + ")")                 # noqa: E731
    g = [float(z) * (2.718281828459045 ** a if pre else 1) for z in c]
    return Problem("テイラー展開", "標準", rf"関数 ${f}$ の $x={a}$ におけるテイラー展開を選べ.", ch(T(c), [(T(z)[0], w, T(z)[1]) for z, w in bad]), hints=[f"$x{-a:+d}$ を1つのかたまりとみて変形する.", r"または, $\dfrac{f^{(n)}(a)}{n!}$ を順に計算する."], solution=[s, f"はじめの項は ${T(c)[0]}$."],
                   meta=dict(kind="taylor", f=fe, a=str(a), n=3), graph=tgraph(fe, g, a, (a - 2, a + 2) if kind == "exp" else (0.1, a + R * 1.8) if kind != "ge" else (a - 2, a + 0.9), **({"R": float(R)} if R else {})))


def g_wpr(rng):
    m, kind, a = rng.randint(1, 2), rng.choice(["exp", "exp", "sin", "cos", "log", "geo"]), rng.choice([2, 3, -1, -2, 1])
    if kind in ("sin", "cos"):
        a = abs(a)
    if kind == "geo" and abs(a) == 1:
        a = 3
    j = {"sin": rng.choice([1, 3]), "cos": rng.choice([2, 4])}.get(kind, rng.randint(2, 4))
    n = m + j
    c = coefs(kind, a, n)
    v = c[j]
    p = "x" if m == 1 else "x^2"
    f, fe = fun(kind, a)
    cands = [(c[n] if c[n] else 2 * v, rf"${p}$ をかけると, 次数が ${m}$ 上がる. もとの展開の $x^{j}$ の係数を見る." if c[n] else "計算を確かめよう."), (-v, "符号を確かめよう."), (v * factorial(j) if kind in ("exp", "sin", "cos") and j > 1 else v * 3, "階乗を確かめよう." if kind in ("exp", "sin", "cos") and j > 1 else "計算を確かめよう."), (v * F(factorial(j), factorial(n)) if kind in ("exp", "sin", "cos") else v / 2, rf"分母は ${n}!$ ではなく ${j}!$ である." if kind in ("exp", "sin", "cos") else "計算を確かめよう."), (v * 4, "計算を確かめよう."), (F(0), "もとの展開の係数を確かめよう.")]
    b = coefs(kind, a, 8)
    return Problem("積の展開の係数", "標準", rf"関数 ${p}{f}$ のマクローリン展開の, $x^{n}$ の係数を求めよ.", pick(v, cands), hints=[rf"${f}$ のマクローリン展開に ${p}$ をかける.", f"もとの展開の ${'x' if j == 1 else f'x^{j}'}$ の係数を求めればよい."], solution=[rf"${f}={asc(c[:j + 1])}+\cdots$.", rf"${p}$ をかけると, $x^{n}$ の係数は ${tex_fr(v)}$."],
                   meta=dict(kind="coef", f=f"x**{m}*{fe}", n=n), graph=tgraph(f"x**{m}*({fe})", [F(0)] * m + b, 0, xr(kind, a)))


# ------------------------------------------------------------
# 6. オイラーの公式
# ------------------------------------------------------------
def cpx(x, y):
    """(TeX, 式) の組 x, y から x + yi の (TeX, 値の組)"""
    zx, zy = x[0] == "0", y[0] == "0"
    yt = "" if zy else ("i" if y[0] == "1" else "-i" if y[0] == "-1" else (rf"{y[0]}" + (r"\," if "sqrt" in y[0] and "dfrac" not in y[0] else "") + "i"))
    t = yt if zx and not zy else x[0] if zy else x[0] + ("" if yt.startswith("-") else "+") + yt
    return t, (x[1], y[1])


def i4(ok, bad):
    return ch(ok, [(z[0], w, z[1]) for z, w in bad])


def cgraph(r, th, n):
    return dict(kind="cpow", r=float(r), th=float(th), n=n)


AX = {F(0): (1, 0), F(1, 2): (0, 1), F(1): (-1, 0), F(3, 2): (0, -1)}


def g_eval(rng):
    if rng.random() < 0.3:
        th = rng.choice([F(1, 2), F(1), F(3, 2)])
        x, y = AX[th]
        cs = lambda a, b: (sq_tex(2 * a, 1), sq_tex(2 * b, 1))                       # noqa: E731
        A, B = cs(x, y), cs(-x, -y)
        W = [(B, "符号を確かめよう."), (cs(y, x) if (y, x) != (x, y) else cs(1, 1), r"$\cos\theta$ が実部, $\sin\theta$ が虚部である."), (cs(-y, -x), "実部と虚部を確かめよう."), (cs(1, 1), r"$\cos\theta$, $\sin\theta$ の値を確かめよう.")]
    else:
        th, sc, c, ss, s = quad_angle(rng)
        cs = lambda a, p, b, q: (sq_tex(a, p), sq_tex(b, q))                         # noqa: E731
        A = cs(sc, c, ss, s)
        W = [(cs(ss, s, sc, c), r"$\cos\theta$ が実部, $\sin\theta$ が虚部である.") if c != s else (cs(-sc, c, -ss, s), "符号を確かめよう."), (cs(-sc, c, ss, s), r"$\cos\theta$ の符号を確かめよう."), (cs(sc, c, -ss, s), r"$\sin\theta$ の符号を確かめよう.")]
    neg = rng.random() < 0.3
    sh = th - 2 if neg else th
    p = rng.choice([0, 0, 1, 2, -1])
    E_ = {0: "", 1: "e", 2: "e^2", -1: "e^{-1}"}[p]

    def T(z):
        t, (u, v) = cpx(*z)
        if p:
            one = z[0][0] == "0" or z[1][0] == "0"
            t = {"1": E_, "-1": "-" + E_, "i": E_ + "i", "-i": "-" + E_ + "i"}[t] if one else E_ + rf"\left({t}\right)"
        return t, (f"exp({p})*({u})", f"exp({p})*({v})")
    im = {F(1): r"\pi i", F(-1): r"-\pi i"}.get(sh, (pi_tex(sh).replace("dfrac", "frac") + "i"))
    ex_ = (str(p) + ("" if im.startswith("-") else "+") if p else "") + im
    ok = T(A)
    bad = [(T(z), w) for z, w in W]
    return Problem("e^(p+iq) の値", "基本", rf"$e^{{{ex_}}}$ を $a+bi$ の形で表せ." if not p else rf"$e^{{{ex_}}}$ の値を, $a+bi$ またはその定数倍の形で表せ.", i4(ok, bad), hints=[r"$e^{p+iq}=e^p(\cos q+i\sin q)$.", "角の位置を単位円で確かめる."],
                   solution=[rf"$\cos\left({pi_tex(sh)}\right)={A[0][0]}$, $\sin\left({pi_tex(sh)}\right)={A[1][0]}$.", rf"よって ${ok[0]}$."], meta=dict(kind="cval", v=(f"exp({p})*cos(PI*({sh}))", f"exp({p})*sin(PI*({sh}))")), graph=cgraph(1, float(sh) * pi, 1))


def g_epol(rng):
    th, sc, c, ss, s = quad_angle(rng)
    k = rng.randint(1, 4)
    if c == 2:
        x, y, r = (str(sc * k), str(sc * k)), (str(ss * k), str(ss * k)), (co(k) + r"\sqrt2", f"{k}*sqrt(2)")
        r2 = (str(k), str(k))
    else:
        x, y, r = sq_tex(sc * 2 * k, c), sq_tex(ss * 2 * k, s), (str(2 * k), str(2 * k))
        r2 = (str(4 * k * k), str(4 * k * k))
    z = cpx(x, y)[0]
    T = lambda q, t: (("" if q[0] == "1" else q[0]) + f"e^{{{pi_tex(t).replace('dfrac', 'frac')}i}}", (f"({q[1]})*cos(PI*({t}))", f"({q[1]})*sin(PI*({t}))"))                                # noqa: E731
    ok = T(r, th)
    bad = [(T(r, (th + 1) % 2), r"$\tan\theta$ の値は同じだが, 反対側の点になる."), (T(r, 2 - th), r"$\sin\theta$ の符号を確かめよう."), (T(r2, th), r"絶対値は $\sqrt{a^2+b^2}$ である."), (T(r, F(1, 2) - th if th < F(1, 2) and c != s else (th + F(1, 2)) % 2), "角の値を確かめよう.")]
    return Problem("複素数を re^(iθ) の形で表す", "基本", rf"複素数 ${z}$ を $re^{{i\theta}}$ $(r>0,\ 0\leqq\theta<2\pi)$ の形で表せ.", i4(ok, bad), hints=[r"$r=\sqrt{a^2+b^2}$, $\cos\theta=\dfrac ar$, $\sin\theta=\dfrac br$.", "どの象限の点かを確かめる."], solution=[rf"$r={r[0]}$. 点は第{1 + int(th / F(1, 2))}象限にあり, $\theta={pi_tex(th)}$.", rf"よって ${ok[0]}$."],
                   meta=dict(kind="cval", v=(x[1], y[1])), graph=cgraph(eval(r[1], {"sqrt": sqrt}), float(th) * pi, 1))


def g_eder(rng):
    p, q = rng.randint(-4, 4), nz(rng, -5, 5)
    A = (str(p), str(p)), (str(q), str(q))
    t = cpx(*A)[0]
    E_ = f"e^{{{t}x}}" if p == 0 else f"e^{{({t})x}}"
    b = lambda z: z if "+" not in z[1:] and "-" not in z[1:] and not z.startswith("-") else f"({z})"                 # noqa: E731
    sec = rng.random() < 0.4
    S = lambda u, v: cpx((str(u), str(u)), (str(v), str(v)))                         # noqa: E731

    def T(z):
        c = z[0]
        return ("" if c == "1" else "-" if c == "-1" else b(c) if "i" in c and c not in ("i",) else c) + E_, z[1]
    if sec:
        u, v = p * p - q * q, 2 * p * q
        ok = S(u, v)
        bad = [(S(p * p + q * q, v), "$i^2=-1$ である."), (S(p, q), "それは第1次導関数."), (S(u, -v) if v else S(-u, 0), "計算の符号を確かめよう."), (S(2 * p, 2 * q), rf"第2次導関数は ${b(t)}^2{E_}$. 2倍ではなく2乗である.")]
        h, sol, d = rf"$(e^{{\alpha x}})''=\alpha^2e^{{\alpha x}}$.", rf"${b(t)}^2={ok[0]}$.", "第2次導関数"
    else:
        ok = S(p, q)
        bad = [(S(p, -q), "虚部の符号を確かめよう."), (S(1, 0) if (p, q) != (1, 0) else S(2, 0), r"$\alpha$ をかけるのを忘れていないか."), (S(-q, p) if (-q, p) != (p, q) else S(q, q), rf"かけるのは $\alpha={t}$ である."), (S(p, 0) if p else S(q, 0), "虚部も含めてかける.")]
        h, sol, d = r"$(e^{\alpha x})'=\alpha e^{\alpha x}$.", rf"$\alpha={t}$.", "導関数"
    r = sqrt(p * p + q * q)
    return Problem("複素数の値をとる関数の導関数", "基本", rf"実数 $x$ の関数 ${E_}$ の{d}を求めよ.", i4(T(ok), [(T(z), w) for z, w in bad]), hints=[h, r"$\alpha$ が複素数でも, 実数のときと同じ公式が成り立つ."], solution=[sol, rf"よって ${T(ok)[0]}$."], meta=dict(kind="cval", v=(str(p * p - q * q), str(2 * p * q)) if sec else (str(p), str(q))), graph=cgraph(r, atan2(q, p), 2 if sec else 1))


def g_epow(rng):
    if rng.random() < 0.45:
        x, y = rng.choice([1, -1]), rng.choice([1, -1])
        n = rng.randint(4, 12)
        z, r, th = cpx((str(x), ""), (str(y), ""))[0], r"\sqrt2", {(1, 1): F(1, 4), (-1, 1): F(3, 4), (-1, -1): F(5, 4), (1, -1): F(7, 4)}[(x, y)]
        u, v = 1, 0
        for _ in range(n):
            u, v = u * x - v * y, u * y + v * x
        S = lambda a, b: cpx((str(a), str(a)), (str(b), str(b)))                     # noqa: E731
        ok = S(u, v)
        m = u or v
        rn, re = rf"(\sqrt2)^{{{n}}}", sqrt(2)
        bad = [(S(-u, -v), "角の大きさを確かめよう."), (S(v, u) if u != v else S(-u, v), "実部と虚部を確かめよう."), (S(2 * u, 2 * v), rf"絶対値は ${rn}$ である."), (S(-v, -u) if u != -v else S(u, -v), "角の大きさを確かめよう."), (S(n * m, 0), "$n$ 倍ではなく $n$ 乗である."), (S(u, v + m) if v == 0 else S(u + m, v), "角の大きさを確かめよう.")]
    else:
        th, sc, c, ss, s = quad_angle(rng)
        if c == 2:
            raise Retry
        k = rng.choice([1, 2])                               # k = 1: 絶対値 1, k = 2: 絶対値 2
        n = rng.randint(4, 10) if k == 1 else rng.randint(3, 6)
        z = cpx(sq_tex(k * sc, c), sq_tex(k * ss, s))[0]
        r, re, M = ("1", 1, 1) if k == 1 else ("2", 2, 2 ** n)
        rn = "1" if k == 1 else f"2^{{{n}}}"

        def S(t, M=M):
            t = F(t) % 2
            if t in AX:
                a, b = AX[t]
                return cpx(sq_tex(2 * M * a, 1), sq_tex(2 * M * b, 1))
            b0 = min((t % 1), 1 - (t % 1))
            c_, s_ = {F(1, 6): (3, 1), F(1, 3): (1, 3)}[b0]
            return cpx(sq_tex(M * (1 if t < F(1, 2) or t > F(3, 2) else -1), c_), sq_tex(M * (1 if t < 1 else -1), s_))
        ok = S(n * th)
        bad = [(S(n * th + 1), "角の大きさを確かめよう."), (S(-n * th) if (2 * n * th) % 2 else S(n * th + F(1, 2)), "虚部の符号を確かめよう." if (2 * n * th) % 2 else "角の大きさを確かめよう."), (S((n + 1) * th), "角の大きさを確かめよう."), (S((n - 1) * th), "角の大きさを確かめよう."), (S(n * th, 2 * M), f"絶対値は ${rn}$ である.")]
    zz = rf"\left({z}\right)" if "dfrac" in z else f"({z})"
    t = (n * th) % 2
    return Problem("ド・モアブルの公式", "標準", rf"${zz}^{{{n}}}$ の値を求めよ.", i4(ok, bad), hints=[rf"$r(\cos\theta+i\sin\theta)$ の形で表すと, $r={r}$, $\theta={pi_tex(th)}$.", r"$(\cos\theta+i\sin\theta)^n=\cos n\theta+i\sin n\theta$."],
                   solution=[rf"$r={r}$, $\theta={pi_tex(th)}$ なので, $n$ 乗の絶対値は ${rn}$, 角は ${n}\times {pi_tex(th)}={pi_tex(n * th)}$.", rf"$2\pi$ の整数倍をひくと角は ${pi_tex(t)}$ と同じなので, 値は ${ok[0]}$."], meta=dict(kind="cval", v=(f"{re}**{n}*cos(PI*({n * th}))", f"{re}**{n}*sin(PI*({n * th}))")), graph=cgraph(re, float(th) * pi, n))


def g_elam(rng):
    p, q = rng.randint(-4, 4), rng.randint(1, 5)
    b, c = -2 * p, p * p + q * q
    eq = lin_tex([(1, "y''"), (b, "y'"), (c, "y")]) + "=0"
    T = lambda u, v: ((rf"\pm {co(v)}i" if u == 0 else rf"{u}\pm {co(v)}i"), (u, v))                                  # noqa: E731
    ok = T(p, q)
    bad = [(T(-p, q), rf"$\lambda^2{'+' if b >= 0 else '-'}{abs(b)}\lambda+{c}=0$ の解の公式の符号を確かめよう.") if p else (T(0, c), rf"$\lambda^2=-{c}$ である."), (T(2 * p, 2 * q) if p else T(0, 2 * q), "解の公式の分母の $2$ を忘れていないか."), (T(p, q * q) if q > 1 else T(p, 2), "根号の中の計算を確かめよう."), (T(q, abs(p)) if p and abs(p) != q else T(p + 1, q), "実部と虚部が逆になっていないか." if p and abs(p) != q else "計算を確かめよう."), (T(p, q + 1), "計算を確かめよう.")]
    L = lin_tex([(1, r"\lambda^2"), (b, r"\lambda")], c)
    return Problem("微分方程式を満たす λ", "標準", rf"関数 $y=e^{{\lambda x}}$ ($\lambda$ は複素数の定数)が ${eq}$ を満たすとき, $\lambda$ の値を求めよ.", i4(ok, bad), hints=[r"$y'=\lambda e^{\lambda x}$, $y''=\lambda^2e^{\lambda x}$ を代入する.", rf"$e^{{\lambda x}}\neq 0$ なので ${L}=0$."], solution=[rf"代入すると $({L})e^{{\lambda x}}=0$.", rf"${L}=0$ を解いて $\lambda={ok[0]}$."],
                   meta=dict(kind="lam", b=b, c=c), graph=cgraph(sqrt(c), atan2(q, p), 1))


REGISTRY_T1 = [
    ProblemType("t1_lin", "1次近似式", "基本", g_lin1),
    ProblemType("t1_quad", "2次近似式", "基本", g_quad2),
    ProblemType("t1_val", "近似値", "標準", g_apv),
]
REGISTRY_T2 = [
    ProblemType("t2_cub", "3次近似式", "基本", g_cub3),
    ProblemType("t2_coef", "近似式の係数", "基本", g_co),
    ProblemType("t2_ext", "極値の判定", "標準", g_exm),
]
REGISTRY_SQ = [
    ProblemType("sq_rat", "分数の形", "基本", g_srat),
    ProblemType("sq_geo", "等比数列", "基本", g_sgeo),
    ProblemType("sq_root", "根号の差", "標準", g_srt),
    ProblemType("sq_frac", "等比数列をふくむ式", "標準", g_sfr),
]
REGISTRY_SR = [
    ProblemType("sr_geo", "等比級数の和", "基本", g_rgeo),
    ProblemType("sr_rep", "循環小数", "基本", g_rrep),
    ProblemType("sr_tel", "部分分数に分解", "標準", g_rtel),
    ProblemType("sr_conv", "収束と発散の判定", "標準", g_rdiv),
]
REGISTRY_PW = [
    ProblemType("pw_range", "収束する範囲と和", "基本", g_wrn),
    ProblemType("pw_mac", "マクローリン展開", "基本", g_wmc),
    ProblemType("pw_tay", "テイラー展開", "標準", g_wty),
    ProblemType("pw_prod", "積の展開の係数", "標準", g_wpr),
]
REGISTRY_EU = [
    ProblemType("eu_val", "e^(p+iq) の値", "基本", g_eval),
    ProblemType("eu_pol", "re^(iθ) の形で表す", "基本", g_epol),
    ProblemType("eu_der", "導関数", "基本", g_eder),
    ProblemType("eu_pow", "ド・モアブルの公式", "標準", g_epow),
    ProblemType("eu_lam", "微分方程式を満たす λ", "標準", g_elam),
]


def tab_approx1():
    render("approx1", REGISTRY_T1, "演習 — 多項式による近似(1)", IIIA)


def tab_approx2():
    render("approx2", REGISTRY_T2, "演習 — 多項式による近似(2)", IIIA)


def tab_sequence():
    render("sequence", REGISTRY_SQ, "演習 — 数列の極限", IIIA)


def tab_series():
    render("series", REGISTRY_SR, "演習 — 級数", IIIA)


def tab_power():
    render("powers", REGISTRY_PW, "演習 — べき級数とマクローリン展開", IIIA)


def tab_euler():
    render("euler", REGISTRY_EU, "演習 — オイラーの公式", IIIA)
