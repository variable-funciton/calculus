"""数学IIIA 4章 の補章(教科書II 5章 4節): 1階線形微分方程式の一般解, 図形への応用, 解の線形独立性, 定数係数非斉次, 定数係数でない線形, 線形でない2階微分方程式"""
import numpy as np
import plotly.graph_objects as go
import streamlit as st

from common import C1, C2, C3, C4, GRAY, layout, show
from topics.int_basic import _dot, _line
from topics.ode_first import ANY
from topics.ode_second import ANY2, cut
from topics.practice import answer

PI = float(np.pi)


# ------------------------------------------------------------
# 補章 1階線形微分方程式の一般解
# ------------------------------------------------------------
def _fm_formula():
    st.subheader("一般解の公式")
    st.markdown("1階線形微分方程式 $\\dfrac{dx}{dt}+p(t)x=q(t)$ に, 定数変化法を文字のまま使ってみよう. $P(t)=\\displaystyle\\int p(t)\\,dt$ を, $p(t)$ の原始関数の**1つ**とする.")
    st.markdown("1. 斉次の方程式 $\\dfrac{dx}{dt}+p(t)x=0$ の一般解は $x=Ce^{-P(t)}$.\n2. $x=ue^{-P(t)}$ とおいて代入すると, $u$ のついた項が打ち消し合って $\\dfrac{du}{dt}=q(t)e^{P(t)}$.\n3. 積分して $u$ を求め, もとにもどす.")
    st.info("一般解は $\\displaystyle x=e^{-P(t)}\\left\\{\\int q(t)e^{P(t)}\\,dt+C\\right\\}$, $P(t)=\\displaystyle\\int p(t)\\,dt$ ($C$ は任意定数)")
    st.markdown("2つの不定積分は, どちらも原始関数を1つ選べばよい(積分定数は書かない).")
    with st.expander("別の導き方($e^{P(t)}$ をかける)"):
        st.markdown("もとの式の両辺に $e^{P(t)}$ をかけると, 左辺は積の微分になる.")
        st.latex(r"\frac{dx}{dt}e^{P(t)}+p(t)e^{P(t)}x=\frac{d}{dt}\left(xe^{P(t)}\right)=q(t)e^{P(t)}")
        st.markdown("両辺を積分して $xe^{P(t)}=\\displaystyle\\int q(t)e^{P(t)}\\,dt+C$. 公式を忘れても, この形から思い出せる.")
    with st.container(border=True):
        st.markdown("**例1** $\\dfrac{dx}{dt}-2tx=e^{t^2}\\cos t$. $p=-2t$ なので $P=-t^2$. $\\displaystyle\\int e^{t^2}\\cos t\\cdot e^{-t^2}\\,dt=\\int\\cos t\\,dt=\\sin t$. 一般解は $x=e^{t^2}(\\sin t+C)$.")
    with st.container(border=True):
        st.markdown("**例2** $\\dfrac{dx}{dt}+\\dfrac{3x}{t}=t^2$. $P=\\displaystyle\\int\\dfrac3t\\,dt=3\\log t$ なので $e^P=e^{3\\log t}=t^3$, $e^{-P}=\\dfrac{1}{t^3}$.")
        st.latex(r"x=\frac{1}{t^3}\left(\int t^2\cdot t^3\,dt+C\right)=\frac{1}{t^3}\left(\frac{t^6}{6}+C\right)=\frac{t^3}{6}+\frac{C}{t^3}")
    st.caption("P を計算するとき, log|t| の絶対値は気にせず log t としてよい. 符号の違いは, 任意定数 C に含まれる.")
    st.warning("公式を使う前に, $\\dfrac{dx}{dt}$ の係数を $1$ にする. 例えば $t\\dfrac{dx}{dt}+3x=t^3$ は, 両辺を $t$ で割ってから $p(t),\\ q(t)$ を読みとる.")


FM = {
    "$\\dfrac{dx}{dt}+\\dfrac{3x}{t}=t^2$": (lambda t, x: t * t - 3 * x / t, (0.3, 3.0), (-3, 6), (1.0, 2.0), lambda t: t ** 3 / 6, lambda t: t ** -3),
    "$\\dfrac{dx}{dt}-\\dfrac xt=t$": (lambda t, x: t + x / t, (0.3, 3.0), (-3, 6), (1.0, 2.0), lambda t: t * t, lambda t: t),
    "$\\dfrac{dx}{dt}+2tx=2t$": (lambda t, x: 2 * t - 2 * t * x, (-2.0, 2.0), (-2, 4), (0.0, 3.0), lambda t: 1 + 0.0 * t, lambda t: np.exp(-t * t)),
}


def _fm_fig():
    st.subheader("解の構造を見る")
    st.markdown("公式を展開すると, **(特殊解) + (斉次の一般解)** の形になっている. 任意定数 $C$ を動かして確かめよう.")
    name = st.radio("微分方程式", list(FM), horizontal=True, key="fmd_f")
    F, tr, xr, P, part, hom = FM[name]
    C = st.slider("$C$", -3.0, 3.0, 1.0, 0.25, key="fmd_C")
    t = np.linspace(tr[0], tr[1], 400)
    fig = go.Figure()
    for i, c in enumerate((-3, -2, -1, 0, 1, 2, 3)):
        fig.add_trace(_line(*cut(t, part(t) + c * hom(t), 9), "ほかの解" if i == 0 else None, "#b8c0c8", 1.2))
    fig.add_trace(_line(t, part(t), "特殊解 (C = 0)", C3, 2.5, "dash"))
    fig.add_trace(_line(*cut(t, C * hom(t), 9), "斉次の解", C4, 2, "dot"))
    fig.add_trace(_line(*cut(t, part(t) + C * hom(t), 9), "和", C1, 3.5))
    layout(fig, height=400, xlab="t", ylab="x", xrange=(tr[0] if tr[0] < 0 else 0, tr[1]), yrange=xr)
    show(fig, key="fmd_fig")


