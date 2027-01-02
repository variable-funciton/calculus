"""数学IIIB 2章 1節 の演習(1. 2変数関数, 2. 偏導関数, 3. 全微分, 4. 合成関数の微分法)

REGISTRY_FV 基本:関数の値 / 定義域 / 曲面を選ぶ　標準:極限
REGISTRY_PD 基本:整式 / 合成関数 / 偏微分係数　標準:商 / 積
REGISTRY_TT 基本:全微分 / 接平面　標準:変化量の近似 / 誤差の割合
REGISTRY_CR 基本:t の式で表す / z_x, z_y で表す　標準:値だけから求める / u, v についての偏導関数 / 極座標
Choice.value は検算用の式(x, y, t, u, v, r などの式)。graph は worksheet.py の surf, ray。
"""
import re
from fractions import Fraction

from topics.courses import IIIB
from topics.ex_core import Problem, ProblemType, Retry, lin_tex, render, tex_fr
from topics.ex_int1 import ch
from topics.ex_ode1 import ENV, co1, ee, mk, neg, par, plus

F = Fraction


# ------------------------------------------------------------
# 2変数の整式 {(i, j): 係数} の部品
# ------------------------------------------------------------
def mono(i, j, a="x", b="y"):
    p = lambda v, n: "" if n == 0 else v if n == 1 else f"{v}^{n}"                           # noqa: E731
    return p(a, i) + p(b, j)


def ptex(P, a="x", b="y"):
    """整式の TeX"""
    c = P.get((0, 0), 0)
    return lin_tex([(F(k), mono(i, j, a, b)) for (i, j), k in P.items() if (i, j) != (0, 0)], F(c))


def pval(P, a="x", b="y"):
    return "+".join(f"({F(k)})*{a}**{i}*{b}**{j}" for (i, j), k in P.items() if k) or "0"


def dx(P):
    return {(i - 1, j): k * i for (i, j), k in P.items() if i}


def dy(P):
    return {(i, j - 1): k * j for (i, j), k in P.items() if j}


def at(P, a, b):
    return sum(F(k) * F(a) ** i * F(b) ** j for (i, j), k in P.items())


def add(P, Q, s=1):
    R = dict(P)
    for k, v in Q.items():
        R[k] = R.get(k, 0) + s * v
    return {k: v for k, v in R.items() if v}


def mul(P, Q):
    R = {}
    for (i, j), a in P.items():
        for (k, m), b in Q.items():
            R[i + k, j + m] = R.get((i + k, j + m), 0) + a * b
    return {k: v for k, v in R.items() if v}


def sgn(rng, *c):
    return rng.choice(c) * rng.choice([1, -1])


def pt(a, b):
    return rf"({a},\ {b})"


