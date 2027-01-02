"""数学IIIA 4章 2節 1. 微分方程式の解, 2. 線形微分方程式, 3. 定数係数斉次線形微分方程式"""
import numpy as np
import plotly.graph_objects as go
import streamlit as st

from common import C1, C2, C3, C4, GRAY, layout, show
from topics.int_basic import _dot, _line

ANY2 = "$C_1,\\ C_2$ は任意定数とする."


def cut(t, x, m):
    """図の範囲から大きくはみ出す所をのぞく"""
    k = np.isfinite(x) & (np.abs(x) < m)
    return t[k], x[k]


def sg(v, d=2):
    """式の途中に書く数(符号つき)"""
    return f"{'-' if v < 0 else '+'}{abs(v):.{d}f}"


def lin2(a, f, b, g, d=2):
    """a f + b g の TeX(a, b は小数)"""
    return f"{a + 0.0:.{d}f}{f}{sg(b, d)}{g}"


# ------------------------------------------------------------
# 1. 微分方程式の解
# ------------------------------------------------------------
def _td_def():
    st.subheader("2階微分方程式の一般解と特殊解")
    st.markdown("2階微分方程式の解で, **2個の任意定数をふくむ**ものを**一般解**という. 例えば")
    st.latex(r"\frac{d^2x}{dt^2}=9x\quad\text{の一般解は}\quad x=C_1e^{3t}+C_2e^{-3t}")
    st.markdown("である. 実際, $\\dfrac{dx}{dt}=3C_1e^{3t}-3C_2e^{-3t}$, $\\dfrac{d^2x}{dt^2}=9C_1e^{3t}+9C_2e^{-3t}=9x$ となる. 任意定数に特別な値を代入した解を**特殊解**という. 任意定数が2個あるので, 特殊解を決めるには**条件が2個**必要である.")
    st.markdown("| 条件 | 指定する値 | 例 |\n|:-:|:-:|:-:|\n| **初期条件** | 1つの $t$ の値での $x$ と $\\dfrac{dx}{dt}$ | $t=0$ のとき $x=2,\\ \\dfrac{dx}{dt}=0$ |\n| **境界条件** | 異なる $t$ の値での $x$ | $t=0$ のとき $x=1$, $t=1$ のとき $x=0$ |")
    st.caption("初期条件は, 物体の運動でいえば「最初の位置と最初の速度」である.")


def _td_ex():
    with st.container(border=True):
        st.markdown("**例1** $\\dfrac{d^2x}{dt^2}=-9x$ の一般解は $x=C_1\\cos 3t+C_2\\sin 3t$ である ($\\dfrac{dx}{dt}=-3C_1\\sin 3t+3C_2\\cos 3t$).")
        st.markdown("(1) 初期条件「$t=0$ のとき $x=2,\\ \\dfrac{dx}{dt}=6$」: $2=C_1$, $6=3C_2$ より $C_1=2,\\ C_2=2$. 特殊解は $x=2\\cos 3t+2\\sin 3t$.")
        st.markdown("(2) 境界条件「$t=0$ のとき $x=1$, $t=\\dfrac{\\pi}{6}$ のとき $x=-2$」: $1=C_1$, $-2=C_2$ より, 特殊解は $x=\\cos 3t-2\\sin 3t$.")


def _td_fig():
    st.subheader("初期条件で解を選ぶ")
    c1, c2 = st.columns(2)
    with c1:
        x0 = st.slider("$t=0$ での $x$", -2.0, 2.0, 1.0, 0.25, key="td_x0")
    with c2:
        v0 = st.slider("$t=0$ での $\\dfrac{dx}{dt}$", -6.0, 6.0, 3.0, 0.5, key="td_v0")
    t = np.linspace(-1, 5, 700)
    fig = go.Figure()
    for i, v in enumerate((-6, -3, 0, 3, 6)):
        fig.add_trace(_line(t, x0 * np.cos(3 * t) + v / 3 * np.sin(3 * t), "同じ点を通る解" if i == 0 else None, C3, 1))
    fig.add_trace(_line(t, x0 * np.cos(3 * t) + v0 / 3 * np.sin(3 * t), "初期条件を満たす解", C1, 3.5))
    fig.add_trace(_line([-0.5, 0.5], [x0 - 0.5 * v0, x0 + 0.5 * v0], "最初の傾き", C2, 2.5))
    fig.add_trace(_dot(0, x0, "最初の点"))
    layout(fig, height=380, xlab="t", ylab="x", xrange=(-1, 5), yrange=(-3.2, 3.2))
    show(fig, key="td_fig")
    st.latex(rf"\frac{{d^2x}}{{dt^2}}=-9x\ \text{{の特殊解}}\quad x={lin2(x0, chr(92) + 'cos 3t', v0 / 3, chr(92) + 'sin 3t')}")
    st.caption("通る点を決めただけでは, 解は1つに決まらない. 傾きも決めると, ただ1つに決まる. 境界条件の場合は, 解がないことや, 1つに決まらないこともある.")


