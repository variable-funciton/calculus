"""物理への応用の演習。題材は高専の物理でよく扱われるものだが, 問題文と数値は自作で, 教科書の問題は写していない

REGISTRY_PW (IIA 1章1節)  正弦波の式 / うなり / 定常波の式 / 定常波の節
REGISTRY_PF (IIA 2章2節)  位置エネルギーから力 / 安定なつりあい / 力学的エネルギー保存則
REGISTRY_PK (IIA 4章2節)  変わる力の仕事 / ばねを伸ばす仕事 / 広義積分と仕事 / 等温変化 / 断熱変化
REGISTRY_PA (IIIA 1章)    1次近似と変化の割合 / 2次までの近似
REGISTRY_PD (IIIA 4章1節) 終端速度 / 抵抗を受ける物体の速度 / 止まるまでの距離 / 高さと気圧
REGISTRY_PS (IIIA 4章2節) ばねの周期 / 単振動の初期条件 / 減衰の型 / 減衰振動
REGISTRY_PT (IIIB 2章1節) 変化の割合と全微分 / 位置エネルギーと保存力 / 動く物体の位置エネルギー
REGISTRY_PP (IIIB 2章2節) 波の速さ / 熱伝導方程式 / 波動方程式の解 / 臨界点
REGISTRY_PI (IV 3章2節)   長方形の板 / 円環の板 / 平行軸の定理 / 斜面を転がる物体 / 分布の積分 / 平均の速さの比
Choice.value は検算用の式。graph は worksheet.py。
"""
from fractions import Fraction

from topics.courses import IIA, IIIA, IIIB, IV
from topics.ex_core import ProblemType, Retry, lin_tex, render, tex_fr
from topics.ex_dbl1 import num
from topics.ex_ode1 import co1, field, mk, mon
from topics.ex_series1 import dec

F = Fraction
LO, HI = "基本", "標準"


def dn(v):
    """小数で表す数値の選択肢"""
    return dec(v), str(F(v))


def unit(z, u):
    """選択肢に単位をつける"""
    return rf"{z[0]}\ \mathrm{{{u}}}", z[1]


def units(bad, u):
    return [(unit(z, u), w) for z, w in bad]


def pit(c):
    """cπ"""
    c = F(c)
    n = "" if abs(c.numerator) == 1 else str(abs(c.numerator))
    s = rf"{n}\pi" if c.denominator == 1 else rf"\dfrac{{{n}\pi}}{{{c.denominator}}}"
    return ("-" if c < 0 else "") + s, f"({c})*pi"


def pis(c):
    """後に文字が続く cπ(命令の後に空白を入れる)"""
    t = pit(c)[0]
    return t + " " if t.endswith("i") else t


def vec(a, b):
    """平面のベクトル(検算では複素数で表す)"""
    return rf"({tex_fr(a)},\ {tex_fr(b)})", f"({F(a)})+({F(b)})*1j"


def trace(e, x, t, **k):
    return dict(kind="trace", fs=[[e, ""]], x=[float(z) for z in x], t=float(t), **k)


def ode2(fy, t, x, P):
    return dict(kind="ode2", fx="y", fy=fy, t=[float(z) for z in t], x=[float(z) for z in x], P=[float(z) for z in P])


def area(e, a, b):
    m = 0.08 * (b - a)
    return dict(kind="area", e=e, a=float(a), b=float(b), x=[float(a) - (m if a > 0 else 0), float(b) + m], area=False)


# ------------------------------------------------------------
# 数学IIA 1章: 波
# ------------------------------------------------------------
def g_read(rng):
    f, lam = rng.choice([5, 10, 20, 25, 40, 50]), rng.choice([F(1, 2), F(2, 5), F(4, 5), F(1, 5), 2, 4])
    A = rng.choice(["0.1", "0.2", "0.3", "0.5"])
    a, b = 2 * f, F(2) / lam
    s = rng.choice([1, -1])
    q = rng.choice(["速さ", "波長"])
    if q == "速さ":
        v, u = f * F(lam), "m/s"
        bad = [(dn(F(b) / a), "速さは $\\dfrac\\omega k$ で, 分子と分母が逆である."), (dn(a * b), "$\\omega$ と $k$ はかけずに, 割る."), (dn(f), "これは振動数である."), (dn(lam), "これは波長である."), (dn(v / 2), "$v=f\\lambda$ の値を確かめよう."), (dn(2 * v), "$v=f\\lambda$ の値を確かめよう.")]
    else:
        v, u = F(lam), "m"
        bad = [(dn(b), "$x$ の係数は $\\dfrac{2\\pi}{\\lambda}$ である."), (dn(v / 2), "$\\sin$ は, かっこの中が $2\\pi$ 変わるともとにもどる."), (dn(F(1) / f), "これは周期である."), (dn(2 * v), "かっこの中が $2\\pi$ 変わる $x$ の長さを求めよう."), (dn(f), "これは振動数である.")]
    tx = rf"{A}\sin({pis(a)}t{'-' if s > 0 else '+'}{pis(b)}x)" if F(b).denominator == 1 else None
    if tx is None:
        tx = rf"{A}\sin\left({pis(a)}t{'-' if s > 0 else '+'}{pis(b)}x\right)"
    return mk("正弦波の式", LO, f"$x$ 軸上を伝わる波が $y={tx}$ で表される. $x,\\ y$ の単位は m, $t$ の単位は秒である. この波の{q}を求めよ.", unit(dn(v), u), units(bad, u), ["$y=A\\sin(\\omega t\\mp kx)$ と比べる. 振動数は $f=\\dfrac{\\omega}{2\\pi}$, 波長は $\\lambda=\\dfrac{2\\pi}{k}$.", "速さは $v=f\\lambda=\\dfrac\\omega k$."],
              [f"$\\omega={pit(a)[0]}$ より $f={f}$, $k={pit(b)[0]}$ より $\\lambda={dec(lam)}$.", f"{q}は ${dec(v)}$ ({u})."], dict(f=f, lam=lam), trace(f"{A}*sin(-({s})*{float(b)}*{3.141592653589793}*x)", (0, 3 * float(lam)), float(lam), note="時刻 t = 0 での波の形. 同じ形がくり返される長さが波長である."))


def g_beat(rng):
    f0, t, m, hi = rng.choice([220, 256, 330, 440, 442, 512]), rng.choice([2, 4, 5]), rng.randint(3, 15), rng.choice([True, False])
    if m % t == 0 and rng.random() < 0.6 or m == t:
        raise Retry
    n = F(m, t)
    s = 1 if hi else -1
    v = f0 + s * n
    bad = [(dn(f0 - s * n), f"わからないほうの音は, ${f0}$ Hz より{'高い' if hi else '低い'}."), (dn(f0 + s * m), f"うなりの回数を, 1秒間あたりになおそう."), (dn(f0 + s * n / 2), "振幅 $|2\\cos\\{\\pi(f_2-f_1)t\\}|$ が最大になるのは, 1秒間に $|f_2-f_1|$ 回である."), (dn(f0 + 2 * s * n), "うなりの回数は, 振動数の差そのものである."), (dn(f0 + s * F(t, m) if (F(t, m) * 1000).denominator == 1 else f0 - s * m), "1秒間あたりの回数は, (回数)÷(時間)である.")]
    return mk("うなり", LO, f"振動数 ${f0}$ Hz の音さと, それより{'少し高い' if hi else '少し低い'}音の弦を同時に鳴らすと, ${t}$ 秒間に ${m}$ 回のうなりが聞こえた. 弦の音の振動数を求めよ.", unit(dn(v), "Hz"), units(bad, "Hz"), ["1秒間のうなりの回数は, 2つの振動数の差に等しい.", "$\\sin 2\\pi f_1t+\\sin 2\\pi f_2t=2\\cos\\{\\pi(f_2-f_1)t\\}\\sin\\{\\pi(f_1+f_2)t\\}$."],
              [f"1秒間のうなりの回数は $\\dfrac{{{m}}}{{{t}}}={dec(n)}$.", f"${f0}{'+' if hi else '-'}{dec(n)}={dec(v)}$ (Hz)."], dict(f0=f0), trace(f"2*Abs(cos(3.141592653589793*{float(n)}*x))", (0, t), 0.3, note="横軸は時刻(秒). 合成した波の振幅の変化. 山の数がうなりの回数である."))


def g_stand(rng):
    a, b = rng.choice([1, 2, 3, 4, 5]), rng.choice([1, 2, 3, 4])
    if a == b:
        raise Retry
    k = rng.choice(["ss", "sd", "cc", "cd"])
    at, bx = f"{co1(a)}t", f"{co1(b)}x"
    fn, op = ("sin" if k[0] == "s" else "cos"), ("+" if k[1] in "sc" and k != "sd" and k != "cd" else "-")
    C = {"ss": ("2", r"\cos", bx, r"\sin", at), "sd": ("-2", r"\sin", bx, r"\cos", at), "cc": ("2", r"\cos", bx, r"\cos", at), "cd": ("2", r"\sin", bx, r"\sin", at)}
    V = {"ss": f"2*cos({b}*x)*sin({a}*t)", "sd": f"-2*sin({b}*x)*cos({a}*t)", "cc": f"2*cos({b}*x)*cos({a}*t)", "cd": f"2*sin({b}*x)*sin({a}*t)"}
    z = {q: (f"{c[0]}{c[1]} {c[2]}{c[3]} {c[4]}", V[q]) for q, c in C.items()}
    s2 = (f"{'-' if k == 'sd' else ''}{C[k][1]} {bx}{C[k][3]} {at}", "(" + V[k] + ")/2")
    bad = [(z[q], "公式の $\\sin$ と $\\cos$ の組み合わせと, 符号を確かめよう.") for q in z if q != k] + [(s2, "係数の $2$ を忘れている.")]
    rng.shuffle(bad)
    t = rf"\{fn}({at}-{bx}){op}\{fn}({at}+{bx})"
    val = f"{fn}({a}*t-{b}*x){op}{fn}({a}*t+{b}*x)"
    f = {"ss": r"\sin\alpha+\sin\beta=2\sin\dfrac{\alpha+\beta}{2}\cos\dfrac{\alpha-\beta}{2}", "sd": r"\sin\alpha-\sin\beta=2\cos\dfrac{\alpha+\beta}{2}\sin\dfrac{\alpha-\beta}{2}",
         "cc": r"\cos\alpha+\cos\beta=2\cos\dfrac{\alpha+\beta}{2}\cos\dfrac{\alpha-\beta}{2}", "cd": r"\cos\alpha-\cos\beta=-2\sin\dfrac{\alpha+\beta}{2}\sin\dfrac{\alpha-\beta}{2}"}[k]
    return mk("定常波の式", HI, f"反対向きに進む2つの波を重ねた波 $y={t}$ を, $x$ の式と $t$ の式の積で表せ.", z[k], bad, [f"${f}$ を使う.", f"$\\alpha={at}-{bx},\\ \\beta={at}+{bx}$ とおくと $\\dfrac{{\\alpha+\\beta}}{{2}}={at},\\ \\dfrac{{\\alpha-\\beta}}{{2}}=-{bx}$."],
              [f"公式から $y={z[k][0]}$. $\\sin(-{bx})=-\\sin {bx}$, $\\cos(-{bx})=\\cos {bx}$ に注意する."], dict(f=val), trace(V[k].replace("*t)", "*0.7)"), (0, 6.5), 1, note="横軸は x. 時刻 t = 0.7 での波の形."))


def g_node(rng):
    k = rng.choice([1, 2, 3, 4, 5, 6])
    lam, q = F(2, k), rng.choice(["最も小さい", "間隔"])
    A = rng.choice([2, 4, 6])
    w = rng.choice([10, 20, 30])
    v = F(1, 2 * k) if q == "最も小さい" else F(1, k)
    bad = [(num(F(1, k)), "$\\cos$ が $0$ になるのは, かっこの中が $\\dfrac\\pi2$ のときである. これは節の間隔である."), (num(F(1, 2 * k)), "$\\cos\\theta=0$ となる $\\theta$ は $\\pi$ ごとに現れる."), (num(lam), "これは, もとの波の波長である."), (num(F(k, 2)), "分子と分母が逆である."), (num(F(1, 4 * k)), "$\\cos\\theta=0$ となる $\\theta$ を確かめよう."), (num(0), "$x=0$ では $\\cos 0=1$ で, 最も大きく振動する(腹).")]
    st = f"定常波 $y={A}\\cos {pis(k)}x\\sin {pis(w)}t$ の節(つねに $y=0$ となる点)について, " + ("$x>0$ の範囲で最も小さい $x$ 座標を求めよ." if q == "最も小さい" else "隣り合う節の間隔を求めよ.")
    return mk("定常波の節", HI, st, num(v), bad, ["節は, $t$ の値によらず $y=0$ となる点なので, $x$ の式の部分が $0$ になる.", "$\\cos\\theta=0$ の解は $\\theta=\\dfrac\\pi2+n\\pi$ ($n$ は整数)."],
              [f"$\\cos {pis(k)}x=0$ より ${pis(k)}x=\\dfrac\\pi2+n\\pi$, $x={tex_fr(F(1, 2 * k))}+{mon(F(1, k), 1, 'n')}$.", f"よって ${tex_fr(v)}$."], dict(k=k), trace(f"{A}*Abs(cos({k}*3.141592653589793*x))", (0, 2.2 * float(lam)), 0.05, note="横軸は x. 振幅の大きさ. 0 になる点が節である."))