def _fm_practice():
    st.subheader("練習問題")
    st.markdown(
        ANY + " 公式を用いて, 次の微分方程式の一般解を求めよ.\n\n"
        "**問1** (1) $\\dfrac{dx}{dt}+x=\\dfrac{e^{-t}}{1+t^2}$　(2) $\\dfrac{dx}{dt}-\\dfrac xt=t^2$\n\n"
        "**問2** (1) $\\dfrac{dx}{dt}+x\\tan t=\\cos t$ $\\left(-\\dfrac{\\pi}{2}<t<\\dfrac{\\pi}{2}\\right)$　(2) $t\\dfrac{dx}{dt}+2x=\\sin t$ $(t>0)$")
    if answer("pr_fmd"):
        st.markdown(
            "**答1** (1) $P=t$. $\\displaystyle\\int\\dfrac{e^{-t}}{1+t^2}e^t\\,dt=\\tan^{-1}t$. $x=e^{-t}(\\tan^{-1}t+C)$. (2) $P=-\\log t,\\ e^P=\\dfrac1t$. $\\displaystyle\\int t^2\\cdot\\dfrac1t\\,dt=\\dfrac{t^2}{2}$. $x=t\\left(\\dfrac{t^2}{2}+C\\right)=\\dfrac{t^3}{2}+Ct$.\n\n"
            "**答2** (1) $P=-\\log(\\cos t),\\ e^P=\\dfrac{1}{\\cos t}$. $\\displaystyle\\int\\cos t\\cdot\\dfrac{1}{\\cos t}\\,dt=t$. $x=(t+C)\\cos t$. "
            "(2) $t$ で割って $\\dfrac{dx}{dt}+\\dfrac2tx=\\dfrac{\\sin t}{t}$. $P=2\\log t,\\ e^P=t^2$. $\\displaystyle\\int t\\sin t\\,dt=-t\\cos t+\\sin t$. $x=\\dfrac{\\sin t-t\\cos t+C}{t^2}$.")


def tab_formula():
    _fm_formula()
    _fm_fig()
    _fm_practice()


# ------------------------------------------------------------
# 補章 1階微分方程式の図形への応用
# ------------------------------------------------------------
def _gm_method():
    st.subheader("接線の性質から曲線を求める")
    st.markdown("曲線 $y=y(x)$ の上の点 $\\mathrm{P}(x,\\ y)$ における接線の傾きは $\\dfrac{dy}{dx}$ である. 接線についての条件を, $x,\\ y,\\ \\dfrac{dy}{dx}$ の式に直すと, 微分方程式になる.")
    st.markdown("点 P における接線と, $x$ 軸, $y$ 軸との交点は, 次のようになる.")
    st.latex(r"""\begin{aligned}
x\text{ 軸との交点}&:\left(x-\frac{y}{y'},\ 0\right)\quad(y'\neq 0)\\
y\text{ 軸との交点}&:(0,\ y-xy')
\end{aligned}""")
    with st.container(border=True):
        st.markdown("**例1** 第1象限にある曲線の上のどの点 P でも, 接線の, 2つの座標軸で切り取られる線分の**中点が P** になるという. 点 $(1,\\ 2)$ を通る曲線を求める.")
        st.markdown("中点が $(x,\\ y)$ なので, 軸との交点は $(2x,\\ 0),\\ (0,\\ 2y)$. 接線の傾きは")
        st.latex(r"\frac{dy}{dx}=-\frac{2y}{2x}=-\frac yx")
        st.markdown("変数分離形なので $\\displaystyle\\int\\dfrac1y\\,dy=-\\int\\dfrac1x\\,dx$. 一般解は $y=\\dfrac Cx$. $x=1$ のとき $y=2$ より $C=2$ で, 求める曲線は双曲線 $y=\\dfrac2x$ $(x>0)$.")


