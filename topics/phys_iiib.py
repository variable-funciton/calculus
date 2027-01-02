"""数学IIIB の物理への応用: 状態方程式と保存力(2章1節), 波動方程式と熱伝導方程式・実在の気体(2章2節)"""
import numpy as np
import plotly.graph_objects as go
import streamlit as st

from common import C1, C2, C3, C4, GRAY, layout, show
from topics.int_basic import _dot, _line
from topics.partial_extrema import contour
from topics.phys_iia import REF
from topics.practice import answer

PI = float(np.pi)


# ------------------------------------------------------------
# 状態方程式と保存力
# ------------------------------------------------------------
def _st_gas():
    st.subheader("理想気体の状態方程式")
    st.markdown("$n$ mol の理想気体では, 圧力 $p$, 体積 $V$, 絶対温度 $T$ の間に $pV=nRT$ ($R$ は気体定数)が成り立つ. $n$ を一定とすると, $p$ は $V$ と $T$ の2変数関数である.")
    st.latex(r"p=\frac{nRT}{V},\qquad\frac{\partial p}{\partial T}=\frac{nR}{V},\qquad\frac{\partial p}{\partial V}=-\frac{nRT}{V^2}")
    st.markdown("物理では, どの変数を一定にして微分したかをはっきりさせるために, $\\left(\\dfrac{\\partial p}{\\partial V}\\right)_T$ のように, 一定にした変数を右下に書くことが多い. 全微分は")
    st.latex(r"dp=\frac{nR}{V}\,dT-\frac{nRT}{V^2}\,dV=p\left(\frac{dT}{T}-\frac{dV}{V}\right)")
    st.markdown("両辺を $p$ で割ると, **変化の割合**の関係になる. 温度が $1$ %上がると圧力は約 $1$ %上がり, 体積が $1$ %増えると圧力は約 $1$ %下がる.")
    c1, c2 = st.columns(2)
    with c1:
        a = st.slider("温度の変化 (%)", -10, 10, 3, 1, key="pht_a")
    with c2:
        b = st.slider("体積の変化 (%)", -10, 10, 5, 1, key="pht_b")
    e = 100 * ((1 + a / 100) / (1 + b / 100) - 1)
    st.markdown(f"全微分による圧力の変化は ${a}-({b})={a - b}$ %, 実際の変化は ${e:.3f}$ %.")
    st.caption("変化が小さいほど, 2つの値は近くなる.")


def _st_cycle():
    with st.container(border=True):
        st.markdown("**例1** $pV=nRT$ から, 次の3つの偏微分係数の積を求める.")
        st.latex(r"""\begin{aligned}
&\left(\frac{\partial p}{\partial V}\right)_T\left(\frac{\partial V}{\partial T}\right)_p\left(\frac{\partial T}{\partial p}\right)_V\\
&=-\frac{nRT}{V^2}\cdot\frac{nR}{p}\cdot\frac{V}{nR}=-\frac{nRT}{pV}=-1
\end{aligned}""")
        st.markdown("分数のように約分して $1$ とはならない. $\\dfrac{\\partial p}{\\partial V}$ は1つの記号で, $\\partial p$ と $\\partial V$ に分けられないことがわかる.")


FP = {
    "ばね(全方向) $U=\\dfrac12(x^2+y^2)$": (lambda x, y: (x * x + y * y) / 2, lambda x, y: (-x, -y)),
    "2つのばね $U=\\dfrac12x^2+2y^2$": (lambda x, y: x * x / 2 + 2 * y * y, lambda x, y: (-x, -4 * y)),
    "峠の形 $U=\\dfrac12(x^2-y^2)$": (lambda x, y: (x * x - y * y) / 2, lambda x, y: (-x, y)),
}