# ------------------------------------------------------------
# 数学IIA 2章: 位置エネルギーと力
# ------------------------------------------------------------
def g_force(rng):
    k = rng.choice(["poly", "inv", "exp"])
    if k == "poly":
        a, b = rng.choice([1, 2, 3, -1, -2]), rng.choice([1, 2, 3, 4, -3, -5])
        U, e = lin_tex([(a, "x^3"), (b, "x^2")]), f"{a}*x**3+({b})*x**2"
        d = lin_tex([(3 * a, "x^2"), (2 * b, "x")])
        f, fv = lin_tex([(-3 * a, "x^2"), (-2 * b, "x")]), f"-({3 * a}*x**2+({2 * b})*x)"
        bad = [((d, f"{3 * a}*x**2+({2 * b})*x"), "$F=-\\dfrac{dU}{dx}$ の負の符号を忘れている."), ((lin_tex([(-a, "x^2"), (-b, "x")]), f"-({a}*x**2+({b})*x)"), "$x^n$ の導関数は $nx^{n-1}$ である."), ((lin_tex([(-3 * a, "x^2"), (2 * b, "x")]), f"-({3 * a}*x**2)+({2 * b})*x"), "すべての項の符号が変わる."), ((lin_tex([(-F(a, 4), "x^4"), (-F(b, 3), "x^3")]), f"-({a}*x**4/4+({b})*x**3/3)"), "積分ではなく, 微分する.")]
        xr = (-2.5, 2.5)
    elif k == "inv":
        a, b = rng.choice([1, 2, 3, 4]), rng.choice([2, 3, 5, 6])
        U, e = rf"\dfrac{{{a}}}{{x^2}}-\dfrac{{{b}}}{{x}}", f"{a}/x**2-{b}/x"
        W = lambda p, q, i, j: (rf"{'-' if p < 0 else ''}\dfrac{{{abs(p)}}}{{{i}}}{'-' if q < 0 else '+'}\dfrac{{{abs(q)}}}{{{j}}}", f"({p})/{i.replace('^', '**')}+({q})/{j.replace('^', '**')}")   # noqa: E731
        f, fv = W(2 * a, -b, "x^3", "x^2")
        bad = [(W(-2 * a, b, "x^3", "x^2"), "$F=-\\dfrac{dU}{dx}$ の負の符号を忘れている."), (W(2 * a, b, "x^3", "x^2"), "$-\\dfrac1x$ の導関数は $\\dfrac1{x^2}$ である."), (W(2 * a, -b, "x", "x^2"), "$x^{-2}$ の導関数は $-2x^{-3}$ である."), (W(a, -b, "x^3", "x^2"), "$x^{-2}$ の導関数は $-2x^{-3}$ である.")]
        xr = (0.3, 5)
    else:
        a, b = rng.choice([2, 3, 4, 5]), rng.choice([2, 3, 4])
        U, e = f"{a}e^{{-{b}x}}", f"{a}*exp(-{b}*x)"
        W = lambda p, E, s: (f"{p}e^{{{E}x}}", f"{p}*exp({s}*x)")                             # noqa: E731
        f, fv = W(a * b, f"-{b}", -b)
        bad = [(W(-a * b, f"-{b}", -b), "$F=-\\dfrac{dU}{dx}$ の負の符号を忘れている."), (W(a, f"-{b}", -b), "合成関数の微分法で, $-%d$ がかかる." % b), (W(a * b, f"{b}", b), "指数は変わらない."), (W(-a, f"-{b}", -b), "合成関数の微分法で, $-%d$ がかかる." % b)]
        xr = (-0.5, 2)
    return mk("位置エネルギーから力を求める", LO, f"直線上の位置 $x${' $(x>0)$' if k == 'inv' else ''} にある物体の位置エネルギーが $U={U}$ であるとき, 物体にはたらく力 $F=-\\dfrac{{dU}}{{dx}}$ を求めよ.", (f, fv), bad, ["$U$ を $x$ で微分して, 符号を変える."],
              [f"$\\dfrac{{dU}}{{dx}}$ の符号を変えて $F={f}$."], dict(U=e), dict(kind="deriv", e=e, d=f"-({fv})", x=[float(z) for z in xr], t=1.0, note="青は U, 橙の破線は U の導関数. 力 F は, 接線の傾きの符号を変えたものである.", **(dict(y=[-6, 8]) if k == "inv" else {})))


def g_stable(rng):
    p = rng.choice([-3, -2, -1, 0, 1, 2])
    q = p + rng.choice([2, 4])
    s = rng.choice([1, -1])
    c = [2 * s, -3 * (p + q) * s, 6 * p * q * s]
    U = lin_tex([(c[0], "x^3"), (c[1], "x^2"), (c[2], "x")])
    e = f"{c[0]}*x**3+({c[1]})*x**2+({c[2]})*x"
    v, w = (q, p) if s > 0 else (p, q)
    X = lambda z: ("x=" + num(z)[0], num(z)[1])                                              # noqa: E731
    bad = [(X(w), "そこでは $U$ が極大なので, 不安定である."), (X(F(p + q, 2)), "そこでは $U''=0$ である. $U'=0$ となる点を求めよう."), (X(-v), "因数分解の符号を確かめよう."), (X(-w), "因数分解の符号を確かめよう."), (X(v + 1), "$U'=0$ の解を確かめよう."), (X(w - 1), "$U'=0$ の解を確かめよう.")]
    fac = lambda r: "x" if r == 0 else f"(x{'-' if r > 0 else '+'}{abs(r)})"                 # noqa: E731
    return mk("安定なつりあいの位置", HI, f"直線上を動く物体の位置エネルギーが $U={U}$ であるとき, 安定なつりあいの位置を求めよ.", X(v), bad, ["つりあいの位置では $F=-U'(x)=0$.", "$U$ が極小なら安定, 極大なら不安定である."],
              [f"$U'={6 * s if p * q or True else ''}{fac(p)}{fac(q)}=0$ より $x={p},\\ {q}$.", f"$U''={lin_tex([(12 * s, 'x')], -6 * s * (p + q))}$ は $x={v}$ で正なので, $x={v}$ で $U$ は極小になり, 安定である."], dict(U=e), trace(e, (p - 1, q + 1), (p + q) / 2, note="U のグラフ. 谷底にあたる点をさがそう."))


def g_energy(rng):
    a, b, r = rng.choice([(5, 3, 4), (5, 4, 3), (10, 6, 8), (10, 8, 6), (13, 5, 12), (13, 12, 5)])
    w, m = rng.choice([2, 3, 4, 5, 10]), rng.choice([F(1, 2), 1, 2, F(1, 5), 4])
    k = m * w * w
    sc = F(1, 10) if a <= 10 else F(1, 10)
    A, B, v = a * sc, b * sc, w * r * sc
    bad = [(dn(w * A), "これは自然の長さの位置を通る速さである. $x$ でのばねの位置エネルギーも考えよう."), (dn(w * (A - B)), "エネルギーは伸びの2乗に比例する. $A^2-x^2$ を計算してから平方根をとる."), (dn(w * w * (A * A - B * B)), "これは $v^2$ である."), (dn(w * w * r * sc), "$\\dfrac km$ の平方根をとる."), (dn(v / 2), "計算を確かめよう."), (dn(r * sc), "$\\sqrt{\\dfrac km}$ をかける.")]
    return mk("力学的エネルギー保存則", HI, f"ばね定数 ${dec(k)}$ N/m のばねの先に質量 ${dec(m)}$ kg の物体をつけ, なめらかな水平面の上で, 自然の長さから ${dec(A)}$ m 伸ばして静かに放した. 伸びが ${dec(B)}$ m になったときの速さを求めよ.", unit(dn(v), "m/s"), units(bad, "m/s"), ["$\\dfrac12mv^2+\\dfrac12kx^2$ は一定である.", "放した瞬間の速さは $0$."],
              [f"$\\dfrac12\\cdot {dec(m)}v^2+\\dfrac12\\cdot {dec(k)}\\cdot {dec(B)}^2=\\dfrac12\\cdot {dec(k)}\\cdot {dec(A)}^2$.", f"$v^2={dec(F(k) / m)}({dec(A)}^2-{dec(B)}^2)={dec(v * v)}$ より $v={dec(v)}$ (m/s)."], dict(k=k, m=m, A=A, B=B), trace(f"{w}*sqrt(Abs({float(A * A)}-x**2))", (0, A), float(B) / 2, note="横軸は伸び x, 縦軸は速さ. x が小さいほど速い."))


# ------------------------------------------------------------
# 数学IIA 4章: 仕事
# ------------------------------------------------------------
def g_work(rng):
    a, b, c = rng.choice([0, 3, 6]), rng.choice([0, 2, 4, 6]), rng.choice([0, 0, 1, 5])
    p, q = rng.choice([0, 1, 2]), rng.choice([3, 4])
    if (a == 0) + (b == 0) + (c == 0) > 1:
        raise Retry
    f = lambda x: F(a) * x * x + b * x + c                                                    # noqa: E731
    P = lambda x: F(a, 3) * x ** 3 + F(b, 2) * x * x + c * x                                  # noqa: E731
    v = P(q) - P(p)
    tx = lin_tex([(a, "x^2"), (b, "x")], c)
    bad = [(num(f(q) * (q - p)), "力は一定ではない. 定積分で求めよう."), (num(f(q) - f(p)), "$F$ の値の差ではなく, 不定積分の値の差である."), (num((f(p) + f(q)) / 2 * (q - p)), "両端の平均を使えるのは, $F$ が1次式のときだけである."), (num(P(q)), f"下端 $x={p}$ での値を引こう."), (num(P(q) + P(p)), "下端での値は引く."), (num(v / (q - p)), "これは力の平均である."), (num(2 * v), "不定積分の係数を確かめよう."), (num(f(p) * (q - p)), "力は一定ではない. 定積分で求めよう.")]
    return mk("変わる力のする仕事", LO, f"直線上の位置 $x$ (m)にある物体に, 動く向きに力 $F={tx}$ (N)を加えて, $x={p}$ から $x={q}$ まで動かした. この力がした仕事を求めよ.", unit(num(v), "J"), units(bad, "J"), ["仕事は $\\displaystyle W=\\int_a^bF(x)\\,dx$."],
              [f"$\\displaystyle\\int_{{{p}}}^{{{q}}}({tx})\\,dx={tex_fr(v)}$ (J)."], dict(f=f"{a}*x**2+{b}*x+{c}", a=p, b=q), area(f"{a}*x**2+{b}*x+{c}", p, q))


def g_spring(rng):
    k = rng.choice([50, 100, 200, 400, 500])
    d = rng.choice([F(1, 10), F(1, 5), F(1, 20)])
    p, q = rng.choice([(1, 2), (1, 3), (2, 3), (2, 4), (1, 4), (3, 5)])
    p, q = F(p, 10), F(q, 10)
    W = lambda x: F(k, 2) * x * x                                                             # noqa: E731
    v = W(q) - W(p)
    bad = [(dn(W(q - p)), "途中から伸ばすときは, 力がはじめから大きい. 積分の下端に注意しよう."), (dn(W(q)), "これは自然の長さから伸ばすときの仕事である."), (dn(2 * v), "$\\displaystyle\\int kx\\,dx=\\dfrac12kx^2$ である."), (dn(k * q * (q - p)), "力は一定ではない."), (dn(W(q) + W(p)), "下端での値は引く."), (dn(k * (q - p)), "これは力の差である.")]
    return mk("ばねを伸ばす仕事", HI, f"${dec(k * d)}$ N の力で ${dec(d)}$ m 伸びるばねがある. 自然の長さから ${dec(p)}$ m 伸びた状態から, ${dec(q)}$ m 伸びた状態まで伸ばすのに必要な仕事を求めよ.", unit(dn(v), "J"), units(bad, "J"), ["ばね定数は $k=\\dfrac{(力)}{(伸び)}$.".replace("(力)", r"\text{力}").replace("(伸び)", r"\text{伸び}"), "伸びが $x$ のときの力は $kx$."],
              [f"$k=\\dfrac{{{dec(k * d)}}}{{{dec(d)}}}={k}$ (N/m).", f"$\\displaystyle\\int_{{{dec(p)}}}^{{{dec(q)}}}{k}x\\,dx={dec(F(k, 2))}({dec(q)}^2-{dec(p)}^2)={dec(v)}$ (J)."], dict(f=f"{k}*x", a=p, b=q), area(f"{k}*x", p, q))


