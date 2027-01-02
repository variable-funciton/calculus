"""数学IIIA 1章 の補章の演習

REGISTRY_SP1 基本:剰余項 / 収束半径 / 発散の速さ　標準:誤差の限界 / 関数の極限を利用する / 正項級数の収束・発散 / 項ごとの微分・積分
Choice.value は検算用の式(θ は v)。meta は検算用。graph は worksheet.py の taylor, seq。
"""
from fractions import Fraction
from math import exp, factorial

from topics.courses import IIIA
from topics.ex_core import Choice, Problem, ProblemType, lin_tex, render, tex_fr
from topics.ex_ode1 import co1, mk
from topics.ex_series1 import asc, coefs, fun, sgraph, tgraph

F = Fraction
SUM = r"\displaystyle\sum_{n=1}^\infty "
TH = "ただし, $0<\\theta<1$ とする."


def ath(a):
    """指数や sin の中の aθx"""
    return f"{co1(a)}\\theta x"


def one(a, th=True):
    """(1 + aθx) の中"""
    return f"1{'-' if a < 0 else '+'}{'' if abs(a) == 1 else abs(a)}" + (r"\theta x" if th else "x")


def xn(n):
    return "x" if n == 1 else f"x^{n}"


# ------------------------------------------------------------
# マクローリンの定理と誤差の限界
# ------------------------------------------------------------
def rem(kind, a, n):
    """剰余項 f^(n)(θx)/n! x^n の (TeX, 値, 微分した式 f^(n) の TeX)"""
    c = F(a) ** n
    if kind == "exp":
        k = c / factorial(n)
        return lin_tex([(k, f"e^{{{ath(a)}}}{xn(n)}")]), f"({k})*exp({a}*v*x)*x**{n}", lin_tex([(c, f"e^{{{co1(a)}x}}")])
    if kind == "log":
        k = (-1) ** (n - 1) * c / n
        d = one(a)
        T = lambda z, b: rf"{'-' if z < 0 else ''}\dfrac{{{abs(z.numerator) if abs(z.numerator) != 1 else ''}{xn(n)}}}{{{z.denominator if z.denominator > 1 else ''}({b})^{n}}}"   # noqa: E731
        m = (-1) ** (n - 1) * factorial(n - 1) * c
        return T(F(k), d), f"({k})*(x/(1+({a})*v*x))**{n}", rf"{'-' if m < 0 else ''}\dfrac{{{abs(m)}}}{{({one(a, False)})^{n}}}"
    k = c                                                                                      # 1/(1 - ax)
    d = one(-a)
    s = "-" if k < 0 else ""
    m = factorial(n) * c
    return rf"{s}\dfrac{{{'' if abs(k) == 1 else abs(k)}{xn(n)}}}{{({d})^{n + 1}}}", f"({k})*x**{n}/(1-({a})*v*x)**{n + 1}", rf"{'-' if m < 0 else ''}\dfrac{{{abs(m)}}}{{({one(-a, False)})^{n + 1}}}"