def _st_force():
    st.subheader("位置エネルギーと保存力")
    st.markdown("平面上の点 $(x,\\ y)$ にある物体の位置エネルギーを $U(x,\\ y)$ とすると, 物体にはたらく力は")
    st.latex(r"\vec F=\left(-\frac{\partial U}{\partial x},\ -\frac{\partial U}{\partial y}\right)")
    st.markdown("である. このように, 位置エネルギーから求められる力を**保存力**という. 重力, ばねの力, 万有引力は保存力である. 摩擦力は保存力ではない.")
    name = st.radio("位置エネルギー", list(FP), key="pht_f")
    U, F = FP[name]
    c1, c2 = st.columns(2)
    with c1:
        x = st.slider("$x$", -2.0, 2.0, 1.2, 0.1, key="pht_x")
    with c2:
        y = st.slider("$y$", -2.0, 2.0, 0.8, 0.1, key="pht_y")
    f, g = F(x, y)
    k = 0.35
    fig = go.Figure()
    fig.add_trace(contour(U, (-2.5, 2.5), (-2.5, 2.5)))
    fig.add_trace(go.Scatter(x=[x, x + k * f], y=[y, y + k * g], mode="lines+markers", line=dict(color=C2, width=4), marker=dict(symbol="arrow", size=[0, 14], angleref="previous", color=C2), name="力 F", showlegend=True))
    fig.add_trace(_dot(x, y, "物体", C1))
    layout(fig, height=430, xlab="x", ylab="y", xrange=(-2.5, 2.5), yrange=(-2.5, 2.5), equal=True)
    show(fig, key="pht_fig")
    st.markdown(f"$\\vec F=({f + 0.0:.2f},\\ {g + 0.0:.2f})$ (図の矢印は, 長さを縮めてある)")
    st.caption("力は, 等高線に垂直で, U の小さくなる向きにはたらく. 等高線の間隔がせまいところほど力は大きい.")


def _st_energy():
    with st.container(border=True):
        st.markdown("**例2** (力学的エネルギー保存則) 保存力だけを受けて動く物体の位置を $(x(t),\\ y(t))$ とする. $K=\\dfrac12m\\left\\{\\left(\\dfrac{dx}{dt}\\right)^2+\\left(\\dfrac{dy}{dt}\\right)^2\\right\\}$ とおくと, 合成関数の微分法と運動方程式から")
        st.latex(r"""\begin{aligned}
\frac{dU}{dt}&=\frac{\partial U}{\partial x}\frac{dx}{dt}+\frac{\partial U}{\partial y}\frac{dy}{dt}\\
\frac{dK}{dt}&=m\frac{d^2x}{dt^2}\frac{dx}{dt}+m\frac{d^2y}{dt^2}\frac{dy}{dt}=-\frac{dU}{dt}
\end{aligned}""")
        st.markdown("よって $\\dfrac{d}{dt}(K+U)=0$ となり, 力学的エネルギー $K+U$ は一定である.")


def _st_practice():
    st.subheader("練習問題")
    st.markdown(
        "**問1** 単振り子の長さ $l$ と周期 $T$ を測り, $g=\\dfrac{4\\pi^2l}{T^2}$ で重力加速度を求める. $l$ が $1$ %大きく, $T$ が $2$ %大きく測定されると, $g$ の値は約何%変わるか.\n\n"
        "**問2** 位置エネルギーが $U=x^2y-3y$ であるとき, 点 $(1,\\ 2)$ にある物体にはたらく力を求めよ. また, 力が $\\vec 0$ になる点をすべて求めよ.\n\n"
        "**問3** 原点からの距離を $r=\\sqrt{x^2+y^2}$ とする. $U=-\\dfrac kr$ ($k>0$)のとき, 力 $\\vec F$ を求め, その大きさと向きを答えよ.")
    if answer("pr_pht"):
        st.markdown(
            "**答1** 全微分から $\\dfrac{\\Delta g}{g}\\fallingdotseq\\dfrac{\\Delta l}{l}-2\\dfrac{\\Delta T}{T}=1-4=-3$. 約 $3$ %小さくなる.\n\n"
            "**答2** $\\vec F=(-2xy,\\ 3-x^2)$. $(1,\\ 2)$ では $(-4,\\ 2)$. $xy=0$ かつ $x^2=3$ より $(\\pm\\sqrt3,\\ 0)$.\n\n"
            "**答3** $\\dfrac{\\partial U}{\\partial x}=\\dfrac{k}{r^2}\\cdot\\dfrac xr$ より $\\vec F=-\\dfrac{k}{r^3}(x,\\ y)$. 大きさは $\\dfrac{k}{r^2}$ で, 原点に向かう. 距離の2乗に反比例する引力(万有引力の形)である.")


