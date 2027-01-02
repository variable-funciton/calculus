"""数学IIIB 2章 2節 の演習(1. 高次偏導関数, 2. 極大・極小, 3. 陰関数の微分法, 4. 条件つき極値問題, 5. 包絡線)

REGISTRY_HP 基本:整式 / 合成関数　標準:積・商など / 直線に沿った第2次導関数
REGISTRY_XT 基本:極値をとり得る点 / 極値の判定　標準:2次関数の極値 / 3次関数の極値
REGISTRY_IP 基本:dy/dx / 接線の傾き　標準:3変数の陰関数 / 接平面
REGISTRY_CX 基本:成り立つ関係式 / 円の上の1次式　標準:楕円の上の xy / 文章題
REGISTRY_NV 基本:α での偏微分 / 直線群　標準:分数を含む直線群 / 円群・放物線群
Choice.value は検算用の式。graph は worksheet.py の surf, level2。
"""
import re
from fractions import Fraction
from math import gcd

from topics.courses import IIIB
from topics.ex_core import ProblemType, Retry, lin_tex, render, tex_fr
from topics.ex_ode1 import co1, neg, plus
from topics.ex_ode1 import mk as mk0
from topics.ex_part1 import add, at, dx, dy, mul, pt, ptex, pval, sgn, surf

F = Fraction


def mk(title, level, st, ok, bad, hints, sol, meta, graph=None):
    """ex_ode1.mk の前に, \\alpha の直後に文字がくるところへ空白を入れる"""
    c = lambda t: re.sub(r"\\alpha(?=[A-Za-z])", r"\\alpha ", t)                              # noqa: E731
    return mk0(title, level, c(st), (c(ok[0]), ok[1]), [((c(z[0]), z[1]), c(w)) for z, w in bad], [c(h) for h in hints], [c(t) for t in sol], meta, graph)


def num(z):
    return tex_fr(z), str(F(z))


# ------------------------------------------------------------
# 1. 高次偏導関数
# ------------------------------------------------------------
ORD = {"xx": "$x$ で2回偏微分する.", "xy": "先に $x$ で, 次に $y$ で偏微分する.", "yy": "$y$ で2回偏微分する."}


def d2(P, w):
    for v in w:
        P = dx(P) if v == "x" else dy(P)
    return P


def g_hpol(rng):
    P = {(rng.choice([2, 3, 4]), rng.choice([1, 2])): sgn(rng, 1, 2, 3), (rng.choice([1, 2]), 3): sgn(rng, 1, 2), rng.choice([(1, 1), (2, 0), (0, 2), (3, 0)]): sgn(rng, 1, 2, 3, 5)}
    if len(P) < 3:
        raise Retry
    w = rng.choice(["xx", "xy", "yy"])
    Z = lambda Q: (f"z_{{{w}}}={ptex(Q)}", pval(Q))                                         # noqa: E731
    ok = d2(P, w)
    if not ok:
        raise Retry
    o = [q for q in ("xx", "xy", "yy") if q != w]
    bad = [(Z(d2(P, q)), f"これは $z_{{{q}}}$ である. 添字の順に偏微分する.") for q in o] + [(Z(d2(P, w[0])), "まだ1回しか偏微分していない."), (Z(mul(d2(P, w[0]), {(0, 0): 2})), "もう1回, 偏微分する."), (Z(add(ok, {(0, 0): 1})), "計算を確かめよう.")]
    return mk("整式の第2次偏導関数", "基本", f"関数 $z={ptex(P)}$ の第2次偏導関数 $z_{{{w}}}$ を求めよ.", Z(ok), [b for b in bad if b[0][1] != "0"], [ORD[w]], [f"$z_{w[0]}={ptex(d2(P, w[0]))}$.", f"これを ${w[1]}$ で偏微分して $z_{{{w}}}={ptex(ok)}$."], dict(kind="d2", f=pval(P), w=w), surf(pval(P), 1.5, (1, 0.5)))


def g_hcmp(rng):
    a, b = sgn(rng, 1, 2, 3, 4), sgn(rng, 1, 2, 3, 4)
    g = rng.choice(["sin", "cos", "exp"])
    w = rng.choice(["xx", "xy", "yy"])
    u = {(1, 0): a, (0, 1): b}
    ut, uv = ptex(u), pval(u)
    T = (lambda k: (f"{co1(k)}e^{{{ut}}}", f"({k})*exp({uv})")) if g == "exp" else (lambda k: (rf"{co1(k)}\{g}({ut})", f"({k})*{g}({uv})"))
    h = {"sin": "cos", "cos": "sin", "exp": "exp"}[g]
    T1 = T if g == "exp" else (lambda k: (rf"{co1(k)}\{h}({ut})", f"({k})*{h}({uv})"))
    s = 1 if g == "exp" else -1
    c = {"xx": a * a, "xy": a * b, "yy": b * b}
    Z = lambda z: (f"z_{{{w}}}={z[0]}", z[1])                                               # noqa: E731
    d1 = a if w[0] == "x" else b
    s1 = -1 if g == "cos" else 1
    bad = [(Z(T(-s * c[w])), "符号を確かめよう." if g == "exp" else "$\\sin,\\ \\cos$ を2回微分すると符号が変わる.")] + [(Z(T(s * c[q])), f"これは $z_{{{q}}}$ である.") for q in c if q != w] + [(Z(T1(s1 * d1)), "まだ1回しか偏微分していない."), *([(Z(T(s * (a + b))), "偏微分するたびに, 中の関数の係数をかける.")] if a + b else []), (Z(T(2 * s * c[w])), "係数を確かめよう.")]
    z1 = T1(s1 * d1)
    return mk("合成関数の第2次偏導関数", "基本", f"関数 $z={T(1)[0]}$ の第2次偏導関数 $z_{{{w}}}$ を求めよ.", Z(T(s * c[w])), bad, [ORD[w], f"中の関数 ${ut}$ を偏微分したものを, そのつどかける."], [f"$z_{w[0]}={z1[0]}$.", f"これを ${w[1]}$ で偏微分して $z_{{{w}}}={T(s * c[w])[0]}$."], dict(kind="d2", f=T(1)[1], w=w), surf(T(1)[1], 1.5 if g != "exp" else 0.8, (0.5, 0.5)))


MIX = [  # z, z_x, {xx, xy} の正解と, その誤答の1つ
    lambda k: (rf"\sin {co1(k)}xy", f"sin({k}*x*y)", rf"{co1(k)}y\cos {co1(k)}xy", (rf"-{co1(k * k)}y^2\sin {co1(k)}xy", f"-{k * k}*y**2*sin({k}*x*y)"), (rf"{co1(k)}\cos {co1(k)}xy-{co1(k * k)}xy\sin {co1(k)}xy", f"{k}*cos({k}*x*y)-{k * k}*x*y*sin({k}*x*y)"), (rf"-{co1(k * k)}xy\sin {co1(k)}xy", f"-{k * k}*x*y*sin({k}*x*y)"), (rf"{co1(k)}\cos {co1(k)}xy", f"{k}*cos({k}*x*y)")),
    lambda k: (rf"e^{{{co1(k)}xy}}", f"exp({k}*x*y)", rf"{co1(k)}ye^{{{co1(k)}xy}}", (rf"{co1(k * k)}y^2e^{{{co1(k)}xy}}", f"{k * k}*y**2*exp({k}*x*y)"), (rf"{co1(k)}({co1(k)}xy+1)e^{{{co1(k)}xy}}", f"{k}*({k}*x*y+1)*exp({k}*x*y)"), (rf"{co1(k * k)}xye^{{{co1(k)}xy}}", f"{k * k}*x*y*exp({k}*x*y)"), (rf"{co1(k)}e^{{{co1(k)}xy}}", f"{k}*exp({k}*x*y)")),
    lambda k: (rf"\log(x^2+{co1(k)}y^2)", f"log(x**2+{k}*y**2)", rf"\dfrac{{2x}}{{x^2+{co1(k)}y^2}}", (rf"\dfrac{{{'2(y^2-x^2)' if k == 1 else f'{2 * k}y^2-2x^2'}}}{{(x^2+{co1(k)}y^2)^2}}", f"({2 * k}*y**2-2*x**2)/(x**2+{k}*y**2)**2"), (rf"-\dfrac{{{4 * k}xy}}{{(x^2+{co1(k)}y^2)^2}}", f"-{4 * k}*x*y/(x**2+{k}*y**2)**2"), (rf"\dfrac{{{4 * k}xy}}{{(x^2+{co1(k)}y^2)^2}}", f"{4 * k}*x*y/(x**2+{k}*y**2)**2"), (rf"\dfrac{{2}}{{x^2+{co1(k)}y^2}}", f"2/(x**2+{k}*y**2)")),
    lambda k: (rf"\dfrac{{{k + 1}x^2}}{{y}}", f"{k + 1}*x**2/y", rf"\dfrac{{{2 * k + 2}x}}{{y}}", (rf"\dfrac{{{2 * k + 2}}}{{y}}", f"{2 * k + 2}/y"), (rf"-\dfrac{{{2 * k + 2}x}}{{y^2}}", f"-{2 * k + 2}*x/y**2"), (rf"\dfrac{{{2 * k + 2}x}}{{y^2}}", f"{2 * k + 2}*x/y**2"), (f"{2 * k + 2}x", f"{2 * k + 2}*x")),
    lambda k: (r"x^3\log y", "x**3*log(y)", r"3x^2\log y", (r"6x\log y", "6*x*log(y)"), (r"\dfrac{3x^2}{y}", "3*x**2/y"), (r"\dfrac{6x}{y}", "6*x/y"), (r"-\dfrac{x^3}{y^2}", "-x**3/y**2")),
]