def g_rem(rng):
    kind, n = rng.choice(["exp", "exp", "log", "geo"]), rng.choice([2, 3, 4])
    a = rng.choice([1, -1, 2, -2, 3] if kind == "exp" else [1, -1, 2] if kind == "log" else [1, 2, -2])
    ok = rem(kind, a, n)
    f = fun(kind, a)
    Z = lambda t: ("R_{%d}=%s" % (n, t[0]), t[1])                                             # noqa: E731
    o = rem(kind, a, n + 1)
    bad = []
    if kind == "exp":
        c = F(a) ** n
        bad = [((lin_tex([(c / factorial(n), xn(n))]), f"({c / factorial(n)})*x**{n}"), f"これは近似式の $x^{n}$ の項である. 剰余項では, 微分係数を $0$ ではなく $\\theta x$ で考える."),
               ((lin_tex([(c, f"e^{{{ath(a)}}}{xn(n)}")]), f"({c})*exp({a}*v*x)*x**{n}"), f"${n}!$ で割るのを忘れていないか."),
               ((lin_tex([(c / factorial(n), f"e^{{{co1(a)}x}}{xn(n)}")]), f"({c / factorial(n)})*exp({a}*x)*x**{n}"), "微分係数は, $x$ ではなく $0$ と $x$ の間の点 $\\theta x$ で考える.")]
    elif kind == "log":
        w = rem("log", a, n)
        fl = (w[0][1:] if w[0].startswith("-") else "-" + w[0], f"-({w[1]})")
        k = (-1) ** (n - 1) * F(a) ** n * factorial(n - 1)
        bad = [(fl, f"$f(x)$ を ${n}$ 回微分した式の符号を確かめよう."), ((lin_tex([(F(k) / factorial(n), xn(n))]), f"({F(k) / factorial(n)})*x**{n}"), f"これは近似式の $x^{n}$ の項である."),
               ((rf"{'-' if k < 0 else ''}\dfrac{{{'' if abs(k) == 1 else abs(k)}{xn(n)}}}{{({one(a)})^{n}}}", f"({k})*(x/(1+({a})*v*x))**{n}"), f"${n}!$ で割るのを忘れていないか.")]
    else:
        k = F(a) ** n
        s, q = ("-" if k < 0 else ""), ("" if abs(k) == 1 else abs(k))
        bad = [((rf"{s}\dfrac{{{q}{xn(n)}}}{{({one(-a)})^{n}}}", f"({k})*x**{n}/(1-({a})*v*x)**{n}"), "分母の指数を確かめよう. 1回微分するごとに $1$ 増える."),
               ((lin_tex([(k, xn(n))]), f"({k})*x**{n}"), f"これは近似式の $x^{n}$ の項である."),
               ((rf"{s}\dfrac{{{abs(k) * factorial(n)}{xn(n)}}}{{({one(-a)})^{n + 1}}}", f"({k * factorial(n)})*x**{n}/(1-({a})*v*x)**{n + 1}"), f"${n}!$ で割るのを忘れていないか.")]
    bad.append(((o[0], o[1]), f"これは $R_{{{n + 1}}}$ である."))
    c = coefs(kind, a, n)
    R = None if kind == "exp" else 1 / abs(a)
    xr = (-3, 3) if R is None else (-0.9 * R, 0.9 * R)
    return mk("剰余項", "基本", f"関数 $f(x)={f[0]}$ に, $n={n}$ としてマクローリンの定理を適用したときの剰余項 $R_{n}$ を求めよ. {TH}", Z(ok), [(Z(z), w) for z, w in bad],
              [f"$R_n=\\dfrac{{f^{{(n)}}(\\theta x)}}{{n!}}x^n$ である.", f"$f(x)$ を ${n}$ 回微分する."],
              [f"$f{chr(39) * n if n < 4 else '^{(4)}'}(x)={ok[2]}$.", f"$x$ を $\\theta x$ におきかえ, $x^{n}$ をかけて ${n}!$ で割ると $R_{n}={ok[0]}$."], dict(kind="rem", f=f[1], n=n), tgraph(f[1], [float(z) for z in c[:n]], 0, xr))


