"""数学IV 3章 2節 の演習(1. 極座標による2重積分, 2. 変数変換, 3. 広義積分, 4. 2重積分のいろいろな応用)

REGISTRY_PZ 基本:極座標に直した式 / 原点からの距離の関数　標準:x, y をふくむ関数 / 指数関数・分数関数・無理関数 / 立体の体積
REGISTRY_JC 基本:ヤコビアン / 領域の面積　標準:1次式による変数変換 / 楕円の領域
REGISTRY_WI 基本:x ≧ 0, y ≧ 0 での広義積分 / e^(-x^2) の積分の応用　標準:原点で定義されない関数 / 無限に広がる領域 / 有限な値になる条件
REGISTRY_SA 基本:曲面積を表す2重積分 / 平面の一部の面積 / 平均　標準:曲面積 / 重心
meta の kind は検算用。graph は worksheet.py の map, impr, area, region, surf。
"""
from fractions import Fraction
from math import cos, exp, pi, sin, sqrt

from topics.courses import IV
from topics.ex_core import ProblemType, Retry, lin_tex, render, tex_fr
from topics.ex_dbl1 import FN, con, dbl, integ2, num, par_, rect, region, show1, val1
from topics.ex_invtrig import pi_tex
from topics.ex_ode1 import co1, mk
from topics.ex_part1 import add, dx, dy, mul, ptex, pval, sgn, surf

F = Fraction
MAPN = ["r", "θ"]


def P(c):
    """c π の (TeX, 値)"""
    return pi_tex(c), f"({F(c)})*pi"


def lim(a):
    """積分の端にかく π の倍数"""
    return pi_tex(a).replace("dfrac", "frac")


# ------------------------------------------------------------
# 1. 極座標による2重積分
# ------------------------------------------------------------
SEC = [("", 0, 2), (r"y\geqq 0", 0, 1), (r"x\geqq 0", F(-1, 2), F(1, 2)), (r"x\geqq 0,\ y\geqq 0", 0, F(1, 2)), (r"0\leqq y\leqq x", 0, F(1, 4)), (r"x\leqq 0,\ y\geqq 0", F(1, 2), 1), (r"x\leqq 0", F(1, 2), F(3, 2))]


def dom(s, a, b):
    """不等式の TeX"""
    c = rf"x^2+y^2\leqq {b * b}" if a == 0 else rf"{a * a}\leqq x^2+y^2\leqq {b * b}"
    return c + (rf",\ {s}" if s else "")


def pol(a, b, al, be):
    return rf"{a}\leqq r\leqq {b},\ {pi_tex(al)}\leqq\theta\leqq {pi_tex(be)}"


def pmap(a, b, al, be):
    return dict(kind="map", fx="u*cos(v)", fy="u*sin(v)", u=[float(a), float(b)], v=[float(al) * pi, float(be) * pi], names=MAPN)


def itp(g, a, b, al, be):
    return rf"\displaystyle\int_{{{lim(al)}}}^{{{lim(be)}}}\left\{{\int_{{{a}}}^{{{b}}}{g}\,dr\right\}}d\theta"


def quad(f, a, b, n=400):
    h = (b - a) / n
    return h / 3 * sum((1 if i in (0, n) else 4 if i % 2 else 2) * f(a + i * h) for i in range(n + 1))


PF = [  # f の TeX, f·r の TeX, f の TeX(r, θ), r の部分, θ の部分, r のべき
    ("(x^2+y^2)", "r^3", "r^2", lambda r: r * r, lambda t: 1),
    (r"\sqrt{x^2+y^2}", "r^2", "r", lambda r: r, lambda t: 1),
    ("x", r"r^2\cos\theta", r"r\cos\theta", lambda r: r, cos),
    ("y", r"r^2\sin\theta", r"r\sin\theta", lambda r: r, sin),
    ("e^{-(x^2+y^2)}", "re^{-r^2}", "e^{-r^2}", lambda r: exp(-r * r), lambda t: 1),
    (r"\dfrac{1}{x^2+y^2+1}", r"\dfrac{r}{r^2+1}", r"\dfrac{1}{r^2+1}", lambda r: 1 / (r * r + 1), lambda t: 1),
]


def g_pset(rng):
    s, al, be = rng.choice(SEC)
    a, b = rng.choice([(0, 2), (0, 3), (1, 2), (1, 3), (2, 3)])
    f, fr, f0, R, T = rng.choice(PF)
    I = lambda p, a_, b_, l, h: (quad(lambda r: R(r) * r ** p, a_, b_) * quad(T, l * pi, h * pi))                     # noqa: E731,E741
    v = I(1, a, b, al, be)
    if abs(v) < 1e-6:
        raise Retry
    l2, h2 = (0, 1) if (al, be) == (0, 2) else (0, 2) if be - al == 1 else (0, 1)
    z = lambda g, p, a_, b_, l, h: ((itp(g, a_, b_, l, h)), repr(I(p, a_, b_, l, h)))                                   # noqa: E731
    bad = [(z(f0, 0, a, b, al, be), "$dxdy$ は $r\\,drd\\theta$ になる. $r$ をかけるのを忘れていないか."), (z(fr, 1, a * a, b * b, al, be), f"$x^2+y^2=r^2$ なので, $r$ の範囲は ${a}\\leqq r\\leqq {b}$ である."),
           (z(fr, 1, a, b, l2, h2), "領域の図をかいて, $\\theta$ の範囲を確かめよう."), (z(f0, 0, a * a, b * b, al, be), "$r$ の範囲と, $r$ をかけることの両方を確かめよう.")]
    return mk("極座標に直した式", "基本", f"$D:\\ {dom(s, a, b)}$ のとき, ${dbl(f)}$ を極座標を用いて表した式を選べ.", z(fr, 1, a, b, al, be), bad, ["$x=r\\cos\\theta,\\ y=r\\sin\\theta,\\ dxdy=r\\,drd\\theta$ である.", "$D$ の図をかいて, $r$ と $\\theta$ の範囲を調べる."],
              [f"$D$ は ${pol(a, b, al, be)}$ と表される.", f"関数は ${f0}$ になり, $r$ をかけると ${fr}$."], dict(kind="pol", f=f, s=[float(a), float(b), float(al), float(be)]), pmap(a, b, al, be))


def g_pow(rng):
    s, al, be = rng.choice(SEC)
    n = rng.choice([1, 1, 2, 2, 4])
    a, b = rng.choice([(0, 1), (0, 2), (0, 3), (1, 2), (1, 3)] if n < 4 else [(0, 1), (0, 2), (1, 2)])
    L = F(be) - al
    K = lambda m: F(b ** m - a ** m, m)                                                       # noqa: E731
    f = {1: r"\sqrt{x^2+y^2}", 2: "(x^2+y^2)", 4: "(x^2+y^2)^2"}[n]
    g = {1: "r", 2: "r^2", 4: "r^4"}[n]
    v = L * K(n + 2)
    bad = [(P(L * K(n + 1)), "$dxdy$ は $r\\,drd\\theta$ になる. $r$ をかけるのを忘れていないか."), (P(v * 2), "領域の図をかいて, $\\theta$ の範囲を確かめよう."), (P(v * (n + 2)), f"$r^{{{n + 1}}}$ を積分したときの係数を確かめよう."), (P(v / 2), "計算を確かめよう."), (P(v * 4), "計算を確かめよう.")]
    return mk("原点からの距離の関数", "基本", f"$D:\\ {dom(s, a, b)}$ のとき, ${dbl(f)}$ の値を求めよ.", P(v), bad, [f"$D$ は ${pol(a, b, al, be)}$ と表される.", "$dxdy$ は $r\\,drd\\theta$ になる."],
              [f"${itp(g + chr(92) + 'cdot r', a, b, al, be)}={pi_tex(L)}\\cdot {tex_fr(K(n + 2))}={pi_tex(v)}$."], dict(kind="pol", f=f, s=[float(a), float(b), float(al), float(be)]), pmap(a, b, al, be))


