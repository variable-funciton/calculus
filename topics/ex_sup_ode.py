"""数学IIIA 4章 の補章の演習

REGISTRY_SP5 (1節) 基本:公式にかける式 / 接線の条件を微分方程式で表す　標準:公式を用いた一般解 / 条件を満たす曲線
REGISTRY_SP6 (2節) 基本:右辺が斉次の解のときに予想する形 / 1階微分方程式に直す　標準:その一般解 / α が2重解のとき / 線形でない2階微分方程式の一般解
Choice.value は検算用の式(t, x, y, C, C1, C2, P(= p))。meta は検算用。graph は worksheet.py の ode, ode2, tangent, trace。
"""
from fractions import Fraction

from topics.courses import IIIA
from topics.ex_core import ProblemType, Retry, lin_tex, render, tex_fr
from topics.ex_ode1 import ANY, DX, co1, ee, field, mk, mon, neg, plus
from topics.ex_ode2 import ANY2, D2, coef, gr, lhs, pv, sol

F = Fraction
X = lambda z: ("x=" + z[0], z[1])                                                          # noqa: E731
Y = lambda z: ("y=" + z[0], z[1])                                                          # noqa: E731
YP = r"\dfrac{dy}{dx}"
YPP = r"\dfrac{d^2y}{dx^2}"
DP = r"\dfrac{dp}{dx}"


# ------------------------------------------------------------
# 1階線形微分方程式の公式
# ------------------------------------------------------------
def ker(rng):
    """p(t) の型: (p の TeX, p の値, P の TeX, e^P の (TeX, 値), e^{-P} の (TeX, 値), 図の範囲)"""
    k = rng.choice(["lin", "inv", "inv", "con", "tan", "cos"])
    a = rng.choice([1, 2, 3, -1, -2, -3])
    if k == "con":
        return k, a, (str(a), f"({a})"), mon(a, 1), (ee(a), f"exp({a}*t)"), (ee(-a), f"exp({-a}*t)")
    if k == "lin":
        return k, a, (mon(2 * a, 1), f"({2 * a}*t)"), mon(a, 2), (f"e^{{{mon(a, 2)}}}", f"exp({a}*t**2)"), (f"e^{{{mon(-a, 2)}}}", f"exp({-a}*t**2)")
    if k == "inv":
        return k, a, (rf"{'-' if a < 0 else ''}\dfrac{{{abs(a)}}}{{t}}", f"({a}/t)"), f"{co1(a)}\\log t", (mon(1, a), f"t**({a})"), (mon(1, -a), f"t**({-a})")
    if k == "tan":
        return k, 1, (r"\tan t", "tan(t)"), r"-\log(\cos t)", (r"\dfrac{1}{\cos t}", "1/cos(t)"), (r"\cos t", "cos(t)")
    s = 1 if a > 0 else -1
    return k, s, (r"\cos t" if s > 0 else r"-\cos t", f"({s})*cos(t)"), r"\sin t" if s > 0 else r"-\sin t", (rf"e^{{{'' if s > 0 else '-'}\sin t}}", f"exp({s}*sin(t))"), (rf"e^{{{'-' if s > 0 else ''}\sin t}}", f"exp({-s}*sin(t))")


def px(K):
    k, a = K[0], K[1]
    if k == "con":
        return lin_tex([(a, "x")])
    if k == "lin":
        return lin_tex([(2 * a, "tx")])
    if k == "inv":
        return rf"{'-' if a < 0 else ''}\dfrac{{{co1(abs(a))}x}}{{t}}"
    return r"x\tan t" if k == "tan" else r"x\cos t" if a > 0 else r"-x\cos t"


def g_ifac(rng):
    K = ker(rng)
    k, a = K[0], K[1]
    ok, inv = K[4], K[5]
    bad = [(inv, "符号を確かめよう. これは斉次の方程式の解である."), (("e^{%s}" % K[2][0].replace("dfrac", "frac"), f"exp({K[2][1]})"), "$p(t)$ をそのまま指数にするのではなく, $p(t)$ の原始関数を指数にする."), ((K[3] if k != "con" else mon(a, 1), {"con": f"{a}*t", "lin": f"{a}*t**2", "inv": f"{a}*log(t)", "tan": "-log(cos(t))", "cos": f"{a}*sin(t)"}[k]), "これは $p(t)$ の原始関数である. 指数関数の中に入れる.")]
    bad.append(((rf"t^{{{2 * abs(a)}}}", f"t**{2 * abs(a)}") if k == "inv" else ("e^{2t}", "exp(2*t)") if k != "con" else (f"e^{{{a + 1}t}}" if a not in (-1, -2) else "e^{5t}", f"exp({a + 1 if a not in (-1, -2) else 5}*t)"), "$p(t)$ の積分を確かめよう."))
    return mk("公式に現れる式", "基本", f"$t>0$ とする. 1階線形微分方程式 ${plus(DX, px(K))}=q(t)$ の両辺に $e^{{P(t)}}$ をかけて, 左辺を $\\dfrac{{d}}{{dt}}\\left(xe^{{P(t)}}\\right)$ の形にしたい. $e^{{P(t)}}$ として適するものを選べ." + (" ただし $0<t<\\dfrac{\\pi}{2}$ とする." if k == "tan" else ""), ok, bad,
              ["$P(t)$ は, $x$ の係数 $p(t)$ の原始関数の1つである.", "$e^{\\log A}=A$ を使って簡単にする."], [f"$p(t)={K[2][0]}$ なので $P(t)={K[3]}$.", f"$e^{{P(t)}}={ok[0]}$."], dict(kind="ifac", p=K[2][1]), None)


