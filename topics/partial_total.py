"""数学IIIB 2章 1節 3. 全微分, 4. 合成関数の微分法"""
import numpy as np
import plotly.graph_objects as go
import streamlit as st

from common import C1, C2, C3, C4, GRAY, layout, show
from topics.int_basic import _dot, _line
from topics.partial_basic import curve3, grid, point3, scene3, surface
from topics.practice import answer

PI = float(np.pi)


# ------------------------------------------------------------
# 3. 全微分
# ------------------------------------------------------------
def _tt_def():
    st.subheader("全微分可能と全微分")
    st.markdown("$x,\\ y$ がそれぞれ $\\Delta x,\\ \\Delta y$ だけ変化したときの, $z=f(x,\\ y)$ の変化量を $\\Delta z$ とする.")
    st.latex(r"\Delta z=f(a+\Delta x,\ b+\Delta y)-f(a,\ b)=f_x(a,\ b)\Delta x+f_y(a,\ b)\Delta y+\varepsilon")
    st.markdown("とおいて, 差 $\\varepsilon$ が $\\displaystyle\\lim_{(\\Delta x,\\Delta y)\\to(0,0)}\\dfrac{\\varepsilon}{\\sqrt{(\\Delta x)^2+(\\Delta y)^2}}=0$ を満たすとき, $f(x,\\ y)$ は点 $(a,\\ b)$ で**全微分可能**であるという. このとき, $\\Delta x,\\ \\Delta y$ が十分小さければ")
    st.latex(r"\Delta z\fallingdotseq f_x(a,\ b)\Delta x+f_y(a,\ b)\Delta y")
    st.markdown("が成り立つ. 右辺にあたる式を $z=f(x,\\ y)$ の**全微分**といい, $dz=f_x\\,dx+f_y\\,dy$ と書く.")
    st.info("偏導関数 $f_x,\\ f_y$ が存在して**連続**ならば, 全微分可能である. 偏微分できるだけでは, 全微分可能とは限らない.")
    with st.container(border=True):
        st.markdown("**例1** $z=x^2y^3$ のとき $z_x=2xy^3,\\ z_y=3x^2y^2$ なので $dz=2xy^3\\,dx+3x^2y^2\\,dy$.")


def _tt_plane():
    st.subheader("接平面")
    st.markdown("$f(x,\\ y)$ が点 $(a,\\ b)$ で全微分可能であるとき, 曲面 $z=f(x,\\ y)$ 上の点 $(a,\\ b,\\ f(a,\\ b))$ における**接平面**の方程式は")
    st.latex(r"z-f(a,\ b)=f_x(a,\ b)(x-a)+f_y(a,\ b)(y-b)")
    st.markdown("である. 全微分は, 曲面を接平面でおきかえて, 変化量を近似することにあたる.")
    with st.container(border=True):
        st.markdown("**例2** 曲面 $z=x^2+2y^2$ 上の, $x=1,\\ y=1$ に対応する点における接平面を求める. $z=3$, $z_x=2x=2$, $z_y=4y=4$ より $z-3=2(x-1)+4(y-1)$. すなわち $2x+4y-z=3$.")


