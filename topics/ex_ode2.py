"""数学IIIA 4章 2節 の演習(1. 微分方程式の解, 2. 線形微分方程式, 3. 定数係数斉次, 4. 定数係数非斉次, 5. いろいろな線形微分方程式)

REGISTRY_TD 基本:一般解を選ぶ / 初期条件　標準:境界条件
REGISTRY_LW 基本:ロンスキアン / 非斉次の一般解　標準:線形従属な組 / 解の重ね合わせ
REGISTRY_CQ 基本:実数解 / 2重解 / 虚数解　標準:初期値問題 / 一般解から微分方程式を求める
REGISTRY_UC 基本:予想する形 / 右辺が多項式 / 右辺が指数関数　標準:右辺が三角関数 / 初期値問題
REGISTRY_SY 基本:y の消去 / t^α の形の解　標準:連立微分方程式の一般解 / 定数係数でない方程式の初期値問題
Choice.value は検算用の式(t, C1, C2 などの式)。graph は worksheet.py の ode2。
"""
import re
from fractions import Fraction
from math import gcd

from topics.courses import IIIA
from topics.ex_core import ProblemType, Retry, lin_tex, render, tex_fr
from topics.ex_ode1 import DX, X, cee, ee, flip, mk, mon, monv, neg, plus

F = Fraction
D2 = r"\dfrac{d^2x}{dt^2}"
ANY2 = "ただし, $C_1,\\ C_2$ は任意定数とする."
LAM = r"\lambda"


def lhs(p, q):
    """x'' + p x' + q x の TeX"""
    return plus(D2, lin_tex([(F(p), DX), (F(q), "x")]) if p or q else "")


def chq(p, q, v=LAM):
    return f"{lin_tex([(1, v + '^2'), (F(p), v)], F(q))}=0"


def pv(p, q, r="0"):
    """x'' = F(t, x, y)"""
    return f"({r})-({F(p)})*y-({F(q)})*x"


def trig(a, b, w, paren=True):
    """a cos wt + b sin wt の TeX(a, b は数か "C_1" など)"""
    n = "" if w == 1 else str(w)
    c, s = rf"\cos {n}t", rf"\sin {n}t"
    if isinstance(a, str):
        return f"{a}{c}{'' if neg(b) else '+'}{b}{s}"
    return lin_tex([(F(a), c), (F(b), s)])


def trv(a, b, w):
    return f"(({a})*cos({w}*t)+({b})*sin({w}*t))"


def sol(R, a="C", b=None):
    """斉次の解の (TeX, 値)。R = ("r", α, β), ("d", α), ("c", p, q)。a = "C" のとき一般解, そうでないとき係数 a, b"""
    k, sym = R[0], a == "C"
    A, B = ("C1", "C2") if sym else (F(a), F(b))
    if k == "r":
        v = f"({A})*exp(({R[1]})*t)+({B})*exp(({R[2]})*t)"
        if sym:
            return "+".join(c + (ee(z) if z else "") for c, z in zip(("C_1", "C_2"), R[1:])), v
        return plus(cee(A, R[1]) if A else "", cee(B, R[2]) if B else "") or "0", v
    if k == "d":
        v = f"(({A})+({B})*t)*exp(({R[1]})*t)"
        if sym:
            return rf"(C_1+C_2t){ee(R[1])}", v
        u = plus(mon(B, 1) if B else "", tex_fr(A) if A else "")
        return (f"({plus(tex_fr(A), mon(B, 1))}){ee(R[1])}" if A and B else cee(A, R[1]) if A else u + ee(R[1])), v
    p, q = R[1:]
    v = f"exp(({p})*t)*{trv(A, B, q)}"
    u = trig("C_1", "C_2", q) if sym else trig(A, B, q)
    if p == 0:
        return u, v
    one = not sym and (A == 0 or B == 0)
    return (ee(p) + (rf"\left({u}\right)" if not one else u) if not (one and neg(u)) else "-" + ee(p) + u[1:]), v


def coef(R):
    """微分方程式の係数 (p, q)"""
    if R[0] == "r":
        return -(R[1] + R[2]), R[1] * R[2]
    if R[0] == "d":
        return -2 * R[1], R[1] ** 2
    return -2 * R[1], R[1] ** 2 + R[2] ** 2


def lam(R):
    """特性方程式の解の TeX"""
    if R[0] == "r":
        return f"{LAM}={R[1]},\\ {R[2]}"
    if R[0] == "d":
        return f"{LAM}={R[1]}$ (2重解)$"
    i = ("" if R[2] == 1 else str(R[2])) + "i"
    return rf"{LAM}={R[1] if R[1] else ''}\pm {i}"


def start(R, a, b):
    """t = 0 での (x, dx/dt)"""
    if R[0] == "r":
        return a + b, a * R[1] + b * R[2]
    if R[0] == "d":
        return a, a * R[1] + b
    return a, a * R[1] + b * R[2]


def fin(s):
    """lam の "(2重解)" のための $ のあとしまつ"""
    return s.replace("$$", "")


def gr(f, P=(0, 1, 0), t=(-1, 3), x=(-5, 5), **k):
    return dict(kind="ode2", fx="y", fy=f, t=[float(z) for z in t], x=[float(z) for z in x], P=[float(z) for z in P], **k)


def view(R):
    return (-1, 6) if R[0] == "c" and R[1] <= 0 else (-1, 2)


def pick_root(rng, kinds="rdc", big=5):
    k = rng.choice(kinds)
    if k == "r":
        a, b = rng.sample(range(-big, big + 1), 2)
        return ("r", *sorted((a, b), reverse=True))
    if k == "d":
        return "d", rng.choice([1, 2, 3, 4, 5, -1, -2, -3, -4, -5])
    return "c", rng.choice([0, 1, 2, 3, -1, -2, -3]), rng.choice([1, 2, 3, 4, 5])


# ------------------------------------------------------------
# 1. 微分方程式の解
# ------------------------------------------------------------
def g_tgen(rng):
    s = rng.choice("ect")
    if s == "t":
        m = rng.choice([2, 3, 4])                                                           # α² - α - m(m-1) = 0: m, 1 - m
        N = m * (m - 1)
        G = lambda a, b: (f"C_1t^{a}" + (rf"+\dfrac{{C_2}}{{t^{{{-b}}}}}" if b < -1 else r"+\dfrac{C_2}{t}" if b == -1 else f"+C_2t^{b}"), f"C1*t**{a}+C2*t**({b})")    # noqa: E731
        ok, eq, Fv = G(m, 1 - m), rf"t^2{D2}={N}x", f"{N}*x/t**2"
        bad = [((f"Ct^{m}", f"C*t**{m}"), "解ではあるが, 任意定数が1個しかない."), (G(m, -m), f"$\\dfrac{{1}}{{t^{m}}}$ を代入して確かめよう."), (sol(("r", m, 1 - m)), "$t$ の累乗の形の解を考える."), (G(m, m + 1), f"$t^{m + 1}$ を代入して確かめよう.")]
        g = gr(Fv, (1, 1, 1), (0.1, 4))
    else:
        k = rng.choice([1, 2, 3, 4, 5])
        R1, R2 = ("r", k, -k), ("c", 0, k)
        R, Q = (R1, R2) if s == "e" else (R2, R1)
        N = k * k if s == "e" else -k * k
        ok, eq, Fv = sol(R), f"{D2}={lin_tex([(N, 'x')])}", f"({N})*x"
        one = (f"C{ee(k)}", f"C*exp({k}*t)") if s == "e" else (rf"C\sin {'' if k == 1 else k}t", f"C*sin({k}*t)")
        sq = ("r", k * k, -k * k) if s == "e" else ("c", 0, k * k)
        bad = [(one, "解ではあるが, 任意定数が1個しかない."), (sol(Q), "2回微分して, 右辺と符号を比べよう."), (sol(sq), f"2回微分すると ${abs(N)}^2$ が前に出てしまう.") if k > 1 else ((f"C_1{ee(1)}+C_2", "C1*exp(t)+C2") if s == "e" else (r"C_1\cos t+C_2", "C1*cos(t)+C2"), "定数の項を2回微分すると $0$ になる."), (sol(("d", k)), "2回微分して確かめよう.")]
        g = gr(Fv, (0, 1, 0), view(R))
    return mk("一般解を選ぶ", "基本", f"次のうち, 微分方程式 ${eq}$ の一般解であるものを選べ. {ANY2} ($C$ も任意定数とする.)", X(ok), [(X(z), w) for z, w in bad], ["2階微分方程式の一般解は, 任意定数を2個ふくむ.", "2回微分して, 方程式に代入する."],
              [f"$x={ok[0]}$ を2回微分して代入すると, 方程式が成り立つ.", "任意定数を2個ふくむので, 一般解である."], dict(kind="o2", F=Fv), g)