def _gm_fig():
    st.subheader("接線と座標軸の交点")
    st.markdown("$\\dfrac{dy}{dx}=\\dfrac{ky}{x}$ の解 $y=2x^k$ $(x>0)$ の上の点 P を動かして, 接線と軸の交点 A ($x$ 軸上), B ($y$ 軸上)と P の位置の関係を見よう.")
    c1, c2 = st.columns(2)
    with c1:
        k = st.radio("$k$", [-1.0, 0.5, 2.0], format_func=lambda v: {-1.0: "$-1$", 0.5: "$\\dfrac12$", 2.0: "$2$"}[v], horizontal=True, key="gmd_k")
    with c2:
        x = st.slider("点 P の $x$ 座標", 0.5, 2.0, 1.0, 0.05, key="gmd_x")
    u = np.linspace(0.02, 6, 600)
    y, m = 2 * x ** k, 2 * k * x ** (k - 1)
    A, B = x - y / m, y - x * m
    fig = go.Figure()
    fig.add_trace(_line(*cut(u, 2 * u ** k, 12), "曲線", C1, 3.5))
    s = np.array([min(A, 0, x) - 1, max(A, x) + 1])
    fig.add_trace(_line(s, y + m * (s - x), "接線", C3, 2))
    fig.add_trace(_dot(x, y, "P"))
    fig.add_trace(go.Scatter(x=[x, A, 0], y=[y, 0, B], mode="markers+text", text=["P", "A", "B"], textposition="top right", marker=dict(color=[C2, C4, C4], size=9), showlegend=False))
    layout(fig, height=420, xlab="x", ylab="y", xrange=(-2.5, 4.5), yrange=(-9, 9) if k == 2 else (-1, 9), legend=False)
    show(fig, key="gmd_fig")
    st.markdown(f"$\\mathrm{{P}}({x:.2f},\\ {y:.2f}),\\ \\mathrm{{A}}({A + 0.0:.2f},\\ 0),\\ \\mathrm{{B}}(0,\\ {B + 0.0:.2f})$. " +
                {-1.0: "P は線分 AB の中点である.", 0.5: "B は線分 AP の中点である. つまり, 線分 AP は $y$ 軸によって二等分される.", 2.0: "A は線分 BP の中点である. つまり, 線分 BP は $x$ 軸によって二等分される."}[k])


def _gm_normal():
    with st.container(border=True):
        st.markdown("**例2** どの点 P での法線も, 必ず原点を通る曲線を求める. 直線 OP の傾きは $\\dfrac yx$ で, 接線はこれに垂直なので")
        st.latex(r"\frac{dy}{dx}=-\frac xy\quad\text{より}\quad\int y\,dy=-\int x\,dx")
        st.markdown("よって $x^2+y^2=C$ $(C>0)$. 原点を中心とする円である.")


def _gm_practice():
    st.subheader("練習問題")
    st.markdown(
        "**問1** 曲線 $y=y(x)$ $(x>0)$ の上のどの点 $\\mathrm{P}(x,\\ y)$ でも, 接線と $y$ 軸との交点の $y$ 座標が, P の $x$ 座標に等しいという. 点 $(1,\\ 2)$ を通る曲線の方程式を求めよ.\n\n"
        "**問2** 原点を通る曲線で, どの点 $\\mathrm{P}(x,\\ y)$ でも, 接線の傾きが $x-y$ に等しいものの方程式を求めよ.\n\n"
        "**問3** 第1象限にある曲線で, どの点 P でも, 接線と $x$ 軸との交点 A の $x$ 座標が, P の $x$ 座標の $\\dfrac23$ 倍になるものの方程式を求めよ.")
    if answer("pr_gmd"):
        st.markdown(
            "**答1** $y-xy'=x$ より $y'-\\dfrac yx=-1$. 1階線形で, 一般解は $y=x\\left(\\displaystyle\\int -\\dfrac1x\\,dx+C\\right)=x(C-\\log x)$. 点 $(1,\\ 2)$ を通るので $C=2$. $y=x(2-\\log x)$.\n\n"
            "**答2** $y'+y=x$. $y=e^{-x}\\left(\\displaystyle\\int xe^x\\,dx+C\\right)=x-1+Ce^{-x}$. 原点を通るので $C=1$. $y=x-1+e^{-x}$.\n\n"
            "**答3** $x-\\dfrac{y}{y'}=\\dfrac23x$ より $\\dfrac{dy}{dx}=\\dfrac{3y}{x}$. 変数分離形で $y=Cx^3$ ($C$ は正の任意定数).")


def tab_geometry():
    _gm_method()
    _gm_fig()
    _gm_normal()
    _gm_practice()


# ------------------------------------------------------------
# 補章 解の線形独立性
# ------------------------------------------------------------
def _wz_ex():
    st.subheader("$W=0$ でも線形独立な例")
    st.markdown("「$W(u,\\ v)$ が恒等的には $0$ でない $\\Rightarrow$ 線形独立」であった. では, $W(u,\\ v)$ が恒等的に $0$ ならば, 線形従属といえるだろうか. 次の例から, **一般にはいえない**ことがわかる.")
    st.latex(r"u(t)=t^3,\qquad v(t)=|t|^3=\begin{cases}t^3&(t\geqq 0)\\-t^3&(t<0)\end{cases}")
    st.markdown("$t\\geqq 0$ では $v=u$, $t<0$ では $v=-u$ なので, どちらの範囲でも $W=u\\dfrac{dv}{dt}-\\dfrac{du}{dt}v=0$. しかし, **すべての $t$ で** $c_1u+c_2v=0$ となる $c_1,\\ c_2$ を, 図でさがしてみよう.")
    c1, c2 = st.columns(2)
    with c1:
        a = st.slider("$c_1$", -2.0, 2.0, 1.0, 0.25, key="wzd_a")
    with c2:
        b = st.slider("$c_2$", -2.0, 2.0, -1.0, 0.25, key="wzd_b")
    t = np.linspace(-1.5, 1.5, 301)
    fig = go.Figure()
    fig.add_trace(_line(t, t ** 3, "u = t³", C3, 2, "dash"))
    fig.add_trace(_line(t, np.abs(t) ** 3, "v = |t|³", C4, 2, "dot"))
    fig.add_trace(_line(t, a * t ** 3 + b * np.abs(t) ** 3, "c₁u + c₂v", C1, 4))
    layout(fig, height=360, xlab="t", xrange=(-1.5, 1.5), yrange=(-5, 5))
    show(fig, key="wzd_fig")
    l, r = abs(a - b) < 1e-9, abs(a + b) < 1e-9
    st.markdown("恒等的に $0$ になった. $c_1=c_2=0$ のときだけである." if l and r else "$t\\geqq 0$ では $0$ だが, $t<0$ では $0$ でない." if r else "$t<0$ では $0$ だが, $t\\geqq 0$ では $0$ でない." if l else "どちらの範囲でも $0$ でない.")
    st.markdown("$t\\geqq 0$ で $0$ になるには $c_1+c_2=0$, $t<0$ で $0$ になるには $c_1-c_2=0$ が必要なので, $c_1=c_2=0$ となる. よって, $u,\\ v$ は線形独立である.")


