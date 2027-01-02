"""数学IIIB 2章, 数学IV 3章 の補章の演習

REGISTRY_SP2 (IIIB 1節) 基本:極座標で表す　標準:連続になる値
REGISTRY_SP3 (IIIB 2節) 基本:z_xx + z_yy / 2次までの近似式　標準:極座標と偏導関数 / 剰余項 / 2次式の符号
REGISTRY_SP4 (IV 2節)   基本:r と θ の範囲　標準:原点を通る円での2重積分 / 円柱で切り取った立体
Choice.value は検算用の式(r, t(= θ), x, y, v(= 剰余項の θ))。graph は worksheet.py の ray, surf, polar。
"""
from fractions import Fraction

from topics.courses import IIIB, IV
from topics.ex_core import Choice, Problem, ProblemType, Retry, lin_tex, render, tex_fr
from topics.ex_dbl1 import dbl, num
from topics.ex_invtrig import pi_tex
from topics.ex_ode1 import co1, mk
from topics.ex_part1 import ptex, pval, sgn, surf

F = Fraction
TH = r"\theta"
POL = "$x=r\\cos\\theta,\\ y=r\\sin\\theta$ とする."
D0 = "$(x,\\ y)\\neq(0,\\ 0)$"


def rn(n):
    return "" if n == 0 else "r" if n == 1 else f"r^{n}"


# ------------------------------------------------------------
# 関数の連続性
# ------------------------------------------------------------
def cs(i, j):
    """cos^i θ sin^j θ"""
    p = lambda f, n: "" if n == 0 else rf"\{f}{'' if n == 1 else '^' + str(n)}\theta"       # noqa: E731
    return p("cos", i) + p("sin", j)


def g_ang(rng):
    i, j = rng.choice([(1, 1), (2, 1), (1, 2), (3, 0), (2, 2), (3, 1), (1, 3), (0, 3), (4, 0), (2, 0), (0, 2)])
    c = rng.choice([1, 2, 3, -1, -2])
    m = i + j - 2
    Z = lambda k, a, b: (f"{co1(c)}{rn(k)}{cs(a, b)}", f"({c})*r**{k}*cos(t)**{a}*sin(t)**{b}")                       # noqa: E731
    q = i + j
    bad = [(Z(q, i, j), "分母 $x^2+y^2=r^2$ で割るのを忘れていないか."), (Z(q - 1, i, j), "分母は $r$ ではなく $r^2$ である.")]
    if i != j:
        bad.append((Z(m, j, i), "$x=r\\cos\\theta,\\ y=r\\sin\\theta$ で, $\\cos$ と $\\sin$ が入れかわっていないか."))
    if i and j:
        bad.append((Z(m, 1, 1) if (i, j) != (1, 1) else Z(0, 1, 0), "$\\cos\\theta,\\ \\sin\\theta$ の指数を確かめよう."))
    bad.append((Z(m + 2 if m == 0 else 0, i, j) if m else Z(1, i, j), "$r$ の指数を確かめよう."))
    bad.append((Z(m, i + 1, j), "$\\cos\\theta,\\ \\sin\\theta$ の指数を確かめよう."))
    f = {(i, j): c}
    lim = "$r\\to 0$ のとき $0$ に近づくので, 極限値は $0$ である." if m else "$r$ を含まず, $\\theta$ によって値が変わるので, $(x,\\ y)\\to(0,\\ 0)$ の極限は存在しない."
    return mk("極座標で表す", "基本", f"{POL} $\\dfrac{{{ptex(f)}}}{{x^2+y^2}}$ を $r,\\ \\theta$ で表せ. ただし $r>0$ とする.", Z(m, i, j), bad, ["$x^2+y^2=r^2$ である.", "分子の $r$ の指数をまとめる."],
              [f"分子は ${co1(c)}r^{q}{cs(i, j)}$, 分母は $r^2$.", f"約分して ${Z(m, i, j)[0]}$. {lim}"], dict(kind="ang", f=f"({pval(f)})/(x**2+y**2)"), dict(kind="ray", e=f"({pval(f)})/(x**2+y**2)"))


