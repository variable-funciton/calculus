"""数学IIA 2章 2節 の演習(1. 高次導関数, 2. 曲線の凹凸, 3. いろいろな関数のグラフ)

REGISTRY_HI 基本:第2次導関数 / 第3次までの微分係数　標準:積の第2次導関数 / ライプニッツの公式 / 第n次導関数 / 関係式を満たす定数
REGISTRY_CC 基本:凹凸の区間 / 3次関数の変曲点　標準:いろいろな関数の変曲点 / 係数の決定　補足:第2次導関数による極値の判定
REGISTRY_GR 基本:分数関数の漸近線 / 増減と凹凸　標準:極値と変曲点の個数 / 条件に合う関数　補足:斜めの漸近線
meta は検算用。graph はダウンロード用 HTML の動かせるグラフ(worksheet.py)。
"""
from fractions import Fraction
from math import factorial, gcd

from topics.courses import IIA
from topics.ex_appl1 import cubic, prod_tex, pt
from topics.ex_core import Choice, Problem, ProblemType, Retry, fac, lin_tex, nz, pick, poly_tex, render, tex_fr
from topics.ex_derivative import ex, pd, pv
from topics.ex_trig import four, kx

F = Fraction


def co(k):
    """係数(1 は書かない)"""
    return "" if k == 1 else "-" if k == -1 else str(k)


def eqn(c, p, q=0):
    """(係数)p + (係数)q + c = 0 の形の条件式"""
    return lin_tex([(p, "p"), (q, "q")], c) + "=0"


def d2graph(d1, d2, x, t):
    return dict(kind="deriv", e=d1, d=d2, x=list(x), t=t, note="青い曲線は f ′(x), 橙の破線は f ″(x) のグラフ. 接点を動かして, 傾きを比べよう.")


def cgraph(e, x, t):
    return dict(kind="concave", e=e, x=list(x), t=t)


# ------------------------------------------------------------
# 1. 高次導関数:基本
# ------------------------------------------------------------
def g_d2(rng):
    k = rng.randint(2, 5)
    K = k * k
    kind = rng.choice(["poly", "exp", "sin", "cos", "log", "inv", "pow"])
    rg, t = (-2, 2), 0.5
    if kind == "poly":
        c = [rng.randint(-5, 5), nz(rng, -5, 5), nz(rng, -4, 4), nz(rng, -3, 3), rng.choice([0, 1, 1, 2])]
        d, dd = pd(c), pd(pd(c))
        f, d1, ok, e1, e2 = poly_tex(c, "x"), poly_tex(d, "x"), poly_tex(dd, "x"), ex(d), ex(dd)
        bad = [(d1, "それは $y'$. もう一度微分する."), (poly_tex(pd(dd), "x"), "それは $y'''$. 微分は2回でよい."), (poly_tex([dd[0] + d[0], *dd[1:]], "x"), "$y'$ の定数項は, 微分すると $0$ になる."), (poly_tex([-dd[0], *dd[1:]], "x"), "符号を確かめよう.")]
        e = ex(c)
    elif kind == "exp":
        s = rng.choice([1, -1])
        a = f"{'-' if s < 0 else ''}{k}x"
        f, d1, ok = f"e^{{{a}}}", f"{s * k}e^{{{a}}}", f"{K}e^{{{a}}}"
        bad = [(f"{s * k}e^{{{a}}}", "それは $y'$. もう一度微分する."), (f"{2 * k if k != 2 else 2 * k + 2}e^{{{a}}}", rf"1回微分するごとに ${s * k}$ がかかる. 足すのではない."), (f"-{K}e^{{{a}}}", "符号を確かめよう. 同じ数を2回かけると正になる.")]
        e, e1, e2, rg, t = f"exp({s * k}*x)", f"{s * k}*exp({s * k}*x)", f"{K}*exp({s * k}*x)", (-2 / k, 2 / k), 0
    elif kind in ("sin", "cos"):
        o = "cos" if kind == "sin" else "sin"
        s1 = "" if kind == "sin" else "-"
        f, d1, ok = rf"\{kind} {k}x", rf"{s1}{k}\{o} {k}x", rf"-{K}\{kind} {k}x"
        bad = [(rf"{K}\{kind} {k}x", rf"$(\sin x)'=\cos x$, $(\cos x)'=-\sin x$ の符号を確かめよう."), (rf"-{k}\{kind} {k}x", rf"1回微分するごとに ${k}$ がかかる."), (rf"-{K}\{o} {k}x", "2回微分すると, もとの種類の三角関数にもどる.")]
        e, e1, e2 = f"{kind}({k}*x)", f"{s1}{k}*{o}({k}*x)", f"-{K}*{kind}({k}*x)"
    elif kind == "log":
        f, d1, ok = rf"{k}\log x", rf"\dfrac{{{k}}}{{x}}", rf"-\dfrac{{{k}}}{{x^2}}"
        bad = [(rf"\dfrac{{{k}}}{{x^2}}", r"$\left(x^{-1}\right)'=-x^{-2}$. 符号を確かめよう."), (rf"\dfrac{{{k}}}{{x}}", "それは $y'$. もう一度微分する."), (rf"-\dfrac{{{2 * k}}}{{x^3}}", "指数を確かめよう.")]
        e, e1, e2, rg, t = f"{k}*log(x)", f"{k}/x", f"-{k}/x**2", (0.3, 5), 1
    elif kind == "inv":
        f, d1, ok = rf"\dfrac{{{k}}}{{x}}", rf"-\dfrac{{{k}}}{{x^2}}", rf"\dfrac{{{2 * k}}}{{x^3}}"
        bad = [(rf"-\dfrac{{{2 * k}}}{{x^3}}", "2回微分すると, 負の符号が2回かかる."), (rf"\dfrac{{{k}}}{{x^3}}", r"$\left(x^{-2}\right)'=-2x^{-3}$. 係数を確かめよう."), (rf"-\dfrac{{{k}}}{{x^2}}", "それは $y'$. もう一度微分する.")]
        e, e1, e2, rg, t = f"{k}/x", f"-{k}/x**2", f"{2 * k}/x**3", (0.5, 5), 1
    else:
        n, a, b = rng.randint(4, 6), rng.randint(2, 3), nz(rng, -3, 3)
        if gcd(a, b) > 1:
            raise Retry
        u = f"({lin_tex([(a, 'x')], b)})"
        f, d1, ok = f"{u}^{n}", f"{n * a}{u}^{n - 1}", f"{n * (n - 1) * a * a}{u}^{n - 2}"
        bad = [(f"{n * (n - 1)}{u}^{n - 2}", rf"合成関数の微分で, 中の関数の導関数 ${a}$ が1回ごとにかかる."), (f"{n * (n - 1) * a}{u}^{n - 2}", rf"${a}$ は, 1回微分するごとにかかる."), (f"{n * a}{u}^{n - 1}", "それは $y'$. もう一度微分する.")]
        v = f"({a}*x+({b}))"
        e, e1, e2, rg, t = f"{v}**{n}", f"{n * a}*{v}**{n - 1}", f"{n * (n - 1) * a * a}*{v}**{n - 2}", (-b / a - 1, -b / a + 1), -b / a + 0.5
    return Problem("第2次導関数", "基本", rf"関数 $y={f}$ の第2次導関数を求めよ.", four(ok, bad), hints=["$y'$ を求めて, もう一度微分する.", rf"$y'={d1}$."],
                   solution=[rf"$y'={d1}$, $y''={ok}$."], meta=dict(kind="dn", f=e, n=2), graph=d2graph(e1, e2, rg, t))