def _tt_fig():
    st.subheader("曲面と接平面のずれを見る")
    f = lambda x, y: 3 - x * x / 4 - y * y / 2                # noqa: E731
    c1, c2 = st.columns(2)
    with c1:
        a = st.slider("接点の $x$ 座標 $a$", -1.5, 1.5, 0.5, 0.1, key="tt_a")
        dx = st.slider("$\\Delta x$", -1.5, 1.5, 1.0, 0.1, key="tt_dx")
    with c2:
        b = st.slider("接点の $y$ 座標 $b$", -1.5, 1.5, -0.5, 0.1, key="tt_b")
        dy = st.slider("$\\Delta y$", -1.5, 1.5, 1.0, 0.1, key="tt_dy")
    z0, p, q = f(a, b), -a / 2, -b
    g = lambda x, y: z0 + p * (x - a) + q * (y - b)           # noqa: E731
    fig = go.Figure()
    fig.add_trace(surface(*grid(f, (-3, 3), (-3, 3)), op=0.8))
    fig.add_trace(surface(*grid(g, (a - 1.5, a + 1.5), (b - 1.5, b + 1.5), 2), C4, 0.45))
    fig.add_trace(point3(a, b, z0))
    X, Y = a + dx, b + dy
    fig.add_trace(curve3([X, X], [Y, Y], [f(X, Y), g(X, Y)], C2, 8))
    fig.add_trace(point3(X, Y, f(X, Y), C1, 4))
    fig.add_trace(point3(X, Y, g(X, Y), C4, 4))
    scene3(fig, (-3, 3), (-3, 3), (-3, 6))
    show(fig, key="tt_fig")
    dz, d = f(X, Y) - z0, p * dx + q * dy
    st.markdown(f"$\\Delta z={dz + 0.0:.4f}$ (曲面), $f_x\\Delta x+f_y\\Delta y={d + 0.0:.4f}$ (接平面), 差 $\\varepsilon={dz - d + 0.0:.4f}$ (赤い線).")
    r = float(np.hypot(dx, dy))
    if r > 1e-9:
        st.caption(f"ε ÷ √((Δx)²+(Δy)²) = {(dz - d) / r + 0.0:.4f}. Δx, Δy を 0 に近づけると, ε だけでなく, この比も 0 に近づく.")


def _tt_app():
    st.subheader("応用: 誤差の見積もり")
    with st.container(border=True):
        st.markdown("**例3** 底面の半径が $x$, 高さが $y$ の円錐の体積は $V=\\dfrac13\\pi x^2y$. $V_x=\\dfrac23\\pi xy$, $V_y=\\dfrac13\\pi x^2$ より, $x,\\ y$ が $\\Delta x,\\ \\Delta y$ だけ変化したときの体積の変化量は")
        st.latex(r"\Delta V\fallingdotseq\frac23\pi xy\,\Delta x+\frac13\pi x^2\,\Delta y")
        st.markdown("両辺を $V$ で割ると $\\dfrac{\\Delta V}{V}\\fallingdotseq 2\\cdot\\dfrac{\\Delta x}{x}+\\dfrac{\\Delta y}{y}$. 半径を $1$ %大きく測ると体積は約 $2$ %大きくなり, 高さの $1$ %は約 $1$ %にしかならない.")
    c1, c2 = st.columns(2)
    with c1:
        p = st.slider("半径の誤差(%)", -10.0, 10.0, 2.0, 0.5, key="tt_p")
    with c2:
        q = st.slider("高さの誤差(%)", -10.0, 10.0, -1.0, 0.5, key="tt_q")
    ex = ((1 + p / 100) ** 2 * (1 + q / 100) - 1) * 100
    st.markdown(f"体積の誤差は, 全微分による近似で ${2 * p + q + 0.0:.2f}$ %, 正確には ${ex + 0.0:.2f}$ %.")


def _tt_practice():
    st.subheader("練習問題")
    st.markdown(
        "**問1** 次の関数の全微分を求めよ. (1) $z=x^3-5xy+2y^2$　(2) $z=e^x\\cos 2y$　(3) $z=\\dfrac{x}{y}$\n\n"
        "**問2** 次の曲面上の, 指定された点における接平面の方程式を求めよ. (1) $z=xy$, 点 $(2,\\ 3,\\ 6)$　(2) $z=\\sqrt{14-x^2-y^2}$, $x=1,\\ y=2$ に対応する点\n\n"
        "**問3** 抵抗 $R$ は, 電圧 $V$ と電流 $I$ を測って $R=\\dfrac VI$ で求める. $V,\\ I$ が $\\Delta V,\\ \\Delta I$ だけ変化したとき, $\\dfrac{\\Delta R}{R}\\fallingdotseq\\dfrac{\\Delta V}{V}-\\dfrac{\\Delta I}{I}$ が成り立つことを示せ.")
    if answer("pr_tt"):
        st.markdown(
            "**答1** (1) $dz=(3x^2-5y)\\,dx+(-5x+4y)\\,dy$. (2) $dz=e^x\\cos 2y\\,dx-2e^x\\sin 2y\\,dy$. (3) $dz=\\dfrac1y\\,dx-\\dfrac{x}{y^2}\\,dy$.\n\n"
            "**答2** (1) $z_x=y=3,\\ z_y=x=2$. $z-6=3(x-2)+2(y-3)$, すなわち $3x+2y-z=6$. (2) $z=3$, $z_x=-\\dfrac xz=-\\dfrac13$, $z_y=-\\dfrac yz=-\\dfrac23$. $z-3=-\\dfrac13(x-1)-\\dfrac23(y-2)$, すなわち $x+2y+3z=14$.\n\n"
            "**答3** $\\Delta R\\fallingdotseq R_V\\Delta V+R_I\\Delta I=\\dfrac1I\\Delta V-\\dfrac{V}{I^2}\\Delta I$. 両辺を $R=\\dfrac VI$ で割ると, 求める式になる.")


