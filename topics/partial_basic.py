"""数学IIIB 2章 1節 1. 2変数関数, 2. 偏導関数。曲面をかく部品(surface, curve3, point3, scene3)もここにある"""
import numpy as np
import plotly.graph_objects as go
import streamlit as st

from common import C1, C2, C3, C4, GRAY, layout, show
from topics.int_basic import _dot, _line
from topics.practice import answer

PI = float(np.pi)


# ------------------------------------------------------------
# 曲面の部品
# ------------------------------------------------------------
def surface(X, Y, Z, color=None, op=1.0):
    """曲面。color を省くと, 高さで色を変える"""
    cs = [[0, color], [1, color]] if color else "Blues"
    return go.Surface(x=X, y=Y, z=Z, showscale=False, opacity=op, colorscale=cs, hoverinfo="skip", lighting=dict(ambient=0.75, diffuse=0.45, specular=0.05),
                      contours=dict(z=dict(show=color is None, color="#ffffff", width=1)))


def grid(f, xr, yr, n=41):
    """長方形の範囲の曲面のデータ"""
    X, Y = np.meshgrid(np.linspace(*xr, n), np.linspace(*yr, n))
    return X, Y, f(X, Y) + 0.0 * X


def polar_grid(f, r0, r1, n=41):
    """円板(または円環)の上の曲面のデータ"""
    R, T = np.meshgrid(np.linspace(r0, r1, n), np.linspace(0, 2 * PI, 61))
    X, Y = R * np.cos(T), R * np.sin(T)
    return X, Y, f(X, Y) + 0.0 * X


def curve3(x, y, z, color, width=6, dash="solid"):
    x, y, z = np.broadcast_arrays(np.asarray(x, float), np.asarray(y, float), np.asarray(z, float))
    return go.Scatter3d(x=x, y=y, z=z, mode="lines", line=dict(color=color, width=width, dash=dash), hoverinfo="skip")


def point3(x, y, z, color=C2, size=5):
    return go.Scatter3d(x=[x], y=[y], z=[z], mode="markers", marker=dict(color=color, size=size), hoverinfo="skip")


def scene3(fig, xr, yr, zr, height=430, eye=(1.75, -2.0, 1.1), az=0.8):
    """3次元の図の体裁"""
    ax = dict(showbackground=False, zeroline=False, gridcolor="#dddddd")
    fig.update_layout(height=height, margin=dict(l=0, r=0, t=10, b=0), showlegend=False,
                      scene=dict(xaxis=dict(title="x", range=list(xr), **ax), yaxis=dict(title="y", range=list(yr), **ax), zaxis=dict(title="z", range=list(zr), **ax),
                                 aspectmode="manual", aspectratio=dict(x=1, y=1, z=az), camera=dict(eye=dict(x=eye[0], y=eye[1], z=eye[2]))))


# ------------------------------------------------------------
# 1. 2変数関数
# ------------------------------------------------------------
def _fv_def():
    st.subheader("2変数関数とグラフ")
    st.markdown("2つの変数 $x,\\ y$ の値を決めると, $z$ の値がただ1つ決まるとき, $z$ は $x,\\ y$ の**関数**であるといい, $z=f(x,\\ y)$ と書く. このように独立変数が2個の関数を**2変数関数**という. 組 $(x,\\ y)$ のとり得る範囲を**定義域**, $z$ のとり得る値の範囲を**値域**という.")
    with st.container(border=True):
        st.markdown("**例1** $f(x,\\ y)=x^2-3xy+y$ のとき $f(2,\\ 1)=4-6+1=-1$, $f(0,\\ 5)=5$.")
        st.markdown("**例2** $z=\\sqrt{9-x^2-y^2}$ の定義域は $x^2+y^2\\leqq 9$ (円の周と内部), 値域は $0\\leqq z\\leqq 3$.")
    st.markdown("点 $(x,\\ y)$ が定義域の中を動くとき, 空間の点 $(x,\\ y,\\ f(x,\\ y))$ の全体は, ふつう1つの曲面になる. これを関数 $z=f(x,\\ y)$ の**グラフ**, または**曲面** $z=f(x,\\ y)$ という.")