QS = [z for z in SEC if z[2] != F(1, 4)]
TF = {  # f → (θ の関数の TeX, r のべき, 定積分 (有理数, π の係数))
    "x": (r"\cos\theta", 1, lambda a, b: (S(b) - S(a), 0)), "y": (r"\sin\theta", 1, lambda a, b: (S(a + F(1, 2)) - S(b + F(1, 2)), 0)),
    "xy": (r"\sin\theta\cos\theta", 2, lambda a, b: (F(S(b) ** 2 - S(a) ** 2, 2), 0)), "x^2": (r"\cos^2\theta", 2, lambda a, b: (0, (b - a) / F(2))), "y^2": (r"\sin^2\theta", 2, lambda a, b: (0, (b - a) / F(2))),
}


def S(t):
    """sin(tπ)。t は 1/2 の倍数"""
    return [0, 1, 0, -1][int(F(t) * 2) % 4]


def g_trig(rng):
    s, al, be = rng.choice(QS)
    f = rng.choice(list(TF))
    T, n, J = TF[f]
    a, b = rng.choice([(0, 1), (0, 2), (0, 3), (1, 2), (1, 3)])
    q, p = J(F(al), F(be))
    if q == 0 and p == 0:
        raise Retry
    K = lambda m: F(b ** m - a ** m, m)                                                       # noqa: E731
    Z = P if p else num
    c = F(p or q)
    v = c * K(n + 2)
    bad = [(Z(c * K(n + 1)), "$dxdy$ は $r\\,drd\\theta$ になる. $r$ をかけるのを忘れていないか."), (Z(-v), "三角関数の積分の符号を確かめよう."), (Z(2 * v), "領域の図をかいて, $\\theta$ の範囲を確かめよう."), (Z(v * (n + 2)), f"$r^{{{n + 1}}}$ を積分したときの係数を確かめよう."), (Z(v / 2), "計算を確かめよう."), (Z(v * 3), "計算を確かめよう.")]
    if p:
        bad[1] = (num(v), "$\\cos^2\\theta=\\dfrac{1+\\cos 2\\theta}{2}$ などを使って積分すると, $\\pi$ が残る.")
    return mk("x, y をふくむ関数", "標準", f"$D:\\ {dom(s, a, b)}$ のとき, ${dbl(f)}$ の値を求めよ.", Z(v), bad, [f"$D$ は ${pol(a, b, al, be)}$ と表される.", "$r$ の式と $\\theta$ の式の積になるので, 2つの定積分の積になる."],
              [f"$\\displaystyle\\int_{{{lim(al)}}}^{{{lim(be)}}}{T}\\,d\\theta\\int_{{{a}}}^{{{b}}}r^{{{n + 1}}}\\,dr={Z(c)[0]}\\cdot {tex_fr(K(n + 2))}={Z(v)[0]}$."], dict(kind="pol", f=f, s=[float(a), float(b), float(al), float(be)]), pmap(a, b, al, be))


def g_pexp(rng):
    s, al, be = rng.choice(SEC)
    L = F(be) - al
    k, b = rng.choice(["e+", "e-", "log", "rt", "inv"]), rng.choice([1, 2, 3])
    a = 0
    w = lambda c, t, v: (pi_tex(c) + (" " if t[0] == "e" else "") + t, f"({c})*pi*{v}")                                      # noqa: E731
    E = "e" if b == 1 else f"e^{{{b * b}}}"
    G = "e^{-1}" if b == 1 else f"e^{{-{b * b}}}"
    N = f"exp({b * b})"
    if k == "e+":
        f, g = "e^{x^2+y^2}", "re^{r^2}"
        ok, bad = w(L / 2, f"({E}-1)", f"({N}-1)"), [(w(L, f"({E}-1)", f"({N}-1)"), "$re^{r^2}$ の不定積分は $\\dfrac12e^{r^2}$ である."), (w(L / 2, E, N), "下端の値を引くのを忘れていないか."), (w(L / 4, f"({E}-1)", f"({N}-1)"), "$\\theta$ の範囲を確かめよう.")]
    elif k == "e-":
        f, g = "e^{-(x^2+y^2)}", "re^{-r^2}"
        ok, bad = w(L / 2, f"(1-{G})", f"(1-1/{N})"), [(w(L, f"(1-{G})", f"(1-1/{N})"), "$re^{-r^2}$ の不定積分は $-\\dfrac12e^{-r^2}$ である."), (w(L / 2, f"({G}-1)", f"(1/{N}-1)"), "不定積分の符号を確かめよう."), (w(L / 2, G, f"1/{N}"), "下端の値を引くのを忘れていないか.")]
    elif k == "log":
        f, g, m = r"\dfrac{1}{x^2+y^2+1}", r"\dfrac{r}{r^2+1}", b * b + 1
        ok, bad = w(L / 2, rf"\log {m}", f"log({m})"), [(w(L, rf"\log {m}", f"log({m})"), "$\\dfrac{r}{r^2+1}$ の不定積分は $\\dfrac12\\log(r^2+1)$ である."), (w(L / 2, rf"\log {b + 1}" if b > 1 else r"\log 3", f"log({b + 1 if b > 1 else 3})"), "上端の値を代入しなおそう."), (w(L / 4, rf"\log {m}", f"log({m})"), "$\\theta$ の範囲を確かめよう.")]
    elif k == "rt":
        f, g = rf"\sqrt{{{b * b}-x^2-y^2}}", rf"r\sqrt{{{b * b}-r^2}}"
        v = L * F(b ** 3, 3)
        ok, bad = P(v), [(P(-v), "不定積分の符号を確かめよう."), (P(L * b ** 3), "$r\\sqrt{a^2-r^2}$ の不定積分は $-\\dfrac13(a^2-r^2)^{\\frac32}$ である."), (P(v * 2), "計算を確かめよう."), (P(v / 2), "$\\theta$ の範囲を確かめよう."), (P(L * F(b * b, 3)), "上端と下端の値を代入しなおそう.")]
    else:
        a, b = 1, rng.choice([2, 3])
        f, g = r"\dfrac{1}{x^2+y^2}", r"\dfrac{1}{r}"
        ok, bad = w(L, rf"\log {b}", f"log({b})"), [(w(L / 2, rf"\log {b}", f"log({b})"), "$\\theta$ の範囲を確かめよう."), (P(L * (1 - F(1, b))), "$dxdy$ は $r\\,drd\\theta$ になる. $r$ をかけるのを忘れていないか."), (w(2 * L, rf"\log {b}", f"log({b})"), "$r$ の範囲を確かめよう.")]
    return mk("指数関数・分数関数・無理関数", "標準", f"$D:\\ {dom(s, a, b)}$ のとき, ${dbl(f)}$ の値を求めよ.", ok, bad, [f"$D$ は ${pol(a, b, al, be)}$ と表される.", "$dxdy$ は $r\\,drd\\theta$ になる. かけた $r$ のおかげで, 置換積分ができる."],
              [f"${itp(g, a, b, al, be)}={ok[0]}$."], dict(kind="pol", f=f, s=[float(a), float(b), float(al), float(be)]), pmap(a, b, al, be))


