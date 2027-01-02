"""数学IIIB 2章 2節 1. 高次偏導関数, 2. 極大・極小"""
import numpy as np
import plotly.graph_objects as go
import streamlit as st

from common import C1, C2, C3, C4, GRAY, layout, show
from topics.int_basic import _dot, _line
from topics.partial_basic import curve3, grid, point3, scene3, surface


def contour(f, xr, yr, n=70, levels=18):
    """上から見た等高線"""
    x, y = np.linspace(*xr, n), np.linspace(*yr, n)
    X, Y = np.meshgrid(x, y)
    return go.Contour(x=x, y=y, z=f(X, Y) + 0.0 * X, colorscale="Blues", showscale=False, ncontours=levels, hoverinfo="skip")


# ------------------------------------------------------------
# 1. 高次偏導関数
# ------------------------------------------------------------
def _hp_def():
    st.subheader("第2次偏導関数")
    st.markdown("$z=f(x,\\ y)$ の偏導関数 $f_x,\\ f_y$ がさらに偏微分可能であるとき, その偏導関数を**第2次偏導関数**という. 次の4つがある.")
    st.latex(r"""\begin{aligned}
f_{xx}&=\frac{\partial^2f}{\partial x^2},&f_{xy}&=\frac{\partial^2f}{\partial y\partial x}\\
f_{yx}&=\frac{\partial^2f}{\partial x\partial y},&f_{yy}&=\frac{\partial^2f}{\partial y^2}
\end{aligned}""")
    st.markdown("$f_{xy}$ は, 先に $x$ で, 次に $y$ で偏微分したものである. 添字は左から, $\\partial$ の記号では**右から**順に読む.")
    with st.container(border=True):
        st.markdown("**例1** $z=x^3y^2-2xy$ のとき $z_x=3x^2y^2-2y$, $z_y=2x^3y-2x$ なので")
        st.latex(r"z_{xx}=6xy^2,\quad z_{xy}=6x^2y-2,\quad z_{yx}=6x^2y-2,\quad z_{yy}=2x^3")
    with st.container(border=True):
        st.markdown("**例2** $z=\\sin xy$ のとき $z_x=y\\cos xy$. これを $y$ で偏微分するときは, 積の微分を使う.")
        st.latex(r"z_{xx}=-y^2\sin xy,\qquad z_{xy}=\cos xy-xy\sin xy")
    st.info("$f_{xy}$ と $f_{yx}$ が存在して, ともに**連続**ならば $f_{xy}=f_{yx}$ である.")
    st.markdown("第3次以上も同様で, 連続ならば偏微分する順序によらない. 例えば $f_{xxy}=f_{xyx}=f_{yxx}$ である. 以後, この節の関数は必要な回数だけ偏微分可能で, 偏導関数は連続とする.")