def _wz_cond():
    st.subheader("必要十分条件になる場合")
    st.info("**(1)** すべての $t$ で $v(t)\\neq 0$ のとき, 「$W(u,\\ v)$ が恒等的には $0$ でない」ことは, $u(t),\\ v(t)$ が線形独立であるための必要十分条件である.")
    st.markdown("**理由** $W$ が恒等的に $0$ ならば線形従属になることを示せばよい. 商の微分から")
    st.latex(r"\left(\frac uv\right)'=\frac{u'v-uv'}{v^2}=-\frac{W(u,\ v)}{v^2}=0")
    st.markdown("よって $\\dfrac uv$ は定数 $c$ で, $u=cv$. 上の例では $v(0)=0$ となるので, この議論が使えない.")
    st.info("**(2)** $u(t),\\ v(t)$ が, 同じ斉次線形微分方程式 $\\dfrac{d^2x}{dt^2}+p(t)\\dfrac{dx}{dt}+q(t)x=0$ の解であるとき, 「$W(u,\\ v)$ が恒等的には $0$ でない」ことは, $u(t),\\ v(t)$ が線形独立であるための必要十分条件である. ($p(t),\\ q(t)$ は連続とする)")
    with st.expander("補足: 解のロンスキアンは, つねに 0 か, 一度も 0 にならないかのどちらか"):
        st.markdown("$W=uv'-u'v$ を微分し, $u''=-pu'-qu,\\ v''=-pv'-qv$ を代入すると")
        st.latex(r"\frac{dW}{dt}=uv''-u''v=-p(uv'-u'v)=-p(t)W")
        st.markdown("これは $W$ についての変数分離形の微分方程式で, 解は $W=Ce^{-\\int p(t)\\,dt}$. 指数関数は $0$ にならないので, $C=0$ ならばつねに $0$, $C\\neq 0$ ならば一度も $0$ にならない. したがって, **1つの $t$ の値**で $W$ を計算すれば判定できる.")
    with st.container(border=True):
        st.markdown("**例1** $\\dfrac{d^2x}{dt^2}+4x=0$ の解 $u=\\cos 2t,\\ v=\\cos\\left(2t-\\dfrac{\\pi}{3}\\right)$ は線形独立か. $t=0$ では $u=1,\\ u'=0,\\ v=\\dfrac12,\\ v'=-2\\sin\\left(-\\dfrac{\\pi}{3}\\right)=\\sqrt3$. よって $W=\\sqrt3\\neq 0$ となり, 線形独立である.")


def _wz_practice():
    st.subheader("練習問題")
    st.markdown(
        "**問1** ロンスキアンを用いて, 次の2つの関数が線形独立か線形従属かを調べよ. (1) $u=t^2,\\ v=t^5$　(2) $u=\\cos^2t,\\ v=1+\\cos 2t$\n\n"
        "**問2** $u=t^2,\\ v=t|t|$ について, 次の問いに答えよ. ただし $v'=2|t|$ である. (1) $W(u,\\ v)$ が恒等的に $0$ であることを示せ.　(2) $u,\\ v$ が線形独立であることを示せ.\n\n"
        "**問3** $u=e^{3t},\\ v=e^{3t+2}$ は線形従属である. $W(u,\\ v)=0$ を確かめ, $v$ を $u$ で表せ.")
    if answer("pr_wzd"):
        st.markdown(
            "**答1** (1) $W=t^2\\cdot 5t^4-2t\\cdot t^5=3t^6$. 恒等的には $0$ でないので線形独立. (2) $W=\\cos^2t(-2\\sin 2t)-(-2\\cos t\\sin t)(1+\\cos 2t)$. $2\\cos t\\sin t=\\sin 2t,\\ 1+\\cos 2t=2\\cos^2t$ より $W=0$. これだけでは決まらないが, $v=2\\cos^2t=2u$ なので線形従属.\n\n"
            "**答2** (1) $W=t^2\\cdot 2|t|-2t\\cdot t|t|=0$. (2) $c_1u+c_2v=0$ が恒等的に成り立つとする. $t=1$ とすると $c_1+c_2=0$, $t=-1$ とすると $c_1-c_2=0$. よって $c_1=c_2=0$.\n\n"
            "**答3** $W=e^{3t}\\cdot 3e^{3t+2}-3e^{3t}\\cdot e^{3t+2}=0$. $v=e^2\\cdot e^{3t}=e^2u$.")


def tab_independence():
    _wz_ex()
    _wz_cond()
    _wz_practice()