def g_val(rng):
    n = rng.choice([2, 3, 3])
    kind = rng.choice(["poly", "exp", "sin", "log"])
    k = rng.randint(2, 4)
    if kind == "poly":
        c = [rng.randint(-5, 5), rng.randint(-4, 4), nz(rng, -4, 4), nz(rng, -3, 3), rng.choice([1, 1, 2, -1])]
        a = nz(rng, -2, 2)
        D = [c]
        for _ in range(4):
            D.append(pd(D[-1]))
        v = [pv(p, a) for p in D]
        f, tx, es, rg = poly_tex(c, "x"), [poly_tex(p, "x") for p in D], [ex(p) for p in D], (a - 2, a + 2)
    elif kind == "exp":
        a, v = 0, [F(k) ** i for i in range(5)]
        f, tx, es, rg = f"e^{{{k}x}}", [f"{co(k ** i)}e^{{{k}x}}" for i in range(5)], [f"{k ** i}*exp({k}*x)" for i in range(5)], (-1, 1)
    elif kind == "sin":
        a, v = 0, [F(0), F(k), F(0), F(-k ** 3), F(0)]
        n = 3
        f, tx = rf"\sin {k}x", [rf"\sin {k}x", rf"{k}\cos {k}x", rf"-{k * k}\sin {k}x", rf"-{k ** 3}\cos {k}x", rf"{k ** 4}\sin {k}x"]
        es, rg = [f"sin({k}*x)", f"{k}*cos({k}*x)", f"-{k * k}*sin({k}*x)", f"-{k ** 3}*cos({k}*x)"], (-2, 2)
    else:
        a, v = 1, [F(0), F(k), F(-k), F(2 * k), F(-6 * k)]
        f, tx = rf"{k}\log x", [rf"{k}\log x", rf"\dfrac{{{k}}}{{x}}", rf"-\dfrac{{{k}}}{{x^2}}", rf"\dfrac{{{2 * k}}}{{x^3}}", ""]
        es, rg = [f"{k}*log(x)", f"{k}/x", f"-{k}/x**2", f"{2 * k}/x**3"], (0.4, 4)
    dn = "f" + "'" * n
    cands = [(v[n - 1], rf"それは $f{chr(39) * (n - 1)}({a})$ の値. 微分の回数を確かめよう."), (-v[n], "符号を確かめよう."), (v[n + 1], "微分の回数が多すぎないか."), (v[1], "それは $f'(" + str(a) + ")$ の値."), (v[n] * 2, "係数を確かめよう."), (v[n] + 1, "計算を確かめよう.")]
    return Problem("高次の微分係数", "基本", rf"関数 $f(x)={f}$ について, ${dn}({a})$ の値を求めよ.", pick(v[n], cands), hints=[rf"$f(x)$ を ${n}$ 回微分してから, $x={a}$ を代入する.", rf"$f'(x)={tx[1]}$."],
                   solution=[", ".join(rf"$f{chr(39) * i}(x)={tx[i]}$" for i in range(1, n + 1)) + ".", rf"よって ${dn}({a})={tex_fr(v[n])}$."], meta=dict(kind="val", f=es[0], n=n, a=a),
                   graph=dict(kind="trace", choose=True, fs=[[es[i], "f" + "'" * i + "(x)"] for i in range(n + 1)], x=list(rg), t=a))


# ------------------------------------------------------------
# 1. 高次導関数:標準
# ------------------------------------------------------------
def g_prod2(rng):
    a = rng.choice([1, 2, 3, -1, -2, -3])
    kind = rng.choice(["xe", "x2e", "xsin", "xcos", "x2log", "x3log", "esin", "ecos"])
    b = abs(a)
    E1 = f"e^{{{kx(a) if a != -1 else '-x'}}}"
    ea = f"exp({a}*x)"
    rg, t = (-1.5 / b, 1.5 / b), 0
    if kind == "xe":
        f, d1, ok = f"x{E1}", f"({lin_tex([(a, 'x')], 1)}){E1}", f"({lin_tex([(a * a, 'x')], 2 * a)}){E1}"
        bad = [(f"({lin_tex([(a * a, 'x')], a)}){E1}", "$(fg)''=f''g+2f'g'+fg''$. 真ん中の項は2つ分ある."), (f"{co(a * a)}x{E1}", "$x$ と指数関数を別々に2回微分していないか. 積の微分公式を使う."), (f"({lin_tex([(a, 'x')], 2)}){E1}", "指数関数を微分するごとにかかる係数を確かめよう."), (f"({lin_tex([(a, 'x')], 1)}){E1}", "それは $y'$. もう一度微分する.")]
        e, e1, e2 = f"x*{ea}", f"({a}*x+1)*{ea}", f"({a * a}*x+({2 * a}))*{ea}"
    elif kind == "x2e":
        s = 1 if a > 0 else -1
        E1, ea = ("e^x", "exp(x)") if s > 0 else ("e^{-x}", "exp(-x)")
        q = lambda m, c: poly_tex([c, m, 1], "x")                                            # noqa: E731
        f, d1, ok = f"x^2{E1}", f"({poly_tex([0, 2, s], 'x')}){E1}", f"({q(4 * s, 2)}){E1}"
        bad = [(f"({q(2 * s, 2)}){E1}", "$(fg)''=f''g+2f'g'+fg''$. 真ん中の項は2つ分ある."), (f"2{E1}", "$x^2$ と指数関数を別々に2回微分していないか. 積の微分公式を使う."), (f"({q(-4 * s, 2)}){E1}", "指数関数の微分で, 符号を確かめよう.")]
        e, e1, e2 = f"x**2*{ea}", f"(2*x+({s})*x**2)*{ea}", f"(x**2+({4 * s})*x+2)*{ea}"
    elif kind in ("xsin", "xcos"):
        sn = kind == "xsin"
        g, o = ("sin", "cos") if sn else ("cos", "sin")
        B, BB = co(b), co(b * b)
        f, d1 = rf"x\{g} {kx(b)}", rf"\{g} {kx(b)}{'+' if sn else '-'}{B}x\{o} {kx(b)}"
        p = rf"{2 * b}\{o} {kx(b)}"
        ok = rf"{'' if sn else '-'}{p}-{BB}x\{g} {kx(b)}"
        bad = [(rf"{'-' if sn else ''}{p}-{BB}x\{g} {kx(b)}", "$\\sin$, $\\cos$ を微分するときの符号を確かめよう."), (rf"{'' if sn else '-'}{B}\{o} {kx(b)}-{BB}x\{g} {kx(b)}", "$(fg)''=f''g+2f'g'+fg''$. 真ん中の項は2つ分ある."), (rf"-{BB}x\{g} {kx(b)}", "$x$ と三角関数を別々に微分していないか. 積の微分公式を使う.")]
        s = 1 if sn else -1
        e, e1, e2 = f"x*{g}({b}*x)", f"{g}({b}*x)+({s * b})*x*{o}({b}*x)", f"({2 * b * s})*{o}({b}*x)-{b * b}*x*{g}({b}*x)"
        rg, t = (-3, 3), 1
    elif kind == "x2log":
        f, d1, ok = r"x^2\log x", r"2x\log x+x", r"2\log x+3"
        bad = [(r"2\log x+1", r"$(2x\log x)'=2\log x+2$ である."), (r"2\log x+2", "$y'$ の2番目の項 $x$ の微分を忘れていないか."), (r"-\dfrac{2}{x^2}", r"$x^2$ と $\log x$ を別々に微分していないか. 積の微分公式を使う.")]
        e, e1, e2, rg, t = "x**2*log(x)", "2*x*log(x)+x", "2*log(x)+3", (0.1, 3), 1
    elif kind == "x3log":
        f, d1, ok = r"x^3\log x", r"3x^2\log x+x^2", r"6x\log x+5x"
        bad = [(r"6x\log x+3x", "$y'$ の2番目の項 $x^2$ の微分を忘れていないか."), (r"6x\log x+2x", r"$(3x^2\log x)'=6x\log x+3x$ である."), (r"-\dfrac{6}{x}", r"$x^3$ と $\log x$ を別々に微分していないか. 積の微分公式を使う.")]
        e, e1, e2, rg, t = "x**3*log(x)", "3*x**2*log(x)+x**2", "6*x*log(x)+5*x", (0.1, 2), 1
    else:
        s = 1 if a > 0 else -1                                # e^{±x} sin x, e^{±x} cos x
        X, xe = ("e^x", "exp(x)") if s > 0 else ("e^{-x}", "exp(-x)")
        sg = "" if s > 0 else "-"
        if kind == "esin":
            f, ok, d1 = rf"{X}\sin x", rf"{sg}2{X}\cos x", rf"{X}({'' if s > 0 else '-'}\sin x+\cos x)"
            bad = [(rf"{'-' if s > 0 else ''}2{X}\cos x", "符号を確かめよう."), (rf"-{X}\sin x", "積の微分公式を2回使う. 別々に2回微分するのではない."), (rf"2{X}\sin x", r"$\sin x$ の項が打ち消しあうことを確かめよう.")]
            e, e1, e2 = f"{xe}*sin(x)", f"{xe}*(({s})*sin(x)+cos(x))", f"({2 * s})*{xe}*cos(x)"
        else:
            f, ok, d1 = rf"{X}\cos x", rf"{'-' if s > 0 else ''}2{X}\sin x", rf"{X}({'' if s > 0 else '-'}\cos x-\sin x)"
            bad = [(rf"{sg}2{X}\sin x", "符号を確かめよう."), (rf"-{X}\cos x", "積の微分公式を2回使う. 別々に2回微分するのではない."), (rf"2{X}\cos x", r"$\cos x$ の項が打ち消しあうことを確かめよう.")]
            e, e1, e2 = f"{xe}*cos(x)", f"{xe}*(({s})*cos(x)-sin(x))", f"({-2 * s})*{xe}*sin(x)"
        rg, t = (-3, 2) if s > 0 else (-2, 3), 0
    return Problem("積の第2次導関数", "標準", rf"関数 $y={f}$ の第2次導関数を求めよ.", four(ok, bad), hints=["積の微分公式で $y'$ を求め, もう一度微分する.", rf"$y'={d1}$."],
                   solution=[rf"$y'={d1}$.", rf"もう一度微分して整理すると $y''={ok}$."], meta=dict(kind="dn", f=e, n=2), graph=d2graph(e1, e2, rg, t))