def g_err(rng):
    fn = rng.choice(["sin", "cos"])
    m = rng.choice([3, 5] if fn == "sin" else [2, 4])                                       # 近似式の次数
    q = rng.choice([2, 3, 4, 5, 10])
    n = m + 2                                                                               # 次の 0 でない項まで 0 が1つあるので R_{m+2} で見積もる
    x = F(1, q)
    V = lambda z: (tex_fr(z), str(z))                                                       # noqa: E731
    ok = x ** n / factorial(n)
    bad = [(V(x ** m / factorial(m)), "これは, 近似式の最後の項の大きさである."), (V(x ** n / n), f"${n}$ ではなく ${n}!$ で割る."), (V(x ** n), f"${n}!$ で割るのを忘れていないか."), (V(F(1, factorial(n))), f"$x^{n}$ をかけるのを忘れていないか.")]
    P = asc(coefs(fn, 1, m))
    lim = f"{tex_fr(x)}"
    return mk("誤差の限界", "標準", f"近似式 $\\{fn} x\\fallingdotseq {P}$ を用いて $\\{fn} {lim}$ の近似値を求める. $n={n}$ としたマクローリンの定理の剰余項と, $|\\sin\\theta x|\\leqq 1,\\ |\\cos\\theta x|\\leqq 1$ から得られる誤差の限界はどれか.", V(ok), bad,
              [f"$x^{m + 1}$ の係数は $0$ なので, この近似式は ${m + 1}$ 次までの近似式でもある. 誤差は $R_{n}$ である.", f"$|R_{n}|=\\left|\\dfrac{{f^{{({n})}}(\\theta x)}}{{{n}!}}x^{n}\\right|$."],
              [f"$f^{{({n})}}(\\theta x)$ は $\\pm\\sin\\theta x$ か $\\pm\\cos\\theta x$ なので, 絶対値は $1$ 以下.", f"$|R_{n}|\\leqq\\dfrac{{1}}{{{n}!}}\\left({lim}\\right)^{n}={tex_fr(ok)}$."], dict(kind="err", f=fn, m=m, n=n, x=float(x)), tgraph(f"{fn}(x)", [float(z) for z in coefs(fn, 1, m)], 0, (-4, 4)))


# ------------------------------------------------------------
# いろいろな数列の極限
# ------------------------------------------------------------
E_ = lambda a: (f"e^{{{a}}}" if a != 1 else "e", f"exp({a})")                                  # noqa: E731


def g_fn(rng):
    k = rng.choice(["sin", "tan", "log", "exp", "cos", "pow"])
    a, b = rng.choice([1, 2, 3, 4, 5]), rng.choice([1, 2, 3])
    N = lambda z: (tex_fr(z), str(F(z)))                                                    # noqa: E731
    INFT = (r"\infty", "1e99")
    an, bn = f"{a}", "" if b == 1 else str(b)
    d = rf"{bn}n"
    h = f"$\\dfrac1n=y$ とおき, $n\\to\\infty$ のとき $y\\to +0$ となることを使う."
    r = F(a, b)
    std = [(N(0), "$\\infty\\times 0$ の形なので, すぐに $0$ とはいえない."), (INFT, "$\\infty\\times 0$ の形なので, すぐに $\\infty$ とはいえない."), (N(1), "係数を確かめよう."), (N(F(b, a)), "分子と分母が逆になっていないか."), (N(r * 2), "計算を確かめよう."), (N(r + 1), "計算を確かめよう.")]
    if k in ("sin", "tan"):
        t, e, ok = rf"n\{k}\dfrac{{{an}}}{{{d}}}", f"n*{k}({a}/({b}*n))", N(r)
        sol = [rf"$\dfrac{{\{k} {co1(r) if r.denominator == 1 else tex_fr(r)}y}}{{y}}={tex_fr(r)}\cdot\dfrac{{\{k} u}}{{u}}$ $\left(u={tex_fr(r) if r != 1 else ''}y\right)$ で, $y\to +0$ のとき $\dfrac{{\{k} u}}{{u}}\to 1$."]
    elif k == "log":
        t, e, ok = rf"n\log\left(1+\dfrac{{{an}}}{{{d}}}\right)", f"n*log(1+{a}/({b}*n))", N(r)
        sol = [rf"$\displaystyle\lim_{{y\to +0}}\dfrac{{\log\left(1+{tex_fr(r) if r != 1 else ''}y\right)}}{{y}}$ にロピタルの定理を使うと ${tex_fr(r)}$."]
    elif k == "exp":
        t, e, ok = rf"n\left(e^{{\frac{{{an}}}{{{d}}}}}-1\right)", f"n*(exp({a}/({b}*n))-1)", N(r)
        sol = [rf"$\displaystyle\lim_{{y\to +0}}\dfrac{{e^{{{(tex_fr(r) if r != 1 else '').replace('dfrac', 'frac')}y}}-1}}{{y}}$ にロピタルの定理を使うと ${tex_fr(r)}$."]
    elif k == "cos":
        b, r = 1, F(a * a, 2)
        t, e, ok = rf"n^2\left(1-\cos\dfrac{{{an}}}{{n}}\right)", f"n**2*(1-cos({a}/n))", N(r)
        std = [std[0], std[1], (N(a * a), "$\\dfrac{1-\\cos u}{u^2}\\to\\dfrac12$ である."), (N(F(a, 2)), f"${a}$ は2乗になる."), (N(F(1, 2)), "係数を確かめよう.")]
        sol = [rf"$\dfrac{{1-\cos {co1(a)}y}}{{y^2}}={a * a}\cdot\dfrac{{1-\cos u}}{{u^2}}$ $(u={co1(a)}y)$ で, $u\to +0$ のとき $\dfrac{{1-\cos u}}{{u^2}}\to\dfrac12$."]
    else:
        b = 1
        t, e, ok = rf"\left(1+\dfrac{{{an}}}{{n}}\right)^n", f"(1+{a}/n)**n", E_(a)
        std = [(N(1), "$1^\\infty$ の形なので, すぐに $1$ とはいえない."), (INFT, "$1^\\infty$ の形なので, すぐに $\\infty$ とはいえない."), (E_(1), f"${a}$ はどこに影響するか考えよう."), (E_(F(1, a)) if a < 2 else (rf"e^{{\frac{{1}}{{{a}}}}}", f"exp(1/{a})"), "指数が逆数になっていないか."), (N(a + 1), "$n=1$ のときの値である."), (E_(a + 1), "指数を確かめよう.")]
        h = "対数をとって, $n\\log\\left(1+\\dfrac an\\right)$ の極限を考える."
        sol = [f"対数をとると $n\\log\\left(1+\\dfrac{{{a}}}{{n}}\\right)\\to {a}$."]
    rng.shuffle(std)
    return mk("関数の極限を利用する", "標準", f"極限値 $\\displaystyle\\lim_{{n\\to\\infty}}{t}$ を求めよ.", ok, [z for z in std if z[0][0] != ok[0]], [h, "関数の極限を求めれば, 数列の極限もわかる."], sol + [f"よって, 極限値は ${ok[0]}$."], dict(kind="seq", e=e), sgraph(e, float(eval(ok[1], dict(exp=exp))), N=100))