# ------------------------------------------------------------
# 補章 定数係数非斉次線形2階微分方程式
# ------------------------------------------------------------
def _rs_method():
    st.subheader("右辺が斉次の解になっているとき")
    st.markdown("$\\dfrac{d^2x}{dt^2}+a\\dfrac{dx}{dt}+bx=r(t)$ の $r(t)$ が, **斉次の微分方程式の解**になっているときは, $r(t)$ と同じ形の予想を代入しても左辺は $0$ になり, 係数が決まらない. このときは, 予想した形に $t$ をかける. それでも斉次の解に含まれるときは, もう一度 $t$ をかける.")
    st.markdown("| $r(t)$ | $\\alpha$ または $\\beta i$ と特性方程式 | 予想する形 |\n|:-:|:-:|:-:|\n"
                "| $ce^{\\alpha t}$ | $\\alpha$ は解でない | $Ae^{\\alpha t}$ |\n| $ce^{\\alpha t}$ | $\\alpha$ は解(2重解でない) | $Ate^{\\alpha t}$ |\n| $ce^{\\alpha t}$ | $\\alpha$ は2重解 | $At^2e^{\\alpha t}$ |\n"
                "| $c_1\\cos\\beta t+c_2\\sin\\beta t$ | $\\beta i$ は解 | $t(A\\cos\\beta t+B\\sin\\beta t)$ |")
    st.markdown(ANY2)
    with st.container(border=True):
        st.markdown("**例1** $\\dfrac{d^2x}{dt^2}+\\dfrac{dx}{dt}-2x=6e^t$. $\\lambda^2+\\lambda-2=0$ の解は $\\lambda=1,\\ -2$ で, $e^t$ は斉次の解である. $x=Ate^t$ と予想すると $\\dfrac{dx}{dt}=A(1+t)e^t,\\ \\dfrac{d^2x}{dt^2}=A(2+t)e^t$. 代入して")
        st.latex(r"A\{(2+t)+(1+t)-2t\}e^t=3Ae^t=6e^t\quad\text{より}\quad A=2")
        st.markdown("一般解は $x=2te^t+C_1e^t+C_2e^{-2t}$. $t$ のついた項は, 必ず打ち消し合う.")
    with st.container(border=True):
        st.markdown("**例2** $\\dfrac{d^2x}{dt^2}+16x=8\\sin 4t$. 斉次の一般解は $C_1\\cos 4t+C_2\\sin 4t$. $x=t(A\\cos 4t+B\\sin 4t)$ と予想して代入すると")
        st.latex(r"-8A\sin 4t+8B\cos 4t=8\sin 4t\quad\text{より}\quad A=-1,\ B=0")
        st.markdown("一般解は $x=-t\\cos 4t+C_1\\cos 4t+C_2\\sin 4t$.")
    with st.container(border=True):
        st.markdown("**例3** $\\dfrac{d^2x}{dt^2}+2\\dfrac{dx}{dt}+x=2e^{-t}$. $\\lambda=-1$ (2重解)で, 斉次の一般解 $(C_1+C_2t)e^{-t}$ は $e^{-t}$ も $te^{-t}$ も含む. $x=At^2e^{-t}$ と予想して代入すると $2Ae^{-t}=2e^{-t},\\ A=1$. 一般解は $x=(t^2+C_1+C_2t)e^{-t}$.")


def _rs_fig():
    st.subheader("外力の振動数を近づける")
    st.markdown("$\\dfrac{d^2x}{dt^2}+4x=\\cos\\omega t,\\ x(0)=0,\\ \\dfrac{dx}{dt}(0)=0$ の解を見よう. $\\omega\\neq 2$ のとき, 解は $x=\\dfrac{\\cos\\omega t-\\cos 2t}{4-\\omega^2}$ である. $\\omega$ を $2$ に近づけると, どうなるだろうか.")
    w = st.slider("$\\omega$", 1.0, 3.0, 1.5, 0.05, key="rsd_w")
    t = np.linspace(0, 40, 1600)
    res = abs(w - 2) < 1e-9
    x = t * np.sin(2 * t) / 4 if res else (np.cos(w * t) - np.cos(2 * t)) / (4 - w * w)
    fig = go.Figure()
    if res:
        fig.add_trace(_line(t, t / 4, "± t/4", C4, 1.5, "dash"))
        fig.add_trace(_line(t, -t / 4, None, C4, 1.5, "dash"))
    fig.add_trace(_line(t, x, "x(t)", C1, 2.5))
    layout(fig, height=360, xlab="t", ylab="x", xrange=(0, 40), yrange=(-11, 11))
    show(fig, key="rsd_fig")
    if res:
        st.markdown("$\\omega=2$ のとき, 右辺 $\\cos 2t$ は斉次の解になり, 解は $x=\\dfrac14t\\sin 2t$. 振幅が $t$ に比例して大きくなり続ける(**共振**).")
    else:
        st.markdown(f"$\\omega={w:.2f}$ のとき, $|x|$ は $\\dfrac{{2}}{{|4-\\omega^2|}}={2 / abs(4 - w * w):.2f}$ を超えない.")
    st.caption("ω が 2 に近いほど, 大きくなったり小さくなったりする周期が長くなる. ちょうど 2 のとき, 小さくもどることがなくなる. 予想に t をかけるのは, この増え続ける振動を表している.")