def g_pvol(rng):
    k = rng.choice("ABCDE")
    c, h = rng.choice([1, 2, 3]), rng.choice([1, 2, 3, 4, 5, 6])
    if k == "A":
        m = rng.choice([1, 2, 3])
        if (c, m) == (2, 1):
            raise Retry
        t = f"{m * c * c}-{co1(m)}x^2-{co1(m)}y^2"
        st, H, e, b = f"曲面 $z={t}$ と $xy$ 平面で囲まれた立体", f"{m * c * c}-{co1(m)}r^2", f"{m * c * c}-{m}*r**2", c
        v = F(m * c ** 4, 2)
        sb = f"$z=0$ とおくと $x^2+y^2={c * c}$."
    elif k == "B":
        m = rng.choice([1, 2, 3])
        st, H, e, b = rf"曲面 $z={m * c}-{co1(m)}\sqrt{{x^2+y^2}}$ と $xy$ 平面で囲まれた立体", f"{m * c}-{co1(m)}r", f"{m * c}-{m}*r", c
        v = F(m * c ** 3, 3)
        sb = f"$z=0$ とおくと $x^2+y^2={c * c}$."
    elif k == "C":
        m, c = rng.choice([1, 2]), rng.choice([1, 3]) if h % 2 else rng.choice([1, 2, 3])
        q = f"{co1(m)}x^2+{co1(m)}y^2"
        st, H, e, b = f"曲面 $z={q}$ と平面 $z={m * c * c}$ で囲まれた立体", f"{m * c * c}-{co1(m)}r^2", f"{m * c * c}-{m}*r**2", c
        v = F(m * c ** 4, 2)
        sb = f"2つの式から $x^2+y^2={c * c}$. 平面のほうが上にある."
    elif k == "D":
        st, H, e, b = rf"$x^2+y^2\leqq {c * c}$ で, 曲面 $z=x^2+y^2+{h}$ と $xy$ 平面にはさまれた立体", f"r^2+{h}", f"r**2+{h}", c
        v = F(c ** 4, 2) + h * c * c
        sb = f"底面は $x^2+y^2\\leqq {c * c}$."
    else:
        h = c + rng.choice([0, 1, 2, 3])
        u = rng.choice(["x", "y"])
        st, H, e, b = rf"$x^2+y^2\leqq {c * c}$ で, 平面 $z={u}+{h}$ と $xy$ 平面にはさまれた立体", rf"r\{'cos' if u == 'x' else 'sin'}\theta+{h}", f"r*{'cos' if u == 'x' else 'sin'}(t)+{h}", c
        v = F(h * c * c)
        sb = f"底面は $x^2+y^2\\leqq {c * c}$ で, ここでは $z\\geqq 0$."
    R = lambda p: round(quad(lambda r: eval(e, dict(r=r, t=0, cos=lambda _: 0, sin=lambda _: 0)) * r ** p, 0, b) * 2 * 60)                            # noqa: E731
    bad = [(P(F(R(0), 60)), "$dxdy$ は $r\\,drd\\theta$ になる. $r$ をかけるのを忘れていないか."), (P(v / 2), "$\\theta$ の範囲は $0\\leqq\\theta\\leqq 2\\pi$ である."), (P(2 * v), "$r$ の積分を確かめよう."), (P(v + 1), "計算を確かめよう."), (P(4 * v), "計算を確かめよう.")]
    return mk("立体の体積", "標準", f"{st}の体積を求めよ.", P(v), bad, ["底面の領域を調べて, 極座標で表す."], [sb, f"$V={itp(par_(H) + 'r', 0, b, 0, 2)}={pi_tex(v)}$."], dict(kind="pvol", e=e, b=b), pmap(0, b, 0, 2))


# ------------------------------------------------------------
# 2. 変数変換
# ------------------------------------------------------------
def uv(Q):
    return ptex(Q, "u", "v") if Q else "0"


def Zu(Q):
    return uv(Q), pval(Q, "u", "v") if Q else "0"


POOL = [lambda r: {(1, 1): r.choice([1, 2])}, lambda r: {(0, 1): r.choice([1, 2, 3])}, lambda r: {(2, 0): 1, (0, 2): r.choice([1, -1])}, lambda r: {(1, 0): 1, (0, 1): r.choice([1, -1, 2])}, lambda r: {(2, 0): r.choice([1, 2])}, lambda r: {(1, 0): r.choice([2, 3]), (0, 1): sgn(r, 1, 2)}]


def g_jac(rng):
    if rng.random() < 0.45:
        X, Y = ({(1, 0): sgn(rng, 1, 2, 3, 4), (0, 1): sgn(rng, 1, 2, 3)} for _ in range(2))
    else:
        X, Y = (rng.choice(POOL)(rng) for _ in range(2))
    a, b, c, d = dx(X), dy(X), dx(Y), dy(Y)
    J = add(mul(a, d), mul(b, c), -1)
    if not J or X == Y:
        raise Retry
    W = [(add(mul(a, d), mul(b, c)), "行列式は (左上)×(右下)−(右上)×(左下) である. 符号を確かめよう."), (add({}, J, -1), "引く順序が逆になっていないか."), (add(mul(a, c), mul(b, d), -1), "行列式の計算のしかたを確かめよう."), (mul(a, d), "(右上)×(左下) を引くのを忘れていないか."), (add(J, {(0, 0): 1}), "計算を確かめよう."), (add(J, J), "偏導関数の係数を確かめよう.")]
    u = lambda z: uv(z)                                                                       # noqa: E731
    fx, fy = pval(X, "u", "v"), pval(Y, "u", "v")
    return mk("ヤコビアン", "基本", f"変数変換 $x={u(X)},\\ y={u(Y)}$ のヤコビアン $\\dfrac{{\\partial(x,\\ y)}}{{\\partial(u,\\ v)}}$ を求めよ.", Zu(J), [(Zu(z), w) for z, w in W if z], ["$\\begin{vmatrix}x_u&x_v\\\\y_u&y_v\\end{vmatrix}$ を計算する."],
              [f"$\\begin{{vmatrix}}{u(a)}&{u(b)}\\\\{u(c)}&{u(d)}\\end{{vmatrix}}={u(J)}$."], dict(kind="jac", x=fx, y=fy), dict(kind="map", fx=fx, fy=fy, u=[0.0, 1.0], v=[0.0, 1.0]))


def lin4(rng):
    """ax + by = u, cx + dy = v。(a, b, c, d, 行列式)"""
    a, b, c, d = (rng.choice([1, 1, 2, 3]), sgn(rng, 1, 1, 2), rng.choice([1, 1, 2]), sgn(rng, 1, 1, 2, 3))
    D = a * d - b * c
    if D == 0 or abs(D) == 1 or (a, b, c, d) in ((1, 1, 2, -1),):
        raise Retry
    return a, b, c, d, D


def rng2(rng):
    """範囲 [p, q]"""
    return rng.choice([(0, 1), (0, 2), (1, 2), (1, 3), (-1, 1), (0, 3), (-2, 2)])


def ineq(t, p, q):
    return rf"|{t}|\leqq {q}" if p == -q else rf"{p}\leqq {t}\leqq {q}"


def gmap(a, b, c, d, D, p, q, r, s):
    return dict(kind="map", fx=f"(({d})*u-({b})*v)/({D})", fy=f"(({a})*v-({c})*u)/({D})", u=[float(p), float(q)], v=[float(r), float(s)])


def solved(a, b, c, d, D):
    f = lambda x, y: lin_tex([(F(x, D), "u"), (F(y, D), "v")])                                # noqa: E731
    return f"$x={f(d, -b)},\\ y={f(-c, a)}$"


def g_area(rng):
    a, b, c, d, D = lin4(rng)
    (p, q), (r, s) = rng2(rng), rng2(rng)
    U, V = lin_tex([(a, "x"), (b, "y")]), lin_tex([(c, "x"), (d, "y")])
    R = F((q - p) * (s - r))
    v = R / abs(D)
    bad = [(num(R * abs(D)), "ヤコビアンは $\\dfrac{\\partial(x,\\ y)}{\\partial(u,\\ v)}$ である. $x,\\ y$ を $u,\\ v$ で表してから計算する."), (num(R), "$uv$ 平面での面積に, ヤコビアンの絶対値をかける."), (num(-v), "ヤコビアンには絶対値をつける." if D < 0 else "面積は正の値である."), (num(v * 2), "$u,\\ v$ の範囲を確かめよう."), (num(v / 2), "$u,\\ v$ の範囲を確かめよう.")]
    return mk("領域の面積", "基本", f"$D:\\ {ineq(U, p, q)},\\ {ineq(V, r, s)}$ とする. ${U}=u,\\ {V}=v$ とおくことによって, $D$ の面積 ${dbl('').replace(chr(92) + ',', '', 1)}$ を求めよ.", num(v), bad, ["$x,\\ y$ を $u,\\ v$ で表して, ヤコビアンを求める.", "求める面積は, ヤコビアンの絶対値を $u,\\ v$ の長方形の領域で積分した値である."],
              [f"{solved(a, b, c, d, D)}. ヤコビアンは ${tex_fr(F(1, D))}$.", f"$uv$ 平面の長方形の面積は ${R}$ なので, $D$ の面積は ${tex_fr(F(1, abs(D)))}\\cdot {R}={tex_fr(v)}$."], dict(kind="uv", f="1", m=[a, b, c, d, p, q, r, s]), gmap(a, b, c, d, D, p, q, r, s))