def tab_state():
    _st_gas()
    _st_cycle()
    _st_force()
    _st_energy()
    _st_practice()
    st.caption(REF)


# ------------------------------------------------------------
# 波動方程式と熱伝導方程式
# ------------------------------------------------------------
def _pw_def():
    st.subheader("波動方程式")
    st.markdown("ぴんと張った弦の, 位置 $x$, 時刻 $t$ での変位を $y(x,\\ t)$ とする. 張力を $S$, 長さ $1$ m あたりの質量を $\\rho$ とする. 長さ $\\Delta x$ の部分には, 両端の**傾きの差**によって力がはたらく. 振動が小さいとき, この力は")
    st.latex(r"S\left\{\frac{\partial y}{\partial x}(x+\Delta x,\ t)-\frac{\partial y}{\partial x}(x,\ t)\right\}\fallingdotseq S\frac{\partial^2y}{\partial x^2}\Delta x")
    st.markdown("で, 質量 $\\rho\\Delta x$ と加速度 $\\dfrac{\\partial^2y}{\\partial t^2}$ の積に等しい. $v=\\sqrt{\\dfrac S\\rho}$ とおくと")
    st.latex(r"\frac{\partial^2y}{\partial t^2}=v^2\frac{\partial^2y}{\partial x^2}")
    st.markdown("となる. これを**波動方程式**といい, $v$ は波の進む速さである. 谷のように下に凸な部分では $\\dfrac{\\partial^2y}{\\partial x^2}>0$ なので, 上向きに加速される.")
    with st.container(border=True):
        st.markdown("**例1** 2回微分できる1変数の関数 $f$ について, $y=f(x-vt)$ は波動方程式を満たす. $u=x-vt$ とおくと, 合成関数の微分法から")
        st.latex(r"""\begin{aligned}
&\frac{\partial y}{\partial t}=-vf'(u),\quad\frac{\partial^2y}{\partial t^2}=v^2f''(u)\\
&\frac{\partial^2y}{\partial x^2}=f''(u)
\end{aligned}""")
        st.markdown("$y=f(x-vt)$ は, 形を変えずに右へ速さ $v$ で進む波, $y=g(x+vt)$ は左へ進む波を表す. 偏微分は和に分けられるので, $y=f(x-vt)+g(x+vt)$ も解である(**重ね合わせの原理**).")


def _pw_fig():
    t = st.slider("時刻 $t$ ($v=1$)", 0.0, 8.0, 1.5, 0.1, key="php_t")
    x = np.linspace(-7, 7, 600)
    f = lambda u: np.exp(-2 * u * u)                          # noqa: E731
    a, b = f(x + 4 - t), 0.6 * f(x - 4 + t)
    fig = go.Figure()
    fig.add_trace(_line(x, a, "右へ進む波 f(x−vt)", C3, 1.8, "dash"))
    fig.add_trace(_line(x, b, "左へ進む波 g(x+vt)", C4, 1.8, "dash"))
    fig.add_trace(_line(x, a + b, "弦の形 y", C1, 3.5))
    layout(fig, height=320, xlab="x", ylab="y", xrange=(-7, 7), yrange=(-0.2, 1.8))
    show(fig, key="php_fig1")
    st.caption("2つの波は, 出会うと重なって高くなるが, 通り過ぎると, もとの形のまま進んでいく(t = 4 のころに重なる).")


