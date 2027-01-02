"""数学IIA 2章 2節 の演習(4. 媒介変数表示と微分法, 5. 速度と加速度, 6. 平均値の定理)

REGISTRY_PAR 基本:媒介変数の消去 / 導関数　標準:接線の方程式 / 座標軸に平行な接線
REGISTRY_VEL 基本:速度と加速度の値 / 運動の向きが変わる時刻　標準:投げ上げ / いろいろな量の変化率　補足:平面上の運動
REGISTRY_MVT 基本:平均値の定理の c / ロルの定理の仮定　標準:θ の値 / 不等式
meta と Choice.value は検算用(t の式は Python で読める形)。graph はダウンロード用 HTML の動かせるグラフ(worksheet.py)。
"""
from fractions import Fraction

from topics.courses import IIA
from topics.ex_appl1 import line, prod_tex, pt, through
from topics.ex_core import Choice, Problem, ProblemType, Retry, lin_tex, nz, pick, poly_tex, render, tex_fr
from topics.ex_curve import co
from topics.ex_derivative import ex, pd, pv
from topics.ex_trig import kx

F = Fraction


def ext(c):
    """整式の計算式(変数 t)"""
    return ex(c).replace("x", "t")


def pgraph(x, y, t, t0, **k):
    return dict(kind="pcurve", fx=x, fy=y, t=list(t), t0=t0, **k)


def cv(ok, bad):
    """(TeX, 検算用の値) と [(TeX, 指摘, 検算用の値), ...] から4択を作る"""
    return [Choice(ok[0], True, value=ok[1])] + [Choice(t, why=w, value=v) for t, w, v in bad][:3]


# ------------------------------------------------------------
# 4. 媒介変数表示と微分法:基本
# ------------------------------------------------------------
def g_elim(rng):
    kind = rng.choice(["para", "ell", "exp", "cos"])
    R = (-99, 99)
    if kind == "para":
        a, b, s = nz(rng, -4, 4), nz(rng, -5, 5), rng.choice([1, 1, -1, 2])
        X, Y, x, y = lin_tex([(1, "t")], a), poly_tex([b, 0, s], "t"), f"t+({a})", f"({s})*t**2+({b})"

        def q(u, v):
            c = [s * u * u + v, -2 * s * u, s]
            return "y=" + poly_tex(c, "x"), (f"{ex(c)}-y", *R)
        T = [q(-a, b), q(a, b + 1), q(0, b)]
        ok = q(a, b)
        bad = [(T[0][0], rf"$t={lin_tex([(1, 'x')], -a)}$ である. 符号を確かめよう.", T[0][1]), (T[2][0], "$t$ をそのまま $x$ におきかえてはいけない. $t$ を $x$ で表してから代入する.", T[2][1]), (T[1][0], "展開の計算を確かめよう.", T[1][1])]
        h, sol, g = rf"$x={X}$ を $t$ について解く.", [rf"$t={lin_tex([(1, 'x')], -a)}$ を $y={Y}$ に代入して, ${ok[0]}$."], pgraph(x, y, (-3, 3), -1)
    elif kind == "ell":
        a, b = rng.sample(range(2, 6), 2)
        X, Y, x, y = rf"{a}\cos t", rf"{b}\sin t", f"{a}*cos(t)", f"{b}*sin(t)"

        def q(u, v, s="+"):
            return rf"\dfrac{{x^2}}{{{u}}}{s}\dfrac{{y^2}}{{{v}}}=1", (f"x**2/{u}{s}y**2/{v}-1", -a, a)
        ok, w = q(a * a, b * b), [q(b * b, a * a), q(a, b), q(a * a, b * b, "-")]
        bad = [(w[0][0], "$x$ と $y$ の係数を取りちがえていないか.", w[0][1]), (w[1][0], r"$\cos t=\dfrac{x}{" + str(a) + "}$ を2乗する.", w[1][1]), (w[2][0], r"$\cos^2t+\sin^2t=1$ である.", w[2][1])]
        h, sol, g = r"$\cos^2t+\sin^2t=1$ を使う.", [rf"$\cos t=\dfrac{{x}}{{{a}}}$, $\sin t=\dfrac{{y}}{{{b}}}$ を $\cos^2t+\sin^2t=1$ に代入して ${ok[0]}$."], pgraph(x, y, (0, 6.28), 0.8)
    elif kind == "exp":
        k = rng.randint(2, 4)
        X, Y, x, y = "e^t", f"e^{{{k}t}}", "exp(t)", f"exp({k}*t)"
        ok = (rf"y=x^{k}\ (x>0)", (f"x**{k}-y", 0, 99))
        bad = [(rf"y=x^{k}", "$x=e^t>0$ なので, $x$ の範囲が限られる.", (f"x**{k}-y", *R)), (rf"y={k}x\ (x>0)", rf"$e^{{{k}t}}=(e^t)^{k}$ である.", (f"{k}*x-y", 0, 99)), (rf"y=e^{{{k}x}}", "$t$ を $x$ におきかえただけになっていないか.", (f"exp({k}*x)-y", *R))]
        h, sol, g = rf"$e^{{{k}t}}=(e^t)^{k}$.", [rf"$y=(e^t)^{k}=x^{k}$. また, $x=e^t>0$ なので $x>0$ の部分だけを表す."], pgraph(x, y, (-3, 0.7), -0.5)
    else:
        s = rng.random() < 0.5
        X, Y, x, y = (r"\cos t", r"\cos 2t", "cos(t)", "cos(2*t)") if s else (r"\sin t", r"\cos 2t", "sin(t)", "cos(2*t)")
        D = r"\ (-1\leqq x\leqq 1)"
        A, B = ("2x^2-1", "1-2x^2") if s else ("1-2x^2", "2x^2-1")
        e = {"2x^2-1": "2*x**2-1-y", "1-2x^2": "1-2*x**2-y"}
        ok = (f"y={A}{D}", (e[A], -1, 1))
        bad = [(f"y={B}{D}", "2倍角の公式の符号を確かめよう.", (e[B], -1, 1)), (f"y={A}", f"$x={X}$ なので, $x$ の範囲が限られる.", (e[A], *R)), (f"y=2x{D}", r"$\cos 2t$ は $2\cos t$ ではない.", ("2*x-y", -1, 1))]
        h, sol, g = r"$\cos 2t=2\cos^2t-1=1-2\sin^2t$.", [rf"2倍角の公式より $y={A}$. また, $-1\leqq x\leqq 1$ である."], pgraph(x, y, (0, 6.28), 0.8)
    return Problem("媒介変数の消去", "基本", rf"媒介変数 $t$ で $x={X}$, $y={Y}$ と表される曲線を, $x$ と $y$ の式で表せ.", cv(ok, bad), hints=[h, "$x$ のとりうる値の範囲にも注意する."], solution=sol, meta=dict(kind="elim", x=x, y=y), graph=g)