def g_lin(rng):
    a, b, c, d, D = lin4(rng)
    (p, q), (r, s) = rng2(rng), rng2(rng)
    m, n = rng.choice([(1, 1), (2, 1), (1, 2), (2, 0), (0, 2), (1, 0), (2, 2), (0, 1)])
    U, V = lin_tex([(a, "x"), (b, "y")]), lin_tex([(c, "x"), (d, "y")])
    K = lambda k, x, y: F(y ** (k + 1) - x ** (k + 1), k + 1)                                 # noqa: E731
    R = K(m, p, q) * K(n, r, s)
    if R == 0:
        raise Retry
    v = R / abs(D)
    w = lambda t, k: "" if k == 0 else f"({t})" + (f"^{k}" if k > 1 else "")                  # noqa: E731
    bad = [(num(R * abs(D)), "ヤコビアンは $\\dfrac{\\partial(x,\\ y)}{\\partial(u,\\ v)}$ である. $x,\\ y$ を $u,\\ v$ で表してから計算する."), (num(R), "ヤコビアンの絶対値をかけるのを忘れていないか."), (num(-v), "ヤコビアンには絶対値をつける." if D < 0 else "符号を確かめよう."), (num(v * 2), "定積分の計算を確かめよう."), (num(v / 2), "定積分の計算を確かめよう.")]
    g = "".join(x for x in (mono("u", m), mono("v", n)))
    return mk("1次式による変数変換", "標準", f"$D:\\ {ineq(U, p, q)},\\ {ineq(V, r, s)}$ のとき, ${U}=u,\\ {V}=v$ とおいて, ${dbl(w(U, m) + w(V, n))}$ の値を求めよ.", num(v), bad, ["$x,\\ y$ を $u,\\ v$ で表して, ヤコビアンを求める.", "$D$ は $u,\\ v$ の長方形の領域になる."],
              [f"{solved(a, b, c, d, D)}. ヤコビアンは ${tex_fr(F(1, D))}$.", f"$\\displaystyle\\iint_D{g}\\cdot {tex_fr(F(1, abs(D)))}\\,dudv={tex_fr(F(1, abs(D)))}\\int_{{{p}}}^{{{q}}}{mono('u', m)}\\,du\\int_{{{r}}}^{{{s}}}{mono('v', n)}\\,dv={tex_fr(v)}$."], dict(kind="uv", f=f"u**{m}*v**{n}", m=[a, b, c, d, p, q, r, s]), gmap(a, b, c, d, D, p, q, r, s))


def mono(t, k):
    return "" if k == 0 else t if k == 1 else f"{t}^{k}"


def sqx(t, a):
    return f"{t}^2" if a == 1 else rf"\dfrac{{{t}^2}}{{{a * a}}}"


def g_ell(rng):
    a, b = rng.sample([1, 2, 3, 4], 2)
    s, al, be = rng.choice(QS)
    f = rng.choice(["x", "y", "x^2", "y^2", "xy", "q"])
    E = f"{sqx('x', a)}+{sqx('y', b)}"
    if f == "q":
        T, n, c, k = "", 2, 1, F(be) - al
        q, p = 0, k
    else:
        T, n, J = TF[f]
        q, p = J(F(al), F(be))
        c = a ** f.count("x") * b ** f.count("y") if "^" not in f else (a if "x" in f else b) ** 2
    if q == 0 and p == 0:
        raise Retry
    Z, t = (P, F(p)) if p else (num, F(q))
    v = t * c * a * b / (n + 2)
    bad = [(Z(t * c * a * b / (n + 1)), f"ヤコビアンは ${co1(a * b)}u$ である. $u$ をかけるのを忘れていないか."), (Z(t * c / F(n + 2)), f"ヤコビアンは ${co1(a * b)}u$ である. ${a * b}$ をかけるのを忘れていないか."), (Z(t * a * b / F(n + 2)), f"$x={co1(a)}u\\cos v,\\ y={co1(b)}u\\sin v$ を関数にも代入する."), (Z(-v), "三角関数の積分の符号を確かめよう."), (Z(v * 2), "$v$ の範囲を確かめよう."), (Z(v / 2), "$v$ の範囲を確かめよう.")]
    th = T.replace(r"\theta", " v")
    co = c * a * b
    body = rf"{co1(co)}u^{{{n + 1}}}{th}"
    it = rf"\displaystyle\int_{{{lim(al)}}}^{{{lim(be)}}}\left\{{\int_0^1{body}\,du\right\}}dv"
    return mk("楕円の領域", "標準", f"$D:\\ {E}\\leqq 1{(',' + chr(92) + ' ' + s) if s else ''}$ のとき, $x={co1(a)}u\\cos v,\\ y={co1(b)}u\\sin v$ とおいて, ${dbl(f if f != 'q' else rf'{chr(92)}left({E}{chr(92)}right)')}$ の値を求めよ.", Z(v), bad, [f"ヤコビアンは ${co1(a * b)}u$ になる.", f"$D$ は $0\\leqq u\\leqq 1,\\ {pi_tex(al)}\\leqq v\\leqq {pi_tex(be)}$ と表される."],
              [f"${it}={Z(v)[0]}$."], dict(kind="ell", f=f, a=a, b=b, s=[float(al), float(be)]), dict(kind="map", fx=f"{a}*u*cos(v)", fy=f"{b}*u*sin(v)", u=[0.0, 1.0], v=[float(al) * pi, float(be) * pi]))


# ------------------------------------------------------------
# 3. 広義積分
# ------------------------------------------------------------
IMPN = "横軸は r. 曲線は, θ で積分した後の r の関数. "


def impr(e, G, side, a, b, view, note=IMPN):
    return dict(kind="impr", e=e, F=G, side=side, a=a, b=b, view=view, note=note)


QP = {F(1, 2): r"\dfrac{1}{\sqrt{x^2+y^2}}", F(1, 4): r"\dfrac{1}{\sqrt[4]{x^2+y^2}}", F(1, 3): r"\dfrac{1}{\sqrt[3]{x^2+y^2}}", F(2, 3): r"\dfrac{1}{\sqrt[3]{(x^2+y^2)^2}}", F(3, 4): r"\dfrac{1}{\sqrt[4]{(x^2+y^2)^3}}"}


def g_wpt(rng):
    s, al, be = rng.choice(SEC)
    q = rng.choice(list(QP))
    b = rng.choice([1, 2, 3]) if q == F(1, 2) else 1
    L = F(be) - al
    if (q, b, L) in ((F(1, 2), 1, 1), (F(3, 4), 1, 2), (F(1, 4), 1, 2)):
        raise Retry
    m = 2 - 2 * q
    v = L * b / m
    bad = [(P(L * b), "$r$ の積分の係数を確かめよう.") if m != 1 else (P(L * b * b), "$\\dfrac1r\\cdot r=1$ を積分する."), (P(v * 2), "$\\theta$ の範囲を確かめよう."), (P(v / 2), "$\\theta$ の範囲を確かめよう."), (P(L * b / (1 - 2 * q)) if 2 * q < 1 else P(v * m * m) if m != 1 else P(L * b * F(1, 3)), "$dxdy$ は $r\\,drd\\theta$ になる. $r$ の何乗を積分するか確かめよう."), (P(v * 3), "計算を確かめよう.")]
    pw = f"r^{{{'-' if 1 - 2 * q < 0 else ''}{frs(abs(1 - 2 * q))}}}" if q != F(1, 2) else "1"
    c = float(L) * pi
    return mk("原点で定義されない関数", "標準", f"$D:\\ {dom(s, 0, b)}$ のとき, 広義積分 ${dbl(QP[q])}$ の値を求めよ.", P(v), bad, [f"$0<\\varepsilon<{b}$ として, $\\varepsilon\\leqq r\\leqq {b}$ の部分で計算してから, $\\varepsilon\\to +0$ とする.", f"$r$ をかけると, 積分する関数は ${pw}$ になる."],
              [f"$\\displaystyle {pi_tex(L)}\\int_{{\\varepsilon}}^{{{b}}}{'' if q == F(1, 2) else pw + chr(92) + ','}dr$ で $\\varepsilon\\to +0$ とすると ${pi_tex(v)}$."], dict(kind="pol0", q=float(q), s=[0.0, float(b), float(al), float(be)]),
              impr(f"{c}*x**({float(1 - 2 * q)})", f"{c / float(m)}*x**({float(m)})", "a", 0.0, float(b), [-0.1 * b, 1.2 * b, -0.3 * c, 2.2 * c]))