def g_speed(rng):
    """(p・大 + 小)/(q・大 + 小) の形。大は a^n または n!"""
    p, q = rng.choice([1, 2, 3, 4, 5, -2, -3]), rng.choice([1, 2, 3, 4])
    fac = rng.random() < 0.4
    a = rng.choice([2, 3, 4, 5])
    big = ("n!", "fact(n)") if fac else (f"{a}^n", f"{a}.0**n")
    k, c = rng.choice([1, 2, 3, 4]), rng.choice([2, 3, 5])
    sm = [(f"n^{k}" if k > 1 else "n", f"n**{k}"), (f"{c}^n", f"{c}.0**n")] if fac or c < a else [(f"n^{k}" if k > 1 else "n", f"n**{k}"), (r"\log n", "log(n)")]
    rng.shuffle(sm)
    s = rng.choice([1, -1])
    dot = lambda z: big[0] if z == 1 else "-" + big[0] if z == -1 else rf"{z}\cdot {big[0]}"      # noqa: E731
    N = lambda z: (tex_fr(z), str(F(z)))                                                    # noqa: E731
    r = F(p, q)
    bad = [(N(0), "分子と分母の, 最も速く大きくなるものを比べよう."), ((r"\infty", "1e99"), "分子と分母の, 最も速く大きくなるものを比べよう."), (N(s), "係数を確かめよう."), (N(r + 1), "分母と分子を, 最も速く大きくなるもので割ってみよう."), (N(F(q, p)), "分子と分母が逆になっていないか.")]
    t = rf"\dfrac{{{dot(p)}+{sm[0][0]}}}{{{dot(q)}{'+' if s > 0 else '-'}{sm[1][0]}}}"
    e = f"({p}*{big[1]}+{sm[0][1]})/({q}*{big[1]}+({s})*{sm[1][1]})"
    rng.shuffle(bad)
    g = None if fac else sgraph(e.replace(".0", ""), float(r), N=30)
    return mk("発散の速さ", "基本", f"極限値 $\\displaystyle\\lim_{{n\\to\\infty}}{t}$ を求めよ.", N(r), [z for z in bad if z[0][0] != N(r)[0]], ["$\\log n,\\ n^k,\\ a^n\\ (a>1),\\ n!$ の順に, 速く大きくなる.", f"分母と分子を ${big[0]}$ で割る."],
              [f"${big[0]}$ で割ると, ほかの項 $\\dfrac{{{sm[0][0]}}}{{{big[0]}}},\\ \\dfrac{{{sm[1][0]}}}{{{big[0]}}}$ は $0$ に近づく.", f"極限値は ${tex_fr(r)}$."], dict(kind="seq", e=e), g)