def g_pd(rng):
    k = rng.randint(2, 4)
    kind = rng.choice(["poly", "ell", "cyc", "ast", "exp", "log"])
    if kind == "poly":
        a, b = rng.randint(1, 3), nz(rng, -5, 5)
        X, Y, x, y = f"{co(a)}t^2", poly_tex([0, b, 0, 1], "t"), f"{a}*t**2", f"t**3+({b})*t"
        n, d, N, D = poly_tex([b, 0, 3], "t"), f"{2 * a}t", f"(3*t**2+({b}))", f"({2 * a}*t)"
        ok = (rf"\dfrac{{{n}}}{{{d}}}", f"{N}/{D}")
        bad = [(rf"\dfrac{{{d}}}{{{n}}}", "分母と分子が逆になっていないか.", f"{D}/{N}"), (f"{d}({n})", r"$\dfrac{dy}{dt}$ を $\dfrac{dx}{dt}$ で割る. かけるのではない.", f"{N}*{D}"), (n, r"それは $\dfrac{dy}{dt}$.", N)]
        dx, dy, rg, t0 = d, n, (-2.5, 2.5), 1
    elif kind == "ell":
        a, b = rng.sample(range(1, 5), 2)
        A, B = co(a), co(b)
        X, Y, x, y = rf"{A}\cos t", rf"{B}\sin t", f"{a}*cos(t)", f"{b}*sin(t)"
        ok = (rf"-\dfrac{{{B}\cos t}}{{{A}\sin t}}", f"-{b}*cos(t)/({a}*sin(t))")
        bad = [(rf"\dfrac{{{B}\cos t}}{{{A}\sin t}}", r"$(\cos t)'=-\sin t$. 符号を確かめよう.", f"{b}*cos(t)/({a}*sin(t))"), (rf"-\dfrac{{{A}\sin t}}{{{B}\cos t}}", "分母と分子が逆になっていないか.", f"-{a}*sin(t)/({b}*cos(t))"), (rf"-\dfrac{{{B}\sin t}}{{{A}\cos t}}", "$\\sin t$ と $\\cos t$ の微分を確かめよう.", f"-{b}*sin(t)/({a}*cos(t))")]
        dx, dy, rg, t0 = rf"-{A}\sin t", rf"{B}\cos t", (0, 6.28), 0.8
    elif kind == "cyc":
        X, Y, x, y = rf"{k}(t-\sin t)", rf"{k}(1-\cos t)", f"{k}*(t-sin(t))", f"{k}*(1-cos(t))"
        ok = (r"\dfrac{\sin t}{1-\cos t}", "sin(t)/(1-cos(t))")
        bad = [(r"\dfrac{1-\cos t}{\sin t}", "分母と分子が逆になっていないか.", "(1-cos(t))/sin(t)"), (r"\dfrac{\sin t}{1+\cos t}", r"$(t-\sin t)'=1-\cos t$ である.", "sin(t)/(1+cos(t))"), (r"-\dfrac{\sin t}{1-\cos t}", r"$(1-\cos t)'=\sin t$. 符号を確かめよう.", "-sin(t)/(1-cos(t))")]
        dx, dy, rg, t0 = rf"{k}(1-\cos t)", rf"{k}\sin t", (0, 12.56), 2
    elif kind == "ast":
        X, Y, x, y = rf"{k}\cos^3t", rf"{k}\sin^3t", f"{k}*cos(t)**3", f"{k}*sin(t)**3"
        ok = (r"-\tan t", "-tan(t)")
        bad = [(r"\tan t", r"$(\cos^3t)'=-3\cos^2t\sin t$. 符号を確かめよう.", "tan(t)"), (r"-\dfrac{1}{\tan t}", "分母と分子が逆になっていないか.", "-1/tan(t)"), (r"-\tan^2t", r"$\cos^3t$ を微分するとき, 中の関数の微分 $(\cos t)'$ を忘れていないか.", "-tan(t)**2")]
        dx, dy, rg, t0 = rf"-{3 * k}\cos^2t\sin t", rf"{3 * k}\sin^2t\cos t", (0, 6.28), 0.8
    elif kind == "exp":
        X, Y, x, y = "e^t", f"e^{{-{k}t}}", "exp(t)", f"exp(-{k}*t)"
        ok = (f"-{k}e^{{-{k + 1}t}}", f"-{k}*exp(-{k + 1}*t)")
        bad = [(f"{k}e^{{-{k + 1}t}}", "符号を確かめよう.", f"{k}*exp(-{k + 1}*t)"), (f"-{k}e^{{-{co(k - 1)}t}}", "$e^t$ で割ると, 指数から $t$ を引く.", f"-{k}*exp(-{k - 1}*t)"), (rf"-\dfrac{{1}}{{{k}}}e^{{{k + 1}t}}", "分母と分子が逆になっていないか.", f"-exp({k + 1}*t)/{k}")]
        dx, dy, rg, t0 = "e^t", f"-{k}e^{{-{k}t}}", (-0.5, 1.5), 0
    else:
        X, Y, x, y = r"\log t", f"t^{k}", "log(t)", f"t**{k}"
        p = lambda n: "t" if n == 1 else f"t^{n}"            # noqa: E731
        ok = (f"{k}t^{k}", f"{k}*t**{k}")
        bad = [(f"{k}{p(k - 1)}", r"それは $\dfrac{dy}{dt}$. $\dfrac{dx}{dt}$ で割る.", f"{k}*t**{k - 1}"), (str(k) if k == 2 else f"{k}{p(k - 2)}", r"$\dfrac{dx}{dt}=\dfrac1t$ をかけるのではなく, 割る.", f"{k}*t**{k - 2}"), (rf"\dfrac{{1}}{{{k}t^{k}}}", "分母と分子が逆になっていないか.", f"1/({k}*t**{k})")]
        dx, dy, rg, t0 = r"\dfrac{1}{t}", f"{k}{p(k - 1)}", (0.2, 2), 1
    return Problem("媒介変数で表された関数の導関数", "基本", rf"$x={X}$, $y={Y}$ のとき, $\dfrac{{dy}}{{dx}}$ を $t$ の式で表せ.", cv(ok, bad), hints=[r"$\dfrac{dy}{dx}=\dfrac{\frac{dy}{dt}}{\frac{dx}{dt}}$.", rf"$\dfrac{{dx}}{{dt}}={dx}$, $\dfrac{{dy}}{{dt}}={dy}$."],
                   solution=[rf"$\dfrac{{dx}}{{dt}}={dx}$, $\dfrac{{dy}}{{dt}}={dy}$.", rf"割り算をして整理すると $\dfrac{{dy}}{{dx}}={ok[0]}$."], meta=dict(kind="pd", x=x, y=y), graph=pgraph(x, y, rg, t0))