def _pw_heat():
    st.subheader("熱伝導方程式(拡散方程式)")
    st.markdown("細い棒の位置 $x$, 時刻 $t$ での温度を $u(x,\\ t)$ とする. 熱は温度の高いほうから低いほうへ, 温度の傾きに比例して流れる. 短い区間に**入る熱と出る熱の差**が温度の変化になるので, 正の定数 $\\kappa$ を用いて")
    st.latex(r"\frac{\partial u}{\partial t}=\kappa\frac{\partial^2u}{\partial x^2}")
    st.markdown("と表される. 水に落としたインクが広がるようすも, 同じ形の方程式で表される. $t$ については**1回**, $x$ については2回の偏微分であることが, 波動方程式との違いである.")
    with st.container(border=True):
        st.markdown("**例2** $u=\\dfrac{1}{\\sqrt t}e^{-\\frac{x^2}{4\\kappa t}}$ $(t>0)$ は, 熱伝導方程式を満たす. $\\log u=-\\dfrac12\\log t-\\dfrac{x^2}{4\\kappa t}$ の両辺を微分すると")
        st.latex(r"""\begin{aligned}
\frac{\partial u}{\partial t}&=\left(-\frac1{2t}+\frac{x^2}{4\kappa t^2}\right)u,\quad\frac{\partial u}{\partial x}=-\frac{x}{2\kappa t}u\\
\frac{\partial^2u}{\partial x^2}&=\left(-\frac1{2\kappa t}+\frac{x^2}{4\kappa^2t^2}\right)u=\frac1\kappa\frac{\partial u}{\partial t}
\end{aligned}""")
    t = st.slider("時刻 $t$ ($\\kappa=1$)", 0.1, 5.0, 0.5, 0.1, key="php_s")
    x = np.linspace(-8, 8, 500)
    u = lambda s: np.exp(-x * x / (4 * s)) / np.sqrt(s)       # noqa: E731
    fig = go.Figure()
    fig.add_trace(_line(x, u(0.1), "t = 0.1", GRAY, 1.5, "dot"))
    fig.add_trace(_line(x, u(t), "選んだ時刻", C2, 3.5))
    layout(fig, height=320, xlab="x", ylab="温度 u", xrange=(-8, 8), yrange=(0, 3.4))
    show(fig, key="php_fig2")
    st.caption("波と違い, 山は動かずに低く広くなっていく. グラフと x 軸の間の面積(熱の総量)は変わらない.")


def _pw_practice():
    st.subheader("練習問題")
    st.markdown(
        "**問1** $y=\\sin 3x\\cos 6t$ が波動方程式 $\\dfrac{\\partial^2y}{\\partial t^2}=v^2\\dfrac{\\partial^2y}{\\partial x^2}$ を満たすとき, 速さ $v$ $(v>0)$ を求めよ.\n\n"
        "**問2** $u=e^{-at}\\sin 2x$ が熱伝導方程式 $\\dfrac{\\partial u}{\\partial t}=3\\dfrac{\\partial^2u}{\\partial x^2}$ を満たすように, 定数 $a$ の値を定めよ.\n\n"
        "**問3** 問1の $y$ を, 右へ進む波と左へ進む波の和で表せ.")
    if answer("pr_php"):
        st.markdown(
            "**答1** $y_{tt}=-36y$, $y_{xx}=-9y$ より $v^2=4$, $v=2$.\n\n"
            "**答2** $u_t=-au$, $u_{xx}=-4u$ より $-a=-12$, $a=12$. 波形の細かい成分ほど速く消えることがわかる.\n\n"
            "**答3** 積を和に直す公式より $y=\\dfrac12\\sin 3(x+2t)+\\dfrac12\\sin 3(x-2t)$.")


def tab_pde():
    _pw_def()
    _pw_fig()
    _pw_heat()
    _pw_practice()
    st.caption(REF)


# ------------------------------------------------------------
# 実在の気体
# ------------------------------------------------------------
def _vw_def():
    st.subheader("ファンデルワールスの状態方程式")
    st.markdown("実在の気体では, 分子に大きさがあり, 分子どうしが引き合う. これを取り入れた, $1$ mol の気体の状態方程式が")
    st.latex(r"p=\frac{RT}{V-b}-\frac{a}{V^2}\qquad(V>b)")
    st.markdown("である. $a,\\ b$ は気体の種類で決まる正の定数で, $b$ は分子の大きさ, $a$ は引き合う力の強さを表す. 温度 $T$ を一定にして $p$ と $V$ の関係をかいた曲線を**等温線**という.")


