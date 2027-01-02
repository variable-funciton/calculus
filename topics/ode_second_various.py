"""数学IIIA 4章 2節 4. 定数係数非斉次線形微分方程式, 5. いろいろな線形微分方程式, コラム 微分方程式による現象の解析"""
import numpy as np
import plotly.graph_objects as go
import streamlit as st

from common import C1, C2, C3, C4, GRAY, layout, show
from topics.int_basic import _dot, _line
from topics.ode_second import ANY2, cut


# ------------------------------------------------------------
# 4. 定数係数非斉次線形微分方程式
# ------------------------------------------------------------
def _uc_method():
    st.subheader("未定係数法")
    st.markdown("$a,\\ b$ を定数とする. 非斉次の微分方程式 $\\dfrac{d^2x}{dt^2}+a\\dfrac{dx}{dt}+bx=r(t)$ の一般解は, **(1つの解) + (斉次の一般解)** である. 1つの解を見つけるには, $r(t)$ と同じ種類の関数に係数をつけて解の形を**予想**し, 代入して係数を決めるとよい. この方法を**未定係数法**という.")
    st.markdown("| 右辺 $r(t)$ | 予想する解の形 |\n|:-:|:-:|\n| $n$ 次の多項式 | $A_nt^n+\\cdots+A_1t+A_0$ |\n| $ce^{\\alpha t}$ | $Ae^{\\alpha t}$ |\n| $c_1\\cos\\alpha t+c_2\\sin\\alpha t$ | $A\\cos\\alpha t+B\\sin\\alpha t$ |")
    st.caption("何回微分しても, 予想した形の中におさまることが大切である. そのため, 多項式では低い次数の項も, 三角関数では cos と sin の両方を入れる.")


def _uc_ex():
    with st.container(border=True):
        st.markdown("**例1** $\\dfrac{d^2x}{dt^2}-\\dfrac{dx}{dt}-2x=4t^2$. 斉次の一般解は, $\\lambda^2-\\lambda-2=0$ の解 $\\lambda=2,\\ -1$ より $C_1e^{2t}+C_2e^{-t}$. 1つの解を $x=At^2+Bt+C$ と予想して代入すると")
        st.latex(r"-2At^2+(-2A-2B)t+(2A-B-2C)=4t^2")
        st.markdown("両辺の係数を比べて $A=-2,\\ B=2,\\ C=-3$. 一般解は $x=-2t^2+2t-3+C_1e^{2t}+C_2e^{-t}$.")
    with st.container(border=True):
        st.markdown("**例2** $\\dfrac{d^2x}{dt^2}+4\\dfrac{dx}{dt}+4x=18e^t$. 斉次の一般解は $(C_1+C_2t)e^{-2t}$. $x=Ae^t$ と予想して代入すると $(1+4+4)Ae^t=18e^t$, $A=2$. 一般解は $x=2e^t+(C_1+C_2t)e^{-2t}$.")
    with st.container(border=True):
        st.markdown("**例3** $\\dfrac{d^2x}{dt^2}+3\\dfrac{dx}{dt}+2x=10\\sin t$. 斉次の一般解は $C_1e^{-t}+C_2e^{-2t}$. $x=A\\cos t+B\\sin t$ と予想して代入すると")
        st.latex(r"(A+3B)\cos t+(-3A+B)\sin t=10\sin t")
        st.markdown("$A+3B=0,\\ -3A+B=10$ を解いて $A=-3,\\ B=1$. 一般解は $x=-3\\cos t+\\sin t+C_1e^{-t}+C_2e^{-2t}$.")


def _uc_fig():
    st.subheader("係数をさがす")
    st.markdown("例3で, $x=A\\cos t+B\\sin t$ を左辺に代入したもの(青)が, 右辺 $10\\sin t$ (橙)に重なるように $A,\\ B$ を動かそう.")
    c1, c2 = st.columns(2)
    with c1:
        A = st.slider("$A$", -4.0, 4.0, 1.0, 0.5, key="uc_A")
    with c2:
        B = st.slider("$B$", -4.0, 4.0, 2.0, 0.5, key="uc_B")
    t = np.linspace(-1, 9, 500)
    fig = go.Figure()
    fig.add_trace(_line(t, 10 * np.sin(t), "右辺 10 sin t", C2, 5))
    fig.add_trace(_line(t, (A + 3 * B) * np.cos(t) + (B - 3 * A) * np.sin(t), "左辺", C1, 2.5))
    layout(fig, height=340, xlab="t", xrange=(-1, 9), yrange=(-20, 20))
    show(fig, key="uc_fig")
    st.markdown(f"左辺 $=({A + 3 * B:.1f})\\cos t+({B - 3 * A:.1f})\\sin t$")
    if abs(A + 3) + abs(B - 1) < 1e-9:
        st.success("重なった. これが1つの解である.")
    else:
        st.caption("A だけ, B だけを動かしても重ならない. cos と sin の両方が必要である.")