def _hp_line():
    st.subheader("直線に沿った第2次導関数")
    st.markdown("$z=f(x,\\ y)$ で, 点 $(x,\\ y)$ が直線 $x=a+ht,\\ y=b+kt$ ($a,\\ b,\\ h,\\ k$ は定数)の上を動くとき, 合成関数の微分法を2回使うと")
    st.latex(r"\frac{dz}{dt}=hz_x+kz_y,\qquad\frac{d^2z}{dt^2}=h^2z_{xx}+2hkz_{xy}+k^2z_{yy}")
    st.markdown("となる. $\\dfrac{d^2z}{dt^2}$ は, その方向に切った切り口の曲線の**曲がり方**(正なら下に凸, 負なら上に凸)を表す.")
    c1, c2, c3 = st.columns(3)
    with c1:
        A = st.slider("$z_{xx}$", -3.0, 3.0, 2.0, 0.5, key="hp_A")
    with c2:
        B = st.slider("$z_{xy}$", -3.0, 3.0, 1.0, 0.5, key="hp_B")
    with c3:
        C = st.slider("$z_{yy}$", -3.0, 3.0, -1.0, 0.5, key="hp_C")
    d = st.slider("切る方向(度)", 0, 180, 30, 5, key="hp_d")
    h, k = float(np.cos(np.radians(d))), float(np.sin(np.radians(d)))
    f = lambda x, y: A * x * x / 2 + B * x * y + C * y * y / 2    # noqa: E731
    s = np.linspace(-1.5, 1.5, 81)
    D = h * h * A + 2 * h * k * B + k * k * C
    col = C3 if D > 1e-9 else C2 if D < -1e-9 else GRAY
    with st.container():
        l, r = st.columns(2)
    with l:
        fig = go.Figure()
        fig.add_trace(surface(*grid(f, (-1.5, 1.5), (-1.5, 1.5)), op=0.8))
        fig.add_trace(curve3(h * s, k * s, f(h * s, k * s), col, 8))
        scene3(fig, (-1.5, 1.5), (-1.5, 1.5), (-5, 5), 360)
        show(fig, key="hp_fig")
    with r:
        fig = go.Figure()
        fig.add_trace(_line(s, f(h * s, k * s), "切り口", col, 3))
        layout(fig, height=360, xlab="t", ylab="z", xrange=(-1.5, 1.5), yrange=(-5, 5), legend=False)
        show(fig, key="hp_fig2")
    st.markdown(f"この方向では $\\dfrac{{d^2z}}{{dt^2}}={D + 0.0:.3f}$ で, 切り口は{'下に凸(緑)' if D > 1e-9 else '上に凸(赤)' if D < -1e-9 else '直線'}である.")
    st.caption("どの方向に切っても下に凸なら, 中央の点は谷底になる. 方向によって凸の向きが変わるときは, 谷底でも山の頂上でもない. これが, 次の項の極値の判定につながる.")


def _hp_practice():
    st.subheader("練習問題")
    st.markdown(
        "**問1** 次の関数の第2次偏導関数を求めよ. (1) $z=x^4y-3xy^3$　(2) $z=e^{2x-y}$　(3) $z=x\\log y$\n\n"
        "**問2** $z=e^x\\sin y$ は, $z_{xx}+z_{yy}=0$ を満たすことを示せ.\n\n"
        "**問3** $z=x^2+xy,\\ x=1+2t,\\ y=3-t$ のとき, $\\dfrac{d^2z}{dt^2}$ を求めよ.")
    if st.toggle("解答・解説を表示", key="pr_hp"):
        st.markdown(
            "**答1** ($z_{yx}=z_{xy}$ である) (1) $z_{xx}=12x^2y$, $z_{xy}=4x^3-9y^2$, $z_{yy}=-18xy$. (2) $z_{xx}=4e^{2x-y}$, $z_{xy}=-2e^{2x-y}$, $z_{yy}=e^{2x-y}$. (3) $z_{xx}=0$, $z_{xy}=\\dfrac1y$, $z_{yy}=-\\dfrac{x}{y^2}$.\n\n"
            "**答2** $z_x=e^x\\sin y$, $z_{xx}=e^x\\sin y$. $z_y=e^x\\cos y$, $z_{yy}=-e^x\\sin y$. よって $z_{xx}+z_{yy}=0$.\n\n"
            "**答3** $z_{xx}=2,\\ z_{xy}=1,\\ z_{yy}=0$ で $h=2,\\ k=-1$. $\\dfrac{d^2z}{dt^2}=4\\cdot 2+2\\cdot(-2)\\cdot 1+0=4$.")


def tab_high():
    _hp_def()
    _hp_line()
    _hp_practice()