QS = [  # q·e^P になる関数 g と, その原始関数 G
    ("1", "1", "t", "t"), ("2t", "2*t", "t^2", "t**2"), ("3t^2", "3*t**2", "t^3", "t**3"), (r"\cos t", "cos(t)", r"\sin t", "sin(t)"), (r"\sin t", "sin(t)", r"-\cos t", "-cos(t)"), (r"\dfrac{1}{t}", "1/t", r"\log t", "log(t)"), (r"\dfrac{1}{1+t^2}", "1/(1+t**2)", r"\tan^{-1}t", "atan(t)"),
]


DEG = {"1": (1, 0), "2t": (2, 1), "3t^2": (3, 2)}                                            # 単項式の g の係数と次数


def wrap(u):
    return rf"\left({u}\right)" if "dfrac" in u else f"({u})"


def times(u, n):
    """u・t^n"""
    return f"{mon(1, n)}{wrap(u)}" if n > 0 else rf"\dfrac{{{u}}}{{{mon(1, -n)}}}"


def g_form(rng):
    K = ker(rng)
    k, a = K[0], K[1]
    g, gv, G, Gv = rng.choice(QS)
    (E, Ev), (B, Bv) = K[5], K[4]                                                           # e^{-P}, e^P
    poly = g in DEG
    if k == "inv" and "dfrac" in g or k == "tan" and not poly:
        raise Retry
    GC = f"{G}+C"
    if k == "inv":
        q = mon(DEG[g][0], DEG[g][1] - a) if poly else (mon(1, -a) + g if a < 0 else rf"\dfrac{{{g}}}{{{mon(1, a)}}}")
        W, hom = (lambda u: times(u, -a)), (f"C{mon(1, -a)}" if a < 0 else rf"\dfrac{{C}}{{{mon(1, a)}}}")
        one_ = mon(1, DEG[g][1] + 1 - a) if poly else ("-" if neg(G) else "") + (mon(1, -a) + G.lstrip("-") if a < 0 else rf"\dfrac{{{G.lstrip('-')}}}{{{mon(1, a)}}}")
        rev = times(GC, a)
        if poly and DEG[g][1] + 1 == a:
            raise Retry
    else:
        q = g.replace(r"\dfrac{1}", rf"\dfrac{{{E}}}") if "dfrac" in g else E if g == "1" else E + g if g.startswith("\\") else g + E
        W, hom = (lambda u: f"{wrap(u)}{E}"), f"C{E}"
        one_ = G + E if poly else ("-" if neg(G) else "") + E + G.lstrip("-")
        rev = rf"\dfrac{{{GC}}}{{\cos t}}" if k == "tan" else f"{wrap(GC)}{B}"
    ok = (W(GC), f"({Gv}+C)*{Ev}")
    bad = [((f"{one_}+C", f"({Gv})*{Ev}+C"), "任意定数 $C$ にも $e^{-P(t)}$ がかかる."), ((W(f"{g}+C"), f"({gv}+C)*{Ev}"), "$q(t)e^{P(t)}$ を積分するのを忘れていないか."),
           ((rev, f"({Gv}+C)*{Bv}"), "最後にかけるのは $e^{-P(t)}$ である."), ((hom, f"C*{Ev}"), "これは斉次の方程式の一般解である."), ((W((G[1:] if neg(G) else "-" + G) + "+C"), f"(C-({Gv}))*{Ev}"), "積分の符号を確かめよう.")]
    rng.shuffle(bad)
    Fx = f"({gv})*{Ev}-{K[2][1]}*x"
    t = (0.2, 4) if k == "inv" else (0.1, 1.4) if k == "tan" else (0.1, 3)
    dom = r"$0<t<\dfrac{\pi}{2}$" if k == "tan" else "$t>0$"
    return mk("公式を用いた一般解", "標準", f"{dom} とする. 1階線形微分方程式 ${plus(DX, px(K))}={q}$ の一般解を求めよ. {ANY}", X(ok), [(X(z), w) for z, w in bad],
              [f"$P(t)={K[3]}$ とすると $e^{{P(t)}}={B}$.", "$\\displaystyle x=e^{-P(t)}\\left\\{\\int q(t)e^{P(t)}\\,dt+C\\right\\}$."],
              [f"$q(t)e^{{P(t)}}={g}$ なので, その原始関数の1つは ${G}$.", f"$x={ok[0]}$."], dict(kind="ode", F=Fx), field(Fx, t, (-4, 4), (1, 1)))