def _uc_over():
    st.subheader("補足: 予想した形が, 斉次の解と重なるとき")
    st.markdown("$\\dfrac{d^2x}{dt^2}-\\dfrac{dx}{dt}-2x=3e^{2t}$ で $x=Ae^{2t}$ と予想すると, 左辺は $0$ になってしまう. $e^{2t}$ が斉次の方程式の解だからである. このときは, $t$ を**かけて** $x=Ate^{2t}$ と予想する.")
    st.markdown("代入すると $3Ae^{2t}=3e^{2t}$, $A=1$ となり, $x=te^{2t}$ が1つの解である. それでも重なるとき(2重解のとき)は, $t^2$ をかける.")


def _uc_practice():
    st.subheader("練習問題")
    st.markdown(
        "**問1** 次の微分方程式の一般解を求めよ. " + ANY2 + "\n\n"
        "(1) $\\dfrac{d^2x}{dt^2}-3\\dfrac{dx}{dt}+2x=2t+1$　(2) $\\dfrac{d^2x}{dt^2}+9x=26e^{2t}$　(3) $\\dfrac{d^2x}{dt^2}+2\\dfrac{dx}{dt}+x=2\\cos t$\n\n"
        "**問2** $\\dfrac{d^2x}{dt^2}-x=3e^{2t}$ の解のうち, 初期条件「$t=0$ のとき $x=1,\\ \\dfrac{dx}{dt}=4$」を満たすものを求めよ.")
    if st.toggle("解答・解説を表示", key="pr_uc"):
        st.markdown(
            "**答1** (1) $x=At+B$ と予想すると $2At+(-3A+2B)=2t+1$, $A=1,\\ B=2$. $x=t+2+C_1e^t+C_2e^{2t}$. (2) $x=Ae^{2t}$ と予想すると $13A=26$, $A=2$. $x=2e^{2t}+C_1\\cos 3t+C_2\\sin 3t$. "
            "(3) $x=A\\cos t+B\\sin t$ と予想すると $2B\\cos t-2A\\sin t=2\\cos t$, $A=0,\\ B=1$. $x=\\sin t+(C_1+C_2t)e^{-t}$.\n\n"
            "**答2** 一般解は $x=e^{2t}+C_1e^t+C_2e^{-t}$. $1+C_1+C_2=1$, $2+C_1-C_2=4$ より $C_1=1,\\ C_2=-1$. $x=e^{2t}+e^t-e^{-t}$.")


def tab_nonhom():
    _uc_method()
    _uc_ex()
    _uc_fig()
    _uc_over()
    _uc_practice()


# ------------------------------------------------------------
# 5. いろいろな線形微分方程式
# ------------------------------------------------------------
def _sy_method():
    st.subheader("連立微分方程式")
    st.markdown("2つの関数 $x=x(t),\\ y=y(t)$ についての微分方程式の組を**連立微分方程式**という. 一方の関数を**消去**すると, 1つの関数についての2階微分方程式になる.")
    with st.container(border=True):
        st.markdown("**例1** 次の連立微分方程式の一般解を求める.")
        st.latex(r"\left\{\begin{aligned}\frac{dx}{dt}&=x+2y&&\cdots\ \text{①}\\ \frac{dy}{dt}&=3x+2y+4t&&\cdots\ \text{②}\end{aligned}\right.")
        st.markdown("①より $y=\\dfrac12\\left(\\dfrac{dx}{dt}-x\\right)$. 両辺を微分して $\\dfrac{dy}{dt}=\\dfrac12\\left(\\dfrac{d^2x}{dt^2}-\\dfrac{dx}{dt}\\right)$. これらを②に代入して整理すると")
        st.latex(r"\frac{d^2x}{dt^2}-3\frac{dx}{dt}-4x=8t")
        st.markdown("$\\lambda^2-3\\lambda-4=0$ の解は $\\lambda=4,\\ -1$. 1つの解を $x=At+B$ と予想すると $A=-2,\\ B=\\dfrac32$. よって")
        st.latex(r"x=-2t+\frac32+C_1e^{4t}+C_2e^{-t}")
        st.markdown("これを①から得た式に代入して, $y$ を求める.")
        st.latex(r"y=\frac12\left(\frac{dx}{dt}-x\right)=t-\frac74+\frac32C_1e^{4t}-C_2e^{-t}")
    st.warning("$x$ と $y$ の任意定数は**共通**である. $y$ を別に解いて, 新しい任意定数をつけてはいけない.")


