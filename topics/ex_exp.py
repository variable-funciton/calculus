"""数学IIA 1章 1節 の演習(7. 指数関数と対数関数の導関数, 8. ネピアの数 e の性質)

基本:和の微分 / 底が e でないとき / 積の微分 / e^h − 1, log(1+h) の極限　標準:商の微分 / (1+ah)^(1/bh) の極限 / 接線の傾き
meta の f は検算用の式。graph はダウンロード用 HTML の動かせるグラフ(worksheet.py)。
"""
from fractions import Fraction

from topics.courses import IIA
from topics.ex_core import INF, Problem, ProblemType, Retry, lin_tex, nz, pick, render, tex_fr
from topics.ex_derivative import linear
from topics.ex_trig import dgraph as _dgraph
from topics.ex_trig import four, xn

F = Fraction


def dgraph(f, d, x, t=1):
    return _dgraph(f, d, x, t, pi=False)


def sg(k, body):
    """符号つきの項。係数の 1 は省く"""
    return ("-" if k < 0 else "+") + ("" if abs(k) == 1 else str(abs(k))) + body


def fx(k, den="x"):
    return ("-" if k < 0 else "+") + rf"\dfrac{{{abs(k)}}}{{{den}}}"


# ------------------------------------------------------------
# 基本
# ------------------------------------------------------------
def g_sum(rng):
    a, b, c, n = nz(rng, -5, 5), nz(rng, -5, 5), nz(rng, -4, 4), rng.randint(1, 3)

    def tex(e, last, p=None):
        return "y'=" + (e + last + (p if p is not None else (sg(c * n, xn(n - 1)) if n > 1 else f"{c:+d}"))).lstrip("+")
    ok = tex(sg(a, "e^x"), fx(b))
    y = (sg(a, "e^x") + sg(b, r"\log x") + sg(c, xn(n))).lstrip("+")
    return Problem("指数・対数を含む和の微分", "基本", rf"関数 $y={y}$ $(x>0)$ を微分せよ.",
                   four(ok, [(tex(sg(a, "xe^{x-1}"), fx(b)), "$(e^x)'=e^x$. $(x^n)'=nx^{n-1}$ の公式は, 指数が変数のときには使えない."),
                             (tex(sg(a, "e^x"), sg(b, r"\log x")), r"$(\log x)'=\dfrac1x$."), (tex(sg(a, "e^x"), fx(-b)), r"$(\log x)'=\dfrac1x$ に負の符号は付かない."),
                             (tex(sg(a, "e^x"), fx(b, "x^2")), r"$(\log x)'=\dfrac1x$.")]),
                   hints=[r"$(e^x)'=e^x$, $(\log x)'=\dfrac1x$.", "項ごとに微分する."], solution=[rf"$${ok}$$"],
                   meta=dict(kind="deriv", f=f"({a})*exp(x)+({b})*log(x)+({c})*x**{n}"),
                   graph=dgraph(f"({a})*exp(x)+({b})*log(x)+({c})*x**{n}", f"({a})*exp(x)+({b})/x+({c * n})*x**{n - 1}", (0, 2.5)))