def frs(q):
    return str(q.numerator) if q.denominator == 1 else rf"\frac{{{q.numerator}}}{{{q.denominator}}}"


def g_wpol(rng):
    s, al, be = rng.choice(SEC)
    L = F(be) - al
    k, n, c = rng.choice(["out", "pl", "ex"]), rng.choice([2, 3]), rng.choice([1, 2, 3, 4])
    if k == "out":
        a = rng.choice([1, 2])
        if (n, a, L) == (2, 1, 2):
            raise Retry
        D = rf"x^2+y^2\geqq {a * a}" + (rf",\ {s}" if s else "")
        f = rf"\dfrac{{1}}{{(x^2+y^2)^{n}}}"
        v = L / (2 * n - 2) / a ** (2 * n - 2)
        g, e, G = f"r^{{-{2 * n - 1}}}", f"x**({1 - 2 * n})", f"-(x**({2 - 2 * n}))/{2 * n - 2}"
        x = [(P(L / (2 * n - 1) / a ** (2 * n - 1)), "$dxdy$ は $r\\,drd\\theta$ になる. $r$ をかけるのを忘れていないか."), (P(v * (2 * n - 2)), "$r$ の積分の係数を確かめよう.")]
    else:
        a = 0
        D = "" if not s else s
        if k == "pl":
            if (n, c, L) == (2, 1, 1):
                raise Retry
            f, v = rf"\dfrac{{1}}{{(x^2+y^2+{c})^{n}}}", L / (2 * (n - 1) * c ** (n - 1))
            g, e, G = rf"\dfrac{{r}}{{(r^2+{c})^{n}}}", f"x/(x**2+{c})**{n}", f"-1/({2 * (n - 1)}*(x**2+{c})**{n - 1})"
            x = [(P(2 * v), "置換積分の係数 $\\dfrac12$ を忘れていないか."), (P(L / 2 / (n * c ** n)) if (n, c) != (2, 1) else P(3 * v), "不定積分を確かめよう.")]
        else:
            if (c, L) == (1, F(1, 2)):
                raise Retry
            f, v = f"e^{{-{co1(c)}(x^2+y^2)}}", L / (2 * c)
            g, e, G = f"re^{{-{co1(c)}r^2}}", f"x*exp(-{c}*x**2)", f"-exp(-{c}*x**2)/{2 * c}"
            x = [(P(2 * v), "$re^{-cr^2}$ の不定積分は $-\\dfrac{1}{2c}e^{-cr^2}$ である."), (P(L * c / 2) if c > 1 else P(3 * v), "不定積分の係数を確かめよう.")]
    st = f"$D:\\ {D}$ のとき, " if D else "$D$ を平面全体とするとき, "
    bad = x + [(P(v / 2), "$\\theta$ の範囲を確かめよう."), (P(4 * v), "計算を確かめよう."), (P(3 * v), "計算を確かめよう.")]
    w = float(L) * pi
    m = max(w * eval(e, dict(x=a + i / 20, exp=exp)) for i in range(0 if a else 1, 60))
    return mk("無限に広がる領域", "標準", f"{st}広義積分 ${dbl(f)}$ の値を求めよ.", P(v), bad, [f"${a}\\leqq r\\leqq b$ の部分で計算してから, $b\\to\\infty$ とする.", "$dxdy$ は $r\\,drd\\theta$ になる."], [f"$D$ は $r\\geqq {a},\\ {pi_tex(al)}\\leqq\\theta\\leqq {pi_tex(be)}$ と表される.", f"$\\displaystyle {pi_tex(L)}\\int_{{{a}}}^{{b}}{g}\\,dr$ で $b\\to\\infty$ とすると ${pi_tex(v)}$."],
              dict(kind="polinf", f=f, s=[float(a), float(al), float(be)]), impr(f"{w}*{e}", f"{w}*({G})", "inf", float(a), None, [-0.3, 6.0, -0.15 * m, 1.3 * m]))


def g_winf(rng):
    a, b = rng.choice([1, 2, 3, 4]), rng.choice([1, 2, 3, 4])
    k = rng.choice(["e", "r", "r3"])
    X, Y = ((f"x+{a}"), (f"y+{b}"))
    if k == "e":
        f, v, fv = f"e^{{-{co1(a)}x-{co1(b)}y}}", F(1, a * b), f"exp(-{a}*x-{b}*y)"
        A, B, g, G, gt, ht = F(1, a), F(1, b), f"exp(-{a}*x)", f"-exp(-{a}*x)/{a}", f"e^{{-{co1(a)}x}}", f"e^{{-{co1(b)}y}}"
        x = [(num(a * b), "$e^{-ax}$ の不定積分は $-\\dfrac1ae^{-ax}$ である."), (num(F(1, a + b)), "2つの定積分の積になる."), (num(F(1, a) + F(1, b)), "2つの定積分の和ではなく, 積になる.")]
    else:
        m = 2 if k == "r" else 3
        if m == 2 and {a, b} == {1, 2}:
            raise Retry
        f, fv = rf"\dfrac{{1}}{{({X})^2({Y})^{m}}}", f"1/((x+{a})**2*(y+{b})**{m})"
        A, B = F(1, a), F(1, (m - 1) * b ** (m - 1))
        v = A * B
        g, G, gt, ht = f"1/(x+{a})**2", f"-1/(x+{a})", rf"\dfrac{{1}}{{({X})^2}}", rf"\dfrac{{1}}{{({Y})^{m}}}"
        x = [(num(A + B), "2つの定積分の和ではなく, 積になる."), (num(-v), "不定積分の符号を確かめよう."), (num(F(1, a * a * b ** m)) if a * b > 1 else num(3 * v), "関数の値ではなく, 不定積分の値を代入する.")]
    bad = x + [(num(-v), "不定積分の符号を確かめよう."), (num(2 * v), "計算を確かめよう."), (num(v / 2), "計算を確かめよう."), (num(3 * v), "計算を確かめよう.")]
    return mk("x ≧ 0, y ≧ 0 での広義積分", "基本", f"$D:\\ x\\geqq 0,\\ y\\geqq 0$ のとき, 広義積分 ${dbl(f)}$ の値を求めよ.", num(v), bad, ["$0\\leqq x\\leqq c,\\ 0\\leqq y\\leqq c$ の部分で計算してから, $c\\to\\infty$ とする.", "$x$ の式と $y$ の式の積なので, 2つの定積分の積になる."],
              [f"$\\displaystyle\\int_0^{{\\infty}}{gt}\\,dx={tex_fr(A)}$, $\\displaystyle\\int_0^{{\\infty}}{ht}\\,dy={tex_fr(B)}$.", f"よって ${tex_fr(v)}$."], dict(kind="inf2", f=fv), impr(g, G, "inf", 0.0, None, [-0.3, 6.0, -0.15 * eval(g, dict(x=0, exp=exp)), 1.3 * eval(g, dict(x=0, exp=exp))], "x についての広義積分. "))