def g_cval(rng):
    k = rng.choice(["zero", "con", "con", "no", "no", "fac"])
    a, b = rng.sample([1, 2, 3, 4, 5, -1, -2, -3], 2)
    c3 = rng.choice([(3, 0), (2, 1), (1, 2), (0, 3)])
    s = sgn(rng, 1, 2, 3)
    NO = (r"\text{どのように定めても連続にならない}", "-1e6")
    N = lambda z: (rf"f(0,\ 0)={z}", str(z))                                                # noqa: E731
    lead = "" if s < 0 else "+"
    th = f"{co1(s)}r{cs(*c3)}"
    if k == "zero":
        P, v = {c3: s, rng.choice([q for q in [(3, 0), (2, 1), (1, 2), (0, 3)] if q != c3]): a}, 0
        sol = ["極座標で表すと $r\\times(\\theta\\text{ の式})$ の形で, $r\\to 0$ のとき $\\theta$ によらず $0$ に近づく."]
    elif k == "con":
        P, v = {(2, 0): a, (0, 2): a, c3: s}, a
        sol = [f"極座標で表すと ${a}{lead}{th}$. $|{th}|\\leqq {co1(abs(s))}r\\to 0$ なので, 極限値は ${a}$."]
    elif k == "no":
        P, v = ({(2, 0): a, (0, 2): b}, None) if rng.random() < 0.6 else ({(1, 1): a, (0, 2): b}, None)
        t2 = f"$y=0$ に沿うと ${P.get((2, 0), 0)}$, $x=0$ に沿うと ${b}$"
        sol = [f"{t2} に近づくので, 極限値が存在しない."]
    else:
        P, v = {(3, 1): a, (1, 3): a}, 0
        sol = [f"分子は ${co1(a)}xy(x^2+y^2)$ なので, $f(x,\\ y)={co1(a)}xy\\to 0$."]
    f = rf"\dfrac{{{ptex(P)}}}{{x^2+y^2}}"
    pool = [(N(0), "極座標で表して, $r\\to 0$ としたときの値を確かめよう."), (N(a), "極座標で表して, $r\\to 0$ としたときの値を確かめよう."), (N(1), "分母と分子がともに $0$ になっても, 値が $1$ とは限らない."), (N(a + b), "極座標で表して, 極限値を求めよう."), (N(b), "$\\theta$ によって値が変わらないか確かめよう.")]
    if v is None:
        ok, bad = NO, pool
    else:
        ok, bad = N(v), [(NO, "$\\theta$ によらず, 1つの値に近づかないか確かめよう.")] + [z for z in pool if z[0][1] != str(v)]
    e = f"({pval(P)})/(x**2+y**2)"
    return mk("連続になる値", "標準", f"{D0} のとき $f(x,\\ y)={f}$ とする. $f(x,\\ y)$ が点 $(0,\\ 0)$ で連続になるように, $f(0,\\ 0)$ の値を定めよ.", ok, bad, ["$\\displaystyle\\lim_{(x,y)\\to(0,0)}f(x,\\ y)$ が存在すれば, その値を $f(0,\\ 0)$ とする.", "$x=r\\cos\\theta,\\ y=r\\sin\\theta$ とおき, $\\theta$ によらず1つの値に近づくかを調べる."],
              sol + ([f"よって $f(0,\\ 0)={v}$ とすれば連続になる."] if v is not None else ["よって, $f(0,\\ 0)$ をどのように定めても連続にならない."]), dict(kind="cont", f=e, v=v), dict(kind="ray", e=e))


# ------------------------------------------------------------
# 極座標と偏導関数
# ------------------------------------------------------------
def ang(f, m):
    return rf"\{f} {'' if m == 1 else m}\theta"


def g_lap(rng):
    n, m = rng.choice([1, 2, 3, 4, 5, -1, -2]), rng.choice([0, 0, 1, 2, 3])
    f = rng.choice(["cos", "sin"])
    t = (ang(f, m), f"{f}({m}*t)") if m else ("", "1")

    def Z(c, k):
        c = F(c)
        if c == 0:
            return "0", "0"
        if k >= 0:
            b = rn(k) + t[0]
            return (lin_tex([(c, b)]) if b else tex_fr(c)), f"({c})*r**{k}*{t[1]}"
        d = "r" if k == -1 else f"r^{-k}"
        return rf"{'-' if c < 0 else ''}\dfrac{{{'' if abs(c) == 1 and t[0] else abs(c)}{t[0]}}}{{{d}}}", f"({c})*r**({k})*{t[1]}"
    z = Z(1, n)
    ok = Z(n * n - m * m, n - 2)
    bad = [(Z(n * (n - 1) - m * m, n - 2), "$\\dfrac1r\\dfrac{\\partial z}{\\partial r}$ の項を忘れていないか."), (Z(n * (n - 1), n - 2), "$\\dfrac{\\partial^2z}{\\partial r^2}$ だけでは足りない."), (Z(n * n + m * m, n - 2), "$\\theta$ で2回偏微分したときの符号を確かめよう."), (Z(n * n, n - 2), "$\\dfrac{1}{r^2}\\dfrac{\\partial^2z}{\\partial\\theta^2}$ の項を忘れていないか."), (Z(n * n - m * m or n, n), "$r$ の指数を確かめよう."), (Z(2 * n * n - m * m, n - 2), "$\\dfrac1r\\dfrac{\\partial z}{\\partial r}$ を計算しなおそう."), (Z(n, n - 2), "$\\dfrac{\\partial^2z}{\\partial r^2}$ の項を確かめよう.")]
    return mk("z_xx + z_yy を極座標で計算する", "基本", f"{POL} $z={z[0]}$ のとき, $\\dfrac{{\\partial^2z}}{{\\partial x^2}}+\\dfrac{{\\partial^2z}}{{\\partial y^2}}$ を $r{',' + chr(92) + ' ' + chr(92) + 'theta' if m else ''}$ の式で表せ.", ok, bad,
              ["$z_{xx}+z_{yy}=z_{rr}+\\dfrac1rz_r+\\dfrac{1}{r^2}z_{\\theta\\theta}$ を用いる."],
              [f"$z_{{rr}}={Z(n * (n - 1), n - 2)[0]},\\ \\dfrac1rz_r={Z(n, n - 2)[0]},\\ \\dfrac{{1}}{{r^2}}z_{{\\theta\\theta}}={Z(-m * m, n - 2)[0]}$.", f"たすと ${ok[0]}$."], dict(kind="lap", z=z[1]))