def g_base(rng):
    a, k = rng.choice([2, 3, 5, 6, 7, 10]), rng.choice([1, 1, 2, 3, 4])
    K = "" if k == 1 else str(k)
    dot = rf"{k}\cdot " if k > 1 else ""
    if rng.random() < 0.5:
        ok = rf"y'={dot}{a}^x\log {a}"
        return Problem("底が e でない指数関数の微分", "基本", rf"関数 $y={dot}{a}^x$ を微分せよ.",
                       four(ok, [(rf"y'={K}x\cdot {a}^{{x-1}}", "$(x^n)'=nx^{n-1}$ は底が変数のときの公式. 指数が変数のときには使えない."), (rf"y'={dot}{a}^x", rf"$\log {a}$ が必要. そのままになるのは底が $e$ のとき."),
                                 (rf"y'=\dfrac{{{dot}{a}^x}}{{\log {a}}}", rf"$\log {a}$ は割るのではなくかける."), (rf"y'={dot}{a}^x\log x", "対数の真数は, 変数 $x$ ではなく底の数.")]),
                       hints=["$(a^x)'=a^x\\log a$.", "$\\log$ は自然対数(底は $e$)."], solution=[rf"$(a^x)'=a^x\log a$ で $a={a}$ として, ${ok}$."],
                       meta=dict(kind="deriv", f=f"{k}*{a}**x"), graph=dgraph(f"{k}*{a}**x", f"{k}*{a}**x*log({a})", (-2, 1.5), 0))
    ok = rf"y'=\dfrac{{{k}}}{{x\log {a}}}"
    return Problem("底が e でない対数関数の微分", "基本", rf"関数 $y={K}\log_{{{a}}}x$ を微分せよ.",
                   four(ok, [(rf"y'=\dfrac{{{k}}}{{x}}", rf"$\log {a}$ が必要. $\dfrac1x$ になるのは底が $e$ のとき."), (rf"y'=\dfrac{{{K}\log {a}}}{{x}}", rf"$\log {a}$ はかけるのではなく割る. $\log_{{{a}}}x=\dfrac{{\log x}}{{\log {a}}}$."),
                             (rf"y'=\dfrac{{{k}}}{{{a}x}}", rf"底の ${a}$ がそのまま分母に来るのではない."), (rf"y'=\dfrac{{{k}}}{{{a}^x\log {a}}}", "指数関数の公式と混ざっていないか.")]),
                   hints=[rf"$\log_{{{a}}}x=\dfrac{{\log x}}{{\log {a}}}$ と直す.", rf"$\dfrac{{1}}{{\log {a}}}$ は定数."], solution=[rf"$y=\dfrac{{{k}}}{{\log {a}}}\log x$ より ${ok}$."],
                   meta=dict(kind="deriv", f=f"{k}*log(x)/log({a})"), graph=dgraph(f"{k}*log(x)/log({a})", f"{k}/(x*log({a}))", (0, 5)))


def g_prod(rng):
    n = rng.randint(1, 4)
    if rng.random() < 0.5:
        c = rng.randint(-4, 4) if n == 1 else 0
        # y = (x^n + c) e^x
        u = lin_tex([(1, xn(n))], c)
        f = f"({u})e^x" if c else u + "e^x"

        def par(t):
            return f"({t})e^x" if "+" in t or "-" in t[1:] else t + "e^x"
        du = xn(n - 1, n)
        ok = "y'=" + par(lin_tex([(1, "x")], c + 1) if n == 1 else f"{xn(n)}+{du}")
        return Problem("指数関数を含む積の微分", "基本", rf"関数 $y={f}$ を微分せよ.",
                       four(ok, [("y'=" + (du + "e^x" if n > 1 else "e^x"), "$(fg)'=f'g'$ ではない. $(fg)'=f'g+fg'$."), ("y'=" + par(lin_tex([(1, "x")], c - 1) if n == 1 else f"{xn(n)}-{du}"), "積の導関数は足し算."),
                                 ("y'=" + (par(u) if c or n > 1 else "xe^x"), "$f'g$ の項を忘れていないか."), ("y'=" + par(f"{xn(n)}+{xn(n - 1)}" if n > 1 else lin_tex([(1, "x")], c + 2)), "$f'(x)$ の計算を確かめよう.")]),
                       hints=["$\\{f(x)g(x)\\}'=f'(x)g(x)+f(x)g'(x)$.", "$(e^x)'=e^x$ なので, $e^x$ でくくれる."],
                       solution=[rf"$$y'={du if n > 1 else 1}\cdot e^x+{'(' + u + ')' if c else u}e^x={ok[3:]}$$"],
                       meta=dict(kind="deriv", f=f"(x**{n}+({c}))*exp(x)"), graph=dgraph(f"(x**{n}+({c}))*exp(x)", f"(x**{n}+({c})+{n}*x**{n - 1})*exp(x)", (-5, 1.5), 0))
    pre = "" if n == 1 else xn(n - 1)
    N = "" if n == 1 else str(n)

    def w(t):
        return "y'=" + (f"{pre}({t})" if pre else t)
    ok = w(rf"{N}\log x+1")
    return Problem("対数関数を含む積の微分", "基本", rf"関数 $y={xn(n)}\log x$ $(x>0)$ を微分せよ.",
                   four(ok, [("y'=" + (r"\dfrac1x" if n == 1 else str(n) if n == 2 else xn(n - 2, n)), "$(fg)'=f'g'$ ではない. $(fg)'=f'g+fg'$."),
                             (w(rf"{N}\log x-1"), "積の導関数は足し算."), (w(rf"{N}\log x"), "$fg'$ の項を忘れていないか."), (w(rf"{N}\log x+x"), rf"${xn(n)}\cdot\dfrac1x$ の計算を確かめよう.")]),
                   hints=["$\\{f(x)g(x)\\}'=f'(x)g(x)+f(x)g'(x)$.", r"$(\log x)'=\dfrac1x$."],
                   solution=[rf"$$y'={xn(n - 1, n) if n > 1 else 1}\cdot\log x+{xn(n)}\cdot\dfrac1x={ok[3:]}$$"],
                   meta=dict(kind="deriv", f=f"x**{n}*log(x)"), graph=dgraph(f"x**{n}*log(x)", f"{n}*x**{n - 1}*log(x)+x**{n - 1}", (0, 2.5)))