def spi(c):
    """c √π"""
    c = F(c)
    n = "" if abs(c.numerator) == 1 else str(abs(c.numerator))
    t = rf"{n}\sqrt{{\pi}}" if c.denominator == 1 else rf"\dfrac{{{n}\sqrt{{\pi}}}}{{{c.denominator}}}"
    return ("-" if c < 0 else "") + t, f"({c})*sqrt(pi)"


def g_gau(rng):
    k, c = rng.choice(["m", "d", "s"]), rng.choice([2, 3, 4, 5])
    full = rng.random() < 0.5
    w = 2 if full else 1
    if k == "m":
        if c == 3 and not full or c == 2 and not full:
            raise Retry
        e, ev, v, sub = f"-{c * c}x^2", f"exp(-{c * c}*x**2)", F(w, 2 * c), f"${c}x=t$"
    elif k == "d":
        if c == 2 and full:
            raise Retry
        e, ev, v, sub = rf"-\frac{{x^2}}{{{c * c}}}", f"exp(-(x**2)/{c * c})", F(w * c, 2), f"$x={c}t$"
    else:
        full, w = True, 2
        e, ev, v, sub = f"-(x-{c})^2", f"exp(-((x-{c})**2))", F(1), f"$x-{c}=t$"
    a = r"-\infty" if full else "0"
    K = F(w, 2)
    inv = K * K / v
    bad = [(spi(inv), "置換積分で $dx$ を $dt$ に直すときの係数を確かめよう."), (spi(v * 2) if not full else spi(v / 2), "積分する範囲を確かめよう."), (spi(K), "置換積分の係数を忘れていないか."), (P(v), "$\\displaystyle\\int_0^{\\infty}e^{-x^2}\\,dx=\\dfrac{\\sqrt{\\pi}}{2}$ である. 根号を忘れていないか."), (spi(v * 3), "計算を確かめよう.")]
    if k == "s":
        bad[2] = (spi(F(c)), "平行移動しても, 全体の積分の値は変わらない.")
    R = {"m": 2.0, "d": 3.0 * c, "s": c + 3.0}[k]
    return mk("e^(-x^2) の積分の応用", "基本", f"$\\displaystyle\\int_0^{{\\infty}}e^{{-x^2}}\\,dx=\\dfrac{{\\sqrt{{\\pi}}}}{{2}}$ を用いて, 広義積分 $\\displaystyle\\int_{{{a}}}^{{\\infty}}e^{{{e}}}\\,dx$ の値を求めよ.", spi(v), bad, [f"{sub} とおく."] + (["$e^{-x^2}$ は偶関数なので, $-\\infty$ から $\\infty$ までの値は $\\sqrt{\\pi}$ である."] if full else []),
              [f"{sub} とおくと ${'' if v == K else tex_fr(v / K)}\\displaystyle\\int_{{{a}}}^{{\\infty}}e^{{-t^2}}\\,dt={spi(v)[0]}$."], dict(kind="gau", e=ev, a=-1 if full else 0), dict(kind="area", e=ev, a=-R if full and k != "s" else c - 3.0 if k == "s" else 0.0, b=R, x=[(-R if full and k != "s" else c - 3.0 if k == "s" else 0.0) - 0.1 * R, 1.1 * R], area=False, note="端 t を右へ動かして, 面積が一定の値に近づく様子を見よう."))


def pwr(q):
    """1/(x^2+y^2)^q の TeX"""
    if q in QP:
        return QP[q]
    return r"\dfrac{1}{x^2+y^2}" if q == 1 else rf"\dfrac{{1}}{{(x^2+y^2)^{q}}}" if F(q).denominator == 1 else r"\dfrac{1}{(x^2+y^2)\sqrt{x^2+y^2}}"


def g_conv(rng):
    near = rng.random() < 0.5
    lo, hi = list(QP), [F(3, 2), F(2), F(3)]
    if near:
        q, W = rng.choice(lo), [F(1)] + rng.sample(hi, 2)
    else:
        q, W = rng.choice(hi), [F(1)] + rng.sample(lo, 2)
    D = r"x^2+y^2\leqq 1" if near else r"x^2+y^2\geqq 1"
    ex = lambda q: 1 - 2 * q                                                                  # noqa: E731
    r_ = lambda q: rf"\dfrac{{1}}{{r}}" if ex(q) == -1 else "1" if ex(q) == 0 else f"r^{{{'-' if ex(q) < 0 else ''}{frs(abs(ex(q)))}}}"     # noqa: E731
    why = lambda z: f"$r$ をかけると, 積分する関数は ${r_(z)}$ になる. " + ("$\\displaystyle\\int_{\\varepsilon}^1" if near else "$\\displaystyle\\int_1^a") + f"{r_(z) + chr(92) + ',' if r_(z) != '1' else ''}dr$ は限りなく大きくなる."          # noqa: E731
    m = 2 - 2 * q
    v = 2 / abs(m)
    c = 2 * pi
    g = impr(f"{c}*x**({float(1 - 2 * q)})", f"{c / float(m)}*x**({float(m)})", "a" if near else "inf", 0.0 if near else 1.0, 1.0 if near else None, [-0.1, 1.2, -0.3 * c, 2.2 * c] if near else [-0.3, 6.0, -0.2 * c, 1.3 * c])
    return mk("有限な値になる条件", "標準", f"$D:\\ {D}$ とする. $D$ における広義積分が有限な値に定まる関数を選べ.", (pwr(q), f"{float(q)}"), [((pwr(z), f"{float(z)}"), why(z)) for z in W], ["極座標に直すと, 関数に $r$ がかかる.", "$\\varepsilon\\leqq r\\leqq 1$ で計算して, $\\varepsilon\\to +0$ とする." if near else "$1\\leqq r\\leqq a$ で計算して, $a\\to\\infty$ とする."],
              [f"$r$ をかけると, 積分する関数は ${r_(q)}$ になり, $r$ の積分は有限な値 ${tex_fr(1 / abs(m))}$ に近づく.", f"広義積分の値は ${pi_tex(v)}$. ほかの3つは, 値が限りなく大きくなる."], dict(kind="conv", near=near), g)


# ------------------------------------------------------------
# 4. 2重積分のいろいろな応用
# ------------------------------------------------------------
def g_sset(rng):
    f = rng.choice([lambda: {(2, 0): rng.choice([1, 2]), (0, 2): sgn(rng, 1, 2)}, lambda: {(1, 1): rng.choice([1, 2, 3])}, lambda: {(2, 0): rng.choice([1, 2, 3]), (0, 1): sgn(rng, 1, 2, 3)}, lambda: {(1, 0): sgn(rng, 1, 2, 3), (0, 2): rng.choice([1, 2])}, lambda: {(3, 0): 1, (0, 1): rng.choice([1, 2])}])()
    a, b = dx(f), dy(f)
    one = {(0, 0): 1}
    N = add(add(mul(a, a), mul(b, b)), one)
    rt = lambda Q: (dbl(rf"\sqrt{{{ptex(Q)}}}"), f"sqrt({pval(Q)})")                          # noqa: E731
    bad = [(rt(add(N, one, -1)), "根号の中の $+1$ を忘れていないか."), ((dbl(par_(ptex(N))), f"({pval(N)})"), "根号を忘れていないか."), (rt(add(add(a, b), one)) if add(add(a, b), one) else rt(add(N, one)), "偏導関数は2乗してからたす."), (rt(add(mul(f, f), one)), "$z$ ではなく, $z$ の偏導関数を使う.")]
    bad = [z for z in bad if "()" not in z[0][0]]
    return mk("曲面積を表す2重積分", "基本", f"曲面 $z={ptex(f)}$ の, 領域 $D$ に対応する部分の面積を表す2重積分を選べ.", rt(N), bad, ["面積は $\\displaystyle\\iint_D\\sqrt{{z_x}^2+{z_y}^2+1}\\,dxdy$ である."], [f"$z_x={ptex(a)},\\ z_y={ptex(b)}$.", f"よって ${rt(N)[0]}$."], dict(kind="sset", f=pval(f)), surf(pval(f), (-1.0, 1.0), (0.5, 0.5)))