# ------------------------------------------------------------
# 2. 極大・極小
# ------------------------------------------------------------
def _xt_def():
    st.subheader("極大・極小と必要条件")
    st.markdown("点 $(a,\\ b)$ の近くの, $(a,\\ b)$ と異なるすべての点 $(x,\\ y)$ で $f(x,\\ y)<f(a,\\ b)$ であるとき, $f(x,\\ y)$ は点 $(a,\\ b)$ で**極大**であるといい, $f(a,\\ b)$ を**極大値**という. 不等号の向きを逆にして, **極小**, **極小値**を定める. 極大値と極小値をまとめて**極値**という.")
    st.info("偏微分可能な関数 $f(x,\\ y)$ が点 $(a,\\ b)$ で極値をとるならば $f_x(a,\\ b)=0,\\ f_y(a,\\ b)=0$ である.")
    st.markdown("極値をとる点では, 接平面が水平になる. しかし, 逆は成り立たない. 例えば $z=xy$ は, 原点で $z_x=z_y=0$ だが, $y=x$ の上では $z=x^2\\geqq 0$, $y=-x$ の上では $z=-x^2\\leqq 0$ なので, 極値をとらない.")


def _xt_rule():
    st.subheader("極値の判定")
    st.markdown("$f_x(a,\\ b)=f_y(a,\\ b)=0$ を満たす点 $(a,\\ b)$ で")
    st.latex(r"H=f_{xx}(a,\ b)f_{yy}(a,\ b)-\{f_{xy}(a,\ b)\}^2")
    st.markdown("とおくと, 次のように判定できる.")
    st.markdown("| $H$ | $f_{xx}(a,\\ b)$ | 点 $(a,\\ b)$ で |\n|:-:|:-:|:-:|\n| $H>0$ | 正 | 極小 |\n| $H>0$ | 負 | 極大 |\n| $H<0$ | (関係ない) | 極値をとらない |\n| $H=0$ | | これだけでは判定できない |")
    with st.container(border=True):
        st.markdown("**例1** $z=x^3-3x+y^2$ の極値を求める. $z_x=3x^2-3=0,\\ z_y=2y=0$ より, 極値をとり得る点は $(1,\\ 0),\\ (-1,\\ 0)$. $z_{xx}=6x,\\ z_{xy}=0,\\ z_{yy}=2$ なので $H=12x$.")
        st.markdown("点 $(1,\\ 0)$: $H=12>0$, $z_{xx}=6>0$ なので, 極小値 $-2$ をとる.")
        st.markdown("点 $(-1,\\ 0)$: $H=-12<0$ なので, 極値をとらない.")
    with st.container(border=True):
        st.markdown("**例2** $z=x^4+y^4-4xy$. $z_x=4x^3-4y=0,\\ z_y=4y^3-4x=0$ より $y=x^3,\\ x=y^3$. よって $x^9=x$ から $x=0,\\ \\pm 1$ で, 極値をとり得る点は $(0,\\ 0),\\ (1,\\ 1),\\ (-1,\\ -1)$. $z_{xx}=12x^2,\\ z_{xy}=-4,\\ z_{yy}=12y^2$ なので $H=144x^2y^2-16$.")
        st.markdown("$(0,\\ 0)$ では $H=-16<0$ で極値をとらない. $(1,\\ 1),\\ (-1,\\ -1)$ では $H=128>0$, $z_{xx}=12>0$ なので, 極小値 $-2$ をとる.")