# ------------------------------------------------------------
# 4. 媒介変数表示と微分法:標準
# ------------------------------------------------------------
def g_ptan(rng):
    if rng.random() < 0.3:
        a, b = rng.sample(range(1, 6), 2)
        m = tex_fr(F(b, a))
        M, W = co(F(b, a)) if b % a == 0 else m, tex_fr(F(a, b)) if a % b else co(a // b)
        B = co(b)
        ok = rf"y=-{M}x+{B}\sqrt2"
        bad = [(rf"y={M}x+{B}\sqrt2", "傾きの符号を確かめよう."), (rf"y=-{W}x+{B}\sqrt2", "傾きの分母と分子が逆になっていないか."), (rf"y=-{M}x+{b}", r"$t=\dfrac{\pi}{4}$ の点の座標を代入して確かめよう.")]
        return Problem("媒介変数で表された曲線の接線", "標準", rf"曲線 $x={co(a)}\cos t$, $y={B}\sin t$ の, $t=\dfrac{{\pi}}{{4}}$ の点における接線の方程式を求めよ.", [Choice(ok, True)] + [Choice(t, why=w) for t, w in bad],
                       hints=[rf"$\dfrac{{dy}}{{dx}}=-\dfrac{{{B}\cos t}}{{{co(a)}\sin t}}$.", r"$t=\dfrac{\pi}{4}$ の点の座標と, 傾きを求める."],
                       solution=[rf"$\dfrac{{dy}}{{dx}}=-\dfrac{{{B}\cos t}}{{{co(a)}\sin t}}$ より, 傾きは $-{m}$.", rf"点 $\left(\dfrac{{{a}}}{{\sqrt2}},\ \dfrac{{{b}}}{{\sqrt2}}\right)$ を通るので, ${ok}$."],
                       meta=dict(kind="ptan", x=f"{a}*cos(t)", y=f"{b}*sin(t)", t="PI/4"), graph=pgraph(f"{a}*cos(t)", f"{b}*sin(t)", (0, 6.28), 0.3))
    t = nz(rng, -2, 3)
    cx = [rng.randint(-3, 3), rng.randint(-2, 2), 1]
    cy = [rng.randint(-3, 3), rng.randint(-4, 4), rng.randint(-1, 1), 1]
    a, b, p, q = pv(cx, t), pv(cy, t), pv(pd(cx), t), pv(pd(cy), t)
    if p == 0 or q == 0 or abs(p) == abs(q):
        raise Retry
    m = q / p
    ok = through(m, a, b)
    if m.denominator > 3 or abs(ok[1]) > 30:
        raise Retry
    cands = [(through(1 / m, a, b), "傾きの分母と分子が逆になっていないか."), (through(q, a, b), r"傾きは $\dfrac{dy}{dt}$ ではなく $\dfrac{dy}{dx}$."), (through(m, t, b), "接点の $x$ 座標は $t$ の値ではない."), (through(-m, a, b), "傾きの符号を確かめよう."), ((m, ok[1] + 1), "計算を確かめよう.")]
    X, Y = poly_tex(cx, "t"), poly_tex(cy, "t")
    return Problem("媒介変数で表された曲線の接線", "標準", rf"曲線 $x={X}$, $y={Y}$ の, $t={t}$ の点における接線の方程式を求めよ.", pick(ok, cands, lambda v: line(*v)),
                   hints=[rf"$\dfrac{{dx}}{{dt}}={poly_tex(pd(cx), 't')}$, $\dfrac{{dy}}{{dt}}={poly_tex(pd(cy), 't')}$.", rf"$t={t}$ の点の座標と, 傾きを求める."],
                   solution=[rf"$t={t}$ のとき, 点は ${pt(tex_fr(a), tex_fr(b))}$, $\dfrac{{dx}}{{dt}}={tex_fr(p)}$, $\dfrac{{dy}}{{dt}}={tex_fr(q)}$ なので, 傾きは ${tex_fr(m)}$.", rf"よって, 接線は ${line(*ok)}$."],
                   meta=dict(kind="ptan", x=ext(cx), y=ext(cy), t=str(t)), graph=pgraph(ext(cx), ext(cy), (t - 1.5, t + 1.5), t - 1))


def g_phor(rng):
    k, a = rng.randint(1, 2), rng.randint(-4, 4)
    sw = rng.random() < 0.5                                  # x と y の式を入れかえる
    hor = rng.random() < 0.6                                 # x 軸に平行な接線か
    c3, c2 = [0, -3 * k * k, 0, 1], [a, 0, 1]
    P = [(k * k + a, -2 * k ** 3), (k * k + a, 2 * k ** 3)]   # 3次式の微分が 0 になる点(t = k, -k)。(2次式, 3次式)
    Q = [(a, 0)]                                             # 2次式の微分が 0 になる点(t = 0)
    X, Y = (c3, c2) if sw else (c2, c3)

    def fl(v):
        return tuple((y, x) for x, y in v) if sw else tuple(v)

    def tex(v):
        return ",\\ ".join(pt(*z) for z in v)
    ok, other = (fl(P), fl(Q)) if hor != sw else (fl(Q), fl(P))
    axis, n, d = ("x", r"\dfrac{dy}{dt}", r"\dfrac{dx}{dt}") if hor else ("y", r"\dfrac{dx}{dt}", r"\dfrac{dy}{dt}")
    ts = rf"\pm {k}" if len(ok) == 2 else "0"
    cands = [(other, rf"それは ${d}=0$ となる点. ${axis}$ 軸に平行になるのは ${n}=0$, ${d}\neq 0$ のとき."), ((ok[0],) if len(ok) == 2 else ((0, 0),), rf"$t={ts}$ のそれぞれの点を求めよう." if len(ok) == 2 else "$t=0$ を, $x$ と $y$ の両方の式に代入して座標を求めよう."), (((k, 0), (-k, 0)), "それは $t$ の値. $x$ と $y$ の式に代入して座標を求める."), (((a + 1, 1),), "座標の計算を確かめよう."), (((1, a + 2),), "座標の計算を確かめよう.")]
    return Problem("座標軸に平行な接線", "標準", rf"曲線 $x={poly_tex(X, 't')}$, $y={poly_tex(Y, 't')}$ の接線が ${axis}$ 軸に平行になる点の座標をすべて求めよ.", pick(ok, cands, tex),
                   hints=[rf"${axis}$ 軸に平行になるのは ${n}=0$, ${d}\neq 0$ のとき.", rf"$\dfrac{{dx}}{{dt}}={poly_tex(pd(X), 't')}$, $\dfrac{{dy}}{{dt}}={poly_tex(pd(Y), 't')}$."],
                   solution=[rf"${n}={poly_tex(pd(Y if hor else X), 't')}=0$ より $t={ts}$. このとき ${d}\neq 0$.", rf"もとの式に代入して, 点は ${tex(ok)}$."], meta=dict(kind="phor", x=X, y=Y, hor=hor), graph=pgraph(ext(X), ext(Y), (-2.2 * k, 2.2 * k), -1.6 * k))


# ------------------------------------------------------------
# 5. 速度と加速度
# ------------------------------------------------------------
def motion(rng):
    """t > 0 で運動の向きが2回変わる3次式(係数, p, q, 3 または 6)"""
    p, q = sorted(rng.sample(range(1, 6), 2))
    if (p + q) % 2:
        return [rng.randint(-3, 5), 6 * p * q, -3 * (p + q), 2], p, q, 6
    return [rng.randint(-3, 5), 3 * p * q, -3 * (p + q) // 2, 1], p, q, 3


def vgraph(c, hi, t0):
    return dict(kind="deriv", e=ex(c), d=ex(pd(c)), x=[0, hi], t=t0, var="t", note="青い曲線は座標 x, 橙の破線は速度 v のグラフ. 横軸は時刻 t.")


def g_vel(rng):
    c = [rng.randint(-4, 4), rng.randint(-9, 9), nz(rng, -5, 5), rng.choice([1, 1, 2, 0])]
    t = rng.randint(1, 3)
    v, a = pv(pd(c), t), pv(pd(pd(c)), t)
    tx = lambda z: rf"v={tex_fr(z[0])},\ \alpha={tex_fr(z[1])}"                       # noqa: E731
    cands = [((pv(c, t), v), "$t$ での座標と速度を答えていないか. 速度は1回, 加速度は2回微分する."), ((v, v / t), "加速度は速度を $t$ で割ったものではなく, 速度を $t$ で微分したもの."), ((a, v), "速度と加速度が逆になっていないか."), ((v, a + 1), "計算を確かめよう."), ((v + 1, a), "計算を確かめよう."), ((v - 2, a), "計算を確かめよう.")]
    return Problem("直線上の点の速度と加速度", "基本", rf"数直線上を動く点の, 時刻 $t$ における座標が $x={poly_tex(c, 't')}$ であるとき, $t={t}$ における速度 $v$ と加速度 $\alpha$ を求めよ.", pick((v, a), cands, tx),
                   hints=[r"$v=\dfrac{dx}{dt}$, $\alpha=\dfrac{dv}{dt}$.", rf"$v={poly_tex(pd(c), 't')}$."], solution=[rf"$v={poly_tex(pd(c), 't')}$, $\alpha={poly_tex(pd(pd(c)), 't')}$.", rf"$t={t}$ を代入して ${tx((v, a))}$."], meta=dict(kind="vel", x=ext(c), t=t), graph=vgraph(c, t + 2, t))


def g_turn(rng):
    c, p, q, s = motion(rng)
    m = F(p + q, 2)
    tx = lambda z: "t=" + ",\\ ".join(tex_fr(u) for u in z)                            # noqa: E731
    cands = [((m,), r"それは加速度が $0$ になる時刻. 速度の符号が変わる時刻を求める."), ((F(p),), "速度の符号が変わる時刻は, もう1つある."), ((F(q),), "速度の符号が変わる時刻は, もう1つある."), ((F(0), F(p)), "$v=0$ の解を確かめよう.")]
    return Problem("運動の向きが変わる時刻", "基本", rf"数直線上を動く点の, 時刻 $t$ $(t\geqq 0)$ における座標が $x={poly_tex(c, 't')}$ であるとき, 運動の向きが変わる時刻をすべて求めよ.", pick((F(p), F(q)), cands, tx),
                   hints=["運動の向きは, 速度の符号で決まる.", rf"$v={poly_tex(pd(c), 't')}$."], solution=[rf"$v={poly_tex(pd(c), 't')}={prod_tex(s, p, q).replace('x', 't')}$.", rf"$v$ の符号は $t={p}$ と $t={q}$ の前後で変わるので, 向きが変わるのは $t={p},\ {q}$."],
                   meta=dict(kind="turn", x=ext(c)), graph=vgraph(c, q + 1, max(p - 0.5, 0.5)))


def dec(v):
    """小数第2位までで終わる値を小数で書く"""
    return f"{float(v):.2f}".rstrip("0").rstrip(".") if not isinstance(v, str) else v


def g_throw(rng):
    T, s = rng.randint(2, 6), rng.randint(0, 2)
    if s >= T:
        raise Retry
    g = F(49, 10)
    v0, h0 = g * (T - s), g * T * s                          # x = h0 + v0 t - 4.9t^2 = -4.9(t - T)(t + s)
    c = [h0, v0, -g]
    X = (f"{dec(h0)}+" if h0 else "") + f"{dec(v0)}t-4.9t^2"
    where = "地面" if h0 == 0 else rf"高さ ${dec(h0)}\ \mathrm{{m}}$ のビルの屋上"
    st = rf"{where}から真上に投げ上げた物体の, $t$ 秒後の高さが $x={X}$ (m)であるとき, "
    tm = F(T - s, 2)
    if rng.random() < 0.5:
        v = pv(c, tm)
        q = "最高点の高さ(m)を求めよ. 答えは小数で表せ." if v.denominator <= 100 else ""
        cands = [(tm, "それは最高点に達する時刻. 高さを求めよう."), (v - h0 if h0 else 2 * v, "はじめの高さを忘れていないか." if h0 else "時刻を代入した計算を確かめよう."), (v0 * tm + h0, "$-4.9t^2$ の項を忘れていないか."), (v0, "それは初速度."), (v + g, "計算を確かめよう.")]
        sol, h, kind = [rf"$v=\dfrac{{dx}}{{dt}}={dec(v0)}-9.8t=0$ より $t={dec(tm)}$.", rf"このとき $x={dec(v)}$ で, 最も高い."], "最高点では速度が $0$ になる.", "peak"
    else:
        v = v0 - 2 * g * T
        q = "地面に落ちる瞬間の速度(m/s)を求めよ."
        cands = [(-v, "速度は向きをもつ. 下向きなので負になる."), (F(0), "地面に触れる直前の速度を求める."), (-v0 if h0 else v - 2 * g, "屋上の高さを通るときではなく, 地面に落ちるときの速度." if h0 else "落ちる時刻を確かめよう."), (F(T), "それは地面に落ちる時刻."), (v + g, "計算を確かめよう.")]
        sol, h, kind = [rf"$x=0$ とすると $-4.9(t-{T}){'t' if s == 0 else f'(t+{s})'}=0$. $t>0$ より $t={T}$.", rf"$v={dec(v0)}-9.8t$ に代入して $v={dec(v)}$."], "地面に落ちるのは $x=0$ のとき.", "land"
    if F(v * 100).denominator > 1:
        raise Retry
    return Problem("投げ上げた物体の運動", "標準", st + q, pick(v, cands, dec), hints=[h, rf"$v={dec(v0)}-9.8t$."], solution=sol, meta=dict(kind=kind, x=f"{float(h0)}+{float(v0)}*t-4.9*t**2", v=v),
                   graph=dict(kind="deriv", e=f"{float(h0)}+{float(v0)}*x-4.9*x**2", d=f"{float(v0)}-9.8*x", x=[0, T], t=0.5, var="t", note="青い曲線は高さ x, 橙の破線は速度 v のグラフ. 横軸は時刻 t."))


def g_plane(rng):
    if rng.random() < 0.5:
        r, w = rng.randint(2, 5), rng.randint(2, 4)
        acc = rng.random() < 0.5
        x, y, W = f"{r}*cos({w}*t)", f"{r}*sin({w}*t)", kx(w).replace("x", "t")
        v = F(r * w * w if acc else r * w)
        st = rf"座標平面上を動く点の, 時刻 $t$ における座標が $x={r}\cos {W}$, $y={r}\sin {W}$ であるとき, {'加速度の大きさ' if acc else '速さ'}を求めよ."
        cands = [(F(r * w) if acc else F(r * w * w), "それは速さ. 加速度は, もう一度微分する." if acc else "それは加速度の大きさ. 速さは1回だけ微分する."), (F(w * w) if acc else F(w), "半径もかかる."), (F(r), "それは円の半径."), (v * v, "2乗の和の平方根をとる."), (v + 1, "計算を確かめよう.")]
        sol = [rf"$\vec v=(-{r * w}\sin {W},\ {r * w}\cos {W})$" + (rf", $\vec\alpha=(-{r * w * w}\cos {W},\ -{r * w * w}\sin {W})$." if acc else "."), rf"$\cos^2{W}+\sin^2{W}=1$ より, {'加速度の大きさ' if acc else '速さ'}は ${tex_fr(v)}$ (一定)."]
        h, t, g = r"$\cos^2\theta+\sin^2\theta=1$ を使う.", "0.7", pgraph(x, y, (0, 6.28 / w), 0.3, vec=True)
        n = 2 if acc else 1
    else:
        a, b, c = rng.choice([(3, 4, 5), (4, 3, 5), (6, 8, 10), (8, 6, 10), (5, 12, 13), (12, 5, 13)])
        t = rng.randint(1, 3)
        up = rng.choice([1, -1])
        b0 = up * b + 2 * t                                  # y' = b0 - 2t
        if b0 <= 0:
            raise Retry
        x, y, n, v = f"{a}*t", f"{b0}*t-t**2", 1, F(c)
        st = rf"座標平面上を動く点の, 時刻 $t$ における座標が $x={a}t$, $y={'' if b0 == 1 else b0}t-t^2$ であるとき, $t={t}$ における速さを求めよ."
        cands = [(F(a + b), "大きさは, 成分の2乗の和の平方根."), (F(up * b), r"それは $\dfrac{dy}{dt}$ の値. 横向きの速度も考える."), (F(c * c), "平方根をとるのを忘れていないか."), (F(a), r"それは $\dfrac{dx}{dt}$ の値. 縦向きの速度も考える.")]
        sol = [rf"$\vec v=({a},\ {b0}-2t)$. $t={t}$ のとき $\vec v=({a},\ {up * b})$.", rf"$|\vec v|=\sqrt{{{a * a}+{b * b}}}={c}$."]
        h, g, t = rf"$\vec v=\left(\dfrac{{dx}}{{dt}},\ \dfrac{{dy}}{{dt}}\right)=({a},\ {b0}-2t)$.", pgraph(x, y, (0, max(b0, t + 1)), 0.5, vec=True), str(t)
    return Problem("平面上を動く点の速さ", "補足", st, pick(v, cands), hints=[r"$|\vec v|=\sqrt{\left(\dfrac{dx}{dt}\right)^2+\left(\dfrac{dy}{dt}\right)^2}$. " + ("加速度も, 成分をそれぞれ微分して同じように計算する." if n == 2 else ""), h], solution=sol, meta=dict(kind="speed", x=x, y=y, t=t, n=n), graph=g)


def g_rate(rng):
    kind = rng.choice(["circle", "sphere", "surf", "ladder"])
    k, r = rng.randint(1, 4), rng.randint(2, 6)
    P = lambda v: v if isinstance(v, str) else (r"\pi" if v == 1 else tex_fr(v) + r"\pi")     # noqa: E731
    if kind == "ladder":
        x, y, L = rng.choice([(3, 4, 5), (6, 8, 10), (5, 12, 13), (4, 3, 5), (8, 6, 10)])
        v = F(x * k, y)
        u = F(k)
        st = rf"長さ ${L}\ \mathrm{{m}}$ のはしごが壁に立てかけてある. 下の端を毎秒 ${k}\ \mathrm{{m}}$ の速さで壁から離すとき, 下の端が壁から ${x}\ \mathrm{{m}}$ のところにある瞬間の, 上の端が下がる速さ(m/s)を求めよ."
        cands = [(F(y * k, x), "分母と分子が逆になっていないか."), (u, "上の端と下の端の速さは, 等しいとは限らない."), (F(x * k, L), rf"高さは, はしごの長さ ${L}$ ではなく $\sqrt{{{L}^2-{x}^2}}$."), (F(y * k, L), "関係式を $t$ で微分して求めよう.")]
        sol = [rf"壁からの距離を $x$, 高さを $y$ とすると $x^2+y^2={L * L}$. $t$ で微分して $2x\dfrac{{dx}}{{dt}}+2y\dfrac{{dy}}{{dt}}=0$.", rf"$x={x}$ のとき $y={y}$ なので $\dfrac{{dy}}{{dt}}=-\dfrac{{{x}}}{{{y}}}\cdot {k}=-{tex_fr(v)}$. 下がる速さは毎秒 ${tex_fr(v)}\ \mathrm{{m}}$."]
        return Problem("いろいろな量の変化率", "標準", st, pick(v, cands), hints=["壁からの距離と高さの関係式を作る.", "関係式の両辺を $t$ で微分してから, 値を代入する."], solution=sol, meta=dict(kind="rate", q=f"-sqrt({L * L}-x**2)", r=x, k=k, v=v),
                       graph=dict(kind="deriv", e=f"sqrt({L * L}-x**2)", d=f"-x/sqrt({L * L}-x**2)", x=[0, L * 0.98], t=x, note="青い曲線は, 下の端の位置 x と上の端の高さ y の関係. 接線の傾きが dy/dx で, これに dx/dt をかけると dy/dt になる."))
    name, unit, q, n, tx, cf = {"circle": ("円の半径", r"cm^2/s", "面積", 2, r"S=\pi r^2", F(1)), "sphere": ("球の半径", r"cm^3/s", "体積", 3, r"V=\dfrac43\pi r^3", F(4, 3)), "surf": ("球の半径", r"cm^2/s", "表面積", 2, r"S=4\pi r^2", F(4))}[kind]
    v = cf * n * r ** (n - 1) * k
    st = rf"{name}が毎秒 ${k}\ \mathrm{{cm}}$ の割合で大きくなるとき, 半径が ${r}\ \mathrm{{cm}}$ になった瞬間の, {q}の変化率($\mathrm{{{unit}}}$)を求めよ."
    S = tx[0]
    cands = [(cf * n * r ** (n - 1) if k > 1 else cf * r ** n, rf"$\dfrac{{dr}}{{dt}}={k}$ をかけ忘れていないか." if k > 1 else f"それは{q}の値. $t$ で微分する."), (cf * r ** n * k if k > 1 else cf * n * r ** n, f"${S}$ を $r$ で微分する計算を確かめよう."), (cf * n * r ** (n - 1) * k * k if k > 1 else v * 2, rf"$\dfrac{{dr}}{{dt}}$ をかけるのは1回だけ." if k > 1 else "係数を確かめよう."), (cf * n * k ** (n - 1) * r, "半径と, 半径の変化率を取りちがえていないか."), (v + 2, "計算を確かめよう.")]
    return Problem("いろいろな量の変化率", "標準", st, pick(v, cands, P), hints=[rf"${tx}$.", rf"$\dfrac{{d{S}}}{{dt}}=\dfrac{{d{S}}}{{dr}}\cdot\dfrac{{dr}}{{dt}}$."],
                   solution=[rf"$\dfrac{{d{S}}}{{dr}}={co(cf * n)}\pi {'r' if n == 2 else 'r^2'}$ なので $\dfrac{{d{S}}}{{dt}}={co(cf * n)}\pi {'r' if n == 2 else 'r^2'}\cdot\dfrac{{dr}}{{dt}}$.", rf"$r={r}$, $\dfrac{{dr}}{{dt}}={k}$ を代入して ${P(v)}$."],
                   meta=dict(kind="rate", q=f"{cf}*x**{n}", r=r, k=k, v=v), graph=dict(kind="deriv", e=f"{float(cf)}*PI*x**{n}", d=f"{float(cf * n)}*PI*x**{n - 1}", x=[0, r + 2], t=r, var="r", note=f"青い曲線は, 半径 r と{q}の関係. 接線の傾きに dr/dt をかけると, {q}の変化率になる."))


# ------------------------------------------------------------
# 6. 平均値の定理
# ------------------------------------------------------------
def mgraph(e, a, b, pad=None):
    w = (b - a) * 0.25
    return dict(kind="mvt", e=e, a=a, b=b, x=[a - w if pad is None else pad, b + w])


def g_mvt(rng):
    kind = rng.choice(["quad", "cube", "inv", "root", "log"])
    k = rng.randint(1, 3)
    if kind == "quad":
        c = [rng.randint(-4, 4), rng.randint(-5, 5), rng.choice([1, 1, 2, -1])]
        a = rng.randint(-3, 2)
        b = a + rng.randint(2, 5)
        m, v = (pv(c, b) - pv(c, a)) / (b - a), F(a + b, 2)
        f, d, e, A, B = poly_tex(c, "x"), poly_tex(pd(c), "x"), ex(c), str(a), str(b)
        ok, M, G = (tex_fr(v), v), tex_fr(m), mgraph(e, a, b)
        bad = [(tex_fr(m), "それは平均変化率. $f'(c)$ がこの値になる $c$ を求める.", m), (tex_fr(F(b - a, 2)), "$f'(c)$ の方程式を解いて確かめよう.", F(b - a, 2)), (tex_fr(-v), "方程式の符号を確かめよう.", -v), (tex_fr(v + F(1, 2)), "計算を確かめよう.", v + F(1, 2)), (tex_fr(v - 1), "計算を確かめよう.", v - 1)]
    elif kind == "cube":
        f, d, e, A, B, M = "x^3", "3x^2", "x**3", "0", str(3 * k), str(9 * k * k)
        K = co(k)
        ok, G = (rf"{K}\sqrt3", f"{k}*sqrt(3)"), mgraph(e, 0, 3 * k)
        bad = [(rf"\pm {K}\sqrt3", f"$0<c<{3 * k}$ を満たすものだけを答える.", "0"), (tex_fr(F(3 * k, 2)), "$c$ が中点になるのは2次関数のとき.", F(3 * k, 2)), (str(3 * k * k), "$3c^2=" + M + "$ を解く. 平方根を忘れていないか.", F(3 * k * k))]
    elif kind == "inv":
        a, b, v = rng.choice([(1, 4, 2), (1, 9, 3), (2, 8, 4), (4, 9, 6), (3, 12, 6), (1, 16, 4)])
        f, d, e, A, B, M = r"\dfrac1x", r"-\dfrac{1}{x^2}", "1/x", str(a), str(b), tex_fr(F(-1, a * b))
        ok, G = (str(v), F(v)), mgraph(e, a, b, a * 0.6)
        bad = [(rf"\pm {v}", rf"${a}<c<{b}$ を満たすものだけを答える.", "0"), (tex_fr(F(a + b, 2)), "$c$ が中点になるのは2次関数のとき.", F(a + b, 2)), (str(v * v), "$c^2=" + str(v * v) + "$ を解く. 平方根を忘れていないか.", F(v * v))]
    elif kind == "root":
        p, q = sorted(rng.sample(range(0, 6), 2))
        a, b, v = p * p, q * q, F((p + q) ** 2, 4)
        f, d, e, A, B, M = r"\sqrt x", r"\dfrac{1}{2\sqrt x}", "sqrt(x)", str(a), str(b), tex_fr(F(1, p + q))
        ok, G = (tex_fr(v), v), mgraph(e, a, b, 0 if a == 0 else a * 0.5)
        bad = [(tex_fr(F(p + q, 2)), r"それは $\sqrt c$ の値. 2乗する.", F(p + q, 2)), (tex_fr(F(a + b, 2)), "$c$ が中点になるのは2次関数のとき.", F(a + b, 2)), (tex_fr(F((p + q) ** 2)), r"$\dfrac{1}{2\sqrt c}$ の $2$ を忘れていないか.", F((p + q) ** 2)), (tex_fr(v + 1), "計算を確かめよう.", v + 1)]
    else:
        n = rng.choice([1, 2])
        f, d, e, A, B = r"\log x", r"\dfrac1x", "log(x)", "1", "e" if n == 1 else "e^2"
        b = 2.718281828459045 ** n
        M = rf"\dfrac{{{n}}}{{{B}-1}}"
        ok = ("e-1", "exp(1)-1") if n == 1 else (r"\dfrac{e^2-1}{2}", "(exp(2)-1)/2")
        G = mgraph(e, 1, b, 0.5)
        bad = [(M, "それは平均変化率. $f'(c)$ がこの値になる $c$ を求める.", f"{n}/(exp({n})-1)"), (rf"\dfrac{{{B}+1}}{{2}}", "$c$ が中点になるのは2次関数のとき.", f"(exp({n})+1)/2"), (r"\log 2" if n == 1 else "e^2-1", r"$\dfrac1c=" + M + "$ を解く.", "log(2)" if n == 1 else "exp(2)-1")]
    seen, use = {ok[0]}, []
    for z in bad:
        if z[0] not in seen:
            seen.add(z[0])
            use.append(z)
    if len(use) < 3:
        raise Retry
    return Problem("平均値の定理の c", "基本", rf"関数 $f(x)={f}$ について, 区間 ${A}\leqq x\leqq {B}$ で平均値の定理を満たす $c$ の値を求めよ.", cv(ok, use), hints=[r"$\dfrac{f(b)-f(a)}{b-a}$ を計算する.", rf"$f'(x)={d}$."],
                   solution=[rf"平均変化率は ${M}$.", rf"$f'(c)={M}$ を ${A}<c<{B}$ の範囲で解いて $c={ok[0]}$."], meta=dict(kind="mvt", f=e, a=A.replace("^", "**"), b=B.replace("^", "**")), graph=G)


def g_rolle(rng):
    k = rng.randint(1, 4)
    K = k * k
    bad = rng.choice([(f"|x|{'' if k == 1 else f'-{k}'}", rf"-{k}\leqq x\leqq {k}", "$x=0$ で微分可能でない", f"Abs(x)-{0 if k == 1 else k}", -k, k), (rf"\dfrac{{1}}{{x^2}}", rf"-{k}\leqq x\leqq {k}", "$x=0$ で連続でない(定義されない)", "1/x**2", -k, k),
                      (r"\tan x", r"0\leqq x\leqq\pi", r"$x=\dfrac{\pi}{2}$ で連続でない(定義されない)", "tan(x)", 0, 3.141592653589793)])
    good = rng.sample([(f"x^2-{K}", rf"-{k}\leqq x\leqq {k}", f"x**2-{K}", -k, k), (f"x^3-{co(K)}x", rf"0\leqq x\leqq {k}", f"x**3-{K}*x", 0, k), (r"\sin x", r"0\leqq x\leqq\pi", "sin(x)", 0, 3.141592653589793), (r"\cos x", r"0\leqq x\leqq 2\pi", "cos(x)", 0, 6.283185307179586), (f"x^4-{co(2 * K)}x^2", rf"-{k}\leqq x\leqq {k}", f"x**4-{2 * K}*x**2", -k, k)], 3)
    tx = lambda f, i: rf"f(x)={f}\ \left({i}\right)"                                   # noqa: E731
    return Problem("ロルの定理の仮定", "基本", "次の関数と区間のうち, ロルの定理の仮定を**満たさない**ものを選べ.".replace("**", ""), [Choice(tx(bad[0], bad[1]), True, value=bad[3:])] + [Choice(tx(z[0], z[1]), why="この関数は区間で連続, 区間の内部で微分可能で, 両端の値も等しいので, 仮定を満たす.", value=z[2:]) for z in good],
                   hints=["ロルの定理の仮定は, 閉区間で連続, 開区間で微分可能, $f(a)=f(b)$ の3つ.", "グラフがとがる点や, 定義されない点がないかを調べる."], solution=[rf"$f(x)={bad[0]}$ は, {bad[2]}ので, 仮定を満たさない.", "実際, この区間の内部に $f'(c)=0$ となる $c$ はない."],
                   meta=dict(kind="rolle"), graph=dict(kind="trace", fs=[[bad[3], "f(x)"]], x=[bad[4], bad[5]], t=(bad[4] + bad[5]) / 2 + 0.5, y=[-5, 8]))


def g_theta(rng):
    kind = rng.choice(["quad", "inv", "root", "cube"])
    p = rng.randint(1, 3)
    q = p + rng.randint(1, 3)
    a, h = p * p, q * q - p * p
    if kind == "quad":
        c = [0, rng.randint(-3, 3), rng.choice([1, 2, 3])]
        a, h = rng.randint(0, 3), rng.randint(1, 4)
        f, e, v, d = poly_tex(c, "x"), ex(c), F(1, 2), poly_tex(pd(c), "x")
        mid = F(2 * a + h, 2)
        cands = [(mid, r"それは $c=a+\theta h$ の値. $\theta$ を求める."), (F(1, 3), "方程式を解いて確かめよう."), (F(h, 2), r"それは $\theta h$ の値."), (F(1, 4), "方程式を解いて確かめよう."), (F(1), r"$0<\theta<1$ である."), (F(2, 3), "方程式を解いて確かめよう.")]
        cc = mid
    elif kind == "inv":
        f, e, d, cc = r"\dfrac1x", "1/x", r"-\dfrac{1}{x^2}", F(p * q)
        v = (cc - a) / h
        cands = [(cc, r"それは $c=a+\theta h$ の値. $\theta$ を求める."), (F(1, 2), r"$\theta=\dfrac12$ になるのは2次関数のとき."), (1 - v, r"$\theta$ は, $a$ から測った割合."), (cc / (a + h), r"$a+\theta h=c$ を $\theta$ について解く."), (v / 2, "計算を確かめよう.")]
    elif kind == "root":
        f, e, d, cc = r"\sqrt x", "sqrt(x)", r"\dfrac{1}{2\sqrt x}", F((p + q) ** 2, 4)
        v = (cc - a) / h
        cands = [(cc, r"それは $c=a+\theta h$ の値. $\theta$ を求める."), (F(1, 2), r"$\theta=\dfrac12$ になるのは2次関数のとき."), (1 - v, r"$\theta$ は, $a$ から測った割合."), (cc / (a + h), r"$a+\theta h=c$ を $\theta$ について解く."), (v / 2, "計算を確かめよう.")]
    else:
        a, h = 0, rng.randint(1, 5)
        f, e, d, v, cc = "x^3", "x**3", "3x^2", r"\dfrac{1}{\sqrt3}", None
        cands = [(F(1, 2), r"$\theta=\dfrac12$ になるのは2次関数のとき."), (F(1, 3), r"$3\theta^2=1$ を解く. 平方根を忘れていないか."), (r"\pm\dfrac{1}{\sqrt3}", r"$0<\theta<1$ である.")]
    Cs = rf"{co(h) if h > 1 else ''}\dfrac{{1}}{{\sqrt3}}" if cc is None else tex_fr(cc)
    ok = pick(v, cands)
    return Problem("平均値の定理の θ", "標準", rf"$f(x)={f}$, $a={a}$, $h={h}$ のとき, $f(a+h)=f(a)+hf'(a+\theta h)$, $0<\theta<1$ を満たす $\theta$ の値を求めよ.", ok, hints=[rf"$a+\theta h=c$ とおくと, $\dfrac{{f({a + h})-f({a})}}{{{h}}}=f'(c)$.", rf"$f'(x)={d}$."],
                   solution=[rf"$c=a+\theta h$ とおいて $f'(c)=\dfrac{{f({a + h})-f({a})}}{{{h}}}$ を ${a}<c<{a + h}$ の範囲で解くと $c={Cs}$.", rf"${lin_tex([(h, chr(92) + 'theta ')], a).replace(' +', '+')}={Cs}$ より $\theta={v if isinstance(v, str) else tex_fr(v)}$."], meta=dict(kind="theta", f=e, a=a, h=h), graph=mgraph(e, a, a + h, 0 if kind == "cube" else (a * 0.5 if kind != "quad" else None)))


def g_mineq(rng):
    name, e, cond, d, lo, hi, L, H, why, lo2, hi2, L2, H2, w2, ab = rng.choice([
        (r"\log x", "log", "0<a<b", r"\dfrac1x", r"\dfrac1b", r"\dfrac1a", "1/b", "1/a", r"$\dfrac1x$ は減少する", r"\log a", r"\log b", "log(a)", "log(b)", "$f(c)$ ではなく $f'(c)$ の範囲を調べる.", (0.5, 3)),
        (r"e^x", "exp", "a<b", "e^x", "e^a", "e^b", "exp(a)", "exp(b)", "$e^x$ は増加する", "a", "b", "a", "b", "$c$ ではなく $f'(c)$ の範囲を調べる.", (-1, 1)),
        (r"\sqrt x", "sqrt", "0<a<b", r"\dfrac{1}{2\sqrt x}", r"\dfrac{1}{2\sqrt b}", r"\dfrac{1}{2\sqrt a}", "1/(2*sqrt(b))", "1/(2*sqrt(a))", r"$\dfrac{1}{2\sqrt x}$ は減少する", r"\dfrac{1}{\sqrt b}", r"\dfrac{1}{\sqrt a}", "1/sqrt(b)", "1/sqrt(a)", r"$(\sqrt x)'=\dfrac{1}{2\sqrt x}$ である.", (0.5, 4)),
        (r"\sin x", "sin", r"0<a<b<\dfrac{\pi}{2}", r"\cos x", r"\cos b", r"\cos a", "cos(b)", "cos(a)", r"$0<x<\dfrac{\pi}{2}$ で $\cos x$ は減少する", r"\sin a", r"\sin b", "sin(a)", "sin(b)", "$f(c)$ ではなく $f'(c)$ の範囲を調べる.", (0.3, 1.4)),
        (r"\tan^{-1}x", "atan", "0<a<b", r"\dfrac{1}{1+x^2}", r"\dfrac{1}{1+b^2}", r"\dfrac{1}{1+a^2}", "1/(1+b**2)", "1/(1+a**2)", r"$x>0$ で $\dfrac{1}{1+x^2}$ は減少する", r"\dfrac{1}{1+b}", r"\dfrac{1}{1+a}", "1/(1+b)", "1/(1+a)", r"$(\tan^{-1}x)'=\dfrac{1}{1+x^2}$ である.", (0.3, 3)),
    ])
    fa = (lambda v: {"log": rf"\log {v}", "exp": f"e^{v}", "sqrt": rf"\sqrt {v}", "sin": rf"\sin {v}", "atan": rf"\tan^{{-1}}{v}"}[e])
    Q = rf"\dfrac{{{fa('b')}-{fa('a')}}}{{b-a}}"
    t = lambda u, v: f"{u}<{Q}<{v}"                                                    # noqa: E731
    inc = e == "exp"
    bad = [(t(hi, lo), f"{why}ので, 大小が逆になる." if not inc else f"{why}ので, $f'(a)<f'(b)$.", (H, L)), (t(lo2, hi2), w2, (L2, H2)), (t("0", lo) if not inc else t("0", "e^a"), "$a<c<b$ から, $f'(c)$ の範囲を求めよう.", ("0", L))]
    return Problem("平均値の定理と不等式", "標準", rf"${cond}$ のとき, 関数 $f(x)={name}$ に平均値の定理を使って得られる不等式として正しいものを選べ.", cv((t(lo, hi), (L, H)), bad), hints=[rf"$f'(x)={d}$.", rf"${Q}=f'(c)$, $a<c<b$ となる $c$ がある."],
                   solution=[rf"平均値の定理より ${Q}=f'(c)$, $a<c<b$ となる $c$ がある.", rf"$f'(x)={d}$ で, {why}ので ${lo}<f'(c)<{hi}$."], meta=dict(kind="mineq", f=e), graph=mgraph(f"{e}(x)", ab[0], ab[1], ab[0] * 0.5 if ab[0] > 0 else None))


REGISTRY_PAR = [
    ProblemType("pm_elim", "媒介変数の消去", "基本", g_elim),
    ProblemType("pm_d", "媒介変数で表された関数の導関数", "基本", g_pd),
    ProblemType("pm_tan", "媒介変数で表された曲線の接線", "標準", g_ptan),
    ProblemType("pm_par", "座標軸に平行な接線", "標準", g_phor),
]
REGISTRY_VEL = [
    ProblemType("ve_val", "直線上の点の速度と加速度", "基本", g_vel),
    ProblemType("ve_turn", "運動の向きが変わる時刻", "基本", g_turn),
    ProblemType("ve_throw", "投げ上げた物体の運動", "標準", g_throw),
    ProblemType("ve_rate", "いろいろな量の変化率", "標準", g_rate),
    ProblemType("ve_plane", "平面上を動く点の速さ", "補足", g_plane),
]
REGISTRY_MVT = [
    ProblemType("mv_c", "平均値の定理の c", "基本", g_mvt),
    ProblemType("mv_rolle", "ロルの定理の仮定", "基本", g_rolle),
    ProblemType("mv_theta", "平均値の定理の θ", "標準", g_theta),
    ProblemType("mv_ineq", "平均値の定理と不等式", "標準", g_mineq),
]


def tab_par():
    render("param", REGISTRY_PAR, "媒介変数表示と微分法", IIA)


def tab_vel():
    render("velocity", REGISTRY_VEL, "速度と加速度", IIA)


def tab_mvt():
    render("mvt", REGISTRY_MVT, "平均値の定理", IIA)