def g_leib(rng):
    f, n, ok, e, d, hint, bad, rg = rng.choice([
        ("x^2e^x", 3, "(x^2+6x+6)e^x", "x**2*exp(x)", ["(x**2+2*x)*exp(x)", "(x**2+4*x+2)*exp(x)", "(x**2+6*x+6)*exp(x)"], "$x^2$ は3回微分すると $0$ になる.",
         [("(x^2+6x+2)e^x", "3番目の項の係数は ${}_3\\mathrm{C}_2\\cdot 2=6$."), ("(x^2+2x+2)e^x", "二項係数 $1,\\ 3,\\ 3,\\ 1$ をかけ忘れていないか."), ("(x^2+4x+2)e^x", "それは $y''$. もう一度微分する.")], (-4, 1)),
        ("x^2e^{-x}", 3, "-(x^2-6x+6)e^{-x}", "x**2*exp(-x)", ["(2*x-x**2)*exp(-x)", "(x**2-4*x+2)*exp(-x)", "(6*x-6-x**2)*exp(-x)"], "$x^2$ は3回微分すると $0$ になる.",
         [("(x^2-6x+6)e^{-x}", "$e^{-x}$ は1回微分するごとに符号が変わる."), ("-(x^2-2x+2)e^{-x}", "二項係数 $1,\\ 3,\\ 3,\\ 1$ をかけ忘れていないか."), ("-(x^2+6x+6)e^{-x}", "項ごとの符号を確かめよう.")], (-1, 5)),
        (r"x^2\cos x", 3, r"x^2\sin x-6x\cos x-6\sin x", "x**2*cos(x)", ["2*x*cos(x)-x**2*sin(x)", "2*cos(x)-4*x*sin(x)-x**2*cos(x)", "x**2*sin(x)-6*x*cos(x)-6*sin(x)"], "$x^2$ は3回微分すると $0$ になる.",
         [(r"x^2\sin x-2x\cos x-2\sin x", "二項係数 $1,\\ 3,\\ 3,\\ 1$ をかけ忘れていないか."), (r"x^2\sin x+6x\cos x-6\sin x", "$(\\cos x)''=-\\cos x$. 符号を確かめよう."), (r"x^2\sin x", "$x^2$ の微分も考える.")], (-4, 4)),
        (r"x\sin x", 4, r"x\sin x-4\cos x", "x*sin(x)", ["sin(x)+x*cos(x)", "2*cos(x)-x*sin(x)", "-3*sin(x)-x*cos(x)", "x*sin(x)-4*cos(x)"], "$x$ は2回微分すると $0$ になる.",
         [(r"x\sin x+4\cos x", "$(\\sin x)'''=-\\cos x$. 符号を確かめよう."), (r"x\sin x-\cos x", "二項係数 ${}_4\\mathrm{C}_1=4$ をかけ忘れていないか."), (r"x\sin x", "$x$ の微分も考える.")], (-5, 5)),
        (r"x\cos x", 4, r"x\cos x+4\sin x", "x*cos(x)", ["cos(x)-x*sin(x)", "-2*sin(x)-x*cos(x)", "x*sin(x)-3*cos(x)", "x*cos(x)+4*sin(x)"], "$x$ は2回微分すると $0$ になる.",
         [(r"x\cos x-4\sin x", "$(\\cos x)'''=\\sin x$. 符号を確かめよう."), (r"x\cos x+\sin x", "二項係数 ${}_4\\mathrm{C}_1=4$ をかけ忘れていないか."), (r"x\cos x", "$x$ の微分も考える.")], (-5, 5)),
        ("xe^{2x}", 4, "(16x+32)e^{2x}", "x*exp(2*x)", ["(2*x+1)*exp(2*x)", "(4*x+4)*exp(2*x)", "(8*x+12)*exp(2*x)", "(16*x+32)*exp(2*x)"], "$x$ は2回微分すると $0$ になる.",
         [("(16x+8)e^{2x}", "二項係数 ${}_4\\mathrm{C}_1=4$ をかけ忘れていないか."), ("(16x+4)e^{2x}", "$(e^{2x})'''=8e^{2x}$ である."), ("(8x+12)e^{2x}", "それは $y'''$. もう一度微分する.")], (-2, 0.3)),
    ])
    terms = r"y'''=f'''g+3f''g'+3f'g''+fg'''" if n == 3 else r"y^{(4)}=f^{(4)}g+4f'''g'+6f''g''+4f'g'''+fg^{(4)}"
    return Problem("ライプニッツの公式", "標準", rf"関数 $y={f}$ の第 ${n}$ 次導関数を求めよ.", four(ok, bad), hints=[rf"ライプニッツの公式 ${terms}$.", hint + " これを $g$ とみる."],
                   solution=[rf"{hint} これを $g$ とみて ${terms}$ を使うと, 残るのは{3 if n == 3 and 'x^2' in f else 2}つの項だけである.", rf"整理すると $y^{{({n})}}={ok}$."], meta=dict(kind="dn", f=e, n=n),
                   graph=dict(kind="trace", choose=True, fs=[[z, "f" + "'" * i + "(x)"] for i, z in enumerate([e] + d[:3])], x=list(rg), t=0))