def _xt_fig():
    st.subheader("$H$ の符号と曲面の形")
    st.markdown("$z=Ax^2+2Bxy+Cy^2$ は, 原点で $z_x=z_y=0$ を満たす. $z_{xx}=2A,\\ z_{xy}=2B,\\ z_{yy}=2C$ なので $H=4(AC-B^2)$ である.")
    c1, c2, c3 = st.columns(3)
    with c1:
        A = st.slider("$A$", -2.0, 2.0, 1.0, 0.25, key="xt_A")
    with c2:
        B = st.slider("$B$", -2.0, 2.0, 0.5, 0.25, key="xt_B")
    with c3:
        C = st.slider("$C$", -2.0, 2.0, 1.0, 0.25, key="xt_C")
    f = lambda x, y: A * x * x + 2 * B * x * y + C * y * y    # noqa: E731
    H = 4 * (A * C - B * B)
    l, r = st.columns(2)
    with l:
        fig = go.Figure()
        fig.add_trace(surface(*grid(f, (-1.5, 1.5), (-1.5, 1.5))))
        fig.add_trace(point3(0, 0, 0))
        scene3(fig, (-1.5, 1.5), (-1.5, 1.5), (-6, 6), 360)
        show(fig, key="xt_fig")
    with r:
        fig = go.Figure()
        fig.add_trace(contour(f, (-1.5, 1.5), (-1.5, 1.5)))
        fig.add_trace(_dot(0, 0, "原点"))
        layout(fig, height=360, xlab="x", ylab="y", xrange=(-1.5, 1.5), yrange=(-1.5, 1.5), legend=False)
        show(fig, key="xt_fig2")
    kind = "極小" if H > 0 and A > 0 else "極大" if H > 0 else "極値をとらない(鞍点)" if H < 0 else "$H=0$ なので, この判定法では決まらない"
    st.markdown(f"$H={H + 0.0:.2f}$, $z_{{xx}}={2 * A + 0.0:.2f}$: {kind}.")
    st.caption("等高線が, 極小・極大の点のまわりでは輪になり, 鞍点では X の形に交わる.")


def _xt_zero():
    st.subheader("$H=0$ のとき")
    st.markdown("$z=x^4+y^4$ と $z=x^4-y^4$ は, どちらも原点で $z_x=z_y=0,\\ H=0$ である. しかし, 前者は原点以外で $z>0$ なので極小値 $0$ をとり, 後者は $x$ 軸上で正, $y$ 軸上で負なので極値をとらない. $H=0$ のときは, 点の近くでの値の大小を直接調べる.")


def _xt_practice():
    st.subheader("練習問題")
    st.markdown(
        "**問1** 次の関数の極値を求めよ. (1) $z=x^2+xy+y^2-3x$　(2) $z=x^3+y^3-12x-3y$\n\n"
        "**問2** $z=x^2+y^4$ は, 原点で極値をとるか.\n\n"
        "**問3** (最小2乗法) 3点 $(0,\\ 1),\\ (1,\\ 2),\\ (2,\\ 4)$ の近くを通る直線 $y=ax+b$ を, 縦方向のずれの2乗の和 $S=(b-1)^2+(a+b-2)^2+(2a+b-4)^2$ が最小になるように定めよ. ただし, $S$ は最小値をもつとしてよい.")
    if st.toggle("解答・解説を表示", key="pr_xt"):
        st.markdown(
            "**答1** (1) $z_x=2x+y-3=0,\\ z_y=x+2y=0$ より $(2,\\ -1)$. $H=2\\cdot 2-1^2=3>0$, $z_{xx}=2>0$ なので, 点 $(2,\\ -1)$ で極小値 $-3$. "
            "(2) $z_x=3x^2-12=0,\\ z_y=3y^2-3=0$ より $(\\pm 2,\\ \\pm 1)$ (複号は任意の組合せ). $H=36xy$. $(2,\\ 1)$ で極小値 $-18$, $(-2,\\ -1)$ で極大値 $18$. ほかの2点では $H<0$ で極値をとらない.\n\n"
            "**答2** $H=0$ だが, 原点以外で $x^2+y^4>0$ なので, 極小値 $0$ をとる.\n\n"
            "**答3** $S_a=2(a+b-2)+4(2a+b-4)=10a+6b-20=0$, $S_b=6a+6b-14=0$ より $a=\\dfrac32,\\ b=\\dfrac56$. 直線 $y=\\dfrac32x+\\dfrac56$.")


def tab_extrema():
    _xt_def()
    _xt_rule()
    _xt_fig()
    _xt_zero()
    _xt_practice()