# 名前 → (f, 半分の幅, z の範囲, 説明)
SURF = {
    "$z=2x-y+1$": (lambda x, y: 2 * x - y + 1, 2.0, (-5, 7), "平面. $2x-y-z+1=0$ と変形すると, 法線ベクトルの1つは $(2,\\ -1,\\ -1)$ とわかる."),
    "$z=4-x^2$": (lambda x, y: 4 - x * x, 2.0, (0, 4.2), "$y$ を含まないので, どの平面 $y=k$ で切っても同じ放物線になる."),
    "$z=x^2-y^2$": (lambda x, y: x * x - y * y, 2.0, (-4, 4), "$x$ 軸の方向では下に凸, $y$ 軸の方向では上に凸の, 鞍(くら)のような形になる."),
    "$z=\\sin x\\cos y$": (lambda x, y: np.sin(x) * np.cos(y), 4.0, (-1.5, 1.5), "山と谷が交互にならぶ."),
}


def _fv_cut():
    st.subheader("曲面を平面で切る")
    st.markdown("曲面の形は, 平面 $y=k$ で切った切り口の曲線 $z=f(x,\\ k)$ を調べるとわかりやすい.")
    name = st.radio("関数", list(SURF), horizontal=True, key="fv2_f")
    f, w, zr, note = SURF[name]
    k = st.slider("切る位置 $k$", -w, w, w / 4, w / 20, key=f"fv2_k_{name}")
    x = np.linspace(-w, w, 81)
    c1, c2 = st.columns(2)
    with c1:
        fig = go.Figure()
        fig.add_trace(surface(*grid(f, (-w, w), (-w, w)), op=0.85))
        s = np.array([zr[0], zr[1]])
        fig.add_trace(surface(np.tile([-w, w], (2, 1)), np.full((2, 2), k), np.outer(s, [1, 1]), C4, 0.25))
        fig.add_trace(curve3(x, k, f(x, k), C2))
        scene3(fig, (-w, w), (-w, w), zr, 380)
        show(fig, key="fv2_fig")
    with c2:
        fig = go.Figure()
        fig.add_trace(_line(x, f(x, k) + 0.0 * x, "切り口", C2, 3))
        layout(fig, height=380, xlab="x", ylab="z", xrange=(-w, w), yrange=zr, legend=False)
        show(fig, key="fv2_fig2")
    st.markdown(note)
    st.caption("立体の図は, ドラッグ(指でなぞる)すると回転できる.")


ROT = {
    "$z=\\sqrt{x^2+y^2}$": (lambda r: r, 0.0, 3.0, (0, 3.2), "$z=x\\ (x\\geqq 0)$ を回転した円錐面"),
    "$z=x^2+y^2$": (lambda r: r * r, 0.0, 2.0, (0, 4.2), "$z=x^2\\ (x\\geqq 0)$ を回転した面(放物面)"),
    "$z=\\sqrt{9-x^2-y^2}$": (lambda r: np.sqrt(np.maximum(9 - r * r, 0)), 0.0, 3.0, (0, 3.2), "$z=\\sqrt{9-x^2}\\ (0\\leqq x\\leqq 3)$ を回転した半球面"),
    "$z=e^{-x^2-y^2}$": (lambda r: np.exp(-r * r), 0.0, 2.5, (0, 1.1), "$z=e^{-x^2}\\ (x\\geqq 0)$ を回転した面"),
}


def _fv_rot():
    st.subheader("回転面")
    st.markdown("$z=f\\left(\\sqrt{x^2+y^2}\\right)$ のように, $\\sqrt{x^2+y^2}$ だけで決まる関数では, 原点からの距離が等しい点で $z$ の値が等しい. よって, グラフは $zx$ 平面の曲線 $z=f(x)$ $(x\\geqq 0)$ を $z$ 軸のまわりに1回転してできる**回転面**である.")
    name = st.radio("関数", list(ROT), horizontal=True, key="fv2_r")
    f, a, b, zr, note = ROT[name]
    th = st.slider("回転した角(度)", 30, 360, 240, 10, key="fv2_th")
    R, T = np.meshgrid(np.linspace(a, b, 31), np.radians(np.linspace(0, th, 61)))
    r = np.linspace(a, b, 61)
    fig = go.Figure()
    fig.add_trace(surface(R * np.cos(T), R * np.sin(T), f(R), op=0.9))
    fig.add_trace(curve3(r, 0, f(r), C2))
    fig.add_trace(curve3([0, 0], [0, 0], zr, GRAY, 3, "dash"))
    scene3(fig, (-b, b), (-b, b), zr, 380)
    show(fig, key="fv2_fig3")
    st.markdown(note + ".")