def tab_total():
    _tt_def()
    _tt_plane()
    _tt_fig()
    _tt_app()
    _tt_practice()


# ------------------------------------------------------------
# 4. 合成関数の微分法
# ------------------------------------------------------------
def _cr_one():
    st.subheader("合成関数の微分法(1)")
    st.markdown("$z=f(x,\\ y)$ が全微分可能で, $x=x(t),\\ y=y(t)$ が微分可能であるとき, $z$ は $t$ の関数になり")
    st.latex(r"\frac{dz}{dt}=\frac{\partial z}{\partial x}\frac{dx}{dt}+\frac{\partial z}{\partial y}\frac{dy}{dt}")
    st.markdown("が成り立つ. $\\Delta z\\fallingdotseq z_x\\Delta x+z_y\\Delta y$ の両辺を $\\Delta t$ で割り, $\\Delta t\\to 0$ としたものである. $x$ の変化による分と, $y$ の変化による分を**たす**.")
    with st.container(border=True):
        st.markdown("**例1** $z=x^2y,\\ x=e^t,\\ y=t^3$ のとき")
        st.latex(r"\frac{dz}{dt}=2xy\cdot e^t+x^2\cdot 3t^2=2t^3e^{2t}+3t^2e^{2t}=t^2(2t+3)e^{2t}")
        st.markdown("代入してから $z=t^3e^{2t}$ を微分しても, 同じ結果になる.")


def _cr_fig():
    st.subheader("曲面の上を歩く")
    st.markdown("地図の上の位置が $x=2\\cos t,\\ y=\\sin t$ で動くとき, 曲面 $z=3+x-y^2+\\dfrac12xy$ の上の高さの変化を見よう. 左は上から見た地図(等高線), 右は時刻と高さのグラフである.")
    f = lambda x, y: 3 + x - y * y + x * y / 2                # noqa: E731
    t0 = st.slider("時刻 $t$", 0.0, 6.28, 1.0, 0.04, key="cr_t")
    t = np.linspace(0, 2 * PI, 300)
    x, y = 2 * np.cos(t), np.sin(t)
    a, b = 2 * float(np.cos(t0)), float(np.sin(t0))
    dx, dy = -2 * float(np.sin(t0)), float(np.cos(t0))
    zx, zy = 1 + b / 2, -2 * b + a / 2
    dz = zx * dx + zy * dy
    c1, c2 = st.columns(2)
    with c1:
        g = np.linspace(-2.6, 2.6, 60)
        X, Y = np.meshgrid(g, g)
        fig = go.Figure()
        fig.add_trace(go.Contour(x=g, y=g, z=f(X, Y), colorscale="Blues", showscale=False, contours=dict(showlabels=True), ncontours=14, hoverinfo="skip"))
        fig.add_trace(_line(x, y, "道", C4, 3))
        fig.add_trace(_line([a, a + dx / 2], [b, b + dy / 2], "進む向き", C2, 3))
        fig.add_trace(_dot(a, b, "いまの位置"))
        layout(fig, height=370, xlab="x", ylab="y", xrange=(-2.6, 2.6), yrange=(-2.6, 2.6), legend=False)
        show(fig, key="cr_fig")
    with c2:
        fig = go.Figure()
        z0, s = f(a, b), np.array([-0.7, 0.7])
        fig.add_trace(_line(t, f(x, y), "高さ z", C1, 3))
        fig.add_trace(_line(t0 + s, z0 + dz * s, "接線", C3, 2))
        fig.add_trace(_dot(t0, z0, "いま"))
        layout(fig, height=370, xlab="t", ylab="z", xrange=(0, 6.3), yrange=(-1, 7), legend=False)
        show(fig, key="cr_fig2")
    st.latex(rf"\frac{{dz}}{{dt}}=z_x\frac{{dx}}{{dt}}+z_y\frac{{dy}}{{dt}}=({zx + 0.0:.2f})({dx + 0.0:.2f})+({zy + 0.0:.2f})({dy + 0.0:.2f})={dz + 0.0:.3f}")
    st.caption("道が等高線に接するところでは dz/dt = 0 になり, 高さは増えも減りもしない.")