# ------------------------------------------------------------
# 図形への応用
# ------------------------------------------------------------
def yx(k, s=""):
    """k y/x の TeX"""
    k = F(k)
    n, d = abs(k.numerator), k.denominator
    return rf"{'-' if k < 0 else ''}\dfrac{{{'' if n == 1 else n}y}}{{{'' if d == 1 else d}x}}"


GEO = [  # 条件の文, y' の TeX, 値, 一般解の指数 k(y = Cx^k) または None
    ("P における接線と $x$ 軸との交点を A とすると, 線分 AP の中点が $y$ 軸上にある", F(1, 2)),
    ("P における接線と $y$ 軸との交点を B とすると, 線分 BP の中点が $x$ 軸上にある", F(2)),
    ("P における接線が $x$ 軸, $y$ 軸と交わる点を A, B とすると, P は線分 AB の中点である", F(-1)),
    ("P における接線と $y$ 軸との交点の $y$ 座標が, P の $y$ 座標の $2$ 倍である", F(-1)),
    ("P における接線と $y$ 軸との交点の $y$ 座標が, P の $y$ 座標の $3$ 倍である", F(-2)),
    ("P における接線と $x$ 軸との交点の $x$ 座標が, P の $x$ 座標の $\\dfrac12$ 倍である", F(2)),
    ("P における接線と $x$ 軸との交点の $x$ 座標が, P の $x$ 座標の $\\dfrac23$ 倍である", F(3)),
    ("P における接線の傾きが, 直線 OP の傾きの $3$ 倍である (O は原点)", F(3)),
    ("P における接線の傾きが, 直線 OP の傾きの $\\dfrac12$ 倍である (O は原点)", F(1, 2)),
]


def g_cond(rng):
    i = rng.randrange(len(GEO))
    s, k = GEO[i]
    Z = lambda q: (f"{YP}={yx(q)}", f"({q})*y/x")                                            # noqa: E731
    bad = [(Z(1 / k) if k != -1 else Z(F(1)), "接線と軸の交点の座標を, $x,\\ y,\\ y'$ で表して確かめよう."), (Z(-k), "傾きの符号を, 図をかいて確かめよう."), ((rf"{YP}={yx(k).replace('y}', '#}').replace('x}', 'y}').replace('#}', 'x}')}", f"({k})*x/y"), "傾きは $\\dfrac{y\\text{ の変化}}{x\\text{ の変化}}$ である."), (Z(k * 2), "接線と軸の交点の座標を確かめよう."), (Z(k + 1) if k != -1 else Z(F(-1, 2)), "接線と軸の交点の座標を確かめよう.")]
    return mk("接線の条件を微分方程式で表す", "基本", f"第1象限にある曲線 $y=y(x)$ の上のどの点 $\\mathrm{{P}}(x,\\ y)$ でも, 次のことが成り立つという. この条件を表す微分方程式を選べ.\n\n{s}.", Z(k), bad, ["接線と $x$ 軸の交点は $\\left(x-\\dfrac{y}{y'},\\ 0\\right)$, $y$ 軸の交点は $(0,\\ y-xy')$ である.", "図をかいて, 接線の上の2点の座標から傾きを求めてもよい."],
              [geo_sol(i, k), f"よって ${YP}={yx(k)}$."], dict(kind="geo", i=i), tang(k))


def geo_sol(i, k):
    return ["$\\mathrm{A}(-x,\\ 0)$ となるので, 傾きは $\\dfrac{y-0}{x-(-x)}$.", "$\\mathrm{B}(0,\\ -y)$ となるので, 傾きは $\\dfrac{y-(-y)}{x-0}$.", "$\\mathrm{A}(2x,\\ 0),\\ \\mathrm{B}(0,\\ 2y)$ となるので, 傾きは $\\dfrac{0-2y}{2x-0}$.",
            "$y-xy'=2y$ より $xy'=-y$.", "$y-xy'=3y$ より $xy'=-2y$.", "$x-\\dfrac{y}{y'}=\\dfrac x2$ より $\\dfrac{y}{y'}=\\dfrac x2$.", "$x-\\dfrac{y}{y'}=\\dfrac{2x}{3}$ より $\\dfrac{y}{y'}=\\dfrac x3$.", "直線 OP の傾きは $\\dfrac yx$ である.", "直線 OP の傾きは $\\dfrac yx$ である."][i]