def _rs_practice():
    st.subheader("練習問題")
    st.markdown(
        "次の微分方程式の一般解を求めよ. " + ANY2 + "\n\n"
        "**問1** (1) $\\dfrac{d^2x}{dt^2}-x=4e^{-t}$　(2) $\\dfrac{d^2x}{dt^2}+x=2\\cos t$\n\n"
        "**問2** (1) $\\dfrac{d^2x}{dt^2}-2\\dfrac{dx}{dt}+x=6e^t$　(2) $\\dfrac{d^2x}{dt^2}-3\\dfrac{dx}{dt}=6$")
    if answer("pr_rsd"):
        st.markdown(
            "**答1** (1) $\\lambda=\\pm 1$. $x=Ate^{-t}$ と予想すると $-2Ae^{-t}=4e^{-t}$, $A=-2$. $x=-2te^{-t}+C_1e^t+C_2e^{-t}$. (2) $x=t(A\\cos t+B\\sin t)$ と予想すると $-2A\\sin t+2B\\cos t=2\\cos t$, $A=0,\\ B=1$. $x=t\\sin t+C_1\\cos t+C_2\\sin t$.\n\n"
            "**答2** (1) $\\lambda=1$ (2重解). $x=At^2e^t$ と予想すると $2Ae^t=6e^t$, $A=3$. $x=(3t^2+C_1+C_2t)e^t$. (2) $\\lambda=0,\\ 3$. 定数は斉次の解なので, $x=At$ と予想すると $-3A=6$, $A=-2$. $x=-2t+C_1+C_2e^{3t}$.")


def tab_resonance():
    _rs_method()
    _rs_fig()
    _rs_practice()


# ------------------------------------------------------------
# 補章 定数係数でない線形2階微分方程式
# ------------------------------------------------------------
def _ec_double():
    st.subheader("$\\alpha$ が1つしか見つからないとき")
    st.markdown("$t^2\\dfrac{d^2x}{dt^2}+at\\dfrac{dx}{dt}+bx=0$ に $x=t^\\alpha$ を代入すると, $\\alpha(\\alpha-1)+a\\alpha+b=0$ となる. これが2重解をもつときは, 解が1つしか見つからない. もう1つの解は, **定数変化法**で求める.")
    st.markdown(ANY2)
    with st.container(border=True):
        st.markdown("**例1** $t^2\\dfrac{d^2x}{dt^2}-5t\\dfrac{dx}{dt}+9x=0$. $x=t^\\alpha$ を代入して $\\alpha^2-6\\alpha+9=0$, $\\alpha=3$ (2重解). よって $x=Ct^3$ は解である. $C$ を $t$ の関数 $u$ におきかえて $x=ut^3$ とおくと")
        st.latex(r"""\begin{aligned}
\frac{dx}{dt}&=\frac{du}{dt}t^3+3ut^2\\
\frac{d^2x}{dt^2}&=\frac{d^2u}{dt^2}t^3+6\frac{du}{dt}t^2+6ut
\end{aligned}""")
        st.markdown("もとの式に代入すると $u$ の項が消え, $t^4$ で割って")
        st.latex(r"t\frac{d^2u}{dt^2}+\frac{du}{dt}=0\quad\text{すなわち}\quad\frac{d}{dt}\left(t\frac{du}{dt}\right)=0")
        st.markdown("よって $t\\dfrac{du}{dt}=C_1$, $u=C_1\\log|t|+C_2$. 一般解は $x=(C_1\\log|t|+C_2)t^3$.")
    st.info("$\\alpha$ が2重解のとき, 一般解は $x=(C_1\\log|t|+C_2)t^\\alpha$.")


def _ec_sub():
    st.subheader("$s=\\log t$ とおく")
    st.markdown("$t>0$ のとき $s=\\log t$ $(t=e^s)$ とおくと, $\\dfrac{dx}{dt}=\\dfrac{dx}{ds}\\cdot\\dfrac1t$ から")
    st.latex(r"t\frac{dx}{dt}=\frac{dx}{ds},\qquad t^2\frac{d^2x}{dt^2}=\frac{d^2x}{ds^2}-\frac{dx}{ds}")
    st.markdown("となる. もとの方程式は, **定数係数**の線形微分方程式 $\\dfrac{d^2x}{ds^2}+(a-1)\\dfrac{dx}{ds}+bx=0$ に変わる. $t^\\alpha=e^{\\alpha s}$ なので, 2重解のとき $se^{\\alpha s}=t^\\alpha\\log t$ が現れる理由もわかる. $\\alpha$ が虚数 $p\\pm qi$ のときは, 次のようになる.")
    st.latex(r"x=t^p\{C_1\cos(q\log t)+C_2\sin(q\log t)\}\qquad(t>0)")


EC = {  # 名前 → (2つの解, 説明)
    "$t^2\\dfrac{d^2x}{dt^2}-2x=0$": (lambda t: t * t, lambda t: 1 / t, "$\\alpha=2,\\ -1$. $x=C_1t^2+\\dfrac{C_2}{t}$"),
    "$t^2\\dfrac{d^2x}{dt^2}-t\\dfrac{dx}{dt}+x=0$": (lambda t: t * np.log(t), lambda t: t, "$\\alpha=1$ (2重解). $x=(C_1\\log t+C_2)t$"),
    "$t^2\\dfrac{d^2x}{dt^2}+t\\dfrac{dx}{dt}+9x=0$": (lambda t: np.cos(3 * np.log(t)), lambda t: np.sin(3 * np.log(t)), "$\\alpha=\\pm 3i$. $x=C_1\\cos(3\\log t)+C_2\\sin(3\\log t)$"),
}