def _cr_two():
    st.subheader("合成関数の微分法(2)")
    st.markdown("$x=x(u,\\ v),\\ y=y(u,\\ v)$ が偏微分可能であるとき, $z=f(x,\\ y)$ は $u,\\ v$ の関数になる. 一方の変数を固定して考えると, (1) と同じように")
    st.latex(r"\frac{\partial z}{\partial u}=z_xx_u+z_yy_u,\qquad\frac{\partial z}{\partial v}=z_xx_v+z_yy_v")
    with st.container(border=True):
        st.markdown("**例2** $z=x^2+3y,\\ x=u+v,\\ y=uv$ のとき $z_x=2x,\\ z_y=3$ なので")
        st.latex(r"""\begin{aligned}
z_u&=2x\cdot 1+3\cdot v\\
&=2(u+v)+3v=2u+5v\\
z_v&=2x\cdot 1+3\cdot u\\
&=2(u+v)+3u=5u+2v
\end{aligned}""")
    with st.container(border=True):
        st.markdown("**例3** (極座標) $z=x^2-y^2,\\ x=r\\cos\\theta,\\ y=r\\sin\\theta$ のとき")
        st.latex(r"""\begin{aligned}
z_r&=2x\cos\theta-2y\sin\theta\\
&=2r(\cos^2\theta-\sin^2\theta)=2r\cos 2\theta\\
z_\theta&=2x(-r\sin\theta)-2y(r\cos\theta)\\
&=-4r^2\sin\theta\cos\theta=-2r^2\sin 2\theta
\end{aligned}""")
    st.warning("$z_u=z_xx_u$ だけでは, $y$ を通した変化がぬけている. $z$ から $u$ へたどる道は, $x$ を通る道と $y$ を通る道の**2本**あり, 両方をたす.")


def _cr_practice():
    st.subheader("練習問題")
    st.markdown(
        "**問1** 次の場合に $\\dfrac{dz}{dt}$ を $t$ の式で表せ. (1) $z=xy,\\ x=t^2+1,\\ y=\\sin t$　(2) $z=\\log(x+y^2),\\ x=t^2,\\ y=3t$\n\n"
        "**問2** $z=f(x,\\ y)$ が全微分可能で, $x=e^{2t},\\ y=\\cos t$ のとき, $\\dfrac{dz}{dt}$ を $t,\\ z_x,\\ z_y$ で表せ.\n\n"
        "**問3** $z=x^2y,\\ x=2u-v,\\ y=u+v$ のとき, $z_u,\\ z_v$ を $x,\\ y$ の式で表せ.")
    if answer("pr_cr"):
        st.markdown(
            "**答1** (1) $\\dfrac{dz}{dt}=y\\cdot 2t+x\\cos t=2t\\sin t+(t^2+1)\\cos t$. (2) $\\dfrac{dz}{dt}=\\dfrac{1}{x+y^2}\\cdot 2t+\\dfrac{2y}{x+y^2}\\cdot 3=\\dfrac{2t+18t}{10t^2}=\\dfrac2t$.\n\n"
            "**答2** $\\dfrac{dz}{dt}=2e^{2t}z_x-z_y\\sin t$.\n\n"
            "**答3** $z_x=2xy,\\ z_y=x^2$, $x_u=2,\\ x_v=-1,\\ y_u=y_v=1$ より $z_u=4xy+x^2$, $z_v=-2xy+x^2$.")


def tab_chain():
    _cr_one()
    _cr_fig()
    _cr_two()
    _cr_practice()