def tang(k, c=1):
    k = float(k)
    return dict(kind="tangent", e=f"{c}*x**({k})", d=f"{c * k}*x**({k - 1})", t=1.0, x=[0.15, 4.0] if k < 0 else [0.05, 3.0])


def powx(c, k):
    """c x^k の (TeX, 値)"""
    k = F(k)
    if k == F(1, 2):
        return f"{co1(c)}\\sqrt x", f"({c})*sqrt(x)"
    return mon(c, int(k), "x"), f"({c})*x**({int(k)})"


def g_curve(rng):
    i = rng.randrange(len(GEO))
    s, k = GEO[i]
    x0 = rng.choice([1, 1, 2] if k != F(1, 2) else [1, 4, 9])
    c = rng.choice([1, 2, 3, 4])
    y0 = F(c) * (F(x0) ** int(k) if k.denominator == 1 else {1: 1, 4: 2, 9: 3}[x0])
    if y0.denominator > 1:
        raise Retry
    ok = powx(c, k)
    o = [q for q in (F(1, 2), F(2), F(-1), F(3), F(-2), F(1)) if q != k]
    rng.shuffle(o)
    bad = []
    for q in o:
        d = y0 / (F(x0) ** int(q)) if q.denominator == 1 else y0 / {1: 1, 4: 2, 9: 3}.get(x0, 0) if x0 in (1, 4, 9) else None
        if d and d.denominator == 1:
            bad.append((powx(int(d), q), "通る点は合っているが, 接線の条件に合わない. 微分方程式を確かめよう."))
    bad.append((powx(c + 1, k), f"点 $({x0},\\ {y0})$ を通るか確かめよう."))
    return mk("条件を満たす曲線", "標準", f"第1象限にある曲線の上のどの点 $\\mathrm{{P}}(x,\\ y)$ でも, 次のことが成り立つという. このような曲線のうち, 点 $({x0},\\ {y0})$ を通るものの方程式を求めよ.\n\n{s}.", Y(ok), [(Y(z), w) for z, w in bad], ["条件を, $x,\\ y,\\ \\dfrac{dy}{dx}$ の関係式に直す.", "変数分離形の微分方程式になる."],
              [geo_sol(i, k) + f" よって ${YP}={yx(k)}$.", f"変数分離形を解いて $y={powx(1, k)[0].replace('1}', 'C}') if k < 0 else 'C' + powx(1, k)[0]}$.", f"$x={x0}$ のとき $y={y0}$ より $C={c}$. 求める方程式は $y={ok[0]}$."], dict(kind="geo", i=i, P=[x0, int(y0)]), tang(k, c))


# ------------------------------------------------------------
# 右辺が斉次の解になっている非斉次
# ------------------------------------------------------------
def rroot(rng):
    k = rng.choice("rrdc")
    if k == "r":
        a, b = rng.sample([-3, -2, -1, 1, 2, 3], 2)
        return ("r", a, b)
    return ("d", rng.choice([1, 2, 3, -1, -2])) if k == "d" else ("c", 0, rng.choice([1, 2, 3, 4, 5]))


def rhs(R, c, w="cos"):
    if R[0] == "c":
        n = "" if R[2] == 1 else R[2]
        return rf"{co1(c)}\{w} {n}t", f"{c}*{w}({R[2]}*t)"
    return f"{co1(c)}{ee(R[1])}", f"{c}*exp({R[1]}*t)"