def _ec_fig():
    name = st.radio("微分方程式 $(t>0)$", list(EC), key="ecd_f")
    u, v, msg = EC[name]
    c1, c2 = st.columns(2)
    with c1:
        a = st.slider("$C_1$", -2.0, 2.0, 1.0, 0.25, key="ecd_a")
    with c2:
        b = st.slider("$C_2$", -2.0, 2.0, 0.5, 0.25, key="ecd_b")
    s = np.linspace(-3, 1.6, 800)
    t = np.exp(s)
    x = a * u(t) + b * v(t)
    for col, key, h, lab, r in ((c1, "ecd_f1", t, "t", (0, 5)), (c2, "ecd_f2", s, "s = log t", (-3, 1.6))):
        with col:
            fig = go.Figure()
            fig.add_trace(_line(*cut(h, x, 12), "x", C1, 3))
            layout(fig, height=340, xlab=lab, ylab="x", xrange=r, yrange=(-4, 4), legend=False)
            show(fig, key=key)
    st.markdown(msg + ".")
    st.caption("左は横軸が t, 右は横軸が s = log t の同じ解. 3番目の方程式では, t で見ると 0 の近くで振動が限りなく細かくなるが, s で見るとふつうの単振動である.")


def _ec_practice():
    st.subheader("練習問題")
    st.markdown(
        "次の微分方程式の一般解を求めよ. " + ANY2 + "\n\n"
        "**問1** (1) $t^2\\dfrac{d^2x}{dt^2}+5t\\dfrac{dx}{dt}+4x=0$　(2) $4t^2\\dfrac{d^2x}{dt^2}+x=0$ $(t>0)$\n\n"
        "**問2** $s=\\log t$ とおいて, $t^2\\dfrac{d^2x}{dt^2}+t\\dfrac{dx}{dt}-4x=8$ $(t>0)$ を解け.")
    if answer("pr_ecd"):
        st.markdown(
            "**答1** (1) $\\alpha^2+4\\alpha+4=0$, $\\alpha=-2$ (2重解). $x=\\dfrac{C_1\\log|t|+C_2}{t^2}$. (2) $4\\alpha(\\alpha-1)+1=(2\\alpha-1)^2=0$, $\\alpha=\\dfrac12$ (2重解). $x=(C_1\\log t+C_2)\\sqrt t$.\n\n"
            "**答2** $\\dfrac{d^2x}{ds^2}-4x=8$. 1つの解は $x=-2$ なので $x=-2+C_1e^{2s}+C_2e^{-2s}=-2+C_1t^2+\\dfrac{C_2}{t^2}$.")


def tab_euler():
    _ec_double()
    _ec_sub()
    _ec_fig()
    _ec_practice()


# ------------------------------------------------------------
# 補章 線形でない2階微分方程式
# ------------------------------------------------------------
def _rd_y():
    st.subheader("$y$ を含まない場合")
    st.markdown("ここでは, $x$ の関数 $y=y(x)$ についての微分方程式を考える. 2階微分方程式でも, おきかえによって**1階微分方程式**に直せる場合がある.")
    st.info("$y$ を含まない2階微分方程式では, $\\dfrac{dy}{dx}=p$ とおく. $\\dfrac{d^2y}{dx^2}=\\dfrac{dp}{dx}$ となり, $p$ についての1階微分方程式になる.")
    with st.container(border=True):
        st.markdown("**例1** $x\\dfrac{d^2y}{dx^2}+\\dfrac{dy}{dx}=4x$ $(x>0)$. $\\dfrac{dy}{dx}=p$ とおくと $\\dfrac{dp}{dx}+\\dfrac px=4$. 1階線形なので $p=\\dfrac1x(2x^2+C_1)=2x+\\dfrac{C_1}{x}$. もう一度積分して")
        st.latex(r"y=\int\left(2x+\frac{C_1}{x}\right)dx=x^2+C_1\log x+C_2")


def _rd_cat():
    st.subheader("カテナリー")
    st.markdown("両端を固定してたらしたロープや鎖の作る曲線を**カテナリー**(懸垂線)という. この曲線は, 次の微分方程式を満たすことが知られている ($k$ は正の定数).")
    st.latex(r"\frac{d^2y}{dx^2}=k\sqrt{1+\left(\frac{dy}{dx}\right)^2}")
    st.markdown("最も低い点を $x=0$ とし, $\\dfrac{dy}{dx}(0)=0$ とする. $\\dfrac{dy}{dx}=p$ とおくと $\\dfrac{dp}{dx}=k\\sqrt{1+p^2}$. 変数分離形なので")
    st.latex(r"\int\frac{dp}{\sqrt{1+p^2}}=\int k\,dx\quad\text{より}\quad\log\left(p+\sqrt{1+p^2}\right)=kx+c")
    st.markdown("$x=0$ のとき $p=0$ なので $c=0$. $p+\\sqrt{1+p^2}=e^{kx}$ の逆数をとると $-p+\\sqrt{1+p^2}=e^{-kx}$. 2式の差から")
    st.latex(r"p=\frac{e^{kx}-e^{-kx}}{2},\qquad y=\frac{e^{kx}+e^{-kx}}{2k}+C_2")
    k = st.slider("$k$", 0.3, 2.0, 1.0, 0.1, key="rdd_k")
    x = np.linspace(-2, 2, 401)
    y = (np.cosh(k * x) - 1) / k
    a = (np.cosh(2 * k) - 1) / k / 4
    fig = go.Figure()
    fig.add_trace(_line(x, y, "カテナリー", C1, 4))
    fig.add_trace(_line(x, a * x * x, "両端と最も低い点が同じ放物線", C4, 2, "dash"))
    fig.add_trace(go.Scatter(x=[-2, 2], y=[y[0], y[-1]], mode="markers", marker=dict(color=C2, size=10), showlegend=False))
    layout(fig, height=380, xlab="x", ylab="y", xrange=(-2.2, 2.2), yrange=(-0.1 * y[-1], 1.15 * y[-1]))
    show(fig, key="rdd_fig")
    st.caption("最も低い点の高さを 0 にそろえた. k が大きいほど深くたるむ. 放物線とよく似ているが, 同じではない.")