def g_norm(rng):
    """z_x² + z_y² = z_r² + z_θ²/r²"""
    k = rng.choice(["pow", "pow", "sum", "log", "har"])
    n, a = rng.choice([1, 2, 3, 4]), rng.choice([1, 2, 3, 4, 5])
    q = lambda c, p: (f"{co1(c)}{rn(p)}" if p else str(c), f"({c})*r**{p}")                                         # noqa: E731
    if k == "pow":
        z, zv, zr, zt = q(a, n)[0], q(a, n)[1], q(a * n, n - 1)[0], "0"
        ok = q((a * n) ** 2, 2 * n - 2)
        bad = [(q(a * n, n - 1), "2乗するのを忘れていないか."), (q(a * n * n, 2 * n - 2), "係数も2乗する."), (q((a * n) ** 2, n - 1) if n > 1 else q(2 * a * a, 0), "$r^{n-1}$ の2乗は $r^{2n-2}$ である." if n > 1 else "計算を確かめよう."), (q(a * a * n * n, 2 * n), "$z$ を $r$ で偏微分すると, 指数が $1$ 下がる."), (q((a * n) ** 2 + a * a, 2 * n - 2), "$z$ は $\\theta$ を含まないので, $z_\\theta=0$ である.")]
    elif k == "sum":
        z, zv, zr, zt = rf"r^2+{co1(a)}\theta", f"r**2+{a}*t", "2r", str(a)
        A = a * a
        ok = (rf"4r^2+\dfrac{{{A}}}{{r^2}}", f"4*r**2+{A}/r**2")
        bad = [((f"4r^2+{A}", f"4*r**2+{A}"), "$\\left(\\dfrac{\\partial z}{\\partial\\theta}\\right)^2$ には $\\dfrac{1}{r^2}$ をかける."), ((rf"4r^2+\dfrac{{{A}}}{{r}}", f"4*r**2+{A}/r"), "$\\dfrac1rz_\\theta$ の2乗なので, 分母は $r^2$ である."), (("4r^2", "4*r**2"), "$\\theta$ による変化の分を忘れていないか."), ((rf"2r+\dfrac{{{a}}}{{r}}", f"2*r+{a}/r"), "それぞれを2乗してからたす.")]
    elif k == "log":
        z, zv, zr, zt = rf"{co1(a)}\log r", f"{a}*log(r)", rf"\dfrac{{{a}}}{{r}}", "0"
        A = a * a
        ok = (rf"\dfrac{{{A}}}{{r^2}}", f"{A}/r**2")
        bad = [((rf"\dfrac{{{a}}}{{r}}", f"{a}/r"), "2乗するのを忘れていないか."), ((rf"\dfrac{{{a}}}{{r^2}}", f"{a}/r**2"), "係数も2乗する."), ((rf"-\dfrac{{{a}}}{{r^2}}", f"-{a}/r**2"), "これは第2次偏導関数 $z_{rr}$ である."), ((rf"\dfrac{{{A}}}{{r^4}}", f"{A}/r**4"), "$\\dfrac1r$ の2乗は $\\dfrac{1}{r^2}$ である."), ((rf"{A}(\log r)^2", f"{A}*log(r)**2"), "$z$ の2乗ではない.")]
    else:
        n = max(n, 2)
        f = rng.choice(["cos", "sin"])
        h = "sin" if f == "cos" else "cos"
        z, zv = rf"r^{n}{ang(f, n)}", f"r**{n}*{f}({n}*t)"
        zr, zt = rf"{n}{rn(n - 1)}{ang(f, n)}", rf"{'-' if f == 'cos' else ''}{n}r^{n}{ang(h, n)}"
        ok = q(n * n, 2 * n - 2)
        bad = [(q(n * n, 2 * n), "$\\dfrac{1}{r^2}$ をかけるのを忘れていないか."), ((rf"{n * n}r^{2 * n - 2}\{f}^2{n}\theta", f"{n * n}*r**{2 * n - 2}*{f}({n}*t)**2"), "$\\theta$ による変化の分を忘れていないか."), (q(2 * n * n, 2 * n - 2), "$\\cos^2\\theta+\\sin^2\\theta=1$ を使う."), (q(n, n - 1), "2乗するのを忘れていないか.")]
    return mk("極座標と偏導関数", "標準", f"{POL} $z={z}$ のとき, $\\left(\\dfrac{{\\partial z}}{{\\partial x}}\\right)^2+\\left(\\dfrac{{\\partial z}}{{\\partial y}}\\right)^2$ を $r$ の式で表せ.", ok, bad,
              ["$z_x^2+z_y^2=z_r^2+\\dfrac{1}{r^2}z_\\theta^2$ を用いる."], [f"$z_r={zr},\\ z_\\theta={zt}$.", f"$z_r^2+\\dfrac{{1}}{{r^2}}z_\\theta^2={ok[0]}$."], dict(kind="norm", z=zv))


