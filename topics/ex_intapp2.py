"""数学IIA 4章 2節 の演習(1. 媒介変数表示による図形, 2. 極座標による図形, 3. 広義積分, 4. 変化率と積分)

REGISTRY_PC 基本:面積 / 曲線の長さ　標準:サイクロイド / 回転体の体積
REGISTRY_PL 基本:直交座標に直す / 極座標に直す / 面積　標準:三角関数で表された曲線の面積 / 曲線の長さ
REGISTRY_IM 基本:端で定義されない関数 / 無限区間　標準:存在しない広義積分 / 置換・部分積分と極限
REGISTRY_RT 基本:速度から座標 / 加速度から座標　標準:道のり / 量に比例する変化率
Choice.value は検算用の値の式(Python で読める形)。graph は worksheet.py。
"""
from fractions import Fraction

from topics.courses import IIA
from topics.ex_core import Choice, ProblemType, Problem, Retry, lin_tex, nz, poly_tex, render, tex_fr
from topics.ex_curve import co
from topics.ex_derivative import pv
from topics.ex_int1 import INT, br, cm, integ, prim
from topics.ex_int2 import num
from topics.ex_intapp1 import pin, prob
from topics.ex_invtrig import pi_tex

F = Fraction


def px(c):
    return poly_tex(list(c), "t")


def xt(c):
    """整式の計算式(変数 t)"""
    return "+".join(f"({a})*t**{k}" if k else f"({a})" for k, a in enumerate(c))


def mul(a, b):
    out = [F(0)] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i + j] += F(x) * y
    return out


def der(c):
    return [k * a for k, a in enumerate(c)][1:] or [0]


def pcur(x, y, a, b, t0=None):
    return dict(kind="pcurve", fx=x, fy=y, t=[float(a), float(b)], t0=float(a + (b - a) * 0.3 if t0 is None else t0))


PI = 3.141592653589793


# ------------------------------------------------------------
# 1. 媒介変数表示による図形
# ------------------------------------------------------------
def g_par(rng):
    if rng.random() < 0.35:
        a, b = rng.sample(range(1, 7), 2)
        v = F(a * b, 2)
        bad = [(pin(2 * v), "それは楕円全体の面積. $0\\leqq t\\leqq\\pi$ は上半分である."), (num(2 * v), r"$\displaystyle\int_0^\pi\sin^2t\,dt=\dfrac{\pi}{2}$ である."), (pin(-v), r"$\dfrac{dx}{dt}<0$ なので絶対値をとる. 面積は正の値である."), (pin(v / 2), "計算を確かめよう.")]
        X, Y = rf"{co(a)}\cos t", rf"{co(b)}\sin t"
        return prob("媒介変数で表された図形の面積", "基本", rf"曲線 $x={X}$, $y={Y}$ $(0\leqq t\leqq\pi)$ と $x$ 軸で囲まれた図形の面積を求めよ.", pin(v), bad, [rf"$\dfrac{{dx}}{{dt}}=-{co(a)}\sin t$.", rf"面積は $\displaystyle\int_0^\pi {co(a * b)}\sin^2t\,dt$."],
                    [rf"$\dfrac{{dx}}{{dt}}=-{co(a)}\sin t\leqq 0$ なので, 面積は $\displaystyle\int_0^\pi {co(a * b)}\sin^2t\,dt={pi_tex(v)}$."], dict(kind="parea", x=f"{a}*cos(t)", y=f"{b}*sin(t)", a="0", b="PI"), pcur(f"{a}*cos(t)", f"{b}*sin(t)", 0, PI))
    k, n, c = rng.randint(1, 3), rng.choice([1, 2, 3, 2]), rng.randint(1, 3)
    if n == 1:
        X, Y, a, b = [nz(rng, -3, 3), k + 1], [c * c, 0, -1], -c, c
    elif n == 2:
        X, Y, a, b = [0, 0, k], [0, c, -1], 0, c
    else:
        X, Y, a, b = [0, 0, 0, k], [c * c, 0, -1], -c, c
        if c == 3:
            raise Retry
    D = mul(Y, der(X))
    v = integ(D, a, b)
    bad = [(num(integ(Y, a, b)), r"$dx=\dfrac{dx}{dt}\,dt$ である. $\dfrac{dx}{dt}$ をかけるのを忘れていないか."), (num(abs(integ(mul(Y, X), a, b))), r"$x$ をかけるのではなく, $\dfrac{dx}{dt}$ をかける."), (num(v / 2), "計算を確かめよう."), (num(2 * v), "計算を確かめよう."), (num(v + 1), "計算を確かめよう.")]
    return prob("媒介変数で表された図形の面積", "基本", rf"曲線 $x={px(X)}$, $y={px(Y)}$ $({a}\leqq t\leqq {b})$ と $x$ 軸で囲まれた図形の面積を求めよ.", num(v), bad, [rf"$\dfrac{{dx}}{{dt}}={px(der(X))}$.", r"$\displaystyle S=\int_\alpha^\beta\left|y\dfrac{dx}{dt}\right|dt$."],
                [rf"$\dfrac{{dx}}{{dt}}={px(der(X))}\geqq 0$, $y\geqq 0$ なので, 面積は $\displaystyle\int_{{{a}}}^{{{b}}}({px(D)})\,dt$.", rf"$\left[{px(prim(D))}\right]_{{{a}}}^{{{b}}}={tex_fr(v)}$."], dict(kind="parea", x=xt(X), y=xt(Y), a=str(a), b=str(b)), pcur(xt(X), xt(Y), a, b))


def g_pln(rng):
    kind, k = rng.choice(["cub", "cub", "pow", "inv", "exp", "circ"]), rng.randint(1, 4)
    if kind == "cub":                                        # x = 3kt², y = k(3t − t³) → 速さ 3k(1 + t²)
        b = rng.randint(1, 2)
        X, Y = [0, 0, 3 * k], [0, 3 * k, 0, -k]
        if rng.random() < 0.5:
            X, Y = Y, X
        v = F(3 * k * b + k * b ** 3)
        x, y, xe, ye, B, Be, bf = px(X), px(Y), xt(X), xt(Y), str(b), str(b), b
        sp = rf"{3 * k}(1+t^2)"
        sq = rf"{9 * k * k}(1+t^2)^2"
        ok = num(v)
        bad = [(num(F(3 * k * b)), "$t^2$ の項の積分を忘れていないか."), (num(F(3 * k * b + 3 * k * b ** 3)), r"$t^2$ の不定積分は $\dfrac13t^3$."), (num(F(pv(X, b) + pv(Y, b))), "$x$ と $y$ の変化をたすのではない. 速さを積分する."), (num(v + k), "計算を確かめよう."), (num(2 * v), "計算を確かめよう.")]
    elif kind == "pow":                                      # x = k t³, y = (3k/2) t² → 速さ 3kt√(t²+1)
        k = rng.choice([2, 4, 1, 3])
        b = F(3, 4) if rng.random() < 0.5 else F(4, 3)
        r = F(5, 4) if b == F(3, 4) else F(5, 3)             # √(b²+1)
        x, y = lin_tex([(k, "t^3")]), lin_tex([(F(3 * k, 2), "t^2")])
        xe, ye, B, Be, bf = f"{k}*t**3", f"{F(3 * k, 2)}*t**2", tex_fr(b), str(b), float(b)
        v = k * (r ** 3 - 1)
        sp, sq = rf"{3 * k}t\sqrt{{t^2+1}}", rf"{9 * k * k}t^2(t^2+1)"
        ok = num(v)
        bad = [(num(k * r ** 3), "下端 $t=0$ の値は $0$ ではない."), (num(3 * v), r"$t\sqrt{t^2+1}$ の不定積分は $\dfrac13\sqrt{(t^2+1)^3}$."), (num(v / 2), "計算を確かめよう."), (num(2 * v), r"$t\sqrt{t^2+1}$ の不定積分は $\dfrac13\sqrt{(t^2+1)^3}$.")]
    elif kind == "inv":                                      # 速さ kt
        n = rng.choice([F(1), F(1, 2), F(2), F(1, 3)])
        c = co(k)
        x, y = (rf"{c}(\cos t+t\sin t)", rf"{c}(\sin t-t\cos t)")
        xe, ye, B, Be, bf = f"{k}*(cos(t)+t*sin(t))", f"{k}*(sin(t)-t*cos(t))", pi_tex(n), f"PI*({n})", float(n) * PI
        v = F(k) * n * n / 2
        P2 = lambda z: (pi_tex(z).replace(r"\pi", r"\pi^2"), f"PI**2*({F(z)})")                                     # noqa: E731
        sp, sq = f"{c}t", rf"{co(k * k)}t^2"
        ok = P2(v)
        bad = [(P2(2 * v), r"$t$ の不定積分は $\dfrac12t^2$."), (pin(k * n), "速さは一定ではない. 速さを $t$ の式で表して積分する."), (P2(v / 2), "計算を確かめよう."), (P2(3 * v), "計算を確かめよう.")]
    elif kind == "exp":                                      # x = e^{kt}cos t …… 速さ √(k²+1) e^{kt}
        k = rng.choice([1, 2, 3, -1])
        c = k * k + 1
        E_, b = (f"e^{{{co(k)}t}}", 1)
        x, y = rf"{E_}\cos t", rf"{E_}\sin t"
        xe, ye, B, Be, bf = f"exp({k}*t)*cos(t)", f"exp({k}*t)*sin(t)", "1", "1", 1
        I_, vl = ({1: "e-1", 2: "e^2-1", 3: "e^3-1", -1: r"1-\dfrac1e"}[k], f"(E**{k}-1)/{k}" if k > 0 else "(1-E**(-1))")
        q = abs(k)
        C_ = rf"\sqrt{{{c}}}"
        T = lambda u, ue: (u + br(I_), f"{ue}*{vl}*{q}")     # noqa: E731
        main = C_ if q == 1 else rf"\dfrac{{{C_}}}{{{q}}}"
        ok = T(main, f"sqrt({c})/{q}")
        sp, sq = rf"{C_}{E_}", rf"{c}e^{{{2 * k}t}}"
        bad = [(T("" if q == 1 else rf"\dfrac1{q}", f"1/{q}"), rf"$\left(\dfrac{{dx}}{{dt}}\right)^2+\left(\dfrac{{dy}}{{dt}}\right)^2={sq}$ である."), (T(str(c) if q == 1 else rf"\dfrac{{{c}}}{{{q}}}", f"{c}/{q}"), "根号を忘れていないか."), (T(rf"{q if q > 1 else 2}{C_}", f"{q if q > 1 else 2}*sqrt({c})"), "係数を確かめよう.")]
    else:
        n, m = rng.choice([F(1, 2), F(1), F(1, 3), F(2, 3)]), rng.randint(2, 3)
        x, y = rf"{co(k)}\cos {m}t", rf"{co(k)}\sin {m}t"
        xe, ye, B, Be, bf = f"{k}*cos({m}*t)", f"{k}*sin({m}*t)", pi_tex(n), f"PI*({n})", float(n) * PI
        v = k * m * n
        sp, sq, ok = str(k * m), str((k * m) ** 2), pin(v)
        bad = [(pin(k * n), rf"$\cos {m}t$ を微分すると, 係数 ${m}$ が出る."), (pin(2 * k), f"${m}t$ の範囲を確かめよう. 円の1周とは限らない."), (pin(k * k * m * n) if k > 1 else pin(v / 2), "計算を確かめよう."), (pin(2 * v), "計算を確かめよう."), (pin(3 * v), "計算を確かめよう.")]
    return prob("媒介変数で表された曲線の長さ", "基本", rf"曲線 $x={x}$, $y={y}$ $\left(0\leqq t\leqq {B}\right)$ の長さを求めよ.", ok, bad, [r"$\displaystyle l=\int_\alpha^\beta\sqrt{\left(\dfrac{dx}{dt}\right)^2+\left(\dfrac{dy}{dt}\right)^2}\,dt$.", rf"根号の中は ${sq}$."],
                [rf"$\left(\dfrac{{dx}}{{dt}}\right)^2+\left(\dfrac{{dy}}{{dt}}\right)^2={sq}$.", rf"$0\leqq t\leqq {B}$ で根号をはずすと ${sp}$. 積分して ${ok[0]}$."], dict(kind="plen", x=xe, y=ye, a="0", b=Be), pcur(xe, ye, 0, bf))