def _rd_x():
    st.subheader("$x$ を含まない場合")
    st.info("$x$ を含まない2階微分方程式では, $\\dfrac{dy}{dx}=p$ とおき, **$p$ を $y$ の関数とみる**. $\\dfrac{d^2y}{dx^2}=\\dfrac{dp}{dx}=\\dfrac{dp}{dy}\\dfrac{dy}{dx}=p\\dfrac{dp}{dy}$ となり, $y$ を変数とする1階微分方程式になる.")
    with st.container(border=True):
        st.markdown("**例2** $y\\dfrac{d^2y}{dx^2}=2\\left(\\dfrac{dy}{dx}\\right)^2$ $(y\\neq 0)$. $\\dfrac{dy}{dx}=p$ とおくと $yp\\dfrac{dp}{dy}=2p^2$. $p\\neq 0$ のとき")
        st.latex(r"\int\frac{dp}{p}=\int\frac2y\,dy\quad\text{より}\quad p=Cy^2")
        st.markdown("$\\dfrac{dy}{dx}=Cy^2$ は変数分離形で, $-\\dfrac1y=Cx+c$. 定数をおきなおすと")
        st.latex(r"y=\frac{1}{C_1x+C_2}")
        st.markdown("$p=0$ のとき $y$ は定数で, これは $C_1=0$ の場合に含まれる.")
    with st.container(border=True):
        st.markdown("**例3** 初期条件があるときは, **積分するたびに**定数を決めるとよい. $\\dfrac{d^2y}{dx^2}=2y^3$, $y(0)=1,\\ \\dfrac{dy}{dx}(0)=1$ を解く. $p\\dfrac{dp}{dy}=2y^3$ より $\\dfrac{p^2}{2}=\\dfrac{y^4}{2}+c$. $y=1$ のとき $p=1$ なので $c=0$, $p=y^2$ ($p(0)>0$ より). $\\dfrac{dy}{dx}=y^2$ を解いて, $y(0)=1$ より $y=\\dfrac{1}{1-x}$ $(x<1)$.")
    st.warning("$\\dfrac{d^2y}{dx^2}$ を $\\dfrac{dp}{dx}$ のままにすると, $x,\\ y,\\ p$ の3つの文字が混ざって解けない. $y$ を含むときは $p\\dfrac{dp}{dy}$ を使う.")


def _rd_practice():
    st.subheader("練習問題")
    st.markdown(
        "**問1** 次の微分方程式の一般解を求めよ. " + ANY2 + "\n\n"
        "(1) $x\\dfrac{d^2y}{dx^2}=\\dfrac{dy}{dx}$　(2) $(1+x^2)\\dfrac{d^2y}{dx^2}+2x\\dfrac{dy}{dx}=0$　(3) $\\dfrac{d^2y}{dx^2}=\\left(\\dfrac{dy}{dx}\\right)^2$\n\n"
        "**問2** $\\dfrac{d^2y}{dx^2}=-\\dfrac{1}{y^3}$ $(y>0)$ の解で, 初期条件「$x=0$ のとき $y=1,\\ \\dfrac{dy}{dx}=1$」を満たすものを求めよ.")
    if answer("pr_rdd"):
        st.markdown(
            "**答1** (1) $x\\dfrac{dp}{dx}=p$ より $p=Cx$. $y=C_1x^2+C_2$. (2) $\\dfrac{dp}{dx}=-\\dfrac{2x}{1+x^2}p$ より $p=\\dfrac{C_1}{1+x^2}$. $y=C_1\\tan^{-1}x+C_2$. "
            "(3) $\\dfrac{dp}{dx}=p^2$. $p\\neq 0$ のとき $-\\dfrac1p=x+C_1$, $p=-\\dfrac{1}{x+C_1}$. $y=-\\log|x+C_1|+C_2$. $p=0$ のときの $y=C$ (定数)も解である.\n\n"
            "**答2** $p\\dfrac{dp}{dy}=-\\dfrac{1}{y^3}$ より $\\dfrac{p^2}{2}=\\dfrac{1}{2y^2}+c$. $y=1$ のとき $p=1$ なので $c=0$, $p=\\dfrac1y$. $\\dfrac{dy}{dx}=\\dfrac1y$ より $\\dfrac{y^2}{2}=x+\\dfrac12$. $y=\\sqrt{2x+1}$.")


def tab_reduce():
    _rd_y()
    _rd_cat()
    _rd_x()
    _rd_practice()