SYS = {
    "$\\dfrac{dx}{dt}=-3x+y,\\ \\dfrac{dy}{dt}=x-3y$": (-3, 1, 1, -3),
    "$\\dfrac{dx}{dt}=-x-4y,\\ \\dfrac{dy}{dt}=4x-y$": (-1, -4, 4, -1),
    "$\\dfrac{dx}{dt}=x+2y,\\ \\dfrac{dy}{dt}=3x+2y$": (1, 2, 3, 2),
}


def flow(M, x0, y0, t):
    """連立微分方程式の解。exp(tM) を固有値で計算する(固有値は重ならない)"""
    w, V = np.linalg.eig(np.array([[M[0], M[1]], [M[2], M[3]]], dtype=complex))
    c = np.linalg.solve(V, np.array([x0, y0], dtype=complex))
    Z = (V * c) @ np.exp(np.outer(w, t))
    return Z[0].real, Z[1].real


def _sy_fig():
    st.subheader("2つの関数の動き")
    name = st.radio("連立微分方程式", list(SYS), key="sy_f")
    M = SYS[name]
    c1, c2 = st.columns(2)
    with c1:
        x0 = st.slider("$x(0)$", -3.0, 3.0, 2.0, 0.5, key="sy_x0")
    with c2:
        y0 = st.slider("$y(0)$", -3.0, 3.0, -1.0, 0.5, key="sy_y0")
    t = np.linspace(0, 4, 800)
    x, y = flow(M, x0, y0, t)
    k = (np.abs(x) < 30) & (np.abs(y) < 30)
    with c1:
        f1 = go.Figure()
        f1.add_trace(_line(t[k], x[k], "x(t)", C1, 3))
        f1.add_trace(_line(t[k], y[k], "y(t)", C2, 3))
        layout(f1, height=340, xlab="t", xrange=(0, 4), yrange=(-4, 4))
        show(f1, key="sy_f1")
    with c2:
        f2 = go.Figure()
        for i, q in enumerate(np.linspace(0, 2 * np.pi, 13)[:-1]):
            a, b = flow(M, 3 * np.cos(q), 3 * np.sin(q), t)
            j = (np.abs(a) < 12) & (np.abs(b) < 12)
            f2.add_trace(_line(a[j], b[j], "ほかの解" if i == 0 else None, C3, 1))
        f2.add_trace(_line(x[k], y[k], "点 (x, y) の動き", C4, 3))
        f2.add_trace(_dot(x0, y0, "出発点"))
        layout(f2, height=340, xlab="x", ylab="y", xrange=(-4, 4), yrange=(-4, 4))
        show(f2, key="sy_f2")
    tr, det = M[0] + M[3], M[0] * M[3] - M[1] * M[2]
    lam = {(-6, 8): "-2,\\ -4", (-2, 17): "-1\\pm 4i", (3, -4): "4,\\ -1"}[(tr, det)]
    st.markdown(f"$y$ を消去してできる2階微分方程式の特性方程式の解は $\\lambda={lam}$.")
    st.caption("左は横軸が t, 右は点 (x, y) の動きをかいた図. 実部が負なら原点に近づき, 虚数解ならまわりながら動く.")


def _sy_euler():
    st.subheader("定数係数でない線形微分方程式")
    st.markdown("$t^2\\dfrac{d^2x}{dt^2}+at\\dfrac{dx}{dt}+bx=0$ ($a,\\ b$ は定数)では, $x=t^\\alpha$ の形の解を予想する. 微分すると次数が下がるが, $t^2,\\ t$ がかかっているので, すべての項が $t^\\alpha$ の定数倍にそろうからである.")
    with st.container(border=True):
        st.markdown("**例2** $t^2\\dfrac{d^2x}{dt^2}-4t\\dfrac{dx}{dt}+6x=0$. $x=t^\\alpha$ ($\\alpha$ は定数)を代入すると")
        st.latex(r"\{\alpha(\alpha-1)-4\alpha+6\}t^\alpha=0\quad\text{より}\quad\alpha^2-5\alpha+6=0")
        st.markdown("$\\alpha=2,\\ 3$ なので, $t^2$ と $t^3$ は解で, 線形独立である. よって, 一般解は $x=C_1t^2+C_2t^3$.")