def g_guess(rng):
    R = rroot(rng)
    p, q = coef(R)
    w = rng.choice(["cos", "sin"])
    c = rng.choice([1, 2, 3, 4, 5, 6])
    V = lambda t, i: ("x=" + t, str(i))                                                     # noqa: E731
    if R[0] == "c":
        n = "" if R[2] == 1 else R[2]
        C_, S_ = rf"\cos {n}t", rf"\sin {n}t"
        ok = V(rf"t(A{C_}+B{S_})", 1)
        bad = [(V(rf"A{C_}+B{S_}", 2), "これは斉次の方程式の解なので, 左辺は $0$ になる."), (V(rf"At\{w} {n}t", 3), "$\\cos$ と $\\sin$ の両方の項を入れて予想する."), (V(rf"A\{w} {n}t", 4), "これは斉次の方程式の解なので, 左辺は $0$ になる."), (V(rf"t^2(A{C_}+B{S_})", 5), "$t$ を1回かければ, 斉次の解と重ならない.")]
        rng.shuffle(bad)
        L = f"\\lambda=\\pm {n}i"
    else:
        E = ee(R[1])
        d = R[0] == "d"
        ok = V(f"At^2{E}" if d else f"At{E}", 1)
        bad = [(V(f"A{E}", 2), "これは斉次の方程式の解なので, 左辺は $0$ になる."), ((V(f"At{E}", 3), "2重解のときは, これも斉次の方程式の解である.") if d else (V(f"At^2{E}", 3), "$t$ を1回かければ, 斉次の解と重ならない.")), (V(f"At^3{E}" if d else f"A{ee(R[2])}", 4), "右辺と同じ指数関数をもとにして考える." if not d else "$t^2$ をかければ, 斉次の解と重ならない."), (V(f"A{ee(2 * R[1])}", 5), "右辺と同じ指数関数をもとにして考える.")]
        L = f"\\lambda={R[1]}" + ("$ (2重解)$" if d else f",\\ {R[2]}")
    r = rhs(R, c, w)
    why = {"r": "右辺の指数関数は斉次の解なので, $t$ をかけて予想する.", "d": f"${ee(R[1])}$ も $t{ee(R[1])}$ も斉次の解なので, $t^2$ をかけて予想する.", "c": "右辺は斉次の解なので, $\\cos,\\ \\sin$ の両方を入れ, $t$ をかけて予想する."}[R[0]]
    return mk("予想する解の形(右辺が斉次の解のとき)", "基本", f"微分方程式 ${lhs(p, q)}={r[0]}$ の1つの解を, 未定係数法で求める. 予想する形として適するものを選べ. ただし, $A,\\ B$ は定数とする.", ok, bad, ["まず, 斉次の方程式の一般解を求める.", "右辺と同じ形が斉次の解に含まれるときは, 含まれなくなるまで $t$ をかける."],
              [f"特性方程式の解は ${L}$.".replace("$$", ""), why], dict(kind="guess", R=list(R)), gr(pv(p, q, r[1]), (0, 0, 0), (0, 12 if R[0] == "c" else 2), (-6, 6)))


def g_reso(rng):
    R = rroot(rng)
    p, q = coef(R)
    w = rng.choice(["cos", "sin"])
    A = rng.choice([1, 2, 3, -1, -2, -3])
    H = sol(R)
    if R[0] == "c":
        b = R[2]
        n = "" if b == 1 else b
        # x = A t sin bt → 2Ab cos bt,  x = A t cos bt → -2Ab sin bt
        c = 2 * A * b if w == "cos" else -2 * A * b
        o = "sin" if w == "cos" else "cos"
        T = lambda k, f: (rf"{co1(k)}t\{f} {n}t", f"({k})*t*{f}({b}*t)")                        # noqa: E731
        part, W = T(A, o), [(T(A, w), f"代入すると $\\{'sin' if w == 'cos' else 'cos'} {n}t$ の項が残る."), (T(-A, o), "符号を確かめよう."), (T(2 * A, o), "係数を確かめよう."), ((rf"{co1(c)}\{w} {n}t", f"({c})*{w}({b}*t)"), "これは斉次の方程式の解である.")]
    else:
        E = ee(R[1])
        m = 2 if R[0] == "d" else 1
        c = A * 2 if m == 2 else A * (R[1] - R[2])
        T = lambda k, j: (f"{co1(k)}{mon(1, j) if j else ''}{E}", f"({k})*t**{j}*exp({R[1]}*t)")  # noqa: E731
        part, W = T(A, m), [(T(c, m), "係数を確かめよう. 代入して比べる."), (T(-A, m), "符号を確かめよう."), (T(A, 0), "これは斉次の方程式の解である."), (T(2 * A, m), "係数を確かめよう.")]
    r = rhs(R, c, w) if R[0] == "c" else (f"{co1(c)}{ee(R[1])}", f"({c})*exp({R[1]}*t)")
    full = lambda z: (plus(z[0], H[0]), f"{z[1]}+{H[1]}")                                   # noqa: E731
    Fv = pv(p, q, r[1])
    return mk("右辺が斉次の解のときの一般解", "標準", f"微分方程式 ${lhs(p, q)}={r[0]}$ の一般解を求めよ. {ANY2}", X(full(part)), [(X(full(z)), y) for z, y in W], [f"斉次の一般解は ${H[0]}$ で, 右辺はその形に含まれる.", "右辺と同じ形に $t$ (2重解のときは $t^2$)をかけたものを予想する."],
              [f"1つの解は $x={part[0]}$.", f"一般解は $x={full(part)[0]}$."], dict(kind="o2", F=Fv), gr(Fv, (0, 0, 0), (0, 12) if R[0] == "c" else (-1, 2), (-6, 6)))