def _nv(ok, bad):
    """第 n 次導関数の4択。(TeX, 検算用の式)と [(TeX, 指摘, 検算用の式), ...]"""
    return [Choice(ok[0], True, value=ok[1])] + [Choice(t, why=w, value=v) for t, w, v in bad]


def g_nth(rng):
    a = rng.randint(2, 5)
    kind = rng.choice(["exp", "inv", "log", "xe", "sin", "cos"])
    rg, t = (-1, 1), 0
    if kind == "exp":
        f, e = f"e^{{{a}x}}", lambda n: f"{a ** n}*exp({a}*x)"
        ch = _nv((f"{a}^n e^{{{a}x}}", f"{a}**n*exp({a}*x)"), [(f"{a}n e^{{{a}x}}", rf"1回微分するごとに ${a}$ がかかるので, 累乗になる.", f"{a}*n*exp({a}*x)"), (f"{a}e^{{{a}x}}", "それは $n=1$ の場合だけ正しい.", f"{a}*exp({a}*x)"),
                                                                 (f"n^{a} e^{{{a}x}}", "底と指数が逆になっていないか.", f"n**{a}*exp({a}*x)")])
        seq, rg = rf"y'={a}e^{{{a}x}},\ y''={a * a}e^{{{a}x}},\ y'''={a ** 3}e^{{{a}x}}", (-1, 1)
    elif kind == "inv":
        f, e = rf"\dfrac{{1}}{{x+{a}}}", lambda n: f"{(-1) ** n * factorial(n)}/(x+{a})**{n + 1}"
        u = f"x+{a}"
        ch = _nv((rf"\dfrac{{(-1)^n\,n!}}{{({u})^{{n+1}}}}", f"(-1)**n*fac(n)/({u})**(n+1)"), [(rf"\dfrac{{n!}}{{({u})^{{n+1}}}}", "1回微分するごとに符号が変わる.", f"fac(n)/({u})**(n+1)"),
                 (rf"\dfrac{{(-1)^n\,n!}}{{({u})^n}}", "$n=1$ のときを確かめよう. 分母は2乗になる.", f"(-1)**n*fac(n)/({u})**n"), (rf"\dfrac{{(-1)^n}}{{({u})^{{n+1}}}}", "微分するごとに, 指数が係数としてかかる.", f"(-1)**n/({u})**(n+1)")])
        seq = rf"y'=-({u})^{{-2}},\ y''=2({u})^{{-3}},\ y'''=-3\cdot 2({u})^{{-4}}"
    elif kind == "log":
        f, e = rf"\log(x+{a})", lambda n: f"log(x+{a})" if n == 0 else f"{(-1) ** (n - 1) * factorial(n - 1)}/(x+{a})**{n}"
        u = f"x+{a}"
        ch = _nv((rf"\dfrac{{(-1)^{{n-1}}(n-1)!}}{{({u})^n}}", f"(-1)**(n-1)*fac(n-1)/({u})**n"), [(rf"\dfrac{{(-1)^n\,n!}}{{({u})^{{n+1}}}}", rf"それは $\dfrac{{1}}{{{u}}}$ の第 $n$ 次導関数. $y'$ がすでに $\dfrac{{1}}{{{u}}}$ である.", f"(-1)**n*fac(n)/({u})**(n+1)"),
                 (rf"\dfrac{{(-1)^n(n-1)!}}{{({u})^n}}", "$n=1$ のときの符号を確かめよう.", f"(-1)**n*fac(n-1)/({u})**n"), (rf"\dfrac{{(-1)^{{n-1}}\,n!}}{{({u})^n}}", "$n=2,\\ 3$ のときの係数を確かめよう.", f"(-1)**(n-1)*fac(n)/({u})**n")])
        seq = rf"y'=({u})^{{-1}},\ y''=-({u})^{{-2}},\ y'''=2({u})^{{-3}}"
    elif kind == "xe":
        f, e = f"(x+{a})e^x", lambda n: f"(x+{a + n})*exp(x)"
        ch = _nv((f"(x+n+{a})e^x", f"(x+n+{a})*exp(x)"), [(f"(x+{a})e^x", "積の微分公式を使う.", f"(x+{a})*exp(x)"), (f"(nx+{a})e^x", "$n=2$ のときを確かめよう.", f"(n*x+{a})*exp(x)"), (f"(x+{a}n)e^x", "1回微分するごとに, 定数は $1$ だけ増える.", f"(x+{a}*n)*exp(x)")])
        seq, rg, t = rf"y'=(x+{a + 1})e^x,\ y''=(x+{a + 2})e^x,\ y'''=(x+{a + 3})e^x", (-a - 6, 0.5), -1
    else:
        o = "cos" if kind == "sin" else "sin"
        A = f"{a}x"
        f, e = rf"\{kind} {A}", lambda n: f"{a ** n}*{kind}({a}*x+{n}*PI/2)"
        half = r"\dfrac{n\pi}{2}"
        ch = _nv((rf"{a}^n\{kind}\left({A}+{half}\right)", f"{a}**n*{kind}({a}*x+n*PI/2)"), [(rf"\{kind}\left({A}+{half}\right)", rf"合成関数の微分で, 1回ごとに ${a}$ がかかる.", f"{kind}({a}*x+n*PI/2)"),
                 (rf"{a}^n\{kind}\left({A}+n\pi\right)", r"1回微分するごとに, 角に加わるのは $\dfrac{\pi}{2}$.", f"{a}**n*{kind}({a}*x+n*PI)"), (rf"{a}^n\{o}\left({A}+{half}\right)", "$n=1$ のときを確かめよう.", f"{a}**n*{o}({a}*x+n*PI/2)")])
        seq, rg = rf"y'={a}\{kind}\left({A}+\dfrac{{\pi}}{{2}}\right),\ y''={a * a}\{kind}\left({A}+\dfrac{{2\pi}}{{2}}\right)", (-3, 3)
    return Problem("第n次導関数", "標準", rf"$n$ を正の整数とする. 関数 $y={f}$ の第 $n$ 次導関数を求めよ.", ch, hints=["$y'$, $y''$, $y'''$ を求めて, 規則をさがす.", "候補の式に $n=1,\\ 2$ を代入して確かめる."],
                   solution=[rf"${seq}$.", rf"この規則から $y^{{(n)}}={ch[0].tex}$."], meta=dict(kind="nth", f=e(0)),
                   graph=dict(kind="trace", choose=True, fs=[[e(n), "f" + "'" * n + "(x)"] for n in range(4)], x=list(rg), t=t))


