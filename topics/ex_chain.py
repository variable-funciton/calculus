"""数学IIA 1章 2節 の演習(1. 合成関数の導関数, 2. 対数関数の性質を用いた微分法, 3. 逆関数の導関数)

REGISTRY_CHAIN 基本:(ax+b)^n / f(ax+b) / (2次式)^n / e の指数が整式　標準:根号 / 三角関数の累乗 / e^(ax) との積 / 値だけから
REGISTRY_LOG   基本:log|f(x)| / 対数の性質で分解　標準:いろいろな log|f(x)| / 対数微分法 / x^(f(x))
REGISTRY_INV   基本:逆関数の微分係数 / dy/dx を y で表す　標準:逆関数を含む積
meta の f は検算用の式。graph はダウンロード用 HTML の動かせるグラフ(worksheet.py)。
"""
from fractions import Fraction

from topics.courses import IIA
from topics.ex_core import Problem, ProblemType, Retry, fac, lin_tex, nz, pick, poly_tex, render, tex_fr
from topics.ex_derivative import par
from topics.ex_trig import dgraph as _dgraph
from topics.ex_trig import four, kx

F = Fraction
CHAIN = "$\\{f(g(x))\\}'=f'(g(x))\\,g'(x)$"


def dgraph(f, d, x, t=1, pi=False):
    return _dgraph(f, d, x, t, pi=pi)


def near_t(g):
    """極があって縦に広がりすぎる図を, 接点の付近が見える範囲にする"""
    v = [abs(float(eval(s, {"__builtins__": {}}, {"x": g["t"]}))) for s in (g["e"], g["d"])]
    c = 2 * max(*v, 0.5)
    return dict(g, y=[-c, c])


def co(k):
    """係数。1 と -1 は省く"""
    return {1: "", -1: "-"}.get(k, str(k))


def pf(v):
    """分数。負ならかっこを付ける"""
    return rf"\left({tex_fr(v)}\right)" if v < 0 else tex_fr(v)


def Y(items):
    return [("y'=" + t, w) for t, w in items]


def power(c, u, e, extra=""):
    """c·extra·(u)^e。e < 0 なら分数にする(extra は分子に置く)"""
    if e > 0:
        return f"{co(c)}{extra}({u})" + (f"^{e}" if e > 1 else "")
    if e == 0:
        return f"{co(c)}{extra}" if extra else str(c)
    top = f"{co(abs(c))}{extra}" if extra else str(abs(c))
    return ("-" if c < 0 else "") + rf"\dfrac{{{top}}}{{({u}){f'^{-e}' if e < -1 else ''}}}"


# ------------------------------------------------------------
# 1. 合成関数:基本
# ------------------------------------------------------------
def g_linpow(rng):
    a, b = nz(rng, -5, 5, (0, 1)), nz(rng, -5, 5)
    n = rng.choice([3, 4, 5, 6, 3, 4, -1, -2, -3])
    u = lin_tex([(a, "x")], b)
    y = power(1, u, n)
    ok = power(a * n, u, n - 1)
    e = f"(({a})*x+({b}))"
    return Problem("(ax+b)^n の微分", "基本", rf"関数 $y={y}$ を微分せよ.",
                   four("y'=" + ok, Y([(power(n, u, n - 1), rf"内側の ${u}$ の微分 ${a}$ をかけ忘れていないか."), (power(a * n, u, n), "次数を1つ下げるのを忘れていないか."),
                                       (power(a, u, n - 1), f"指数 ${n}$ を前にかけるのを忘れていないか."), (power(-a * n, u, n - 1), "符号を確かめよう."),
                                       (power(a * n, u, n + 1), "指数は1つ減る.")])),
                   hints=[CHAIN + ".", rf"$u={u}$ とおくと $y=u^{{{n}}}$."],
                   solution=[rf"$$y'={'(' + str(n) + ')' if n < 0 else n}({u})^{{{n - 1}}}\cdot{par(str(a))}={ok}$$"], meta=dict(kind="deriv", f=f"{e}**({n})"),
                   graph=(near_t if n < 0 else dict)(dgraph(f"{e}**({n})", f"({a * n})*{e}**({n - 1})", (-b / a - 2, -b / a + 2), float(-b / a + 0.5))))