# ------------------------------------------------------------
# 定数係数でない線形(2重解)
# ------------------------------------------------------------
def g_edbl(rng):
    a = rng.choice([1, 2, 3, 4, -1, -2, -3])
    p, q = 1 - 2 * a, a * a
    L = "C_1\\log t+C_2"

    def Z(u, uv, n):
        return (f"({u}){mon(1, n)}" if n > 0 else rf"\dfrac{{{u}}}{{{mon(1, -n)}}}"), f"({uv})*t**({n})"
    ok = Z(L, "C1*log(t)+C2", a)
    bad = [(Z("C_1+C_2t", "C1+C2*t", a), "$te^{\\alpha t}$ の場合とは異なり, かけるのは $\\log t$ である."), ((f"(C_1+C_2t){ee(a)}", f"(C1+C2*t)*exp({a}*t)"), "これは定数係数の場合の形である."), (Z(L, "C1*log(t)+C2", -a), "$\\alpha$ の符号を確かめよう."), ((mon(1, a).replace("t", "Ct", 1) if a > 0 else rf"\dfrac{{C}}{{{mon(1, -a)}}}", f"C*t**({a})"), "任意定数が2個必要である."), (Z("C_1\\log t", "C1*log(t)", a), "任意定数が2個必要である.")]
    eq = f"{plus('t^2' + D2, lin_tex([(p, 't' + DX), (q, 'x')]))}=0"
    Fv = f"-({p})*y/t-({q})*x/t**2"
    return mk("α が2重解のとき", "標準", f"$t>0$ とする. 微分方程式 ${eq}$ の一般解を求めよ. {ANY2}", X(ok), [(X(z), w) for z, w in bad], ["$x=t^\\alpha$ を代入すると, $\\alpha$ が1つしか見つからない.", "$x=ut^\\alpha$ ($u$ は $t$ の関数)とおいて, もう1つの解を求める."],
              [f"$\\alpha(\\alpha-1){'+' if p > 0 else ''}{lin_tex([(p, chr(92) + 'alpha')])}+{q}=0$ より $\\alpha={a}$ (2重解).", "$x=ut^\\alpha$ とおくと $\\dfrac{d}{dt}\\left(t\\dfrac{du}{dt}\\right)=0$ となり, $u=C_1\\log t+C_2$.", f"$x={ok[0]}$."], dict(kind="o2", F=Fv), gr(Fv, (1, 1, 1), (0.1, 4)))


# ------------------------------------------------------------
# 線形でない2階微分方程式
# ------------------------------------------------------------
PDY = r"p\dfrac{dp}{dy}"


def g_first(rng):
    c, n = rng.choice([1, 2, 3, 4]), rng.choice([2, 3])
    k = rng.choice(["x", "x2", "y", "y2", "y3"])
    YS = rf"\left({YP}\right)^2"
    V = lambda t, i: (t, str(i))                                                            # noqa: E731
    cx = f"{co1(c)}x" if n == 2 else f"{co1(c)}x^2"
    cy = f"{co1(c)}y" if n == 2 else f"{co1(c)}y^2"
    if k in ("x", "x2"):
        if k == "x":
            eq, r = f"x{YPP}={co1(c + 1)}{YP}+{cx}", f"{co1(c + 1)}p+{cx}"
            l, lb = f"x{DP}", f"x{PDY}"
        else:
            eq, r = f"{YPP}={cx}{YS}", f"{cx}p^2"
            l, lb = DP, PDY
        bad = [(V(f"{lb}={r}", 2), "$y$ を含まない方程式なので, $x$ の関数とみて $\\dfrac{d^2y}{dx^2}=\\dfrac{dp}{dx}$ とすればよい. この式には $x,\\ y,\\ p$ が混ざっている."), (V(f"{l.replace(DP, 'p')}={r}", 3), "$\\dfrac{d^2y}{dx^2}$ は $p$ ではなく, $p$ を微分したものである."), (V(f"{l.replace(DP, 'p^2')}={r}", 4), "$\\dfrac{d^2y}{dx^2}$ は $p^2$ ではない.")]
        why = f"$y$ を含まないので, $\\dfrac{{d^2y}}{{dx^2}}={DP}$ とおきかえる."
    else:
        if k == "y":
            eq, r, l, lb = f"y{YPP}={co1(c)}{YS}", f"{co1(c)}p^2", f"y{PDY}", f"y{DP}"
        elif k == "y2":
            eq, r, l, lb = f"{YPP}={cy}{YP}", f"{cy}p", PDY, DP
        else:
            eq, r, l, lb = f"{YPP}={cy}{YS}", f"{cy}p^2", PDY, DP
        bad = [(V(f"{lb}={r}", 2), "$x,\\ y,\\ p$ の3つの文字が混ざるので, このままでは解けない. $p$ を $y$ の関数とみる."), (V(f"{l.replace(PDY, chr(92) + 'dfrac{dp}{dy}')}={r}", 3), "$\\dfrac{dp}{dx}=\\dfrac{dp}{dy}\\cdot\\dfrac{dy}{dx}$ である."), (V(f"{l.replace(PDY, 'p')}={r}", 4), "$\\dfrac{d^2y}{dx^2}$ は $p$ ではない.")]
        why = f"$x$ を含まないので, $p$ を $y$ の関数とみて $\\dfrac{{d^2y}}{{dx^2}}=\\dfrac{{dp}}{{dy}}\\dfrac{{dy}}{{dx}}={PDY}$ とおきかえる."
    return mk("1階微分方程式に直す", "基本", f"$p={YP}$ とおいて, 微分方程式 ${eq}$ を, 2つの文字だけを含む1階微分方程式に直せ.", V(f"{l}={r}", 1), bad, ["式に $x$ と $y$ のどちらが含まれていないかを見る."], [why, f"${l}={r}$."], dict(kind="first", k=k), None)