def nums(rng, lo=-3, hi=4):
    a, b = rng.randint(lo, hi), rng.randint(lo, hi)
    if a == 0 and b == 0:
        raise Retry
    return a, b


def ivp_bad(f, R, a, b, x0, v0):
    """初期条件のまちがいから作る誤答"""
    out = [(f(x0, v0), "$x$ と $\\dfrac{dx}{dt}$ の両方の式を作って, 連立方程式を解く."), (f(b, a), "$C_1$ と $C_2$ を取りちがえていないか.")]
    if R[0] == "d":
        out.append((f(a, v0), "積の微分を使って $\\dfrac{dx}{dt}$ を求めよう."))
    if R[0] == "c":
        out.append((f(a, b * R[2]), f"$\\sin {'' if R[2] == 1 else R[2]}t$ を微分すると ${R[2]}$ が前に出る."))
        if R[1]:
            out.append((f(a, v0 if F(v0, R[2]).denominator > 1 else v0 // R[2]), f"${ee(R[1])}$ も微分する."))
    return out + [(f(a, -b), "符号を確かめよう."), (f(-a, b), "符号を確かめよう."), (f(a + 1, b), "計算を確かめよう."), (f(a, b + 1), "計算を確かめよう."), (f(a + 1, b - 1), "計算を確かめよう.")]


def g_tivp(rng):
    k = rng.choice([1, 2, 3, 4])
    R = rng.choice([("r", k, -k), ("c", 0, k)])
    a, b = nums(rng)
    x0, v0 = start(R, a, b)
    N = k * k if R[0] == "r" else -k * k
    f = lambda p, q: sol(R, p, q)                                                           # noqa: E731
    ok = f(a, b)
    bad = [(z, w) for z, w in ivp_bad(f, R, a, b, x0, v0) if z[0] != "0"]
    dd = (f"{lin_tex([(k, 'C_1' + ee(k)), (-k, 'C_2' + ee(-k))])}" if R[0] == "r" else lin_tex([(-k, rf"C_1\sin {'' if k == 1 else k}t"), (k, rf"C_2\cos {'' if k == 1 else k}t")]))
    e2 = lin_tex([(k, "C_1"), (-k, "C_2")]) if R[0] == "r" else lin_tex([(k, "C_2")])
    return mk("初期条件を満たす解", "基本", f"微分方程式 ${D2}={lin_tex([(N, 'x')])}$ の一般解は $x={sol(R)[0]}$ ($C_1,\\ C_2$ は任意定数)である. 初期条件「$t=0$ のとき $x={x0},\\ {DX}={v0}$」を満たす解を求めよ.", X(ok), [(X(z), w) for z, w in bad],
              [f"一般解を微分すると ${DX}={dd}$.", "$t=0$ を代入して, $C_1,\\ C_2$ の連立方程式を作る."], [f"${'C_1+C_2' if R[0] == 'r' else 'C_1'}={x0}$, ${e2}={v0}$ より $C_1={a},\\ C_2={b}$.", f"よって $x={ok[0]}$."],
              dict(kind="i2", F=f"({N})*x", cond=[(0, 0, str(x0)), (1, 0, str(v0))]), gr(f"({N})*x", (0, x0, v0), view(R), (-max(5, abs(x0) + 2), max(5, abs(x0) + 2))))


def g_bvp(rng):
    a, b = nums(rng)
    if rng.random() < 0.55:
        k = rng.choice([1, 2, 3, 4])
        R, N = ("c", 0, k), -k * k
        f = lambda p, q: sol(R, p, q)                                                       # noqa: E731
        t1, x1 = rf"\dfrac{{\pi}}{{{2 * k}}}", b
        st = f"${D2}={lin_tex([(N, 'x')])}$ の一般解は $x={sol(R)[0]}$"
        cond, conds = f"$t=0$ のとき $x={a}$, $t={t1}$ のとき $x={b}$", [(0, 0, str(a)), (0, f"pi/{2 * k}", str(b))]
        eqs = f"$t=0$ を代入すると $C_1={a}$, $t={t1}$ を代入すると $C_2={b}$."
        bad = [(f(b, a), "$C_1$ と $C_2$ を取りちがえていないか."), (f(a, F(b, k)), "境界条件では $\\dfrac{dx}{dt}$ の値は使わない."), (f(a, -b), "符号を確かめよう."), (f(-a, b), "符号を確かめよう."), (f(a, b + 1), "計算を確かめよう."), (f(a + 1, b), "計算を確かめよう."), (f(a + b, b), "$\\cos 0=1,\\ \\sin 0=0$ である.")]
        g = gr(f"({N})*x", (0, a, k * b), (-0.5, 5), goal=[[3.14159265 / 2 / k, b]])
        Fv = f"({N})*x"
    else:
        m = rng.choice([2, 3])
        N = m * (m - 1)
        L = lambda p: mon(p, 1 - m)                                                         # noqa: E731
        f = lambda p, q: (plus(mon(p, m) if p else "", L(q) if q else "") or "0", f"({p})*t**{m}+({q})*t**({1 - m})")     # noqa: E731
        q = b * 2 ** (m - 1)
        x1, x2 = a + q, a * 2 ** m + b
        st = f"$t^2{D2}={N}x$ の一般解は $x=C_1t^{m}+{chr(92) + 'dfrac{C_2}{t' + ('' if m == 2 else '^' + str(m - 1)) + '}'}$"
        cond, conds = f"$t=1$ のとき $x={x1}$, $t=2$ のとき $x={x2}$", [(0, 1, str(x1)), (0, 2, str(x2))]
        eqs = f"$C_1+C_2={x1}$, ${2 ** m}C_1+{tex_fr(F(1, 2 ** (m - 1)))}C_2={x2}$ より $C_1={a},\\ C_2={q}$."
        bad = [(f(q, a), "$C_1$ と $C_2$ を取りちがえていないか."), (f(a, b), "$t=2$ を代入したときの $C_2$ の係数を確かめよう."), (f(a, -q), "符号を確かめよう."), (f(a + 1, q), "計算を確かめよう."), (f(a + 1, q - 1), "$t=2$ のときの条件も確かめよう."), (f(-a, q), "符号を確かめよう.")]
        Fv = f"{N}*x/t**2"
        g = gr(Fv, (1, x1, a * m + q * (1 - m)), (0.1, 3.5), (-max(6, abs(x1) + 2, abs(x2) + 2), max(6, abs(x1) + 2, abs(x2) + 2)), goal=[[2, x2]])
        b = q
    ok = f(a, b)
    return mk("境界条件を満たす解", "標準", f"微分方程式 {st} ($C_1,\\ C_2$ は任意定数)である. 境界条件「{cond}」を満たす解を求めよ.", X(ok), [(X(z), w) for z, w in bad if z[0] != "0"], ["一般解に, 2つの $t$ の値を代入する.", "$C_1,\\ C_2$ の連立方程式を解く."],
              [eqs, f"よって $x={ok[0]}$."], dict(kind="i2", F=Fv, cond=conds), g)


# ------------------------------------------------------------
# 2. 線形微分方程式
# ------------------------------------------------------------
def det2(u, v, du, dv):
    return rf"\begin{{vmatrix}}{u}&{v}\\{du}&{dv}\end{{vmatrix}}"


def g_wro(rng):
    k = rng.choice("edpc")
    if k == "e":
        a, b = rng.sample([-3, -2, -1, 1, 2, 3, 4, 5], 2)
        u, v, uv, vv = ee(a), ee(b), f"exp({a}*t)", f"exp({b}*t)"
        W = lambda c, n: (cee(c, n), f"({c})*exp(({n})*t)")                                 # noqa: E731
        du, dv, ok = cee(a, a), cee(b, b), W(b - a, a + b)
        bad = [(W(a - b, a + b), "引く順番を確かめよう. $u\\dfrac{dv}{dt}-\\dfrac{du}{dt}v$ である."), (W(a + b, a + b), "行列式なので, 2つの積の差をとる.") if a + b else (W(1, 1), "計算を確かめよう."), (W(b - a, a * b), "$e^{at}\\cdot e^{bt}=e^{(a+b)t}$ である."), (W(1, a + b), "$\\dfrac{du}{dt},\\ \\dfrac{dv}{dt}$ の係数を確かめよう."), (W(b - a, a + b + 1), "指数を確かめよう.")]
    elif k == "d":
        a = rng.choice([-4, -3, -2, -1, 1, 2, 3, 4])
        u, v, uv, vv = ee(a), "t" + ee(a), f"exp({a}*t)", f"t*exp({a}*t)"
        du, dv = cee(a, a), f"({plus(mon(a, 1), '1')}){ee(a)}"
        ok = (ee(2 * a), f"exp({2 * a}*t)")
        bad = [((flip(ok[0]), f"-exp({2 * a}*t)"), "引く順番を確かめよう."), ((ee(a), f"exp({a}*t)"), f"${ee(a)}$ が2つかけられる."), ((f"({plus(mon(2 * a, 1), '1')}){ee(2 * a)}", f"(2*({a})*t+1)*exp({2 * a}*t)"), "行列式なので, 2つの積の差をとる."), ((f"({plus(mon(a, 1), '1')}){ee(2 * a)}", f"(({a})*t+1)*exp({2 * a}*t)"), "$\\dfrac{du}{dt}v$ を引くのを忘れていないか.")]
    elif k == "p":
        m, n = sorted(rng.sample([1, 2, 3, 4, 5], 2))
        u, v, uv, vv = mon(1, m), mon(1, n), f"t**{m}", f"t**{n}"
        du, dv = mon(m, m - 1), mon(n, n - 1)
        W = lambda c, z: (mon(c, z), monv(c, z))                                            # noqa: E731
        ok = W(n - m, m + n - 1)
        bad = [(W(m - n, m + n - 1), "引く順番を確かめよう."), (W(m + n, m + n - 1), "行列式なので, 2つの積の差をとる."), (W(n - m, m + n), "微分すると, 次数が1つ下がる."), (W(1, m + n - 1), "微分したときの係数を確かめよう."), (W(n - m, m * n), "$t^mt^n=t^{m+n}$ である.")]
    else:
        q, p = rng.choice([1, 2, 3, 4, 5]), rng.choice([0, 0, 1, 2, -1, -2])
        n = "" if q == 1 else str(q)
        E_ = ee(p) if p else ""
        u, v, uv, vv = rf"{E_}\cos {n}t", rf"{E_}\sin {n}t", f"exp({p}*t)*cos({q}*t)", f"exp({p}*t)*sin({q}*t)"
        du, dv = r"\dfrac{du}{dt}", r"\dfrac{dv}{dt}"
        W = lambda c, z: (cee(c, z), f"({c})*exp(({z})*t)")                                 # noqa: E731
        ok = W(q, 2 * p)
        bad = [(W(-q, 2 * p), "引く順番を確かめよう."), ((rf"{'' if ok[0] == '1' else ok[0]}\cos {2 * q}t", f"{ok[1]}*cos({2 * q}*t)"), "$\\cos$ を微分すると $-\\sin$ になる. 符号を確かめよう."), (W(q + 1, 2 * p), "$\\cos^2\\theta+\\sin^2\\theta=1$ を使おう."), (W(1, 2 * p), "微分したときに前に出る係数を確かめよう."), (W(q, p) if p else W(2 * q, 0), "計算を確かめよう."), (W(q * q + 1, 2 * p), "計算を確かめよう.")]
    return mk("ロンスキアン", "基本", f"2つの関数 $u={u},\\ v={v}$ のロンスキアン $W(u,\\ v)$ を求めよ.", ok, bad, [r"$W(u,\ v)=u\dfrac{dv}{dt}-\dfrac{du}{dt}v$."],
              [rf"$W(u,\ v)={det2(u, v, du, dv)}=u\dfrac{{dv}}{{dt}}-\dfrac{{du}}{{dt}}v$.", f"計算すると $W(u,\\ v)={ok[0]}$. 恒等的には $0$ でないので, $u,\\ v$ は線形独立である."], dict(kind="wron", u=uv, v=vv), dict(kind="trace", fs=[[tx(uv), "u"], [tx(vv), "v"]], x=[-2, 2], t=1, choose=True, var="t"))


def tx(s):
    """式の変数 t を x に(関数の名前は変えない)"""
    return re.sub(r"\bt\b", "x", s)


DEP = [  # (u, v, 値, 値, 説明)
    lambda r: (lambda a: (r"e^t", f"e^{{t+{a}}}", "exp(t)", f"exp(t+{a})", f"$e^{{t+{a}}}=e^{{{a}}}e^t$".replace("e^{1}", "e")))(r.choice([1, 2, 3])),
    lambda r: (r"\sin 2t", r"\sin t\cos t", "sin(2*t)", "sin(t)*cos(t)", r"$\sin 2t=2\sin t\cos t$"),
    lambda r: (lambda n: (r"\log t", rf"\log t^{n}", "log(t)", f"log(t**{n})", rf"$\log t^{n}={n}\log t$"))(r.choice([2, 3, 4])),
    lambda r: (r"\cos 2t", r"\cos^2 t-\sin^2 t", "cos(2*t)", "cos(t)**2-sin(t)**2", r"$\cos 2t=\cos^2 t-\sin^2 t$"),
    lambda r: (r"1-\cos 2t", r"\sin^2 t", "1-cos(2*t)", "sin(t)**2", r"$1-\cos 2t=2\sin^2 t$"),
    lambda r: (lambda a: (f"t+{a}", f"{2 * 1}t+{2 * a}", f"t+{a}", f"2*t+{2 * a}", f"$2t+{2 * a}=2(t+{a})$"))(r.choice([1, 2, 3])),
]
IND = [
    lambda r: (lambda a: ("e^t", ee(a), "exp(t)", f"exp({a}*t)"))(r.choice([2, 3, -1, -2])),
    lambda r: (lambda a: ("t", f"t+{a}", "t", f"t+{a}"))(r.choice([1, 2, 3])),
    lambda r: (r"\sin t", r"\sin 2t", "sin(t)", "sin(2*t)"),
    lambda r: (r"\cos t", r"\sin t", "cos(t)", "sin(t)"),
    lambda r: (lambda a: (ee(a), "t" + ee(a), f"exp({a}*t)", f"t*exp({a}*t)"))(r.choice([1, 2, -1, -2])),
    lambda r: (lambda a: (r"\log t", rf"\log(t+{a})", "log(t)", f"log(t+{a})"))(r.choice([1, 2, 3])),
    lambda r: (r"\cos^2 t", r"\sin^2 t", "cos(t)**2", "sin(t)**2"),
    lambda r: ("t", "t^2", "t", "t**2"),
]


def g_dep(rng):
    d = rng.choice(DEP)(rng)
    S = lambda z: (f"{z[0]},\\ \\ {z[1]}", f"({z[2]})+7*({z[3]})")                          # noqa: E731
    bad = []
    for h in rng.sample(IND, 3):
        z = h(rng)
        bad.append((S(z), "一方が他方の定数倍になっていない. この2つは線形独立である."))
    p = mk("線形従属な組", "標準", "次の2つの関数の組のうち, 線形従属であるものを選べ. ただし, $t>0$ とする.", S(d), bad, ["線形従属とは, 一方が他方の定数倍になっていることである.", "公式を使って, 式を変形してみよう."],
           [f"{d[4]} なので, 一方が他方の定数倍である. よって, 線形従属である."], dict(kind="dep"), dict(kind="trace", fs=[[tx(d[2]), "1つ目"], [tx(d[3]), "2つ目"]], x=[0.05, 6], t=1, choose=True, var="t"))
    return p


def part(rng, R, kinds="pe"):
    """非斉次の右辺 r と1つの解 x1: (r の TeX, 値, x1 の TeX, 値, 予想の形, x1(0), x1'(0), 途中の式)"""
    p, q = coef(R)
    k = rng.choice(kinds)
    if k == "p":
        if q == 0:
            raise Retry
        d = rng.choice([1, 1, 2])
        A = rng.choice([1, 2, -1, -2, 3])
        B, C = rng.randint(-3, 4), rng.randint(-3, 4)
        c = [C, A, 0] if d == 1 else [C, B, A]
        r = [2 * c[2] + p * c[1] + q * c[0], 2 * p * c[2] + q * c[1], q * c[2]]
        if max(map(abs, r)) > 30:
            raise Retry
        P = lambda c: lin_tex([(c[2], "t^2"), (c[1], "t")], c[0])                            # noqa: E731
        V = lambda c: f"({c[0]})+({c[1]})*t+({c[2]})*t**2"                                   # noqa: E731
        form = "At+B" if d == 1 else "At^2+Bt+C"
        co = f"$A={A},\\ B={C}$" if d == 1 else f"$A={A},\\ B={B},\\ C={C}$"
        return P(r), V(r), P(c), V(c), form, c[0], c[1], co, k
    if k == "e":
        a = rng.choice([1, 2, 3, 4, -1, -2, -3])
        m = a * a + p * a + q
        A = rng.choice([1, 2, 3, -1, -2])
        if m == 0 or abs(m * A) > 40:
            raise Retry
        return cee(m * A, a), f"({m * A})*exp({a}*t)", cee(A, a), f"({A})*exp({a}*t)", "A" + ee(a), A, a * A, (f"${lin_tex([(m, 'A')])}={m * A}$ より $A={A}$"), k
    w = rng.choice([1, 2, 3])
    u, v = q - w * w, p * w
    if (u, v) == (0, 0) or v == 0 and R[0] == "c" and R[2] == w:
        raise Retry
    g = gcd(u, v)
    s = rng.choice([1, 1, -1, 2])
    D = (u * u + v * v) // g * s
    if abs(D) > 40:
        raise Retry
    c = rng.random() < 0.5                                                                  # 右辺が cos
    A, B = (u // g * s, v // g * s) if c else (-v // g * s, u // g * s)
    rt = trig(D if c else 0, 0 if c else D, w)
    form = trig("A", "B", w)
    n1, n2 = lin_tex([(u, "A"), (v, "B")]), lin_tex([(-v, "A"), (u, "B")])
    return rt, trv(D if c else 0, 0 if c else D, w), trig(A, B, w), trv(A, B, w), form, A, B * w, f"${n1}={D if c else 0},\\ {n2}={0 if c else D}$ より $A={A},\\ B={B}$", k


def g_wgen(rng):
    R = pick_root(rng, big=4)
    p, q = coef(R)
    rt, rv, xt, xv, *_ = part(rng, R, "pe")
    H = sol(R)
    u = {"r": lambda: [ee(R[1]) if R[1] else "1", ee(R[2]) if R[2] else "1"], "d": lambda: [ee(R[1]), "t" + ee(R[1])], "c": lambda: [(ee(R[1]) if R[1] else "") + rf"\{f} {'' if R[2] == 1 else R[2]}t" for f in ("cos", "sin")]}[R[0]]()
    ok = (plus(xt, H[0]), f"{xv}+{H[1]}")
    par = rf"\left({xt}\right)" if not xt.startswith("-") and any(z in xt[1:] for z in "+-") and "e^" not in xt or xt.startswith("-") else xt
    bad = [(H, "これは右辺を $0$ とした斉次の方程式の一般解である."), ((f"C_1{par}+C_2{u[0]}", f"C1*({xv})+C2*({sol(R, 1, 0)[1]})"), "非斉次の方程式の解には, 任意定数をつけない."), ((plus(xt, "C_1+C_2"), f"{xv}+C1+C2"), "任意定数は, 斉次の方程式の解にかける."), ((plus(flip(xt) if not any(z in xt[1:] for z in "+-") or "e^" in xt else rf"-\left({xt}\right)", H[0]), f"-({xv})+{H[1]}"), "非斉次の方程式の解の符号を変えると, 右辺の符号も変わってしまう.")]
    return mk("非斉次の一般解の形", "基本", f"微分方程式 ${lhs(p, q)}={rt}$ は $x={xt}$ を1つの解にもつ. また, 右辺を $0$ とした斉次の方程式は, 線形独立な解 ${u[0]},\\ {u[1]}$ をもつ. もとの方程式の一般解を選べ. {ANY2}", X(ok), [(X(z), w) for z, w in bad],
              ["(非斉次の一般解) = (1つの解) + (斉次の一般解)."], [f"斉次の一般解は $x={H[0]}$.", f"これに1つの解 ${xt}$ をたして $x={ok[0]}$."], dict(kind="o2", F=pv(p, q, rv)), gr(pv(p, q, rv), t=view(R)))


def g_sup(rng):
    a, b = rng.sample([2, 3, 4, -1, -2, -3, 5], 2)
    R1, R2 = rng.sample([("t", "t"), (r"\sin t", "sin(t)"), (ee(3), "exp(3*t)"), ("t^2", "t**2"), (r"\cos 2t", "cos(2*t)")], 2)
    p, q = coef(pick_root(rng, big=4))
    S = lambda m, n: (lin_tex([(F(m), "x_1"), (F(n), "x_2")]), f"({F(m)})*x+({F(n)})*u")      # noqa: E731
    bad = [(S(1, 1), f"$x_1+x_2$ は $L(x)={R1[0]}+{R2[0]}$ の解である."), (S(b, a), "$x_1$ と $x_2$ の係数を取りちがえていないか."), (S(F(1, a), F(1, b)), f"$L(cx)=cL(x)$ である. 割るのではなく, かける."), (S(a, -b), "符号を確かめよう."), (S(a * a, b * b), "$L(cx)=cL(x)$ である.")]
    L_ = lhs(p, q)
    return mk("解の重ね合わせ", "標準", f"$L(x)={L_}$ とする. $x_1$ は $L(x)={R1[0]}$ の解, $x_2$ は $L(x)={R2[0]}$ の解である. このとき, $L(x)={lin_tex([(a, R1[0]), (b, R2[0])])}$ の1つの解を選べ.", X(S(a, b)), [(X(z), w) for z, w in bad], ["$L(c_1x_1+c_2x_2)=c_1L(x_1)+c_2L(x_2)$ を使う."],
              [f"$L({lin_tex([(a, 'x_1'), (b, 'x_2')])})={lin_tex([(a, 'L(x_1)'), (b, 'L(x_2)')])}={lin_tex([(a, R1[0]), (b, R2[0])])}$ となる."], dict(kind="sup", a=a, b=b), gr(pv(p, q, f"({a})*{R1[1]}+({b})*{R2[1]}"), (0, 0, 0), (-1, 2)))


# ------------------------------------------------------------
# 3. 定数係数斉次線形微分方程式
# ------------------------------------------------------------
def hom(rng, kind, title):
    R = pick_root(rng, kind)
    p, q = coef(R)
    ok, W = sol(R), "特性方程式の解の符号を確かめよう."
    if kind == "r":
        a, b = R[1:]
        bad = [(sol(("r", -b, -a)), W), (sol(("r", a, -b)) if b else (f"C_1{ee(a)}+C_2t", f"C1*exp({a}*t)+C2*t"), W if b else f"$\\lambda=0$ のとき $e^{{0}}=1$ なので, 解は定数である."), (sol(("d", a)) if a else sol(("d", b)), "この形になるのは, 2重解のときである."), (sol(("r", -a, b)), W), ((f"C{ee(a)}" if a else f"C{ee(b)}", f"C*exp({a or b}*t)"), "任意定数が2個必要である."), (sol(("r", a + 1, b)), "特性方程式を解きなおそう.")]
        bad = [(z, w) for z, w in bad if "+C_2+" not in z[0]]
    elif kind == "d":
        a = R[1]
        bad = [(sol(("d", -a)), W), ((f"C_1{ee(a)}+C_2{ee(a)}", f"(C1+C2)*exp({a}*t)"), f"これは $(C_1+C_2){ee(a)}$ とまとめられ, 任意定数は実質1個である."), (sol(("r", a, -a)), "特性方程式は2重解をもつ."), (sol(("c", 0, abs(a))), "この形になるのは, 虚数解のときである.")]
    else:
        m, n = R[1:]
        bad = [(sol(("c", -m, n)), W)] if m else [(sol(("r", n, -n)), "特性方程式の解は虚数である.")]
        bad += [(sol(("c", n, abs(m))) if m else (sol(("c", 0, n * n)) if n > 1 else sol(("d", 1))), "実部は $e$ の指数, 虚部は $\\cos,\\ \\sin$ の中に入る." if m else "特性方程式の解を確かめよう."), (sol(("r", m + n, m - n)), "特性方程式の解は虚数である."), (sol(("c", 2 * m, 2 * n)), "解の公式の分母を確かめよう."), (sol(("c", m, n + 1)), "特性方程式を解きなおそう.")]
    return mk(title, "基本", f"微分方程式 ${lhs(p, q)}=0$ の一般解を求めよ. {ANY2}", X(ok), [(X(z), w) for z, w in bad], [f"特性方程式は ${chq(p, q)}$.", {"r": "異なる2つの実数解 $\\alpha,\\ \\beta$ のとき, $e^{\\alpha t}$ と $e^{\\beta t}$ を使う.", "d": "2重解のときは, $e^{\\alpha t}$ と $te^{\\alpha t}$ を使う.", "c": "虚数解 $p\\pm qi$ のとき, $e^{pt}\\cos qt$ と $e^{pt}\\sin qt$ を使う."}[kind]],
              [fin(f"特性方程式 ${chq(p, q)}$ の解は ${lam(R)}$."), f"よって $x={ok[0]}$."], dict(kind="o2", F=pv(p, q)), gr(pv(p, q), t=view(R)))


def g_creal(rng):
    return hom(rng, "r", "異なる2つの実数解")


def g_cdbl(rng):
    return hom(rng, "d", "2重解")


def g_ccpx(rng):
    return hom(rng, "c", "虚数解")


def g_civp(rng):
    R = pick_root(rng, big=4)
    p, q = coef(R)
    a, b = nums(rng)
    x0, v0 = start(R, a, b)
    if abs(v0) > 15:
        raise Retry
    f = lambda m, n: sol(R, m, n)                                                           # noqa: E731
    ok, G = f(a, b), sol(R)
    bad = [(z, w) for z, w in ivp_bad(f, R, a, b, x0, v0) if z[0] != "0"]
    e1 = "C_1+C_2" if R[0] == "r" else "C_1"
    e2 = lin_tex([(R[1], "C_1"), (R[2], "C_2")]) if R[0] == "r" else lin_tex([(R[1], "C_1"), (1 if R[0] == "d" else R[2], "C_2")])
    m = max(5, abs(x0) + 2)
    return mk("定数係数斉次の初期値問題", "標準", f"微分方程式 ${lhs(p, q)}=0$ の解のうち, 初期条件「$t=0$ のとき $x={x0},\\ {DX}={v0}$」を満たすものを求めよ.", X(ok), [(X(z), w) for z, w in bad], ["特性方程式を解いて, 一般解を求める.", f"一般解を微分して, $x$ と ${DX}$ に $t=0$ を代入する."],
              [fin(f"特性方程式の解は ${lam(R)}$. 一般解は $x={G[0]}$."), f"初期条件より ${e1}={x0}$, ${e2}={v0}$. これを解いて $C_1={a},\\ C_2={b}$.", f"よって $x={ok[0]}$."], dict(kind="i2", F=pv(p, q), cond=[(0, 0, str(x0)), (1, 0, str(v0))]), gr(pv(p, q), (0, x0, v0), view(R), (-m, m)))


def g_ceq(rng):
    R = pick_root(rng)
    p, q = coef(R)
    if p == 0 or q == 0:
        raise Retry
    E_ = lambda m, n: (f"{lhs(m, n)}=0", f"({F(m)})*u+({F(n)})*x")                          # noqa: E731
    s = R[1:] if R[0] == "r" else (R[1], R[1]) if R[0] == "d" else None
    bad = [(E_(-p, q), "$\\lambda$ の1次の項の符号は, 解の和の符号と反対になる."), (E_(q, p), "係数の位置を確かめよう."), (E_(p, -q), "定数項は, 2つの解の積である.")]
    if R[0] == "c":
        bad.insert(1, (E_(p, R[1] ** 2 - R[2] ** 2), "$(p+qi)(p-qi)=p^2+q^2$ である."))
    bad.append((E_(p, q + 1), "計算を確かめよう."))
    prod = f"({LAM}{'-' if s[0] >= 0 else '+'}{abs(s[0])})({LAM}{'-' if s[1] >= 0 else '+'}{abs(s[1])})=0" if s else None
    if R[0] == "d":
        prod = f"({LAM}{'-' if s[0] >= 0 else '+'}{abs(s[0])})^2=0"
    if not s:
        prod = f"({LAM}{'-' if R[1] >= 0 else '+'}{abs(R[1])})^2=-{R[2] ** 2}"
    return mk("一般解から微分方程式を求める", "標準", f"一般解が $x={sol(R)[0]}$ ($C_1,\\ C_2$ は任意定数)である微分方程式を選べ.", E_(p, q), bad, ["一般解の形から, 特性方程式の解を読みとる.", "その解をもつ2次方程式を作る."],
              [fin(f"特性方程式の解は ${lam(R)}$ なので, 特性方程式は ${prod}$, すなわち ${chq(p, q)}$."), f"よって ${lhs(p, q)}=0$."], dict(kind="eq", x=sol(R)[1]), gr(pv(p, q), t=view(R)))


# ------------------------------------------------------------
# 4. 定数係数非斉次線形微分方程式
# ------------------------------------------------------------
def g_form(rng):
    R = pick_root(rng, big=4)
    p, q = coef(R)
    rt, rv, xt, xv, form, x10, v10, _, k = part(rng, R, "pet")
    if x10 == 0 or k == "t" and v10 == 0:                        # 係数が 0 だと, 項のたりない予想でも解が見つかる
        raise Retry
    P1, P2, P0 = ("At+B", "A*t+B"), ("At^2+Bt+C", "A*t**2+B*t+D"), ("At^2", "A*t**2")
    if k == "p":
        d2 = form != "At+B"
        ok = P2 if d2 else P1
        bad = [(P0 if d2 else ("At", "A*t"), "微分すると低い次数の項が現れるので, それらの項も入れておく."), (P1 if d2 else P0, "右辺と同じ次数の多項式を考える."), (("Ae^t", "A*exp(t)"), "右辺は指数関数ではない."), (((r"A\cos t+B\sin t"), "A*cos(t)+B*sin(t)"), "右辺は三角関数ではない.")]
    elif k == "e":
        a = int(rv.split("exp(")[1].split("*")[0])
        ok = ("A" + ee(a), f"A*exp({a}*t)")
        bad = [(("A" + ee(-a), f"A*exp({-a}*t)"), "指数は, 微分しても変わらない. 右辺と同じ指数にする."), (("At+B", "A*t+B"), "右辺は多項式ではない."), ((ee(a) + "+A", f"exp({a}*t)+A"), "係数は, 右辺の関数にかける."), (("Ae^{At}", "A*exp(A*t)"), "指数は右辺と同じ値に決まっている.")]
    else:
        w = int(rv.split("cos(")[1].split("*")[0])
        n = "" if w == 1 else str(w)
        ok = (form, trv("A", "B", w))
        c, s = (rf"A\cos {n}t", f"A*cos({w}*t)"), (rf"A\sin {n}t", f"A*sin({w}*t)")
        only, other = (c, s) if r"\cos" in rt else (s, c)
        bad = [(only, "1回微分すると $\\cos$ と $\\sin$ が入れかわるので, 両方の項が必要である."), (other, "$\\cos$ と $\\sin$ の両方の項が必要である."), (("A" + ee(w), f"A*exp({w}*t)"), "右辺は指数関数ではない."), ((trig("A", "B", w + 1), trv("A", "B", w + 1)), "角の係数は, 右辺と同じにする.")]
        if p == 0:
            raise Retry
    return mk("予想する解の形", "基本", f"微分方程式 ${lhs(p, q)}={rt}$ の1つの解を, 未定係数法で求めたい. 解の形の予想として適切なものを選べ. ただし, $A,\\ B,\\ C$ は定数とする.", X(ok), [(X(z), w) for z, w in bad], ["右辺の関数を微分すると, どんな関数が現れるか考えよう.", "何回微分しても, 予想した形の中におさまるようにする."],
              [f"右辺と同じ種類の関数で, 微分して現れる項もすべてふくむ $x={ok[0]}$ と予想する.", f"代入して係数を決めると, $x={xt}$ が1つの解になる."], dict(kind="form", F=pv(p, q, rv), x=xv, k=k), gr(pv(p, q, rv), (0, 0, 0), view(R)))


def nonhom(rng, k, title, level):
    R = pick_root(rng, big=4)
    p, q = coef(R)
    if k == "t" and p == 0 and rng.random() < 0.6:
        raise Retry
    rt, rv, xt, xv, form, x10, v10, co_, _ = part(rng, R, k)
    H = sol(R)
    J = lambda a, b, h=H: (plus(a, h[0]), f"{b}+{h[1]}")                                    # noqa: E731
    ok = J(xt, xv)
    neg_ = {"r": lambda: ("r", -R[2], -R[1]), "d": lambda: ("d", -R[1]), "c": lambda: ("c", -R[1], R[2])}[R[0]]()
    bad = [(J(rt, rv), "右辺をそのままたすのではなく, 代入して係数を決める."), (J(xt, xv, sol(neg_)), "斉次の一般解の符号を確かめよう.")]
    if k == "e":
        A, a = F(xv.split(")")[0].strip("(")), int(xv.split("exp(")[1].split("*")[0])
        bad += [(J(cee(-A, a), f"-({xv})"), "係数の符号を確かめよう."), (J(cee(A + 1, a) if A != -1 else cee(2, a), f"({A + 1 if A != -1 else 2})*exp({a}*t)"), "係数を比べるところを確かめよう."), (J(cee(2 * A, a), f"2*({xv})"), "係数を比べるところを確かめよう.")]
    elif k == "p":
        bad += [(J(*pshift(xv, 1)), "定数項を比べるとき, 微分した項から出る定数も考える."), (J(*pshift(xv, 0)), "定数項を比べるとき, 微分した項から出る定数も考える."), (J(*pshift(xv, -2)), "係数を比べるところを確かめよう.")]
    else:
        A, B, w = trparse(xv)
        bad += [(J(trig(B, A, w), trv(B, A, w)), "$\\cos$ の係数と $\\sin$ の係数を取りちがえていないか."), (J(trig(-A, B, w), trv(-A, B, w)), "$\\sin,\\ \\cos$ を微分したときの符号を確かめよう."), (J(trig(A, -B, w), trv(A, -B, w)), "$\\sin,\\ \\cos$ を微分したときの符号を確かめよう."), (J(trig(A + 1, B, w), trv(A + 1, B, w)), "連立方程式を解きなおそう.")]
    return mk(title, level, f"微分方程式 ${lhs(p, q)}={rt}$ の一般解を求めよ. {ANY2}", X(ok), [(X(z), w) for z, w in bad], ["(1つの解) + (斉次の一般解) の形である.", f"1つの解を $x={form}$ と予想して代入する."],
              [fin(f"斉次の方程式の特性方程式 ${chq(p, q)}$ の解は ${lam(R)}$. 斉次の一般解は $x={H[0]}$."), f"1つの解を $x={form}$ と予想して代入し, 係数を比べると {co_}.", f"よって, 一般解は $x={ok[0]}$."], dict(kind="o2", F=pv(p, q, rv)), gr(pv(p, q, rv), (0, 0, 0), view(R)))


def pshift(v, d):
    """多項式の値の文字列から, 定数項を d ずらした(0 のときは定数項を消した)もの"""
    c = [int(z.split(")")[0]) for z in v.split("(")[1:]]
    c[0] = c[0] + d if d else 0
    return lin_tex([(c[2], "t^2"), (c[1], "t")], c[0]), f"({c[0]})+({c[1]})*t+({c[2]})*t**2"


def trparse(v):
    """trv の文字列 → (A, B, w)"""
    a, b = v[1:-1].split("+(")
    return F(a.split(")")[0].strip("(")), F(b.split(")")[0]), int(a.split("cos(")[1].split("*")[0])


def g_npol(rng):
    return nonhom(rng, "p", "右辺が多項式", "基本")


def g_nexp(rng):
    return nonhom(rng, "e", "右辺が指数関数", "基本")


def g_ntri(rng):
    return nonhom(rng, "t", "右辺が三角関数", "標準")


def g_nivp(rng):
    R = pick_root(rng, big=3)
    p, q = coef(R)
    rt, rv, xt, xv, form, x10, v10, co_, k = part(rng, R, "pe")
    a, b = nums(rng, -3, 3)
    h0, h1 = start(R, a, b)
    x0, v0 = x10 + h0, v10 + h1
    if abs(v0) > 15:
        raise Retry
    f = lambda m, n: (plus(xt, sol(R, m, n)[0]) if m or n else xt, f"{xv}+{sol(R, m, n)[1]}")                             # noqa: E731
    ok, H = f(a, b), sol(R)
    fa, fb = {"r": lambda: (F(v0 - R[2] * x0, R[1] - R[2]), F(R[1] * x0 - v0, R[1] - R[2])), "d": lambda: (F(x0), F(v0 - R[1] * x0)), "c": lambda: (F(x0), F(v0 - R[1] * x0, R[2]))}[R[0]]()
    bad = [(f(fa, fb), "初期条件は, 斉次の部分だけでなく, 一般解全体に代入する."), (f(b, a), "$C_1$ と $C_2$ を取りちがえていないか."), (f(a, -b), "符号を確かめよう."), (f(-a, b), "符号を確かめよう."), (f(a + 1, b - 1), "計算を確かめよう."), (f(a, b + 1), "計算を確かめよう."), (f(a + 1, b), "計算を確かめよう.")]
    e1 = "C_1+C_2" if R[0] == "r" else "C_1"
    e2 = lin_tex([(R[1], "C_1"), (R[2], "C_2")]) if R[0] == "r" else lin_tex([(R[1], "C_1"), (1 if R[0] == "d" else R[2], "C_2")])
    m = max(5, abs(x0) + 2)
    return mk("定数係数非斉次の初期値問題", "標準", f"微分方程式 ${lhs(p, q)}={rt}$ の解のうち, 初期条件「$t=0$ のとき $x={x0},\\ {DX}={v0}$」を満たすものを求めよ.", X(ok), [(X(z), w) for z, w in bad], ["まず一般解を求める.", "初期条件は, 一般解(1つの解もふくめた全体)に代入する."],
              [fin(f"斉次の一般解は $x={H[0]}$. $x={form}$ と予想して, 1つの解 $x={xt}$ を得る."), f"一般解 $x={plus(xt, H[0])}$ に初期条件を代入すると ${plus(tex_fr(x10), e1) if x10 else e1}={x0}$, ${plus(tex_fr(v10), e2) if v10 else e2}={v0}$. よって $C_1={a},\\ C_2={b}$.", f"求める解は $x={ok[0]}$."], dict(kind="i2", F=pv(p, q, rv), cond=[(0, 0, str(x0)), (1, 0, str(v0))]), gr(pv(p, q, rv), (0, x0, v0), view(R), (-m, m)))


# ------------------------------------------------------------
# 5. いろいろな線形微分方程式
# ------------------------------------------------------------
DY = r"\dfrac{dy}{dt}"


def mat(rng, kinds):
    """(a, b, c, d) と特性方程式の解。x' = ax + by, y' = cx + dy"""
    a, d = rng.randint(-3, 4), rng.randint(-3, 4)
    b, c = rng.choice([1, 2, -1, -2, 3, 4, -3, -4]), rng.choice([1, 2, 3, 4, -1, -2, -3, -4])
    p, q = -(a + d), a * d - b * c
    D = p * p - 4 * q
    s = int(abs(D) ** 0.5 + 0.5)
    if D > 0 and s * s == D and "r" in kinds:
        R = ("r", (-p + s) // 2, (-p - s) // 2)
    elif D == 0 and p and "d" in kinds:
        R = ("d", -p // 2)
    elif D < 0 and s * s == -D and p % 2 == 0 and s % 2 == 0 and "c" in kinds:
        R = ("c", -p // 2, s // 2)
    else:
        raise Retry
    return a, b, c, d, p, q, R


def sysx(a, b, c, d):
    return f"{DX}={lin_tex([(a, 'x'), (b, 'y')])},\\ {DY}={lin_tex([(c, 'x'), (d, 'y')])}"


def sgraph(a, b, c, d, t=(0, 2)):
    return dict(kind="ode2", fx=f"({a})*x+({b})*y", fy=f"({c})*x+({d})*y", t=[float(z) for z in t], x=[-6.0, 6.0], P=[0.0, 1.0, 0.5], sys=True)


def g_elim(rng):
    a, b, c, d, p, q, R = mat(rng, "rdc")
    E_ = lambda m, n: (f"{lhs(m, n)}=0", f"({m})*u+({n})*x")                                 # noqa: E731
    bad = [(E_(-p, q), "代入した後, 移項の符号を確かめよう."), (E_(p, a * d + b * c), "$y$ を代入したときの符号を確かめよう."), (E_(p, -q), "移項の符号を確かめよう."), (E_(-d if d else 1, q), f"$y$ の式にふくまれる ${DX}$ も考える."), (E_(p, a * d) if a * d else E_(p, q + 1), "$x$ の項を見落としていないか.")]
    y = ysol(a, b)
    return mk("y の消去", "基本", f"連立微分方程式 ${sysx(a, b, c, d)}$ から $y$ を消去して得られる, $x$ の2階微分方程式を選べ.", E_(p, q), bad, [f"第1式から $y={y}$.", "これを微分した式とともに, 第2式に代入する."],
              [f"第1式より $y={y}$. 両辺を微分して ${DY}={tex_fr(F(1, b)) if b not in (1, -1) else '' if b == 1 else '-'}\\left({plus(D2, lin_tex([(-a, DX)]) if a else '')}\\right)$.", f"第2式に代入して整理すると ${lhs(p, q)}=0$."], dict(kind="elim", M=[a, b, c, d]), sgraph(a, b, c, d))


def ysol(a, b):
    """第1式を y について解いた TeX"""
    k = "" if b == 1 else "-" if b == -1 else tex_fr(F(1, b))
    i = plus(DX, lin_tex([(-a, "x")]) if a else "")
    return (i if k == "" else k + (rf"\left({i}\right)" if a else i))


def ce(c, body):
    return lin_tex([(F(c), body)])


def g_sys(rng):
    a, b, c, d, p, q, R = mat(rng, "rc")
    H = sol(R)
    if R[0] == "r":
        k1, k2 = F(R[1] - a, b), F(R[2] - a, b)
        if 0 in (k1, k2) or k1.denominator > 1 or k2.denominator > 1:
            raise Retry
        Y = lambda m, n: (lin_tex([(F(m), "C_1" + (ee(R[1]) if R[1] else "")), (F(n), "C_2" + (ee(R[2]) if R[2] else ""))]), f"({F(m)})*C1*exp({R[1]}*t)+({F(n)})*C2*exp({R[2]}*t)")    # noqa: E731
        bad = [(Y(1, 1), "$y$ の任意定数は, $x$ の任意定数から決まる. 第1式に代入しよう."), (Y(k2, k1), "2つの項の係数を取りちがえていないか."), (Y(-k1, -k2), "符号を確かめよう."), (Y(F(R[1] + a, b), F(R[2] + a, b)) if (R[1] + a) * (R[2] + a) else Y(k1 + 1, k2), "$x$ の項を移項するとき, 符号が変わる."), (Y(k1, -k2), "符号を確かめよう."), (Y(R[1], R[2]) if R[1] * R[2] else Y(k1, k2 + 1 if k2 != -1 else 2), f"これは ${DX}$ である. 第1式を $y$ について解こう.")]
    else:
        m, n = F(R[1] - a, b), F(R[2], b)                                                    # y = e^{pt}{(m C1 + n C2) cos + (m C2 - n C1) sin}
        if m != 0 or n.denominator > 1:
            raise Retry
        Y = lambda u, v, w=0: (((ee(R[1]) if R[1] else "") + (lambda z: rf"\left({z}\right)" if R[1] else z)(lin_tex([(F(u), rf"C_1{'@'}"), (F(v), rf"C_2{'#'}")]))).replace("@", rf"\{'cos' if w else 'sin'} {'' if R[2] == 1 else R[2]}t").replace("#", rf"\{'sin' if w else 'cos'} {'' if R[2] == 1 else R[2]}t"), f"exp({R[1]}*t)*(({F(u)})*C1*{'cos' if w else 'sin'}({R[2]}*t)+({F(v)})*C2*{'sin' if w else 'cos'}({R[2]}*t))")    # noqa: E731
        k1, k2 = -n, n
        bad = [(Y(1, 1, 1), "$y$ の任意定数は, $x$ の任意定数から決まる. 第1式に代入しよう."), (Y(n, n), "$\\cos$ を微分すると $-\\sin$ になる."), (Y(n, -n), "符号を確かめよう."), (Y(-n, n, 1), "微分すると, $\\cos$ と $\\sin$ が入れかわる."), (Y(-2 * n, 2 * n), "係数を確かめよう.")]
    ok = Y(k1, k2)
    Z = lambda z: ("y=" + z[0], z[1])                                                       # noqa: E731
    return mk("連立微分方程式の一般解", "標準", f"連立微分方程式 ${sysx(a, b, c, d)}$ の一般解を求めたところ, $x={H[0]}$ ($C_1,\\ C_2$ は任意定数)であった. このとき, $y$ を求めよ.", Z(ok), [(Z(z), w) for z, w in bad], [f"第1式を $y$ について解くと $y={ysol(a, b)}$.", "これに $x$ を代入する."],
              [f"第1式より $y={ysol(a, b)}$.", f"$x={H[0]}$ を代入して計算すると $y={ok[0]}$."], dict(kind="sys", M=[a, b, c, d], x=H[1]), sgraph(a, b, c, d))


def eul(rng):
    """t²x'' + p t x' + q x = 0 の α = m, n"""
    m, n = sorted(rng.sample([-4, -3, -2, -1, 1, 2, 3, 4, 5], 2), reverse=True)
    return m, n, 1 - (m + n), m * n


def eq_eul(p, q):
    return f"{plus('t^2' + D2, lin_tex([(p, 't' + DX), (q, 'x')]))}=0"


def pw2(m, n, a="C", b=None):
    if a == "C":
        T = lambda c, k: f"{c}{mon(1, k)}" if k > 0 else mon(1, k).replace(r"\dfrac{1}", rf"\dfrac{{{c}}}") if k else c    # noqa: E731
        return plus(T("C_1", m), T("C_2", n)), f"C1*t**({m})+C2*t**({n})"
    return plus(mon(a, m) if a else "", mon(b, n) if b else "") or "0", f"({a})*t**({m})+({b})*t**({n})"


def g_eul(rng):
    m, n, p, q = eul(rng)
    ok, Fv = pw2(m, n), f"-({p})*y/t-({q})*x/t**2"
    bad = [(sol(("r", m, n)), "解は $t$ の累乗の形である."), (pw2(-n, -m), "2次方程式の解の符号を確かめよう."), (pw2(m, m + 1 if m + 1 != n and m + 1 else m + 2), "2次方程式を解きなおそう."), (pw2(m + 1 if m + 1 else 1, n + 1 if n + 1 else 2), "$\\alpha(\\alpha-1)$ の $-\\alpha$ を忘れていないか."), ((f"C_1{mon(1, m)}" if m > 0 else mon(1, m).replace(r"\dfrac{1}", r"\dfrac{C_1}"), f"C1*t**({m})"), "任意定数を2個ふくむ解を求める.")]
    return mk("t^α の形の解", "基本", f"$t>0$ とする. 微分方程式 ${eq_eul(p, q)}$ の一般解を求めよ. {ANY2}", X(ok), [(X(z), w) for z, w in bad], ["$x=t^\\alpha$ の形の解を予想して代入する.", f"$\\alpha$ の2次方程式 $\\alpha(\\alpha-1){'' if p < 0 else '+'}{ce(p, chr(92) + 'alpha') if p else '0'}{'' if q < 0 else '+'}{q}=0$ を解く."],
              [f"$x=t^\\alpha$ を代入すると ${chq(p - 1, q, chr(92) + 'alpha')}$.", f"$\\alpha={m},\\ {n}$ なので $x={ok[0]}$."], dict(kind="o2", F=Fv), gr(Fv, (1, 1, 1), (0.1, 4)))


def g_eivp(rng):
    m, n, p, q = eul(rng)
    a, b = nums(rng, -3, 3)
    x0, v0, Fv = a + b, a * m + b * n, f"-({p})*y/t-({q})*x/t**2"
    f = lambda u, v: pw2(m, n, u, v)                                                        # noqa: E731
    ok = f(a, b)
    bad = [(f(b, a), "$C_1$ と $C_2$ を取りちがえていないか."), (f(x0, v0), "$x$ と $\\dfrac{dx}{dt}$ の両方の式を作って, 連立方程式を解く."), ((sol(("r", m, n), a, b)), "解は $t$ の累乗の形である."), (f(a, -b), "符号を確かめよう."), (f(-a, b), "符号を確かめよう."), (f(a + 1, b - 1), "$\\dfrac{dx}{dt}$ の条件も確かめよう."), (f(a + 1, b), "計算を確かめよう.")]
    w = max(5, abs(x0) + 2)
    return mk("定数係数でない方程式の初期値問題", "標準", f"$t>0$ とする. 微分方程式 ${eq_eul(p, q)}$ の解のうち, 初期条件「$t=1$ のとき $x={x0},\\ {DX}={v0}$」を満たすものを求めよ.", X(ok), [(X(z), y) for z, y in bad if z[0] != "0"], ["$x=t^\\alpha$ を代入して, 一般解を求める.", f"一般解を微分して, $x$ と ${DX}$ に $t=1$ を代入する."],
              [f"$x=t^\\alpha$ を代入すると ${chq(p - 1, q, chr(92) + 'alpha')}$, $\\alpha={m},\\ {n}$. 一般解は $x={pw2(m, n)[0]}$.", f"$C_1+C_2={x0}$, ${lin_tex([(m, 'C_1'), (n, 'C_2')])}={v0}$ より $C_1={a},\\ C_2={b}$. よって $x={ok[0]}$."], dict(kind="i2", F=Fv, cond=[(0, 1, str(x0)), (1, 1, str(v0))]), gr(Fv, (1, x0, v0), (0.1, 4), (-w, w)))


REGISTRY_TD = [
    ProblemType("td_gen", "一般解を選ぶ", "基本", g_tgen),
    ProblemType("td_ivp", "初期条件を満たす解", "基本", g_tivp),
    ProblemType("td_bvp", "境界条件を満たす解", "標準", g_bvp),
]
REGISTRY_LW = [
    ProblemType("lw_wr", "ロンスキアン", "基本", g_wro),
    ProblemType("lw_gen", "非斉次の一般解の形", "基本", g_wgen),
    ProblemType("lw_dep", "線形従属な組", "標準", g_dep),
    ProblemType("lw_sup", "解の重ね合わせ", "標準", g_sup),
]
REGISTRY_CQ = [
    ProblemType("cq_real", "異なる2つの実数解", "基本", g_creal),
    ProblemType("cq_dbl", "2重解", "基本", g_cdbl),
    ProblemType("cq_cpx", "虚数解", "基本", g_ccpx),
    ProblemType("cq_ivp", "定数係数斉次の初期値問題", "標準", g_civp),
    ProblemType("cq_eq", "一般解から微分方程式を求める", "標準", g_ceq),
]
REGISTRY_UC = [
    ProblemType("uc_form", "予想する解の形", "基本", g_form),
    ProblemType("uc_pol", "右辺が多項式", "基本", g_npol),
    ProblemType("uc_exp", "右辺が指数関数", "基本", g_nexp),
    ProblemType("uc_tri", "右辺が三角関数", "標準", g_ntri),
    ProblemType("uc_ivp", "定数係数非斉次の初期値問題", "標準", g_nivp),
]
REGISTRY_SY = [
    ProblemType("sy_el", "y の消去", "基本", g_elim),
    ProblemType("sy_eul", "t^α の形の解", "基本", g_eul),
    ProblemType("sy_sys", "連立微分方程式の一般解", "標準", g_sys),
    ProblemType("sy_eivp", "定数係数でない方程式の初期値問題", "標準", g_eivp),
]


def tab_solution():
    render("ode2sol", REGISTRY_TD, "演習 — 2階微分方程式の解", IIIA)


def tab_linear2():
    render("ode2lin", REGISTRY_LW, "演習 — 線形微分方程式", IIIA)


def tab_const():
    render("ode2hom", REGISTRY_CQ, "演習 — 定数係数斉次線形微分方程式", IIIA)


def tab_nonhom():
    render("ode2non", REGISTRY_UC, "演習 — 定数係数非斉次線形微分方程式", IIIA)


def tab_various():
    render("ode2var", REGISTRY_SY, "演習 — いろいろな線形微分方程式", IIIA)