def g_hmix(rng):
    z, zv, zx, A, B, e1, e2 = rng.choice(MIX)(rng.choice([1, 2, 3]))
    w = rng.choice(["xx", "xy", "xy"])
    ok, o = (A, B) if w == "xx" else (B, A)
    Z = lambda q: (f"z_{{{w}}}={q[0]}", q[1])                                               # noqa: E731
    bad = [(Z(o), f"これは $z_{{{'xy' if w == 'xx' else 'xx'}}}$ である."), (Z(e1), "積や商の微分で, 一方の項を忘れていないか. 符号も確かめよう."), (Z(e2), "積や商の微分で, 一方の項を忘れていないか.")]
    return mk("いろいろな関数の第2次偏導関数", "標準", f"関数 $z={z}$ の第2次偏導関数 $z_{{{w}}}$ を求めよ.", Z(ok), bad, [ORD[w], "2回目の偏微分で, 積や商の微分の公式が必要か確かめよう."], [f"$z_x={zx}$.", f"これを ${w[1]}$ で偏微分して $z_{{{w}}}={ok[0]}$."], dict(kind="d2", f=zv, w=w), surf(zv, (0.3, 2.0), (1, 1)))


def g_hdt(rng):
    A, B, C = rng.choice([0, 1, 2, 3, -1, -2]), sgn(rng, 1, 2, 3), rng.choice([0, 1, 2, -1, -2])
    h, k, a, b = sgn(rng, 1, 2, 3), sgn(rng, 1, 2, 3), rng.randint(0, 3), rng.randint(0, 3)
    P = {q: v for q, v in {(2, 0): A, (1, 1): B, (0, 2): C}.items() if v}
    v = 2 * A * h * h + 2 * h * k * B + 2 * C * k * k
    L = lambda p, q: lin_tex([(F(q), "t")], 0) if p == 0 else f"{p}{lin_tex([(F(1), '@'), (F(q), 't')])[1:]}"                  # noqa: E731
    bad = [(num(2 * A * h * h + h * k * B + 2 * C * k * k), "真ん中の項は $2hkz_{xy}$ である."), (num(2 * A * h * h + 2 * C * k * k), "$z_{xy}$ の項を忘れていないか."), (num(2 * A * h + 2 * B + 2 * C * k), "$h^2,\\ 2hk,\\ k^2$ をかける."), (num(2 * A * h * h - 2 * h * k * B + 2 * C * k * k), "$hk$ の符号を確かめよう."), (num(v + 2), "計算を確かめよう."), (num(F(v, 2)), "第2次偏導関数の値を確かめよう."), (num(v - 4), "計算を確かめよう.")]
    Z = lambda z: (r"\dfrac{d^2z}{dt^2}=" + z[0], z[1])                                     # noqa: E731
    X, Y = f"({a}+({h})*t)", f"({b}+({k})*t)"
    return mk("直線に沿った第2次導関数", "標準", f"$z={ptex(P)},\\ x={L(a, h)},\\ y={L(b, k)}$ のとき, $\\dfrac{{d^2z}}{{dt^2}}$ を求めよ.", Z(num(v)), [(Z(z), w) for z, w in bad], ["$\\dfrac{d^2z}{dt^2}=h^2z_{xx}+2hkz_{xy}+k^2z_{yy}$."], [f"$z_{{xx}}={2 * A},\\ z_{{xy}}={B},\\ z_{{yy}}={2 * C}$, $h={h},\\ k={k}$.", f"$\\dfrac{{d^2z}}{{dt^2}}={h * h}\\cdot({2 * A})+2\\cdot({h * k})\\cdot({B})+{k * k}\\cdot({2 * C})={v}$."],
              dict(kind="dt2", f=f"({A})*{X}**2+({B})*{X}*{Y}+({C})*{Y}**2"), surf(pval(P), 3.0, (a if a < 3 else 2, b if b < 3 else 2)))


# ------------------------------------------------------------
# 2. 極大・極小
# ------------------------------------------------------------
def quad(rng):
    """極値をとり得る点 (p, q) が整数の2次式"""
    a, b, c = sgn(rng, 1, 2), sgn(rng, 1, 2, 3), sgn(rng, 1, 2)
    p, q = rng.choice([0, 1, 2, 3, -1, -2]), rng.choice([1, 2, 3, -1, -2])
    if 4 * a * c == b * b or p == q:
        raise Retry
    P = {(2, 0): a, (1, 1): b, (0, 2): c, (1, 0): -(2 * a * p + b * q), (0, 1): -(b * p + 2 * c * q), (0, 0): rng.choice([0, 0, 1, 2, -3])}
    return {k: v for k, v in P.items() if v}, p, q, 4 * a * c - b * b


def g_xpt(rng):
    P, p, q, H = quad(rng)
    T = lambda a, b: (pt(a, b), f"({a})+({b})*1.4142")                                       # noqa: E731
    bad = [(T(-p, -q), "連立方程式を解くとき, 移項の符号を確かめよう."), (T(q, p), "$x$ 座標と $y$ 座標が入れかわっている."), (T(p, -q), "$y$ 座標の符号を確かめよう."), (T(0, 0), "$z_x=0,\\ z_y=0$ を満たすか, 代入して確かめよう."), (T(p + 1, q), "$z_x=0,\\ z_y=0$ を満たすか, 代入して確かめよう."), (T(p, q + 1), "$z_x=0,\\ z_y=0$ を満たすか, 代入して確かめよう.")]
    return mk("極値をとり得る点", "基本", f"関数 $z={ptex(P)}$ が極値をとり得る点を求めよ.", T(p, q), bad, ["$z_x=0,\\ z_y=0$ を連立して解く."], [f"$z_x={ptex(dx(P))}=0$, $z_y={ptex(dy(P))}=0$.", f"これを解いて $x={p},\\ y={q}$."], dict(kind="crit", f=pval(P), p=p, q=q), surf(pval(P), 4.0, (p, q), plane=True))


KIND = [(r"\text{極小}", "0"), (r"\text{極大}", "1"), (r"\text{極値をとらない}", "2"), (r"\text{この判定法では決まらない}", "3")]