def _td_practice():
    st.subheader("練習問題")
    st.markdown(
        "**問1** 微分方程式 $t^2\\dfrac{d^2x}{dt^2}=6x$ について, 次の問いに答えよ.\n\n"
        "(1) $x=C_1t^3+\\dfrac{C_2}{t^2}$ ($C_1,\\ C_2$ は任意定数)は一般解であることを示せ.\n\n"
        "(2) 初期条件「$t=1$ のとき $x=3,\\ \\dfrac{dx}{dt}=-1$」を満たす解を求めよ.\n\n"
        "**問2** $\\dfrac{d^2x}{dt^2}=x$ の一般解は $x=C_1e^t+C_2e^{-t}$ である. 境界条件「$t=0$ のとき $x=0$, $t=\\log 2$ のとき $x=3$」を満たす解を求めよ.")
    if st.toggle("解答・解説を表示", key="pr_td"):
        st.markdown(
            "**答1** (1) $\\dfrac{dx}{dt}=3C_1t^2-\\dfrac{2C_2}{t^3}$, $\\dfrac{d^2x}{dt^2}=6C_1t+\\dfrac{6C_2}{t^4}$ より $t^2\\dfrac{d^2x}{dt^2}=6C_1t^3+\\dfrac{6C_2}{t^2}=6x$. 任意定数を2個ふくむので一般解である.\n\n"
            "(2) $C_1+C_2=3$, $3C_1-2C_2=-1$ より $C_1=1,\\ C_2=2$. $x=t^3+\\dfrac{2}{t^2}$.\n\n"
            "**答2** $C_1+C_2=0$, $2C_1+\\dfrac12C_2=3$ より $C_1=2,\\ C_2=-2$. $x=2e^t-2e^{-t}$.")


def tab_solution():
    _td_def()
    _td_ex()
    _td_fig()
    _td_practice()


# ------------------------------------------------------------
# 2. 線形微分方程式
# ------------------------------------------------------------
def _lw_def():
    st.subheader("2階線形微分方程式")
    st.markdown("$p(t),\\ q(t),\\ r(t)$ を, ある区間で連続な関数とするとき")
    st.latex(r"\frac{d^2x}{dt^2}+p(t)\frac{dx}{dt}+q(t)x=r(t)")
    st.markdown("の形の微分方程式を**2階線形微分方程式**という. $r(t)=0$ のとき**斉次**, そうでないとき**非斉次**という. 左辺を $L(x)$ と書くと, 微分の性質から")
    st.latex(r"L(C_1x_1+C_2x_2)=C_1L(x_1)+C_2L(x_2)")
    st.markdown("が成り立つ. したがって, $x_1,\\ x_2$ が斉次の方程式 $L(x)=0$ の解ならば, $C_1x_1+C_2x_2$ も $L(x)=0$ の解である. 解を**定数倍してたす**と, また解になる.")


def _lw_fig():
    st.subheader("解を重ね合わせる")
    st.markdown("$\\dfrac{d^2x}{dt^2}+\\dfrac{dx}{dt}-2x=0$ は, $e^t$ と $e^{-2t}$ を解にもつ. 定数倍の和も解であることを, 左辺を計算して確かめよう.")
    c1, c2 = st.columns(2)
    with c1:
        a = st.slider("$C_1$", -2.0, 2.0, 1.0, 0.25, key="lw_a")
    with c2:
        b = st.slider("$C_2$", -2.0, 2.0, -1.0, 0.25, key="lw_b")
    t = np.linspace(-1, 2, 300)
    u, v = a * np.exp(t), b * np.exp(-2 * t)
    fig = go.Figure()
    fig.add_trace(_line(t, u, "C₁ eᵗ", C3, 1.5, "dash"))
    fig.add_trace(_line(t, v, "C₂ e⁻²ᵗ", C4, 1.5, "dash"))
    fig.add_trace(_line(t, u + v, "和", C1, 3.5))
    layout(fig, height=360, xlab="t", ylab="x", xrange=(-1, 2), yrange=(-8, 8))
    show(fig, key="lw_fig")
    s = float(np.exp(0.5)), float(np.exp(-1.0))
    x, d1, d2 = a * s[0] + b * s[1], a * s[0] - 2 * b * s[1], a * s[0] + 4 * b * s[1]
    st.markdown(f"$t=0.5$ のとき $x={x:.3f}$, $\\dfrac{{dx}}{{dt}}={d1:.3f}$, $\\dfrac{{d^2x}}{{dt^2}}={d2:.3f}$ で, 左辺は ${d2:.3f}{sg(d1, 3)}-2\\times({x:.3f})\\fallingdotseq 0$.")