# ------------------------------------------------------------
# いろいろな級数
# ------------------------------------------------------------
def g_conv(rng):
    a, b, c = rng.randint(1, 5), rng.randint(1, 5), rng.choice([2, 3, 4, 5])
    bn = co1(b) + "n"
    con = [(rf"\dfrac{{1}}{{n^{c}+{a}}}", f"$\\dfrac{{1}}{{n^{c}+{a}}}<\\dfrac{{1}}{{n^{c}}}$ で, $p={c}>1$ なので収束する.", f"1/(n**{c}+{a})"),
           (rf"\dfrac{{1}}{{n\sqrt n+{a}}}", f"$\\dfrac{{1}}{{n\\sqrt n+{a}}}<\\dfrac{{1}}{{n^{{\\frac32}}}}$ で, $p=\\dfrac32>1$ なので収束する.", f"1/(n*sqrt(n)+{a})"),
           (rf"\dfrac{{1}}{{{c}^n+{bn}}}", f"$\\dfrac{{1}}{{{c}^n}}$ より小さく, 等比級数と比べて収束する.", f"1/({c}**n+{b}*n)"),
           (rf"\dfrac{{\sin {bn}}}{{n^{c}}}", f"絶対値が $\\dfrac{{1}}{{n^{c}}}$ 以下なので収束する.", f"sin({b}*n)/n**{c}"),
           (rf"\dfrac{{n}}{{n^3+{a}}}", f"$\\dfrac{{n}}{{n^3+{a}}}<\\dfrac{{1}}{{n^2}}$ なので収束する.", f"n/(n**3+{a})")]
    div = [(r"\dfrac{1}{\sqrt n}", "$p=\\dfrac12\\leqq 1$ なので発散する.", "1/sqrt(n)"), (rf"\dfrac{{1}}{{\sqrt[{c if c > 2 else 3}]{{n}}}}", "$0<p\\leqq 1$ なので発散する.", f"n**(-1/{c if c > 2 else 3})"),
           (rf"\dfrac{{n+{a}}}{{n^2}}", f"$\\dfrac{{n+{a}}}{{n^2}}>\\dfrac1n$ なので発散する.", f"(n+{a})/n**2"), (rf"\dfrac{{{bn}}}{{n+{a}}}", f"$a_n\\to {b}\\neq 0$ なので発散する.", f"{b}*n/(n+{a})"),
           (rf"\dfrac{{1}}{{n+{a}}}", f"$\\dfrac11+\\dfrac12+\\dfrac13+\\cdots$ から, はじめの ${a}$ 項をのぞいたものなので発散する.", f"1/(n+{a})")]
    pos = rng.random() < 0.5
    A, B = (con, div) if pos else (div, con)
    ok, ot = rng.choice(A), rng.sample(B, 3)
    return Problem("比べて判定する", "標準", f"次の級数のうち, {'収束' if pos else '発散'}するものを選べ.", [Choice(SUM + ok[0], True, value=(ok[2], pos))] + [Choice(SUM + z[0], why=z[1], value=(z[2], not pos)) for z in ot],
                   hints=["$\\displaystyle\\sum_{n=1}^\\infty\\dfrac{1}{n^p}$ は, $p>1$ のとき収束し, $0<p\\leqq 1$ のとき発散する.", "各項を, $\\dfrac{1}{n^p}$ や等比数列と比べる. 負の項があるときは, 絶対値をとって比べる."],
                   solution=[f"${SUM + ok[0]}$: {ok[1]}", f"ほかの3つは, どれも{'発散' if pos else '収束'}する."], meta=dict(kind="conv"), graph=sgraph(ok[2], None, sum=1, N=40))