def g_inf(rng):
    n, a, c = rng.choice([2, 2, 3]), rng.choice([2, 3, 4, 5, 10]), rng.choice([12, 20, 24, 30, 36, 60, 100])
    v = F(c, (n - 1) * a ** (n - 1))
    bad = [(num(F(c, a ** n)), "これは $x=%d$ での力の大きさである." % a), (num(F(c, a ** (n - 1)) if n == 3 else F(c, 2 * a)), "不定積分の係数を確かめよう."), (num(c * a if n == 2 else F(2 * c, a * a)), "不定積分 $\\displaystyle\\int x^{-%d}dx$ を確かめよう." % n), ((r"\infty\ (\text{有限でない})", "99991"), "$b\\to\\infty$ のとき $\\dfrac{1}{b%s}\\to 0$ なので, 有限の値になる." % ("" if n == 2 else "^2")), (num(F(c, a + 1)), "不定積分を確かめよう.")]
    G = f"{-c}/({n - 1}*x**{n - 1})"
    ok, bd = unit(num(v), "J"), [((z if z[1] == "99991" else unit(z, "J")), w) for z, w in bad]
    return mk("無限に遠くまで動かす仕事", HI, f"原点に向かう大きさ $\\dfrac{{{c}}}{{x^{n}}}$ (N)の引力がはたらく物体を, $x={a}$ (m)の位置から, 引力に逆らって限りなく遠くまで動かす. 必要な仕事を求めよ.", ok, bd, [f"$\\displaystyle\\int_{{{a}}}^\\infty\\dfrac{{{c}}}{{x^{n}}}\\,dx=\\lim_{{b\\to\\infty}}\\int_{{{a}}}^b\\dfrac{{{c}}}{{x^{n}}}\\,dx$ を計算する."],
              [f"$\\displaystyle\\lim_{{b\\to\\infty}}\\left[-\\dfrac{{{c if n == 2 or c % 2 else c // 2}}}{{{'x' if n == 2 else 'x^2'}}}\\right]_{{{a}}}^b={tex_fr(v)}$ (J)."], dict(f=f"{c}/x**{n}", a=a, b="inf"), dict(kind="impr", e=f"{c}/x**{n}", F=G, side="inf", a=float(a), b=None, view=[0, 6 * a], note=""))


def g_iso(rng):
    K, a, r = rng.choice([2, 3, 4, 5, 6, 8, 10, 12]), rng.choice([1, 2, 3, 4]), rng.choice([2, 3, 5])
    b = a * r
    L = lambda c, q: (f"{co1(c)}\\log {q}", f"{c}*log({q})")                                  # noqa: E731
    bad = [(L(K, b) if a > 1 else L(2 * K, r), "下端での値も考えよう. $\\log b-\\log a=\\log\\dfrac ba$ である." if a > 1 else "係数を確かめよう."), (num(K * F(b - a, a)), "圧力は一定ではない."), (num(F(K, a) - F(K, b)), "これは圧力の差である."), (L(-K, r), "膨張するとき, 気体は正の仕事をする."), (L(K, b - a) if b - a > 1 else L(K, b + a), "$\\log b-\\log a$ は $\\log(b-a)$ ではない."), (num(K * (b - a)), "$\\dfrac1V$ の不定積分は $\\log V$ である.")]
    return mk("等温変化で気体がする仕事", LO, f"温度を一定に保つと, 気体の圧力 $p$ と体積 $V$ の間に $pV={K}$ が成り立った. 体積が ${a}$ から ${b}$ まで膨張する間に, 気体がする仕事を求めよ.", L(K, r), bad, ["$\\displaystyle W=\\int_{V_1}^{V_2}p\\,dV$.", f"$p=\\dfrac{{{K}}}{{V}}$."],
              [f"$\\displaystyle\\int_{{{a}}}^{{{b}}}\\dfrac{{{K}}}{{V}}\\,dV={co1(K)}(\\log {b}-\\log {a})={L(K, r)[0]}$." if a > 1 else f"$\\displaystyle\\int_1^{{{b}}}\\dfrac{{{K}}}{{V}}\\,dV={L(K, r)[0]}$."], dict(f=f"{K}/x", a=a, b=b), area(f"{K}/x", a, b))


def g_adi(rng):
    p, q, V, g = rng.choice([(5, 3, 8, 4), (7, 5, 32, 4), (4, 3, 8, 2), (4, 3, 27, 3), (5, 3, 27, 9)])        # γ = p/q, V^{γ-1} = g
    d = F(p, q) - 1
    K = rng.choice([z for z in (2, 4, 6, 8, 12, 16, 18, 24, 36)])
    v = K / d * (1 - F(1, g))
    if v.denominator > 4:
        raise Retry
    gm = f"\\frac{{{p}}}{{{q}}}"
    bad = [(num(K / d * (1 + F(1, g))), "下端での値は引く."), (num(K * (1 - F(1, g))), f"$V^{{-{gm}}}$ の不定積分は $\\dfrac{{1}}{{1-\\gamma}}V^{{1-\\gamma}}$ である."), (num(-v), "膨張するとき, 気体は正の仕事をする."), (num(K / d), f"上端 $V={V}$ での値も考えよう."), ((f"{co1(K)}\\log {V}", f"{K}*log({V})"), "これは等温変化 $pV=$ 一定 の場合である."), (num(K * d * (1 - F(1, g))), "不定積分の係数を確かめよう.")]
    return mk("断熱変化で気体がする仕事", HI, f"熱の出入りがないようにして気体を膨張させると, 圧力 $p$ と体積 $V$ の間に $pV^{{{gm}}}={K}$ が成り立った. 体積が $1$ から ${V}$ まで膨張する間に, 気体がする仕事を求めよ.", num(v), bad, [f"$p={K}V^{{-{gm}}}$ を積分する.", f"${V}^{{\\frac{{{p - q}}}{{{q}}}}}={g}$."],
              [f"$\\displaystyle\\int_1^{{{V}}}{K}V^{{-{gm}}}\\,dV=\\left[-{tex_fr(K / d)}V^{{-\\frac{{{p - q}}}{{{q}}}}}\\right]_1^{{{V}}}={tex_fr(K / d)}\\left(1-\\dfrac1{g}\\right)={tex_fr(v)}$."], dict(f=f"{K}*x**(-{p}/{q})", a=1, b=V), area(f"{K}*x**(-{p}/{q})", 1, V))


# ------------------------------------------------------------
# 数学IIIA 1章: 近似
# ------------------------------------------------------------
REL = [  # 説明, 式, 量, 変える量, 指数
    ("長さ $l$ の単振り子の周期は", r"T=2\pi\sqrt{\dfrac lg}", "周期", "長さ $l$", F(1, 2)),
    ("ばね定数 $k$ のばねにつけた質量 $m$ のおもりの周期は", r"T=2\pi\sqrt{\dfrac mk}", "周期", "ばね定数 $k$", F(-1, 2)),
    ("地球の中心から距離 $r$ にある物体にはたらく万有引力の大きさは", r"F=\dfrac{GMm}{r^2}", "万有引力", "距離 $r$", F(-2)),
    ("地球の中心から距離 $r$ の円軌道を回る人工衛星の速さは", r"v=\sqrt{\dfrac{GM}{r}}", "速さ", "距離 $r$", F(-1, 2)),
    ("地球の中心から距離 $r$ の円軌道を回る人工衛星の周期は", r"T=2\pi\sqrt{\dfrac{r^3}{GM}}", "周期", "距離 $r$", F(3, 2)),
    ("質量 $m$, 速さ $v$ の物体の運動エネルギーは", r"K=\dfrac12mv^2", "運動エネルギー", "速さ $v$", F(2)),
]


def g_rel(rng):
    s, f, q, x, n = rng.choice(REL)
    p = rng.choice([1, 2, 3, 4]) * rng.choice([1, 1, -1])
    v = n * p
    D = lambda z: (rf"\text{{約 }}{dec(abs(z))}\ \text{{%{'増える' if z > 0 else '減る'}}}".replace("%増", r"\%増").replace("%減", r"\%減"), str(F(z)))      # noqa: E731
    bad = [(D(-v), "増えるか減るか, 式から考えよう."), (D(v / 2), f"$(1+x)^a\\fallingdotseq 1+ax$ の $a$ を確かめよう."), (D(2 * v), "$(1+x)^a\\fallingdotseq 1+ax$ の $a$ を確かめよう."), (D(F(p) if n != 1 else 3 * p), f"${x.split('$')[1]}$ に比例するわけではない."), (D(-2 * v), "$(1+x)^a\\fallingdotseq 1+ax$ の $a$ を確かめよう.")]
    sg = f"{'大きく' if p > 0 else '小さく'}"
    r = F(p, 100)
    return mk("1次近似と変化の割合", LO, f"{s} ${f}$ である. {x} が ${abs(p)}$ %{sg}なると, {q}は約何%変わるか. 1次近似 $(1+x)^a\\fallingdotseq 1+ax$ を用いて求めよ. ただし, ほかの量は変わらないとする.", D(v), bad, [f"{x} の何乗に比例するかを読みとる.", f"もとの値との比は $(1{'+' if p > 0 else '-'}{dec(abs(r))})^a$."],
              [f"{x} の ${tex_fr(n)}$ 乗に比例するので, 比は $(1{'+' if p > 0 else '-'}{dec(abs(r))})^{{{tex_fr(n).replace('dfrac', 'frac')}}}\\fallingdotseq 1{'+' if v > 0 else '-'}{dec(abs(v) / 100)}$.", f"約 ${dec(abs(v))}$ %{'増える' if v > 0 else '減る'}."], dict(n=n, p=p), dict(kind="taylor", e=f"(1+x)**({n})", c=[1.0, float(n)], a=0.0, x=[-0.5, 0.8], R=1.0))