# ------------------------------------------------------------
# テイラーの定理(2変数)
# ------------------------------------------------------------
TAY = {  # f(u) の TeX, 値, 1次・2次の係数, 2次の剰余項(u² にかかる部分)
    "exp": (lambda u: f"e^{{{u}}}", "exp({})", (1, 1, F(1, 2)), lambda u: (rf"\dfrac12({u})^2e^{{\theta({u})}}", "(({0})**2)/2*exp(v*({0}))")),
    "log": (lambda u: rf"\log(1+{u})", "log(1+{})", (0, 1, F(-1, 2)), lambda u: (rf"-\dfrac{{({u})^2}}{{2\{{1+\theta({u})\}}^2}}", "-(({0})**2)/2/(1+v*({0}))**2")),
    "inv": (lambda u: rf"\dfrac{{1}}{{1+{u}}}", "1/(1+{})", (1, -1, 1), lambda u: (rf"\dfrac{{({u})^2}}{{\{{1+\theta({u})\}}^3}}", "(({0})**2)/(1+v*({0}))**3")),
    "rt": (lambda u: rf"\sqrt{{1+{u}}}", "sqrt(1+{})", (1, F(1, 2), F(-1, 8)), None),
    "sin": (lambda u: rf"\sin({u})", "sin({})", (0, 1, 0), lambda u: (rf"-\dfrac12({u})^2\sin\{{\theta({u})\}}", "-(({0})**2)/2*sin(v*({0}))")),
    "cos": (lambda u: rf"\cos({u})", "cos({})", (1, 0, F(-1, 2)), None),
}


def quadp(c, a, b):
    """c0 + c1 u + c2 u² (u = ax + by)"""
    P = {(0, 0): c[0], (1, 0): c[1] * a, (0, 1): c[1] * b, (2, 0): c[2] * a * a, (1, 1): 2 * c[2] * a * b, (0, 2): c[2] * b * b}
    return {k: v for k, v in P.items() if v}


def ptex2(P):
    """次数の低い順"""
    T = lambda Q: ptex(Q) if Q else ""                                                      # noqa: E731
    s = ""
    for d in range(3):
        t = T({k: v for k, v in P.items() if sum(k) == d})
        s += t if not s or not t or t.startswith("-") else "+" + t
    return s or "0"


def g_tay2(rng):
    k = rng.choice(["exp", "log", "inv", "rt", "cos"])
    a, b = rng.choice([1, 2, 3]), sgn(rng, 1, 2, 3)
    if k == "rt":
        a, b = rng.choice([1, 2, 4]), sgn(rng, 1, 2, 4)
    u = {(1, 0): a, (0, 1): b}
    ut, uv = ptex(u), pval(u)
    c = TAY[k][2]
    P = quadp(c, a, b)
    Z = lambda Q: (ptex2(Q), pval(Q))                                                       # noqa: E731
    w = lambda d: {q: v for q, v in d.items() if v}                                          # noqa: E731
    h = w({**P, (1, 1): P[1, 1] / F(2)})
    n2 = w({q: v * (2 if sum(q) == 2 else 1) for q, v in P.items()})
    no = w({**P, (1, 1): 0})
    fl = w({q: v * (-1 if sum(q) == 2 else 1) for q, v in P.items()})
    bad = [(Z(h), "$xy$ の係数は, $\\dfrac12\\cdot 2f_{xy}=f_{xy}$ である."), (Z(n2), "2次の項には $\\dfrac12$ をかける."), (Z(no), "$xy$ の項を忘れていないか."), (Z(fl), "2次の項の符号を確かめよう."), (Z({**P, (0, 0): c[0] + 1}), "$f(0,\\ 0)$ の値を確かめよう.")]
    rng.shuffle(bad)
    f, fe = TAY[k][0](ut), TAY[k][1].format(uv)
    return mk("2次までの近似式", "基本", f"関数 $f(x,\\ y)={f}$ の, 原点における2次までの近似式を求めよ.", Z(P), bad, ["$f(0,\\ 0)+xf_x+yf_y+\\dfrac12(x^2f_{xx}+2xyf_{xy}+y^2f_{yy})$ で, 偏導関数は原点での値である.", f"$u={ut}$ とおいて, 1変数の近似式を使ってもよい."],
              [f"原点で $f_x={tex_fr(c[1] * a)},\\ f_y={tex_fr(c[1] * b)},\\ f_{{xx}}={tex_fr(2 * c[2] * a * a)},\\ f_{{xy}}={tex_fr(2 * c[2] * a * b)},\\ f_{{yy}}={tex_fr(2 * c[2] * b * b)}$.", f"近似式は ${ptex2(P)}$."], dict(kind="tay2", f=fe), surf(fe, 1.0 if k in ("exp", "cos") else round(0.9 / (a + abs(b)), 2), (0, 0), plane=True))