# ------------------------------------------------------------
# べき級数
# ------------------------------------------------------------
def g_rad(rng):
    k = rng.choice([1, 1, 2, 2, 3])
    r = rng.choice([F(2), F(3), F(1, 2), F(1, 3), F(1, 4), F(5), F(2, 3), F(3, 2)] if k < 3 else [F(2), F(1, 2), F(1, 3)])
    a = (1 / r) ** k                                                                        # 公比は s a x^k
    s = rng.choice([1, -1])
    pw = lambda m: xn(k * m)                                                                # noqa: E731
    T = lambda m: lin_tex([((s * a) ** m, pw(m))])                                            # noqa: E731
    pl = lambda t: t if t.startswith("-") else "+" + t                                      # noqa: E731
    st_ = "1" + pl(T(1)) + pl(T(2)) + pl(T(3)) + r"+\cdots"
    N = lambda z: (tex_fr(z), str(F(z)))                                                    # noqa: E731
    bad = [(N(1 / r), "$|\\text{公比}|<1$ を $x$ について解こう. 逆数になっていないか."), (N(a), "これは公比の係数である."), (N(1 / a), f"$|x|^{k}$ の範囲ではなく, $|x|$ の範囲を求める."), (N(1), "公比に $x$ 以外の数がかかっている."), ((r"\infty", "1e99"), "すべての $x$ で収束するわけではない."), (N(2 * r), "計算を確かめよう.")]
    q = lin_tex([(s * a, xn(k))])
    c = [float((s * a) ** (j // k)) if j % k == 0 else 0.0 for j in range(10)]
    e = f"1/(1-({float(s * a)})*x**{k})"
    R = float(r)
    hi = 0.93 * R if s > 0 else 1.6 * R
    lo = -0.93 * R if (s > 0 and k == 2) or (s < 0 and k != 2) else -1.6 * R
    return mk("収束半径", "基本", f"べき級数 ${st_}$ の収束半径を求めよ.", N(r), bad, ["公比がいくつの等比級数か.", "等比級数は, $|\\text{公比}|<1$ のときに限り収束する."],
              [f"公比 ${q}$ の等比級数なので, $\\left|{q}\\right|<1$ のときに限り収束する.", (f"$|x|^{k}<{tex_fr(1 / a)}$ より " if k > 1 else "") + f"$|x|<{tex_fr(r)}$. 収束半径は ${tex_fr(r)}$."], dict(kind="rad", a=float(a), k=k), tgraph(e, c, 0, (lo, hi), R=R))


def g_term(rng):
    a = rng.choice([1, 2, 3, -1, -2, -3])
    dif = rng.random() < 0.5
    ax = co1(abs(a)) + "x"
    base = rf"\dfrac{{1}}{{1{'-' if a > 0 else '+'}{ax}}}"
    c = [F(a) ** k for k in range(5)]
    lim = tex_fr(F(1, abs(a)))
    S = lambda C: (asc(C) + r"+\cdots", "+".join(f"({F(z)})*x**{j}" for j, z in enumerate(C)))    # noqa: E731
    if dif:
        f, fe = rf"\dfrac{{1}}{{(1{'-' if a > 0 else '+'}{ax})^2}}", f"1/(1-({a})*x)**2"
        ok = [(k + 1) * c[k] for k in range(4)]
        raw = [(k + 1) * c[k + 1] for k in range(4)]
        bad = [(S(raw), f"もとの級数を項ごとに微分した式で, 左辺は ${rf'{chr(92)}dfrac{{{a}}}{{(1{chr(45) if a > 0 else chr(43)}{ax})^2}}'}$ である. ${a}$ で割る.")] if a != 1 else []
        bad += [(S([z * z for z in c[:4]]), "各項を2乗しても, 和の2乗にはならない."), (S([z * (k + 2) for k, z in enumerate(c[:4])]), "$x=0$ を代入して確かめよう."), (S([abs(z) for z in ok]) if a < 0 else S([(-1) ** k * z for k, z in enumerate(ok)]), "符号を確かめよう."), (S([z if k == 0 else k * z for k, z in enumerate(c[:4])]), "項ごとに微分した式を確かめよう.")]
        sol = [f"${base}$ の展開の両辺を微分すると $\\dfrac{{{a}}}{{(1{'-' if a > 0 else '+'}{ax})^2}}={asc(raw)}+\\cdots$.", (f"両辺を ${a}$ で割って " if a != 1 else "よって ") + f"${asc(ok)}+\\cdots$."]
        h = f"${base}$ を微分すると, 分母が2乗になる."
        g = [float(z) for z in [(k + 1) * F(a) ** k for k in range(9)]]
    else:
        f, fe = rf"\log(1{'-' if a > 0 else '+'}{ax})", f"log(1-({a})*x)"
        ok = [F(0)] + [-c[k + 1] / (k + 1) for k in range(3)]
        raw = [F(0)] + [c[k] / (k + 1) for k in range(3)]
        bad = [(S([-z for z in ok]), f"${base}$ の不定積分は, 符号に注意が必要である."), (S([F(0)] + [-c[k + 1] for k in range(3)]), "積分したときの $\\dfrac{1}{n+1}$ を忘れていないか."), (S([F(0)] + [-c[k + 1] / factorial(k + 1) for k in range(3)]), "分母は階乗にはならない."), (S([F(0)] + [-c[k + 1] * (k + 1) for k in range(3)]), "微分ではなく積分をする.")]
        sol = [f"$\\displaystyle\\int_0^x\\dfrac{{1}}{{1{'-' if a > 0 else '+'}{co1(abs(a))}t}}\\,dt={tex_fr(F(-1, a)) if abs(a) > 1 else '-' if a > 0 else ''}\\log(1{'-' if a > 0 else '+'}{ax})$ で, 右辺を項ごとに積分すると ${asc(raw)}+\\cdots$.", f"両辺に ${-a}$ をかけて ${asc(ok)}+\\cdots$." if a != -1 else f"よって ${asc(ok)}+\\cdots$."]
        h = f"${base}$ を $0$ から $x$ まで積分する."
        g = [0.0] + [float(-(F(a) ** k) / k) for k in range(1, 10)]
    R = 1 / abs(a)
    return mk("項ごとの微分・積分", "標準", f"$|x|<{lim}$ のとき ${base}={asc(c[:4])}+\\cdots$ である. これを利用して, ${f}$ をべき級数で表せ.", S(ok), bad, [h, "収束半径の内側では, べき級数は項ごとに微分・積分できる."], sol, dict(kind="ser", f=fe), tgraph(fe, g, 0, (-1.5 * R, 0.9 * R) if a > 0 else (-0.9 * R, 1.5 * R), R=R))


REGISTRY_SP1 = [
    ProblemType("sp_rem", "剰余項", "基本", g_rem),
    ProblemType("sp_speed", "発散の速さ", "基本", g_speed),
    ProblemType("sp_rad", "収束半径", "基本", g_rad),
    ProblemType("sp_err", "誤差の限界", "標準", g_err),
    ProblemType("sp_fn", "関数の極限を利用する", "標準", g_fn),
    ProblemType("sp_conv", "比べて判定する", "標準", g_conv),
    ProblemType("sp_term", "項ごとの微分・積分", "標準", g_term),
]


def tab_sup():
    render("sup1", REGISTRY_SP1, "演習 — 関数の展開の補章", IIIA)