def g_ode(rng):
    kind = rng.choice(["xe", "osc", "two"])
    a = nz(rng, -3, 3)

    def et(k):
        return f"e^{{{kx(k) if k != -1 else '-x'}}}"
    if kind == "xe":
        f, p, q = f"x{et(a)}", -2 * a, a * a
        es = [f"x*exp({a}*x)", f"({a}*x+1)*exp({a}*x)", f"({a * a}*x+({2 * a}))*exp({a}*x)"]
        d1, d2 = f"({lin_tex([(a, 'x')], 1)}){et(a)}", f"({lin_tex([(a * a, 'x')], 2 * a)}){et(a)}"
        cond = rf"$x{et(a)}$ と ${et(a)}$ の係数を比べて ${eqn(a * a, a, 1)}$, ${eqn(2 * a, 1)}$."
    elif kind == "osc":
        b = rng.randint(1, 3)
        f, p, q = rf"{et(a)}\sin {kx(b)}", -2 * a, a * a + b * b
        es = [f"exp({a}*x)*sin({b}*x)", f"exp({a}*x)*(({a})*sin({b}*x)+{b}*cos({b}*x))", f"exp({a}*x)*(({a * a - b * b})*sin({b}*x)+({2 * a * b})*cos({b}*x))"]
        S, K = rf"\sin {kx(b)}", rf"\cos {kx(b)}"
        d1, d2 = rf"{et(a)}({lin_tex([(a, S), (b, K)])})", rf"{et(a)}({lin_tex([(a * a - b * b, S), (2 * a * b, K)])})"
        cond = rf"${S}$ と ${K}$ の係数を比べて ${eqn(a * a - b * b, a, 1)}$, ${eqn(2 * a * b, b)}$."
    else:
        b = nz(rng, -3, 3, (0, a))
        f, p, q = f"{et(a)}+{et(b)}", -(a + b), a * b
        es = [f"exp({a}*x)+exp({b}*x)", f"({a})*exp({a}*x)+({b})*exp({b}*x)", f"{a * a}*exp({a}*x)+{b * b}*exp({b}*x)"]
        d1, d2 = lin_tex([(a, et(a)), (b, et(b))]), lin_tex([(a * a, et(a)), (b * b, et(b))])
        cond = rf"${et(a)}$ と ${et(b)}$ の係数を比べて ${eqn(a * a, a, 1)}$, ${eqn(b * b, b, 1)}$."
    cands = [((-p, q), "$p$ の符号を確かめよう."), ((p, -q), "$q$ の符号を確かめよう."), ((q, p), "$p$ と $q$ が逆になっていないか."), ((-p, -q), "$y''$ を移項したときの符号を確かめよう."), ((p, q + 1), "計算を確かめよう."), ((p + 1, q), "計算を確かめよう.")]
    return Problem("関係式を満たす定数", "標準", rf"関数 $y={f}$ が, すべての $x$ について $y''+py'+qy=0$ を満たすとき, 定数 $p$, $q$ の値を求めよ.", pick((p, q), cands, lambda v: rf"p={v[0]},\ q={v[1]}"),
                   hints=["$y'$ と $y''$ を求めて, 左辺に代入する.", rf"$y'={d1}$."], solution=[rf"$y'={d1}$, $y''={d2}$.", "これらを代入する. " + cond, rf"よって $p={p}$, $q={q}$."], meta=dict(kind="ode", es=es),
                   graph=dict(kind="params", curve=f"({es[2]})+p*({es[1]})+q*({es[0]})", view=[-3, 3, -10, 10], note="曲線は y = f ″(x) + p f ′(x) + q f(x). p, q を動かして, x 軸に重なるところをさがそう.",
                              params=[dict(name="p", min=-8, max=8, step=1, init=0), dict(name="q", min=-14, max=14, step=1, init=0)]))


# ------------------------------------------------------------
# 2. 曲線の凹凸:基本
# ------------------------------------------------------------
def g_cc_int(rng):
    up = rng.random() < 0.5
    word = "下に凸" if up else "上に凸"
    if rng.random() < 0.5:
        m, s = rng.randint(-3, 3), rng.choice([1, 1, 2, -1, -2])
        c = [rng.randint(-5, 5), rng.randint(-6, 6), -3 * s * m, s]
        dd = f"{6 * s}{fac(m)}"
        gt = (s > 0) == up
        ok, sw = (f"{m}<x", f"x<{m}") if gt else (f"x<{m}", f"{m}<x")
        o = m + rng.choice([1, 2, -1])
        n = -m if m else o
        wrong = [(sw, "$y''$ の符号を確かめよう."), (f"{n}<x" if gt else f"x<{n}", "$y''=0$ となる $x$ を確かめよう."), (f"x<{n}" if gt else f"{n}<x", "$y''=0$ となる $x$ と, 符号を確かめよう.")]
        rg = (m - 3, m + 3)
    else:
        p, q = sorted(rng.sample(range(-2, 4), 2))
        if p == -q:
            raise Retry
        c = [rng.randint(-5, 5), nz(rng, -5, 5), 6 * p * q, -2 * (p + q), 1]
        dd = prod_tex(12, p, q)
        O, N = f"x<{p},\\ {q}<x", f"{p}<x<{q}"
        ok, sw = (O, N) if up else (N, O)
        wrong = [(sw, "$y''$ の符号を確かめよう."), (f"x<{-q},\\ {-p}<x" if up else f"{-q}<x<{-p}", "因数分解の符号を確かめよう."), (f"{q}<x" if up else f"x<{q}", "区間の両側をそれぞれ調べよう.")]
        rg = (p - 1.5, q + 1.5)
    return Problem("凹凸の区間", "基本", rf"曲線 $y={poly_tex(c, 'x')}$ が{word}である $x$ の範囲を求めよ.", four(ok, wrong), hints=[rf"$y''$ の符号を調べる. {word}になるのは $y''{'>' if up else '<'}0$ のとき.", rf"$y''={poly_tex(pd(pd(c)), 'x')}$."],
                   solution=[rf"$y'={poly_tex(pd(c), 'x')}$, $y''={poly_tex(pd(pd(c)), 'x')}={dd}$.".replace(f"={dd}$", "$" if poly_tex(pd(pd(c)), "x") == dd else f"={dd}$"), rf"$y''{'>' if up else '<'}0$ となるのは ${ok}$."],
                   meta=dict(kind="ccint", f=ex(c), up=up), graph=cgraph(ex(c), rg, rg[0] + 1))


def g_infl(rng):
    m, s = nz(rng, -3, 3), rng.choice([1, 1, 2, -1])
    c = [rng.randint(-5, 5), rng.randint(-6, 6), -3 * s * m, s]
    y = pv(c, m)
    if abs(y) > 50:
        raise Retry
    cands = [((-m, pv(c, -m)), "$y''=0$ の解の符号を確かめよう."), ((m, pv(pd(c), m)), "$y$ 座標は, $y'$ ではなくもとの式に代入して求める."), ((m, F(0)), "$y$ 座標は, $y''$ ではなくもとの式に代入して求める."), ((m, -y), "代入した値の符号を確かめよう."), ((m, y + 2), "代入した値を確かめよう.")]
    return Problem("3次関数の変曲点", "基本", rf"曲線 $y={poly_tex(c, 'x')}$ の変曲点の座標を求めよ.", pick((m, y), cands, lambda v: pt(v[0], tex_fr(v[1]))), hints=["$y''=0$ となる $x$ を求める.", "その前後で $y''$ の符号が変わることを確かめ, もとの式に代入して $y$ 座標を求める."],
                   solution=[rf"$y'={poly_tex(pd(c), 'x')}$, $y''={poly_tex(pd(pd(c)), 'x')}$.", rf"$y''=0$ となるのは $x={m}$ で, その前後で $y''$ の符号が変わる. $x={m}$ のとき $y={tex_fr(y)}$ なので, 変曲点は ${pt(m, tex_fr(y))}$."],
                   meta=dict(kind="infl", f=ex(c)), graph=cgraph(ex(c), (m - 3, m + 3), m - 2))