def root(n):
    """√n = k√m"""
    k = max(j for j in range(1, n + 1) if n % (j * j) == 0) if n < 400 else 1
    return k, n // (k * k)


def zr(c, n, p=False):
    """c √n (π)"""
    k, m = root(n)
    c = F(c) * k
    t = "" if m == 1 else rf"\sqrt{{{m}}}"
    if p:
        t += (r"\," if t else "") + r"\pi"
    u = "" if abs(c.numerator) == 1 and t else str(abs(c.numerator))
    s = (u + t) if c.denominator == 1 else rf"\dfrac{{{u + t}}}{{{c.denominator}}}"
    return ("-" if c < 0 else "") + s, f"({c})*sqrt({m})" + ("*pi" if p else "")


def g_spl(rng):
    p, q = rng.choice([(1, 1), (2, 2), (1, 2), (2, 1), (1, 0), (0, 2), (2, 3), (4, 8), (3, 1), (2, 0), (1, 3), (-1, 1), (1, -2), (-2, 2)])
    N = p * p + q * q + 1
    c = rng.choice([1, 2, 3, 4, 5, 6])
    k, a, b = rng.choice(["rect", "disc", "tri"]), rng.choice([1, 2, 3]), rng.choice([1, 2, 3, 4])
    if k == "rect":
        D, A, t, R = rect(0, a, 0, b), F(a * b), False, [0.0, float(a), 0.0, float(b)]
    elif k == "disc":
        D, A, t, R = rf"x^2+y^2\leqq {a * a}", F(a * a), True, [-float(a), float(a), -float(a), float(a)]
    else:
        D, A, t, R = rf"x\geqq 0,\ y\geqq 0,\ x+y\leqq {a}", F(a * a, 2), False, [0.0, float(a), 0.0, float(a)]
    z = f"{lin_tex([(p, 'x'), (q, 'y')])}+{c}"
    w = lambda x, n: zr(x, n, t)                                                              # noqa: E731
    bad = [(w(A, 1), "平面は傾いているので, $D$ の面積より大きくなる."), (w(A * N, 1), "根号を忘れていないか."), (w(A, N - 1), "根号の中の $+1$ を忘れていないか."), (w(2 * A, N), "$D$ の面積を確かめよう."), (w(A / 2, N), "$D$ の面積を確かめよう."), (w(3 * A, N), "計算を確かめよう.")]
    S_ = pi_tex(A) if t else tex_fr(A)
    e = f"({p})*x+({q})*y+{c}"
    V = [eval(e, dict(x=x, y=y)) for x in R[:2] for y in R[2:]]
    return mk("平面の一部の面積", "基本", f"平面 $z={z}$ の, $D:\\ {D}$ に対応する部分の面積を求めよ.", w(A, N), bad, ["$\\sqrt{{z_x}^2+{z_y}^2+1}$ は定数になる.", "定数の2重積分は, (定数)×($D$ の面積) である."],
              [f"$\\sqrt{{{f'({p})' if p < 0 else p}^2+{f'({q})' if q < 0 else q}^2+1}}={zr(1, N)[0]}$, $D$ の面積は ${S_}$.", f"よって ${w(A, N)[0]}$."], dict(kind="area3", f=e, N=N, A=f"({A})" + ("*pi" if t else "")), surf(e, (0.0, 1.0), ((R[0] + R[1]) / 2, (R[2] + R[3]) / 2), (min(V) - 0.5, max(V) + 0.5)) | dict(x=R[:2], y=R[2:], rot=3.7 if p + q < 0 else 0.55))


SP = [  # z の TeX, 式, c (√(1+c²r²)), r² の上端, m
    ("x^2+y^2", "x**2+y**2", 2, 6, 5), ("x^2-y^2", "x**2-y**2", 2, 2, 3), ("x^2-y^2", "x**2-y**2", 2, 6, 5), ("xy", "x*y", 1, 3, 2), ("xy", "x*y", 1, 8, 3), (r"\dfrac{x^2+y^2}{2}", "(x**2+y**2)/2", 1, 3, 2), (r"\dfrac{x^2+y^2}{2}", "(x**2+y**2)/2", 1, 8, 3),
    (r"\dfrac{x^2-y^2}{2}", "(x**2-y**2)/2", 1, 3, 2), ("2xy", "2*x*y", 2, 2, 3), ("2xy", "2*x*y", 2, 6, 5), (r"2x^2+2y^2", "2*x**2+2*y**2", 4, 3, 7),
]


def g_spar(rng):
    t, e, c, R2, m = rng.choice(SP)
    s, al, be = rng.choice(QS)
    L = F(be) - al
    v = L * F(m ** 3 - 1, 3 * c * c)
    R = rf"\sqrt{{{R2}}}"
    bad = [(P(L * F(m ** 3, 3 * c * c)), "下端の値を引くのを忘れていないか."), (P(v * 3), "$(1+c^2r^2)^{\\frac12}$ の積分の係数を確かめよう."), (P(L * F(R2, 2)), "これは $D$ の面積である. 曲面は曲がっているので, もっと大きい."), (P(v * 2), "積分の係数か, $\\theta$ の範囲を確かめよう."), (P(v / 2), "積分の係数か, $\\theta$ の範囲を確かめよう.")]
    w = sqrt(R2)
    Z = [eval(e, dict(x=x, y=y)) for x in (-w, 0, w) for y in (-w, 0, w)]
    Dm = rf"x^2+y^2\leqq {R2}" + (rf",\ {s}" if s else "")
    cc = f"{c * c if c > 1 else ''}r^2+1"
    return mk("曲面積", "標準", f"曲面 $z={t}$ の, $D:\\ {Dm}$ に対応する部分の面積を求めよ.", P(v), bad, [f"${{z_x}}^2+{{z_y}}^2+1$ は, 極座標で ${cc}$ になる.", "$r$ をかけて積分する."],
              [f"${itp(rf'{chr(92)}sqrt{{{cc}}}' + chr(92) + ',r', 0, R, al, be)}={pi_tex(L)}\\left[\\dfrac{{1}}{{{3 * c * c}}}({cc})^{{\\frac32}}\\right]_0^{{{R}}}={pi_tex(v)}$."], dict(kind="spar", e=e, s=[w, float(al), float(be)]), surf(e, (-w, w), (w / 2, w / 2), (min(Z), max(Z) + 0.1)))


def g_mean(rng):
    k, a, b = rng.choice(["rect", "tri", "low"]), rng.choice([1, 2, 3, 4]), rng.choice([1, 2, 3, 4])
    lo, hi = {"rect": ({}, con(b)), "tri": ({}, {(0, 0): a, (1, 0): -1}), "low": ({}, {(1, 0): 1})}[k]
    f = rng.choice([FN[0], FN[1], FN[2], FN[3], FN[4], lambda r: {(2, 0): r.choice([1, 3]), (0, 2): r.choice([1, 3])}])(rng)
    A = integ2(con(1), 0, a, lo, hi)
    R = integ2(f, 0, a, lo, hi)
    v = R / A
    if v == 0 or v.denominator > 12 or k == "rect" and list(f) == [(1, 1)] and f[1, 1] == 1:
        raise Retry
    bad = [(num(R), "2重積分の値を, $D$ の面積で割る."), (num(A), "これは $D$ の面積である."), (num(2 * v), "$D$ の面積を確かめよう."), (num(v / 2), "$D$ の面積を確かめよう."), (num(v + 1), "計算を確かめよう."), (num(v - 1), "計算を確かめよう."), (num(R * A), "$D$ の面積をかけるのではなく, 割る.")]
    D = rf"0\leqq x\leqq {a},\ 0\leqq y\leqq {show1(hi)}"
    return mk("平均", "基本", f"$D:\\ {D}$ における関数 $f(x,\\ y)={ptex(f)}$ の平均を求めよ.", num(v), bad, ["(2重積分の値)÷($D$ の面積) を計算する."], [f"${dbl(par_(ptex(f)))}={tex_fr(R)}$, $D$ の面積は ${tex_fr(A)}$.", f"よって, 平均は ${tex_fr(v)}$."], dict(kind="mean", f=pval(f), a=str(a), hi=val1(hi)), region(0, a, "0", val1(hi), f=pval(f)))