def _fv_lim():
    st.subheader("極限と連続")
    st.markdown("点 $(x,\\ y)$ が点 $(a,\\ b)$ と異なる点をとりながら $(a,\\ b)$ に限りなく近づくとき, **近づき方によらず** $f(x,\\ y)$ が一定の値 $\\alpha$ に限りなく近づくならば, $f(x,\\ y)$ は $\\alpha$ に**収束する**といい, $\\displaystyle\\lim_{(x,y)\\to(a,b)}f(x,\\ y)=\\alpha$ と書く.")
    with st.container(border=True):
        st.markdown("**例3** $f(x,\\ y)=\\dfrac{xy}{x^2+y^2}$ で, $(x,\\ y)\\to(0,\\ 0)$ とする. 直線 $y=mx$ に沿って近づくと")
        st.latex(r"f(x,\ mx)=\frac{mx^2}{x^2+m^2x^2}=\frac{m}{1+m^2}")
        st.markdown("$m=0$ のとき $0$, $m=1$ のとき $\\dfrac12$ となり, 近づき方によって値が異なる. よって, 極限は存在しない.")
    c1, c2 = st.columns(2)
    with c1:
        name = st.radio("関数", ["$\\dfrac{xy}{x^2+y^2}$", "$\\dfrac{x^2y}{x^2+y^2}$"], horizontal=True, key="fv2_l")
    with c2:
        d = st.slider("近づく方向(度)", 0, 180, 30, 5, key="fv2_d")
    bad = name.startswith("$\\dfrac{xy}")
    t, r = np.radians(d), np.linspace(0.02, 1, 60)
    g = (lambda R, T: np.sin(2 * T) / 2 + 0 * R) if bad else (lambda R, T: R * np.cos(T) ** 2 * np.sin(T))
    R, T = np.meshgrid(np.linspace(0.02, 1, 25), np.linspace(0, 2 * PI, 91))
    fig = go.Figure()
    fig.add_trace(surface(R * np.cos(T), R * np.sin(T), g(R, T), op=0.85))
    fig.add_trace(curve3(r * np.cos(t), r * np.sin(t), g(r, t), C2, 8))
    scene3(fig, (-1, 1), (-1, 1), (-0.6, 0.6), 380)
    show(fig, key="fv2_fig4")
    v = float(g(0.02, t))
    st.markdown(f"原点から ${d}^\\circ$ の方向に沿って, 距離 $0.02$ まで近づいたときの値は ${v + 0.0:.4f}$.")
    if bad:
        st.caption("方向によって近づく値が異なるので, 極限は存在しない. 原点のところで曲面が裂けている.")
    else:
        st.caption("x = r cos θ, y = r sin θ とおくと, 値は r cos²θ sin θ で, 絶対値は r 以下である. どの方向からでも, どんな近づき方でも 0 に近づく.")
    st.markdown("極限値が存在して $\\displaystyle\\lim_{(x,y)\\to(a,b)}f(x,\\ y)=f(a,\\ b)$ が成り立つとき, $f(x,\\ y)$ は点 $(a,\\ b)$ で**連続**であるという.")


def _fv_practice():
    st.subheader("練習問題")
    st.markdown(
        "**問1** 次の関数の定義域を求めよ. (1) $z=\\log(x-y)$　(2) $z=\\dfrac{1}{x^2+y^2-1}$\n\n"
        "**問2** 次の関数はどのような曲面を表すか. (1) $z=3-\\sqrt{x^2+y^2}$　(2) $z=-x+4y+2$\n\n"
        "**問3** 次の極限を調べよ. (1) $\\displaystyle\\lim_{(x,y)\\to(1,-2)}(x^2y+3y)$　(2) $\\displaystyle\\lim_{(x,y)\\to(0,0)}\\dfrac{2x^2+y^2}{x^2+y^2}$　(3) $\\displaystyle\\lim_{(x,y)\\to(0,0)}\\dfrac{x^3}{x^2+y^2}$")
    if answer("pr_fv2"):
        st.markdown(
            "**答1** (1) $x>y$. (2) $x^2+y^2\\neq 1$ (単位円の周をのぞいた平面全体).\n\n"
            "**答2** (1) 直線 $z=3-x$ $(x\\geqq 0)$ を $z$ 軸のまわりに回転した面で, 点 $(0,\\ 0,\\ 3)$ を頂点とする下に開いた円錐面. (2) 点 $(0,\\ 0,\\ 2)$ を通り, 法線ベクトルの1つが $(1,\\ -4,\\ 1)$ の平面.\n\n"
            "**答3** (1) $-2-6=-8$. (2) $x$ 軸に沿って近づくと $2$, $y$ 軸に沿って近づくと $1$ なので, 存在しない. (3) $x=r\\cos\\theta,\\ y=r\\sin\\theta$ とおくと $\\left|r\\cos^3\\theta\\right|\\leqq r\\to 0$. 極限値は $0$.")