def g_nlin(rng):
    k = rng.choice(["pw", "pw", "lin", "yy", "sq"])
    if k == "pw":                                                                          # x y'' = n y'
        n = rng.choice([1, 2, 3, 4, -2, -3])
        eq, Fv = rf"x{YPP}={lin_tex([(n, YP)])}", f"({n})*y/t"
        m = n + 1
        Z = lambda e: (rf"{'C_1' + mon(1, e, 'x') if e > 0 else chr(92) + 'dfrac{C_1}{' + mon(1, -e, 'x') + '}'}+C_2", f"C1*t**({e})+C2")     # noqa: E731
        ok = Z(m)
        bad = [(Z(n) if n not in (0, 1) or True else Z(3), "これは $p$ の形である. もう一度積分する." if n != 1 else "もう一度積分する."), (Z(-m), "変数分離形を解いたときの符号を確かめよう."), ((f"C_1{ee(n, 'x')}+C_2", f"C1*exp({n}*t)+C2"), "係数に $x$ があるので, 指数関数の解にはならない."), (Z(m + 1), "積分の回数を確かめよう."), ((rf"{'C' + mon(1, m, 'x') if m > 0 else chr(92) + 'dfrac{C}{' + mon(1, -m, 'x') + '}'}", f"C*t**({m})"), "任意定数が2個必要である.")]
        s = [f"$x{DP}={lin_tex([(n, 'p')])}$ より $p={'C' + mon(1, n, 'x') if n > 0 else chr(92) + 'dfrac{C}{' + mon(1, -n, 'x') + '}'}$.", f"もう一度積分し, 定数をおきなおして $y={ok[0]}$."]
        g, P = (0.1, 4), (1, 1, 1)
    elif k == "lin":                                                                       # x y'' + y' = c x
        b = rng.choice([1, 2, 3, -1, -2])
        c = 4 * b
        eq, Fv = f"x{YPP}+{YP}={co1(c)}x", f"{c}-y/t"
        sq = mon(b, 2, "x")
        ok = (rf"{sq}+C_1\log x+C_2", f"{b}*t**2+C1*log(t)+C2")
        bad = [((rf"{mon(2 * b, 2, 'x')}+C_1\log x+C_2", f"{2 * b}*t**2+C1*log(t)+C2"), "積分の係数を確かめよう."), ((rf"{sq}+\dfrac{{C_1}}{{x}}+C_2", f"{b}*t**2+C1/t+C2"), "$\\dfrac{C_1}{x}$ も積分する."), ((rf"{sq}+C_1x+C_2", f"{b}*t**2+C1*t+C2"), "$p$ の一般解を確かめよう."), ((rf"{mon(2 * b, 1, 'x')}+\dfrac{{C_1}}{{x}}", f"{2 * b}*t+C1/t"), "これは $p$ である. もう一度積分する.")]
        s = [f"${DP}+\\dfrac px={c}$ は1階線形で, $p={mon(2 * b, 1, 'x')}+\\dfrac{{C_1}}{{x}}$.", f"積分して $y={ok[0]}$."]
        g, P = (0.1, 4), (1, 1, 1)
    elif k == "yy":                                                                        # y y'' = y'^2 の k 倍
        n = rng.choice([1, 2, -1])
        eq = rf"y{YPP}={'-' if n < 0 else '' if n == 1 else n}\left({YP}\right)^2"
        Fv = f"({n})*y**2/x"
        al = {1: ("C_1e^{C_2x}", "C1*exp(C2*t)"), 2: (r"\dfrac{1}{C_1x+C_2}", "1/(C1*t+C2)"), -1: (r"\sqrt{C_1x+C_2}", "sqrt(C1*t+C2)")}
        ok = al[n]
        bad = [(al[q], "代入して確かめよう. $\\dfrac{dp}{p}$ の積分の係数を確かめる.") for q in al if q != n] + [(("C_1x+C_2", "C1*t+C2"), "$\\dfrac{d^2y}{dx^2}=0$ の解になっている."), (("C_1e^x+C_2", "C1*exp(t)+C2"), "代入して確かめよう.")]
        s = [f"$p\\neq 0$ のとき $y{PDY}={'-' if n < 0 else '' if n == 1 else n}p^2$ より $p={'Cy' if n == 1 else 'Cy^2' if n == 2 else chr(92) + 'dfrac Cy'}$.", f"変数分離形を解き, 定数をおきなおして $y={ok[0]}$."]
        g, P = (-1, 2), (0, 1, 0.3)
    else:                                                                                   # y'' = c y'^2
        c = rng.choice([1, 2, 3, -1, -2, -3])
        eq, Fv = rf"{YPP}={co1(c)}\left({YP}\right)^2", f"({c})*y**2"
        f = lambda q: rf"{'-' if q < 0 else ''}{'' if abs(q) == 1 else tex_fr(abs(q))}\log|x+C_1|+C_2"                     # noqa: E731
        fv = lambda q: f"({F(q)})*log(t+C1)+C2"                                                                     # noqa: E731
        r = F(-1, c)
        ok = (f(r), fv(r))
        bad = [((f(-r), fv(-r)), "符号を確かめよう."), ((f(F(-c)) if abs(c) > 1 else rf"\dfrac{{{-c}}}{{x+C_1}}+C_2".replace("dfrac{1}", "dfrac{1}"), fv(F(-c)) if abs(c) > 1 else f"{-c}/(t+C1)+C2"), "係数を確かめよう." if abs(c) > 1 else "これは $p$ に定数をたしたものである. $p$ を積分する."), ((f"C_1{ee(c, 'x')}+C_2", f"C1*exp({c}*t)+C2"), "$p$ の2乗なので, 指数関数にはならない."), ((rf"{'-' if r < 0 else ''}{'' if abs(r) == 1 else tex_fr(abs(r))}\log|x|+C_1x+C_2", f"({r})*log(t)+C1*t+C2"), "任意定数の位置を確かめよう.")]
        s = [f"$p\\neq 0$ のとき ${DP}={co1(c)}p^2$ より $-\\dfrac1p={co1(c)}(x+C_1)$.", f"$p={'-' if r < 0 else ''}\\dfrac{{1}}{{{co1(abs(c))}(x+C_1)}}$ を積分して $y={ok[0]}$."]
        g, P = (-1, 2), (0, 0, 0.2)
    note = " ただし, $y$ が定数でない解を考える." if k == "sq" else ""
    dom = "$x>0$ とする. " if k in ("pw", "lin") else "$y>0$ とする. " if k == "yy" else ""
    return mk("線形でない2階微分方程式の一般解", "標準" , f"{dom}微分方程式 ${eq}$ の一般解を求めよ.{note} {ANY2}", Y(ok), [(Y(z), w) for z, w in bad], ["$p=\\dfrac{dy}{dx}$ とおいて, 1階微分方程式に直す.", "$y$ を含まないときは $\\dfrac{d^2y}{dx^2}=\\dfrac{dp}{dx}$, $x$ を含まないときは $\\dfrac{d^2y}{dx^2}=p\\dfrac{dp}{dy}$ とする."], s, dict(kind="o2", F=Fv), gr(Fv, P, g, (-3, 5)))


REGISTRY_SP5 = [
    ProblemType("sp_ifac", "公式に現れる式", "基本", g_ifac),
    ProblemType("sp_cond", "接線の条件を微分方程式で表す", "基本", g_cond),
    ProblemType("sp_form", "公式を用いた一般解", "標準", g_form),
    ProblemType("sp_curve", "条件を満たす曲線", "標準", g_curve),
]
REGISTRY_SP6 = [
    ProblemType("sp_guess", "予想する解の形(右辺が斉次の解のとき)", "基本", g_guess),
    ProblemType("sp_first", "1階微分方程式に直す", "基本", g_first),
    ProblemType("sp_reso", "右辺が斉次の解のときの一般解", "標準", g_reso),
    ProblemType("sp_edbl", "α が2重解のとき", "標準", g_edbl),
    ProblemType("sp_nlin", "線形でない2階微分方程式の一般解", "標準", g_nlin),
]


def tab_first():
    render("sup5", REGISTRY_SP5, "演習 — 1階微分方程式の補章", IIIA)


def tab_second():
    render("sup6", REGISTRY_SP6, "演習 — 2階微分方程式の補章", IIIA)