def g_rem2(rng):
    k = rng.choice(["exp", "log", "inv", "sin"])
    a, b = rng.choice([1, 2, 3]), sgn(rng, 1, 2, 3)
    u = {(1, 0): a, (0, 1): b}
    ut, uv = ptex(u), pval(u)
    R = TAY[k][3](ut)
    Z = lambda z: ("R_2=" + z[0], z[1].format(uv))                                           # noqa: E731
    U = f"({ut})"
    if k == "exp":
        bad = [((rf"{U}^2e^{{\theta{U}}}", "(({0})**2)*exp(v*({0}))"), "$2!$ で割るのを忘れていないか."), ((rf"\dfrac12{U}^2", "(({0})**2)/2"), "第2次偏導関数は, 原点ではなく点 $(\\theta x,\\ \\theta y)$ で考える."), ((rf"\dfrac12{U}^2e^{{{ut}}}", "(({0})**2)/2*exp({0})"), "第2次偏導関数は, 点 $(\\theta x,\\ \\theta y)$ で考える."), ((rf"{U}e^{{\theta{U}}}", "({0})*exp(v*({0}))"), "これは $R_1$ である.")]
    elif k == "log":
        d = rf"\{{1+\theta{U}\}}"
        bad = [((rf"\dfrac{{{U}^2}}{{2{d}^2}}", "(({0})**2)/2/(1+v*({0}))**2"), "第2次偏導関数の符号を確かめよう."), ((rf"-\dfrac{{{U}^2}}{{{d}^2}}", "-(({0})**2)/(1+v*({0}))**2"), "$2!$ で割るのを忘れていないか."), ((rf"-\dfrac12{U}^2", "-(({0})**2)/2"), "第2次偏導関数は, 原点ではなく点 $(\\theta x,\\ \\theta y)$ で考える.")]
    elif k == "inv":
        d = rf"\{{1+\theta{U}\}}"
        bad = [((rf"\dfrac{{2{U}^2}}{{{d}^3}}", "2*(({0})**2)/(1+v*({0}))**3"), "$2!$ で割るのを忘れていないか."), ((rf"\dfrac{{{U}^2}}{{{d}^2}}", "(({0})**2)/(1+v*({0}))**2"), "分母の指数を確かめよう."), ((rf"{U}^2", "(({0})**2)"), "第2次偏導関数は, 原点ではなく点 $(\\theta x,\\ \\theta y)$ で考える.")]
    else:
        bad = [((rf"\dfrac12{U}^2\sin\{{\theta{U}\}}", "(({0})**2)/2*sin(v*({0}))"), "第2次偏導関数の符号を確かめよう."), ((rf"-{U}^2\sin\{{\theta{U}\}}", "-(({0})**2)*sin(v*({0}))"), "$2!$ で割るのを忘れていないか."), ((rf"{U}\cos\{{\theta{U}\}}", "({0})*cos(v*({0}))"), "これは $R_1$ である.")]
    f, fe = TAY[k][0](ut), TAY[k][1].format(uv)
    return mk("2変数のマクローリンの定理の剰余項", "標準", f"関数 $f(x,\\ y)={f}$ に, $n=2$ として2変数のマクローリンの定理を適用したときの剰余項 $R_2$ を求めよ. ただし, $0<\\theta<1$ とする.", Z(R), [(Z(z), w) for z, w in bad],
              ["$R_2=\\dfrac12(x^2f_{xx}+2xyf_{xy}+y^2f_{yy})$ で, 偏導関数は点 $(\\theta x,\\ \\theta y)$ での値である.", f"$x^2f_{{xx}}+2xyf_{{xy}}+y^2f_{{yy}}$ は, $({ut})^2$ でくくれる."],
              [f"$f$ は $u={ut}$ の関数なので, $x^2f_{{xx}}+2xyf_{{xy}}+y^2f_{{yy}}=({ut})^2\\cdot\\dfrac{{d^2f}}{{du^2}}$.", f"点 $(\\theta x,\\ \\theta y)$ では $u=\\theta({ut})$ となるので $R_2={R[0]}$."], dict(kind="rem2", f=fe, n=2))