def g_xcls(rng):
    w = rng.choice([0, 1, 2, 2, 3])
    for _ in range(200):
        A, B, C = sgn(rng, 1, 2, 3, 4, 6), rng.randint(-5, 5), sgn(rng, 1, 2, 3, 4, 6)
        H = A * C - B * B
        if (H == 0 and w == 3) or (H > 0 and w == (0 if A > 0 else 1)) or (H < 0 and w == 2):
            break
    else:
        raise Retry
    a, b = rng.randint(-2, 3), rng.randint(-2, 3)
    why = {0: "$H>0$ で $f_{xx}>0$ のときである.", 1: "$H>0$ で $f_{xx}<0$ のときである.", 2: "$H<0$ のときである.", 3: "$H=0$ のときである. $H$ を計算しよう."}
    bad = [(KIND[i], "これは, " + why[i]) for i in range(4) if i != w]
    e = f"({F(A, 2)})*(x-({a}))**2+({B})*(x-({a}))*(y-({b}))+({F(C, 2)})*(y-({b}))**2"
    r = {0: f"$H>0$ で $f_{{xx}}={A}>0$ なので, 極小である.", 1: f"$H>0$ で $f_{{xx}}={A}<0$ なので, 極大である.", 2: "$H<0$ なので, 極値をとらない.", 3: "$H=0$ なので, この判定法では決まらない."}[w]
    return mk("極値の判定", "基本", f"$f(x,\\ y)$ が点 ${pt(a, b)}$ で $f_x=f_y=0$ を満たし, この点で $f_{{xx}}={A},\\ f_{{xy}}={B},\\ f_{{yy}}={C}$ であるとする. 点 ${pt(a, b)}$ における $f(x,\\ y)$ について, 正しいものを選べ.", KIND[w], bad, ["$H=f_{xx}f_{yy}-\\{f_{xy}\\}^2$ の符号を調べる.", "$H>0$ のときは, $f_{xx}$ の符号も調べる."],
              [f"$H={A}\\cdot{'(' + str(C) + ')' if C < 0 else ' ' + str(C)}-{'(' + str(B) + ')' if B < 0 else B}^2={H}$.", r], dict(kind="cls", A=A, B=B, C=C), surf(e, (a - 2, a + 2), (a, b)) | dict(y=[b - 2.0, b + 2.0], z=[-10.0, 10.0]))


def EX(k, v, p=None, q=None):
    """極値の文の (TeX, 値)"""
    s = "" if p is None else rf"\text{{点 }}{pt(p, q)}\text{{ で}}"
    return s + rf"\text{{{'極小' if k else '極大'}値 }}{{{tex_fr(v)}}}", f"({F(v)})+{1000 if k else 2000}" + ("" if p is None else f"+({p})*31.7+({q})*53.3")


NOX = (r"\text{極値をとらない}", "0.123")


def g_xval(rng):
    P, p, q, H = quad(rng)
    v, A = at(P, p, q), 2 * P[(2, 0)]
    mn = A > 0
    c = P.get((0, 0), 0)
    if H < 0 and rng.random() < 0.6:
        raise Retry
    if H > 0:
        ok, bad = EX(mn, v), [(EX(not mn, v), "$z_{xx}$ の符号を確かめよう."), (NOX, "$H$ の符号を確かめよう."), (EX(mn, c) if c != v else EX(mn, v + 1), "極値をとり得る点の座標を, もとの式に代入する."), (EX(mn, -v) if v else EX(mn, 2), "計算を確かめよう."), (EX(mn, v + 2), "計算を確かめよう.")]
        s = f"$H={H}>0,\\ z_{{xx}}={A}{'>' if mn else '<'}0$ なので, {'極小' if mn else '極大'}値 ${tex_fr(v)}$ をとる."
    else:
        ok, bad = NOX, [(EX(mn, v), "$z_{xx}$ の符号だけでなく, $H$ の符号を確かめよう."), (EX(not mn, v), "$H$ の符号を確かめよう."), (EX(mn, v + 1), "$H$ の符号を確かめよう.")]
        s = f"$H={H}<0$ なので, 極値をとらない."
    return mk("2次関数の極値", "標準", f"関数 $z={ptex(P)}$ の極値を調べよ.", ok, bad, ["$z_x=0,\\ z_y=0$ を満たす点を求める.", "その点で $H=z_{xx}z_{yy}-(z_{xy})^2$ と $z_{xx}$ の符号を調べる."],
              [f"$z_x={ptex(dx(P))}=0$, $z_y={ptex(dy(P))}=0$ を解いて $x={p},\\ y={q}$.", f"$z_{{xx}}={A},\\ z_{{xy}}={P[(1, 1)]},\\ z_{{yy}}={2 * P[(0, 2)]}$. {s}"], dict(kind="ext", f=pval(P)), surf(pval(P), 4.0, (p, q), plane=True))


def g_xcub(rng):
    a, b, s = rng.choice([1, 2, 3]), rng.choice([0, 1, 2, -1, -2]), rng.choice([1, -1])
    c = rng.choice([0, 1, -1, 2])
    sw = rng.random() < 0.4                                                                  # x と y を入れかえる
    P = {(3, 0): 1, (0, 2): s, (1, 0): -3 * a * a, (0, 1): -2 * s * b, (0, 0): s * b * b + c}
    P = {(k[1], k[0]) if sw else k: v for k, v in P.items() if v}
    mn = s > 0
    X = a if mn else -a
    v = X ** 3 - 3 * a * a * X + c
    o = 2 * X ** 3 + c
    E = lambda k, v, x, y: EX(k, v, *((y, x) if sw else (x, y)))                              # noqa: E731
    bad = [(E(mn, o, -X, b), "この点では $H<0$ なので, 極値をとらない."), (E(not mn, v, X, b), "第2次偏導関数の符号を確かめよう."), (E(not mn, o, -X, b), "この点では $H<0$ なので, 極値をとらない."), (E(mn, v + 1, X, b), "極値を計算しなおそう.")]
    m, n = ("y", "x") if sw else ("x", "y")
    Q = lambda x, y: pt(*((y, x) if sw else (x, y)))                                          # noqa: E731
    return mk("3次関数の極値", "標準", f"関数 $z={ptex(P)}$ の極値について, 正しいものを選べ.", E(mn, v, X, b), bad, ["$z_x=0,\\ z_y=0$ を満たす点は2つある.", "それぞれの点で $H$ の符号を調べる."],
              [f"$z_{m}=3{m}^2-{3 * a * a}=0$, $z_{n}={ptex(dx(P) if sw else dy(P))}=0$ より, 極値をとり得る点は ${Q(a, b)},\\ {Q(-a, b)}$.", f"$z_{{{m}{m}}}=6{m},\\ z_{{xy}}=0,\\ z_{{{n}{n}}}={2 * s}$ より $H={12 * s}{m}$. 点 ${Q(-X, b)}$ では $H<0$ で, 極値をとらない.", f"点 ${Q(X, b)}$ では $H>0,\\ z_{{{m}{m}}}{'>' if mn else '<'}0$ なので, {'極小' if mn else '極大'}値 ${v}$ をとる."],
              dict(kind="ext", f=pval(P)), surf(pval(P), a + 2.0, (b, X) if sw else (X, b), plane=True))