def g_pcy(rng):
    a, kind = rng.randint(2, 6), rng.choice(["S", "l", "V"])
    x, y = rf"{a}(t-\sin t)", rf"{a}(1-\cos t)"
    P2 = lambda z: (pi_tex(z).replace(r"\pi", r"\pi^2"), f"PI**2*({F(z)})")                                         # noqa: E731
    w = r"$1-\cos t=2\sin^2\dfrac t2$"
    if kind == "S":
        q, ok = "と $x$ 軸で囲まれた図形の面積を求めよ", pin(3 * a * a)
        bad = [(pin(3 * a), rf"$y$ と $\dfrac{{dx}}{{dt}}$ の両方に ${a}$ がある."), (pin(2 * a * a), r"$(1-\cos t)^2$ を展開したときの $\cos^2t$ の項を忘れていないか."), (pin(F(3 * a * a, 2)), "$t$ の範囲は $0$ から $2\\pi$ まで."), (pin(6 * a * a), "計算を確かめよう.")]
        f, v, st = rf"{a * a}(1-\cos t)^2", r"(1-2\cos t+\cos^2t)", "parea"
        sol = [rf"$y\dfrac{{dx}}{{dt}}={f}$.", rf"$\displaystyle{a * a}\int_0^{{2\pi}}{v}\,dt={a * a}(2\pi-0+\pi)={3 * a * a}\pi$."]
    elif kind == "l":
        q, ok = "の長さを求めよ", num(8 * a)
        bad = [(num(4 * a), r"$\left[-2\cos\dfrac t2\right]_0^{2\pi}=4$ である."), (pin(2 * a), "$1$ 回転で進む距離ではない."), (num(0), r"$\cos\pi=-1$ である. 符号を確かめよう."), (pin(8 * a), "計算を確かめよう.")]
        sol = [rf"$\left(\dfrac{{dx}}{{dt}}\right)^2+\left(\dfrac{{dy}}{{dt}}\right)^2={a * a}(2-2\cos t)={4 * a * a}\sin^2\dfrac t2$.", rf"$\displaystyle\int_0^{{2\pi}}{2 * a}\sin\dfrac t2\,dt={2 * a}\left[-2\cos\dfrac t2\right]_0^{{2\pi}}={8 * a}$."]
        f, st = rf"{2 * a}\sin\dfrac t2", "plen"
    else:
        a = rng.randint(1, 4)
        x, y = (rf"{a}(t-\sin t)", rf"{a}(1-\cos t)") if a > 1 else (r"t-\sin t", r"1-\cos t")
        q, ok = "と $x$ 軸で囲まれた図形を, $x$ 軸のまわりに回転してできる立体の体積を求めよ", P2(5 * a ** 3)
        bad = [(pin(5 * a ** 3), r"$\pi$ を忘れていないか."), (P2(3 * a * a) if a != 1 else P2(3), "$y$ を2乗するのを忘れていないか."), (P2(F(5 * a ** 3, 2)), "$t$ の範囲は $0$ から $2\\pi$ まで."), (P2(10 * a ** 3), "計算を確かめよう.")]
        sol = [rf"$\displaystyle V=\pi\int_0^{{2\pi}}y^2\dfrac{{dx}}{{dt}}\,dt={co(a ** 3)}\pi\int_0^{{2\pi}}(1-\cos t)^3\,dt$.", rf"展開して, $\displaystyle\int_0^{{2\pi}}\cos^2t\,dt=\pi$, $\cos t$, $\cos^3t$ の積分は $0$ なので ${co(a ** 3)}\pi(2\pi+3\pi)={ok[0]}$."]
        f, st = rf"{co(a ** 3)}(1-\cos t)^3", "pvol"
    return prob("サイクロイド", "標準", rf"サイクロイド $x={x}$, $y={y}$ $(0\leqq t\leqq 2\pi)$ {q}.", ok, bad, [f"積分する式は ${f}$ になる." + ("" if kind != "V" else r" これに $\pi$ をかける."), w + " を使ってもよい." if kind != "l" else w + " を使うと根号がはずれる."], sol,
                dict(kind=st, x=f"{a}*(t-sin(t))", y=f"{a}*(1-cos(t))", a="0", b="2*PI"), pcur(f"{a}*(t-sin(t))", f"{a}*(1-cos(t))", 0, 2 * PI))


def g_pvo(rng):
    if rng.random() < 0.4:
        a, b = rng.sample(range(1, 6), 2)
        v = F(4 * a * b * b, 3)
        bad = [(pin(F(4 * a * a * b, 3)), "$x$ 軸のまわりに回転するので, 2乗するのは $y$ である."), (pin(v / 2), r"$\displaystyle\int_0^\pi\sin^3t\,dt=2\cdot\dfrac23$ である."), (num(v), r"$\pi$ を忘れていないか."), (pin(F(a * b, 2)), "それは面積. $y$ を2乗するのを忘れていないか.")]
        X, Y, xe, ye = rf"{co(a)}\cos t", rf"{co(b)}\sin t", f"{a}*cos(t)", f"{b}*sin(t)"
        return prob("媒介変数で表された曲線の回転体", "標準", rf"曲線 $x={X}$, $y={Y}$ $(0\leqq t\leqq\pi)$ と $x$ 軸で囲まれた図形を, $x$ 軸のまわりに回転してできる立体の体積を求めよ.", pin(v), bad, [r"$\displaystyle V=\pi\int_\alpha^\beta y^2\left|\dfrac{dx}{dt}\right|dt$.", r"$\displaystyle\int_0^\pi\sin^3t\,dt=2\int_0^{\frac{\pi}{2}}\sin^3t\,dt=\dfrac43$."],
                    [rf"$\displaystyle V=\pi\int_0^\pi {co(a * b * b)}\sin^3t\,dt={co(a * b * b)}\pi\cdot\dfrac43={pi_tex(v)}$."], dict(kind="pvol", x=xe, y=ye, a="0", b="PI"), pcur(xe, ye, 0, PI))
    c, n = rng.randint(1, 2), rng.choice([2, 2, 3, 4])
    X = [0] * n + [1]
    Y, a, b = rng.choice([([c, -1], 0, c), ([0, c, -1], 0, c), ([c * c, 0, -1], 0, c)])
    D = mul(mul(Y, Y), der(X))
    v = integ(D, a, b)
    D1 = mul(Y, der(X))
    bad = [(pin(integ(mul(Y, Y), a, b)), r"$\dfrac{dx}{dt}$ をかけるのを忘れていないか."), (pin(integ(D1, a, b)), "$y$ を2乗するのを忘れていないか."), (num(v), r"$\pi$ を忘れていないか."), (pin(2 * v), "計算を確かめよう."), (pin(v + 1), "計算を確かめよう.")]
    wall = "$x$ 軸で" if Y[0] == 0 else "$x$ 軸, $y$ 軸で"
    return prob("媒介変数で表された曲線の回転体", "標準", rf"曲線 $x={px(X)}$, $y={px(Y)}$ $(0\leqq t\leqq {b})$ と {wall}囲まれた図形を, $x$ 軸のまわりに回転してできる立体の体積を求めよ.", pin(v), bad, [r"$\displaystyle V=\pi\int_\alpha^\beta y^2\left|\dfrac{dx}{dt}\right|dt$.", rf"$\dfrac{{dx}}{{dt}}={px(der(X))}$."],
                [rf"$y^2\dfrac{{dx}}{{dt}}={px(D)}$.", rf"$\pi\left[{px(prim(D))}\right]_0^{{{b}}}={pi_tex(v)}$."], dict(kind="pvol", x=xt(X), y=xt(Y), a="0", b=str(b)), pcur(xt(X), xt(Y), a, b))