def g_sign(rng):
    def q(kind):
        while True:
            A, B, C = sgn(rng, 1, 2, 3, 4, 5), sgn(rng, 1, 2, 3, 4), sgn(rng, 1, 2, 3, 4, 5)
            H = A * C - B * B
            if kind == "pos" and H > 0 and A > 0 or kind == "neg" and H > 0 and A < 0 or kind == "both" and H < 0:
                return A, B, C
    want = rng.choice(["pos", "neg", "both"])
    name = {"pos": "つねに正である", "neg": "つねに負である", "both": "正にも負にもなる"}
    others = [w for w in name if w != want]
    got = [(want, q(want))] + [(w, q(w)) for w in [others[0], others[1], rng.choice(others)]]
    if len({z[1] for z in got}) < 4:
        raise Retry
    T = lambda z: lin_tex([(F(z[0]), "h^2"), (F(2 * z[1]), "hk"), (F(z[2]), "k^2")])          # noqa: E731

    def why(k, z):
        A, B, C = z
        H = A * C - B * B
        return f"$A={A},\\ B={B},\\ C={C}$ で $AC-B^2={H}$. " + {"pos": "$A>0$ なので, つねに正である.", "neg": "$A<0$ なので, つねに負である.", "both": "$AC-B^2<0$ なので, 正にも負にもなる."}[k]
    A, B, C = got[0][1]
    return Problem("2次式の符号", "標準", f"$(h,\\ k)\\neq(0,\\ 0)$ とする. 次の $Q=Ah^2+2Bhk+Ck^2$ のうち, {name[want]}ものを選べ.", [Choice(T(got[0][1]), True, value=got[0][1])] + [Choice(T(z), why=why(w, z), value=z) for w, z in got[1:]],
                   hints=["$hk$ の係数は $2B$ である.", "$AC-B^2>0$ のとき, $Q$ の符号は $A$ の符号と同じ. $AC-B^2<0$ のとき, $Q$ は正にも負にもなる."], solution=[f"${T(got[0][1])}$: {why(want, got[0][1])}"], meta=dict(kind="sign", want=want),
                   graph=surf(f"({A})*x**2+({2 * B})*x*y+({C})*y**2", 1.0, (0, 0)))


# ------------------------------------------------------------
# 原点を通る円の領域
# ------------------------------------------------------------
W = {  # k!! の形の定積分 ∫_0^{π/2} cos^n θ dθ
    0: (F(1, 2), True), 1: (F(1), False), 2: (F(1, 4), True), 3: (F(2, 3), False), 4: (F(3, 16), True), 5: (F(8, 15), False), 6: (F(5, 32), True),
}
HALF = {"x": ["", r",\ y\geqq 0"], "y": ["", r",\ x\geqq 0"]}


def circ(ax, d, h):
    return rf"x^2+y^2\leqq {co1(d)}{ax}{HALF[ax][h]}"


def rg(ax, d, h):
    f = "cos" if ax == "x" else "sin"
    t = (r"0\leqq\theta\leqq\dfrac{\pi}{2}" if h else r"-\dfrac{\pi}{2}\leqq\theta\leqq\dfrac{\pi}{2}" if ax == "x" else r"0\leqq\theta\leqq\pi")
    return rf"0\leqq r\leqq {co1(d)}\{f}\theta,\ {t}"


def cgr(ax, d, h):
    f = "cos" if ax == "x" else "sin"
    a, b = (0.0, 1.5707963) if h else (-1.5707963, 1.5707963) if ax == "x" else (0.0, 3.1415926)
    return dict(kind="polar", e=f"{d}*{f}(t)", a=a, b=b)