def _lw_wron():
    st.subheader("線形独立とロンスキアン")
    st.markdown("2つの関数 $u(t),\\ v(t)$ について, $c_1u(t)+c_2v(t)$ が恒等的に $0$ になるのが $c_1=c_2=0$ のときだけであるとき, $u,\\ v$ は**線形独立**であるという. そうでないとき**線形従属**という. 線形従属とは, 一方が他方の定数倍になっていることである.")
    st.markdown("$u,\\ v$ の**ロンスキアン**を, 次の行列式で定める.")
    st.latex(r"W(u,\ v)=\begin{vmatrix}u&v\\[1mm]\dfrac{du}{dt}&\dfrac{dv}{dt}\end{vmatrix}=u\frac{dv}{dt}-\frac{du}{dt}v")
    st.info("$W(u,\\ v)$ が恒等的には $0$ でないとき, $u(t)$ と $v(t)$ は線形独立である.")
    with st.container(border=True):
        st.markdown("**例1** $u=e^{2t},\\ v=e^{5t}$ のとき")
        st.latex(r"W=\begin{vmatrix}e^{2t}&e^{5t}\\2e^{2t}&5e^{5t}\end{vmatrix}=5e^{7t}-2e^{7t}=3e^{7t}\neq 0")
        st.markdown("よって, 線形独立である. 一方, $u=e^t,\\ v=e^{t+1}$ は $v=e\\cdot u$ なので線形従属で, $W=0$ である.")


def _lw_gen():
    st.subheader("一般解の形")
    st.markdown("**斉次の場合** $u_1,\\ u_2$ が $L(x)=0$ の**線形独立な解**ならば, 一般解は $x=C_1u_1+C_2u_2$ である.")
    st.markdown("**非斉次の場合** $L(x)=r(t)$ の1つの解を $x_1$, 任意の解を $x$ とすると, $L(x-x_1)=r(t)-r(t)=0$ となるので, $x-x_1$ は斉次の方程式の解である. よって, 一般解は")
    st.latex(r"x=\underbrace{x_1}_{\text{非斉次の1つの解}}+\underbrace{C_1u_1+C_2u_2}_{\text{斉次の一般解}}")
    with st.container(border=True):
        st.markdown("**例2** $\\dfrac{d^2x}{dt^2}+\\dfrac{dx}{dt}-2x=-4t$ は, $x=2t+1$ を解にもつ (左辺 $=0+2-2(2t+1)=-4t$). 斉次の方程式の線形独立な解は $e^t,\\ e^{-2t}$ なので, 一般解は $x=2t+1+C_1e^t+C_2e^{-2t}$.")
    st.warning("任意定数は, 斉次の解 $u_1,\\ u_2$ だけにつける. $x_1$ を $2$ 倍すると, 右辺も $2$ 倍になるので, もとの方程式の解ではなくなる.")


def _lw_practice():
    st.subheader("練習問題")
    st.markdown(
        "**問1** ロンスキアンを求めて, 次の2つの関数が線形独立であることを示せ. (1) $e^{-t},\\ te^{-t}$　(2) $\\cos 2t,\\ \\sin 2t$\n\n"
        "**問2** 微分方程式 $\\dfrac{d^2x}{dt^2}+4x=8t^2$ について, 次の問いに答えよ.\n\n"
        "(1) $x=2t^2-1$ は解であることを示せ.　(2) $\\cos 2t,\\ \\sin 2t$ が $\\dfrac{d^2x}{dt^2}+4x=0$ の解であることを用いて, 一般解を求めよ.")
    if st.toggle("解答・解説を表示", key="pr_lw"):
        st.markdown(
            "**答1** (1) $W=e^{-t}(1-t)e^{-t}-(-e^{-t})te^{-t}=e^{-2t}\\neq 0$. (2) $W=\\cos 2t\\cdot 2\\cos 2t-(-2\\sin 2t)\\sin 2t=2\\neq 0$. どちらも線形独立である.\n\n"
            "**答2** (1) $\\dfrac{d^2x}{dt^2}=4$ より, 左辺 $=4+4(2t^2-1)=8t^2$. (2) 問1 (2) より $\\cos 2t,\\ \\sin 2t$ は線形独立なので, $x=2t^2-1+C_1\\cos 2t+C_2\\sin 2t$ ($C_1,\\ C_2$ は任意定数).")