# ------------------------------------------------------------
# 2. 極座標による図形
# ------------------------------------------------------------
ANG = {F(1, 6): (3, 1), F(1, 4): (2, 2), F(1, 3): (1, 3)}    # θ/π → (4cos²θ, 4sin²θ)


def sq_tex(k, m):
    """(k/2)√m の (TeX, 式)。m は 0, 1, 2, 3, 4"""
    s = "-" if k < 0 else ""
    k = abs(k)
    if m in (0, 1, 4):
        v = F(k, 2) * {0: 0, 1: 1, 4: 2}[m]
        return (s if v else "") + tex_fr(v), ("-" if s else "") + f"({v})"
    r = rf"\sqrt{m}"
    t = (co(k // 2) + r) if k % 2 == 0 else rf"\dfrac{{{co(k)}{r}}}{{2}}"
    return s + t, f"{s}{k}*sqrt({m})/2"


def quad_angle(rng):
    """(θ/π, cos の符号, 4cos², sin の符号, 4sin²)"""
    b = rng.choice(list(ANG))
    q = rng.randint(0, 3)
    c, s = ANG[b]
    th = {0: b, 1: 1 - b, 2: 1 + b, 3: 2 - b}[q]
    return th, (1 if q in (0, 3) else -1), c, (1 if q < 2 else -1), s


def pair(x, y):
    return rf"\left({x},\ {y}\right)"


def g_rect(rng):
    r = rng.choice([2, 4, 6, 2, 8, 3, 1])
    th, sc, c, ss, s = quad_angle(rng)

    def P(a, p, b, q):
        u, v = sq_tex(a * r, p), sq_tex(b * r, q)
        return pair(u[0], v[0]), f"({u[1]})+1000*({v[1]})"
    ok = P(sc, c, ss, s)
    bad = [(P(-sc, c, ss, s), "$x$ 座標の符号を, 点のある象限から確かめよう."), (P(sc, c, -ss, s), "$y$ 座標の符号を, 点のある象限から確かめよう."), (P(ss, s, sc, c), r"$x=r\cos\theta$, $y=r\sin\theta$ である. 逆にしていないか."), (P(-sc, c, -ss, s), "座標の符号を, 点のある象限から確かめよう.")]
    if c != s:
        bad = [bad[2], bad[0], bad[1]]
    return prob("極座標から直交座標へ", "基本", rf"極座標が ${pair(r, pi_tex(th))}$ である点の直交座標を求めよ.", ok, bad, [r"$x=r\cos\theta$, $y=r\sin\theta$."], [rf"$x={'' if r == 1 else r}\cos {pi_tex(th)}={sq_tex(sc * r, c)[0]}$, $y={'' if r == 1 else r}\sin {pi_tex(th)}={sq_tex(ss * r, s)[0]}$."],
                dict(kind="val", v=f"{r}*cos(PI*({th}))+1000*{r}*sin(PI*({th}))"), dict(kind="ppoint", r=r, th=float(th) * PI))


def g_pol(rng):
    th, sc, c, ss, s = quad_angle(rng)
    if c == 2:                                               # (±k, ±k)
        k = rng.randint(1, 5)
        x, y, r = (str(sc * k), str(sc * k)), (str(ss * k), str(ss * k)), (co(k) + r"\sqrt2", f"{k}*sqrt(2)")
    else:
        k = rng.randint(1, 4)
        big, small = (co(k) + r"\sqrt3", f"{k}*sqrt(3)"), (str(k), str(k))
        g = lambda z, sg: ("-" + z[0], "-" + z[1]) if sg < 0 else z                                                 # noqa: E731
        x, y = (g(big, sc), g(small, ss)) if c == 3 else (g(small, sc), g(big, ss))
        r = (str(2 * k), str(2 * k))
    P = lambda r_, t: (pair(r_[0], pi_tex(t)), f"({r_[1]})+1000*({F(t)})")                                          # noqa: E731
    ok = P(r, th)
    w = F(1, 2) - (th % F(1, 2)) + (th - th % F(1, 2))       # 象限の中で余角をとる
    wr = (str(k), str(k)) if c == 2 else (co(k) + r"\sqrt2", f"{k}*sqrt(2)")
    bad = [(P(r, (th + 1) % 2), r"$\tan\theta$ の値は同じだが, 反対側の点になる. $\cos\theta$, $\sin\theta$ の符号を確かめよう."), (P(r, 2 - th), r"$\sin\theta$ の符号を確かめよう."), (P(r, w) if w != th else P(wr, th), r"$\cos\theta$, $\sin\theta$ の値を確かめよう." if w != th else r"$r=\sqrt{x^2+y^2}$ を確かめよう."), (P(wr, th), r"$r=\sqrt{x^2+y^2}$ を確かめよう.")]
    return prob("直交座標から極座標へ", "基本", rf"直交座標が ${pair(x[0], y[0])}$ である点の極座標を求めよ. 偏角 $\theta$ は $0\leqq\theta<2\pi$ とする.", ok, bad, [r"$r=\sqrt{x^2+y^2}$.", r"$\cos\theta=\dfrac xr$, $\sin\theta=\dfrac yr$. どの象限の点かを確かめる."],
                [rf"$r={r[0]}$.", rf"点は第{1 + int(th / F(1, 2))}象限にあり, $\cos\theta={'-' if sc < 0 else ''}{ {3: r'\dfrac{\sqrt3}{2}', 2: r'\dfrac{1}{\sqrt2}', 1: r'\dfrac12'}[c]}$ なので $\theta={pi_tex(th)}$."], dict(kind="val", v=f"sqrt(({x[1]})**2+({y[1]})**2)+1000*({th})", x=x[1], y=y[1], th=str(th)), dict(kind="ppoint", r=eval(r[1], {"sqrt": lambda z: z ** 0.5}), th=float(th) * PI))


def polar(f, a, b):
    return dict(kind="polar", e=f, a=float(a), b=float(b))


def g_plar(rng):
    kind = rng.choice(["lin", "pow", "exp", "inv", "root"])
    k = rng.randint(1, 4)
    th = r"\theta"
    if kind == "lin":
        a, b = rng.choice([(0, 1), (0, 2), (F(1, 2), 1), (1, 2), (0, F(1, 2)), (0, F(3, 2))])
        v = F(k * k, 6) * (F(b) ** 3 - F(a) ** 3)            # × π³
        T = lambda z: (pi_tex(z).replace(r"\pi", r"\pi^3"), f"PI**3*({F(z)})")                                      # noqa: E731
        f, fe, A, B, Ae, Be = co(k) + th, f"{k}*t", pi_tex(a), pi_tex(b), f"PI*({a})", f"PI*({b})"
        fa, fb = float(a) * PI, float(b) * PI
        ok, sol = T(v), rf"{tex_fr(F(k * k, 6))}\Bigl[\theta^3\Bigr]"
        bad = [(T(2 * v), r"おうぎ形の面積 $\dfrac12r^2\Delta\theta$ の $\dfrac12$ を忘れていないか."), (T(3 * v), r"$\theta^2$ の不定積分は $\dfrac13\theta^3$."), ((pi_tex(F(k, 4) * (F(b) ** 2 - F(a) ** 2)).replace(r"\pi", r"\pi^2"), f"PI**2*({F(k, 4) * (F(b) ** 2 - F(a) ** 2)})"), "$r$ を2乗するのを忘れていないか."), (T(v / 2), "計算を確かめよう.")]
    elif kind == "exp":
        m = rng.choice([1, 2, -1, -2])
        n = rng.choice([1, 2, 1])
        M = 2 * abs(m) * n
        E_ = co(M) + r"\pi"
        f, fe, A, B, Ae, Be, fa, fb = f"e^{{{co(m)}{th}}}", f"exp({m}*t)", "0", pi_tex(n), "0", f"{n}*PI", 0, n * PI
        if m < 0:
            I_, vl = f"1-e^{{-{E_}}}", f"(1-exp(-{M}*PI))"
        else:
            I_, vl = f"e^{{{E_}}}-1", f"(exp({M}*PI)-1)"
        T = lambda q: (cm(q, br(I_)), f"({F(q)})*{vl}")      # noqa: E731
        q = F(1, 4 * abs(m))
        ok, sol = T(q), rf"{tex_fr(F(1, 4 * m))}\Bigl[e^{{{2 * m}\theta}}\Bigr]"
        bad = [(T(2 * q), r"おうぎ形の面積 $\dfrac12r^2\Delta\theta$ の $\dfrac12$ を忘れていないか."), (T(F(1, 2)), rf"$e^{{{2 * m}\theta}}$ の不定積分では ${2 * m}$ で割る."), (T(q / 2), "計算を確かめよう.")]
        if abs(m) == 1:
            bad[1] = (T(1), rf"$e^{{{2 * m}\theta}}$ の不定積分では ${2 * m}$ で割る. $\dfrac12$ も忘れずに.")
    else:
        if kind == "pow":
            a, b, c2 = 0, rng.randint(1, 3), [0, 0, 0, 0, k * k]
            f, fe = co(k) + th + "^2", f"{k}*t**2"
            s2 = co(k * k) + th + "^4"
        elif kind == "root":
            a, b = sorted(rng.sample(range(0, 7), 2))
            c2, f, fe = [0, k * k], co(k) + r"\sqrt\theta", f"{k}*sqrt(t)"
            s2 = co(k * k) + th
        else:
            a, b = sorted(rng.sample(range(1, 7), 2))
            c2, f, fe = None, rf"\dfrac{{{k}}}{{\theta}}", f"{k}/t"
            s2 = rf"\dfrac{{{k * k}}}{{\theta^2}}"
        w = integ(c2, a, b) if c2 else k * k * (F(1, a) - F(1, b))
        A, B, Ae, Be, fa, fb = str(a), str(b), str(a), str(b), a, b
        v = w / 2
        ok = num(v)
        r1 = {"pow": F(k * (b ** 3 - a ** 3), 6)}.get(kind)
        bad = [(num(w), r"おうぎ形の面積 $\dfrac12r^2\Delta\theta$ の $\dfrac12$ を忘れていないか."), (pin(v), r"$\pi$ はつかない. 公式は $\displaystyle\dfrac12\int r^2\,d\theta$."), (num(v / 2), "計算を確かめよう."), (num(v + 1), "計算を確かめよう.")]
        if r1:
            bad.insert(0, (num(r1), "$r$ を2乗するのを忘れていないか."))
        sol = None
        st2 = rf"$\displaystyle\dfrac12\int_{{{a}}}^{{{b}}}{s2}\,d\theta={tex_fr(v)}$."
    if sol:
        lo, up = (z.replace("dfrac", "frac") for z in (A, B))
        st2 = rf"${sol}_{{{lo}}}^{{{up}}}={ok[0]}$."
    return prob("極座標による図形の面積", "基本", rf"曲線 $r={f}$ $\left({A}\leqq\theta\leqq {B}\right)$ と2つの半直線 $\theta={A}$, $\theta={B}$ で囲まれた図形の面積を求めよ.", ok, bad, [r"$\displaystyle S=\dfrac12\int_\alpha^\beta r^2\,d\theta$."], [rf"$\displaystyle S=\dfrac12\int_\alpha^\beta r^2\,d\theta$ に $r={f}$ を代入する.", st2],
                dict(kind="polar", f=fe, a=Ae, b=Be), polar(fe, fa, fb))


def g_pltr(rng):
    kind = rng.choice(["lim", "lim", "leaf", "rose", "circ"])
    if kind == "lim":
        a = rng.randint(1, 5)
        b = rng.randint(1, a)
        h, sg = rng.choice(["cos", "sin"]), rng.choice([1, -1])
        f = f"{a}{'+' if sg > 0 else '-'}{co(b)}" + rf"\{h}\theta"
        fe, A, B, Be, fb = f"{a}+({sg * b})*{h}(t)", "0", r"2\pi", "2*PI", 2 * PI
        v = F(2 * a * a + b * b, 2)
        bad = [(pin(a * a), rf"$\{h}^2\theta$ の項の積分は $0$ ではない."), (pin(2 * v), r"公式の $\dfrac12$ を忘れていないか."), (pin(a * a + b * b), rf"$\displaystyle\int_0^{{2\pi}}\{h}^2\theta\,d\theta=\pi$ である."), (pin(v / 2), "計算を確かめよう.")]
        h1 = rf"$r^2={a * a}{'+' if sg > 0 else '-'}{2 * a * b}\{h}\theta+{co(b * b)}\{h}^2\theta$."
        s = rf"$\displaystyle\dfrac12\left({2 * a * a}\pi+0+{co(b * b)}\pi\right)={pi_tex(v)}$."
        what = "で囲まれた図形"
    elif kind == "circ":
        a = rng.randint(1, 5)
        f, fe, A, B, Be, fb = rf"{2 * a}\sin\theta", f"{2 * a}*sin(t)", "0", r"\pi", "PI", PI
        v = F(a * a)
        bad = [(pin(2 * v), r"公式の $\dfrac12$ を忘れていないか."), (pin(4 * v), r"$\displaystyle\int_0^\pi\sin^2\theta\,d\theta=\dfrac{\pi}{2}$ である."), (num(2 * a), "$r$ を2乗するのを忘れていないか."), (pin(v / 2), "計算を確かめよう.")]
        h1 = rf"$r^2={4 * a * a}\sin^2\theta$."
        s = rf"$\displaystyle\dfrac12\cdot {4 * a * a}\cdot\dfrac{{\pi}}{{2}}={pi_tex(v)}$. この曲線は半径 ${a}$ の円である."
        what = "で囲まれた図形"
    else:
        a, n = rng.randint(1, 4), rng.choice([2, 3, 4, 5])
        if kind == "leaf":
            f, fe, A, B, Be, fb = rf"{co(a)}\sin {n}\theta", f"{a}*sin({n}*t)", "0", rf"\dfrac{{\pi}}{{{n}}}", f"PI/{n}", PI / n
            v = F(a * a, 4 * n)
            s = rf"$\displaystyle\dfrac12\int_0^{{\frac{{\pi}}{{{n}}}}}{co(a * a)}\sin^2{n}\theta\,d\theta={pi_tex(v)}$."
        else:
            f, fe, A, B, Be, fb = rf"{co(a)}|\sin {n}\theta|", f"{a}*Abs(sin({n}*t))", "0", r"2\pi", "2*PI", 2 * PI
            v = F(a * a, 2)
            s = rf"$\displaystyle\dfrac12\int_0^{{2\pi}}{co(a * a)}\sin^2{n}\theta\,d\theta=\dfrac12\cdot {co(a * a)}\pi={pi_tex(v)}$. 同じ大きさの葉が ${2 * n}$ 枚ある."
        bad = [(pin(2 * v), r"公式の $\dfrac12$ を忘れていないか." if kind == "leaf" else r"$\sin^2x=\dfrac{1-\cos 2x}{2}$ の $\dfrac12$ と, 公式の $\dfrac12$ がある."), (pin(4 * v), r"$\sin^2x=\dfrac{1-\cos 2x}{2}$ の $\dfrac12$ と, 公式の $\dfrac12$ がある."), (pin(v / n) if kind == "rose" else pin(v * n), r"$\theta$ の範囲を確かめよう."), (pin(v / 2), "計算を確かめよう.")]
        h1 = rf"$\sin^2{n}\theta=\dfrac{{1-\cos {2 * n}\theta}}{{2}}$."
        what = "で囲まれた図形"
    return prob("三角関数で表された曲線の面積", "標準", rf"極座標で表された曲線 $r={f}$ $\left({A}\leqq\theta\leqq {B}\right)$ {what}の面積を求めよ.", pin(v), bad, [r"$\displaystyle S=\dfrac12\int_\alpha^\beta r^2\,d\theta$.", h1], [h1, s], dict(kind="polar", f=fe, a="0", b=Be), polar(fe, 0, fb))


def g_plln(rng):
    kind, k = rng.choice(["exp", "sq", "car", "circ", "exp"]), rng.randint(1, 4)
    if kind == "exp":
        m, n = rng.choice([1, 2, 3, -1, -2]), rng.choice([1, 2])
        c, q = m * m + 1, abs(m)
        E_ = co(q * n) + r"\pi"
        I_, vl = (f"e^{{{E_}}}-1", f"(exp({q * n}*PI)-1)") if m > 0 else (f"1-e^{{-{E_}}}", f"(1-exp(-{q * n}*PI))")
        f, fe, B, Be, fb = rf"e^{{{co(m)}\theta}}", f"exp({m}*t)", pi_tex(n), f"{n}*PI", n * PI
        C_ = rf"\sqrt{{{c}}}"
        T = lambda u, ue: (u + br(I_), f"{ue}*{vl}")         # noqa: E731
        ok = T(C_ if q == 1 else rf"\dfrac{{{C_}}}{{{q}}}", f"sqrt({c})/{q}")
        bad = [(T("" if q == 1 else rf"\dfrac1{q}", f"1/{q}"), "$r'$ を忘れていないか. 長さは $r$ の積分ではない."), (T(rf"{max(q, 2)}{C_}", f"{max(q, 2)}*sqrt({c})"), "係数を確かめよう."), (T(str(c) if q == 1 else rf"\dfrac{{{c}}}{{{q}}}", f"{c}/{q}"), "根号を忘れていないか."), (T(r"\dfrac12", "0.5"), "それは面積の公式ではないか.")]
        sq = rf"{c}e^{{{2 * m}\theta}}"
    elif kind == "sq":                                       # r = kθ², b = √5 or √12 …: √(b²+4) が整数
        b2, r = rng.choice([(5, 3), (12, 4), (21, 5)])
        f, fe, B, Be, fb = co(k) + r"\theta^2", f"{k}*t**2", {5: r"\sqrt5", 12: r"2\sqrt3", 21: r"\sqrt{21}"}[b2], f"sqrt({b2})", b2 ** 0.5
        v = F(k * (r ** 3 - 8), 3)
        ok = num(v)
        bad = [(num(F(k * r ** 3, 3)), "下端の値は $0$ ではない."), (num(3 * v), r"$\theta\sqrt{\theta^2+4}$ の不定積分は $\dfrac13\sqrt{(\theta^2+4)^3}$."), (num(2 * v), "計算を確かめよう."), (num(v / 2), "計算を確かめよう."), (num(v + 1), "計算を確かめよう.")]
        sq = rf"{co(k * k)}\theta^2(\theta^2+4)"
    elif kind == "car":
        h, sg = rng.choice([("cos", "+"), ("cos", "-"), ("sin", "+")])
        f, fe, B, Be, fb = (rf"{k}(1{sg}\{h}\theta)" if k > 1 else rf"1{sg}\{h}\theta"), f"{k}*(1{sg}{h}(t))", r"2\pi", "2*PI", 2 * PI
        ok = num(8 * k)
        bad = [(num(4 * k), "それは全体の半分. $x$ 軸(または $y$ 軸)について対称である."), (pin(2 * k), "$r'$ を忘れていないか. 長さは $r$ の積分ではない."), (num(0), "根号をはずすときに, 絶対値が必要である."), (pin(F(3 * k * k, 2)), "それは面積である."), (num(16 * k), "計算を確かめよう.")]
        sq = rf"{2 * k * k}(1{sg}\{h}\theta)"
    else:
        n = rng.choice([F(1, 2), F(1, 3), F(1, 4), F(1)])
        f, fe, B, Be, fb = rf"{2 * k}\sin\theta", f"{2 * k}*sin(t)", pi_tex(n), f"PI*({n})", float(n) * PI
        v = 2 * k * n
        ok = pin(v)
        bad = [(pin(v / 2), rf"$r^2+(r')^2={4 * k * k}$. 根号をはずすと ${2 * k}$."), (pin(2 * v), "計算を確かめよう."), (pin(4 * k * k * n) if k > 1 else pin(3 * v), "根号を忘れていないか." if k > 1 else "計算を確かめよう."), (pin(3 * v), "計算を確かめよう.")]
        sq = f"{4 * k * k}"
    fin = {"exp": "根号をはずして積分すると", "sq": r"$\theta\geqq 0$ なので, 根号をはずして置換積分すると", "car": r"半角の公式で根号をはずし, 対称性を使うと", "circ": "根号の中は定数なので"}[kind]
    return prob("極座標による曲線の長さ", "標準", rf"極座標で表された曲線 $r={f}$ $\left(0\leqq\theta\leqq {B}\right)$ の長さを求めよ.", ok, bad, [r"$\displaystyle l=\int_\alpha^\beta\sqrt{r^2+(r')^2}\,d\theta$.", rf"$r^2+(r')^2={sq}$."], [rf"$r^2+(r')^2={sq}$.", f"{fin}, 長さは ${ok[0]}$."],
                dict(kind="pollen", f=fe, a="0", b=Be), polar(fe, 0, fb))


# ------------------------------------------------------------
# 3. 広義積分
# ------------------------------------------------------------
def impr(f, Fe, side, a, b, view):
    """side: "inf"(∞ へ), "a"(下端で定義されない), "b"(上端で定義されない)。Fe は不定積分"""
    return dict(kind="impr", e=f, F=Fe, side=side, a=float(a), b=float(b), view=[float(z) for z in view])


def g_iend(rng):
    k = rng.randint(1, 4)
    kind = rng.choice(["p", "p", "up", "asin"])
    if kind == "asin":
        a = rng.randint(1, 5)
        f, fe = rf"\dfrac{{{k}}}{{\sqrt{{{a * a}-x^2}}}}", f"{k}/sqrt({a * a}-x**2)"
        two = rng.random() < 0.4
        A, v = (-a, F(k)) if two else (0, F(k, 2))
        bad = [(pin(v / a) if a > 1 else pin(2 * v), rf"$\dfrac{{1}}{{{a}}}$ が作のは $\tan^{{-1}}$ の公式." if a > 1 else "計算を確かめよう."), (pin(v / 2), r"$\sin^{-1}1=\dfrac{\pi}{2}$ である."), (num(k), r"$\sin^{-1}1=\dfrac{\pi}{2}$ である."), (pin(3 * v), "計算を確かめよう.")]
        an = rf"{co(k)}\sin^{{-1}}{'x' if a == 1 else rf'\dfrac{{x}}{{{a}}}'}"
        return prob("端の点で定義されない関数の広義積分", "基本", rf"広義積分 ${INT(f, A, a)}$ を求めよ.", pin(v), bad, [rf"不定積分の1つは ${an}$.", r"$\sin^{-1}1=\dfrac{\pi}{2}$, $\sin^{-1}(-1)=-\dfrac{\pi}{2}$."],
                    [rf"${r'x=\pm ' if two else 'x='}{a}$ で定義されないので, 極限を考える. 不定積分の1つは ${an}$.", rf"上端に近づけたときの極限は ${co(k)}\sin^{{-1}}1={pi_tex(F(k, 2))}$. 値は ${pi_tex(v)}$."], dict(kind="int", f=fe, a=str(A), b=str(a)), {**impr(fe, f"{k}*asin(x/{a})", "b", 0, a, (-a * 1.1, a * 1.1, 0, 4 * k / a)), **({"sym": 1} if two else {})})
    q, p = rng.choice([(2, 1), (3, 1), (3, 2), (4, 1), (4, 3)])
    r = rng.randint(1, 3) if q == 2 else rng.randint(1, 2)
    b = r ** q                                               # 上端(q 乗根が整数)
    e_ = 1 - F(p, q)
    v = k / e_ * r ** (q - p)
    rt = lambda u: (r"\sqrt" if q == 2 else rf"\sqrt[{q}]") + "{" + (u if p == 1 else f"({u})^{p}" if len(u) > 1 else f"{u}^{p}") + "}"                       # noqa: E731
    if kind == "up":
        c = rng.randint(1, 4)
        u, ue, A, B, side = f"{c}-x", f"({c}-x)", c - b, c, "b"
        Fe = f"-{k / e_}*{ue}**{float(e_)}"
    else:
        c = rng.choice([0, 0, 1, 2, -1])
        u, ue, A, B, side = lin_tex([(1, "x")], -c), f"(x-({c}))", c, c + b, "a"
        Fe = f"{k / e_}*{ue}**{float(e_)}"
    f, fe = rf"\dfrac{{{k}}}{{{rt(u)}}}", f"{k}*{ue}**(-{p}/{q})"
    t = tex_fr(e_).replace("dfrac", "frac")
    an = ("-" if side == "b" else "") + cm(k / e_, rf"{u if len(u) == 1 else f'({u})'}^{{{t}}}")
    bad = [(num(k * e_ * r ** (q - p)), rf"${tex_fr(e_)}$ をかけるのではなく, 割る."), (num(F(k * r ** (q - p))), "新しい指数で割るのを忘れていないか."), (("\\text{存在しない}", "-987"), "極限を計算してみよう. 指数が $0$ より大きいので, 一定の値に近づく."), (num(2 * v), "計算を確かめよう.")]
    bad = [bad[2], bad[0], bad[1], bad[3]]
    return prob("端の点で定義されない関数の広義積分", "基本", rf"広義積分 ${INT(f, A, B)}$ を求めよ.", num(v), bad, [rf"$x={B if side == 'b' else A}$ で定義されないので, 極限を考える.", rf"不定積分の1つは ${an}$."], [rf"$x={B if side == 'b' else A}$ で定義されない. 不定積分の1つは ${an}$.", rf"$x\to {f'{B}-0' if side == 'b' else f'{A}+0' if A else '+0'}$ のとき ${an}\to 0$ なので, 値は ${tex_fr(v)}$."],
                dict(kind="int", f=fe, a=str(A), b=str(B)), impr(fe, Fe, side, A, B, (A - 0.3 * b, B + 0.3 * b, 0, 5 * k)))


def g_iinf(rng):
    kind, k = rng.choice(["p", "e", "atan", "p", "lin"]), rng.randint(1, 5)
    no = (("\\text{存在しない}", "-987"), "極限を計算してみよう. 一定の値に近づく.")
    if kind == "p":
        n, a = rng.choice([2, 3, 4, 5, F(3, 2)]), rng.choice([1, 1, 2, 3])
        if n == F(3, 2):
            a = rng.choice([1, 4, 9])
            r = int(a ** 0.5)
            f, fe, v, an = rf"\dfrac{{{k}}}{{x\sqrt x}}", f"{k}*x**(-1.5)", F(2 * k, r), rf"-\dfrac{{{2 * k}}}{{\sqrt x}}"
            bad = [(num(F(k, r)), r"$x^{-\frac32}$ の指数に 1 を加えて $-\dfrac12$ で割る."), no, (num(-v), "符号を確かめよう. 正の関数の積分は正の値になる."), (num(F(3 * k, 2 * r)), r"$x^{-\frac32}$ の指数に 1 を加えて $-\dfrac12$ で割る.")]
            Fe = f"-{2 * k}/sqrt(x)"
        else:
            f, fe, v = rf"\dfrac{{{k}}}{{x^{n}}}", f"{k}/x**{n}", F(k, (n - 1) * a ** (n - 1))
            q = F(k, n - 1)
            xn = "x" if n == 2 else f"x^{n - 1}"
            an = rf"-\dfrac{{{q.numerator}}}{{{'' if q.denominator == 1 else q.denominator}{xn}}}"
            bad = [(num(F(k, (n + 1) * a ** (n + 1))), rf"$x^{{-{n}}}$ の指数に 1 を加えると $-{n - 1}$."), (num(-v), "符号を確かめよう. 正の関数の積分は正の値になる."), (num(v * (n - 1)) if n > 2 else num(2 * v), "新しい指数で割るのを忘れていないか." if n > 2 else "計算を確かめよう."), no]
            Fe = f"-{q}/x**{n - 1}"
        A, B, lo, hi, ok = str(a), r"\infty", str(a), "inf", num(v)
        g = impr(fe, Fe, "inf", a, a, (0, 10 * a, 0, 1.3 * k / a ** float(n)))
        lim = rf"{an}\to 0"
    elif kind == "e":
        m, a = rng.choice([F(1), F(2), F(3), F(1, 2), F(1, 3)]), rng.choice([0, 0, 1])
        ex_ = {F(1, 2): r"\frac x2", F(1, 3): r"\frac x3"}.get(m, lin_tex([(m, "x")]))
        f, fe, c = f"{co(k)}e^{{-{ex_}}}", f"{k}*exp(-({m})*x)", k / m
        A, B, lo, hi = str(a), r"\infty", str(a), "inf"
        if a == 0:
            ok = num(c)
            bad = [(num(k * m) if m != 1 else num(2 * c), (rf"${tex_fr(m)}$ をかけるのではなく, 割る." if m != 1 else "計算を確かめよう.")), (num(-c), "$e^0=1$ の符号を確かめよう. 正の関数の積分は正の値になる."), no, (num(0), "下端の値は $0$ ではない. $e^0=1$ である.")]
        else:
            E_ = {F(1): "e", F(1, 2): r"\sqrt e", F(1, 3): r"\sqrt[3]{e}"}.get(m, f"e^{m}")
            T = lambda z: (("-" if z < 0 else "") + rf"\dfrac{{{abs(F(z).numerator)}}}{{{'' if F(z).denominator == 1 else F(z).denominator}{E_}}}", f"({F(z)})*exp(-({m}))")           # noqa: E731
            ok = T(c)
            bad = [(num(c), "下端は $0$ ではなく $1$ である."), (T(-c), "符号を確かめよう. 正の関数の積分は正の値になる."), (T(k * m) if m != 1 else no[0], (rf"${tex_fr(m)}$ をかけるのではなく, 割る." if m != 1 else no[1])), no, (T(2 * c), "計算を確かめよう.")]
        an = lin_tex([(-c, f"e^{{-{ex_}}}")])
        g = impr(fe, f"-({c})*exp(-({m})*x)", "inf", a, a, (-0.5, a + 5 / float(m), 0, 1.2 * k))
        lim = rf"{an}\to 0"
    elif kind == "atan":
        a = rng.randint(1, 5)
        f, fe = rf"\dfrac{{{k}}}{{x^2+{a * a}}}", f"{k}/(x**2+{a * a})"
        two = rng.random() < 0.5
        A, B, lo, hi = (r"-\infty" if two else "0"), r"\infty", ("-inf" if two else "0"), "inf"
        v = F(k, a) if two else F(k, 2 * a)
        ok = pin(v)
        bad = [(pin(v * a) if a > 1 else pin(3 * v), rf"公式の係数 $\dfrac{{1}}{{{a}}}$ を忘れていないか." if a > 1 else "計算を確かめよう."), (pin(v / 2), r"$x\to\infty$ のとき $\tan^{-1}x\to\dfrac{\pi}{2}$."), no, (pin(2 * v), "積分する範囲を確かめよう.")]
        q = F(k, a)
        an = cm(q, r"\tan^{-1}" + ("x" if a == 1 else rf"\dfrac{{x}}{{{a}}}"))
        g = impr(fe, f"{q}*atan(x/{a})", "inf", 0, 0, (-6 * a if two else -a, 6 * a, 0, 1.3 * k / a ** 2))
        if two:
            g["sym"] = 1
        lim = rf"{an}\to {pi_tex(q / 2)}"
    else:
        c, n = rng.randint(1, 4), rng.choice([2, 3])
        m = rng.choice([1, 2])
        u = lin_tex([(m, "x")], c)
        f, fe = rf"\dfrac{{{k}}}{{({u})^{n}}}", f"{k}/({m}*x+{c})**{n}"
        A, B, lo, hi = "0", r"\infty", "0", "inf"
        q = F(k, m * (n - 1))
        v = q / c ** (n - 1)
        ok = num(v)
        an = rf"-\dfrac{{{q.numerator}}}{{{u if q.denominator == 1 and n == 2 else ('' if q.denominator == 1 else str(q.denominator)) + f'({u})' + ('' if n == 2 else f'^{n - 1}')}}}"
        bad = [(num(v * m) if m > 1 else num(2 * v), rf"$x$ の係数 ${m}$ で割るのを忘れていないか." if m > 1 else "計算を確かめよう."), (num(-v), "符号を確かめよう. 正の関数の積分は正の値になる."), no, (num(v * (n - 1)) if n > 2 else num(3 * v), "新しい指数で割るのを忘れていないか." if n > 2 else "計算を確かめよう."), (num(v / 2), "計算を確かめよう.")]
        g = impr(fe, f"-({q})/({m}*x+{c})**{n - 1}", "inf", 0, 0, (-0.3 * c / m, 8 * c / m, 0, 1.2 * k / c ** n))
        lim = rf"{an}\to 0"
    return prob("無限区間の広義積分", "基本", rf"広義積分 ${INT(f, A, B)}$ を求めよ.", ok, bad, [rf"不定積分の1つは ${an}$.", r"上端を $b$ として計算し, $b\to\infty$ とする."], [rf"不定積分の1つは ${an}$.", rf"$x\to\infty$ のとき ${lim}$ なので, 値は ${ok[0]}$."], dict(kind="int", f=fe, a=lo, b=hi), g)


def g_idiv(rng):
    """4つのうち1つだけ, 条件に合う(存在しない / 存在する)"""
    div = rng.random() < 0.6
    R = {2: lambda p: r"\sqrt x" if p == 1 else r"x\sqrt x", 3: lambda p: {1: r"\sqrt[3]{x}", 2: r"\sqrt[3]{x^2}", 4: r"x\sqrt[3]{x}"}[p]}

    def one(ex_, inf):
        k = F(ex_)
        d = ("x" if k == 1 else f"x^{k}") if k.denominator == 1 else R[k.denominator](k.numerator)
        good = k > 1 if inf else k < 1
        t = INT(rf"\dfrac{{1}}{{{d}}}", "1" if inf else "0", r"\infty" if inf else "1")
        s = tex_fr(k)
        why = rf"$\dfrac{{1}}{{x^k}}$ で $k={s}$ のとき. " + ((rf"値は ${tex_fr(1 / abs(1 - k))}$ で, 存在する." if good else "限りなく大きくなるので, 存在しない."))
        return t, good, why, (str(k), inf)
    pool = [one(k, i) for k in (F(1, 2), F(1, 3), F(2, 3), F(1), F(2), F(3), F(3, 2), F(4, 3)) for i in (True, False)]
    G, B = [p for p in pool if p[1]], [p for p in pool if not p[1]]
    a, o = (rng.choice(B), rng.sample(G, 3)) if div else (rng.choice(G), rng.sample(B, 3))
    w = "存在しない" if div else "存在する"
    k, inf = a[3]
    fe = f"x**(-({k}))"
    Fe = "log(x)" if F(k) == 1 else f"x**({float(1 - F(k))})/({float(1 - F(k))})"
    ch4 = [Choice(a[0], True, value=(a[3], True))] + [Choice(z[0], why=z[2], value=(z[3], False)) for z in o]
    return Problem("広義積分が存在するかどうか", "標準", f"次の広義積分のうち, {w}ものを選べ.", ch4, hints=[r"$\displaystyle\int_1^\infty\dfrac{dx}{x^k}$ は $k>1$ のときだけ存在する.", r"$\displaystyle\int_0^1\dfrac{dx}{x^k}$ は $0<k<1$ のときだけ存在する."],
                   solution=[rf"${a[0]}$ は, " + a[2], f"ほかの3つは, {'どれも存在する' if div else 'どれも存在しない'}."], meta=dict(kind="div", div=div), graph=impr(fe, Fe, "inf" if inf else "a", 1 if inf else 0, 1, (0, 10, 0, 1.5) if inf else (0, 1.5, 0, 8)))


def g_itec(rng):
    kind, k = rng.choice(["xe", "gs", "lg", "rt", "lx", "x2e"]), rng.randint(1, 4)
    no = (("\\text{存在しない}", "-987"), "極限を計算してみよう. 一定の値に近づく.")
    lp = r"$\displaystyle\lim_{b\to\infty}\dfrac{b}{e^b}=0$"
    if kind == "xe":
        m = rng.randint(1, 3)
        v, f, fe = F(k, m * m), f"{co(k)}xe^{{-{co(m)}x}}", f"{k}*x*exp(-{m}*x)"
        A, B, lo, hi = "0", r"\infty", "0", "inf"
        an = f"{cm(F(-k, m), 'x' + f'e^{{-{co(m)}x}}')}{cm(F(-k, m * m), f'e^{{-{co(m)}x}}')}"
        bad = [(num(F(k, m)) if m > 1 else num(2 * v), rf"部分積分法では ${m}$ で割るところが2か所ある." if m > 1 else "計算を確かめよう."), (num(-v), "符号を確かめよう. 正の関数の積分は正の値になる."), no, (num(0), "下端の値を確かめよう. $e^0=1$ である.")]
        h, h2 = "部分積分法を使う.", lp + " (ロピタルの定理)を使う."
        g = impr(fe, f"-{F(k, m)}*x*exp(-{m}*x)-{F(k, m * m)}*exp(-{m}*x)", "inf", 0, 0, (-0.3, 8 / m, 0, 0.5 * k / m))
    elif kind == "x2e":
        v, f, fe = F(2 * k), f"{co(k)}x^2e^{{-x}}", f"{k}*x**2*exp(-x)"
        A, B, lo, hi = "0", r"\infty", "0", "inf"
        an = f"-{co(k)}(x^2+2x+2)e^{{-x}}"
        bad = [(num(k), "部分積分法を2回使う. 係数 $2$ を忘れていないか."), (num(-v), "符号を確かめよう. 正の関数の積分は正の値になる."), no, (num(3 * v), "計算を確かめよう.")]
        h, h2 = "部分積分法を2回使う.", r"ロピタルの定理から, $b\to\infty$ のとき $\dfrac{b^2}{e^b}\to 0$, $\dfrac{b}{e^b}\to 0$."
        g = impr(fe, f"-{k}*(x**2+2*x+2)*exp(-x)", "inf", 0, 0, (-0.3, 12, 0, 0.7 * k))
    elif kind == "gs":
        m = rng.randint(1, 4)
        v, f, fe = F(k, 2 * m), f"{co(k)}xe^{{-{co(m)}x^2}}", f"{k}*x*exp(-{m}*x**2)"
        A, B, lo, hi = "0", r"\infty", "0", "inf"
        an = lin_tex([(-v, f"e^{{-{co(m)}x^2}}")])
        bad = [(num(F(k, m)), rf"${co(m)}x^2=t$ とおくと ${2 * m}x\,dx=dt$."), (num(-v), "符号を確かめよう. 正の関数の積分は正の値になる."), no, (num(F(k)) if m > 1 else num(3 * v), "置換したときの係数を確かめよう.")]
        h, h2 = f"${co(m)}x^2=t$ とおく.", rf"不定積分の1つは ${an}$."
        g = impr(fe, f"-({v})*exp(-{m}*x**2)", "inf", 0, 0, (-0.2, 4 / m ** 0.5, 0, 0.5 * k / m ** 0.5))
    elif kind == "lg":
        n = rng.choice([0, 1, 2, 3])
        v, f, fe = F(-k, (n + 1) ** 2), co(k) + ("" if n == 0 else "x" if n == 1 else f"x^{n}") + r"\log x", f"{k}*x**{n}*log(x)"
        A, B, lo, hi = "0", "1", "0", "1"
        m = n + 1
        xm = "x" if m == 1 else f"x^{m}"
        an = lin_tex([(F(k, m), xm + r"\log x"), (F(-k, m * m), xm)])
        bad = [(num(-v), r"$0<x<1$ では $\log x<0$ なので, 値は負になる."), (num(F(-k, m)) if m > 1 else num(2 * v), f"部分積分法では ${m}$ で割るところが2か所ある." if m > 1 else "計算を確かめよう."), no, (num(0), "部分積分法の2つ目の項を忘れていないか.")]
        h, h2 = r"部分積分法を使う. $\log x$ を微分する方に選ぶ.", rf"$\displaystyle\lim_{{x\to+0}}{xm}\log x=0$ を使う."
        g = impr(fe, f"{F(k, m)}*x**{m}*log(x)-{F(k, m * m)}*x**{m}", "a", 0, 1, (-0.1, 1.5, -2.5 * k, k))
    elif kind == "rt":
        a = rng.randint(1, 5)
        v, f, fe = F(k * a), rf"\dfrac{{{co(k)}x}}{{\sqrt{{{a * a}-x^2}}}}", f"{k}*x/sqrt({a * a}-x**2)"
        A, B, lo, hi = "0", str(a), "0", str(a)
        an = rf"-{co(k)}\sqrt{{{a * a}-x^2}}"
        bad = [(num(-v), "符号を確かめよう. 正の関数の積分は正の値になる."), (num(F(k * a, 2)), rf"${a * a}-x^2=t$ とおくと $x\,dx=-\dfrac12\,dt$. $t^{{-\frac12}}$ の不定積分は $2t^{{\frac12}}$."), no, (pin(F(k, 2)), r"$\sin^{-1}$ の公式ではない. 分子に $x$ がある."), (num(2 * v), "計算を確かめよう.")]
        h, h2 = f"${a * a}-x^2=t$ とおく.", rf"不定積分の1つは ${an}$."
        g = impr(fe, f"-{k}*sqrt({a * a}-x**2)", "b", 0, a, (-0.2 * a, 1.1 * a, 0, 5 * k))
    else:                                                    # ∫_{e^p}^∞ k/(x (log x)²) dx
        p = rng.randint(1, 3)
        v, f, fe = F(k, p), rf"\dfrac{{{k}}}{{x(\log x)^2}}", f"{k}/(x*log(x)**2)"
        A, B, lo, hi = "e" if p == 1 else f"e^{p}", r"\infty", f"E**{p}", "inf"
        an = rf"-\dfrac{{{k}}}{{\log x}}"
        bad = [(num(-v), "符号を確かめよう. 正の関数の積分は正の値になる."), (num(F(k, p * p)) if p > 1 else num(2 * v), r"$\log x=t$ とおくと $\displaystyle\int\dfrac{dt}{t^2}=-\dfrac1t$."), no, (num(F(k, 3 * p ** 3)), r"$t^{-2}$ の指数に 1 を加えると $-1$."), (num(3 * v), "計算を確かめよう.")]
        h, h2 = r"$\log x=t$ とおく.", rf"不定積分の1つは ${an}$."
        e_ = 2.718281828459045 ** p
        g = impr(fe, f"-{k}/log(x)", "inf", e_, e_, (1, 8 * e_, 0, 1.3 * k / (e_ * p * p)))
    return prob("置換積分法・部分積分法を使う広義積分", "標準", rf"広義積分 ${INT(f, A, B)}$ を求めよ.", num(v), bad, [h, h2], [h, rf"不定積分の1つは ${an}$. " + (h2 if h2[0] != "不" else "極限をとる."), rf"よって, 値は ${tex_fr(v)}$."], dict(kind="impt", f=fe, a=lo, b=hi, tol=1e-5), g)


# ------------------------------------------------------------
# 4. 変化率と積分
# ------------------------------------------------------------
def vgraph(v, b, a=0):
    return dict(kind="area", e=v.replace("t", "x"), a=float(a), b=float(b), x=[float(a - 0.1 * (b - a)), float(b + 0.1 * (b - a))], note="横軸は時刻 t, 縦軸は速度 v. 定積分は座標の変化を表す. 緑は正の向き, 赤は負の向きの移動.", area=1)


def g_rpos(rng):
    x0 = nz(rng, -6, 9)
    if rng.random() < 0.6:
        c = [nz(rng, -6, 8), 2 * nz(rng, -4, 4), 3 * rng.choice([0, 1, 2, -1])]
        while c[-1] == 0:
            c.pop()
        P = [F(x0), *prim(c)[1:]]
        mk = lambda q: (px(q), q)                            # noqa: E731
        v, ve = px(c), xt(c)
        ok = mk(P)
        bad = [(mk([F(0), *P[1:]]), rf"$t=0$ のときの座標 ${x0}$ を加えるのを忘れていないか."), (mk([F(-x0), *P[1:]]), "最初の座標の符号を確かめよう."), (mk([F(x0), *[F(z) for z in c]]), "係数を, 新しい指数で割るのを忘れていないか."), (mk([F(x0) + 1, *P[1:]]), "計算を確かめよう.")]
        V = lambda q: xt(q[1])                               # noqa: E731
    else:
        k, m, h = rng.choice([2, 4, 6, 3, 12]), rng.choice([1, 2, 3]), rng.choice(["sin", "cos"])
        u = f"{co(m)}t"
        v, ve = rf"{k}\{h} {u}", f"{k}*{h}({m}*t)"
        q = F(k, m)
        g, s = ("cos", -1) if h == "sin" else ("sin", 1)

        def mk(c_, z):
            t = lin_tex([(c_, rf"\{g} {u}")])
            z = F(z)
            return (t + (("+" if z > 0 else "-") + tex_fr(abs(z)) if z else "")), f"({F(c_)})*{g}({m}*t)+({z})"
        C0 = F(x0) + (q if h == "sin" else 0)
        ok = mk(s * q, C0)
        bad = [(mk(s * q, x0), rf"$t=0$ のとき座標が ${x0}$ になるか確かめよう. $\cos 0=1$ である.") if h == "sin" else (mk(s * q, 0), rf"最初の座標 ${x0}$ を加えるのを忘れていないか."), (mk(-s * q, x0 - (q if h == "sin" else 0)), "三角関数の不定積分の符号を確かめよう."), (mk(s * k * m, C0), rf"$t$ の係数 ${m}$ をかけるのではなく, 割る.") if m > 1 else (mk(2 * s * q, x0 + (2 * q if h == "sin" else 0)), "係数を確かめよう."), (mk(s * q, C0 + 1), "計算を確かめよう.")]
        V = lambda q: q[1]                                   # noqa: E731
    out, seen = [Choice("x(t)=" + ok[0], True, value=V(ok))], {ok[0]}
    for z, w in bad:
        if z[0] not in seen and len(out) < 4:
            seen.add(z[0])
            out.append(Choice("x(t)=" + z[0], why=w, value=V(z)))
    if len(out) < 4:
        raise Retry
    return Problem("速度から座標を求める", "基本", rf"数直線上を動く点の時刻 $t$ における速度が $v(t)={v}$ で, $t=0$ のとき座標が ${x0}$ である. 時刻 $t$ における座標 $x(t)$ を求めよ.", out, hints=[r"$\displaystyle x(t)=x(0)+\int_0^tv(s)\,ds$."], solution=[rf"$\displaystyle x(t)={x0}+\int_0^tv(s)\,ds$ を計算して $x(t)={ok[0]}$.", rf"$t=0$ を代入すると ${x0}$ になることも確かめよう."],
                   meta=dict(kind="pos", v=ve, x0=x0), graph=vgraph(ve, 4))


def g_racc(rng):
    a = [2 * nz(rng, -4, 4), 6 * rng.choice([0, 1, -1, 1])]
    while a[-1] == 0:
        a.pop()
    v0, x0, T = rng.randint(-6, 8), rng.randint(-4, 6), rng.randint(1, 4)
    V = [F(v0), *prim(a)[1:]]
    X = [F(x0), *prim(V)[1:]]
    ok = pv(X, T)
    bad = [(num(ok - x0), rf"最初の座標 ${x0}$ を加えるのを忘れていないか."), (num(ok - v0 * T), rf"最初の速度 ${v0}$ を忘れていないか."), (num(pv(V, T)), f"それは $t={T}$ における速度. もう一度積分する."), (num(pv(V, T) * T + x0), "速度は一定ではないので, かけ算では求められない. 積分する."), (num(ok + 1), "計算を確かめよう."), (num(ok - 2), "計算を確かめよう.")]
    return prob("加速度から座標を求める", "基本", rf"数直線上を動く点の時刻 $t$ における加速度が $\alpha(t)={px(a)}$ で, $t=0$ のとき速度が ${v0}$, 座標が ${x0}$ である. $t={T}$ における座標を求めよ.", num(ok), bad, [r"加速度を積分すると速度, 速度を積分すると座標が得られる. 最初の値を加えるのを忘れないこと.", f"$v(t)={px(V)}$."],
                [rf"$v(t)={v0}+\displaystyle\int_0^t\alpha(s)\,ds={px(V)}$.", rf"$x(t)={px(X)}$. $t={T}$ を代入して ${tex_fr(ok)}$."], dict(kind="acc", a=xt(a), v0=v0, x0=x0, T=T), vgraph(xt(V), T))


def g_rdis(rng):
    s, T = rng.choice([1, -1]), None
    if rng.random() < 0.5:
        p = rng.randint(1, 3)
        T = p + rng.randint(1, 3)
        m = 2 * rng.randint(1, 3)
        v, cut = [s * m * p, -s * m], [0, p, T]
    else:
        p = rng.randint(1, 2)
        q = p + rng.choice([2, 1, 2])
        T = rng.randint(q, q + 1)
        m = 3 if (p + q) % 2 == 0 else 6
        v, cut = [s * m * p * q, -s * m * (p + q), s * m], [0, p, q] + ([T] if T > q else [])
    I_ = [integ(v, a, b) for a, b in zip(cut, cut[1:])]
    d, net = sum(abs(z) for z in I_), sum(I_)
    roots = cut[1:-1] + ([cut[-1]] if pv(v, cut[-1]) == 0 else [])
    bad = [(num(net), "それは座標の変化. 途中で向きが変わるので, 道のりは $|v|$ を積分する."), (num(abs(net)), "それは座標の変化の大きさ. 途中で向きが変わる."), (num(abs(I_[0])), "向きが変わった後の移動も加える."), (num(abs(I_[1])), "向きが変わる前の移動も加える."), (num(d + 1), "計算を確かめよう."), (num(2 * d), "計算を確かめよう.")]
    return prob("道のり", "標準", rf"数直線上を動く点の時刻 $t$ における速度が $v(t)={px(v)}$ である. $t=0$ から $t={T}$ までに動いた道のりを求めよ.", num(d), bad, [rf"$v=0$ となるのは $t={r',\ '.join(map(str, roots))}$.", r"道のりは $\displaystyle\int|v|\,dt$. 向きが変わる時刻で区間を分ける."],
                [rf"$v=0$ となるのは $t={r',\ '.join(map(str, roots))}$. そこで区間を分ける.", rf"各区間の座標の変化は ${r',\ '.join(tex_fr(z) for z in I_)}$. 絶対値をたして ${tex_fr(d)}$."], dict(kind="dist", v=xt(v), cut=cut), vgraph(xt(v), T))


def g_rexp(rng):
    up = rng.random() < 0.5
    T, n = rng.randint(2, 8), rng.choice([2, 2, 3, 4] if up else [2, 2, 2, 3])
    if rng.random() < 0.55:
        m = rng.randint(2, 4)
        t = m * T
        v = F(n) ** m if up else F(1, n ** m)
        Tt = lambda z: (tex_fr(z) + (r"\," if F(z).denominator == 1 else "") + "N_0", str(F(z)))                    # noqa: E731
        ok = Tt(v)
        w = F(n * m) if up else F(1, n * m)
        bad = [(Tt(w), f"${T}$ 時間ごとに ${n}$ 倍になる. 倍率はたすのではなく, かける." if up else rf"${T}$ 時間ごとに $\dfrac{{1}}{{{n}}}$ 倍になる. 倍率をくり返しかける."), (Tt(F(n) ** (m + 1) if up else F(1, n ** (m + 1))), f"${t}$ 時間は ${T}$ 時間の何倍か確かめよう."), (Tt(F(n) ** (m - 1) if up else F(1, n ** (m - 1))), f"${t}$ 時間は ${T}$ 時間の何倍か確かめよう."), (Tt(v * 3), "計算を確かめよう."), (Tt(v / 3), "計算を確かめよう.")]
        q = f"最初の量を $N_0$ とするとき, ${t}$ 時間後の量を求めよ."
        sol = [rf"$N(t)=N_0e^{{\lambda t}}$ とすると $e^{{{T}\lambda}}={n if up else rf'\dfrac{{1}}{{{n}}}'}$.", rf"$e^{{{t}\lambda}}=(e^{{{T}\lambda}})^{m}={tex_fr(v)}$ なので, ${t}$ 時間後の量は ${ok[0]}$."]
        meta = dict(kind="val", v=f"exp(log({n if up else F(1, n)})/{T}*{t})")
    else:
        lg = rf"\log {n}"
        ok = (rf"\dfrac{{{lg}}}{{{T}}}" if up else rf"-\dfrac{{{lg}}}{{{T}}}", f"{'' if up else '-'}log({n})/{T}")
        bad = [(("-" if up else "") + rf"\dfrac{{{lg}}}{{{T}}}", f"{'-' if up else ''}log({n})/{T}"), (("" if up else "-") + rf"{T}{lg}", f"{'' if up else '-'}{T}*log({n})"), (("" if up else "-") + rf"\dfrac{{{n}}}{{{T}}}", f"{'' if up else '-'}{n}/{T}"), (("" if up else "-") + rf"\dfrac{{{T}}}{{{lg}}}", f"{'' if up else '-'}{T}/log({n})")]
        bad = list(zip(bad, ["増えるときは $\\lambda>0$, 減るときは $\\lambda<0$ である.", rf"$e^{{{T}\lambda}}$ の両辺の対数をとって, ${T}$ で割る.", r"$e^{\lambda t}$ の形なので, 対数が必要である.", "分母と分子が逆になっていないか."]))
        q = r"時刻 $t$ (時間)における量が $N(t)=N_0e^{\lambda t}$ と表されるとき, 定数 $\lambda$ の値を求めよ."
        sol = [rf"$N({T})={n if up else rf'\dfrac{{1}}{{{n}}}'}N_0$ より $e^{{{T}\lambda}}={n if up else rf'\dfrac{{1}}{{{n}}}'}$.", rf"両辺の対数をとって $\lambda={ok[0]}$."]
        meta = dict(kind="val", v=f"log({n if up else F(1, n)})/{T}")
    st = f"ある量は, そのときの量に比例する割合で{'増え' if up else '減り'}, ${T}$ 時間で ${n if up else rf'\dfrac{{1}}{{{n}}}'}$ 倍になる. {q}"
    L = f"log({n})/{T}"
    fe = f"exp({'' if up else '-'}{L}*x)"
    return prob("量に比例する変化率", "標準", st, ok, bad, [r"$N'(t)=\lambda N(t)$ から $N(t)=N_0e^{\lambda t}$.", f"$t={T}$ のときの条件を使う."], sol, meta,
                dict(kind="trace", fs=[[fe, r"\dfrac{N(t)}{N_0}"]], x=[0, 4.2 * T], t=T, y=[0, 1.1 * n ** 4.2 if up else 1.15]))


REGISTRY_PC = [
    ProblemType("pc_area", "面積", "基本", g_par),
    ProblemType("pc_len", "曲線の長さ", "基本", g_pln),
    ProblemType("pc_cyc", "サイクロイド", "標準", g_pcy),
    ProblemType("pc_vol", "回転体の体積", "標準", g_pvo),
]
REGISTRY_PL = [
    ProblemType("pl_rect", "極座標から直交座標へ", "基本", g_rect),
    ProblemType("pl_pol", "直交座標から極座標へ", "基本", g_pol),
    ProblemType("pl_area", "面積", "基本", g_plar),
    ProblemType("pl_trig", "三角関数で表された曲線の面積", "標準", g_pltr),
    ProblemType("pl_len", "曲線の長さ", "標準", g_plln),
]
REGISTRY_IM = [
    ProblemType("im_end", "端の点で定義されない関数", "基本", g_iend),
    ProblemType("im_inf", "無限区間", "基本", g_iinf),
    ProblemType("im_div", "存在するかどうか", "標準", g_idiv),
    ProblemType("im_tech", "置換積分法・部分積分法を使う", "標準", g_itec),
]
REGISTRY_RT = [
    ProblemType("rt_pos", "速度から座標", "基本", g_rpos),
    ProblemType("rt_acc", "加速度から座標", "基本", g_racc),
    ProblemType("rt_dist", "道のり", "標準", g_rdis),
    ProblemType("rt_exp", "量に比例する変化率", "標準", g_rexp),
]


def tab_param():
    render("intparam", REGISTRY_PC, "演習 — 媒介変数表示による図形", IIA)


def tab_polar():
    render("polar", REGISTRY_PL, "演習 — 極座標による図形", IIA)


def tab_improper():
    render("improper", REGISTRY_IM, "演習 — 広義積分", IIA)


def tab_rate():
    render("intrate", REGISTRY_RT, "演習 — 変化率と積分", IIA)