def g_lin(rng):
    a, b, c = nz(rng, -5, 5, (0, 1, -1)), rng.randint(-3, 3), rng.choice([1, 1, 2, 3])
    kind = rng.choice(["sin", "cos", "e"])
    u = lin_tex([(a, "x")], b)
    eu = f"(({a})*x+({b}))"
    if kind == "e":
        def w(k, arg=u):
            return rf"{co(k)}e^{{{arg}}}"
        ok, y = w(a * c), w(c)
        wrong = [(w(c), f"内側の ${u}$ の微分 ${a}$ をかけ忘れていないか."), (rf"{co(c)}({u})e^{{{lin_tex([(a, 'x')], b - 1)}}}", "$(x^n)'=nx^{n-1}$ の公式は, 指数が変数のときには使えない."),
                 (w(-a * c), "符号を確かめよう."), (w(c, str(a)), "外側を微分するとき, 内側の式はそのまま残す.")]
        f, d, h = f"{c}*exp{eu}", f"({a * c})*exp{eu}", "$(e^u)'=e^u$."
    else:
        arg = f"({u})" if b else f" {u}" if a > 0 else f"({u})"
        o, s = ("cos", 1) if kind == "sin" else ("sin", -1)

        def w(k, fn):
            return rf"{co(k)}\{fn}{arg}"
        ok, y = w(s * a * c, o), w(c, kind)
        wrong = [(w(s * c, o), f"内側の ${u}$ の微分 ${a}$ をかけ忘れていないか."), (w(-s * a * c, o), rf"$(\{kind} u)'={'-' if s < 0 else ''}\{o} u$ の符号を確かめよう."),
                 (w(a * c, kind), rf"外側の $\{kind} u$ も微分する."), (w(-s * c, o), "内側の微分と符号を確かめよう.")]
        f, d, h = f"{c}*{kind}{eu}", f"({s * a * c})*{o}{eu}", rf"$(\{kind} u)'={'-' if s < 0 else ''}\{o} u$."
    return Problem("f(ax+b) の微分", "基本", rf"関数 $y={y}$ を微分せよ.", four("y'=" + ok, Y(wrong)),
                   hints=["$\\{f(ax+b)\\}'=af'(ax+b)$.", h], solution=[rf"内側 $u={u}$ の微分は ${a}$ なので, $y'={ok}$."],
                   meta=dict(kind="deriv", f=f), graph=dgraph(f, d, (-1.5, 1.5) if kind == "e" else (-3.2, 3.2), 0.5))


def g_quadpow(rng):
    b, c, n = rng.randint(-4, 4), nz(rng, -5, 5), rng.randint(2, 5)
    u, du = poly_tex([c, b, 1], "x"), lin_tex([(2, "x")], b)
    eu = f"(x**2+({b})*x+({c}))"
    if b == 0:
        ok, h1 = power(2 * n, u, n - 1, "x"), power(n, u, n - 1, "x")
        w3 = (power(2 * n, u, n, "x"), "次数を1つ下げるのを忘れていないか.")
    else:
        ok, h1 = f"{n}({du}){power(1, u, n - 1)}", f"{n}({lin_tex([(1, 'x')], b)}){power(1, u, n - 1)}"
        w3 = (f"{n}({du}){power(1, u, n)}", "次数を1つ下げるのを忘れていないか.")
    wrong = [(power(n, u, n - 1), rf"内側の微分 $({u})'={du}$ をかけ忘れていないか."), (h1, rf"$({u})'={du}$. $x^2$ の微分を確かめよう."), w3,
             (power(n, du, n - 1), "外側を微分するとき, 内側の式はそのまま残す.")]
    return Problem("(2次式)^n の微分", "基本", rf"関数 $y=({u})^{n}$ を微分せよ.", four("y'=" + ok, Y(wrong)),
                   hints=[CHAIN + ".", rf"$u={u}$ とおくと $y=u^{n}$, $\dfrac{{du}}{{dx}}={du}$."], solution=[rf"$$y'={power(n, u, n - 1)}\cdot {par(du)}={ok}$$"],
                   meta=dict(kind="deriv", f=f"{eu}**{n}"), graph=dgraph(f"{eu}**{n}", f"{n}*{eu}**{n - 1}*(2*x+({b}))", (-b / 2 - 2, -b / 2 + 2), 0 if b else 0.5))


def g_expq(rng):
    a, b = rng.choice([1, 2, 3, -1, -2, -3]), rng.choice([0, 0, nz(rng, -5, 5)])
    u, du = lin_tex([(a, "x^2"), (b, "x")]), lin_tex([(2 * a, "x")], b)
    half = lin_tex([(a, "x")], b)

    def w(p, arg=u):
        p = f"({p})" if "+" in p or "-" in p[1:] else p
        return rf"{'' if p == '1' else '-' if p == '-1' else p}e^{{{arg}}}"
    ok = w(du)
    wrong = [(w("1"), rf"内側の微分 $({u})'={du}$ をかけ忘れていないか."), (w(half), rf"$({u})'={du}$. $x^2$ の微分を確かめよう."), (rf"e^{{{du}}}", "外側を微分するとき, 指数の式はそのまま残す."),
             (w(du, du), "外側を微分するとき, 指数の式はそのまま残す.")]
    e = f"exp(({a})*x**2+({b})*x)"
    return Problem("指数が整式の指数関数の微分", "基本", rf"関数 $y=e^{{{u}}}$ を微分せよ.", four("y'=" + ok, Y(wrong)),
                   hints=["$\\{e^{f(x)}\\}'=e^{f(x)}f'(x)$.", rf"$({u})'={du}$."], solution=[rf"$y'=e^{{{u}}}\cdot {par(du)}={ok}$."],
                   meta=dict(kind="deriv", f=e), graph=dgraph(e, f"(({2 * a})*x+({b}))*{e}", (-1.2, 1.2) if a > 0 else (-2.5, 2.5), 0.5))