def tab_linear2():
    _lw_def()
    _lw_fig()
    _lw_wron()
    _lw_gen()
    _lw_practice()


# ------------------------------------------------------------
# 3. 定数係数斉次線形微分方程式
# ------------------------------------------------------------
def _cq_method():
    st.subheader("特性方程式")
    st.markdown("$a,\\ b$ を実数の定数とする. 微分方程式 $\\dfrac{d^2x}{dt^2}+a\\dfrac{dx}{dt}+bx=0$ に $x=e^{\\lambda t}$ ($\\lambda$ は定数)を代入すると")
    st.latex(r"(\lambda^2+a\lambda+b)e^{\lambda t}=0")
    st.markdown("となる. よって, 2次方程式 $\\lambda^2+a\\lambda+b=0$ の解 $\\lambda$ をとれば, $x=e^{\\lambda t}$ は解になる. この2次方程式を**特性方程式**という. 一般解は, 特性方程式の解によって次の3つに分かれる.")
    st.markdown("| 特性方程式の解 | 線形独立な2つの解 | 一般解 |\n|:-:|:-:|:-:|\n| 異なる2つの実数解 $\\alpha,\\ \\beta$ | $e^{\\alpha t},\\ e^{\\beta t}$ | $x=C_1e^{\\alpha t}+C_2e^{\\beta t}$ |\n| 2重解 $\\alpha$ | $e^{\\alpha t},\\ te^{\\alpha t}$ | $x=(C_1+C_2t)e^{\\alpha t}$ |\n| 異なる2つの虚数解 $p\\pm qi$ | $e^{pt}\\cos qt,\\ e^{pt}\\sin qt$ | $x=e^{pt}(C_1\\cos qt+C_2\\sin qt)$ |")
    st.markdown("**2重解のとき** もう1つの解は, 定数変化法で見つかる. $x=ue^{\\alpha t}$ を代入すると $\\dfrac{d^2u}{dt^2}=0$ となり, $u=C_1+C_2t$ を得る.")
    st.markdown("**虚数解のとき** オイラーの公式より $e^{(p\\pm qi)t}=e^{pt}(\\cos qt\\pm i\\sin qt)$. この2つの和を $2$ で, 差を $2i$ で割ると, 実数の解 $e^{pt}\\cos qt,\\ e^{pt}\\sin qt$ になる.")


def _cq_ex():
    with st.container(border=True):
        st.markdown("**例1** 次の微分方程式の一般解を求める. " + ANY2)
        st.markdown("(1) $\\dfrac{d^2x}{dt^2}-\\dfrac{dx}{dt}-6x=0$. $\\lambda^2-\\lambda-6=0$ より $\\lambda=3,\\ -2$. $x=C_1e^{3t}+C_2e^{-2t}$.")
        st.markdown("(2) $\\dfrac{d^2x}{dt^2}-10\\dfrac{dx}{dt}+25x=0$. $\\lambda^2-10\\lambda+25=0$ より $\\lambda=5$ (2重解). $x=(C_1+C_2t)e^{5t}$.")
        st.markdown("(3) $\\dfrac{d^2x}{dt^2}+4\\dfrac{dx}{dt}+13x=0$. $\\lambda^2+4\\lambda+13=0$ より $\\lambda=-2\\pm 3i$. $x=e^{-2t}(C_1\\cos 3t+C_2\\sin 3t)$.")


def respond(a, b, t):
    """x'' + a x' + b x = 0, x(0) = 1, x'(0) = 0 の解と, その型・TeX"""
    D = a * a - 4 * b
    if abs(D) < 1e-9:
        r = -a / 2
        return (1 - r * t) * np.exp(r * t), "2重解", rf"\lambda={r + 0.0:.2f}", rf"x=(C_1+C_2t)e^{{{r + 0.0:.2f}t}}", [(r, 0.0)]
    if D > 0:
        r, s = (-a + D ** 0.5) / 2, (-a - D ** 0.5) / 2
        return (r * np.exp(s * t) - s * np.exp(r * t)) / (r - s), "異なる2つの実数解", rf"\lambda={r + 0.0:.2f},\ {s + 0.0:.2f}", rf"x=C_1e^{{{r + 0.0:.2f}t}}+C_2e^{{{s + 0.0:.2f}t}}", [(r, 0.0), (s, 0.0)]
    p, q = -a / 2, (-D) ** 0.5 / 2
    return (np.exp(p * t) * (np.cos(q * t) - p / q * np.sin(q * t)), "異なる2つの虚数解", rf"\lambda={p + 0.0:.2f}\pm {q:.2f}i",
            rf"x=e^{{{p + 0.0:.2f}t}}(C_1\cos {q:.2f}t+C_2\sin {q:.2f}t)", [(p, q), (p, -q)])