def surf(e, w=2.0, P=(1, 1), z=None, **k):
    """図の範囲は, 点の近くの値から決める"""
    x, y = (-w, w) if isinstance(w, (int, float)) else w, (-w, w) if isinstance(w, (int, float)) else w
    if z is None:
        V = []
        for i in range(13):
            for j in range(13):
                try:
                    q = complex(eval(e, dict(ENV, x=x[0] + (x[1] - x[0]) * (i + 0.37) / 13, y=y[0] + (y[1] - y[0]) * (j + 0.41) / 13)))
                except (ZeroDivisionError, ValueError, OverflowError):
                    continue
                if abs(q.imag) < 1e-12:
                    V.append(q.real)
        V.sort()
        lo, hi = V[len(V) // 12], V[-1 - len(V) // 12]
        c = complex(eval(e, dict(ENV, x=P[0], y=P[1]))).real
        lo, hi = min(lo, c), max(hi, c)
        m = max(hi - lo, 1) * 0.15
        z = (lo - m, hi + m)
    return dict(kind="surf", e=e, x=[float(q) for q in x], y=[float(q) for q in y], z=[round(float(q), 3) for q in z], P=[float(q) for q in P], **k)


# ------------------------------------------------------------
# 1. 2変数関数
# ------------------------------------------------------------
def g_val(rng):
    a, b = rng.choice([1, 2, 3, -1, -2]), rng.choice([1, 2, 3, -1, -2])
    if a == b:
        raise Retry
    P = {rng.choice([(2, 0), (2, 1)]): sgn(rng, 1, 2), (1, 1): sgn(rng, 1, 2, 3), (0, rng.choice([1, 2])): sgn(rng, 1, 2, 4), (0, 0): rng.choice([0, 1, 3, -2])}
    v = at(P, a, b)
    N = lambda z: (tex_fr(z), str(F(z)))                                                    # noqa: E731
    Q = {k: abs(c) for k, c in P.items()}
    bad = [(N(at(P, b, a)), f"$x={a},\\ y={b}$ である. 代入する値が入れかわっている."), (N(at(P, abs(a), abs(b))), "負の数を代入するとき, 符号に注意しよう."), (N(at(Q, a, b)), "係数の符号を確かめよう."), (N(-v), "符号を確かめよう."), (N(v + 2), "計算を確かめよう."), (N(v - 3), "計算を確かめよう.")]
    sub = "+".join(f"({F(c)})" + (f"\\cdot({a})" + (f"^{i}" if i > 1 else "") if i else "") + (f"\\cdot({b})" + (f"^{j}" if j > 1 else "") if j else "") for (i, j), c in P.items() if c)
    return mk("2変数関数の値", "基本", f"$f(x,\\ y)={ptex(P)}$ のとき, $f{pt(a, b)}$ の値を求めよ.", N(v), bad, [f"$x$ に ${a}$, $y$ に ${b}$ を代入する."], [f"$f{pt(a, b)}={sub}={tex_fr(v)}$."], dict(kind="num", v=pval(P), a=a, b=b), surf(pval(P), 3.5, (a, b)))


def g_dom(rng):
    k = rng.choice(["in", "out", "log", "sq", "neq"])
    n = rng.choice([2, 3, 4, 5])
    c = "x^2+y^2"
    V = lambda s: f"({s})"                                                                  # noqa: E731
    R = {"<=": (rf"{c}\leqq {n * n}", V(f"x**2+y**2<={n * n}")), "<": (rf"{c}<{n * n}", V(f"x**2+y**2<{n * n}")), ">=": (rf"{c}\geqq {n * n}", V(f"x**2+y**2>={n * n}")), ">": (rf"{c}>{n * n}", V(f"x**2+y**2>{n * n}")), "!": (rf"{c}\neq {n * n}", V(f"x**2+y**2!={n * n}"))}
    w = {"<=": "境界(円の周)の上でも, 式が意味をもつか確かめよう.", "<": "境界(円の周)の上で, 式が意味をもつか確かめよう.", ">=": "円の内部と外部のどちらか, 点を1つ代入して確かめよう.", ">": "円の内部と外部のどちらか, 点を1つ代入して確かめよう.", "!": "等号が成り立たなければよい, というわけではない."}
    if k == "in":
        f, e, ok, why = rf"\sqrt{{{n * n}-x^2-y^2}}", f"sqrt({n * n}-x**2-y**2)", "<=", "根号の中は $0$ 以上でなければならない"
    elif k == "out":
        f, e, ok, why = rf"\sqrt{{x^2+y^2-{n * n}}}", f"sqrt(x**2+y**2-{n * n})", ">=", "根号の中は $0$ 以上でなければならない"
    elif k == "log":
        f, e, ok, why = rf"\log({n * n}-x^2-y^2)", f"log({n * n}-x**2-y**2)", "<", "真数は正でなければならない"
    elif k == "sq":
        f, e, ok, why = rf"\dfrac{{1}}{{\sqrt{{{n * n}-x^2-y^2}}}}", f"1/sqrt({n * n}-x**2-y**2)", "<", "根号の中は $0$ 以上で, 分母は $0$ でないので, 根号の中は正でなければならない"
    else:
        f, e, ok, why = rf"\dfrac{{1}}{{x^2+y^2-{n * n}}}", f"1/(x**2+y**2-{n * n})", "!", "分母は $0$ であってはならない"
    o = [z for z in ({"<=": ["<", ">=", "!"], "<": ["<=", ">", "!"], ">=": [">", "<=", "!"], "!": ["<", ">", "<="]}[ok])]
    return Problem("定義域", "基本", f"関数 $z={f}$ の定義域を選べ.", ch(R[ok], [(R[z][0], w[z], R[z][1]) for z in o]), hints=["式が意味をもつための条件を考えよう.", why + "."],
                   solution=[f"{why}ので ${R[ok][0]}$."], meta=dict(kind="dom", e=e), graph=surf(e, n * 1.5, (0, 0) if k in ("in", "log", "sq") else (n * 1.2, 0), (-1.5 if k in ("log", "neq") else 0, n * 1.3)))


RS = [  # (回転する曲線 z = f(x) の TeX, 2変数の式の TeX, 値, 形)
    lambda a: (f"{co1(a)}x", rf"{co1(a)}\sqrt{{x^2+y^2}}", f"{a}*sqrt(x**2+y**2)", "円錐面"),
    lambda a: (f"{co1(a)}x^2", f"{co1(a) if a == 1 else f'{a}('}x^2+y^2{'' if a == 1 else ')'}", f"{a}*(x**2+y**2)", "放物面"),
    lambda a: (rf"\sqrt{{{a * a}-x^2}}", rf"\sqrt{{{a * a}-x^2-y^2}}", f"sqrt({a * a}-x**2-y**2)", "半球面"),
    lambda a: (f"{a}-x^2", f"{a}-x^2-y^2", f"{a}-x**2-y**2", "下に開いた放物面"),
    lambda a: (rf"\dfrac{{{a}}}{{x}}", rf"\dfrac{{{a}}}{{\sqrt{{x^2+y^2}}}}", f"{a}/sqrt(x**2+y**2)", "$z$ 軸に近づくほど高くなる面"),
    lambda a: (f"e^{{-{co1(a)}x}}", rf"e^{{-{co1(a)}\sqrt{{x^2+y^2}}}}", f"exp(-{a}*sqrt(x**2+y**2))", "原点の上でとがった山の形の面"),
]


def g_rot(rng):
    a = rng.choice([1, 2, 3, 4])
    i = rng.randrange(len(RS))
    c, f, v, nm = RS[i](a)
    o = [RS[j](a) for j in rng.sample([j for j in range(len(RS)) if j != i], 3)]
    Z = lambda z: ("z=" + z[1], z[2])                                                       # noqa: E731
    w = "$y=0$ とおいたとき, もとの曲線になるか確かめよう."
    only = (f"z={c}", v.replace("+y**2", "").replace("-y**2", ""))
    bad = [(only, "$y$ をふくまない式は, $y$ 軸の方向にのばした面(柱のような面)を表す. 回転面ではない.")] + [(Z(z), w) for z in o]
    dom = rf"0\leqq x\leqq {a}" if i == 2 else "x>0" if i == 4 else r"x\geqq 0"
    return mk("回転面の方程式", "基本", f"$zx$ 平面の曲線 $z={c}$ $({dom})$ を, $z$ 軸のまわりに1回転してできる曲面の方程式を選べ.", Z(RS[i](a)), bad, ["回転面では, $z$ 軸からの距離 $\\sqrt{x^2+y^2}$ が等しい点の高さは等しい.", "曲線の式の $x$ を $\\sqrt{x^2+y^2}$ におきかえる."],
              [f"$z={c}$ の $x$ を $\\sqrt{{x^2+y^2}}$ におきかえて $z={f}$.", f"この曲面は, {nm}である."], dict(kind="rot", c=only[1]), surf(v, 2.0 if i != 2 else a * 1.1, (0.7, 0.4)))


def g_lim(rng):
    k = rng.choice(["sub", "no", "no", "zero", "fac"])
    a, b = rng.sample([1, 2, 3, 4, 5, -1, -2], 2)
    NO = (r"\text{存在しない}", "nan")
    N = lambda z: (tex_fr(z), str(F(z)))                                                    # noqa: E731
    P = (0, 0)
    c = "x^2+y^2"
    if k == "sub":
        P = (rng.choice([1, 2, 3]), rng.choice([-1, -2, 1]))
        Q = {(2, 1): rng.choice([1, 2]), (1, 0): b, (0, 0): a}
        f, e, v = f"({ptex(Q)})", pval(Q), at(Q, *P)
        ok, bad = N(v), [(NO, "分母が $0$ になるなどの問題はないので, そのまま代入してよい."), (N(at(Q, P[1], P[0])) if at(Q, P[1], P[0]) != v else N(v + 1), "代入する値を確かめよう."), (N(-v) if v else N(3), "符号を確かめよう."), (N(v + 2), "計算を確かめよう.")]
        sol = [f"整式は連続なので, $x={P[0]},\\ y={P[1]}$ を代入して ${tex_fr(v)}$."]
        h = ["整式の表す関数は, どの点でも連続である."]
    elif k == "no":
        if rng.random() < 0.5:
            f, e, l1, l2 = rf"\dfrac{{{ptex({(2, 0): a, (0, 2): b})}}}{{{c}}}", f"(({a})*x**2+({b})*y**2)/(x**2+y**2)", F(a), F(b)
            s = f"$x$ 軸に沿って近づくと ${a}$, $y$ 軸に沿って近づくと ${b}$"
        else:
            f, e, l1, l2 = rf"\dfrac{{{ptex({(1, 1): a})}}}{{{c}}}", f"({a})*x*y/(x**2+y**2)", F(0), F(a, 2)
            s = f"$x$ 軸に沿って近づくと $0$, 直線 $y=x$ に沿って近づくと ${tex_fr(F(a, 2))}$"
        ok, bad = NO, [(N(l1), "ほかの方向から近づいたときの値も調べよう."), (N(l2), "ほかの方向から近づいたときの値も調べよう."), (N(l1 + l2 if l1 + l2 not in (l1, l2) else l1 + l2 + 1), "近づく方向を決めて, 値を調べよう."), (N(7), "近づく方向を決めて, 値を調べよう.")]
        sol = [f"{s} となり, 近づき方によって値が異なる.", "よって, 極限は存在しない."]
        h = ["$x$ 軸, $y$ 軸, 直線 $y=x$ など, いろいろな方向から近づけてみよう."]
    elif k == "zero":
        n, ne = rng.choice([("x^3", "x**3"), ("x^2y", "x**2*y"), ("xy^2", "x*y**2"), ("y^3", "y**3")])
        f, e = rf"\dfrac{{{co1(a)}{n}}}{{{c}}}", f"({a})*{ne}/(x**2+y**2)"
        ok, bad = N(0), [(NO, "分母も $0$ に近づくが, 分子の方が速く $0$ に近づく. $x=r\\cos\\theta,\\ y=r\\sin\\theta$ とおいてみよう."), (N(a), "$x$ 軸などに沿って近づけて, 値を確かめよう."), (N(F(a, 2)), "$x^2+y^2$ と約分はできない."), (N(1 if a != 1 else -1), "近づけたときの値を調べよう.")]
        t = {"x^3": r"\cos^3\theta", "x^2y": r"\cos^2\theta\sin\theta", "xy^2": r"\cos\theta\sin^2\theta", "y^3": r"\sin^3\theta"}[n]
        sol = [f"$x=r\\cos\\theta,\\ y=r\\sin\\theta$ とおくと, 式は ${co1(a)}r{t}$ となる.", f"絶対値は ${co1(abs(a))}r$ 以下なので, 近づき方によらず $0$ に近づく."]
        h = ["$x=r\\cos\\theta,\\ y=r\\sin\\theta$ とおいて, $r\\to 0$ としてみよう."]
    else:
        f, e = rf"\dfrac{{{co1(a)}{'(' if a != 1 else ''}x^4-y^4{')' if a != 1 else ''}}}{{{c}}}", f"({a})*(x**4-y**4)/(x**2+y**2)"
        ok, bad = N(0), [(NO, "分子を因数分解して約分してみよう."), (N(a), "約分した後の式に代入しよう."), (N(-a), "約分した後の式に代入しよう."), (N(2 * a), "約分した後の式に代入しよう.")]
        sol = [f"$x^4-y^4=(x^2+y^2)(x^2-y^2)$ なので, 式は ${co1(a)}{'(' if a != 1 else ''}x^2-y^2{')' if a != 1 else ''}$ に等しい.", "よって, 極限値は $0$."]
        h = ["分子を因数分解してみよう."]
    keep, seen = [], {ok[1]}
    for z, w in bad:
        if z[1] not in seen:
            seen.add(z[1])
            keep.append((z[0], w, z[1]))
    return Problem("2変数関数の極限", "標準", rf"極限 $\displaystyle\lim_{{(x,y)\to({P[0]},{P[1]})}}{f}$ を求めよ.", ch(ok, keep), hints=h, solution=sol, meta=dict(kind="lim", e=e, P=P), graph=dict(kind="ray", e=e) if k != "sub" else surf(e, 3.0, P))


# ------------------------------------------------------------
# 2. 偏導関数
# ------------------------------------------------------------
def VZ(v):
    return f"z_{v}"


def g_poly(rng):
    P = {(rng.choice([2, 3, 4]), rng.choice([1, 2])): sgn(rng, 1, 2, 3), (1, rng.choice([2, 3])): sgn(rng, 1, 2, 4, 5), rng.choice([(0, 2), (0, 3), (2, 0), (3, 0)]): sgn(rng, 1, 2, 3)}
    if len(P) < 3:
        raise Retry
    v = rng.choice("xy")
    D, E_ = (dx, dy) if v == "x" else (dy, dx)
    o = "y" if v == "x" else "x"
    only = {k: c for k, c in P.items() if k[0 if v == "x" else 1] == 0}
    ok = D(P)
    Z = lambda Q: (f"{VZ(v)}={ptex(Q)}", pval(Q))                                           # noqa: E731
    both = add(D(P), E_(P))
    bad = [(Z(E_(P)), f"これは $z_{o}$ である. ${o}$ を定数とみなして, ${v}$ で微分する.")]
    bad += [(Z(add(ok, only)), f"${v}$ をふくまない項を ${v}$ で偏微分すると $0$ になる.")] if only else []
    bad += [(Z(both), f"${o}$ は定数とみなす. ${o}$ での微分をたす必要はない."), (Z(D(E_(P))), f"${v}$ だけで微分する. ${o}$ では微分しない."), (Z({k: P[k2] for k, k2 in ((( i - 1, j) if v == "x" else (i, j - 1), (i, j)) for i, j in P) if min(k) >= 0}), "次数を前にかけるのを忘れていないか.")]
    return mk("整式の偏微分", "基本", f"関数 $z={ptex(P)}$ の偏導関数 $z_{v}$ を求めよ.", Z(ok), bad, [f"${o}$ を定数とみなして, ${v}$ で微分する.", f"${v}$ をふくまない項は, 微分すると $0$ になる."], [f"${o}$ を定数とみなして ${v}$ で微分すると $z_{v}={ptex(ok)}$."], dict(kind="part", f=pval(P), v=v), surf(pval(P), 1.5, (1, 0.5)))


INN = [lambda r: {(1, 0): sgn(r, 2, 3, 4, 5), (0, 1): sgn(r, 2, 3, 4, 5)}, lambda r: {(2, 0): r.choice([1, 2, 3]), (0, 2): r.choice([1, 2, 3])}, lambda r: {(1, 1): r.choice([1, 2, 3])}, lambda r: {(2, 1): r.choice([1, 2])}, lambda r: {(2, 0): r.choice([1, 2]), (0, 1): sgn(r, 1, 3, 5)}, lambda r: {(1, 2): r.choice([1, 2, 3])}]


def outer(g, u, c):
    """c g'(u) の (TeX, 値)。c, u は整式"""
    ut, uv, cv = ptex(u), pval(u), pval(c)
    ct = ptex(c)
    if len(c) > 1:
        ct = f"({ct})"
    one = ct == "1"
    k = "" if one else "-" if ct == "-1" else ct
    if g in ("sin", "cos"):
        if g == "cos":
            m = {q: -z for q, z in c.items()}
            ct = ptex(m) if len(m) == 1 else f"-({ptex(c)})"
            k = "" if ct == "1" else "-" if ct == "-1" else ct
        h = "cos" if g == "sin" else "sin"
        return rf"{k}\{h}({ut})", f"{'-' if g == 'cos' else ''}({cv})*{h}({uv})"
    if g == "exp":
        return f"{k}e^{{{ut}}}", f"({cv})*exp({uv})"
    if g == "log":
        s = "-" if neg(ct) else ""
        return rf"{s}\dfrac{{{ct.lstrip('-')}}}{{{ut}}}", f"({cv})/({uv})"
    if g == "sqrt":
        h = {q: F(z, 2) for q, z in c.items()}
        if all(z.denominator == 1 for z in h.values()):
            t, d = ptex(h), rf"\sqrt{{{ut}}}"
        else:
            t, d = ptex(c), rf"2\sqrt{{{ut}}}"
        s = "-" if len(c) == 1 and neg(t) else ""
        return rf"{s}\dfrac{{{t[1:] if s else t}}}{{{d}}}", f"({cv})/(2*sqrt({uv}))"
    n = int(g)
    m = {q: z * n for q, z in c.items()}
    t = ptex(m) if len(m) == 1 else f"({ptex(m)})"
    return f"{t}({ut})^{{{n - 1}}}" if n > 2 else f"{t}({ut})", f"({pval(m)})*({uv})**{n - 1}"


def whole(g, u):
    ut, uv = ptex(u), pval(u)
    if g == "exp":
        return f"e^{{{ut}}}", f"exp({uv})"
    if g == "sqrt":
        return rf"\sqrt{{{ut}}}", f"sqrt({uv})"
    if g in ("sin", "cos", "log"):
        return rf"\{g}({ut})", f"{g}({uv})"
    return f"({ut})^{g}", f"({uv})**{g}"


def g_comp(rng):
    u, g = rng.choice(INN)(rng), rng.choice(["sin", "cos", "exp", "log", "sqrt", "3", "4", "5"])
    if g in "345" and len(u) < 2 or g in ("log", "sqrt") and (len(u) < 2 or min(u.values()) < 0):
        raise Retry
    v = rng.choice("xy")
    A, B = (dx(u), dy(u)) if v == "x" else (dy(u), dx(u))
    o = "y" if v == "x" else "x"
    t, e = whole(g, u)
    Z = lambda z: (f"{VZ(v)}={z[0]}", z[1])                                                 # noqa: E731
    ok = outer(g, u, A)
    bad = [(Z(outer(g, u, {(0, 0): 1})), "中の関数の導関数をかけるのを忘れていないか."), (Z(outer(g, u, B)), f"かけるのは, 中の関数を ${v}$ で偏微分したものである."), (Z(outer(g, u, add(A, B))) if add(A, B) else Z(outer(g, u, {(0, 0): 2})), f"${o}$ は定数とみなす.")]
    neg_ = outer(g, u, {k: -c for k, c in A.items()})
    bad += [(Z(neg_), "符号を確かめよう."), (Z(outer(g, u, {k: 2 * c for k, c in A.items()})), "係数を確かめよう.")]
    return mk("合成関数の偏微分", "基本", f"関数 $z={t}$ の偏導関数 $z_{v}$ を求めよ.", Z(ok), bad, [f"${o}$ を定数とみなして, 合成関数の微分をする.", f"中の関数 ${ptex(u)}$ を ${v}$ で偏微分すると ${ptex(A)}$."], [f"中の関数 ${ptex(u)}$ を ${v}$ で偏微分すると ${ptex(A)}$.", f"外側の関数の微分にかけて $z_{v}={ok[0]}$."], dict(kind="part", f=e, v=v), surf(e, (0.1, 2.0) if g in ("log", "sqrt") else 1.3, (1, 0.5)))


def g_pval(rng):
    a, b = rng.choice([1, 2, 3, -1, -2]), rng.choice([1, 2, -1, -2, 3])
    if a == b:
        raise Retry
    P = {(rng.choice([2, 3]), 1): sgn(rng, 1, 2), (1, 2): sgn(rng, 1, 2, 3), (0, rng.choice([1, 3])): sgn(rng, 1, 2, 4)}
    v = rng.choice("xy")
    D, E_ = (dx, dy) if v == "x" else (dy, dx)
    o = "y" if v == "x" else "x"
    w = at(D(P), a, b)
    N = lambda z: (tex_fr(z), str(F(z)))                                                    # noqa: E731
    bad = [(N(at(E_(P), a, b)), f"これは $f_{o}{pt(a, b)}$ である."), (N(at(D(P), b, a)), f"$x={a},\\ y={b}$ である. 代入する値が入れかわっている."), (N(at(P, a, b)), "偏微分してから代入する."), (N(-w), "符号を確かめよう."), (N(w + 2), "計算を確かめよう."), (N(w - 1), "計算を確かめよう."), (N(w + 5), "計算を確かめよう.")]
    return mk("偏微分係数", "基本", f"$f(x,\\ y)={ptex(P)}$ のとき, 偏微分係数 $f_{v}{pt(a, b)}$ を求めよ.", N(w), bad, [f"先に偏導関数 $f_{v}$ を求める.", f"$x={a},\\ y={b}$ を代入する."], [f"$f_{v}={ptex(D(P))}$.", f"$x={a},\\ y={b}$ を代入して $f_{v}{pt(a, b)}={tex_fr(w)}$."], dict(kind="pval", f=pval(P), v=v, a=a, b=b), surf(pval(P), 3.5, (a, b)))


def g_quo(rng):
    a, b, c, d = rng.randint(-3, 4), rng.randint(-3, 4), rng.choice([1, 2, 3]), rng.choice([1, 2, 3, -1, -2])
    D = a * d - b * c
    if D == 0 or a == b == 0:
        raise Retry
    v = rng.choice("xy")
    o = "y" if v == "x" else "x"
    k = D if v == "x" else -D
    nu, de = {(1, 0): a, (0, 1): b}, {(1, 0): c, (0, 1): d}
    nu, dt, dv = {q: z for q, z in nu.items() if z}, ptex(de), pval(de)
    A, C = (a, c) if v == "x" else (b, d)
    Q = lambda z, w, n=2: (f"{VZ(v)}=" + rf"{'-' if z < 0 else ''}\dfrac{{{'' if abs(z) == 1 else abs(z)}{w}}}{{{'(' if n == 2 else ''}{dt}{')^2' if n == 2 else ''}}}", f"({z})*{w}/({dv})**{n}")    # noqa: E731
    bad = [(Q(-k, o), "分子の引く順番を確かめよう. (分子の微分)×(分母) − (分子)×(分母の微分) である."), (Q(k, v), "分子を整理しなおそう."), (Q(k, o, 1), "分母は2乗になる."), ((f"{VZ(v)}={tex_fr(F(A, C))}", str(F(A, C))), "分子と分母を別々に微分してはいけない. 商の微分の公式を使う."), (Q(2 * k, o), "計算を確かめよう.")]
    f = rf"\dfrac{{{ptex(nu)}}}{{{dt}}}"
    fv = f"({pval(nu)})/({dv})"
    As = lambda z: "" if z == 1 else "-" if z == -1 else str(z)                              # noqa: E731
    return mk("商の偏微分", "標準", f"関数 $z={f}$ の偏導関数 $z_{v}$ を求めよ.", Q(k, o), bad, [f"${o}$ を定数とみなして, 商の微分の公式を使う."],
              [rf"$z_{v}=\dfrac{{{As(A) if A != 0 else '0\\cdot '}({dt}){'-' if C > 0 else '+'}{'' if abs(C) == 1 else abs(C)}({ptex(nu)})}}{{({dt})^2}}$.", f"分子を整理して ${Q(k, o)[0]}$."], dict(kind="part", f=fv, v=v), surf(fv, (0.3, 3.0), (1, 1) if c + d else (2, 1)))


def g_prod(rng):
    a, b = rng.choice([1, 2, 3, -1]), rng.choice([1, 2, -1, -2, 3])
    k = rng.choice(["ex", "ey", "exy"])
    L = {(1, 0): a, (0, 1): b}
    c = rng.choice([1, 2, 3, -1, -2])
    u = {"ex": {(1, 0): c}, "ey": {(0, 1): c}, "exy": {(1, 1): abs(c)}}[k]
    v = "x" if k == "ex" else "y" if k == "ey" else rng.choice("xy")
    D, E_ = (dx, dy) if v == "x" else (dy, dx)
    o = "y" if v == "x" else "x"
    Et = f"e^{{{ptex(u)}}}"
    T = lambda P: (f"{VZ(v)}=" + (ptex(P) + Et if len(P) == 1 and abs(list(P.values())[0]) != 1 or len(P) == 1 and (0, 0) not in P else ("" if ptex(P) == "1" else "-") + Et if len(P) == 1 else f"({ptex(P)}){Et}"), f"({pval(P)})*exp({pval(u)})")    # noqa: E731
    ok = add(D(L), mul(L, D(u)))
    bad = [(T(D(L)), "積の微分の公式を使う. 指数関数の部分も微分する."), (T(mul(L, D(u))), "積の微分の公式を使う. かっこの中の式も微分する."), (T(mul(D(L), D(u))), "積の導関数は, 導関数の積ではない."), (T(add(D(L), L)), "指数を微分したものをかけるのを忘れていないか."), (T(add(E_(L), mul(L, D(u)))), f"かっこの中の式は ${v}$ で微分する."), (T(add(D(L), mul(L, D(u)), -1)), "積の微分は, 2つの項の和である.")]
    bad = [z for z in bad if "0)" not in z[0][0] and z[0][1][:3] != "(0)"]
    f = f"({ptex(L)}){Et}"
    return mk("積の偏微分", "標準", f"関数 $z={f}$ の偏導関数 $z_{v}$ を求めよ.", T(ok), bad, [f"${o}$ を定数とみなして, 積の微分の公式を使う.", f"${Et}$ を ${v}$ で偏微分すると ${ptex(D(u)) if ptex(D(u)) not in ('1', '-1') else ptex(D(u))[:-1]}{Et}$."],
              [f"$z_{v}={ptex(D(L)) if ptex(D(L)) not in ('1', '-1') else ptex(D(L))[:-1]}{Et}+({ptex(L)})\\cdot{par(ptex(D(u))) if ptex(D(u)) != '1' else ''}{Et}$.".replace("\\cdot" + Et, " " + Et).replace("\\cdot", "\\cdot "), f"まとめると ${T(ok)[0]}$."], dict(kind="part", f=f"({pval(L)})*exp({pval(u)})", v=v), surf(f"({pval(L)})*exp({pval(u)})", 1.2, (0.5, 0.5)))


# ------------------------------------------------------------
# 3. 全微分
# ------------------------------------------------------------
def g_tot(rng):
    k = rng.choice(["p", "p", "g"])
    if k == "p":
        P = {(rng.choice([2, 3]), rng.choice([0, 1, 2])): sgn(rng, 1, 2, 3), (1, 1): sgn(rng, 1, 2, 5), (0, rng.choice([2, 3, 4])): sgn(rng, 1, 2)}
        if len(P) < 3:
            raise Retry
        t, e = ptex(P), pval(P)
        A, B = (ptex(dx(P)), pval(dx(P))), (ptex(dy(P)), pval(dy(P)))
    else:
        u, g = rng.choice(INN)(rng), rng.choice(["sin", "cos", "exp", "3", "4"])
        if g in "34" and len(u) < 2:
            raise Retry
        t, e = whole(g, u)
        A, B = outer(g, u, dx(u)), outer(g, u, dy(u))
    w = lambda z: f"({z})" if (any(q in z[1:] for q in "+-") and not (z.count("(") or z.count("{"))) else z                 # noqa: E731
    one = lambda z: "" if z == "1" else "-" if z == "-1" else w(z)                           # noqa: E731
    T = lambda p, q: (rf"dz={plus(one(p[0]) + chr(92) + ',dx', one(q[0]) + chr(92) + ',dy')}", f"({p[1]})*P+({q[1]})*Q")    # noqa: E731
    bad = [(T(B, A), "$dx$ には $z_x$, $dy$ には $z_y$ をかける."), ((f"dz={plus(w(A[0]), w(B[0]) if not neg(B[0]) or w(B[0]) != B[0] else B[0])}", f"({A[1]})+({B[1]})"), "全微分は, $dx$ と $dy$ をふくむ式である."), ((rf"dz={one(A[0])}\,dx", f"({A[1]})*P"), "$y$ の変化による分も必要である."), ((T((A[0], A[1]), ((B[0][1:] if neg(B[0]) else "-" + w(B[0])), f"-({B[1]})"))), "$z_y$ の符号を確かめよう.")]
    return mk("全微分", "基本", f"関数 $z={t}$ の全微分 $dz$ を求めよ.", T(A, B), bad, ["$dz=z_x\\,dx+z_y\\,dy$."], [f"$z_x={A[0]}$, $z_y={B[0]}$.", f"よって ${T(A, B)[0]}$."], dict(kind="total", f=e), surf(e, 1.3, (0.5, 0.5), plane=True))


def g_tan(rng):
    if rng.random() < 0.7:
        a, b = rng.choice([1, 2, -1, -2, 3]), rng.choice([1, 2, -1, -2, 3])
        P = rng.choice([lambda: {(2, 0): sgn(rng, 1, 2), (0, 2): sgn(rng, 1, 2, 3)}, lambda: {(1, 1): sgn(rng, 1, 2)}, lambda: {(2, 0): 1, (1, 1): sgn(rng, 1, 2, 3)}, lambda: {(2, 1): sgn(rng, 1)}, lambda: {(2, 0): 1, (0, 3): sgn(rng, 1)}])()
        t, e, c, p, q = ptex(P), pval(P), at(P, a, b), at(dx(P), a, b), at(dy(P), a, b)
        d = f"$z_x={ptex(dx(P))}$, $z_y={ptex(dy(P))}$ より"
    else:
        a, b, c = rng.choice([(1, 2, 2), (2, 1, 2), (2, 2, 1), (-1, 2, 2), (2, -1, 2), (2, -2, 1)])
        n = a * a + b * b + c * c
        t, e, p, q = rf"\sqrt{{{n}-x^2-y^2}}", f"sqrt({n}-x**2-y**2)", F(-a, c), F(-b, c)
        d = rf"$z_x=-\dfrac{{x}}{{\sqrt{{{n}-x^2-y^2}}}}$, $z_y=-\dfrac{{y}}{{\sqrt{{{n}-x^2-y^2}}}}$ より"
    if p == 0 or q == 0 or max(abs(p), abs(q)) > 20:
        raise Retry
    G = lambda p, q, r: (f"z={lin_tex([(F(p), 'x'), (F(q), 'y')], F(r))}", f"({F(p)})*x+({F(q)})*y+({F(r)})")                # noqa: E731
    r = c - p * a - q * b
    bad = [(G(p, q, c), "接平面は点 $(a,\\ b,\\ f(a,\\ b))$ を通る. $x-a,\\ y-b$ の形で式を作ろう."), (G(q, p, c - q * a - p * b), "$x$ の係数は $z_x$, $y$ の係数は $z_y$ である."), (G(p, q, -r) if r else G(p, q, 1), "定数項の符号を確かめよう."), (G(p, q, c + p * a + q * b), "定数項の符号を確かめよう."), (G(-p, -q, c + p * a + q * b), "偏微分係数の符号を確かめよう."), (G(p, q, r + 1), "計算を確かめよう.")]
    S = lambda s: "" if s == 1 else "-" if s == -1 else tex_fr(s)                             # noqa: E731
    M = lambda s, n: f"({s}{'-' if n > 0 else '+'}{abs(n)})"                                   # noqa: E731
    eq = f"z{'-' if c > 0 else '+'}{tex_fr(abs(c))}" if c else "z"
    return mk("接平面の方程式", "基本", f"曲面 $z={t}$ 上の, $x={a},\\ y={b}$ に対応する点における接平面の方程式を求めよ.", G(p, q, r), bad, ["$z-f(a,\\ b)=f_x(a,\\ b)(x-a)+f_y(a,\\ b)(y-b)$.", "接点の $z$ 座標と, 2つの偏微分係数を求める."],
              [f"$x={a},\\ y={b}$ のとき $z={tex_fr(c)}$. {d} $z_x={tex_fr(p)},\\ z_y={tex_fr(q)}$.", f"${eq}={S(p)}{M('x', a)}{'' if q < 0 else '+'}{S(q)}{M('y', b)}$. 整理して ${G(p, q, r)[0]}$."], dict(kind="plane", f=e, a=a, b=b), surf(e, 3.5, (a, b), plane=True))


SH = [  # (文, 量, 式の TeX, 値, 偏導関数 (TeX, 値) ×2)
    ("底面が1辺 $x$ の正方形で, 高さが $y$ の直方体の体積", "V", "x^2y", "x**2*y", ("2xy", "2*x*y"), ("x^2", "x**2")),
    ("底面の半径が $x$, 高さが $y$ の円柱の側面積", "S", r"2\pi xy", "2*3.141592653589793*x*y", (r"2\pi y", "2*3.141592653589793*y"), (r"2\pi x", "2*3.141592653589793*x")),
    ("底面の半径が $x$, 高さが $y$ の円錐の体積", "V", r"\dfrac13\pi x^2y", "3.141592653589793*x**2*y/3", (r"\dfrac23\pi xy", "2*3.141592653589793*x*y/3"), (r"\dfrac13\pi x^2", "3.141592653589793*x**2/3")),
    ("2辺の長さが $x,\\ y$ の長方形の対角線の長さ", "L", r"\sqrt{x^2+y^2}", "sqrt(x**2+y**2)", (r"\dfrac{x}{\sqrt{x^2+y^2}}", "x/sqrt(x**2+y**2)"), (r"\dfrac{y}{\sqrt{x^2+y^2}}", "y/sqrt(x**2+y**2)")),
    ("2つの抵抗 $x,\\ y$ を並列につないだときの合成抵抗", "R", r"\dfrac{xy}{x+y}", "x*y/(x+y)", (r"\dfrac{y^2}{(x+y)^2}", "y**2/(x+y)**2"), (r"\dfrac{x^2}{(x+y)^2}", "x**2/(x+y)**2")),
    ("抵抗 $y$ に電圧 $x$ をかけたときの消費電力", "P", r"\dfrac{x^2}{y}", "x**2/y", (r"\dfrac{2x}{y}", "2*x/y"), (r"-\dfrac{x^2}{y^2}", "-x**2/y**2")),
    ("質量が $x$, 速さが $y$ の物体の運動エネルギー", "K", r"\dfrac12xy^2", "x*y**2/2", (r"\dfrac12y^2", "y**2/2"), ("xy", "x*y")),
]


def g_app(rng):
    s, n, f, fv, A, B = rng.choice(SH)
    T = lambda p, q: (rf"\Delta {n}\fallingdotseq {plus(p[0] + chr(92) + r',\Delta x', q[0] + chr(92) + r',\Delta y')}".replace("\\,\\,", "\\,"), f"({p[1]})*P+({q[1]})*Q")    # noqa: E731
    fl = lambda z: (z[0][1:] if neg(z[0]) else "-" + z[0], f"-({z[1]})")                      # noqa: E731
    bad = [(T(B, A), f"$\\Delta x$ には ${n}_x$, $\\Delta y$ には ${n}_y$ をかける."), (T(A, fl(B)), f"${n}_y$ の符号を確かめよう."), ((rf"\Delta {n}\fallingdotseq {f}\,\Delta x\,\Delta y", f"({fv})*P*Q"), "$\\Delta x$ による分と $\\Delta y$ による分の和である."), (T(A, A), f"$\\Delta y$ の係数は ${n}_y$ である."), (T(fl(A), B), f"${n}_x$ の符号を確かめよう.")]
    return mk("変化量の近似", "標準", f"{s} ${n}={f}$ について, $x,\\ y$ がそれぞれ微小量 $\\Delta x,\\ \\Delta y$ だけ変化するとき, ${n}$ の変化量 $\\Delta {n}$ を近似する式を選べ.", T(A, B), bad, [f"$\\Delta {n}\\fallingdotseq {n}_x\\Delta x+{n}_y\\Delta y$."], [f"${n}_x={A[0]}$, ${n}_y={B[0]}$.", f"よって ${T(A, B)[0]}$."], dict(kind="total", f=fv), surf(fv, (0.3, 3.0), (1.5, 1), plane=True))


REL = [  # (文, TeX, x の説明, y の説明, 指数, 名前)
    (r"P=\dfrac{V^2}{R}", "消費電力 $P$", "電圧 $V$", "抵抗 $R$", (F(2), F(-1))),
    (r"R=\dfrac{V}{I}", "抵抗 $R$", "電圧 $V$", "電流 $I$", (F(1), F(-1))),
    (r"K=\dfrac12mv^2", "運動エネルギー $K$", "質量 $m$", "速さ $v$", (F(1), F(2))),
    (r"T=2\pi\sqrt{\dfrac{l}{g}}", "振り子の周期 $T$", "長さ $l$", "重力加速度 $g$", (F(1, 2), F(-1, 2))),
    (r"V=\pi r^2h", "円柱の体積 $V$", "半径 $r$", "高さ $h$", (F(2), F(1))),
    (r"Q=RI^2", "1秒あたりの発熱量 $Q$", "抵抗 $R$", "電流 $I$", (F(1), F(2))),
    (r"g=\dfrac{4\pi^2l}{T^2}", "重力加速度 $g$", "振り子の長さ $l$", "周期 $T$", (F(1), F(-2))),
]


def g_rel(rng):
    f, nm, a, b, (p, q) = rng.choice(REL)
    h = [1, 2, 3, 4, -1, -2, -3, -4] if p.denominator == 1 else [2, 4, 6, -2, -4, -6]
    s, t = rng.choice(h), rng.choice(h)
    w = p * s + q * t
    if w == 0:
        raise Retry
    N = lambda z: (rf"\text{{約 }}{tex_fr(abs(z))}\,\%\text{{{'大きくなる' if z > 0 else '小さくなる'}}}" if z else r"\text{ほとんど変わらない}", str(F(z)))    # noqa: E731
    wd = lambda z: f"${abs(z)}$ %{'大きく' if z > 0 else '小さく'}"                           # noqa: E731
    bad = [(N(F(s + t)), "式の中の指数が, 変化の割合にかかる係数になる."), (N(p * s - q * t), "分母にある量が大きくなると, 全体は小さくなる." if q < 0 else "2つの変化の割合をたす."), (N(F(s) ** 2 + t if abs(p) == 2 else s + F(t) ** 2), "2乗の量は, 変化の割合が約 $2$ 倍になる. 割合を2乗するのではない."), (N(-w), "大きくなるか小さくなるか, 符号を確かめよう."), (N(w + 1), "計算を確かめよう."), (N(w - 2), "計算を確かめよう.")]
    L = [z.split("$")[1] for z in (nm, a, b)]
    rat = rf"\dfrac{{\Delta {L[0]}}}{{{L[0]}}}\fallingdotseq {plus(co(p) + rf'\dfrac{{\Delta {L[1]}}}{{{L[1]}}}', co(q) + rf'\dfrac{{\Delta {L[2]}}}{{{L[2]}}}')}"
    return mk("誤差の割合", "標準", f"{nm} は ${f}$ で計算される. {a} が {wd(s)}, {b} が {wd(t)}なるとき, {nm} はおよそどれだけ変化するか. 全微分を用いた近似で答えよ.", N(w), bad, ["全微分の式の両辺を, もとの量で割ってみよう.", f"${rat}$ が成り立つ."], [f"全微分の式の両辺を ${L[0]}$ で割ると ${rat}$.", f"${calc(p, s, q, t)}={tex_fr(w)}$ (%)."], dict(kind="rel", p=str(p), q=str(q), s=s, t=t), surf(f"x**({p})*y**({q})", (0.5, 2.0), (1, 1), plane=True))


def co(c):
    return "" if c == 1 else "-" if c == -1 else tex_fr(c)


def calc(p, s, q, t):
    m = lambda c, z: f"{tex_fr(c)}\\cdot{'(' + str(z) + ')' if z < 0 else ' ' + str(z)}"     # noqa: E731
    return plus(m(p, s), m(q, t))


# ------------------------------------------------------------
# 4. 合成関数の微分法
# ------------------------------------------------------------
def zt(v):
    return rf"\dfrac{{\partial z}}{{\partial {v}}}"


DT = r"\dfrac{dz}{dt}"


def g_ct(rng):
    k = rng.choice(["lin", "exp", "trig"])
    R = lambda z: (f"{DT}={z[0]}", z[1])                                                     # noqa: E731
    if k == "lin":
        a, b, p, r = rng.choice([1, 2, 3]), sgn(rng, 1, 2, 3), rng.choice([1, 2, 3, -1]), rng.choice([1, 2, 3, -1, -2])
        q, s = rng.randint(-3, 3), rng.randint(-3, 3)
        P = {(2, 0): a, (0, 2): b}
        X, Y = (p, q), (r, s)
        L = lambda u, v: (lin_tex([(F(u), "t")], F(v)), f"({u})*t+({v})")                     # noqa: E731
        A, B = (2 * a * p * p, 2 * a * p * q), (2 * b * r * r, 2 * b * r * s)
        u, v = A[0] + B[0], A[1] + B[1]
        if u == 0:
            raise Retry
        ok, xt, yt = L(u, v), L(*X), L(*Y)
        xd, yd = str(p), str(r)
        bad = [(L(2 * a * p + 2 * b * r, 2 * a * q + 2 * b * s), "$\\dfrac{dx}{dt},\\ \\dfrac{dy}{dt}$ をかけるのを忘れていないか."), (L(*A), "$y$ を通した変化もたす."), (L(*B), "$x$ を通した変化もたす."), (L(A[0] - B[0], A[1] - B[1]), "2つの項の和である."), (L(u, v + 2), "計算を確かめよう.")]
        mid = f"{lin_tex([(2 * a, 'x')])}\\cdot{par(xd) if neg(xd) else ' ' + xd}+{par(lin_tex([(2 * b, 'y')]))}\\cdot{par(yd) if neg(yd) else ' ' + yd}"
    elif k == "exp":
        i, j, a, n = rng.choice([1, 2]), rng.choice([1, 2]), rng.choice([1, 2, -1, 3]), rng.choice([1, 2, 3])
        P = {(i, j): 1}
        m = n * j
        E_ = ee(a * i)
        T = lambda u, v: ((mono(m - 1, 0, "t") if m > 1 else "") + (f"({lin_tex([(F(u), 't')], F(v))})" if u and v else lin_tex([(F(u), "t")]) if u else tex_fr(v) if v != 1 else "") + E_, f"t**{m - 1}*(({u})*t+({v}))*exp({a * i}*t)")    # noqa: E731
        ok, xt, yt = T(a * i, m), (ee(a), ""), (mono(n, 0, "t"), "")
        bad = [(T(a * i, -m), "2つの項の和である."), (T(i, m) if a != 1 else T(a * i, j if n > 1 else m + 1), "$\\dfrac{dx}{dt},\\ \\dfrac{dy}{dt}$ の係数を確かめよう."), (T(0, m), "$x$ を通した変化もたす."), (T(a * i, 0), "$y$ を通した変化もたす."), (T(a * i + 1, m), "計算を確かめよう.")]
        mid = f"{ptex(dx(P))}\\cdot {par(lin_tex([(a, ee(a))]))}+{ptex(dy(P))}\\cdot {mono(n - 1, 0, 't') if n == 1 else lin_tex([(n, mono(n - 1, 0, 't'))]) if n > 1 else '1'}".replace("\\cdot  ", "\\cdot 1")
        if n == 1:
            mid = f"{ptex(dx(P))}\\cdot {par(lin_tex([(a, ee(a))]))}+{ptex(dy(P))}\\cdot 1"
    else:
        i, j = rng.choice([(1, 1), (2, 1), (1, 2), (2, 2), (3, 1), (1, 3)])
        P = {(i, j): 1}
        S = lambda n: "" if n == 0 else r"\sin t" if n == 1 else rf"\sin^{n}t"                 # noqa: E731
        C = lambda n: "" if n == 0 else r"\cos t" if n == 1 else rf"\cos^{n}t"                 # noqa: E731
        g = lambda c, p, q: (lin_tex([(c, C(p) + S(q))]), f"({c})*cos(t)**{p}*sin(t)**{q}")    # noqa: E731
        u, v = g(-i, i - 1, j + 1), g(j, i + 1, j - 1)
        J = lambda p, q: (plus(p[0], q[0]), f"{p[1]}+{q[1]}")                                 # noqa: E731
        ok, xt, yt = J(u, v), (r"\cos t", ""), (r"\sin t", "")
        bad = [(J(g(i, i - 1, j + 1), v), "$\\cos t$ の導関数は $-\\sin t$ である."), (u, "$y$ を通した変化もたす."), (v, "$x$ を通した変化もたす."), (J(g(i, i - 1, j), g(j, i, j - 1)), "$\\dfrac{dx}{dt},\\ \\dfrac{dy}{dt}$ をかけるのを忘れていないか."), (J(g(-1, i - 1, j + 1), g(1, i + 1, j - 1)), "偏微分したときの係数を忘れていないか."), (J(g(-i, i - 1, j + 1), g(-j, i + 1, j - 1)), "$\\sin t$ の導関数は $\\cos t$ である.")]
        mid = f"{ptex(dx(P))}\\cdot(-\\sin t)+{ptex(dy(P))}\\cdot\\cos t"
    f = ptex(P)
    xv = {"lin": lambda: (xt[1], yt[1]), "exp": lambda: (f"exp({a}*t)", f"t**{n}"), "trig": lambda: ("cos(t)", "sin(t)")}[k]()
    zv = pval(P).replace("x", "@X").replace("y", "@Y").replace("@X", f"({xv[0]})").replace("@Y", f"({xv[1]})")
    return mk("dz/dt を求める", "基本", f"$z={f},\\ x={xt[0]},\\ y={yt[0]}$ のとき, ${DT}$ を $t$ の式で表せ.", R(ok), [(R(z), w) for z, w in bad], [f"${DT}={zt('x')}\\dfrac{{dx}}{{dt}}+{zt('y')}\\dfrac{{dy}}{{dt}}$.", "最後に $x,\\ y$ を $t$ の式で表す."], [f"${DT}={mid}$.", f"$x,\\ y$ を $t$ で表して整理すると ${DT}={ok[0]}$."],
              dict(kind="dt", z=zv), dict(kind="trace", fs=[[re.sub(r"\bt\b", "x", zv), "z"]], x=[-2, 2], t=1, var="t"))


GT = [lambda r: (lambda a: (rf"\sin {co1(a)}t", rf"{co1(a)}\cos {co1(a)}t", f"sin({a}*t)", f"{a}*cos({a}*t)"))(r.choice([1, 2, 3, 4])), lambda r: (lambda a: (rf"\cos {co1(a)}t", rf"-{co1(a)}\sin {co1(a)}t", f"cos({a}*t)", f"-{a}*sin({a}*t)"))(r.choice([1, 2, 3, 4])), lambda r: (lambda a: (ee(a), lin_tex([(a, ee(a))]), f"exp({a}*t)", f"({a})*exp({a}*t)"))(r.choice([1, 2, 3, -1, -2])), lambda r: (lambda n: (f"t^{n}", mono_t(n), f"t**{n}", f"{n}*t**{n - 1}"))(r.choice([2, 3, 4])), lambda r: (r"\log t", r"\dfrac1t", "log(t)", "1/t")]


def mono_t(n):
    return f"{n}t" if n == 2 else f"{n}t^{n - 1}"


def g_csym(rng):
    i, j = rng.sample(range(len(GT)), 2)
    x, y = GT[i](rng), GT[j](rng)
    zx, zy = zt("x"), zt("y")
    T = lambda p, q, a="P", b="Q": (f"{DT}={plus(p[0] + (zx if a == 'P' else zy), q[0] + (zy if b == 'Q' else zx))}", f"({p[1]})*{a}+({q[1]})*{b}")    # noqa: E731
    X0, X1, Y0, Y1 = (x[0], x[2]), (x[1], x[3]), (y[0], y[2]), (y[1], y[3])
    bad = [(T(X0, Y0), "$x,\\ y$ そのものではなく, $t$ で微分したものをかける."), (T(X1, Y1, "Q", "P"), f"${zx}$ には $\\dfrac{{dx}}{{dt}}$ をかける."), ((f"{DT}={x[1]}{zx}", f"({x[3]})*P"), "$y$ を通した変化もたす."), ((f"{DT}={plus(zx, zy)}", "P+Q"), "$\\dfrac{dx}{dt},\\ \\dfrac{dy}{dt}$ をかけるのを忘れていないか.")]
    return mk("dz/dt を偏導関数で表す", "基本", f"$z=f(x,\\ y)$ が全微分可能で, $x={x[0]},\\ y={y[0]}$ のとき, ${DT}$ を表す式を選べ.", T(X1, Y1), bad, [f"${DT}={zx}\\dfrac{{dx}}{{dt}}+{zy}\\dfrac{{dy}}{{dt}}$."], [f"$\\dfrac{{dx}}{{dt}}={x[1]}$, $\\dfrac{{dy}}{{dt}}={y[1]}$.", f"よって ${T(X1, Y1)[0]}$."], dict(kind="sym", x=x[2], y=y[2]))


def g_cval(rng):
    a, b = rng.randint(-3, 4), rng.randint(-3, 4)
    p, q, r, s = (sgn(rng, 1, 2, 3, 4, 5) for _ in range(4))
    w = p * r + q * s
    N = lambda z: (str(z), str(z))                                                           # noqa: E731
    bad = [(N(p * s + q * r), "$f_x$ には $\\dfrac{dx}{dt}$, $f_y$ には $\\dfrac{dy}{dt}$ をかける."), (N((p + q) * (r + s)), "それぞれの積を作ってからたす."), (N(p * r), "$y$ を通した変化もたす."), (N(p * a + q * b), "$x,\\ y$ の値ではなく, 導関数の値をかける."), (N(p * r - q * s), "2つの項の和である."), (N(w + 1), "計算を確かめよう."), (N(w - 2), "計算を確かめよう.")]
    m = lambda u, v: f"{u}\\cdot{'(' + str(v) + ')' if v < 0 else ' ' + str(v)}"              # noqa: E731
    f = f"({p})*(x-({a}))+({q})*(y-({b}))+((x-({a}))**2-(x-({a}))*(y-({b})))/4"
    return mk("値だけから求める", "標準", f"$z=f(x,\\ y)$ は全微分可能で, $x=x(t),\\ y=y(t)$ とする. $t=1$ のとき $x={a},\\ y={b},\\ \\dfrac{{dx}}{{dt}}={r},\\ \\dfrac{{dy}}{{dt}}={s}$ で, $f_x{pt(a, b)}={p},\\ f_y{pt(a, b)}={q}$ である. $t=1$ のときの ${DT}$ の値を求めよ.", N(w), bad, [f"${DT}=f_x\\dfrac{{dx}}{{dt}}+f_y\\dfrac{{dy}}{{dt}}$."],
              [f"${DT}={plus(m(p, r), m(q, s))}={w}$."], dict(kind="cval", f=f, a=a, b=b, r=r, s=s), surf(f, 5.0, (a, b), plane=True))


def g_cuv(rng):
    a, b, c, d = (sgn(rng, 1, 2, 3) for _ in range(4))
    P = rng.choice([{(2, 0): 1, (0, 2): sgn(rng, 1, 2)}, {(1, 1): rng.choice([1, 2])}, {(2, 0): 1, (1, 1): sgn(rng, 1, 2)}])
    w = rng.choice("uv")
    X, Y = {(1, 0): a, (0, 1): b}, {(1, 0): c, (0, 1): d}
    sub = lambda Q: {k: v for k, v in add({(1, 0): Q.get((1, 0), 0) * a + Q.get((0, 1), 0) * c}, {(0, 1): Q.get((1, 0), 0) * b + Q.get((0, 1), 0) * d}).items() if v}    # noqa: E731
    xw, yw = (a, c) if w == "u" else (b, d)
    sc = lambda Q, k: {q: v * k for q, v in Q.items()}                                       # noqa: E731
    A, B = sub(dx(P)), sub(dy(P))
    ok = add(sc(A, xw), sc(B, yw))
    if len(ok) < 2:
        raise Retry
    T = lambda Q: (f"z_{w}={ptex(Q, 'u', 'v')}", pval(Q, "u", "v"))                           # noqa: E731
    xo, yo = (b, d) if w == "u" else (a, c)
    o = "v" if w == "u" else "u"
    bad = [(T(add(sc(A, xo), sc(B, yo))), f"これは $z_{o}$ である."), (T(sc(A, xw)), "$y$ を通した変化もたす."), (T(sc(B, yw)), "$x$ を通した変化もたす."), (T(add(A, B)), f"$x_{w},\\ y_{w}$ をかけるのを忘れていないか."), (T(add(sc(A, xw), sc(B, yw), -1)), "2つの項の和である.")]
    bad = [z for z in bad if z[0][1] != "0"]
    zx, zy = dx(P), dy(P)
    cf = lambda Q, k: f"({ptex(Q)})\\cdot{'(' + str(k) + ')' if k < 0 else ' ' + str(k)}"      # noqa: E731
    Z = mul(mul(X, X), {(0, 0): P.get((2, 0), 0)})
    Z = add(add(Z, mul(mul(X, Y), {(0, 0): P.get((1, 1), 0)})), mul(mul(Y, Y), {(0, 0): P.get((0, 2), 0)}))
    return mk("u, v についての偏導関数", "標準", f"$z={ptex(P)},\\ x={ptex(X, 'u', 'v')},\\ y={ptex(Y, 'u', 'v')}$ のとき, $z_{w}$ を $u,\\ v$ の式で表せ.", T(ok), bad, [f"$z_{w}=z_xx_{w}+z_yy_{w}$."], [f"$z_x={ptex(zx)},\\ z_y={ptex(zy)}$, $x_{w}={xw},\\ y_{w}={yw}$ より $z_{w}={cf(zx, xw)}+{cf(zy, yw)}$.", f"$x,\\ y$ を $u,\\ v$ で表して整理すると ${T(ok)[0]}$."],
              dict(kind="part", f=pval(Z, "u", "v") if Z else "0", v=w), surf(pval(Z) if Z else "0*x", 2.0, (1, 0.5), names=["u", "v"]))


PO = [  # z の TeX, 値, z_r, z_θ
    lambda k: (f"{co1(k)}xy", f"{k}*x*y", (rf"{co1(k)}r\sin 2\theta", f"{k}*r*sin(2*t)"), (rf"{co1(k)}r^2\cos 2\theta", f"{k}*r**2*cos(2*t)"), (rf"{co1(k)}r\cos 2\theta", f"{k}*r*cos(2*t)"), (rf"{co1(k)}r^2\sin 2\theta", f"{k}*r**2*sin(2*t)")),
    lambda k: (rf"{co1(k)}{'(' if k > 1 else ''}x^2-y^2{')' if k > 1 else ''}", f"{k}*(x**2-y**2)", (rf"{2 * k}r\cos 2\theta", f"{2 * k}*r*cos(2*t)"), (rf"-{2 * k}r^2\sin 2\theta", f"-{2 * k}*r**2*sin(2*t)"), (rf"{2 * k}r", f"{2 * k}*r"), (rf"{2 * k}r^2\sin 2\theta", f"{2 * k}*r**2*sin(2*t)")),
    lambda k: (rf"{co1(k)}{'(' if k > 1 else ''}x^2+y^2{')' if k > 1 else ''}", f"{k}*(x**2+y**2)", (f"{2 * k}r", f"{2 * k}*r"), ("0", "0"), (rf"{2 * k}r\cos 2\theta", f"{2 * k}*r*cos(2*t)"), (f"{2 * k}r^2", f"{2 * k}*r**2")),
    lambda k: (rf"{k}x+y", f"{k}*x+y", (rf"{co1(k)}\cos\theta+\sin\theta", f"{k}*cos(t)+sin(t)"), (rf"-{co1(k)}r\sin\theta+r\cos\theta", f"-{k}*r*sin(t)+r*cos(t)"), (rf"{co1(k)}\cos\theta-\sin\theta", f"{k}*cos(t)-sin(t)"), (rf"{co1(k)}r\sin\theta+r\cos\theta", f"{k}*r*sin(t)+r*cos(t)")),
]


def g_cpol(rng):
    i, k = rng.randrange(len(PO)), rng.choice([1, 2, 3])
    z, zv, A, B, A2, B2 = PO[i](k)
    if i == 3:
        z = plus(co1(k) + "x", "y")
    w = rng.choice(["r", "t"])
    sy = "r" if w == "r" else r"\theta"
    T = lambda q: (f"z_{sy}={q[0]}", q[1])                                                    # noqa: E731
    ok, x1, x2 = (A, A2, B) if w == "r" else (B, B2, A)
    dv = (r"\cos\theta", r"\sin\theta") if w == "r" else (r"-r\sin\theta", r"r\cos\theta")
    ng = (ok[0][1:] if neg(ok[0]) else "-" + ok[0], f"-({ok[1]})")
    bad = [(T(x2), rf"これは $z_{{{r'\theta' if w == 'r' else 'r'}}}$ である."), (T(x1), "$x,\\ y$ を偏微分したときの関数と符号を確かめよう."), ((T(ng) if i != 3 else T(("r", "r"))), "符号を確かめよう." if i != 3 else "計算を確かめよう."), (T((rf"{k + 1}r\sin\theta\cos\theta", f"{k + 1}*r*sin(t)*cos(t)")), "$x=r\\cos\\theta,\\ y=r\\sin\\theta$ を代入して整理しなおそう."), (T((f"{2 * k + 1}r^3", f"{2 * k + 1}*r**3")), "計算を確かめよう.")]
    dZ = {0: (f"{co1(k)}y", f"{co1(k)}x"), 1: (f"{2 * k}x", f"-{2 * k}y"), 2: (f"{2 * k}x", f"{2 * k}y"), 3: (str(k), "1")}[i]
    m = lambda u, v: f"{u}\\cdot{'(' + v + ')' if neg(v) else ' ' + v}"                             # noqa: E731
    return mk("極座標での偏導関数", "標準", rf"$z={z},\ x=r\cos\theta,\ y=r\sin\theta$ のとき, $z_{{{sy}}}$ を $r,\ \theta$ の式で表せ.", T(ok), bad, [rf"$z_{{{sy}}}=z_xx_{{{sy}}}+z_yy_{{{sy}}}$.", r"$\sin 2\theta=2\sin\theta\cos\theta,\ \cos 2\theta=\cos^2\theta-\sin^2\theta$ を使って整理する."],
              [rf"$x_{{{sy}}}={dv[0]},\ y_{{{sy}}}={dv[1]}$ より $z_{{{sy}}}={plus(m(dZ[0], dv[0]), m(dZ[1], dv[1]))}$.", rf"$x=r\cos\theta,\ y=r\sin\theta$ を代入して整理すると $z_{{{sy}}}={ok[0]}$."], dict(kind="pol", z=zv, w=w), surf(zv, 2.0, (1, 0.5)))


REGISTRY_FV = [
    ProblemType("fv2_val", "2変数関数の値", "基本", g_val),
    ProblemType("fv2_dom", "定義域", "基本", g_dom),
    ProblemType("fv2_rot", "回転面の方程式", "基本", g_rot),
    ProblemType("fv2_lim", "2変数関数の極限", "標準", g_lim),
]
REGISTRY_PD = [
    ProblemType("pd_poly", "整式の偏微分", "基本", g_poly),
    ProblemType("pd_comp", "合成関数の偏微分", "基本", g_comp),
    ProblemType("pd_val", "偏微分係数", "基本", g_pval),
    ProblemType("pd_quo", "商の偏微分", "標準", g_quo),
    ProblemType("pd_prod", "積の偏微分", "標準", g_prod),
]
REGISTRY_TT = [
    ProblemType("tt_dz", "全微分", "基本", g_tot),
    ProblemType("tt_plane", "接平面の方程式", "基本", g_tan),
    ProblemType("tt_app", "変化量の近似", "標準", g_app),
    ProblemType("tt_rel", "誤差の割合", "標準", g_rel),
]
REGISTRY_CR = [
    ProblemType("cr_t", "dz/dt を求める", "基本", g_ct),
    ProblemType("cr_sym", "dz/dt を偏導関数で表す", "基本", g_csym),
    ProblemType("cr_val", "値だけから求める", "標準", g_cval),
    ProblemType("cr_uv", "u, v についての偏導関数", "標準", g_cuv),
    ProblemType("cr_pol", "極座標での偏導関数", "標準", g_cpol),
]


def tab_twovar():
    render("twovar", REGISTRY_FV, "演習 — 2変数関数", IIIB)


def tab_partial():
    render("partial", REGISTRY_PD, "演習 — 偏導関数", IIIB)


def tab_total():
    render("total", REGISTRY_TT, "演習 — 全微分", IIIB)


def tab_chain():
    render("chain2", REGISTRY_CR, "演習 — 合成関数の微分法", IIIB)