def g_range(rng):
    ax, d, h = rng.choice("xy"), rng.choice([1, 2, 3, 4, 5, 6]), rng.randint(0, 1)
    o = "y" if ax == "x" else "x"
    f, g = ("cos", "sin") if ax == "x" else ("sin", "cos")
    t = rg(ax, d, h).split(",\\ ")[1]
    half = r"0\leqq\theta\leqq\pi" if ax == "x" else r"-\dfrac{\pi}{2}\leqq\theta\leqq\dfrac{\pi}{2}"
    V = lambda s, i: (s, str(i))                                                            # noqa: E731
    bad = [(V(rf"0\leqq r\leqq {d},\ {t}", 2), "$r$ の範囲の端は, $\\theta$ によって変わる. 円の中心は原点ではない."), (V(rf"0\leqq r\leqq {co1(d)}\{g}\theta,\ {t}", 3), f"$x^2+y^2=r^2$, ${ax}=r\\{f}\\theta$ を代入して確かめよう."),
           (V(rf"0\leqq r\leqq {co1(d)}\{f}\theta,\ {rg(ax, d, 0).split(',' + chr(92) + ' ')[1] if h else half}", 4), "$r\\geqq 0$ となる $\\theta$ の範囲と, 領域の図を確かめよう."), (V(rf"0\leqq r\leqq {co1(d * d)}\{f}^2\theta,\ {t}", 5), "$r^2\\leqq\\cdots$ の両辺を $r$ で割る.")]
    return mk("r と θ の範囲", "基本", f"領域 $D:\\ {circ(ax, d, h)}$ を, 極座標 $x=r\\cos\\theta,\\ y=r\\sin\\theta$ の不等式で表せ.", V(rg(ax, d, h), 1), bad, ["$x^2+y^2=r^2$ とおきかえ, 両辺を $r$ で割る.", "円の中心がどの座標軸の上にあるかを考え, 図をかいて $\\theta$ の範囲を決める."],
              [f"$r^2\\leqq {co1(d)}r\\{f}\\theta$ より $r\\leqq {co1(d)}\\{f}\\theta$.", f"円は, 中心が ${ax}$ 軸の正の部分にあり, 原点を通る. 領域の図から ${t}$."], dict(kind="rng", ax=ax, d=d, h=h, o=o), cgr(ax, d, h))


def wal(n, full):
    c, p = W[n]
    return (c * (2 if full else 1)), p


def VP(c, p):
    return (pi_tex(c), f"({c})*pi") if p else num(c)


def g_circ(rng):
    ax, d, h = rng.choice("xy"), rng.choice([1, 2, 3, 4]), rng.randint(0, 1)
    o = "y" if ax == "x" else "x"
    k = rng.choice(["r", "ax", "r2"] + (["o", "xy"] if h else []))
    full = not h
    f, g = ("cos", "sin") if ax == "x" else ("sin", "cos")
    # r について積分した後: d^m/m × ∫ (θ の式)
    if k == "r":
        T, m, (c, p), body, fe = r"\sqrt{x^2+y^2}", 3, wal(3, full), rf"\{f}^3\theta", "sqrt(x**2+y**2)"
    elif k == "ax":
        T, m, (c, p), body, fe = ax, 3, wal(4, full), rf"\{f}^4\theta", ax
    elif k == "r2":
        T, m, (c, p), body, fe = "(x^2+y^2)", 4, wal(4, full), rf"\{f}^4\theta", "(x**2+y**2)"
    elif k == "o":
        T, m, (c, p), body, fe = o, 3, (F(1, 4), False), rf"\{f}^3\theta\{g}\theta", o
    else:
        T, m, (c, p), body, fe = "xy", 4, (F(1, 6), False), rf"\{f}^5\theta\{g}\theta", "x*y"
    v = F(d ** m, m) * c
    ok = VP(v, p)
    bad = [(VP(F(d ** (m - 1), m - 1) * c, p), "$dxdy$ は $r\\,drd\\theta$ になる. $r$ をかけるのを忘れていないか."), (VP(v * m, p), f"$r^{m - 1}$ を積分したときの係数を確かめよう."), (VP(v * 2, p), "$\\theta$ の範囲を確かめよう."), (VP(v / 2, p), "$\\theta$ の範囲を確かめよう."), (VP(F(d ** m, m) * 1, True), "$r$ の範囲の端は, $\\theta$ によって変わる."), (VP(v, not p), "$\\cos,\\ \\sin$ の累乗の定積分を確かめよう. $\\pi$ が残るのは指数が偶数のときである.")]
    lo, hi = ("0", r"\frac{\pi}{2}") if h else (r"-\frac{\pi}{2}", r"\frac{\pi}{2}") if ax == "x" else ("0", r"\pi")
    return mk("原点を通る円での2重積分", "標準", f"$D:\\ {circ(ax, d, h)}$ のとき, ${dbl(T)}$ の値を求めよ.", ok, bad, [f"$D$ は ${rg(ax, d, h)}$ と表される.", "先に $r$ で積分し, その結果を $\\theta$ で積分する."],
              [f"$r$ で積分すると $\\dfrac{{({co1(d)}\\{f}\\theta)^{m}}}{{{m}}}{"=" if k in ("r", "r2") else "$ に, 残りの三角関数をかけて $"}{tex_fr(F(d ** m, m)) if F(d ** m, m) != 1 else ''}{body}$.", f"$\\displaystyle{tex_fr(F(d ** m, m)) if F(d ** m, m) != 1 else ''}\\int_{{{lo}}}^{{{hi}}}{body}\\,d\\theta={ok[0]}$."], dict(kind="circ", f=fe, ax=ax, d=d, h=h), cgr(ax, d, h))