def kh(k, v="h"):
    return lin_tex([(k, v)])


def g_lim0(rng):
    a, b = nz(rng, -6, 6), rng.randint(1, 5)
    if a == b or a == 1:
        raise Retry
    v = F(a, b)
    ex = rng.random() < 0.5
    top = rf"e^{{{kh(a)}}}-1" if ex else rf"\log(1{'+' if a > 0 else ''}{kh(a)})"
    et = f"(exp(({a})*x)-1)" if ex else f"log(1+({a})*x)"
    base = r"\dfrac{e^k-1}{k}" if ex else r"\dfrac{\log(1+k)}{k}"
    cands = [(F(1), rf"${base}\to 1$ が使えるのは, $k$ の部分が同じときだけ. 係数をそろえよう."), (1 / v, "分母と分子が逆になっていないか."), (F(0), "分母も $0$ に近づくので, 分子だけを見て $0$ とはできない."),
             (-v, "符号を確かめよう."), (INF, "分子も $0$ に近づく.")]
    return Problem("e に関する極限(基本の形)", "基本", rf"極限 $\displaystyle\lim_{{h\to 0}}\dfrac{{{top}}}{{{kh(b)}}}$ を求めよ.", pick(v, cands),
                   hints=[rf"$\displaystyle\lim_{{k\to 0}}{base}=1$ の形をつくる.", rf"$k={kh(a)}$ とみて, 分母も ${kh(a)}$ にそろえる."],
                   solution=[rf"$$\lim_{{h\to 0}}\dfrac{{{top}}}{{{kh(b)}}}=\lim_{{h\to 0}}{tex_fr(v) if v > 0 else chr(92) + 'left(' + tex_fr(v) + chr(92) + 'right)'}\cdot\dfrac{{{top}}}{{{kh(a)}}}={tex_fr(v)}$$"],
                   meta=dict(kind="limit", expr=f"{et}/({b}*x)", at=0), graph=dict(kind="near", e=f"{et}/({b}*x)", a=0, side=0, w=2 if ex else 2 / abs(a)))