def _vw_fig():
    s = st.slider("温度($T_c$ を $1$ とする)", 0.85, 1.3, 1.0, 0.01, key="phv_t")
    v = np.linspace(0.45, 4.5, 800)
    p = lambda q: 8 * q / (3 * v - 1) - 3 / v ** 2            # noqa: E731
    fig = go.Figure()
    for q in (0.9, 1.1, 1.2):
        fig.add_trace(_line(v, np.clip(p(q), -1, 4), None, GRAY, 1))
    fig.add_trace(_line(v, np.clip(p(1.0), -1, 4), "T = Tc", C2, 2, "dash"))
    fig.add_trace(_line(v, np.clip(p(s), -1, 4), "選んだ温度", C1, 3.5))
    fig.add_trace(_dot(1, 1, "臨界点", C2))
    layout(fig, height=400, xlab="V / Vc", ylab="p / pc", xrange=(0.4, 4.5), yrange=(0, 2.2))
    show(fig, key="phv_fig")
    if s < 1:
        st.markdown("$T<T_c$: 極小と極大がある. その間では, 体積が増えると圧力も増えることになり, 実際には気体と液体が混ざった状態になる.")
    elif s > 1:
        st.markdown("$T>T_c$: $p$ はつねに減少する. どれほど圧縮しても, 液体にはならない.")
    else:
        st.markdown("$T=T_c$: 極小と極大が1つに重なり, 臨界点で接線が水平な変曲点になる.")


def _vw_crit():
    st.subheader("臨界点を求める")
    st.markdown("極大と極小がちょうど重なる点では, $T$ を一定として $V$ で偏微分した1次と2次の偏導関数が, ともに $0$ になる.")
    st.latex(r"""\begin{aligned}
\frac{\partial p}{\partial V}&=-\frac{RT}{(V-b)^2}+\frac{2a}{V^3}=0\\
\frac{\partial^2p}{\partial V^2}&=\frac{2RT}{(V-b)^3}-\frac{6a}{V^4}=0
\end{aligned}""")
    st.markdown("第1式から $RT=\\dfrac{2a(V-b)^2}{V^3}$. これを第2式に代入すると $\\dfrac{4a}{V^3(V-b)}=\\dfrac{6a}{V^4}$ より $2V=3(V-b)$. よって")
    st.latex(r"V_c=3b,\qquad T_c=\frac{8a}{27Rb},\qquad p_c=\frac{a}{27b^2}")
    st.markdown("$V,\\ T,\\ p$ を $V_c,\\ T_c,\\ p_c$ で割った値で表すと, $a,\\ b$ が消えて, どの気体でも同じ式 $p=\\dfrac{8T}{3V-1}-\\dfrac{3}{V^2}$ になる(上の図はこの式による).")


def _vw_practice():
    st.subheader("練習問題")
    st.markdown(
        "**問1** ファンデルワールスの状態方程式で, $\\dfrac{\\partial p}{\\partial T}$ と $\\dfrac{\\partial^2p}{\\partial V\\partial T}$ を求めよ.\n\n"
        "**問2** 臨界点での $\\dfrac{p_cV_c}{RT_c}$ の値を求めよ. また, 理想気体の場合の値と比べよ.")
    if answer("pr_phv"):
        st.markdown(
            "**答1** $\\dfrac{\\partial p}{\\partial T}=\\dfrac{R}{V-b}$, $\\dfrac{\\partial^2p}{\\partial V\\partial T}=-\\dfrac{R}{(V-b)^2}$.\n\n"
            "**答2** $\\dfrac{a}{27b^2}\\cdot 3b\\cdot\\dfrac{27b}{8a}=\\dfrac38$. 理想気体では $pV=RT$ なので $1$. 臨界点の近くでは, 理想気体の式は大きくずれる.")


def tab_vdw():
    _vw_def()
    _vw_fig()
    _vw_crit()
    _vw_practice()
    st.caption(REF)