def g_quad(rng):
    k = rng.choice(["pend", "drag", "rel", "cat"])
    if k == "pend":
        l = rng.choice([1, 2, 3, 4, 6])                                                       # noqa: E741
        st = f"長さ ${l}$ m の単振り子を角 $x$ (ラジアン)だけ振らせると, おもりは最も低い位置から $h={co1(l)}(1-\\cos x)$ (m)だけ高くなる."
        q, e, c = "$h$", f"{l}*(1-cos(x))", [0, 0, F(l, 2)]
        h = "$\\cos x=1-\\dfrac{x^2}{2!}+\\cdots$"
        B = [([0, 0, l], "$\\cos x$ の展開の係数は $\\dfrac1{2!}$ である."), ([0, l, 0], "$\\cos x$ の展開に $x$ の項はない."), ([0, 0, F(-l, 2)], "符号を確かめよう."), ([l, 0, F(-l, 2)], "$1$ から $\\cos x$ を引く."), ([0, 0, F(l, 6)], "$\\cos x$ の展開の係数は $\\dfrac1{2!}$ である.")]
    elif k == "drag":
        g = rng.choice([F(1, 5), F(1, 2), 2])
        v = F(10) / g
        st = f"速度に比例する抵抗を受けながら落下する物体の, $x$ 秒後の速さは $v={co1(v)}(1-e^{{-{dec(g) if g != 1 else ''}x}})$ (m/s)である."
        q, e, c = "$v$", f"{float(v)}*(1-exp(-{float(g)}*x))", [0, 10, -5 * g]
        h = "$e^{-ax}=1-ax+\\dfrac{a^2x^2}{2!}-\\cdots$"
        B = [([0, 10, 5 * g], "符号を確かめよう."), ([0, 10, -10 * g], "$2!$ で割るのを忘れている."), ([v, -10, 5 * g], "$1$ から $e^{-ax}$ を引く."), ([0, v, -v / 2], "$x$ の係数 $a$ も展開に含めよう."), ([0, -10, 5 * g], "$1$ から $e^{-ax}$ を引く.")]
    elif k == "rel":
        m = rng.choice([1, 2, 4, 8])
        st = f"相対性理論では, 光の速さの $x$ 倍の速さで動く物体のエネルギーは, $\\dfrac{{{m}}}{{\\sqrt{{1-x^2}}}}$ に比例する."
        q, e, c = "この式", f"{m}/sqrt(1-x**2)", [m, 0, F(m, 2)]
        h = "$(1+t)^a\\fallingdotseq 1+at$ で $a=-\\dfrac12,\\ t=-x^2$ とする"
        B = [([m, 0, F(-m, 2)], "$-\\dfrac12$ と $-x^2$ の積の符号を確かめよう."), ([m, 0, m], "$(1+t)^a\\fallingdotseq 1+at$ の $a$ は $-\\dfrac12$ である."), ([m, F(m, 2), 0], "$t=-x^2$ を代入する."), ([m, 0, F(1, 2) if m > 1 else 2], "全体を %d 倍するのを忘れている." % m if m > 1 else "係数を確かめよう."), ([0, 0, F(m, 2)], "$1$ の項も残る.")]
    else:
        a = rng.choice([1, 2, 3, 4])
        k2 = "" if a == 2 else tex_fr(F(a, 2)) if a % 2 else str(a // 2)
        st = f"つり下げたひもの形は $y={k2}\\left(e^{{\\frac{{x}}{{{a}}}}}+e^{{-\\frac{{x}}{{{a}}}}}\\right)$ で表される." if a > 1 else "つり下げたひもの形は $y=\\dfrac12(e^x+e^{-x})$ で表される."
        q, e, c = "$y$", f"{a}/2*(exp(x/{a})+exp(-x/{a}))", [a, 0, F(1, 2 * a)]
        h = "$e^x=1+x+\\dfrac{x^2}{2!}+\\cdots$"
        B = [([a, 0, F(1, a)], "$2!$ で割るのを忘れている."), ([a, 1, F(1, 2 * a)], "$x$ の項は打ち消しあう."), ([a, 0, F(-1, 2 * a)], "符号を確かめよう."), ([a, 0, F(a, 2) if a > 1 else 3], "$\\dfrac{x}{%d}$ を2乗するのを忘れている." % a if a > 1 else "係数を確かめよう."), ([0, 0, F(1, 2 * a)], "定数項を確かめよう.")]
    P = lambda z: (lin_tex([(F(z[2]), "x^2"), (F(z[1]), "x")]) if z[0] == 0 else tex_fr(z[0]) + "".join(("+" if u > 0 else "") + lin_tex([(F(u), t)]) for u, t in ((z[1], "x"), (z[2], "x^2")) if u), f"{F(z[0])}+({F(z[1])})*x+({F(z[2])})*x**2")   # noqa: E731
    if k == "drag":
        P = lambda z: (lin_tex([(F(z[1]), "x"), (F(z[2]), "x^2")], 0) if z[0] == 0 else lin_tex([(F(z[0]), ""), (F(z[1]), "x"), (F(z[2]), "x^2")]), f"{F(z[0])}+({F(z[1])})*x+({F(z[2])})*x**2")   # noqa: E731
    return mk("2次の項までの近似", HI, f"{st} $x$ が小さいとき, {q}{' ' if '$' in q else ''}を $x^2$ の項までのマクローリン展開で近似せよ.", P(c), [(P(z), w) for z, w in B], [h + "."], [f"{h} を使うと ${P(c)[0]}$."], dict(f=e), dict(kind="taylor", e=e, c=[float(z) for z in c], a=0.0, x=[-0.95, 0.95] if k == "rel" else [-2.0, 2.0], **(dict(R=1.0) if k == "rel" else {})))


# ------------------------------------------------------------
# 数学IIIA 4章1節: 抵抗, 気圧
# ------------------------------------------------------------
def g_term(rng):
    sq = rng.random() < 0.5
    g = F(98, 10)
    if sq:
        b, v = rng.choice([(F(1, 10) * F(98, 100), 10), (F(98, 10) / 400, 20), (F(98, 10) / 1600, 40), (F(98, 10) / 196, 14), (F(98, 10) / 49, 7), (F(98, 10) / 2500, 50)])
        t = f"9.8-{dec(b)}v^2"
        bad = [(dn(v * v), "これは $v^2$ である. 平方根をとる."), (dn(g), "これは重力加速度である."), (dn(F(v, 2)), "計算を確かめよう."), (dn(2 * v), "計算を確かめよう."), (dn(0), "時間がたつと, 速度ではなく加速度が $0$ に近づく.")]
        e = f"9.8-{float(b)}*x**2"
        s = f"$v^2=\\dfrac{{9.8}}{{{dec(b)}}}={v * v}$"
    else:
        b = rng.choice([F(1, 10), F(1, 5), F(2, 5), F(1, 2), F(7, 10), F(1, 4), F(98, 100), F(14, 10)])
        v = g / b
        t = f"9.8-{dec(b)}v"
        bad = [(dn(g * b), "かけるのではなく, 割る."), (dn(g), "これは重力加速度である."), (dn(g - b), "右辺を $0$ とおいた方程式を解こう."), (dn(2 * v), "計算を確かめよう."), (dn(0), "時間がたつと, 速度ではなく加速度が $0$ に近づく.")]
        e = f"9.8-{float(b)}*x"
        s = f"$v=\\dfrac{{9.8}}{{{dec(b)}}}={dec(v)}$"
    return mk("終端速度", LO, f"空気の抵抗を受けながら落下する物体の速度 $v$ (m/s)が $\\dfrac{{dv}}{{dt}}={t}$ を満たす. $v(0)=0$ のとき, 十分に時間がたった後の速度(終端速度)を求めよ.", unit(dn(v), "m/s"), units(bad, "m/s"), ["終端速度では, 速度が変わらないので $\\dfrac{dv}{dt}=0$.", "方程式を解かなくてもよい."],
              [f"右辺を $0$ とおいて {s}. よって ${dec(v)}$ (m/s)." if sq else f"右辺を $0$ とおいて {s} (m/s)."], dict(F=e), field(e, (0, float(v) / 9.8 * 5), (0, 1.5 * float(v)), (0, 0)))


def g_dragv(rng):
    b, V = rng.choice([1, 2, 3, 4]), rng.choice([2, 3, 4, 5, 6])
    v0 = rng.choice([0, 1, V + 2, V + 4, 2 * V])
    if v0 == V:
        raise Retry
    a = b * V
    c = v0 - V
    E = lambda c0, c1, k: (f"{c0}" if c1 == 0 else f"{c0}{'+' if c1 > 0 else '-'}{co1(abs(c1))}e^{{{co1(k)}t}}", f"{c0}+({c1})*exp({k}*t)")     # noqa: E731
    bad = [(E(V, -c, -b), "初期条件を確かめよう."), (E(V, c, b), "$e$ の指数の符号を確かめよう. 抵抗があると, 一定の値に近づく."), (E(a, v0 - a, -b), f"定数解は ${a}-{co1(b)}v=0$ から求める."), (E(V, v0 if v0 else 1, -b), "$v(0)$ の値を確かめよう."), (E(V, c, -b - 1), "$e$ の指数を確かめよう.")]
    return mk("抵抗を受ける物体の速度", HI, f"一定の力と, 速度に比例する抵抗を受けて動く物体の速度 $v$ が $\\dfrac{{dv}}{{dt}}={a}-{co1(b)}v$, $v(0)={v0}$ を満たす. $v$ を求めよ.", E(V, c, -b), bad, ["変数分離形としても, 1階線形微分方程式としても解ける.", f"一般解は $v={V}+Ce^{{{co1(-b)}t}}$ の形になる."],
              [f"一般解は $v={V}+Ce^{{{co1(-b)}t}}$.", f"$v(0)={V}+C={v0}$ より $C={c}$. よって $v={E(V, c, -b)[0]}$."], dict(F=f"{a}-{b}*x", x0=v0), field(f"{a}-{b}*x", (0, 4 / b), (0, 1.3 * max(v0, V)), (0, v0)))


def g_stop(rng):
    g, v0 = rng.choice([F(1, 2), F(1, 4), F(1, 5), F(2, 5), 2, F(1, 10), F(4, 5)]), rng.choice([2, 4, 6, 8, 10, 12, 20])
    v = v0 / F(g)
    bad = [(dn(v0 * F(g)), "不定積分 $\\displaystyle\\int e^{-at}dt=-\\dfrac1ae^{-at}$ を確かめよう."), (dn(v0), "$\\displaystyle\\int e^{-at}dt$ の係数を確かめよう."), ((r"\infty\ (\text{止まらずに進み続ける})", "99991"), "止まるまでの時間は無限でも, 速さが急に小さくなるので, 進む距離は有限である."), (dn(v / 2), "計算を確かめよう."), (dn(2 * v), "計算を確かめよう.")]
    u = lambda z: z if z[1] == "99991" else unit(z, "m")                                      # noqa: E731
    a = "" if g == 1 else dec(g)
    return mk("止まるまでに進む距離", HI, f"水の上を進む船のエンジンを止めると, 速度 $v$ (m/s)は $\\dfrac{{dv}}{{dt}}=-{a}v$, $v(0)={v0}$ を満たしながら小さくなった. 船が進む距離の極限値 $\\displaystyle\\int_0^\\infty v\\,dt$ を求めよ.", u(dn(v)), [(u(z), w) for z, w in bad], [f"まず $v={v0}e^{{-{a}t}}$ を求める."],
              [f"$v={v0}e^{{-{a}t}}$.", f"$\\displaystyle\\int_0^\\infty {v0}e^{{-{a}t}}\\,dt=\\dfrac{{{v0}}}{{{dec(g)}}}={dec(v)}$ (m)."], dict(F=f"-{float(g)}*x", x0=v0), dict(kind="impr", e=f"{v0}*exp(-{float(g)}*x)", F=f"-{float(v)}*exp(-{float(g)}*x)", side="inf", a=0.0, b=None, view=[0, round(5 / float(g), 1)], note="横軸は時刻 t. 面積が進んだ距離を表す."))


def g_baro(rng):
    h, r = rng.choice([(5000, 2), (6000, 2), (8000, 3), (10000, 4), (12000, 4), (16000, 9), (16000, 8)])
    k = rng.choice([F(1, 2), 2, 3, F(3, 2)]) if r in (4, 9) else rng.choice([2, 3])
    if r == 8:
        k = rng.choice([F(1, 4) * 0 + 2])
    R = {F(1, 2): {4: 2, 9: 3}, F(3, 2): {4: 8, 9: 27}}.get(k, {}).get(r) or r ** int(k)
    v = F(1, R)
    lin = 1 - (1 - F(1, r)) * k
    bad = [(num(F(1, r) / k), "気圧は, 高さに反比例するのではない. 同じ高さだけ上がるごとに同じ割合で小さくなる."), (num(lin if lin > 0 else F(1, r * r + 1)), "気圧は高さの1次式ではない."), (num(F(1, R) * r if F(r, R) < 1 else F(1, r)), "指数法則を確かめよう."), (num(F(1, 2 * R)), "計算を確かめよう."), (num(F(1, R + r)), "割合はたすのではなく, かける."), (num(F(1, R * r)), "指数法則を確かめよう.")]
    H = h * k
    return mk("高さと気圧", HI, f"温度が一定の大気では, 高さ $z$ での気圧 $p$ が $\\dfrac{{dp}}{{dz}}=-kp$ ($k$ は正の定数)を満たす. 高さ ${h}$ m の気圧が地表の $\\dfrac1{r}$ であるとき, 高さ ${int(H)}$ m の気圧は地表の何倍か.", num(v), bad, ["解は $p=p_0e^{-kz}$.", f"$e^{{-{h}k}}=\\dfrac1{r}$ を使う. $k$ の値を求める必要はない."],
              [f"$e^{{-{int(H)}k}}=\\left(e^{{-{h}k}}\\right)^{{{tex_fr(k).replace('dfrac', 'frac')}}}=\\left(\\dfrac1{r}\\right)^{{{tex_fr(k).replace('dfrac', 'frac')}}}={tex_fr(v)}$."], dict(h=h, r=r, H=H), trace(f"{r}**(-x/{h / 1000})", (0, max(float(H), h) / 1000 * 1.1), h / 1000, note="横軸は高さ(km), 縦軸は地表との気圧の比."))


# ------------------------------------------------------------
# 数学IIIA 4章2節: ばね
# ------------------------------------------------------------
def g_period(rng):
    w, m = rng.choice([2, 3, 4, 5, 6, 8, 10]), rng.choice([F(1, 2), 1, 2, F(1, 5), F(1, 4), 3])
    k = m * w * w
    bad = [(pit(F(w, 2)), "$\\dfrac{2\\pi}{\\omega}$ の分子と分母を確かめよう."), (pit(F(2, w * w)), "$\\omega$ は $\\dfrac km$ の平方根である."), (pit(F(1, w)), "1周期で $\\omega t$ は $2\\pi$ 変わる."), (pit(2 * w), "$T=\\dfrac{2\\pi}{\\omega}$ である."), (num(w), "これは角振動数 $\\omega$ である.")]
    return mk("ばねの振動の周期", LO, f"ばね定数 ${dec(k)}$ N/m のばねに質量 ${dec(m)}$ kg のおもりをつけて振動させる. つりあいの位置からのずれ $x$ は ${'' if m == 1 else dec(m)}\\dfrac{{d^2x}}{{dt^2}}=-{'' if k == 1 else dec(k)}x$ を満たす. 周期を求めよ.", unit(pit(F(2, w)), "s"), units(bad, "s"), ["$\\dfrac{d^2x}{dt^2}+\\omega^2x=0$ の形にすると, 解は $x=C_1\\cos\\omega t+C_2\\sin\\omega t$.", "周期は $T=\\dfrac{2\\pi}{\\omega}$."],
              [f"$\\omega^2={'' if m == 1 else f'{chr(92)}dfrac{{{dec(k)}}}{{{dec(m)}}}='}{w * w}$ より $\\omega={w}$. $T=\\dfrac{{2\\pi}}{{{w}}}{'' if w % 2 else '=' + pit(F(2, w))[0]}$ (秒)."], dict(k=k, m=m), ode2(f"-{w * w}*x", (0, 14 / w), (-1.5, 1.5), (0, 1, 0)))


def osc(a, b, w, e=""):
    """a cos wt + b sin wt の TeX"""
    return lin_tex([(F(a), rf"\cos {co1(w)}t"), (F(b), rf"\sin {co1(w)}t")])


def g_init(rng):
    w, a, b = rng.choice([1, 2, 3, 4, 5]), rng.choice([0, 1, 2, 3, -1, -2]), rng.choice([0, 1, 2, 3, -1, -2])
    if a == b == 0 or b == 0 and a < 0 or w == 1 and b == 0:
        raise Retry
    X = lambda p, q, s=w: ("x=" + osc(p, q, s), f"({F(p)})*cos({s}*t)+({F(q)})*sin({s}*t)")       # noqa: E731
    bad = [(X(a, b * w), "$\\sin %st$ を微分すると $%s$ がかかる." % (co1(w), w)), (X(b, a), "$x(0)$ と $\\dfrac{dx}{dt}(0)$ から決まる定数を, とりちがえている."), (X(a, -b), "$\\dfrac{dx}{dt}(0)$ の符号を確かめよう."), (X(a, b, w * w), "$\\omega$ は係数の平方根である."), (X(-a, b), "$x(0)$ の値を確かめよう."), (X(a, F(b, w)), "$\\dfrac{dx}{dt}(0)$ の値を確かめよう.")]
    M = abs(a) + abs(b) + 0.5
    return mk("単振動の初期条件", HI, f"ばねにつけたおもりのずれ $x$ が $\\dfrac{{d^2x}}{{dt^2}}+{co1(w * w)}x=0$, $x(0)={a}$, $\\dfrac{{dx}}{{dt}}(0)={b * w}$ を満たす. $x$ を求めよ.", X(a, b), bad, [f"一般解は $x=C_1\\cos {co1(w)}t+C_2\\sin {co1(w)}t$.", "$x(0)$ から $C_1$, $\\dfrac{dx}{dt}(0)$ から $C_2$ が決まる."],
              [f"$x(0)=C_1={a}$.", f"$\\dfrac{{dx}}{{dt}}(0)={co1(w)}C_2={b * w}$ より $C_2={b}$. よって ${X(a, b)[0]}$."], dict(p=0, q=w * w, x0=a, y0=b * w), ode2(f"-{w * w}*x", (0, 12 / w), (-M, M), (0, a, b * w)))


def g_kind(rng):
    m, w = rng.choice([1, 2, 3, 4]), rng.choice([1, 2, 3, 4, 5])
    k = m * w * w
    c = 2 * m * w
    bad = [(num(F(c, 2)), "判別式 $c^2-4mk$ の $4$ を忘れている."), (num(c * c), "これは $c^2$ である."), (num(2 * k), "判別式を $0$ とおいて, $c^2=4mk$ を解こう."), (num(2 * w) if m > 1 else num(4 * w), "$\\dfrac{d^2x}{dt^2}$ の係数も考えよう." if m > 1 else "計算を確かめよう."), (num(2 * c), "計算を確かめよう."), (num(4 * m * k), "これは $c^2$ である.")]
    if m == 1 and w == 1:
        raise Retry
    t = f"{co1(m)}\\dfrac{{d^2x}}{{dt^2}}+c\\dfrac{{dx}}{{dt}}+{co1(k)}x=0"
    return mk("振動しなくなる境目", HI, f"ばねと, 速度に比例する抵抗によって動く物体のずれ $x$ が ${t}$ $(c>0)$ を満たす. 抵抗の大きさ $c$ を少しずつ大きくしていくと, ある値で振動しなくなる. その値を求めよ.", ("c=" + num(c)[0], num(c)[1]), [(("c=" + z[0], z[1]), w_) for z, w_ in bad], ["特性方程式が虚数解をもつとき振動し, 実数解をもつとき振動しない.", "境目では, 特性方程式が2重解をもつ(臨界減衰)."],
              [f"特性方程式 ${lin_tex([(m, chr(92) + 'lambda^2')])}+c\\lambda+{k}=0$ の判別式は $c^2-{4 * m * k}$.", f"$c^2={4 * m * k}$, $c>0$ より $c={c}$."], dict(m=m, k=k), ode2(f"-({0.4 * w}*y+{w * w}*x)", (0, 12 / w), (-1.3, 1.3), (0, 1, 0)))


def g_damp(rng):
    p, q = rng.choice([1, 2, 3]), rng.choice([1, 2, 3, 4])
    a, b = rng.choice([0, 1, 2]), rng.choice([0, 1, 2, 3])
    if a == b == 0:
        raise Retry
    y0 = -p * a + q * b

    def X(u, v, r=p, s=q):
        o = osc(u, v, s)
        two = u != 0 and v != 0
        E = f"e^{{{co1(-r)}t}}"
        body = f"{E}({o})" if two else (o.split("\\")[0] + E + "\\" + o.split("\\", 1)[1])
        return "x=" + body, f"exp({-r}*t)*(({F(u)})*cos({s}*t)+({F(v)})*sin({s}*t))"
    bad = [(X(a, b, 2 * p), "特性方程式の解の実部を確かめよう."), (X(a, F(y0, q)), "積の微分法を使って $\\dfrac{dx}{dt}(0)$ を求めよう."), (X(a, b, -p), "抵抗があるので, 振動はだんだん小さくなる."), (X(b, a), "$C_1$ と $C_2$ をとりちがえている."), (X(a, -b), "$\\dfrac{dx}{dt}(0)$ から定数を決めよう."), (X(a, b, p, p * p + q * q), "特性方程式の解の虚部を確かめよう.")]
    M = a + b + 0.5
    lam = f"-{p}\\pm {co1(q)}i"
    return mk("減衰振動", HI, f"抵抗を受けて振動するおもりのずれ $x$ が $\\dfrac{{d^2x}}{{dt^2}}+{2 * p}\\dfrac{{dx}}{{dt}}+{p * p + q * q}x=0$, $x(0)={a}$, $\\dfrac{{dx}}{{dt}}(0)={y0}$ を満たす. $x$ を求めよ.", X(a, b), bad, [f"特性方程式の解は $\\lambda={lam}$.", f"一般解は $x=e^{{{co1(-p)}t}}(C_1\\cos {co1(q)}t+C_2\\sin {co1(q)}t)$."],
              [f"$x(0)=C_1={a}$.", f"$\\dfrac{{dx}}{{dt}}(0)=-{'' if p == 1 else p}C_1+{co1(q)}C_2={y0}$ より $C_2={b}$. よって ${X(a, b)[0]}$."], dict(p=2 * p, q=p * p + q * q, x0=a, y0=y0), ode2(f"-({2 * p}*y+{p * p + q * q}*x)", (0, 4), (-M, M), (0, a, y0)))


# ------------------------------------------------------------
# 数学IIIB 2章1節: 全微分, 保存力
# ------------------------------------------------------------
LAW = [  # 説明, 式, 求める量, (量, 量), 指数
    ("理想気体では", r"p=\dfrac{nRT}{V}", "圧力 $p$", ("絶対温度 $T$", "体積 $V$"), (1, -1), ("T", "V")),
    ("理想気体では", r"T=\dfrac{pV}{nR}", "絶対温度 $T$", ("圧力 $p$", "体積 $V$"), (1, 1), ("p", "V")),
    ("長さ $l$, 周期 $T$ の単振り子から求めた重力加速度は", r"g=\dfrac{4\pi^2l}{T^2}", "重力加速度 $g$", ("長さ $l$", "周期 $T$"), (1, -2), ("l", "T")),
    ("質量 $m$, 速さ $v$ の物体の運動エネルギーは", r"K=\dfrac12mv^2", "運動エネルギー $K$", ("質量 $m$", "速さ $v$"), (1, 2), ("m", "v")),
    ("張力 $S$, 長さ $1$ m あたりの質量 $\\rho$ の弦を伝わる波の速さは", r"v=\sqrt{\dfrac S\rho}", "速さ $v$", ("張力 $S$", "$\\rho$"), (F(1, 2), F(-1, 2)), ("S", r"\rho")),
    ("半径 $r$ の円周上を速さ $v$ で動く質量 $m$ の物体の向心力は, $m$ が一定のとき", r"F=\dfrac{mv^2}{r}", "向心力 $F$", ("速さ $v$", "半径 $r$"), (2, -1), ("v", "r")),
]


def g_rate(rng):
    s, f, q, (x, y), (m, n), (X, Y) = rng.choice(LAW)
    a, b = rng.choice([1, 2, 3, 4]) * rng.choice([1, -1]), rng.choice([1, 2, 3, 4]) * rng.choice([1, -1])
    v = m * F(a) + n * F(b)
    if v == 0:
        raise Retry
    D = lambda z: (rf"\text{{変わらない}}" if z == 0 else rf"\text{{約 }}{dec(abs(z))}\ \text{{\%{'増える' if z > 0 else '減る'}}}", str(F(z)))      # noqa: E731
    bad = [(D(m * F(a) - n * F(b)), "分母にある量が増えると, 全体は小さくなる." if n < 0 else "2つの変化はたす."), (D(F(a) + b), "何乗に比例するかを考えよう."), (D(-v), "増えるか減るか, 式から考えよう."), (D(F(a) - b), "何乗に比例するかを考えよう."), (D(2 * v), "何乗に比例するかを考えよう."), (D(m * F(a) * n * F(b)), "変化の割合は, かけるのではなく, たす."), (D(v / 2), "何乗に比例するかを考えよう.")]
    w = lambda z: f" ${abs(z)}$ %{'増加' if z > 0 else '減少'}"                                 # noqa: E731
    co = lambda c: "" if c == 1 else "-" if c == -1 else tex_fr(c)                            # noqa: E731
    dz = rf"{co(m)}\dfrac{{d{X}}}{{{X}}}{'+' if n > 0 else ''}{co(n)}\dfrac{{d{Y}}}{{{Y}}}".replace(r"d\rho", r"d\rho ")
    num_ = {(1, -1): "x/y", (1, 1): "x*y", (1, -2): "x/y**2", (1, 2): "x*y**2", (F(1, 2), F(-1, 2)): "sqrt(x/y)", (2, -1): "x**2/y"}[(m, n)]
    return mk("変化の割合と全微分", LO, f"{s} ${f}$ である. {x} が{w(a)}し, {y} が{w(b)}すると, {q} は約何%変わるか. 全微分を用いて求めよ.", D(v), bad, ["両辺の対数をとって全微分すると, 変化の割合の関係がわかる.", "$z=cx^ay^b$ のとき $\\dfrac{dz}{z}=a\\dfrac{dx}{x}+b\\dfrac{dy}{y}$."],
              [f"変化の割合は ${dz}$.", f"${co(m)}({a}){'+' if n > 0 else ''}{co(n)}({b})={tex_fr(v)}$ (%)."], dict(m=m, n=n, a=a, b=b), dict(kind="surf", e=num_, x=[0.5, 1.5], y=[0.5, 1.5], z=[0.0, 3.5], P=[1.0, 1.0], plane=True, names=["x", "y", "z"]))


def g_cons(rng):
    a, b, c = rng.choice([1, 2, 3, -1, -2]), rng.choice([1, 2, 3, -1, -2, -3]), rng.choice([0, 2, 4, -3])
    k = rng.choice([0, 1])
    x0, y0 = rng.choice([1, 2, -1]), rng.choice([1, 2, -1, -2])
    if k:
        U, e = lin_tex([(a, "x^2y"), (b, "y^2"), (c, "x")]), f"{a}*x**2*y+({b})*y**2+({c})*x"
        fx, fy = 2 * a * x0 * y0 + c, a * x0 * x0 + 2 * b * y0
        dx, dy = lin_tex([(2 * a, "xy")], c), lin_tex([(a, "x^2"), (2 * b, "y")])
    else:
        U, e = lin_tex([(a, "x^2"), (b, "xy"), (c, "y")]), f"{a}*x**2+({b})*x*y+({c})*y"
        fx, fy = 2 * a * x0 + b * y0, b * x0 + c
        dx, dy = lin_tex([(2 * a, "x"), (b, "y")]), lin_tex([(b, "x")], c)
    bad = [(vec(fx, fy), "$\\vec F$ は偏導関数の符号を変えたものである."), (vec(-fy, -fx), "$x$ 成分は, $x$ についての偏導関数から求める."), (vec(-fx, fy), "$y$ 成分の符号も変える."), (vec(fx, -fy), "$x$ 成分の符号も変える."), (vec(-fx + 1, -fy), "$U_x$ の値を確かめよう."), (vec(-fx, -fy - 1), "$U_y$ の値を確かめよう."), (vec(-fx, -fy + 2), "$U_y$ の値を確かめよう.")]
    from topics.ex_part1 import surf
    return mk("位置エネルギーと保存力", HI, f"平面上の点 $(x,\\ y)$ にある物体の位置エネルギーが $U={U}$ であるとき, 点 $({x0},\\ {y0})$ で物体にはたらく力 $\\vec F=\\left(-\\dfrac{{\\partial U}}{{\\partial x}},\\ -\\dfrac{{\\partial U}}{{\\partial y}}\\right)$ を求めよ.", vec(-fx, -fy), bad, ["$U$ を $x$, $y$ でそれぞれ偏微分し, 符号を変える."],
              [f"$U_x={dx},\\ U_y={dy}$.", f"$({x0},\\ {y0})$ では $U_x={fx},\\ U_y={fy}$ なので $\\vec F={vec(-fx, -fy)[0]}$."], dict(U=e, P=(x0, y0)), surf(e, 2.5, (x0, y0)))


def g_path(rng):
    k = rng.choice([1, 2, 3])
    a, b = rng.choice([1, 2, 3]), rng.choice([1, 2, -1, -2])
    t0 = rng.choice([1, 2])
    U, e = [(r"xy", "x*y"), (f"{co1(k)}x^2+y^2", f"{k}*x**2+y**2"), ("x^2y", "x**2*y")][rng.randrange(3)]
    x, y = (f"{co1(a)}t", f"{a}*t", F(a * t0), F(a)), (lin_tex([(1, "t^2"), (b, "t")]), f"t**2+({b})*t", F(t0 * t0 + b * t0), F(2 * t0 + b))
    X, Y = x[2], y[2]
    ux, uy = {"xy": (Y, X), "x^2y": (2 * X * Y, X * X)}.get(U, (2 * k * X, 2 * Y))
    v = ux * x[3] + uy * y[3]
    bad = [(num(ux + uy), "$\\dfrac{dx}{dt},\\ \\dfrac{dy}{dt}$ をかけるのを忘れている."), (num(ux * y[3] + uy * x[3]), "$U_x$ には $\\dfrac{dx}{dt}$ をかける."), (num(-v), "求めるのは $U$ の変化率で, 力ではない."), (num(ux * x[3]), "$y$ の変化による分もたす."), (num(uy * y[3]), "$x$ の変化による分もたす."), (num(v + 2), "計算を確かめよう."), (num(ux * x[3] - uy * y[3]), "2つの項の和である.")]
    from topics.ex_part1 import surf
    return mk("動く物体の位置エネルギーの変化率", HI, f"位置エネルギーが $U={U}$ である平面上を, 物体が $x={x[0]},\\ y={y[0]}$ ($t$ は時刻)と動く. $t={t0}$ における $\\dfrac{{dU}}{{dt}}$ の値を求めよ.", num(v), bad, ["$\\dfrac{dU}{dt}=\\dfrac{\\partial U}{\\partial x}\\dfrac{dx}{dt}+\\dfrac{\\partial U}{\\partial y}\\dfrac{dy}{dt}$.", f"$t={t0}$ のとき $(x,\\ y)=({X},\\ {Y})$."],
              [f"$t={t0}$ で $U_x={tex_fr(ux)},\\ U_y={tex_fr(uy)}$, $\\dfrac{{dx}}{{dt}}={tex_fr(x[3])},\\ \\dfrac{{dy}}{{dt}}={tex_fr(y[3])}$.", f"$\\dfrac{{dU}}{{dt}}={tex_fr(ux)}\\cdot({tex_fr(x[3])})+({tex_fr(uy)})\\cdot({tex_fr(y[3])})={tex_fr(v)}$."], dict(U=e, x=x[1], y=y[1], t=t0), surf(e, (float(X) - 2, float(X) + 2), (float(X), float(Y))) if False else surf(e, max(2.0, abs(float(X)) + 1, abs(float(Y)) + 1), (float(X), float(Y))))


# ------------------------------------------------------------
# 数学IIIB 2章2節: 波動方程式, 熱伝導方程式, 臨界点
# ------------------------------------------------------------
def g_speed(rng):
    a, b = rng.choice([1, 2, 3, 4, 5]), rng.choice([1, 2, 3, 4, 6, 8])
    if a == b:
        raise Retry
    at, bt = f"{co1(a)}x", f"{co1(b)}t"
    Y, e = rng.choice([(rf"\sin {at}\cos {bt}", f"sin({a}*x)*cos({b}*y)"), (rf"\cos({at}-{bt})", f"cos({a}*x-{b}*y)"), (rf"\sin({at}+{bt})", f"sin({a}*x+{b}*y)"), (f"e^{{{at}-{bt}}}", f"exp({a}*x-{b}*y)")])
    bad = [(num(F(a, b)), "分子と分母が逆である."), (num(F(b * b, a * a)), "これは $v^2$ である."), (num(a * b), "$y_{tt}$ と $y_{xx}$ の係数の比を考えよう."), (num(b), "$x$ の係数も考えよう."), (num(F(a * a, b * b)), "分子と分母が逆である."), (num(abs(b - a)), "2つの偏導関数の係数の比を考えよう.")]
    return mk("波の速さ", LO, f"$y={Y}$ が波動方程式 $\\dfrac{{\\partial^2y}}{{\\partial t^2}}=v^2\\dfrac{{\\partial^2y}}{{\\partial x^2}}$ を満たすとき, 速さ $v$ $(v>0)$ を求めよ.", ("v=" + num(F(b, a))[0], num(F(b, a))[1]), [(("v=" + z[0], z[1]), w) for z, w in bad], ["$y$ を $t$ で2回, $x$ で2回, それぞれ偏微分する."],
              [f"$y_{{tt}}={'' if 'e^' in Y else '-'}{co1(b * b)}y,\\ y_{{xx}}={'' if 'e^' in Y else '-'}{co1(a * a)}y$.", f"$v^2={num(F(b * b, a * a))[0]}$ より $v={num(F(b, a))[0]}$."], dict(y=e), dict(kind="surf", e=e, x=[-1.5, 1.5], y=[-1.5, 1.5], z=[-1.5, 1.5] if "e^" not in Y else [0, 8], P=[0.5, 0.0], names=["x", "t", "y"]))


def g_heat(rng):
    k, b = rng.choice([1, 2, 3, 4, 5]), rng.choice([2, 3, 4, 5])
    c, q = rng.choice([1, 2, 3, 5]), rng.choice(["a", "k"])
    a = k * b * b
    tr_ = rng.choice(["sin", "cos"])
    e = f"exp(-{a}*y)*{tr_}({b}*x)"
    if q == "a":
        st = f"$u={co1(c)}e^{{-at}}\\{tr_} {b}x$ が熱伝導方程式 $\\dfrac{{\\partial u}}{{\\partial t}}={co1(k)}\\dfrac{{\\partial^2u}}{{\\partial x^2}}$ を満たすとき, 定数 $a$ の値を求めよ."
        v, n = a, "a"
        bad = [(num(k * b), f"$x$ で2回偏微分すると ${b}^2$ が出る."), (num(-a), "両辺に負の符号がつく."), (num(b * b if k > 1 else 2 * b), "方程式の右辺の係数も考えよう." if k > 1 else f"$x$ で2回偏微分すると ${b}^2$ が出る."), (num(F(b * b, k) if k > 1 else b * b + 1), "右辺の係数は, かける."), (num(F(k, b * b)), "$u_t$ と $u_{xx}$ の係数を比べよう."), (num(a * c if c > 1 else a + b), "$u$ の係数 $%d$ は, 両辺で打ち消しあう." % c if c > 1 else "計算を確かめよう.")]
    else:
        st = f"$u={co1(c)}e^{{-{a}t}}\\{tr_} {b}x$ が熱伝導方程式 $\\dfrac{{\\partial u}}{{\\partial t}}=\\kappa\\dfrac{{\\partial^2u}}{{\\partial x^2}}$ を満たすとき, 定数 $\\kappa$ の値を求めよ."
        v, n = k, r"\kappa"
        bad = [(num(F(a, b)), f"$x$ で2回偏微分すると ${b}^2$ が出る."), (num(-k), "両辺に負の符号がつく."), (num(a), f"$u_{{xx}}$ の係数も考えよう."), (num(F(1, k) if k > 1 else a * b), "分子と分母が逆である." if k > 1 else "$u_t$ と $u_{xx}$ の係数を比べよう."), (num(a * b * b), "$u_t$ の係数を $u_{xx}$ の係数で割る.")]
    return mk("熱伝導方程式", HI, st, (f"{n}=" + num(v)[0], num(v)[1]), [((f"{n}=" + z[0], z[1]), w) for z, w in bad], ["$u_t$ と $u_{xx}$ は, どちらも $u$ の定数倍になる."],
              [f"$u_t={'-a' if q == 'a' else -a}u,\\ u_{{xx}}=-{b * b}u$.", f"$-{'a' if q == 'a' else a}={f'-{k}' + chr(92) + 'cdot ' + str(b * b) if q == 'a' else '-' + str(b * b) + chr(92) + 'kappa'}$ より ${n}={v}$."], dict(b=b, k=k, a=a, u=e), dict(kind="surf", e=e, x=[-1.5, 1.5], y=[0.0, 0.2], z=[-1.0, 1.0], P=[0.3, 0.02], names=["x", "t", "u"]))


def g_wsol(rng):
    v = rng.choice([2, 3, 4, 5])
    k = rng.choice([1, 2, 3])
    good = [(rf"e^{{-(x-{v}t)^2}}", f"exp(-((x-{v}*t)**2))"), (rf"(x+{v}t)^3", f"(x+{v}*t)**3"), (rf"\sin {co1(k)}x\cos {k * v}t", f"sin({k}*x)*cos({k * v}*t)"), (rf"\log(x+{v}t)", f"log(x+{v}*t)"), (rf"\dfrac{{1}}{{1+(x+{v}t)^2}}", f"1/(1+(x+{v}*t)**2)"),
            (rf"x^2+{v * v}t^2", f"x**2+{v * v}*t**2")]
    wrong = [((rf"\sin({v}x-t)", f"sin({v}*x-t)"), "$y_{tt}$ の係数と $y_{xx}$ の係数が逆になっている."), ((rf"e^{{-{v}t}}\sin x", f"exp(-{v}*t)*sin(x)"), "$y_{tt}$ と $y_{xx}$ の符号が異なる. 時間とともに小さくなるだけで, 波ではない."), ((rf"x^2-{v * v}t^2", f"x**2-{v * v}*t**2"), "$y_{tt}$ と $y_{xx}$ の符号が異なる."), ((rf"\sin x\cos {v * v}t", f"sin(x)*cos({v * v}*t)"), f"$t$ の係数は $x$ の係数の ${v}$ 倍でなければならない."), ((rf"x^2(x-{v}t)", f"x**2*(x-{v}*t)"), f"$x-{v}t$ だけの関数ではない."), ((rf"e^{{x-{v * v}t}}", f"exp(x-{v * v}*t)"), f"$t$ の係数は $x$ の係数の ${v}$ 倍でなければならない.")]
    ok = rng.choice(good)
    rng.shuffle(wrong)
    Y = lambda z: ("y=" + z[0], z[1])                                                         # noqa: E731
    g = ok[1].replace("*t", "*y") if "log" not in ok[1] else None
    return mk("波動方程式の解", HI, f"次のうち, 波動方程式 $\\dfrac{{\\partial^2y}}{{\\partial t^2}}={v * v}\\dfrac{{\\partial^2y}}{{\\partial x^2}}$ を満たすものを選べ.", Y(ok), [(Y(z), w) for z, w in wrong], [f"$f(x-{v}t)$ や $g(x+{v}t)$ の形と, それらの和は解である.", "積の形のものは, 実際に偏微分して確かめる."],
              [f"${ok[0]}$ を $t,\\ x$ で2回ずつ偏微分すると, $y_{{tt}}={v * v}y_{{xx}}$ が成り立つ."], dict(v2=v * v), dict(kind="surf", e=g or f"log(Abs(x+{v}*y)+0.001)", x=[-2.0, 2.0] if g else [0.5, 3.0], y=[-0.6, 0.6] if g else [0.0, 1.0], z=[-2.0, 2.0] if "**3" not in ok[1] and "x**2+" not in ok[1] else [-10, 10], P=[1.0, 0.2], names=["x", "t", "y"]))


def g_crit(rng):
    b, a = rng.choice([1, 2, 3, 4]), rng.choice([1, 2, 3, 4, 6, 9, 27])
    q = rng.choice(["V", "K"])
    kc = F(8 * a, 27 * b)
    st = f"温度で決まる正の定数を $K$ として, ある気体の圧力が $p=\\dfrac{{K}}{{V-{b}}}-\\dfrac{{{a}}}{{V^2}}$ $(V>{b})$ で表される. $\\dfrac{{\\partial p}}{{\\partial V}}=\\dfrac{{\\partial^2p}}{{\\partial V^2}}=0$ となるときの ${q}$ の値を求めよ."
    if q == "V":
        v = F(3 * b)
        bad = [(num(2 * b), "$2V=3(V-b)$ の形の方程式を解こう."), (num(F(3 * b, 2)), "2つの式から $K$ を消去しよう."), (num(b), "$V>b$ である."), (num(4 * b), "2つの式を割り算して $K$ を消去しよう."), (num(6 * b), "計算を確かめよう.")]
    else:
        v = kc
        bad = [(num(F(a, 27 * b * b) if F(a, 27 * b * b) != kc else 2 * kc), "これは臨界点での圧力である."), (num(F(2 * a, 9 * b)), "$K=\\dfrac{2a(V-b)^2}{V^3}$ に $V=3b$ を代入しよう."), (num(F(4 * a, 27 * b)), "計算を確かめよう."), (num(F(27 * b, 8 * a)), "分子と分母が逆である."), (num(2 * kc), "計算を確かめよう.")]
    return mk("実在の気体の臨界点", HI, st, (f"{q}=" + num(v)[0], num(v)[1]), [((f"{q}=" + z[0], z[1]), w) for z, w in bad], ["$K$ は一定とみて, $V$ で2回偏微分する.", "$\\dfrac{K}{(V-b)^2}=\\dfrac{2a}{V^3}$ と $\\dfrac{2K}{(V-b)^3}=\\dfrac{6a}{V^4}$ の両辺を割ると $K$ が消える."],
              [f"$\\dfrac{{K}}{{(V-{b})^2}}=\\dfrac{{{2 * a}}}{{V^3}}$, $\\dfrac{{2K}}{{(V-{b})^3}}=\\dfrac{{{6 * a}}}{{V^4}}$.", f"辺どうし割って $\\dfrac{{2}}{{V-{b}}}=\\dfrac{{3}}{{V}}$, $V={3 * b}$. このとき $K={tex_fr(kc)}$."], dict(a=a, b=b), dict(kind="concave", e=f"{float(kc)}/(x-{b})-{a}/x**2", x=[1.35 * b, 7.0 * b], t=2.2 * b))


# ------------------------------------------------------------
# 数学IV 3章: 慣性モーメント, 気体分子の分布
# ------------------------------------------------------------
def g_rect(rng):
    a, b, r = rng.choice([1, 2, 3]), rng.choice([1, 2, 3, 4]), rng.choice([1, 2, 3, 6])
    k = rng.choice(["z", "x"])
    if k == "z":
        v = r * F(a * b * (a * a + b * b), 3)
        q, w, g = "原点を通り板に垂直な軸", "x^2+y^2", "x**2+y**2"
    else:
        v = r * F(a * b ** 3, 3)
        q, w, g = "$x$ 軸", "y^2", "y**2"
    bad = [(num(v / r if r > 1 else 3 * v), "面密度をかけるのを忘れている." if r > 1 else "$x^2$ の不定積分は $\\dfrac{x^3}{3}$ である."), (num(3 * v), "$x^2$ の不定積分は $\\dfrac{x^3}{3}$ である."), (num(r * F(a ** 3 * b, 3)), "$x$ 軸からの距離は $|y|$ である." if k == "x" else "$y^2$ の項もたす."), (num(r * a * b), "これは質量である."), (num(r * F(a * b * (a + b), 2)), "軸からの距離の2乗をかけて積分する."), (num(v / 4), "この軸は板の中心を通らない."), (num(r * F(a * b * (a * a + b * b), 3) if k == "x" else r * F(a ** 3 + b ** 3, 3)), "もう一方の変数についても積分する." if k == "z" else "$x$ 軸からの距離は $|y|$ である.")]
    return mk("長方形の板の慣性モーメント", LO, f"$0\\leqq x\\leqq {a},\\ 0\\leqq y\\leqq {b}$ で表される, 面密度 ${r}$ の一様な板がある. {q}のまわりの慣性モーメント $I=\\displaystyle\\iint_D{'(' + w + ')' if k == 'z' else w}\\cdot {r}\\,dxdy$ を求めよ.", num(v), bad, ["長方形の領域なので, $x$ と $y$ について順に積分する."],
              [f"$I={r}\\displaystyle\\int_0^{{{a}}}\\left\\{{\\int_0^{{{b}}}{'(' + w + ')' if k == 'z' else w}\\,dy\\right\\}}dx={tex_fr(v)}$."], dict(f=f"{r}*({g})", R=(0, a, 0, b)), dict(kind="region", a=0.0, b=float(a), lo="0", hi=f"{b}", f=f"{r}*({g})"))


def g_ring(rng):
    a, b = rng.choice([(2, 1), (3, 1), (3, 2), (4, 2), (4, 3), (5, 3), (5, 4)])
    c = F(a * a + b * b, 2)
    Z = lambda z: (f"{'' if z == 1 else tex_fr(z)}M", str(F(z)))                                # noqa: E731
    bad = [(Z(F(a * a - b * b, 2)), "$\\dfrac{a^4-b^4}{a^2-b^2}=a^2+b^2$ である."), (Z(F(a * a, 2)), "これは穴のない円板の場合である."), (Z(a * a + b * b), "$\\displaystyle\\int r^3\\,dr=\\dfrac{r^4}{4}$ から計算しよう."), (Z(F(a ** 4 - b ** 4, 2)), "面密度 $\\rho$ を $M$ で表すとき, 円環の面積で割る."), (Z(F((a + b) ** 2, 4)), "半径の平均を使うのではなく, 積分で求める."), (Z(c / 2), "計算を確かめよう.")]
    return mk("円環の板の慣性モーメント", HI, f"内半径 ${b}$, 外半径 ${a}$ の一様な円環の形の板(質量 $M$)を, 中心を通り板に垂直な軸のまわりに回す. 慣性モーメントを $M$ で表せ.", Z(c), bad, [f"面密度は $\\rho=\\dfrac{{M}}{{\\pi({a}^2-{b}^2)}}$.", f"極座標で $\\displaystyle I=\\rho\\int_0^{{2\\pi}}\\left\\{{\\int_{{{b}}}^{{{a}}}r^2\\cdot r\\,dr\\right\\}}d\\theta$."],
              [f"積分の値は $2\\pi\\cdot\\dfrac{{{a}^4-{b}^4}}{{4}}={pit(F(a ** 4 - b ** 4, 2))[0]}$.", f"$I=\\dfrac{{M}}{{{pit(a * a - b * b)[0]}}}\\cdot {pit(F(a ** 4 - b ** 4, 2))[0]}={Z(c)[0]}$."], dict(a=a, b=b), dict(kind="map", fx="u*cos(v)", fy="u*sin(v)", u=[float(b), float(a)], v=[0.0, 6.283185307179586], names=["r", "θ"]))


def g_axis(rng):
    k = rng.choice(["disk", "rect", "rod", "ball"])
    a = rng.choice([1, 2, 3, 4, 6])
    if k == "disk":
        ig, h = F(a * a, 2), rng.choice([F(a), F(a, 2)])
        st = f"半径 ${a}$ の一様な円板(質量 $M$)の, 中心を通り板に垂直な軸のまわりの慣性モーメントは $\\dfrac12M\\cdot {a}^2$ である. これと平行で, 中心から距離 ${tex_fr(h)}$ の点を通る軸"
    elif k == "rect":
        b = rng.choice([2, 3, 4, 6])
        ig, h2 = F(a * a + b * b, 12), F(a * a + b * b, 4)
        st = f"2辺の長さが ${a},\\ {b}$ の長方形の一様な板(質量 $M$)の, 中心を通り板に垂直な軸のまわりの慣性モーメントは $\\dfrac{{1}}{{12}}M({a}^2+{b}^2)$ である. これと平行で, 板の頂点を通る軸"
    elif k == "rod":
        a = rng.choice([2, 4, 6, 12])
        ig, h = F(a * a, 12), rng.choice([F(a, 2), F(a, 4), F(a, 6)])
        st = f"長さ ${a}$ の一様な細い棒(質量 $M$)の, 中心を通り棒に垂直な軸のまわりの慣性モーメントは $\\dfrac{{1}}{{12}}M\\cdot {a}^2$ である. これと平行で, 中心から距離 ${tex_fr(h)}$ の点を通る軸"
    else:
        ig, h = F(2 * a * a, 5), rng.choice([F(a), F(2 * a)])
        st = f"半径 ${a}$ の一様な球(質量 $M$)の, 中心を通る軸のまわりの慣性モーメントは $\\dfrac25M\\cdot {a}^2$ である. これと平行で, 中心から距離 ${tex_fr(h)}$ の点を通る軸"
    if k != "rect":
        h2 = h * h
    v = ig + h2
    Z = lambda z: (f"{'' if z == 1 else tex_fr(z)}M", str(F(z)))                                # noqa: E731
    bad = [(Z(h2), "重心を通る軸のまわりの慣性モーメントもたす."), (Z(abs(ig - h2)) if ig != h2 else (Z(2 * v)), "重心を通る軸から離れるほど, 慣性モーメントは大きくなる."), (Z(ig), "軸の位置が変わると, 慣性モーメントも変わる."), (Z(ig + (h if k != "rect" else h2 / 2)), "たすのは, 質量と, 軸の間の距離の**2乗**の積である."), (Z(ig + 2 * h2), "$I=I_G+Mh^2$ である."), (Z(2 * v), "計算を確かめよう."), (Z(ig + h2 / 4), "軸の間の距離を確かめよう.")]
    return mk("平行軸の定理", HI, st + "のまわりの慣性モーメントを求めよ.", Z(v), bad, ["重心を通る軸のまわりの慣性モーメントを $I_G$, 軸の間の距離を $h$ とすると $I=I_G+Mh^2$."] + (["頂点と中心の距離の2乗は $\\left(\\dfrac{%d}{2}\\right)^2+\\left(\\dfrac{%d}{2}\\right)^2$." % (a, b)] if k == "rect" else []),
              [f"$I={Z(ig)[0]}+{Z(h2)[0]}={Z(v)[0]}$."], dict(ig=ig, h2=h2), trace(f"{float(ig)}+x**2", (0, 1.4 * float(h2) ** 0.5), 0.3 * float(h2) ** 0.5, note="横軸は, 重心を通る軸からの距離 h. 縦軸は慣性モーメント(M = 1)."))


def g_roll(rng):
    nm, k, tx = rng.choice([("細い輪", F(1), "Ma^2"), ("円板", F(1, 2), r"\dfrac12Ma^2"), ("球", F(2, 5), r"\dfrac25Ma^2"), ("薄い球殻", F(2, 3), r"\dfrac23Ma^2"), ("厚い円筒", F(5, 8), r"\dfrac58Ma^2"), ("厚い円筒", F(3, 4), r"\dfrac34Ma^2")])
    d, s = rng.choice([(30, F(1, 2)), (0, F(1))])
    v = s / (1 + k)
    T = lambda z: (f"{'' if z == 1 else tex_fr(z)}g" + ("" if d else r"\sin\varphi"), str(F(z)))    # noqa: E731
    bad = [(T(s), "これは, 回転せずになめらかにすべる場合である."), (T(s * k if k != 1 else s * F(1, 3)), "$1+\\dfrac{I}{Ma^2}$ で割る."), (T(s * (1 + k)), "かけるのではなく, 割る."), (T(s * k / (1 + k)), "運動方程式から摩擦力を消去しよう."), (T(s / k if k != 1 else s * F(2, 3)), "$1+\\dfrac{I}{Ma^2}$ の $1$ を忘れている." if k != 1 else "計算を確かめよう."), (T(v / 2), "計算を確かめよう.")]
    ang = f"${d}^\\circ$" if d else "$\\varphi$"
    return mk("斜面を転がる物体の加速度", HI, f"水平面と角 {ang} をなす斜面を, 質量 $M$, 半径 $a$ の{nm}がすべらずに転がり落ちる. 中心軸のまわりの慣性モーメントが $I={tx}$ であるとき, 重心の加速度を求めよ. ただし, 重力加速度を $g$ とする.", T(v), bad, [f"摩擦力を $F$ として $M\\dfrac{{dv}}{{dt}}=Mg\\sin {'30^' + chr(92) + 'circ' if d else chr(92) + 'varphi'}-F$, $I\\dfrac{{d\\omega}}{{dt}}=aF$, $v=a\\omega$.", "$F=\\dfrac{I}{a^2}\\dfrac{dv}{dt}$ となる."],
              [f"$F$ を消去すると $\\left(M+\\dfrac{{I}}{{a^2}}\\right)\\dfrac{{dv}}{{dt}}=Mg\\sin {'30^' + chr(92) + 'circ' if d else chr(92) + 'varphi'}$.", f"$\\dfrac{{dv}}{{dt}}=\\dfrac{{{'g' + chr(92) + 'sin 30^' + chr(92) + 'circ' if d else 'g' + chr(92) + 'sin' + chr(92) + 'varphi'}}}{{1+{tex_fr(k)}}}={T(v)[0]}$."], dict(k=k, s=s), trace("1/(1+x)", (0, 1.2), 0.1, note="横軸は I/(Ma²), 縦軸は, 加速度が g sin φ の何倍か."))


def g_gauss(rng):
    n, r = rng.choice([0, 1, 2, 3, 4, 5]), rng.choice([1, 2, 3])
    a = r * r if n % 2 == 0 else rng.choice([1, 2, 3, 4])
    if n in (0, 1) and a == 1:
        raise Retry
    av = f"{co1(a)}v^2"
    if n % 2 == 0:
        c = {0: F(1, 2), 2: F(1, 4), 4: F(3, 8)}[n] / r ** (n + 1)
        Z = lambda z: ((lambda z: (rf"{'' if z.numerator == 1 else z.numerator}\sqrt\pi" if z.denominator == 1 else rf"\dfrac{{{'' if z.numerator == 1 else z.numerator}\sqrt\pi}}{{{z.denominator}}}"))(F(z)), f"({F(z)})*sqrt(pi)")   # noqa: E731
    else:
        c = {1: F(1, 2), 3: F(1, 2), 5: F(1)}[n] / a ** ((n + 1) // 2)
        Z = num
    bad = [(Z(2 * c), "積分の範囲は $0$ からである." if n % 2 == 0 else "$dv$ を $ds$ になおすときの $\\dfrac12$ を忘れている."), (Z(c * a if a > 1 else c / 2), f"$v^2$ の係数 ${a}$ の累乗を確かめよう." if a > 1 else "計算を確かめよう."), (Z(c / a if a > 1 else 4 * c), f"$v^2$ の係数 ${a}$ の累乗を確かめよう." if a > 1 else "部分積分を確かめよう."), ((rf"{'' if c == 1 else tex_fr(c)}\pi", f"({c})*pi"), "$\\sqrt\\pi$ が現れるのは $v$ の偶数乗のとき, 奇数乗のときは置換積分で計算できる."), (Z(c / 2), "計算を確かめよう."), (Z(3 * c), "部分積分を確かめよう.")]
    vn = "" if n == 0 else "v" if n == 1 else f"v^{n}"
    hint = ["$\\displaystyle\\int_0^\\infty e^{-v^2}dv=\\dfrac{\\sqrt\\pi}{2}$ を利用する."] + ([f"${r}v=t$ とおく."] if n == 0 else ["部分積分で $v$ の次数を下げる: $v^%d e^{-av^2}=%s\\cdot ve^{-av^2}$." % (n, "v^%d" % (n - 1) if n > 2 else "v")]) if n % 2 == 0 else [f"${av}=s$ とおくと, $v\\,dv=\\dfrac{{1}}{{{2 * a}}}ds$.", "$\\displaystyle\\int_0^\\infty s^ke^{-s}ds=k!$."]
    w = (3.2 + 0.4 * n) / a ** 0.5
    e = f"x**{n}*exp(-{a}*x**2)" if n else f"exp(-{a}*x**2)"
    s2 = f"$\\displaystyle\\int_0^\\infty e^{{-{av}}}dv=\\dfrac{{\\sqrt\\pi}}{{{2 * r if r > 1 else 2}}}$" + ("." if n == 0 else f" と部分積分から, 値は ${Z(c)[0]}$.") if n % 2 == 0 else f"${av}=s$ とおくと $\\dfrac{{1}}{{{2 * a ** ((n + 1) // 2)}}}\\displaystyle\\int_0^\\infty {'' if n == 1 else 's' if n == 3 else 's^2'}e^{{-s}}ds={Z(c)[0]}$."
    return mk("気体分子の分布に現れる積分", HI, f"気体分子の速さの平均を求めるときには, $v$ の累乗と $e^{{-av^2}}$ の積の積分が現れる. 広義積分 $\\displaystyle\\int_0^\\infty {vn}e^{{-{av}}}dv$ の値を求めよ.", Z(c), bad, hint, [s2], dict(f=e), area(e, 0, round(w, 2)))


def g_ratio(rng):
    G = {"水素": 2, "ヘリウム": 4, "メタン": 16, "酸素": 32, "ネオン": 20, "アルゴン": 40, "ブタン": 58, "二酸化硫黄": 64, "キセノン": 131}
    L = [(p, q, F(r)) for p in G for q in G if p != q for r in (F(1, 2), F(1, 3), F(1, 4), F(2), F(4), F(3), F(5)) if r * r == F(G[q], G[p])]
    p, q, r = rng.choice(L)
    k = rng.choice([1, 1, 4])
    T = "同じ温度" if k == 1 else "絶対温度が"
    v = r * F(2 if k == 4 else 1)
    bad = [(num(1 / v if v != 1 else r), f"分子量が小さいほど速い. {p}が{q}の何倍かを求める."), (num(v * v if v != 1 else r * r), "平方根をとるのを忘れている."), (num(r if k == 4 else 2 * r), "温度の違いも考えよう." if k == 4 else "計算を確かめよう."), (num(4 * r if k == 4 else r / 2), "温度についても平方根をとる." if k == 4 else "計算を確かめよう."), (num(F(G[p], G[q])), "分子量の比の平方根が関係する."), (num(1 if v != 1 else 4), "分子の質量によって, 平均の速さは変わる."), (num(2 * v), "計算を確かめよう.")]
    st = f"気体分子の平均の速さは $\\overline v=\\sqrt{{\\dfrac{{8kT}}{{\\pi m}}}}$ ($m$ は分子の質量, $T$ は絶対温度, $k$ はボルツマン定数)である. " + (f"同じ温度の{p}(分子量 ${G[p]}$)と{q}(分子量 ${G[q]}$)がある. {p}の分子の平均の速さは, {q}の分子の何倍か." if k == 1 else f"{p}(分子量 ${G[p]}$)の絶対温度が, {q}(分子量 ${G[q]}$)の絶対温度の $4$ 倍であるとき, {p}の分子の平均の速さは, {q}の分子の何倍か.")
    al = (1.0, float(F(G[p], G[q]) / k))
    f = lambda a: f"{4 * a ** 1.5 / 3.141592653589793 ** 0.5}*x**2*exp(-{a}*x**2)"                # noqa: E731
    return mk("分子の平均の速さの比", HI, st, num(v), bad, ["$\\overline v$ は $\\sqrt{\\dfrac Tm}$ に比例する. $m$ の比は分子量の比に等しい."],
              [f"$\\sqrt{{\\dfrac{{{f'4{chr(92)}cdot ' if k == 4 else ''}{G[q]}}}{{{G[p]}}}}}={tex_fr(v)}$."], dict(mp=G[p], mq=G[q], k=k), dict(kind="trace", fs=[[f(al[1]), rf"\text{{{p}}}"], [f(al[0]), rf"\text{{{q}}}"]], x=[0.0, round(3.2 / min(al) ** 0.5, 2)], t=1.0, choose=True, note="横軸は速さ(右辺の定数を簡単にしたもの), 縦軸は速さの分布."))


def _reg(*a):
    return [ProblemType(*z) for z in a]


REGISTRY_PW = _reg(("pw_read", "正弦波の式", LO, g_read), ("pw_beat", "うなり", LO, g_beat), ("pw_stand", "定常波の式", HI, g_stand), ("pw_node", "定常波の節", HI, g_node))
REGISTRY_PF = _reg(("pf_force", "位置エネルギーから力を求める", LO, g_force), ("pf_stable", "安定なつりあいの位置", HI, g_stable), ("pf_energy", "力学的エネルギー保存則", HI, g_energy))
REGISTRY_PK = _reg(("pk_work", "変わる力のする仕事", LO, g_work), ("pk_iso", "等温変化で気体がする仕事", LO, g_iso), ("pk_spring", "ばねを伸ばす仕事", HI, g_spring), ("pk_inf", "無限に遠くまで動かす仕事", HI, g_inf), ("pk_adi", "断熱変化で気体がする仕事", HI, g_adi))
REGISTRY_PA = _reg(("pa_rel", "1次近似と変化の割合", LO, g_rel), ("pa_quad", "2次の項までの近似", HI, g_quad))
REGISTRY_PD = _reg(("pd_term", "終端速度", LO, g_term), ("pd_solve", "抵抗を受ける物体の速度", HI, g_dragv), ("pd_stop", "止まるまでに進む距離", HI, g_stop), ("pd_baro", "高さと気圧", HI, g_baro))
REGISTRY_PS = _reg(("ps_period", "ばねの振動の周期", LO, g_period), ("ps_init", "単振動の初期条件", HI, g_init), ("ps_kind", "振動しなくなる境目", HI, g_kind), ("ps_damp", "減衰振動", HI, g_damp))
REGISTRY_PT = _reg(("pt_rate", "変化の割合と全微分", LO, g_rate), ("pt_cons", "位置エネルギーと保存力", HI, g_cons), ("pt_path", "動く物体の位置エネルギーの変化率", HI, g_path))
REGISTRY_PP = _reg(("pp_speed", "波の速さ", LO, g_speed), ("pp_heat", "熱伝導方程式", HI, g_heat), ("pp_wsol", "波動方程式の解", HI, g_wsol), ("pp_crit", "実在の気体の臨界点", HI, g_crit))
REGISTRY_PI = _reg(("pi_rect", "長方形の板の慣性モーメント", LO, g_rect), ("pi_ring", "円環の板の慣性モーメント", HI, g_ring), ("pi_axis", "平行軸の定理", HI, g_axis), ("pi_roll", "斜面を転がる物体の加速度", HI, g_roll), ("pi_gauss", "気体分子の分布に現れる積分", HI, g_gauss), ("pi_ratio", "分子の平均の速さの比", HI, g_ratio))


def tab_wave():
    render("phw", REGISTRY_PW, "演習 — 物理への応用(波の重ね合わせ)", IIA)


def tab_force():
    render("phf", REGISTRY_PF, "演習 — 物理への応用(位置エネルギーと力)", IIA)


def tab_work():
    render("phk", REGISTRY_PK, "演習 — 物理への応用(仕事)", IIA)


def tab_approx():
    render("pha", REGISTRY_PA, "演習 — 物理への応用(近似)", IIIA)


def tab_drag():
    render("phd", REGISTRY_PD, "演習 — 物理への応用(空気抵抗と気圧)", IIIA)


def tab_spring():
    render("phs", REGISTRY_PS, "演習 — 物理への応用(ばねの振動)", IIIA)


def tab_state():
    render("pht", REGISTRY_PT, "演習 — 物理への応用(状態方程式と保存力)", IIIB)


def tab_pde():
    render("php", REGISTRY_PP, "演習 — 物理への応用(波・熱・気体)", IIIB)


def tab_inertia():
    render("phi", REGISTRY_PI, "演習 — 物理への応用(慣性モーメントと気体分子)", IV)