# ------------------------------------------------------------
# 1. 合成関数:標準
# ------------------------------------------------------------
def g_sqrt(rng):
    a, b, c = rng.choice([1, 1, 2, 3, 4]), rng.choice([0, 0, 2, 4, 1, 3]), rng.randint(1, 9)
    if b * b >= 4 * a * c:
        raise Retry
    u, du = poly_tex([c, b, a], "x"), lin_tex([(2 * a, "x")], b)
    rt = rf"\sqrt{{{u}}}"
    even = b % 2 == 0
    half = lin_tex([(a, "x")], b // 2)
    ok = rf"\dfrac{{{half}}}{{{rt}}}" if even else rf"\dfrac{{{du}}}{{2{rt}}}"
    wrong = [(rf"\dfrac{{1}}{{2{rt}}}", rf"内側の微分 $({u})'={du}$ をかけ忘れていないか."), (rf"\dfrac{{{du}}}{{{rt}}}", r"$(\sqrt u)'=\dfrac{1}{2\sqrt u}$ の $2$ を忘れていないか."),
             (rf"\dfrac{{{half}}}{{2{rt}}}" if even else rf"\dfrac{{{du}}}{{4{rt}}}", "約分を確かめよう."), (rf"\dfrac{{1}}{{2\sqrt{{{du}}}}}", "外側を微分するとき, 根号の中の式はそのまま残す.")]
    eu = f"({a}*x**2+({b})*x+{c})"
    return Problem("根号を含む関数の微分", "標準", rf"関数 $y={rt}$ を微分せよ.", four("y'=" + ok, Y(wrong)),
                   hints=[rf"$y=({u})^{{\frac12}}$ とみる.", r"$(\sqrt u)'=\dfrac{1}{2\sqrt u}\cdot\dfrac{du}{dx}$."],
                   solution=[rf"$$y'=\dfrac{{1}}{{2{rt}}}\cdot {par(du)}" + (rf"={ok}$$" if even else "$$"), rf"よって $y'={ok}$."],
                   meta=dict(kind="deriv", f=f"sqrt{eu}"), graph=dgraph(f"sqrt{eu}", f"({2 * a}*x+({b}))/(2*sqrt{eu})", (-5, 5)))


def g_trigpow(rng):
    fn, n, k = rng.choice(["sin", "cos", "tan"]), rng.randint(2, 4), rng.randint(1, 4)
    K = kx(k)

    def p(m, name=fn):
        return rf"\{name}{'' if m == 1 else '^' + str(m)} {K}"
    e = f"{fn}({k}*x)"
    if fn == "tan":
        def w(c, m):
            return rf"\dfrac{{{co(c)}{p(m)}}}{{\cos^2 {K}}}"
        ok = w(n * k, n - 1)
        wrong = [(f"{co(n * k)}{p(n - 1)}", r"$(\tan u)'=\dfrac{1}{\cos^2u}$ をかけ忘れていないか."), (w(n * k, n), "次数を1つ下げるのを忘れていないか."),
                 (w(n, n - 1), rf"${K}$ の微分 ${k}$ をかけ忘れていないか.") if k > 1 else (w(1, n - 1), f"指数 ${n}$ を前にかける.")]
        mid, d = rf"\dfrac{{1}}{{\cos^2 {K}}}", f"{n * k}*{e}**{n - 1}/cos({k}*x)**2"
    else:
        o, s = ("cos", 1) if fn == "sin" else ("sin", -1)

        def w(c, m, tail=True):
            return f"{co(c)}{p(m)}" + (rf"\{o} {K}" if tail else "")
        ok = w(s * n * k, n - 1)
        wrong = [(w(n * k, n - 1, False), rf"$(\{fn} {K})'$ をかけ忘れていないか."), (w(-s * n * k, n - 1), rf"$(\{fn} u)'={'-' if s < 0 else ''}\{o} u$ の符号を確かめよう."),
                 (w(s * n, n - 1), rf"${K}$ の微分 ${k}$ をかけ忘れていないか.") if k > 1 else (w(s * n, n), "次数を1つ下げるのを忘れていないか.")]
        mid, d = rf"{'(-' if s < 0 else ''}\{o} {K}{')' if s < 0 else ''}", f"({s * n * k})*{e}**{n - 1}*{o}({k}*x)"
    return Problem("三角関数の累乗の微分", "標準", rf"関数 $y={p(n)}$ を微分せよ.", four("y'=" + ok, Y(wrong)),
                   hints=[rf"$y=(\{fn} {K})^{n}$ とみて, 外側から順に微分する.", f"{n}乗の微分 → $\\{fn}$ の微分" + (rf" → ${K}$ の微分." if k > 1 else ".")],
                   solution=[rf"$$y'={n}{p(n - 1)}\cdot{mid}" + (rf"\cdot {k}" if k > 1 else "") + rf"={ok}$$"],
                   meta=dict(kind="deriv", f=f"{e}**{n}"), graph=dgraph(f"{e}**{n}", d, (-1.3 / k, 1.3 / k) if fn == "tan" else (-3.2, 3.2), 0.3, pi=fn != "tan"))


def g_expprod(rng):
    a, b = nz(rng, -4, 4, (0,)), rng.randint(1, 4)
    fn = rng.choice(["sin", "cos", "x"])
    E = rf"e^{{{kx(a) if a > 0 else '-' + kx(-a)}}}"
    ex = f"exp(({a})*x)"
    if fn == "x":
        if a == 1:
            raise Retry

        def w(k, c=1):
            return f"({lin_tex([(k, 'x')], c)}){E}"
        ok, y = w(a), f"x{E}"
        wrong = [(w(1), rf"$({E})'={co(a)}{E}$. 内側の微分をかけ忘れていないか."), (f"{co(a)}{E}", "$(fg)'=f'g'$ ではない. $(fg)'=f'g+fg'$."), (w(-a), "符号を確かめよう."), (f"{co(a)}x{E}", "$f'g$ の項を忘れていないか.")]
        f, d = f"x*{ex}", f"(({a})*x+1)*{ex}"
        sol = rf"$$y'=1\cdot {E}+x\cdot\left({co(a)}{E}\right)={ok}$$"
    else:
        s1, o, s = rf"\{fn} {kx(b)}", "cos" if fn == "sin" else "sin", 1 if fn == "sin" else -1
        s2 = rf"\{o} {kx(b)}"

        def w(p, q):
            return f"{E}({lin_tex([(p, s1), (q, s2)])})"
        ok, y = w(a, s * b), E + s1
        wrong = [(w(a, -s * b), rf"$(\{fn} u)'={'-' if s < 0 else ''}\{o} u$ の符号を確かめよう."), (f"{co(s * a * b)}{E}{s2}", "$(fg)'=f'g'$ ではない. $(fg)'=f'g+fg'$."),
                 (w(1, s * b), rf"$({E})'={co(a)}{E}$. 内側の微分をかけ忘れていないか."), (w(a, s), rf"$(\{fn} {kx(b)})'$ の内側の微分をかけ忘れていないか."), (w(-a, s * b), "符号を確かめよう.")]
        f, d = f"{ex}*{fn}({b}*x)", f"{ex}*(({a})*{fn}({b}*x)+({s * b})*{o}({b}*x))"
        sol = rf"$$y'={co(a)}{E}{s1}+{E}\cdot{par(co(s * b) + s2)}={ok}$$"
    return Problem("指数関数との積の微分", "標準", rf"関数 $y={y}$ を微分せよ.", four("y'=" + ok, Y(wrong)),
                   hints=["積の導関数 $(fg)'=f'g+fg'$ と, 合成関数の導関数を組み合わせる.", rf"$({E})'={co(a)}{E}$."], solution=[sol],
                   meta=dict(kind="deriv", f=f), graph=dgraph(f, d, (-3 / a, 1 / a) if a > 0 else (1 / a, -3 / a), 0))


def g_table(rng):
    a, b = rng.sample(range(1, 6), 2)
    fa, fb, dfa, dfb, ga, dga = nz(rng, -5, 5), nz(rng, -5, 5), nz(rng, -5, 5), nz(rng, -5, 5), b, nz(rng, -4, 4)
    if dfa == dfb:
        raise Retry
    v = F(dfb * dga)
    cands = [(F(dfa * dga), rf"$f'$ に代入するのは $x={a}$ ではなく, $g({a})={b}$."), (F(dfb), rf"$g'({a})$ をかけ忘れていないか."), (F(dfb + dga), "足し算ではなくかけ算."), (F(fb * dga), "$f$ ではなく $f'$ の値を使う."),
             (F(dga * b), "公式を確かめよう."), (F(dfa), "公式を確かめよう.")]
    ge = f"(({b})+({dga})*(x-{a}))"
    return Problem("値だけから求める合成関数の微分係数", "標準",
                   rf"微分可能な関数 $f(x)$, $g(x)$ について, $f({a})={fa}$, $f'({a})={dfa}$, $f({b})={fb}$, $f'({b})={dfb}$, $g({a})={ga}$, $g'({a})={dga}$ である. "
                   rf"$y=f(g(x))$ の $x={a}$ における微分係数を求めよ.", pick(v, cands),
                   hints=[CHAIN + ".", rf"$x={a}$ を代入すると $f'(g({a}))\,g'({a})$."],
                   solution=[rf"$f'(g({a}))\,g'({a})=f'({b})\cdot g'({a})={par(str(dfb))}\cdot{par(str(dga))}={v}$."],
                   meta=dict(kind="table", v=dfb * dga),
                   graph=dgraph(f"({fb})+({dfb})*({ge}-{b})+0.3*({ge}-{b})**2", f"({dga})*(({dfb})+0.6*({ge}-{b}))", (a - 2, a + 2), a))


# ------------------------------------------------------------
# 2. 対数関数の性質
# ------------------------------------------------------------
def g_logabs(rng):
    if rng.random() < 0.5:
        a, b = nz(rng, -5, 5, (0, 1)), nz(rng, -7, 7)
        u, e = lin_tex([(a, "x")], b), f"(({a})*x+({b}))"

        def fr(n):
            return ("-" if n < 0 else "") + rf"\dfrac{{{abs(n)}}}{{{u}}}"
        ok, y = fr(a), rf"\log|{u}|"
        wrong = [(fr(1), rf"内側の微分 ${a}$ をかけ忘れていないか."), (fr(-a), "符号を確かめよう."), (rf"\dfrac{{{a}}}{{|{u}|}}", "導関数には絶対値記号は付かない."), (rf"{co(a)}\log|{u}|", r"$(\log|u|)'=\dfrac1u$.")]
        d, du, rg = f"({a})/{e}", str(a), (-b / a - 3, -b / a + 3)
    else:
        b, c = rng.choice([0, 0, 1, 2, 3]), rng.randint(3, 9)
        u, du, e = poly_tex([c, b, 1], "x"), lin_tex([(2, "x")], b), f"(x**2+{b}*x+{c})"
        ok, y = rf"\dfrac{{{du}}}{{{u}}}", rf"\log({u})"
        wrong = [(rf"\dfrac{{1}}{{{u}}}", rf"内側の微分 $({u})'={du}$ をかけ忘れていないか."), (rf"\dfrac{{1}}{{{du}}}", r"$(\log u)'=\dfrac1u\cdot u'$. $u'$ は分子にくる."), (rf"-\dfrac{{{du}}}{{{u}}}", "符号を確かめよう.")]
        d, rg = f"(2*x+{b})/{e}", (-6, 6)
    f = f"log(Abs{e})"
    return Problem("log|f(x)| の微分", "基本", rf"関数 $y={y}$ を微分せよ.", four("y'=" + ok, Y(wrong)),
                   hints=[r"$(\log|f(x)|)'=\dfrac{f'(x)}{f(x)}$.", rf"$({u})'={du}$."], solution=[rf"$y'=\dfrac{{({u})'}}{{{u}}}={ok}$."],
                   meta=dict(kind="deriv", f=f), graph=dgraph(f, d, rg, float(rg[0] + 4.5)))


def term(k, a, first=False):
    """k/(x-a)"""
    s = "-" if k < 0 else "" if first else "+"
    return s + rf"\dfrac{{{abs(k)}}}{{{lin_tex([(1, 'x')], -a)}}}"


def g_logsplit(rng):
    a, b = rng.sample([z for z in range(-5, 6)], 2)
    m, n, s = rng.randint(1, 5), rng.randint(1, 5), rng.choice([1, -1])
    if m == n == 1:
        raise Retry

    def pw(z, k):
        t = "x" if z == 0 else f"({lin_tex([(1, 'x')], -z)})"
        return t + ("" if k == 1 else f"^{k}")

    def lone(z, k):
        return pw(z, k) if k > 1 else lin_tex([(1, "x")], -z)
    y = rf"\log|{pw(a, m)}{pw(b, n)}|" if s > 0 else rf"\log\left|\dfrac{{{lone(a, m)}}}{{{lone(b, n)}}}\right|"
    ok = term(m, a, True) + term(s * n, b)
    wrong = [(term(1, a, True) + term(s, b), "指数は, 対数の性質で前に出て係数になる."), (term(m, a, True) + term(-s * n, b), "積は和に, 商は差になる."),
             (term(n, a, True) + term(s * m, b), "指数がどちらの因数のものかを確かめよう."), (term(-m, a, True) + term(s * n, b), "符号を確かめよう.")]

    def la(z):
        return rf"\log|{lin_tex([(1, 'x')], -z)}|"
    f = f"{m}*log(Abs(x-({a})))+({s * n})*log(Abs(x-({b})))"
    return Problem("対数の性質で分解して微分", "基本", rf"関数 $y={y}$ を微分せよ.", four("y'=" + ok, Y(wrong)),
                   hints=["先に対数の性質で和や差に分解する.", r"$(\log|x-a|)'=\dfrac{1}{x-a}$."],
                   solution=[rf"$y={co(m)}{la(a)}{'+' if s > 0 else '-'}{co(n)}{la(b)}$ より, $$y'={ok}$$"],
                   meta=dict(kind="deriv", f=f), graph=dgraph(f, f"{m}/(x-({a}))+({s * n})/(x-({b}))", (min(a, b) - 3, max(a, b) + 3), max(a, b) + 1))


def g_logcomp(rng):
    k, c = rng.randint(1, 5), rng.randint(1, 9)
    K, n = kx(k), rng.randint(2, 4)
    r = rf"\sqrt{{x^2+{c}}}"
    y, ok, wrong, mid, f, d, rg = rng.choice([
        (rf"\log|\sin {K}|", rf"\dfrac{{{k}}}{{\tan {K}}}", [(rf"{co(k)}\tan {K}", r"$\dfrac{\cos u}{\sin u}=\dfrac{1}{\tan u}$."), (rf"-\dfrac{{{k}}}{{\tan {K}}}", r"$(\sin u)'=\cos u$ に負の符号は付かない."),
                                                            (rf"\dfrac{{1}}{{\sin {K}}}", r"$(\sin u)'$ をかけ忘れていないか.")],
         rf"\dfrac{{{co(k)}\cos {K}}}{{\sin {K}}}", f"log(Abs(sin({k}*x)))", f"{k}/tan({k}*x)", (0, 6.2 / k)),
        (rf"\log|\cos {K}|", rf"-{co(k)}\tan {K}", [(rf"{co(k)}\tan {K}", r"$(\cos u)'=-\sin u$ の符号を確かめよう."), (rf"-\dfrac{{{k}}}{{\tan {K}}}", r"$\dfrac{\sin u}{\cos u}=\tan u$."),
                                                    (rf"\dfrac{{1}}{{\cos {K}}}", r"$(\cos u)'$ をかけ忘れていないか.")],
         rf"\dfrac{{-{co(k)}\sin {K}}}{{\cos {K}}}", f"log(Abs(cos({k}*x)))", f"-{k}*tan({k}*x)", (-1.55 / k, 1.55 / k)),
        (rf"\log\left(x+{r}\right)", rf"\dfrac{{1}}{{{r}}}", [(rf"\dfrac{{1}}{{x+{r}}}", rf"内側の微分 $1+\dfrac{{x}}{{{r}}}$ をかけ忘れていないか."), (rf"\dfrac{{x}}{{{r}}}", "分子を通分して, 約分を確かめよう."),
                                                              (rf"\dfrac{{1}}{{2{r}}}", r"$(\sqrt u)'=\dfrac{u'}{2\sqrt u}$ の $u'$ を確かめよう.")],
         rf"\dfrac{{1}}{{x+{r}}}\left(1+\dfrac{{x}}{{{r}}}\right)=\dfrac{{1}}{{x+{r}}}\cdot\dfrac{{{r}+x}}{{{r}}}", f"log(x+sqrt(x**2+{c}))", f"1/sqrt(x**2+{c})", (-4, 4)),
        (rf"(\log x)^{n}", rf"\dfrac{{{n}(\log x){'' if n == 2 else '^' + str(n - 1)}}}{{x}}", [(rf"{n}(\log x){'' if n == 2 else '^' + str(n - 1)}", r"$(\log x)'=\dfrac1x$ をかけ忘れていないか."),
                                                                                         (rf"\dfrac{{{n}}}{{x}}", rf"それは $\log x^{n}={n}\log x$ の導関数. $(\log x)^{n}$ とは違う."), (rf"\dfrac{{(\log x){'' if n == 2 else '^' + str(n - 1)}}}{{x}}", rf"指数 ${n}$ を前にかける.")],
         rf"{n}(\log x){'' if n == 2 else '^' + str(n - 1)}\cdot\dfrac1x", f"log(x)**{n}", f"{n}*log(x)**{n - 1}/x", (0, 5)),
    ])
    return Problem("いろいろな対数関数の微分", "標準", rf"関数 $y={y}$ を微分せよ.", four("y'=" + ok, Y(wrong)),
                   hints=[CHAIN + ".", "外側の関数が何かを確かめてから微分する."], solution=[rf"$$y'={mid}$$", rf"よって $y'={ok}$."],
                   meta=dict(kind="deriv", f=f), graph=dgraph(f, d, rg, 0.5))


def g_logdiff(rng):
    a, b = rng.sample([-4, -3, -2, -1, 1, 2, 3, 4], 2)
    p, m, n = rng.randint(1, 4), rng.randint(2, 4), rng.randint(2, 4)
    num = ("x" if p == 1 else f"x^{p}") + f"{fac(a)}^{m}"
    y = rf"\dfrac{{{num}}}{{{fac(b)}^{n}}}"

    def s(p, m, n):
        return "y'=y" + rf"\left({term(p, 0, True)}{term(m, a)}{term(-n, b)}\right)"
    f = f"x**{p}*(x-({a}))**{m}/(x-({b}))**{n}"
    return Problem("対数微分法(積と商)", "標準", rf"関数 $y={y}$ を対数微分法で微分すると, $y'$ は次のどれになるか.",
                   four(s(p, m, n), [(s(p, m, -n), "分母の因数は, 対数をとると引き算になる."), (s(1, 1, 1), "指数は, 対数をとると前に出て係数になる."),
                                     (s(p, m, n).replace("y'=y", "y'="), r"左辺は $(\log|y|)'=\dfrac{y'}{y}$. 最後に $y$ をかける."), (s(p, n, m), "指数がどの因数のものかを確かめよう.")]),
                   hints=[r"両辺の絶対値の対数をとってから微分する.", r"$(\log|y|)'=\dfrac{y'}{y}$."],
                   solution=[rf"$\log|y|={co(p)}\log|x|+{m}\log|{lin_tex([(1, 'x')], -a)}|-{n}\log|{lin_tex([(1, 'x')], -b)}|$.",
                             rf"両辺を微分して $$\dfrac{{y'}}{{y}}={term(p, 0, True)}{term(m, a)}{term(-n, b)}$$", "両辺に $y$ をかければよい."],
                   meta=dict(kind="logdiff", f=f), graph=near_t(dgraph(f, f"{f}*({p}/x+{m}/(x-({a}))-{n}/(x-({b})))", (b - 3, b + 3), b + 1.5)))


def g_xx(rng):
    k = rng.randint(1, 4)
    K = kx(k)
    # (指数, y'/y, 誤答で使う指数の微分, 式)
    ex, dy, dex, e, d = rng.choice([
        (K, rf"{co(k)}\log x+{k}", str(k), f"({k}*x)", f"({k}*log(x)+{k})"),
        (r"\sin x", r"\cos x\log x+\dfrac{\sin x}{x}", r"\cos x", "sin(x)", "(cos(x)*log(x)+sin(x)/x)"),
        (r"\cos x", r"-\sin x\log x+\dfrac{\cos x}{x}", r"(-\sin x)", "cos(x)", "(-sin(x)*log(x)+cos(x)/x)"),
        ("x^2", r"2x\log x+x", "2x", "(x**2)", "(2*x*log(x)+x)"),
        (r"\frac1x", r"\dfrac{1-\log x}{x^2}", r"\left(-\dfrac{1}{x^2}\right)", "(1/x)", "((1-log(x))/x**2)"),
    ])
    X = rf"x^{{{ex}}}"
    ok = rf"{X}\left({dy}\right)"
    E = {r"\frac1x": r"\dfrac1x"}.get(ex, ex)
    wrong = [(rf"{E}\cdot x^{{{ex}-1}}", "$(x^n)'=nx^{n-1}$ は, 指数が定数のときの公式."), (rf"{X}\log x" if dex == "1" else rf"{X}\cdot {dex}\log x", r"底も変数なので, $(a^u)'=a^u\log a\cdot u'$ も使えない."),
             (dy, r"左辺は $(\log y)'=\dfrac{y'}{y}$. 最後に $y$ をかける.")]
    f = f"x**{e}"
    return Problem("x の f(x) 乗の微分", "標準", rf"関数 $y={X}$ $(x>0)$ を微分せよ.", four("y'=" + ok, Y(wrong)),
                   hints=["底も指数も変数なので, 両辺の対数をとる.", rf"$\log y={E}\log x$ を微分する."],
                   solution=[rf"$\log y={E}\log x$ の両辺を微分して $$\dfrac{{y'}}{{y}}={dy}$$", rf"よって $y'={ok}$."],
                   meta=dict(kind="deriv", f=f), graph=dgraph(f, f"{f}*{d}", (0, 1.6) if ex in (K, "x^2") else (0, 6)))


# ------------------------------------------------------------
# 3. 逆関数
# ------------------------------------------------------------
def inv_graph(f, d, p, r):
    return dict(kind="inverse", e=f, d=d, t=p, r=r)


def g_invval(rng):
    a, b, p = rng.randint(1, 5), rng.randint(-4, 4), rng.choice([-2, -1, 0, 1, 1, 2, 2])
    q = p ** 3 + a * p + b
    m = 3 * p * p + a
    dq = 3 * q * q + a
    v = F(1, m)
    if m == 1:
        raise Retry
    f = poly_tex([b, a, 0, 1], "x")
    cands = [(F(m), "逆数をとるのを忘れていないか."), (F(1, dq), rf"$f'$ に代入するのは $x={q}$ ではなく, $g({q})$ の値."), (-v, "逆関数の導関数は逆数. 負の符号は付かない."), (F(p) if p else F(1, a + 1), rf"それは $g({q})$ の値." if p else "計算を確かめよう."),
             (F(1, q) if q else v + 1, "$f(x)$ の逆数の値ではない." if q else "計算を確かめよう."), (F(dq), "逆数をとるのを忘れていないか.")]
    return Problem("逆関数の微分係数", "基本", rf"関数 $f(x)={f}$ の逆関数を $g(x)$ とするとき, $g'({q})$ の値を求めよ.", pick(v, cands),
                   hints=[rf"まず $g({q})$ を求める. $f(x)={q}$ となる $x$ は $x={p}$.", rf"$g'({q})=\dfrac{{1}}{{f'(g({q}))}}$."],
                   solution=[rf"$f({p})={q}$ なので $g({q})={p}$.", rf"$f'(x)=3x^2+{a}$ より $g'({q})=\dfrac{{1}}{{f'({p})}}={tex_fr(v)}$."],
                   meta=dict(kind="inv", f=f"x**3+{a}*x+({b})", p=p, q=q), graph=inv_graph(f"x**3+{a}*x+({b})", f"3*x**2+{a}", p, max(4, abs(q) + 2, abs(p) + 2)))


def g_invdy(rng):
    a, b = rng.randint(1, 4), rng.randint(1, 6)
    A = co(a)
    x, dx, cond, bad, e, d = rng.choice([
        (f"{A}y^2+{co(b)}y", f"{2 * a}y+{b}", "$(y>0)$", f"{A}y+{b}", f"{a}*x**2+{b}*x", f"{2 * a}*x+{b}"),
        (f"{A}y^3+{co(b)}y", f"{3 * a}y^2+{b}", "", f"{A}y^2+{b}", f"{a}*x**3+{b}*x", f"{3 * a}*x**2+{b}"),
        (rf"e^{{{A}y}}+{co(b)}y", rf"{A}e^{{{A}y}}+{b}", "", rf"e^{{{A}y}}+{b}" if a > 1 else rf"ye^{{y-1}}+{b}", f"exp({a}*x)+{b}*x", f"{a}*exp({a}*x)+{b}"),
        (rf"{co(b)}y+\log y", rf"{b}+\dfrac1y", "$(y>0)$", rf"{b}y+\dfrac1y", f"{b}*x+log(x)", f"{b}+1/x"),
    ])
    top, bot = ("y", f"{co(b)}y+1") if "log" in x else ("1", dx)
    ok = rf"\dfrac{{{top}}}{{{bot}}}"
    wrong = [(dx, r"それは $\dfrac{dx}{dy}$. 逆数をとる."), (rf"-\dfrac{{{top}}}{{{bot}}}", "逆数をとるだけで, 負の符号は付かない."), (rf"\dfrac{{1}}{{{bad}}}", r"$\dfrac{dx}{dy}$ の計算を確かめよう."), (rf"\dfrac{{1}}{{{x}}}", "$x$ の逆数ではなく, $y$ で微分してから逆数をとる.")]
    L = r"\dfrac{dy}{dx}="
    return Problem("dy/dx を y の式で表す", "基本", rf"$x={x}$ {cond} のとき, $\dfrac{{dy}}{{dx}}$ を $y$ の式で表せ.".replace("$  の", "$ の"), four(L + ok, [(L + t, w) for t, w in wrong]),
                   hints=[r"$\dfrac{dy}{dx}=\dfrac{1}{\dfrac{dx}{dy}}$.", "$x$ を $y$ の関数とみて, $y$ で微分する."],
                   solution=[rf"$\dfrac{{dx}}{{dy}}={dx}$ なので, $$\dfrac{{dy}}{{dx}}=\dfrac{{1}}{{{dx}}}" + (f"={ok}" if top == "y" else "") + "$$"],
                   meta=dict(kind="invdy", f=e), graph=inv_graph(e, d, 0.5, 5))


def g_invprod(rng):
    a, b, m = rng.randint(1, 5), rng.randint(1, 5), nz(rng, -4, 5, (0, 1, -1))
    if a == b:
        raise Retry
    kind = rng.choice(["xg", "g2", "g/x"])
    gp = F(1, m)
    if kind == "xg":
        v, h, how = a + b * gp, "xg(x)", rf"$\{{xg(x)\}}'=g(x)+xg'(x)$"
        cal = rf"g({b})+{b}g'({b})={a}+{b}\cdot{pf(gp)}"
        cands = [(a + F(b) * m, rf"$g'({b})$ は $f'({a})$ の逆数."), (gp, "積の導関数の公式を使う."), (b + a * gp, rf"$g({b})$ の値は ${a}$."), (F(a), "$xg'(x)$ の項を忘れていないか."), (a - b * gp, "積の導関数は足し算.")]
    elif kind == "g2":
        v, h, how = 2 * a * gp, r"\{g(x)\}^2", rf"$[\{{g(x)\}}^2]'=2g(x)g'(x)$"
        cal = rf"2g({b})g'({b})=2\cdot {a}\cdot{pf(gp)}"
        cands = [(F(2 * a * m), rf"$g'({b})$ は $f'({a})$ の逆数."), (F(2 * a), rf"$g'({b})$ をかけ忘れていないか."), (2 * b * gp, rf"$g({b})$ の値は ${a}$."), (gp * gp, "2乗の微分は, 微分の2乗ではない."), (-v, "符号を確かめよう.")]
    else:
        v, h, how = (gp * b - a) / F(b * b), r"\dfrac{g(x)}{x}", r"$\left\{\dfrac{g(x)}{x}\right\}'=\dfrac{g'(x)x-g(x)}{x^2}$"
        cal = rf"\dfrac{{g'({b})\cdot {b}-g({b})}}{{{b}^2}}=\dfrac{{{tex_fr(gp * b)}-{a}}}{{{b * b}}}"
        cands = [((F(m) * b - a) / F(b * b), rf"$g'({b})$ は $f'({a})$ の逆数."), (-v, "商の分子は $f'g-fg'$. 引く順番を確かめよう."), (gp, "商の導関数の公式を使う."), ((gp * b + a) / F(b * b), "商の分子は引き算."), (gp * b - a, "分母の2乗を忘れていないか.")]
        if v == 0:
            raise Retry
    f = f"{b}+({m})*(x-{a})"
    G = f"({a}+(x-{b})/({m}))"
    hx, hd = {"xg": (f"x*{G}", f"{G}+x/({m})"), "g2": (f"{G}**2", f"2*{G}/({m})"), "g/x": (f"{G}/x", f"(x/({m})-{G})/x**2")}[kind]
    return Problem("逆関数を含む関数の微分係数", "標準",
                   rf"つねに{'増加' if m > 0 else '減少'}する微分可能な関数 $f(x)$ が $f({a})={b}$, $f'({a})={m}$ を満たす. $f(x)$ の逆関数を $g(x)$ とするとき, $h(x)={h}$ の $x={b}$ における微分係数を求めよ.",
                   pick(v, cands), hints=[rf"$f({a})={b}$ より $g({b})={a}$.", rf"$g'({b})=\dfrac{{1}}{{f'({a})}}$. {how}."],
                   solution=[rf"$g({b})={a}$, $g'({b})=\dfrac{{1}}{{f'({a})}}={tex_fr(gp)}$.", rf"{how} より $$h'({b})={cal}={tex_fr(v)}$$"],
                   meta=dict(kind="value", f=hx, at=str(b)), graph=dgraph(hx, hd, (b - 0.9, b + 3) if kind == "g/x" else (b - 3, b + 3), b))


REGISTRY_CHAIN = [
    ProblemType("ch_linpow", "(ax+b)^n の微分", "基本", g_linpow),
    ProblemType("ch_lin", "f(ax+b) の微分", "基本", g_lin),
    ProblemType("ch_quad", "(2次式)^n の微分", "基本", g_quadpow),
    ProblemType("ch_expq", "指数が整式の指数関数の微分", "基本", g_expq),
    ProblemType("ch_sqrt", "根号を含む関数の微分", "標準", g_sqrt),
    ProblemType("ch_trig", "三角関数の累乗の微分", "標準", g_trigpow),
    ProblemType("ch_prod", "指数関数との積の微分", "標準", g_expprod),
    ProblemType("ch_table", "値だけから求める合成関数の微分係数", "標準", g_table),
]
REGISTRY_LOG = [
    ProblemType("lg_abs", "log|f(x)| の微分", "基本", g_logabs),
    ProblemType("lg_split", "対数の性質で分解して微分", "基本", g_logsplit),
    ProblemType("lg_comp", "いろいろな対数関数の微分", "標準", g_logcomp),
    ProblemType("lg_diff", "対数微分法(積と商)", "標準", g_logdiff),
    ProblemType("lg_xx", "x の f(x) 乗の微分", "標準", g_xx),
]
REGISTRY_INV = [
    ProblemType("iv_val", "逆関数の微分係数", "基本", g_invval),
    ProblemType("iv_dy", "dy/dx を y の式で表す", "基本", g_invdy),
    ProblemType("iv_prod", "逆関数を含む関数の微分係数", "標準", g_invprod),
]


def tab_chain():
    render("chain", REGISTRY_CHAIN, "合成関数の導関数", IIA)


def tab_log():
    render("logdiff", REGISTRY_LOG, "対数関数の性質を用いた微分法", IIA)


def tab_inv():
    render("inverse", REGISTRY_INV, "逆関数の導関数", IIA)