def g_second(rng):
    c, p, q, s = cubic(rng)
    a = rng.choice([p, q])
    v, y = pv(pd(pd(c)), a), pv(c, a)
    mx = v < 0
    w = {True: "極大値", False: "極小値"}

    def t(u, big, z):
        return rf"f''({a})={tex_fr(u)},\ \text{{{w[big]}}}\ {tex_fr(z)}"
    wrong = [(t(v, not mx, y), "$f''(a)>0$ なら下に凸なので谷(極小), $f''(a)<0$ なら上に凸なので山(極大)."), (t(-v, not mx, y), "$f''(x)$ の計算の符号を確かめよう."), (t(v, mx, v), "極値は, もとの $f(x)$ に代入した値."), (t(-v, mx, y), "$f''(x)$ の計算と, 判定のしかたを確かめよう.")]
    return Problem("第2次導関数による極値の判定", "補足", rf"関数 $f(x)={poly_tex(c, 'x')}$ は $f'({a})=0$ を満たす. $f''({a})$ の値と, $x={a}$ での極値の組み合わせとして正しいものを選べ.", four(t(v, mx, y), wrong),
                   hints=[rf"$f''(x)={poly_tex(pd(pd(c)), 'x')}$.", rf"$f''({a})$ の符号で, 極大か極小かを判定する."], solution=[rf"$f'(x)={poly_tex(pd(c), 'x')}$, $f''(x)={poly_tex(pd(pd(c)), 'x')}$.", rf"$f''({a})={tex_fr(v)}{'<' if mx else '>'}0$ なので, $x={a}$ で{w[mx]} $f({a})={tex_fr(y)}$ をとる."],
                   meta=dict(kind="second", f=ex(c), a=a), graph=cgraph(ex(c), (a - 2.5, a + 2.5), a))


# ------------------------------------------------------------
# 2. 曲線の凹凸:標準
# ------------------------------------------------------------
def _bank(rng):
    """極値と変曲点を調べる関数:f, 定義域, f'', 変曲点の x(TeX), 誤答, 式, 図の範囲, 極値の個数, 変曲点の個数, f'"""
    k = rng.randint(1, 4)
    K, K2 = co(k), k * k
    return rng.choice([
        dict(f=f"xe^{{-{kx(k)}}}", dom="", d=f"(1-{kx(k)})e^{{-{kx(k)}}}", dd=f"({co(k * k)}x-{2 * k})e^{{-{kx(k)}}}", x=tex_fr(F(2, k)), n=(1, 1), e=f"x*exp(-{k}*x)", rg=(-0.4 / k, 5 / k),
             bad=[(tex_fr(F(1, k)), "それは極値をとる点. $f''(x)=0$ を解く."), (tex_fr(F(-2, k)), "符号を確かめよう."), (rf"0,\ {tex_fr(F(2, k))}", "$x=0$ の前後で $f''(x)$ の符号は変わらない.")]),
        dict(f="x^2e^{-x}", dom="", d="(2x-x^2)e^{-x}", dd="(x^2-4x+2)e^{-x}", x=r"2\pm\sqrt2", n=(2, 2), e="x**2*exp(-x)", rg=(-0.9, 7),
             bad=[(r"0,\ 2", "それは極値をとる点. $f''(x)=0$ を解く."), (r"-2\pm\sqrt2", "解の公式の符号を確かめよう."), (r"2\pm 2\sqrt2", "解の公式の計算を確かめよう.")]),
        dict(f=f"e^{{-{2 * K2}x^2}}", dom="", d=f"-{4 * K2}xe^{{-{2 * K2}x^2}}", dd=f"{4 * K2}({4 * K2}x^2-1)e^{{-{2 * K2}x^2}}", x=rf"\pm\dfrac{{1}}{{{2 * k}}}", n=(1, 2), e=f"exp(-({2 * K2}*x**2))", rg=(-1.5 / k, 1.5 / k),
             bad=[("0", "それは極値をとる点. $f''(x)=0$ を解く."), (rf"\dfrac{{1}}{{{2 * k}}}", "偶関数なので, $y$ 軸について対称な点がもう1つある."), (rf"\pm {2 * k}", "逆数になっていないか.")]),
        dict(f=f"\\log(x^2+{K2})", dom="", d=rf"\dfrac{{2x}}{{x^2+{K2}}}", dd=rf"\dfrac{{2({K2}-x^2)}}{{(x^2+{K2})^2}}", x=rf"\pm {k}", n=(1, 2), e=f"log(x**2+{K2})", rg=(-4 * k, 4 * k),
             bad=[("0", "それは極値をとる点. $f''(x)=0$ を解く."), (str(k), "偶関数なので, $y$ 軸について対称な点がもう1つある."), (rf"\pm {k}\sqrt3".replace("1\\s", "\\s"), "商の微分公式の計算を確かめよう.")]),
        dict(f=rf"\dfrac{{x}}{{x^2+{K2}}}", dom="", d=rf"\dfrac{{{K2}-x^2}}{{(x^2+{K2})^2}}", dd=rf"\dfrac{{2x(x^2-{3 * K2})}}{{(x^2+{K2})^3}}", x=rf"0,\ \pm {K}\sqrt3", n=(2, 3), e=f"x/(x**2+{K2})", rg=(-6 * k, 6 * k),
             bad=[(rf"\pm {k}", "それは極値をとる点. $f''(x)=0$ を解く."), (rf"\pm {K}\sqrt3", "$x=0$ でも $f''(x)$ の符号が変わる."), ("0", "$f''(x)=0$ の解はほかにもある.")]),
        dict(f=f"x^4-{4 * k}x^3", dom="", d=f"4x^2(x-{3 * k})", dd=f"12x(x-{2 * k})", x=rf"0,\ {2 * k}", n=(1, 2), e=f"x**4-{4 * k}*x**3", rg=(-1.3 * k, 4.3 * k),
             bad=[(str(3 * k), "それは極値をとる点. $f''(x)=0$ を解く."), (str(2 * k), "$x=0$ でも $f''(x)$ の符号が変わる."), (rf"0,\ {3 * k}", "それは $f'(x)=0$ の解. $f''(x)=0$ を解く.")]),
        dict(f=f"x^5-{5 * k}x^4", dom="", d=f"5x^3(x-{4 * k})", dd=f"20x^2(x-{3 * k})", x=str(3 * k), n=(2, 1), e=f"x**5-{5 * k}*x**4", rg=(-1.5 * k, 5.1 * k),
             bad=[(rf"0,\ {3 * k}", "$x=0$ では $f''(x)=0$ だが, 前後で符号が変わらない."), ("0", "$x=0$ の前後で $f''(x)$ の符号は変わらない."), (str(4 * k), "それは極値をとる点. $f''(x)=0$ を解く.")]),
        dict(f=r"\dfrac{\log x}{x}", dom=" $(x>0)$", d=r"\dfrac{1-\log x}{x^2}", dd=r"\dfrac{2\log x-3}{x^3}", x=r"e^{\frac{3}{2}}", n=(1, 1), e="log(x)/x", rg=(0.6, 12),
             bad=[("e", "それは極値をとる点. $f''(x)=0$ を解く."), (r"e^{\frac{2}{3}}", r"$2\log x=3$ を解く. 指数が逆になっていないか."), (r"\dfrac{3}{2}", r"$\log x=\dfrac32$ を $x$ について解く.")]),
        dict(f=r"x^2\log x", dom=" $(x>0)$", d=r"x(2\log x+1)", dd=r"2\log x+3", x=r"e^{-\frac{3}{2}}", n=(1, 1), e="x**2*log(x)", rg=(0.01, 1.2),
             bad=[(r"e^{-\frac{1}{2}}", "それは極値をとる点. $f''(x)=0$ を解く."), (r"e^{\frac{3}{2}}", "符号を確かめよう."), (r"e^{-\frac{2}{3}}", r"$2\log x=-3$ を解く. 指数が逆になっていないか.")]),
    ])