def _cq_fig():
    st.subheader("特性方程式の解と, 解の動き")
    st.markdown("$a$ と $b$ を動かして, 特性方程式の解の位置(左の図, 複素数平面)と, 初期条件「$t=0$ のとき $x=1,\\ \\dfrac{dx}{dt}=0$」を満たす解のグラフ(右の図)を見比べよう.")
    c1, c2 = st.columns(2)
    with c1:
        a = st.slider("$a$", -1.0, 6.0, 1.0, 0.5, key="cq_a")
    with c2:
        b = st.slider("$b$", -2.0, 9.0, 4.0, 0.25, key="cq_b")
    t = np.linspace(0, 8, 900)
    x, kind, lam, tex, pts = respond(a, b, t)
    with c1:
        f1 = go.Figure()
        f1.add_trace(_line([-6, 2], [0, 0], None, GRAY, 1))
        f1.add_trace(_line([0, 0], [-4, 4], None, GRAY, 1))
        f1.add_trace(go.Scatter(x=[z[0] for z in pts], y=[z[1] for z in pts], mode="markers", marker=dict(size=13, color=C2), name="λ"))
        layout(f1, height=330, xlab="実部", ylab="虚部", xrange=(-6, 2), yrange=(-4, 4), legend=False)
        show(f1, key="cq_f1")
    with c2:
        f2 = go.Figure()
        f2.add_trace(_line(*cut(t, x, 30), "x", C1, 3))
        layout(f2, height=330, xlab="t", ylab="x", xrange=(0, 8), yrange=(-2, 2), legend=False)
        show(f2, key="cq_f2")
    st.markdown(f"特性方程式の解は, **{kind}** ${lam}$. 一般解は ${tex}$.")
    st.caption("実部が負なら, 時間とともに 0 に近づく. 虚部があると振動し, 虚部が大きいほど速く振動する. ばねの振動では, a が抵抗, b がばねの強さにあたる.")


def _cq_practice():
    st.subheader("練習問題")
    st.markdown(
        "**問1** 次の微分方程式の一般解を求めよ. " + ANY2 + "\n\n"
        "(1) $\\dfrac{d^2x}{dt^2}+3\\dfrac{dx}{dt}-10x=0$　(2) $\\dfrac{d^2x}{dt^2}-7\\dfrac{dx}{dt}=0$　(3) $\\dfrac{d^2x}{dt^2}+8\\dfrac{dx}{dt}+16x=0$\n\n"
        "(4) $\\dfrac{d^2x}{dt^2}+2x=0$　(5) $\\dfrac{d^2x}{dt^2}-6\\dfrac{dx}{dt}+10x=0$　(6) $\\dfrac{d^2x}{dt^2}-4\\dfrac{dx}{dt}+x=0$\n\n"
        "**問2** $\\dfrac{d^2x}{dt^2}+2\\dfrac{dx}{dt}+x=0$ の解のうち, 初期条件「$t=0$ のとき $x=3,\\ \\dfrac{dx}{dt}=-1$」を満たすものを求めよ.")
    if st.toggle("解答・解説を表示", key="pr_cq"):
        st.markdown(
            "**答1** (1) $\\lambda=2,\\ -5$. $x=C_1e^{2t}+C_2e^{-5t}$. (2) $\\lambda=0,\\ 7$. $x=C_1+C_2e^{7t}$. (3) $\\lambda=-4$ (2重解). $x=(C_1+C_2t)e^{-4t}$. "
            "(4) $\\lambda=\\pm\\sqrt2\\,i$. $x=C_1\\cos\\sqrt2\\,t+C_2\\sin\\sqrt2\\,t$. (5) $\\lambda=3\\pm i$. $x=e^{3t}(C_1\\cos t+C_2\\sin t)$. (6) $\\lambda=2\\pm\\sqrt3$. $x=C_1e^{(2+\\sqrt3)t}+C_2e^{(2-\\sqrt3)t}$.\n\n"
            "**答2** $\\lambda=-1$ (2重解)より $x=(C_1+C_2t)e^{-t}$, $\\dfrac{dx}{dt}=(C_2-C_1-C_2t)e^{-t}$. $C_1=3$, $C_2-C_1=-1$ より $C_2=2$. $x=(3+2t)e^{-t}$.")


def tab_const():
    _cq_method()
    _cq_ex()
    _cq_fig()
    _cq_practice()