# ------------------------------------------------------------
# 3. 陰関数の微分法
# ------------------------------------------------------------
def frac(N, D, s=-1):
    """s N/D の (TeX, 値)。N, D は整式。共通の約数で約分する"""
    g = 0
    for v in list(N.values()) + list(D.values()):
        g = gcd(g, int(v))
    N, D = {k: v // g for k, v in N.items()}, {k: v // g for k, v in D.items()}
    if neg(ptex(N)):
        N, s = {k: -v for k, v in N.items()}, -s
    if neg(ptex(D)):
        D, s = {k: -v for k, v in D.items()}, -s
    return rf"{'-' if s < 0 else ''}\dfrac{{{ptex(N)}}}{{{ptex(D)}}}", f"({s})*({pval(N)})/({pval(D)})"


DYX = r"\dfrac{dy}{dx}"


def curve(rng):
    """(f, 曲線の上の整数の点)"""
    i, j = rng.choice([(2, 2), (3, 2), (2, 3), (3, 3), (4, 2), (2, 4)])
    P = {(i, 0): sgn(rng, 1, 1, 2, 3), (0, j): sgn(rng, 1, 1, 2), (1, 1): sgn(rng, 1, 2, 3)}
    a, b = rng.choice([1, 2, -1]), rng.choice([1, 2, -1, -2])
    c = at(P, a, b)
    if c == 0 or abs(c) > 20:
        raise Retry
    return P, a, b, c


def level(Q, c, **k):
    return dict(kind="level2", e=f"{pval(Q)}-({c})", **k)


def g_idy(rng):
    P, a, b, c = curve(rng)
    fx, fy = dx(P), dy(P)
    Z = lambda z: (f"{DYX}={z[0]}", z[1])                                                     # noqa: E731
    nx = {k: v for k, v in P.items() if k != (1, 1)}
    bad = [(Z(frac(fx, fy, 1)), "マイナスをつけ忘れていないか."), (Z(frac(fy, fx)), "分子と分母が入れかわっている. 分子が $f_x$ である."), (Z(frac(dx(nx), dy(nx))), "$xy$ の項の偏微分を忘れていないか."), (Z(frac(fy, fx, 1)), "$f_x$ と $f_y$ の位置と, 符号を確かめよう.")]
    return mk("陰関数の導関数", "基本", f"方程式 ${ptex(P)}={c}$ で定まる $x$ の関数 $y$ について, ${DYX}$ を求めよ.", Z(frac(fx, fy)), bad, [f"$f={ptex(P)}{'-' if c > 0 else '+'}{abs(c)}$ とおく.", f"${DYX}=-\\dfrac{{f_x}}{{f_y}}$."], [f"$f_x={ptex(fx)},\\ f_y={ptex(fy)}$.", f"よって ${Z(frac(fx, fy))[0]}$."],
              dict(kind="idy", f=pval(P)), level(P, c, view=[a - 4, a + 4, b - 2.4, b + 2.4], P=[a, b], note="方程式の表す曲線と, 曲線上の1点での接線."))


def g_isl(rng):
    P, a, b, c = curve(rng)
    p, q = at(dx(P), a, b), at(dy(P), a, b)
    if p == 0 or q == 0:
        raise Retry
    m = -p / q
    bad = [(num(-m), "マイナスを忘れていないか, 符号を確かめよう."), (num(1 / m), "分子と分母が入れかわっている."), (num(-1 / m), "分子が $f_x$, 分母が $f_y$ で, 前にマイナスがつく."), (num(m + 1), "計算を確かめよう."), (num(m - 1), "計算を確かめよう."), (num(2 * m), "計算を確かめよう.")]
    return mk("曲線の接線の傾き", "基本", f"曲線 ${ptex(P)}={c}$ 上の点 ${pt(a, b)}$ における接線の傾きを求めよ.", num(m), bad, [f"接線の傾きは ${DYX}=-\\dfrac{{f_x}}{{f_y}}$ の値である."], [f"$f={ptex(P)}{'-' if c > 0 else '+'}{abs(c)}$ とおくと $f_x={ptex(dx(P))},\\ f_y={ptex(dy(P))}$.", f"点 ${pt(a, b)}$ で $f_x={tex_fr(p)},\\ f_y={tex_fr(q)}$ なので, 傾きは $-\\dfrac{{f_x}}{{f_y}}={tex_fr(m)}$."],
              dict(kind="isl", f=pval(P), a=a, b=b), level(P, c, view=[a - 4, a + 4, b - 2.4, b + 2.4], P=[a, b], note="曲線と, 指定された点での接線."))


def t3(P):
    """3変数の整式 {(i, j, k): 係数} の TeX と値"""
    m = lambda q: "".join("" if n == 0 else v if n == 1 else f"{v}^{n}" for v, n in zip("xyz", q))                          # noqa: E731
    return lin_tex([(F(c), m(q)) for q, c in P.items() if any(q)], F(P.get((0, 0, 0), 0))), "+".join(f"({c})*x**{i}*y**{j}*z**{k}" for (i, j, k), c in P.items()) or "0"


def d3(P, n):
    R = {}
    for q, c in P.items():
        if q[n]:
            r = list(q)
            r[n] -= 1
            R[tuple(r)] = c * q[n]
    return R


def v3(P, a):
    return sum(c * a[0] ** i * a[1] ** j * a[2] ** k for (i, j, k), c in P.items())


def g_izx(rng):
    P = {(rng.choice([1, 2, 3]), 0, 0): sgn(rng, 1, 2, 3), (0, rng.choice([1, 2, 3]), 0): sgn(rng, 1, 2, 3), (0, 0, rng.choice([2, 3])): sgn(rng, 1, 2), rng.choice([(1, 1, 1), (1, 0, 1), (0, 1, 1)]): sgn(rng, 1, 2, 3)}
    c = rng.choice([1, 2, 3, 4, 5])
    n = rng.choice([0, 1])
    v, o = "xy"[n], 1 - n
    A, B, O = d3(P, n), d3(P, 2), d3(P, o)

    def Q(N, D, s=-1):
        if neg(t3(N)[0]):
            N, s = {q: -c for q, c in N.items()}, -s
        if neg(t3(D)[0]):
            D, s = {q: -c for q, c in D.items()}, -s
        nt, nv, dt, dv = *t3(N), *t3(D)
        return rf"z_{v}={'-' if s < 0 else ''}\dfrac{{{nt}}}{{{dt}}}", f"({s})*({nv})/({dv})"
    bad = [(Q(A, B, 1), "マイナスをつけ忘れていないか."), (Q(O, B), f"これは $z_{'xy'[o]}$ である."), (Q(B, A), f"分子と分母が入れかわっている. 分子が $f_{v}$ である."), (Q(A, O), "分母は $f_z$ である.")]
    return mk("3変数の陰関数", "標準", f"方程式 ${t3(P)[0]}={c}$ で定まる $x,\\ y$ の関数 $z$ について, $z_{v}$ を求めよ.", Q(A, B), bad, [f"左辺を $f$ とおくと $z_{v}=-\\dfrac{{f_{v}}}{{f_z}}$."], [f"$f_{v}={t3(A)[0]},\\ f_z={t3(B)[0]}$.", f"よって ${Q(A, B)[0]}$."], dict(kind="izx", f=t3(P)[1], v=v))


def g_ipl(rng):
    a = [rng.choice([1, 2, -1, 1]) for _ in range(3)]
    if rng.random() < 0.7:
        P = {(2, 0, 0): rng.choice([1, 2, 3]), (0, 2, 0): sgn(rng, 1, 2, 3), (0, 0, 2): sgn(rng, 1, 2, 3)}
    else:
        P = {(1, 1, 0): 1, (0, 1, 1): sgn(rng, 1, 2), (1, 0, 1): sgn(rng, 1, 2)}
    c = v3(P, a)
    g = [v3(d3(P, n), a) for n in range(3)]
    if 0 in g or c == 0 or g[2] == 0:
        raise Retry
    k = gcd(gcd(g[0], g[1]), g[2]) * (1 if g[0] > 0 else -1)
    n = [v // k for v in g]
    r = sum(p * q for p, q in zip(n, a))
    T = lambda m, s: (f"{lin_tex([(m[0], 'x'), (m[1], 'y'), (m[2], 'z')])}={s}", f"(({s})-({m[0]})*x-({m[1]})*y)/({m[2]})")    # noqa: E731
    C = [P.get(q, 0) for q in ((2, 0, 0), (0, 2, 0), (0, 0, 2))]
    bad = [(T(n, -r) if r else T(n, 1), "右辺の符号を確かめよう."), (T(n, c) if c != r else T(n, c + 1), "接平面は, 指定された点を通る."), (T(a, sum(z * z for z in a)), "法線ベクトルは, 点の座標ではなく $(f_x,\\ f_y,\\ f_z)$ である."), (T([n[0], n[1], -n[2]], n[0] * a[0] + n[1] * a[1] - n[2] * a[2]), "$f_z$ の符号を確かめよう."), (T(n, r + 2), "右辺の値を確かめよう.")]
    if all(C):
        bad.insert(2, (T(C, sum(p * q for p, q in zip(C, a))), "偏微分して, 点の座標を代入する."))
    M = lambda v, z: f"({v}{'-' if z > 0 else '+'}{abs(z)})"                                  # noqa: E731
    return mk("曲面の接平面", "標準", rf"曲面 ${t3(P)[0]}={c}$ 上の点 $({a[0]},\ {a[1]},\ {a[2]})$ における接平面の方程式を求めよ.", T(n, r), bad, ["$f_x,\\ f_y,\\ f_z$ の, 点における値を $p,\\ q,\\ r$ とすると, 接平面は $p(x-x_0)+q(y-y_0)+r(z-z_0)=0$."],
              [f"$f_x={t3(d3(P, 0))[0]},\\ f_y={t3(d3(P, 1))[0]},\\ f_z={t3(d3(P, 2))[0]}$ の値は, 順に ${g[0]},\\ {g[1]},\\ {g[2]}$.", f"${plus(plus(co1(g[0]) + M('x', a[0]), co1(g[1]) + M('y', a[1])), co1(g[2]) + M('z', a[2]))}=0$ を整理して ${T(n, r)[0]}$."], dict(kind="ipl", f=t3(P)[1], a=a))


# ------------------------------------------------------------
# 4. 条件つき極値問題
# ------------------------------------------------------------
def cgraph(obj, phi, w, lo, hi, init):
    return dict(kind="level2", e=f"{obj}-k", base=phi, view=[-w, w, -0.6 * w, 0.6 * w], k=dict(name="z の値", min=float(lo), max=float(hi), init=float(init)), note="青は条件の曲線, 橙は z = f(x, y) の等高線. 2つが接するときの z の値をさがそう.")


def g_ceq(rng):
    a, b, p, q = sgn(rng, 1, 2, 3), sgn(rng, 1, 2, 3), rng.choice([1, 2, 3]), rng.choice([1, 2, 3])
    N = rng.choice([1, 2, 4, 5, 6])
    m = F(b * p, a * q)                                                                     # a/(2px) = b/(2qy) → y = (bp/aq) x
    T = lambda k: (f"y={lin_tex([(F(k), 'x')])}", f"({F(k)})*x")                             # noqa: E731
    bad = [(T(1 / m), "分母をはらうところを確かめよう."), (T(-m), "符号を確かめよう."), (T(F(b, a)), "条件の式の係数も, 偏微分に現れる."), (T(F(a, b)), "分母をはらうところを確かめよう."), (T(-1 / m), "符号を確かめよう."), (T(2 * m), "計算を確かめよう.")]
    cf, cv = ptex({(2, 0): p, (0, 2): q}), pval({(2, 0): p, (0, 2): q})
    return mk("極値をとる点で成り立つ関係", "基本", f"条件 ${cf}={N}$ のもとで, $z={ptex({(1, 0): a, (0, 1): b})}$ が極値をとる点において成り立つ関係式を選べ.", T(m), bad, ["$\\dfrac{f_x}{\\varphi_x}=\\dfrac{f_y}{\\varphi_y}$ を使う."], [f"$\\varphi={cf}-{N}$ とおくと $\\dfrac{{{a}}}{{{2 * p}x}}=\\dfrac{{{b}}}{{{2 * q}y}}$.", f"分母をはらって整理すると ${T(m)[0]}$."],
              dict(kind="ceq", f=f"({a})*x+({b})*y", phi=cv), cgraph(f"({a})*x+({b})*y", f"{cv}-{N}", 6, -12, 12, 0))


def g_clin(rng):
    a, b, m = sgn(rng, 1, 2, 3, 4), sgn(rng, 1, 2, 3), rng.choice([1, 1, 2, F(1, 2)])
    S = a * a + b * b
    N = S * m * m
    if N > 60 or abs(a) == abs(b):
        raise Retry
    v, mx = S * m, rng.choice([True, False])
    if not mx:
        v = -v
    w = "大" if mx else "小"
    s = 1 if mx else -1
    bad = [(num(-v), f"最{'小' if mx else '大'}値と取りちがえていないか."), (num(s * (abs(a) + abs(b)) * m), "代入する点の座標を確かめよう."), (num(s * N) if N != abs(v) else num(s * 2 * N), "$x,\\ y$ の値を求めて, $z$ に代入する."), (num(s * (abs(a) + abs(b)) * m + s), "代入する点の座標を確かめよう."), (num(v + 1), "計算を確かめよう."), (num(s * F(abs(v), 2)), "計算を確かめよう.")]
    R = float(N) ** 0.5
    k = F(b, a)
    c1 = f"{1 + k * k}" if (1 + k * k).denominator == 1 else tex_fr(1 + k * k)
    return mk("円の上の1次式の最大・最小", "基本", f"$x^2+y^2={tex_fr(N)}$ のとき, $z={ptex({(1, 0): a, (0, 1): b})}$ の最{w}値を求めよ. ただし, 最大値と最小値をもつとしてよい.", num(v), bad, [f"$\\dfrac{{{a}}}{{2x}}=\\dfrac{{{b}}}{{2y}}$ と条件を連立する.", "得られた2つの点での $z$ の値を比べる."],
              [f"$\\dfrac{{{a}}}{{2x}}=\\dfrac{{{b}}}{{2y}}$ より $y={lin_tex([(k, 'x')])}$. 条件に代入して ${c1}x^2={tex_fr(N)}$, $x=\\pm {tex_fr(abs(a) * m)}$.", f"極値をとり得る点は ${pt(tex_fr(a * m), tex_fr(b * m))},\\ {pt(tex_fr(-a * m), tex_fr(-b * m))}$ で, $z$ の値は ${tex_fr(S * m)},\\ {tex_fr(-S * m)}$.", f"よって, 最{w}値は ${tex_fr(v)}$."],
              dict(kind="copt", f=f"({a})*x+({b})*y", p="1", q="1", N=str(N), mx=mx), cgraph(f"({a})*x+({b})*y", f"x**2+y**2-({N})", R * 2.7, -1.3 * abs(v), 1.3 * abs(v), 0))


def g_cxy(rng):
    p, q, k = rng.choice([1, 2, 3]), rng.choice([1, 2, 3]), rng.choice([1, 2, 3, 4])
    m = rng.choice([1, 2])
    N = 2 * (p * q * m) ** 2
    if N > 75:
        raise Retry
    mx = rng.choice([True, False])
    v = k * p * q * m * m * (1 if mx else -1)
    w, s = ("大", 1) if mx else ("小", -1)
    c = ptex({(2, 0): p * p, (0, 2): q * q})
    bad = [(num(-v), f"最{'小' if mx else '大'}値と取りちがえていないか."), (num(2 * v), "$x^2$ の値を求めるところを確かめよう."), (num(s * N * k), "$x,\\ y$ の値を求めて, $z$ に代入する."), (num(0), "$x=0$ や $y=0$ の点では, 最大にも最小にもならない."), (num(v + s), "計算を確かめよう.")]
    return mk("楕円の上の xy の最大・最小" if p != q else "円の上の xy の最大・最小", "標準", f"${c}={N}$ のとき, $z={co1(k)}xy$ の最{w}値を求めよ. ただし, 最大値と最小値をもつとしてよい.", num(v), bad, ["$\\dfrac{f_x}{\\varphi_x}=\\dfrac{f_y}{\\varphi_y}$ から $x^2$ と $y^2$ の関係を求める.", "条件の式に代入する."],
              [f"$\\dfrac{{{co1(k)}y}}{{{2 * p * p}x}}=\\dfrac{{{co1(k)}x}}{{{2 * q * q}y}}$ より ${co1(p * p)}x^2={co1(q * q)}y^2$.", f"条件より ${co1(p * p)}x^2={co1(q * q)}y^2={N // 2}$ なので $x=\\pm {q * m},\\ y=\\pm {p * m}$ (複号は任意の組合せ).", f"$z$ の値は $\\pm {abs(v)}$ なので, 最{w}値は ${v}$."],
              dict(kind="copt", f=f"{k}*x*y", p=str(p * p), q=str(q * q), N=str(N), mx=mx), cgraph(f"{k}*x*y", f"{p * p}*x**2+{q * q}*y**2-{N}", 3.8 * max(q * m, p * m), -1.5 * abs(v), 1.5 * abs(v), 0.3 * v))


def g_cwd(rng):
    k = rng.choice(["line", "box", "cyl", "sum"])
    if k == "line":
        a, b, t = rng.choice([1, 2, 3]), rng.choice([2, 3, 4, 5]), rng.choice([1, 2])
        if gcd(a, b) > 1:
            raise Retry
        c = 2 * a * b * t
        x, y, v = b * t, a * t, a * b * t * t
        st = f"正の数 $x,\\ y$ が ${ptex({(1, 0): a, (0, 1): b})}={c}$ を満たすとき, $xy$ の最大値を求めよ. ただし, 最大値をもつとしてよい."
        sol = [f"$\\dfrac{{y}}{{{a}}}=\\dfrac{{x}}{{{b}}}$ より ${co1(b)}y={co1(a)}x$.", f"条件に代入して ${2 * a}x={c}$, $x={x},\\ y={y}$. 最大値は ${v}$."]
        mt, gr = dict(f="x*y", phi=f"{a}*x+{b}*y-{c}", mx=True), dict(obj="x*y", phi=f"{a}*x+{b}*y-{c}", w=1.6 * max(x, y), lo=0, hi=1.6 * v, init=0.5 * v)
        bad = [(num(2 * v), "$x,\\ y$ の値を確かめよう."), (num(F(c * c, 4)), "条件の式の係数も考えよう."), (num(x + y), "求めるのは積 $xy$ である."), (num(4 * v), "$x,\\ y$ の値を確かめよう."), (num(v - 1), "計算を確かめよう.")]
    elif k == "box":
        t = rng.choice([1, 2, 3])
        v = 12 * t * t
        st = f"底面が正方形で, ふたのない直方体の容器を作る. 容積を ${4 * t ** 3}$ とするとき, 表面積の最小値を求めよ. ただし, 最小値をもつとしてよい."
        sol = [f"底面の1辺を $x$, 高さを $y$ とすると, 条件は $x^2y={4 * t ** 3}$, 表面積は $S=x^2+4xy$.", "$\\dfrac{2x+4y}{2xy}=\\dfrac{4x}{x^2}$ より $x=2y$.", f"条件に代入して $y={t},\\ x={2 * t}$. 最小値は ${4 * t * t}+{8 * t * t}={v}$."]
        mt, gr = dict(f="x**2+4*x*y", phi=f"x**2*y-{4 * t ** 3}", mx=False), dict(obj="(x**2+4*x*y)", phi=f"x**2*y-{4 * t ** 3}", w=4.5 * t, lo=0, hi=2 * v, init=1.5 * v)
        bad = [(num(v + 4 * t * t), "ふたがないので, 正方形の面は1つだけである."), (num(8 * t * t), "底面の面積も加える."), (num(4 * t ** 3), "これは容積である."), (num(v + 2), "計算を確かめよう."), (num(4 * t * t), "側面の面積も加える."), (num(v - 2), "計算を確かめよう.")]
    elif k == "cyl":
        t = rng.choice([1, 2, 3])
        v = 3 * t * t
        pi = lambda z: (f"{co1(z)}\\pi", str(F(z)))                                           # noqa: E731
        st = f"ふたのない円柱形の容器を作る. 容積を ${co1(t ** 3)}\\pi$ とするとき, 表面積(底面と側面)の最小値を求めよ. ただし, 最小値をもつとしてよい."
        sol = [f"底面の半径を $x$, 高さを $y$ とすると, 条件は $\\pi x^2y={co1(t ** 3)}\\pi$, 表面積は $S=\\pi x^2+2\\pi xy$.", "$\\dfrac{2\\pi x+2\\pi y}{2\\pi xy}=\\dfrac{2\\pi x}{\\pi x^2}$ より $x=y$.", f"条件に代入して $x=y={t}$. 最小値は ${co1(t * t)}\\pi+{2 * t * t}\\pi={v}\\pi$."]
        mt, gr = dict(f="x**2+2*x*y", phi=f"x**2*y-{t ** 3}", mx=False), dict(obj="3.14159265*(x**2+2*x*y)", phi=f"x**2*y-{t ** 3}", w=4.0 * t, lo=0, hi=6.3 * v, init=4.7 * v)
        bad = [(pi(4 * t * t), "ふたがないので, 円の面は1つだけである."), (pi(2 * t * t), "底面の面積も加える."), (pi(t * t) if t != 1 else pi(5), "側面の面積も加える."), (pi(v + 2), "計算を確かめよう."), (pi(t ** 3) if t != 1 else pi(6), "計算を確かめよう.")]
    else:
        m = rng.choice([1, 2, 3, 4, 5, 6])
        a = rng.choice([1, 4, 9])
        r = {1: 1, 4: 2, 9: 3}[a]
        v = 2 * r * m
        st = f"正の数 $x,\\ y$ が $xy={m * m}$ を満たすとき, ${ptex({(1, 0): a, (0, 1): 1})}$ の最小値を求めよ. ただし, 最小値をもつとしてよい."
        sol = [f"$\\dfrac{{{a}}}{{y}}=\\dfrac1x$ より $y={co1(a)}x$.", f"条件に代入して ${co1(a)}x^2={m * m}$, $x={tex_fr(F(m, r))},\\ y={r * m}$. 最小値は ${v}$."]
        mt, gr = dict(f=f"{a}*x+y", phi=f"x*y-{m * m}", mx=False), dict(obj=f"({a}*x+y)", phi=f"x*y-{m * m}", w=2.2 * r * m, lo=0, hi=2 * v, init=1.5 * v)
        bad = [(num((a + 1) * m) if a != 1 else num(m), "$x=y$ のときに最小になるとは限らない." if a != 1 else "$x$ と $y$ の両方をたす."), (num(r * m), "$x$ の項と $y$ の項の両方をたす."), (num(m * m) if m * m != v else num(v + 3), "これは $xy$ の値である."), (num(v + 1), "計算を確かめよう."), (num(4 * r * m), "計算を確かめよう."), (num(v + 2), "計算を確かめよう.")]
    w = gr.pop("w")
    G = cgraph(gr["obj"], gr["phi"], w, gr["lo"], gr["hi"], gr["init"])
    G["view"] = [-0.1 * w, 1.9 * w, -0.1 * w, 1.1 * w]
    return mk("条件つきの最大・最小(文章題)", "標準", st, pi(v) if k == "cyl" else num(v), bad, ["条件の式を $\\varphi=0$, 最大・最小を考える量を $f$ とする.", "$\\dfrac{f_x}{\\varphi_x}=\\dfrac{f_y}{\\varphi_y}$ と条件を連立する."], sol, dict(kind="cpos", **mt), G)


# ------------------------------------------------------------
# 5. 包絡線
# ------------------------------------------------------------
AL = r"\alpha"


def fam(e, vals, view, init):
    return dict(kind="level2", e=e, family=[round(float(v), 3) for v in vals], view=view, k=dict(name="α", min=float(min(vals)), max=float(max(vals)), init=float(init)), note="α を動かすと, 曲線群の1つ(橙)が動く. すべての曲線に接する線を見つけよう.")


def rngf(a, b, n):
    return [a + (b - a) * i / (n - 1) for i in range(n)]


FM = [  # 曲線群の TeX, f, f_α の TeX と値
    lambda c: (f"y={AL}x+{co1(c)}{AL}^2", f"k*x+{c}*k**2-y", f"x+{2 * c}{AL}", f"x+{2 * c}*k", f"{AL}+{2 * c}{AL}", f"k+{2 * c}*k", f"{AL}", "k"),
    lambda c: (f"(x-{AL})^2+y^2={c * c}", f"(x-k)**2+y**2-{c * c}", f"x-{AL}", "x-k", f"x-{AL}+y", "x-k+y", f"x+{AL}", "x+k"),
    lambda c: (f"y=(x-{AL})^2+{co1(2 * c)}{AL}", f"(x-k)**2+{2 * c}*k-y", f"-2(x-{AL})+{2 * c}", f"-2*(x-k)+{2 * c}", f"2(x-{AL})+{2 * c}", f"2*(x-k)+{2 * c}", f"2(x-{AL})-1", "2*(x-k)-1"),
    lambda c: (rf"y={AL}^2x-{co1(c)}{AL}", f"k**2*x-{c}*k-y", f"2{AL}x-{c}", f"2*k*x-{c}", f"{AL}^2-{c}", f"k**2-{c}", f"2{AL}x-{co1(c)}{AL}", f"2*k*x-{c}*k"),
]


def g_nfa(rng):
    c = rng.choice([1, 2, 3, 4])
    i = rng.randrange(len(FM))
    t, e, a, av, b1, b1v, b2, b2v = FM[i](c)
    T = lambda z: (z[0] + "=0", z[1])                                                        # noqa: E731
    bad = [(T((b1, b1v)), "$x,\\ y$ は定数とみなして, $\\alpha$ で偏微分する."), (T((b2, b2v)), "$\\alpha$ で偏微分した式を確かめよう."), (T((f"{a}-y" if i != 1 else f"x-{AL}-y", f"{av}-y")), "$y$ を含む項を $\\alpha$ で偏微分すると $0$ になる.")]
    v = {0: [-4, 4, -2.4, 2.4], 1: [-3 * c - 2, 3 * c + 2, -2 * c, 2 * c], 2: [-6, 6, -4, 3.2], 3: [-4, 4, -2.4, 2.4]}[i]
    return mk("パラメータによる偏微分", "基本", f"曲線群 ${t}$ の包絡線を求めるとき, もとの式と連立する式 $f_{AL}=0$ と同じ意味の式を選べ.", T((a, av)), bad, ["式を $f(x,\\ y,\\ \\alpha)=0$ の形に直す.", "$x,\\ y$ を定数とみなして, $\\alpha$ で偏微分する."], [f"$f(x,\\ y,\\ {AL})$ を ${AL}$ で偏微分して $0$ とおくと ${a}=0$."],
              dict(kind="nfa", f=e), fam(e, rngf(-3, 3, 19), v, 1))


def g_nln(rng):
    p, c = rng.choice([1, 1, 2, 3]), sgn(rng, 1, 2, 3, 4)
    q = F(p * p, 4 * c)                                                                      # y = pαx + cα² → y = -p²x²/(4c)
    T = lambda m: (f"y={lin_tex([(F(m), 'x^2')])}", f"({F(m)})*x**2-y")                       # noqa: E731
    bad = [(T(q), "代入した後の符号を確かめよう."), (T(-4 * q), "$\\alpha$ を $x$ で表した式を, もとの式の両方の項に代入する."), (T(-3 * q), "$\\alpha x$ の項と $\\alpha^2$ の項をまとめよう."), (T(-2 * q), "もとの式の両方の項に代入しよう."), (T(F(-c, p * p)), "係数を確かめよう.")]
    t = f"y={plus(co1(p) + AL + 'x', co1(c) + AL + '^2')}"
    al = lin_tex([(F(-p, 2 * c), "x")])
    return mk("直線群の包絡線", "基本", f"${AL}$ をパラメータとする直線群 ${t}$ の包絡線の方程式を求めよ.", T(-q), bad, [f"${AL}$ で偏微分して $0$ とおく.", f"${AL}$ を $x$ で表して, もとの式に代入する."], [f"${AL}$ で偏微分すると ${plus(co1(p) + 'x', co1(2 * c) + AL)}=0$, ${AL}={al}$.", f"もとの式に代入して整理すると ${T(-q)[0]}$."],
              dict(kind="env", f=f"{p}*k*x+({c})*k**2-y"), fam(f"{p}*k*x+({c})*k**2-y", rngf(-2.5, 2.5, 21), [-4, 4, -2.4 - (1.5 if c > 0 else -1.5), 2.4 - (1.5 if c > 0 else -1.5)], 1))


def g_ninv(rng):
    c = sgn(rng, 1, 2, 3, 4, 5)
    k = rng.choice(["l", "l", "p"])
    if k == "l":                                                                             # y = αx + c/α → y² = 4cx
        T = lambda m: (f"y^2={lin_tex([(F(m), 'x')])}", f"y**2-({F(m)})*x")                   # noqa: E731
        t, e, ok = f"y={AL}x{'+' if c > 0 else '-'}\\dfrac{{{abs(c)}}}{{{AL}}}", f"k*x+({c})/k-y", 4 * c
        bad = [(T(-4 * c), "符号を確かめよう."), (T(c), "$\\alpha x$ と $\\dfrac{c}{\\alpha}$ は等しくなるので, $y$ はその2倍である."), (T(2 * c), "2乗するとき, 係数も2乗する."), (T(4 * c * c) if abs(c) > 1 else T(8 * c), "係数を確かめよう."), (T(-c), "係数と符号を確かめよう.")]
        s1 = f"${AL}$ で偏微分すると $x{'-' if c > 0 else '+'}\\dfrac{{{abs(c)}}}{{{AL}^2}}=0$, ${AL}x=\\dfrac{{{c}}}{{{AL}}}$.".replace(r"\dfrac{-", r"-\dfrac{")
        s2 = f"もとの式に代入して $y={AL}x+{AL}x=2{AL}x$ と $y=\\dfrac{{{2 * c}}}{{{AL}}}$. この2つをかけて ${T(ok)[0]}$.".replace(r"\dfrac{-", r"-\dfrac{")
        vals, view = [v for v in rngf(-3, 3, 25) if abs(v) > 0.2], ([-2, 6, -2.4, 2.4] if c > 0 else [-6, 2, -2.4, 2.4])
    else:                                                                                    # y = α²x - 2cα → y = -c²/x  (xy = -c²)
        T = lambda m: (f"xy={m}", f"x*y-({m})")                                               # noqa: E731
        t, e, ok = f"y={AL}^2x{'-' if c > 0 else '+'}{2 * abs(c)}{AL}", f"k**2*x-({2 * c})*k-y", -c * c
        bad = [(T(c * c), "符号を確かめよう."), (T(-4 * c * c), f"${AL}$ を $x$ で表すところを確かめよう."), (T(-2 * c * c), "もとの式の両方の項に代入しよう."), (T(3 * c * c), "もとの式の両方の項に代入しよう.")]
        s1 = f"${AL}$ で偏微分すると $2{AL}x{'-' if c > 0 else '+'}{2 * abs(c)}=0$, ${AL}=\\dfrac{{{c}}}{{x}}$.".replace(r"\dfrac{-", r"-\dfrac{")
        s2 = f"もとの式に代入して $y=\\dfrac{{{c * c}}}{{x}}-\\dfrac{{{2 * c * c}}}{{x}}=-\\dfrac{{{c * c}}}{{x}}$. よって ${T(ok)[0]}$."
        vals, view = rngf(-3, 3, 25), [-5, 5, -3, 3]
    return mk("分数式や2次式を含む直線群の包絡線", "標準", f"${AL}$ をパラメータとする直線群 ${t}$ の包絡線の方程式を求めよ.", T(ok), bad, [f"${AL}$ で偏微分して $0$ とおく.", f"もとの式と連立して, ${AL}$ を消去する."], [s1, s2], dict(kind="env", f=e), fam(e, vals, view, 1))


def g_ncir(rng):
    k = rng.choice(["h", "d", "s", "p"])
    c = rng.choice([1, 2, 3])
    if k == "h":                                                                             # (x-a)² + y² = c² → y = ±c (中心が y 軸上のものも)
        v = rng.choice([True, False])
        t = f"x^2+(y-{AL})^2={c * c}" if v else f"(x-{AL})^2+y^2={c * c}"
        e = f"x**2+(y-k)**2-{c * c}" if v else f"(x-k)**2+y**2-{c * c}"
        T = lambda u, m: (rf"{u}=\pm {m}", f"{u}**2-{F(m) ** 2}")                              # noqa: E731
        u, o = ("x", "y") if v else ("y", "x")
        ok, bad = T(u, c), [(T(o, c), "円の中心が動く向きを確かめよう."), ((rf"x^2+y^2={c * c}", f"x**2+y**2-{c * c}"), f"${AL}=0$ のときの円である. すべての円に接する線を求める."), (T(u, 2 * c), "半径を確かめよう."), ((rf"{u}=\pm {o}", f"{u}**2-{o}**2"), f"${AL}$ を消去した式を確かめよう.")]
        sol = [f"${AL}$ で偏微分すると $-2({o}-{AL})=0$, ${AL}={o}$.", f"もとの式に代入して ${u}^2={c * c}$, すなわち ${ok[0]}$."]
        vals, view, hint = rngf(-4, 4, 17), [-3 * c - 3, 3 * c + 3, -2 * c, 2 * c], "中心がどのように動くか, 図をかいてみよう."
    elif k == "d":                                                                           # (x-a)² + (y-a)² = 2c² → y = x ± 2c
        t, e = f"(x-{AL})^2+(y-{AL})^2={2 * c * c}", f"(x-k)**2+(y-k)**2-{2 * c * c}"
        T = lambda m, s="": (rf"y={s}x\pm {m}", f"(y-({s}x))**2-{F(m) ** 2}")                  # noqa: E731
        ok, bad = T(2 * c), [(T(c), "$(x-y)^2$ の係数を確かめよう."), (T(2 * c, "-"), "中心は直線 $y=x$ の上を動く."), ((rf"x^2+y^2={2 * c * c}", f"x**2+y**2-{2 * c * c}"), f"${AL}=0$ のときの円である."), (T(4 * c), "平方根をとるところを確かめよう.")]
        sol = [f"${AL}$ で偏微分すると $-2(x-{AL})-2(y-{AL})=0$, ${AL}=\\dfrac{{x+y}}{{2}}$.", f"もとの式に代入して $\\dfrac{{(x-y)^2}}{{2}}={2 * c * c}$, $(x-y)^2={4 * c * c}$. よって ${ok[0]}$."]
        vals, view, hint = rngf(-4, 4, 17), [-3 * c - 3, 3 * c + 3, -2 * c, 2 * c], "中心は直線 $y=x$ の上を動く."
    elif k == "s":                                                                           # (x-a)² + y² = 2ca → y² = 2cx + c²
        t, e = f"(x-{AL})^2+y^2={2 * c}{AL}", f"(x-k)**2+y**2-{2 * c}*k"
        T = lambda m, n: (f"y^2={lin_tex([(F(m), 'x')], F(n))}", f"y**2-({m})*x-({n})")         # noqa: E731
        ok, bad = T(2 * c, c * c), [(T(2 * c, -c * c), "定数項の符号を確かめよう."), (T(2 * c, 0), f"${AL}$ を $x$ で表した式を確かめよう."), (T(2 * c, 2 * c * c), "定数項を確かめよう."), (T(-2 * c, c * c), "$x$ の係数の符号を確かめよう.")]
        sol = [f"${AL}$ で偏微分すると $-2(x-{AL})={2 * c}$, ${AL}=x+{c}$.", f"もとの式に代入して ${c * c}+y^2={2 * c}(x+{c})$. よって ${ok[0]}$."]
        vals, view, hint = rngf(0.2 * c, 5 * c, 21), [-2 * c, 8 * c, -3 * c, 3 * c], f"右辺の ${AL}$ も偏微分する."
    else:                                                                                    # y = (x-a)² + 2ca → y = 2cx - c²
        t, e = f"y=(x-{AL})^2+{2 * c}{AL}", f"(x-k)**2+{2 * c}*k-y"
        T = lambda m, n: (f"y={lin_tex([(F(m), 'x')], F(n))}", f"({m})*x+({n})-y")             # noqa: E731
        ok, bad = T(2 * c, -c * c), [(T(2 * c, c * c), "定数項の符号を確かめよう."), (T(2 * c, 0), "頂点を結んだ直線ではない. すべての放物線に接する線を求める."), (T(-2 * c, c * c), "$x$ の係数の符号を確かめよう."), (T(2 * c, -2 * c * c), "定数項を確かめよう.")]
        sol = [f"${AL}$ で偏微分すると $-2(x-{AL})+{2 * c}=0$, ${AL}=x-{c}$.", f"もとの式に代入して $y={c * c}+{2 * c}(x-{c})$. よって ${ok[0]}$."]
        vals, view, hint = rngf(-4, 4, 17), [-5, 5, -4, 2], "$(x-\\alpha)^2$ を $\\alpha$ で偏微分すると $-2(x-\\alpha)$."
    nm = "放物線群" if k == "p" else "円群"
    return mk("円群・放物線群の包絡線", "標準", f"${AL}$ をパラメータとする{nm} ${t}$ の包絡線の方程式を求めよ.", ok, bad, [f"${AL}$ で偏微分して $0$ とおく.", hint], sol, dict(kind="env", f=e), fam(e, vals, view, 1 if k != "s" else 2 * c))


REGISTRY_HP = [
    ProblemType("hp_pol", "整式の第2次偏導関数", "基本", g_hpol),
    ProblemType("hp_cmp", "合成関数の第2次偏導関数", "基本", g_hcmp),
    ProblemType("hp_mix", "いろいろな関数の第2次偏導関数", "標準", g_hmix),
    ProblemType("hp_dt", "直線に沿った第2次導関数", "標準", g_hdt),
]
REGISTRY_XT = [
    ProblemType("xt_pt", "極値をとり得る点", "基本", g_xpt),
    ProblemType("xt_cls", "極値の判定", "基本", g_xcls),
    ProblemType("xt_val", "2次関数の極値", "標準", g_xval),
    ProblemType("xt_cub", "3次関数の極値", "標準", g_xcub),
]
REGISTRY_IP = [
    ProblemType("ip_dy", "陰関数の導関数", "基本", g_idy),
    ProblemType("ip_sl", "曲線の接線の傾き", "基本", g_isl),
    ProblemType("ip_zx", "3変数の陰関数", "標準", g_izx),
    ProblemType("ip_pl", "曲面の接平面", "標準", g_ipl),
]
REGISTRY_CX = [
    ProblemType("cx_eq", "極値をとる点で成り立つ関係", "基本", g_ceq),
    ProblemType("cx_lin", "円の上の1次式の最大・最小", "基本", g_clin),
    ProblemType("cx_xy", "楕円の上の xy の最大・最小", "標準", g_cxy),
    ProblemType("cx_wd", "条件つきの最大・最小(文章題)", "標準", g_cwd),
]
REGISTRY_NV = [
    ProblemType("nv_fa", "パラメータによる偏微分", "基本", g_nfa),
    ProblemType("nv_ln", "直線群の包絡線", "基本", g_nln),
    ProblemType("nv_inv", "分数式や2次式を含む直線群の包絡線", "標準", g_ninv),
    ProblemType("nv_cir", "円群・放物線群の包絡線", "標準", g_ncir),
]


def tab_high():
    render("partial2", REGISTRY_HP, "演習 — 高次偏導関数", IIIB)


def tab_extrema():
    render("extrema2", REGISTRY_XT, "演習 — 極大・極小", IIIB)


def tab_implicit():
    render("implicit", REGISTRY_IP, "演習 — 陰関数の微分法", IIIB)


def tab_cond():
    render("condext", REGISTRY_CX, "演習 — 条件つき極値問題", IIIB)


def tab_envelope():
    render("envelope", REGISTRY_NV, "演習 — 包絡線", IIIB)