# ------------------------------------------------------------
# 標準
# ------------------------------------------------------------
def g_quot(rng):
    kind, n, k = rng.choice(["log", "ex", "frac"]), rng.randint(1, 4), rng.randint(1, 5)
    N = "" if n == 1 else str(n)
    if kind == "log":
        y, e = rf"\dfrac{{\log x}}{{{xn(n)}}}", f"log(x)/x**{n}"
        ok, de = rf"\dfrac{{1-{N}\log x}}{{x^{n + 1}}}", f"(1-{n}*log(x))/x**{n + 1}"
        wrong = [(rf"\dfrac{{{N}\log x-1}}{{x^{n + 1}}}", "商の分子は $f'g-fg'$. 引く順番を確かめよう."), (rf"\dfrac{{1+{N}\log x}}{{x^{n + 1}}}", "商の分子は引き算."), (rf"\dfrac{{1}}{{{xn(n, n)}}}", "商の導関数は, 導関数どうしの商ではない.")]
        mid, rg = rf"\dfrac{{\dfrac1x\cdot {xn(n)}-\log x\cdot {xn(n - 1, n)}}}{{x^{2 * n}}}", (0.2, 6)
    elif kind == "ex":
        y, e = rf"\dfrac{{e^x}}{{{xn(n)}}}", f"exp(x)/x**{n}"
        ok, de = rf"\dfrac{{(x-{n})e^x}}{{x^{n + 1}}}", f"(x-{n})*exp(x)/x**{n + 1}"
        wrong = [(rf"\dfrac{{({n}-x)e^x}}{{x^{n + 1}}}", "商の分子は $f'g-fg'$. 引く順番を確かめよう."), (rf"\dfrac{{(x+{n})e^x}}{{x^{n + 1}}}", "商の分子は引き算."),
                 (rf"\dfrac{{e^x}}{{{xn(n - 1, n)}}}" if n > 1 else "e^x", "商の導関数は, 導関数どうしの商ではない.")]
        mid, rg = rf"\dfrac{{e^x\cdot {xn(n)}-e^x\cdot {xn(n - 1, n)}}}{{x^{2 * n}}}", (0.3, 5)
    else:
        y, e = rf"\dfrac{{e^x}}{{e^x+{k}}}", f"exp(x)/(exp(x)+{k})"
        K = "" if k == 1 else str(k)
        ok, de = rf"\dfrac{{{K}e^x}}{{(e^x+{k})^2}}", f"{k}*exp(x)/(exp(x)+{k})**2"
        wrong = [(rf"-\dfrac{{{K}e^x}}{{(e^x+{k})^2}}", "商の分子は $f'g-fg'$. 引く順番を確かめよう."), ("1", "商の導関数は, 導関数どうしの商ではない."), (rf"\dfrac{{{K}e^x}}{{e^x+{k}}}", "分母を2乗するのを忘れていないか.")]
        mid, rg = rf"\dfrac{{e^x(e^x+{k})-e^x\cdot e^x}}{{(e^x+{k})^2}}", (-4, 6)
    return Problem("指数・対数を含む商の微分", "標準", rf"関数 $y={y}$ を微分せよ.", four("y'=" + ok, [("y'=" + t, w) for t, w in wrong]),
                   hints=[r"$\left\{\dfrac{f(x)}{g(x)}\right\}'=\dfrac{f'(x)g(x)-f(x)g'(x)}{\{g(x)\}^2}$.", "分子を整理して, 約分できるか確かめる."],
                   solution=[rf"$$y'={mid}={ok}$$"], meta=dict(kind="deriv", f=e), graph=dgraph(e, de, rg))


def etex(v):
    if isinstance(v, str):
        return v
    v = F(v)
    if v == 0:
        return "1"
    if v == 1:
        return "e"
    return rf"e^{{{'-' if v < 0 else ''}{abs(v) if v.denominator == 1 else rf'\frac{{{abs(v.numerator)}}}{{{v.denominator}}}'}}}"


def g_limit_e(rng):
    a, b = nz(rng, -5, 5), rng.randint(1, 4)
    if (a, b) == (1, 1) or abs(a * b) > 8:
        raise Retry
    if rng.random() < 0.5:
        v = F(a, b)
        st = rf"\displaystyle\lim_{{h\to 0}}\left(1{'+' if a > 0 else ''}{kh(a)}\right)^{{\frac{{1}}{{{kh(b)}}}}}"
        sol = rf"$$\left(1{'+' if a > 0 else ''}{kh(a)}\right)^{{\frac{{1}}{{{kh(b)}}}}}=\left\{{\left(1{'+' if a > 0 else ''}{kh(a)}\right)^{{\frac{{1}}{{{kh(a)}}}}}\right\}}^{{{tex_fr(v).replace('dfrac', 'frac')}}}\ \to\ {etex(v)}$$"
        hint = [r"$\displaystyle\lim_{k\to 0}(1+k)^{\frac1k}=e$ の形をつくる.", rf"$k={kh(a)}$ とみて, 指数を $\dfrac1k$ の何倍かで表す."]
        expr, at = f"(1+({a})*x)**(1/({b}*x))", 0
        gr = dict(kind="near", e=expr, a=0, side=0, w=0.9 / abs(a))
    else:
        v = F(a * b)
        st = rf"\displaystyle\lim_{{x\to\infty}}\left(1{'+' if a > 0 else '-'}\dfrac{{{abs(a)}}}{{x}}\right)^{{{kh(b, 'x')}}}"
        t = lin_tex([(F(1, a), "x")]) if abs(a) == 1 else rf"{'-' if a < 0 else ''}\dfrac{{x}}{{{abs(a)}}}"
        sol = rf"$t={t}$ とおくと, $x\to\infty$ のとき $t\to{'' if a > 0 else '-'}\infty$ で $$\left(1+\dfrac1t\right)^{{{kh(a * b, 't')}}}=\left\{{\left(1+\dfrac1t\right)^t\right\}}^{{{a * b}}}\ \to\ {etex(v)}$$"
        hint = [r"$\displaystyle\lim_{t\to\pm\infty}\left(1+\dfrac1t\right)^t=e$ の形をつくる.", rf"$\dfrac{{{a}}}{{x}}=\dfrac1t$ とおく."]
        expr, at = f"(1+({a})/x)**({b}*x)", "oo"
        gr = dict(kind="far", e=expr, sign=1)
    cands = [(F(0), "$1$ に近づく数でも, 限りなく多くかけると $1$ になるとは限らない."), (1 / v, "指数の係数を, かけるのか割るのか確かめよう."), (F(1), "そのまま $e$ になるのは, 係数がそろっているときだけ."), (-v, "指数の符号を確かめよう."),
             (F(a), "もう1つの係数も考えに入れよう."), (F(b), "もう1つの係数も考えに入れよう."), (INF, "底が $1$ に近づくので, 一定の値に近づく.")]
    return Problem("e を表す極限", "標準", rf"極限 ${st}$ を求めよ.", pick(v, cands, etex), hints=hint, solution=[sol],
                   meta=dict(kind="limit", expr=expr, at=at, e=True), graph=gr)