def _sy_practice():
    st.subheader("練習問題")
    st.markdown(
        ANY2 + "\n\n"
        "**問1** 連立微分方程式 $\\dfrac{dx}{dt}=x-y,\\ \\dfrac{dy}{dt}=4x+y$ の一般解を求めよ.\n\n"
        "**問2** 次の微分方程式の一般解を求めよ. (1) $t^2\\dfrac{d^2x}{dt^2}+4t\\dfrac{dx}{dt}-4x=0$　(2) $t^2\\dfrac{d^2x}{dt^2}-3t\\dfrac{dx}{dt}-5x=0$")
    if st.toggle("解答・解説を表示", key="pr_sy"):
        st.markdown(
            "**答1** $y=x-\\dfrac{dx}{dt}$, $\\dfrac{dy}{dt}=\\dfrac{dx}{dt}-\\dfrac{d^2x}{dt^2}$ を第2式に代入すると $\\dfrac{d^2x}{dt^2}-2\\dfrac{dx}{dt}+5x=0$. $\\lambda=1\\pm 2i$ より $x=e^t(C_1\\cos 2t+C_2\\sin 2t)$. "
            "$y=x-\\dfrac{dx}{dt}=2e^t(C_1\\sin 2t-C_2\\cos 2t)$.\n\n"
            "**答2** $x=t^\\alpha$ を代入する. (1) $\\alpha^2+3\\alpha-4=0$, $\\alpha=1,\\ -4$. $x=C_1t+\\dfrac{C_2}{t^4}$. (2) $\\alpha^2-4\\alpha-5=0$, $\\alpha=5,\\ -1$. $x=C_1t^5+\\dfrac{C_2}{t}$.")


def tab_various():
    _sy_method()
    _sy_fig()
    _sy_euler()
    _sy_practice()


# ------------------------------------------------------------
# コラム 微分方程式による現象の解析
# ------------------------------------------------------------
def amp(w, g):
    """ω = 1, f = 1 のときの振幅"""
    return 1 / np.sqrt((1 - w * w) ** 2 + 4 * g * g * w * w)


def forced(w, g, t):
    """x'' + 2g x' + x = cos wt, x(0) = x'(0) = 0 の解(0 < g < 1)"""
    D = (1 - w * w) ** 2 + 4 * g * g * w * w
    A, B, q = (1 - w * w) / D, 2 * g * w / D, np.sqrt(1 - g * g)
    c1 = -A
    c2 = (g * c1 - B * w) / q
    return A * np.cos(w * t) + B * np.sin(w * t) + np.exp(-g * t) * (c1 * np.cos(q * t) + c2 * np.sin(q * t))