def g_infl2(rng):
    r = _bank(rng)
    return Problem("いろいろな関数の変曲点", "標準", rf"曲線 $y={r['f']}${r['dom']} の変曲点の $x$ 座標をすべて求めよ.", four(r["x"], [(u, w.replace("f''(x)", "y''").replace("f'(x)", "y'")) for u, w in r["bad"]]), hints=[rf"$y'={r['d']}$.", "$y''=0$ となる $x$ を求め, その前後で $y''$ の符号が変わるかを調べる."],
                   solution=[rf"$y'={r['d']}$, $y''={r['dd']}$.", rf"$y''$ の符号が変わるのは $x={r['x']}$ である." + (" ($x=0$ でも $y''=0$ だが, 前後で符号が変わらない.)" if r["f"].startswith("x^5") else "")],
                   meta=dict(kind="infx", f=r["e"], pos=bool(r["dom"])), graph=cgraph(r["e"], r["rg"], sum(r["rg"]) / 2))


def g_cc_coef(rng):
    p = nz(rng, -3, 3)
    a, b = -3 * p, nz(rng, -6, 6)
    c = [0, b, a, 1]
    q = pv(c, p)
    if q == 0 or abs(q) > 18:
        raise Retry
    # よくある間違い:y'' = 6x + a としたとき a = -6p
    a2 = -6 * p
    b2 = (q - p ** 3 - a2 * p * p) / p
    b3 = (q - p ** 3 + a * p * p) / p
    cands = [((3 * p, b3), "$y''=6x+2a$ が $0$ になる条件の符号を確かめよう."), ((a2, b2), "$(ax^2)''=2a$ である."), ((a, -b), "点を通る条件の計算で, 符号を確かめよう."), ((a, b + 1), "点を通る条件の計算を確かめよう."), ((a, b - 2), "点を通る条件の計算を確かめよう.")]
    return Problem("変曲点から係数を決める", "標準", rf"曲線 $y=x^3+ax^2+bx$ の変曲点が ${pt(p, tex_fr(q))}$ であるとき, 定数 $a$, $b$ の値を求めよ.", pick((a, b), cands, lambda v: rf"a={tex_fr(v[0])},\ b={tex_fr(v[1])}"),
                   hints=[rf"$x={p}$ で $y''=0$ になる.", rf"曲線が点 ${pt(p, tex_fr(q))}$ を通る."], solution=[rf"$y''=6x+2a$ が $x={p}$ で $0$ になるので ${6 * p}+2a=0$, $a={a}$.", rf"点 ${pt(p, tex_fr(q))}$ を通る条件から $b={b}$. このとき $y''$ は $x={p}$ の前後で符号が変わるので, 確かに変曲点である."],
                   meta=dict(kind="cccoef", p=p, q=q), graph=dict(kind="params", curve="x**3+a*x**2+b*x", view=[p - 5, p + 5, -28, 28], target=[p, float(q)], note="a, b を動かして, 変曲点が赤い丸に重なるところをさがそう.",
                                                                  params=[dict(name="a", min=-10, max=10, step=1, init=0), dict(name="b", min=-8, max=8, step=1, init=0)]))


# ------------------------------------------------------------
# 3. いろいろな関数のグラフ:基本
# ------------------------------------------------------------
def shift(p):
    """x - p を式の中で使う形"""
    return f"(x-({p}))"


def g_asym1(rng):
    a, c = nz(rng, -4, 4), nz(rng, -4, 4)
    b = rng.randint(-6, 6)
    if rng.random() < 0.55:
        if b + a * c == 0 or b == 0:
            raise Retry
        f, e = rf"\dfrac{{{lin_tex([(a, 'x')], b)}}}{{{lin_tex([(1, 'x')], -c)}}}", f"(({a})*x+({b}))/{shift(c)}"
        ok = rf"x={c},\ y={a}"
        wrong = [(rf"x={-c},\ y={a}", "分母が $0$ になる $x$ の符号を確かめよう."), (rf"x={c},\ y=0", r"$x\to\pm\infty$ のとき, 分母と分子を $x$ で割って極限を求める."), (rf"x={tex_fr(F(-b, a))},\ y={a}", "それは分子が $0$ になる $x$ で, $x$ 軸との交点."), (rf"x={a},\ y={c}", "$x$ と $y$ が逆になっていないか.")]
        sol = [rf"分母が $0$ になるのは $x={c}$ で, このとき分子は $0$ でないので, 直線 $x={c}$ が漸近線.", rf"$x\to\pm\infty$ のとき $y\to {a}$ なので, 直線 $y={a}$ も漸近線."]
    else:
        c = abs(c)
        if b + a * c * c == 0:
            raise Retry
        f, e = rf"\dfrac{{{poly_tex([b, 0, a], 'x')}}}{{x^2-{c * c}}}", f"(({a})*x**2+({b}))/(x**2-{c * c})"
        ok = rf"x=\pm {c},\ y={a}"
        wrong = [(rf"x={c},\ y={a}", "分母が $0$ になる $x$ は2つある."), (rf"x=\pm {c},\ y=0", r"$x\to\pm\infty$ のとき, 分母と分子を $x^2$ で割って極限を求める."), (rf"x=\pm {c * c},\ y={a}" if c > 1 else rf"y={a}", "$x^2=" + str(c * c) + "$ を解く.")]
        sol = [rf"分母が $0$ になるのは $x=\pm {c}$ で, このとき分子は $0$ でないので, 直線 $x=\pm {c}$ が漸近線.", rf"$x\to\pm\infty$ のとき $y\to {a}$ なので, 直線 $y={a}$ も漸近線."]
    return Problem("分数関数の漸近線", "基本", rf"曲線 $y={f}$ の漸近線をすべて求めよ.", four(ok, wrong), hints=["分母が $0$ になる $x$ をさがす.", r"$x\to\pm\infty$ での極限を求める."], solution=sol, meta=dict(kind="asym", f=e),
                   graph=dict(kind="params", base=e, curve="b+0*x", view=[-12, 12, a - 10, a + 10], params=[dict(name="b", min=-8, max=8, step=1, init=0)], note="橙の直線 y = b を動かして, 曲線が左右の端で近づいていく高さをさがそう."))


def g_shape(rng):
    c, p, q, s = cubic(rng)
    m = F(p + q, 2)
    i = rng.randint(0, 3)
    iv = [f"x<{p}", f"{p}<x<{tex_fr(m)}", f"{tex_fr(m)}<x<{q}", f"{q}<x"][i]
    mid = [F(p - 1), (p + m) / 2, (m + q) / 2, F(q + 1)][i]
    u, v = pv(pd(c), mid) > 0, pv(pd(pd(c)), mid) > 0

    def t(a, b):
        return rf"\text{{{'増加し' if a else '減少し'}, {'下に凸' if b else '上に凸'}}}"
    w1, w2 = "$f'(x)$ の符号を確かめよう.", "$f''(x)$ の符号を確かめよう."
    return Problem("増減と凹凸", "基本", rf"関数 $f(x)={poly_tex(c, 'x')}$ のグラフの, ${iv}$ でのようすとして正しいものを選べ.", four(t(u, v), [(t(not u, v), w1), (t(u, not v), w2), (t(not u, not v), "$f'(x)$ と $f''(x)$ の符号を, 両方とも確かめよう.")]),
                   hints=["増減は $f'(x)$ の符号, 凹凸は $f''(x)$ の符号で調べる.", "区間の中の1点で, 符号を調べてもよい."],
                   solution=[rf"$f'(x)={prod_tex(s, p, q)}$ なので, この区間では $f'(x){'>' if u else '<'}0$.", rf"$f''(x)={poly_tex(pd(pd(c)), 'x')}$ なので, この区間では $f''(x){'>' if v else '<'}0$.", f"よって, {'増加し' if u else '減少し'}, {'下に凸' if v else '上に凸'}."],
                   meta=dict(kind="shape", f=ex(c), x=str(mid)), graph=cgraph(ex(c), (p - 2, q + 2), float(mid)))