def g_cyl(rng):
    ax, d = rng.choice("xy"), rng.choice([1, 2, 2, 3])
    k = rng.choice(["par", "cap", "cap", "plane"])
    f = "cos" if ax == "x" else "sin"
    K = d * d * rng.choice([1, 1, 2] if d < 3 else [1])
    c2, c4 = W[2][0] * 2, W[4][0] * 2                                                     # ∫ cos², ∫ cos⁴ (全体)
    A = F(d * d, 2) * c2                                                                   # 底面積 / π
    Q = F(d ** 4, 4) * c4                                                                  # ∬ (x²+y²) / π
    if k == "par":
        z, fe, v = "x^2+y^2", "x**2+y**2", Q
        st2 = rf"\dfrac{{({co1(d)}\{f}\theta)^4}}{{4}}"
    elif k == "cap":
        z, fe, v = f"{K}-x^2-y^2", f"{K}-x**2-y**2", K * A - Q
        st2 = rf"{tex_fr(F(K, 2)) if F(K, 2) != 1 else ''}({co1(d)}\{f}\theta)^2-\dfrac{{({co1(d)}\{f}\theta)^4}}{{4}}"
    else:
        c = rng.choice([1, 2, 3])
        z, fe, v = f"{co1(c)}{ax}", f"{c}*{ax}", c * F(d ** 3, 3) * c4
        st2 = rf"{co1(c)}\{f}\theta\cdot\dfrac{{({co1(d)}\{f}\theta)^3}}{{3}}"
    V = lambda q: VP(q, True)                                                              # noqa: E731
    bad = [(V(v / 2), "底面の半分だけを考えて, 2倍するのを忘れていないか."), (V(v * 2), "$\\theta$ の範囲を確かめよう."), (V(A), "これは底面の円の面積である."), (V(K * A) if k == "cap" else V(v * 3), "$r$ についての積分を確かめよう."), (V(v * F(4, 3)), "$\\cos,\\ \\sin$ の累乗の定積分を確かめよう."), (V(v + A), "計算を確かめよう.")]
    return mk("円柱で切り取った立体", "標準", f"円柱 $x^2+y^2\\leqq {co1(d)}{ax}$ のうち, 曲面 $z={z}$ の下, $xy$ 平面の上にある部分の体積を求めよ.", V(v), bad, [f"底面は ${rg(ax, d, 0)}$ と表される.", "$\\displaystyle V=\\iint_Dz\\,dxdy$ で, $dxdy$ は $r\\,drd\\theta$ になる."],
              [f"$r$ で積分すると ${st2}$.", "$\\displaystyle\\int_0^{\\frac{\\pi}{2}}\\cos^2\\theta\\,d\\theta=\\dfrac{\\pi}{4},\\ \\int_0^{\\frac{\\pi}{2}}\\cos^4\\theta\\,d\\theta=\\dfrac{3\\pi}{16}$ ($\\sin$ でも同じ)を使う.", f"$V={pi_tex(v)}$."], dict(kind="circ", f=fe, ax=ax, d=d, h=0), cgr(ax, d, 0))


REGISTRY_SP2 = [
    ProblemType("sp_ang", "極座標で表す", "基本", g_ang),
    ProblemType("sp_cval", "連続になる値", "標準", g_cval),
]
REGISTRY_SP3 = [
    ProblemType("sp_lap", "z_xx + z_yy を極座標で計算する", "基本", g_lap),
    ProblemType("sp_tay2", "2次までの近似式", "基本", g_tay2),
    ProblemType("sp_norm", "極座標と偏導関数", "標準", g_norm),
    ProblemType("sp_rem2", "2変数のマクローリンの定理の剰余項", "標準", g_rem2),
    ProblemType("sp_sign", "2次式の符号", "標準", g_sign),
]
REGISTRY_SP4 = [
    ProblemType("sp_range", "r と θ の範囲", "基本", g_range),
    ProblemType("sp_circ", "原点を通る円での2重積分", "標準", g_circ),
    ProblemType("sp_cyl", "円柱で切り取った立体", "標準", g_cyl),
]


def tab_cont():
    render("sup2", REGISTRY_SP2, "演習 — 関数の連続性(補章)", IIIB)


def tab_part():
    render("sup3", REGISTRY_SP3, "演習 — 偏微分の応用の補章", IIIB)


def tab_dbl():
    render("sup4", REGISTRY_SP4, "演習 — 極座標変換(補章)", IV)