def ptp(x, y):
    """点の (TeX, 値)。x, y は (TeX, 値)"""
    return rf"\left({x[0]},\ {y[0]}\right)", f"({x[1]})+1000*({y[1]})"


def g_cen(rng):
    k, a, b = rng.choice(["tri", "par", "low", "disc", "btw", "low"]), rng.choice([1, 2, 3]), rng.choice([1, 2, 3, 4, 6])
    X = (1, 0)
    if k == "disc":
        sd, sx, sy = rng.choice([(r"x\geqq 0", 1, 0), (r"x\leqq 0", -1, 0), (r"y\leqq 0", 0, -1), (r"x\leqq 0,\ y\geqq 0", -1, 1), (r"x\geqq 0,\ y\leqq 0", 1, -1), (r"x\leqq 0,\ y\leqq 0", -1, -1)])
        q = F(4 * a, 3)
        w = lambda c, s: (("0", "0") if s == 0 else (("-" if s < 0 else "") + rf"\dfrac{{{c.numerator}}}{{{'' if c.denominator == 1 else c.denominator}\pi}}", f"({s * c})/pi"))                # noqa: E731
        G = lambda c, s=1: ptp(w(c, sx * s), w(c, sy * s))                                    # noqa: E731
        h = F(a, 2)
        bad = [(ptp(num(h * sx), num(h * sy)), "半径の中点ではない. 2重積分で平均を求める."), (G(q / 2), "$D$ の面積を確かめよう."), (G(q, -1), "図をかいて, 符号を確かめよう."), (G(2 * q), "$D$ の面積を確かめよう.")]
        ar = pi_tex(F(a * a, 2 if 0 in (sx, sy) else 4))
        lo, hi = ("0" if sy > 0 else f"-sqrt(Abs({a * a}-x**2))"), ("0" if sy < 0 else f"sqrt(Abs({a * a}-x**2))")
        g = region(-a if sx <= 0 else 0, a if sx >= 0 else 0, lo, hi) | dict(G=[float(q) * sx / pi, float(q) * sy / pi])
        return mk("重心", "標準", f"$D:\\ x^2+y^2\\leqq {a * a},\\ {sd}$ で表される図形の重心の座標を求めよ.", G(q), bad, ["$x$ 座標の平均, $y$ 座標の平均を, 極座標を用いて求める.", "対称な図形では, 重心は対称の軸の上にある."],
                  [f"$D$ の面積は ${ar}$." + (" 対称性より, 1つの座標は $0$." if 0 in (sx, sy) else ""), f"極座標で計算すると, 重心は ${G(q)[0]}$."], dict(kind="cen", lo=lo, hi=hi, r=[g["a"], g["b"]]), g)
    l = 0                                                                                     # noqa: E741
    if k == "tri":
        m = F(b, a)
        lo, hi, nm = {}, {(0, 0): b, X: -m}, f"直線 $y={b}{lin_tex([(-m, 'x')])}$ と $x$ 軸, $y$ 軸で囲まれた図形"
        if (a, b) == (1, 2):
            raise Retry
    elif k == "par":
        if a == 2:
            raise Retry
        l, lo, hi, nm = -a, {}, {(0, 0): a * a, (2, 0): -1}, f"放物線 $y={a * a}-x^2$ と $x$ 軸で囲まれた図形"          # noqa: E741
    elif k == "low":
        n = rng.choice([1, 2, 2, 3])
        a = rng.choice([1, 2]) if n > 1 else a
        if (n, a) == (2, 1):
            raise Retry
        c = rng.choice([1, 2, 3])
        lo, hi, nm = {}, {(n, 0): c}, f"{'直線' if n == 1 else '曲線'} $y={ptex({(n, 0): c})}$, $x$ 軸, 直線 $x={a}$ で囲まれた図形"
    else:
        if a == 1:
            raise Retry
        lo, hi, nm = {(2, 0): 1}, {X: a}, f"放物線 $y=x^2$ と直線 $y={a}x$ で囲まれた図形"
    A, Mx, My = (integ2(z, l, a, lo, hi) for z in (con(1), {X: 1}, {(0, 1): 1}))
    gx, gy = Mx / A, My / A
    G = lambda u, v: ptp(num(u), num(v))                                                      # noqa: E731
    bad = [(G(gx, 2 * gy), "$\\displaystyle\\int y\\,dy=\\dfrac12y^2$ の $\\dfrac12$ を忘れていないか."), (G(Mx, My), "2重積分の値を, 図形の面積で割る."), (G(gy, gx), "$x$ 座標と $y$ 座標が入れかわっている."), (G(F(l + a, 2), max(at1(hi, l, a)) / F(2)), "図形を囲む長方形の中心ではない."), (G(gx, gy / 2), "計算を確かめよう."), (G(gx + 1, gy), "計算を確かめよう.")]
    g = region(l, a, val1(lo), val1(hi)) | dict(G=[float(gx), float(gy)])
    return mk("重心", "標準", f"{nm}の重心の座標を求めよ.", G(gx, gy), bad, ["図形の面積と, $x,\\ y$ の2重積分を求める.", "それぞれの2重積分を面積で割る."],
              [f"面積は ${tex_fr(A)}$, $\\displaystyle\\iint_Dx\\,dxdy={tex_fr(Mx)}$, $\\displaystyle\\iint_Dy\\,dxdy={tex_fr(My)}$.", f"よって ${G(gx, gy)[0]}$."], dict(kind="cen", lo=val1(lo), hi=val1(hi), r=[float(l), float(a)]), g)


def at1(Q, l, a):                                                                             # noqa: E741
    return [sum(F(c) * F(x) ** i for (i, _), c in Q.items()) for x in (F(l), F(l + a, 2), F(a))]


REGISTRY_PZ = [
    ProblemType("pz_set", "極座標に直した式", "基本", g_pset),
    ProblemType("pz_pow", "原点からの距離の関数", "基本", g_pow),
    ProblemType("pz_trig", "x, y をふくむ関数", "標準", g_trig),
    ProblemType("pz_exp", "指数関数・分数関数・無理関数", "標準", g_pexp),
    ProblemType("pz_vol", "立体の体積", "標準", g_pvol),
]
REGISTRY_JC = [
    ProblemType("jc_jac", "ヤコビアン", "基本", g_jac),
    ProblemType("jc_area", "領域の面積", "基本", g_area),
    ProblemType("jc_lin", "1次式による変数変換", "標準", g_lin),
    ProblemType("jc_ell", "楕円の領域", "標準", g_ell),
]
REGISTRY_WI = [
    ProblemType("wi_inf", "x ≧ 0, y ≧ 0 での広義積分", "基本", g_winf),
    ProblemType("wi_gau", "e^(-x^2) の積分の応用", "基本", g_gau),
    ProblemType("wi_pt", "原点で定義されない関数", "標準", g_wpt),
    ProblemType("wi_pol", "無限に広がる領域", "標準", g_wpol),
    ProblemType("wi_conv", "有限な値になる条件", "標準", g_conv),
]
REGISTRY_SA = [
    ProblemType("sa_set", "曲面積を表す2重積分", "基本", g_sset),
    ProblemType("sa_pl", "平面の一部の面積", "基本", g_spl),
    ProblemType("sa_mean", "平均", "基本", g_mean),
    ProblemType("sa_par", "曲面積", "標準", g_spar),
    ProblemType("sa_cen", "重心", "標準", g_cen),
]


def tab_polar():
    render("dblpolar", REGISTRY_PZ, "演習 — 極座標による2重積分", IV)


def tab_change():
    render("dblchange", REGISTRY_JC, "演習 — 変数変換", IV)


def tab_improper():
    render("dblimpr", REGISTRY_WI, "演習 — 広義積分", IV)


def tab_apply():
    render("dblapply", REGISTRY_SA, "演習 — 2重積分のいろいろな応用", IV)