# ------------------------------------------------------------
# 3. いろいろな関数のグラフ:標準
# ------------------------------------------------------------
def g_asym2(rng):
    m, k, p, r = rng.choice([1, 1, 2, -1]), nz(rng, -3, 3), nz(rng, -3, 3), nz(rng, -6, 6)
    num = [r - k * p, k - m * p, m]
    e = f"({ex(num)})/{shift(p)}"

    def t(a, mm, kk):
        return rf"x={a},\ y={lin_tex([(mm, 'x')], kk)}"
    wrong = [(t(p, m, k - m * p), "分子の係数をそのまま使っていないか. 割り算をして商を求める."), (t(-p, m, k), "分母が $0$ になる $x$ の符号を確かめよう."), (t(p, m, 0), "商の定数項も必要."), (t(p, m, -k), "割り算の符号を確かめよう."), (rf"x={p},\ y={m}", "分子の次数のほうが高いので, 横の直線には近づかない.")]
    den = lin_tex([(1, "x")], -p)
    frac = rf"{'-' if r < 0 else '+'}\dfrac{{{abs(r)}}}{{{den}}}"
    L = lin_tex([(m, "x")], k)
    return Problem("斜めの漸近線", "補足", rf"曲線 $y=\dfrac{{{poly_tex(num, 'x')}}}{{{den}}}$ の漸近線をすべて求めよ.", four(t(p, m, k), wrong), hints=["分子を分母で割って, 「整式+分数式」の形にする.", "分数式の部分は, $x\\to\\pm\\infty$ で $0$ に近づく."],
                   solution=[rf"割り算をすると $y={L}{frac}$.", rf"$x\to\pm\infty$ のとき $y-{'(' + L + ')'}\to 0$ なので, 直線 $y={L}$ が漸近線. また, 分母が $0$ になる直線 $x={p}$ も漸近線."], meta=dict(kind="asym", f=e),
                   graph=dict(kind="params", base=e, curve="m*x+k", view=[p - 12, p + 12, m * p + k - 14, m * p + k + 14], note="橙の直線 y = mx + k を動かして, 曲線が左右の端で近づいていく直線をさがそう.",
                              params=[dict(name="m", min=-3, max=3, step=1, init=0), dict(name="k", min=-10, max=10, step=1, init=0)]))


def g_count(rng):
    r = _bank(rng)
    u, v = r["n"]

    def t(a, b):
        return rf"\text{{極値}}\ {a}\ \text{{個}},\ \text{{変曲点}}\ {b}\ \text{{個}}"
    opts = [((u, v + 1), "変曲点を確かめよう. $f''(x)=0$ でも, 符号が変わらなければ変曲点ではない."), ((u + 1, v), "極値を確かめよう. $f'(x)=0$ でも, 符号が変わらなければ極値ではない."), ((u, v - 1), "$f''(x)=0$ の解をすべて求めよう."), ((u + 1, v + 1), "符号が変わらない点を数えていないか."), ((v, u), "極値は $f'(x)$, 変曲点は $f''(x)$ の符号の変化で決まる.")]
    rng.shuffle(opts)
    return Problem("極値と変曲点の個数", "標準", rf"関数 $f(x)={r['f']}${r['dom']} の, 極値をとる点の個数と, 変曲点の個数を求めよ.", four(t(u, v), [(t(*z), w) for z, w in opts if z != (u, v)]), hints=[rf"$f'(x)={r['d']}$.", rf"$f''(x)={r['dd']}$."],
                   solution=[rf"$f'(x)={r['d']}$ の符号が変わる点は ${u}$ 個.", rf"$f''(x)={r['dd']}$ の符号が変わるのは $x={r['x']}$ で, 変曲点は ${v}$ 個."], meta=dict(kind="count", f=r["e"], n=r["n"], pos=bool(r["dom"])), graph=cgraph(r["e"], r["rg"], sum(r["rg"]) / 2))


def g_match(rng):
    k = rng.randint(2, 4)
    K2 = k * k
    bank = [(rf"\dfrac{{x}}{{x^2+{K2}}}", rf"奇関数で, $x$ 軸が漸近線であり, $x={k}$ で極大になる", f"x/(x**2+{K2})", (-5 * k, 5 * k)), (rf"\dfrac{{1}}{{x^2+{K2}}}", "偶関数で, $x$ 軸が漸近線であり, $x=0$ で極大になる", f"1/(x**2+{K2})", (-4 * k, 4 * k)),
            (rf"\dfrac{{x^2-{K2}}}{{x^2}}", "偶関数で, 直線 $y=1$ と $y$ 軸が漸近線であり, 極値をもたない", f"(x**2-{K2})/x**2", (-4 * k, 4 * k)), (rf"\dfrac{{x^2}}{{x^2+{K2}}}", "偶関数で, 直線 $y=1$ が漸近線であり, $x=0$ で極小になる", f"x**2/(x**2+{K2})", (-5 * k, 5 * k)),
            (rf"\log(x^2+{K2})", "偶関数で, 漸近線がなく, $x=0$ で極小になる", f"log(x**2+{K2})", (-5 * k, 5 * k)), (rf"xe^{{-\frac{{x}}{{{k}}}}}", rf"奇関数でも偶関数でもなく, $x\to\infty$ で $x$ 軸に近づき, $x={k}$ で極大になる", f"x*exp(-x/{k})", (-k, 6 * k))]
    s = rng.sample(range(6), 4)
    ok = bank[s[0]]
    return Problem("条件に合う関数", "標準", rf"グラフが次の条件をすべて満たす関数を選べ. 「{ok[1]}」", [Choice(ok[0], True, value=ok[2])] + [Choice(bank[i][0], why=f"この関数は, {bank[i][1]}.", value=bank[i][2]) for i in s[1:]],
                   hints=["$f(-x)$ を計算して, 対称性を調べる.", r"$x\to\pm\infty$ での極限と, $f'(x)=0$ となる $x$ を調べる."], solution=[rf"$y={ok[0]}$ のグラフは, {ok[1]}."],
                   meta=dict(kind="match", i=s[0], k=k), graph=cgraph(ok[2], ok[3], k / 2))


REGISTRY_HI = [
    ProblemType("hi_d2", "第2次導関数", "基本", g_d2),
    ProblemType("hi_val", "高次の微分係数", "基本", g_val),
    ProblemType("hi_prod", "積の第2次導関数", "標準", g_prod2),
    ProblemType("hi_leib", "ライプニッツの公式", "標準", g_leib),
    ProblemType("hi_nth", "第n次導関数", "標準", g_nth),
    ProblemType("hi_rel", "関係式を満たす定数", "標準", g_ode),
]
REGISTRY_CC = [
    ProblemType("cc_int", "凹凸の区間", "基本", g_cc_int),
    ProblemType("cc_cub", "3次関数の変曲点", "基本", g_infl),
    ProblemType("cc_var", "いろいろな関数の変曲点", "標準", g_infl2),
    ProblemType("cc_coef", "変曲点から係数を決める", "標準", g_cc_coef),
    ProblemType("cc_sec", "第2次導関数による極値の判定", "補足", g_second),
]
REGISTRY_GR = [
    ProblemType("gr_asy", "分数関数の漸近線", "基本", g_asym1),
    ProblemType("gr_shape", "増減と凹凸", "基本", g_shape),
    ProblemType("gr_cnt", "極値と変曲点の個数", "標準", g_count),
    ProblemType("gr_match", "条件に合う関数", "標準", g_match),
    ProblemType("gr_obl", "斜めの漸近線", "補足", g_asym2),
]


def tab_hi():
    render("higher", REGISTRY_HI, "高次導関数", IIA)


def tab_cc():
    render("concave", REGISTRY_CC, "曲線の凹凸", IIA)


def tab_gr():
    render("graph", REGISTRY_GR, "いろいろな関数のグラフ", IIA)