def tab_twovar():
    _fv_def()
    _fv_cut()
    _fv_rot()
    _fv_lim()
    _fv_practice()


# ------------------------------------------------------------
# 2. 偏導関数
# ------------------------------------------------------------
def _pd_def():
    st.subheader("偏微分係数と偏導関数")
    st.markdown("関数 $z=f(x,\\ y)$ で $y$ を一定の値 $b$ に固定すると, $x$ だけの関数 $f(x,\\ b)$ になる. これが $x=a$ で微分可能であるとき, その微分係数を, 点 $(a,\\ b)$ における $x$ についての**偏微分係数**といい, $f_x(a,\\ b)$ と書く. $y$ についても同様である.")
    st.latex(r"""\begin{aligned}
f_x(a,\ b)&=\lim_{h\to 0}\frac{f(a+h,\ b)-f(a,\ b)}{h}\\
f_y(a,\ b)&=\lim_{k\to 0}\frac{f(a,\ b+k)-f(a,\ b)}{k}
\end{aligned}""")
    st.markdown("各点 $(x,\\ y)$ に偏微分係数を対応させた関数を**偏導関数**といい, 次のように書く. 偏導関数を求めることを**偏微分する**という.")
    st.latex(r"""\begin{aligned}
&f_x,\quad z_x,\quad \frac{\partial f}{\partial x},\quad \frac{\partial z}{\partial x}\\
&f_y,\quad z_y,\quad \frac{\partial f}{\partial y},\quad \frac{\partial z}{\partial y}
\end{aligned}""")
    st.info("$f_x$ を求めるには, $y$ を**定数とみなして** $x$ で微分する. $f_y$ を求めるには, $x$ を定数とみなして $y$ で微分する.")


def _pd_ex():
    with st.container(border=True):
        st.markdown("**例1** $z=x^3-4x^2y+5y^2$ のとき")
        st.latex(r"z_x=3x^2-8xy,\qquad z_y=-4x^2+10y")
        st.markdown("$5y^2$ は $x$ を含まないので, $x$ で偏微分すると $0$ になる.")
    with st.container(border=True):
        st.markdown("**例2** $z=\\cos(3x-y^2)$ のとき, 合成関数の微分により")
        st.latex(r"z_x=-3\sin(3x-y^2),\qquad z_y=2y\sin(3x-y^2)")
    with st.container(border=True):
        st.markdown("**例3** $z=\\dfrac{y}{x+y}$ のとき, 商の微分により")
        st.latex(r"z_x=-\frac{y}{(x+y)^2},\qquad z_y=\frac{1\cdot(x+y)-y\cdot 1}{(x+y)^2}=\frac{x}{(x+y)^2}")
    with st.container(border=True):
        st.markdown("**例4** 3変数の関数でも同様である. $f(x,\\ y,\\ z)=xy^2+yz^3$ のとき $f_x=y^2,\\ f_y=2xy+z^3,\\ f_z=3yz^2$.")