def tab_column():
    st.subheader("ゆれに力を加え続けると")
    st.markdown("ばねにつるしたおもりに, 周期的に変わる力を加え続ける. 速度に比例する抵抗もはたらくとき, つりあいの位置からのずれ $x$ は, 次の定数係数非斉次線形微分方程式を満たす.")
    st.latex(r"\frac{d^2x}{dt^2}+2\gamma\frac{dx}{dt}+\omega^2x=f\cos\omega_ft\qquad(0<\gamma<\omega)")
    st.markdown("$\\omega$ はばねとおもりで決まる振動の速さ, $\\gamma$ は抵抗の大きさ, $\\omega_f$ は加える力の振動の速さを表す. 特性方程式 $\\lambda^2+2\\gamma\\lambda+\\omega^2=0$ の解は虚数なので, 斉次の一般解は $e^{-\\gamma t}$ がかかった振動で, やがて $0$ に近づく. 後まで残るのは, 未定係数法で求めた1つの解で, その振幅は")
    st.latex(r"x_0=\frac{f}{\sqrt{(\omega^2-\omega_f^2)^2+4\gamma^2\omega_f^2}}")
    st.markdown("である. 抵抗 $\\gamma$ が小さいとき, $\\omega_f$ を $\\omega$ に近づけると, 振幅がとても大きくなる. この現象を**共振**(共鳴)という.")
    st.subheader("共振を起こしてみる")
    c1, c2 = st.columns(2)
    with c1:
        w = st.slider("力の振動の速さ $\\dfrac{\\omega_f}{\\omega}$", 0.2, 2.0, 0.6, 0.05, key="fv_w")
    with c2:
        g = st.slider("抵抗の大きさ $\\dfrac{\\gamma}{\\omega}$", 0.05, 0.8, 0.1, 0.05, key="fv_g")
    t, s = np.linspace(0, 60, 1500), np.linspace(0, 2.2, 400)
    with c1:
        f1 = go.Figure()
        f1.add_trace(_line(s, amp(s, g), "振幅", C1, 3))
        f1.add_trace(_dot(w, float(amp(w, g)), "いまの振幅"))
        layout(f1, height=330, xlab="ω_f / ω", ylab="振幅(f / ω² の何倍か)", xrange=(0, 2.2), yrange=(0, 10.5))
        show(f1, key="fv_f1")
    with c2:
        f2 = go.Figure()
        f2.add_trace(_line(t, np.cos(w * t), "加える力", GRAY, 1, "dot"))
        f2.add_trace(_line(t, forced(w, g, t), "ずれ x", C1, 2))
        layout(f2, height=330, xlab="t", xrange=(0, 60), yrange=(-10.5, 10.5))
        show(f2, key="fv_f2")
    st.markdown(f"十分に時間がたった後の振幅は, 力の大きさから決まる $\\dfrac{{f}}{{\\omega^2}}$ の ${float(amp(w, g)):.2f}$ 倍である.")
    top = 1 - 2 * g * g
    if top > 0:
        st.caption(f"振幅が最大になるのは, 正確には ω_f = √(ω² − 2γ²) のときで, いまの抵抗では ω_f / ω = {top ** 0.5:.3f} である. 抵抗が小さいほど 1 に近い.")
    else:
        st.caption("抵抗が大きいので, 振幅の山はない. ω_f を大きくすると, 振幅は小さくなるだけである.")
    st.subheader("タコマ橋の落下")
    st.markdown(
        "アメリカのタコマ・ナローズ橋は, 1940年7月に開通したつり橋で, 風でよくゆれることで知られていた. 同じ年の11月7日, 橋げたがねじれるゆれが大きくなり, 開通からわずか4か月で落下した.\n\n"
        "この事故は, 共振の例として紹介されることが多い. しかし, 現在では, 周期的な力による単純な共振ではなく, **自励振動**(フラッター)が原因だったと説明されている. 橋がねじれると風の受け方が変わり, それがさらにねじれを大きくする. つまり, 一定の強さの風でも, ゆれ自身が力を生み出していた.")
    st.markdown("最も簡単なモデルでは, 風の影響で抵抗の項の符号が変わると考える.")
    st.latex(r"\frac{d^2x}{dt^2}+2\gamma\frac{dx}{dt}+\omega^2x=0\qquad(-\omega<\gamma<0)")
    st.markdown("右辺は $0$ だが, 特性方程式の解の実部 $-\\gamma$ が正になるので, 小さなゆれが $e^{-\\gamma t}$ 倍になって大きくなっていく.")
    h = st.slider("$\\dfrac{\\gamma}{\\omega}$", -0.15, 0.15, -0.05, 0.01, key="fv_h")
    q = np.sqrt(1 - h * h)
    fig = go.Figure()
    fig.add_trace(_line(*cut(t, 0.2 * np.exp(-h * t), 50), "振幅", C3, 1.5, "dash"))
    fig.add_trace(_line(*cut(t, 0.2 * np.exp(-h * t) * np.cos(q * t), 50), "ずれ x", C1, 2))
    layout(fig, height=320, xlab="t", ylab="x", xrange=(0, 60), yrange=(-5, 5))
    show(fig, key="fv_fig")
    st.caption("実際の橋の動きは, これよりずっと複雑である. 1950年に, 風の影響を考えて設計しなおした橋が同じ場所にかけられた.")
    st.markdown(
        "**参考文献**\n\n"
        "- Washington State Department of Transportation, [Tacoma Narrows Bridge history](https://wsdot.wa.gov/tnbhistory/bridges-failure.htm)\n"
        "- D. Song, W. Kim, O.-K. Kwon, H. Choi, Vertical and torsional vibrations before the collapse of the Tacoma Narrows Bridge in 1940, Journal of Fluid Mechanics 949 (2022), A11")