def g_slope(rng):
    a, b = nz(rng, -6, 6), rng.randint(-4, 4)
    m = nz(rng, -6, 6)
    if m == b or F(a, m - b) <= 0 or F(a, m - b) == 1 and rng.random() < 0.6:
        raise Retry
    v = F(a, m - b)
    f = lin_tex([(a, r"\log x"), (b, "x")])
    d = (fx(a) + (f"{b:+d}" if b else "")).lstrip("+")
    cands = [(1 / v, rf"$\dfrac{{{a}}}{{x}}={m - b}$ を $x$ について解くとき, 逆数にしていないか."), (F(a, m) if m * a > 0 and b else v + 1, "$x$ の項の導関数を忘れていないか." if b and m * a > 0 else "計算を確かめよう."),
             (F(a, m + b) if m + b and a * (m + b) > 0 and b else v * 2, "移項するときの符号を確かめよう." if b and m + b and a * (m + b) > 0 else "計算を確かめよう."), (F(abs(m - b)), rf"$\dfrac{{{a}}}{{x}}={m - b}$ を解く."), (v + 2, "計算を確かめよう.")]
    return Problem("接線の傾きから点を求める", "標準", rf"曲線 $y={f}$ 上の点で, 接線の傾きが ${m}$ になる点の $x$ 座標を求めよ.", pick(v, cands, lambda z: "x=" + tex_fr(z)),
                   hints=[r"接線の傾きは $y'$. $(\log x)'=\dfrac1x$.", rf"$y'={m}$ を解く. $x>0$ に注意."],
                   solution=[rf"$y'={d}$. $y'={m}$ とおくと $\dfrac{{{a}}}{{x}}={m - b}$. よって $x={tex_fr(v)}$ ($x>0$ を満たす)."],
                   meta=dict(kind="slope", f=f"({a})*log(x)+({b})*x", m=m), graph=dgraph(f"({a})*log(x)+({b})*x", f"({a})/x+({b})", (0, max(4, float(v) + 2)), 1))


def g_linear(rng):
    return linear(rng, ["exp", "log"])


REGISTRY = [
    ProblemType("xl_sum", "指数・対数を含む和の微分", "基本", g_sum),
    ProblemType("xl_base", "底が e でない関数の微分", "基本", g_base),
    ProblemType("xl_prod", "指数・対数を含む積の微分", "基本", g_prod),
    ProblemType("xl_lim0", "e に関する極限(基本の形)", "基本", g_lim0),
    ProblemType("xl_lin", "f(ax+b) の微分", "基本", g_linear),
    ProblemType("xl_quot", "指数・対数を含む商の微分", "標準", g_quot),
    ProblemType("xl_lime", "e を表す極限", "標準", g_limit_e),
    ProblemType("xl_slope", "接線の傾きから点を求める", "標準", g_slope),
]


def tab():
    render("exp", REGISTRY, "指数関数・対数関数と e", IIA)