def _pd_fig():
    st.subheader("図形的な意味")
    st.markdown("曲面 $z=f(x,\\ y)$ を平面 $y=b$ で切った切り口の曲線で, $x=a$ の点における接線の傾きが $f_x(a,\\ b)$ である. 平面 $x=a$ で切った切り口の接線の傾きが $f_y(a,\\ b)$ である.")
    f = lambda x, y: 4 - x * x / 2 - y * y / 4 + x * y / 4    # noqa: E731
    which = st.radio("切る平面", ["$y=b$ ($f_x$ を見る)", "$x=a$ ($f_y$ を見る)"], horizontal=True, key="pd_w")
    c1, c2 = st.columns(2)
    with c1:
        a = st.slider("$a$", -2.0, 2.0, 1.0, 0.1, key="pd_a")
    with c2:
        b = st.slider("$b$", -2.0, 2.0, -0.5, 0.1, key="pd_b")
    X = which.startswith("$y=b$")
    z0, fx, fy = f(a, b), -a + b / 4, -b / 2 + a / 4
    s, zr = np.linspace(-2.5, 2.5, 81), (-2, 5.5)
    m, c = (fx, a) if X else (fy, b)
    cut = f(s, b) if X else f(a, s)
    L = np.array([-1.3, 1.3])
    with c1:
        fig = go.Figure()
        fig.add_trace(surface(*grid(f, (-2.5, 2.5), (-2.5, 2.5)), op=0.75))
        P, Q, O = np.tile([-2.5, 2.5], (2, 1)), np.full((2, 2), b if X else a), np.outer(np.array(zr, float), [1, 1])
        fig.add_trace(surface(P, Q, O, C4, 0.25) if X else surface(Q, P, O, C4, 0.25))
        fig.add_trace(curve3(s, b, cut, C2) if X else curve3(a, s, cut, C2))
        fig.add_trace(curve3(a + L, b, z0 + m * L, C3) if X else curve3(a, b + L, z0 + m * L, C3))
        fig.add_trace(point3(a, b, z0))
        scene3(fig, (-2.5, 2.5), (-2.5, 2.5), zr, 380)
        show(fig, key="pd_fig")
    with c2:
        fig = go.Figure()
        fig.add_trace(_line(s, cut, "切り口の曲線", C2, 3))
        fig.add_trace(_line(c + L, z0 + m * L, "接線", C3, 2.5))
        fig.add_trace(_dot(c, z0, "P"))
        layout(fig, height=380, xlab="x" if X else "y", ylab="z", xrange=(-2.5, 2.5), yrange=zr)
        show(fig, key="pd_fig2")
    st.markdown(f"$f(x,\\ y)=4-\\dfrac12x^2-\\dfrac14y^2+\\dfrac14xy$, 接線の傾きは ${'f_x' if X else 'f_y'}({a:.1f},\\ {b:.1f})={m + 0.0:.3f}$.")


def _pd_practice():
    st.subheader("練習問題")
    st.markdown(
        "**問1** 次の関数を偏微分せよ.\n\n"
        "(1) $z=2x^4y-3xy^2+y$　(2) $z=e^{2x}\\sin 3y$　(3) $z=\\log(x^2+4y)$　(4) $z=\\sqrt{5x-y^2}$　(5) $z=\\dfrac{x-y}{x+3y}$　(6) $z=(x+2y)e^{xy}$\n\n"
        "**問2** $f(x,\\ y)=x^2y^3-\\dfrac xy$ について, $f_x(2,\\ 1)$ と $f_y(2,\\ 1)$ を求めよ.\n\n"
        "**問3** $f(x,\\ y,\\ z)=xe^{yz}$ を偏微分せよ.")
    if answer("pr_pd"):
        st.markdown(
            "**答1** (1) $z_x=8x^3y-3y^2$, $z_y=2x^4-6xy+1$. (2) $z_x=2e^{2x}\\sin 3y$, $z_y=3e^{2x}\\cos 3y$. (3) $z_x=\\dfrac{2x}{x^2+4y}$, $z_y=\\dfrac{4}{x^2+4y}$.\n\n"
            "(4) $z_x=\\dfrac{5}{2\\sqrt{5x-y^2}}$, $z_y=-\\dfrac{y}{\\sqrt{5x-y^2}}$. (5) $z_x=\\dfrac{4y}{(x+3y)^2}$, $z_y=-\\dfrac{4x}{(x+3y)^2}$. (6) $z_x=(1+xy+2y^2)e^{xy}$, $z_y=(2+x^2+2xy)e^{xy}$.\n\n"
            "**答2** $f_x=2xy^3-\\dfrac1y$, $f_y=3x^2y^2+\\dfrac{x}{y^2}$ より $f_x(2,\\ 1)=3$, $f_y(2,\\ 1)=14$.\n\n"
            "**答3** $f_x=e^{yz}$, $f_y=xze^{yz}$, $f_z=xye^{yz}$.")


def tab_partial():
    _pd_def()
    _pd_ex()
    _pd_fig()
    _pd_practice()
