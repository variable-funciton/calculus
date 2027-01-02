"""数学IIIB 2章 2節 3. 陰関数の微分法, 4. 条件つき極値問題, 5. 包絡線, コラム 関数の不連続性"""
import numpy as np
import plotly.graph_objects as go
import streamlit as st

from common import C1, C2, C3, C4, layout, show
from topics.int_basic import _dot, _line
from topics.partial_basic import curve3, scene3, surface
from topics.partial_extrema import contour

PI = float(np.pi)


# ------------------------------------------------------------
# 3. 陰関数の微分法
# ------------------------------------------------------------
def _ip_def():
    st.subheader("陰関数とその導関数")
    st.markdown("方程式 $f(x,\\ y)=0$ から, 定義域と値域を適当に定めると, $y$ が $x$ の関数として定まることがある. この関数を, $f(x,\\ y)=0$ から定まる**陰関数**という. $y$ について解けなくても, 導関数は求められる. $f(x,\\ y)=0$ の両辺を $x$ で微分すると, 合成関数の微分法により $f_x+f_y\\dfrac{dy}{dx}=0$. よって, $f_y\\neq 0$ のとき")
    st.latex(r"\frac{dy}{dx}=-\frac{f_x}{f_y}")
    with st.container(border=True):
        st.markdown("**例1** $x^2+xy+y^2-3=0$ のとき, 左辺を $f$ とおくと $f_x=2x+y,\\ f_y=x+2y$ なので")
        st.latex(r"\frac{dy}{dx}=-\frac{2x+y}{x+2y}")
        st.markdown("点 $(1,\\ 1)$ における接線の傾きは $-1$ である.")
    st.warning("分子が $f_x$, 分母が $f_y$ で, 前に**マイナス**がつく. $\\dfrac{dy}{dx}$ の形につられて, 分子を $f_y$ にしないこと.")


def _ip_fig():
    st.subheader("曲線の上の接線")
    d = st.slider("点の位置(度)", 0, 360, 60, 5, key="ip_d")
    q = np.linspace(0, 2 * PI, 300)
    X = lambda t: np.cos(t) + 3 ** 0.5 * np.sin(t)            # noqa: E731
    Y = lambda t: np.cos(t) - 3 ** 0.5 * np.sin(t)            # noqa: E731
    t = np.radians(d)
    a, b = float(X(t)), float(Y(t))
    fx, fy = 2 * a + b, a + 2 * b
    L = float(np.hypot(fx, fy))
    u, v = -fy / L, fx / L
    fig = go.Figure()
    fig.add_trace(contour(lambda x, y: x * x + x * y + y * y - 3, (-3, 3), (-3, 3)))
    fig.add_trace(_line(X(q), Y(q), "x² + xy + y² = 3", C1, 3.5))
    fig.add_trace(_line([a - 1.5 * u, a + 1.5 * u], [b - 1.5 * v, b + 1.5 * v], "接線", C3, 3))
    fig.add_trace(_line([a, a + 0.25 * fx], [b, b + 0.25 * fy], "ベクトル (fx, fy)", C4, 3))
    fig.add_trace(_dot(a, b, "点"))
    layout(fig, height=440, xlab="x", ylab="y", xrange=(-3, 3), yrange=(-3, 3), equal=True)
    show(fig, key="ip_fig")
    if abs(fy) > 1e-6:
        st.markdown(f"点 $({a + 0.0:.3f},\\ {b + 0.0:.3f})$ で $f_x={fx + 0.0:.3f},\\ f_y={fy + 0.0:.3f}$, $\\dfrac{{dy}}{{dx}}=-\\dfrac{{f_x}}{{f_y}}={-fx / fy + 0.0:.3f}$.")
    else:
        st.markdown(f"点 $({a + 0.0:.3f},\\ {b + 0.0:.3f})$ で $f_y=0$ なので, 接線は $y$ 軸に平行である.")
    st.caption("ベクトル (fx, fy) は, いつも曲線に垂直である. 背景は z = f(x, y) の等高線で, 曲線は高さ 0 の等高線になっている.")


def _ip_three():
    st.subheader("3変数の場合と接平面")
    st.markdown("方程式 $f(x,\\ y,\\ z)=0$ から $z$ が $x,\\ y$ の関数として定まるとき, 同様にして, $f_z\\neq 0$ のとき")
    st.latex(r"\frac{\partial z}{\partial x}=-\frac{f_x}{f_z},\qquad\frac{\partial z}{\partial y}=-\frac{f_y}{f_z}")
    st.markdown("また, 曲面 $f(x,\\ y,\\ z)=0$ 上の点 $(x_0,\\ y_0,\\ z_0)$ における接平面の方程式は, その点での $f_x,\\ f_y,\\ f_z$ の値を $p,\\ q,\\ r$ (少なくとも1つは $0$ でない)とすると")
    st.latex(r"p(x-x_0)+q(y-y_0)+r(z-z_0)=0")
    with st.container(border=True):
        st.markdown("**例2** 曲面 $x^2+2y^2+3z^2=6$ 上の点 $(1,\\ 1,\\ 1)$ における接平面を求める. $f=x^2+2y^2+3z^2-6$ とおくと $f_x=2x,\\ f_y=4y,\\ f_z=6z$ で, 点 $(1,\\ 1,\\ 1)$ での値は $2,\\ 4,\\ 6$. よって $2(x-1)+4(y-1)+6(z-1)=0$, すなわち $x+2y+3z=6$.")


def _ip_practice():
    st.subheader("練習問題")
    st.markdown(
        "**問1** 次の方程式で定まる $x$ の関数 $y$ について, $\\dfrac{dy}{dx}$ を求めよ. (1) $x^3+y^2=xy$　(2) $e^{xy}=x+y$\n\n"
        "**問2** $xyz+z^3=2$ で定まる $x,\\ y$ の関数 $z$ を偏微分せよ.\n\n"
        "**問3** 曲面 $xy+yz+zx=3$ 上の点 $(1,\\ 1,\\ 1)$ における接平面の方程式を求めよ.")
    if st.toggle("解答・解説を表示", key="pr_ip"):
        st.markdown(
            "**答1** (1) $f=x^3+y^2-xy$ とおくと $\\dfrac{dy}{dx}=-\\dfrac{3x^2-y}{2y-x}$. (2) $f=e^{xy}-x-y$ とおくと $\\dfrac{dy}{dx}=-\\dfrac{ye^{xy}-1}{xe^{xy}-1}$.\n\n"
            "**答2** $f=xyz+z^3-2$ とおくと $f_x=yz,\\ f_y=xz,\\ f_z=xy+3z^2$. $z_x=-\\dfrac{yz}{xy+3z^2}$, $z_y=-\\dfrac{xz}{xy+3z^2}$.\n\n"
            "**答3** $f_x=y+z,\\ f_y=x+z,\\ f_z=x+y$ の値はすべて $2$. $2(x-1)+2(y-1)+2(z-1)=0$, すなわち $x+y+z=3$.")


def tab_implicit():
    _ip_def()
    _ip_fig()
    _ip_three()
    _ip_practice()


# ------------------------------------------------------------
# 4. 条件つき極値問題
# ------------------------------------------------------------
def _cx_def():
    st.subheader("条件つき極値")
    st.markdown("点 $(x,\\ y)$ が, 条件 $\\varphi(x,\\ y)=0$ で表される曲線の上だけを動くときの, $z=f(x,\\ y)$ の極値を考える.")
    st.info("条件 $\\varphi(x,\\ y)=0$ のもとで $f(x,\\ y)$ が極値をとる点では, $\\varphi_x\\neq 0,\\ \\varphi_y\\neq 0$ のとき $\\dfrac{f_x}{\\varphi_x}=\\dfrac{f_y}{\\varphi_y}$ が成り立つ.")
    st.markdown("**理由** 条件から $y$ を $x$ の関数とみると, 陰関数の微分法より $\\dfrac{dy}{dx}=-\\dfrac{\\varphi_x}{\\varphi_y}$. 極値をとる点では $\\dfrac{dz}{dx}=f_x+f_y\\dfrac{dy}{dx}=0$ なので, 代入して整理すると得られる.")
    st.markdown("この等式と $\\varphi(x,\\ y)=0$ を連立して解くと, 極値をとり得る点がわかる. 比の値を $\\lambda$ とおいて $f_x=\\lambda\\varphi_x,\\ f_y=\\lambda\\varphi_y$ と書いてもよい(**ラグランジュの乗数法**).")


def _cx_ex():
    with st.container(border=True):
        st.markdown("**例1** $x^2+y^2=5$ のとき, $z=2x+y$ の最大値と最小値を求める. $\\varphi=x^2+y^2-5$ とおくと")
        st.latex(r"\frac{2}{2x}=\frac{1}{2y}\quad\text{より}\quad x=2y")
        st.markdown("$x^2+y^2=5$ に代入して $5y^2=5$, $y=\\pm 1$. 極値をとり得る点は $(2,\\ 1),\\ (-2,\\ -1)$. 円の上の点は $x=\\sqrt5\\cos\\theta,\\ y=\\sqrt5\\sin\\theta$ と表され, $z$ は $\\theta$ の連続関数なので, 最大値と最小値をもつ. よって, 点 $(2,\\ 1)$ で最大値 $5$, 点 $(-2,\\ -1)$ で最小値 $-5$.")


def _cx_fig():
    st.subheader("等高線と条件の曲線が接する")
    d = st.slider("点の位置(度)", 0, 360, 75, 1, key="cx_d")
    R = 5 ** 0.5
    t, q = np.radians(d), np.linspace(0, 2 * PI, 300)
    a, b = R * float(np.cos(t)), R * float(np.sin(t))
    z = 2 * a + b
    c1, c2 = st.columns(2)
    with c1:
        fig = go.Figure()
        fig.add_trace(contour(lambda x, y: 2 * x + y, (-3.5, 3.5), (-3.5, 3.5)))
        fig.add_trace(_line(R * np.cos(q), R * np.sin(q), "条件の円", C1, 3.5))
        s = np.array([-3.5, 3.5])
        fig.add_trace(_line((z - s) / 2, s, "いまの高さの等高線", C4, 3))
        fig.add_trace(_dot(a, b, "点"))
        layout(fig, height=370, xlab="x", ylab="y", xrange=(-3.5, 3.5), yrange=(-3.5, 3.5), legend=False)
        show(fig, key="cx_fig")
    with c2:
        fig = go.Figure()
        fig.add_trace(_line(np.degrees(q), 2 * R * np.cos(q) + R * np.sin(q), "z", C1, 3))
        fig.add_trace(_dot(d, z, "いま"))
        layout(fig, height=370, xlab="点の位置(度)", ylab="z = 2x + y", xrange=(0, 360), yrange=(-6, 6), legend=False)
        show(fig, key="cx_fig2")
    st.markdown(f"点 $({a + 0.0:.3f},\\ {b + 0.0:.3f})$ で $z={z + 0.0:.3f}$.")
    st.caption("等高線(橙)が円と交わっている間は, 円に沿って動くと z が増減する. ちょうど接したところ(約 27° と 207°)で, 最大・最小になる.")


def _cx_app():
    st.subheader("応用: 材料が最も少ない容器")
    with st.container(border=True):
        st.markdown("**例2** 底面が1辺 $x$ の正方形, 高さが $y$ で, ふたのない直方体の容器を作る. 容積が $4$ のとき, 表面積 $S=x^2+4xy$ を最小にする $x,\\ y$ を求める. ただし, 最小値をもつとしてよい.")
        st.markdown("条件は $\\varphi=x^2y-4=0$. $S_x=2x+4y,\\ S_y=4x,\\ \\varphi_x=2xy,\\ \\varphi_y=x^2$ なので")
        st.latex(r"\frac{2x+4y}{2xy}=\frac{4x}{x^2}\quad\text{より}\quad x=2y")
        st.markdown("$x^2y=4$ に代入して $4y^3=4$, $y=1,\\ x=2$. 高さが底面の辺の半分のとき, 表面積は最小値 $12$ になる.")


def _cx_practice():
    st.subheader("練習問題")
    st.markdown(
        "**問1** $x^2+4y^2=8$ のとき, $z=xy$ の最大値と最小値を求めよ. ただし, 最大値と最小値をもつとしてよい.\n\n"
        "**問2** 正の数 $x,\\ y$ が $2x+3y=12$ を満たすとき, $z=xy$ の最大値を求めよ. ただし, 最大値をもつとしてよい.")
    if st.toggle("解答・解説を表示", key="pr_cx"):
        st.markdown(
            "**答1** $\\dfrac{y}{2x}=\\dfrac{x}{8y}$ より $x^2=4y^2$. $8y^2=8$ から $y=\\pm 1,\\ x=\\pm 2$ (複号は任意の組合せ). $(2,\\ 1),\\ (-2,\\ -1)$ で最大値 $2$, $(2,\\ -1),\\ (-2,\\ 1)$ で最小値 $-2$. (等式の分母が $0$ になる $x=0$ または $y=0$ の点では $z=0$ で, 最大でも最小でもない.)\n\n"
            "**答2** $\\dfrac y2=\\dfrac x3$ より $3y=2x$. 条件に代入して $4x=12$, $x=3,\\ y=2$. 最大値は $6$.")


def tab_cond():
    _cx_def()
    _cx_ex()
    _cx_fig()
    _cx_app()
    _cx_practice()


# ------------------------------------------------------------
# 5. 包絡線
# ------------------------------------------------------------
def _nv_def():
    st.subheader("曲線群と包絡線")
    st.markdown("$x,\\ y$ のほかに定数 $\\alpha$ をふくむ方程式 $f(x,\\ y,\\ \\alpha)=0$ は, $\\alpha$ の値を決めるごとに1つの曲線を表す. $\\alpha$ を変化させて得られる曲線の集まりを**曲線群**, $\\alpha$ を**パラメータ**という. 曲線群のすべての曲線に接する曲線(または直線)を, 曲線群の**包絡線**という.")
    st.info("包絡線上の点は $f(x,\\ y,\\ \\alpha)=0,\\ f_\\alpha(x,\\ y,\\ \\alpha)=0$ を満たす. この2式から $\\alpha$ を**消去**すると, 包絡線の方程式が得られる.")
    with st.container(border=True):
        st.markdown("**例1** 直線群 $x\\cos\\alpha+y\\sin\\alpha=1$ の包絡線を求める. $\\alpha$ で偏微分すると $-x\\sin\\alpha+y\\cos\\alpha=0$. 2つの式をそれぞれ2乗してたすと")
        st.latex(r"x^2(\cos^2\alpha+\sin^2\alpha)+y^2(\sin^2\alpha+\cos^2\alpha)=1\quad\text{すなわち}\quad x^2+y^2=1")
        st.markdown("包絡線は, 原点を中心とする半径 $1$ の円である.")


NV = {  # 名前 → (曲線(媒介変数 s), α の範囲, 最初の α, 包絡線の点, 範囲, 包絡線の式)
    "$x\\cos\\alpha+y\\sin\\alpha=1$": (lambda a, s: (np.cos(a) - 4 * s * np.sin(a), np.sin(a) + 4 * s * np.cos(a)), (0.0, 2 * PI), 0.8, lambda a: (np.cos(a), np.sin(a)), (-2.5, 2.5, -2.5, 2.5), "x^2+y^2=1"),
    "$y=\\alpha x-\\dfrac{(1+\\alpha^2)x^2}{2}$": (lambda a, s: (2 * a / (1 + a * a) * (s + 1) / 2, a * (2 * a / (1 + a * a) * (s + 1) / 2) - (1 + a * a) * (2 * a / (1 + a * a) * (s + 1) / 2) ** 2 / 2), (0.3, 6.0), 1.5, lambda a: (1 / a, (1 - 1 / a ** 2) / 2), (0.0, 1.2, 0.0, 0.6), r"y=\dfrac{1-x^2}{2}"),
    "$(x-\\alpha)^2+y^2=2\\alpha$": (lambda a, s: (a + np.sqrt(2 * a) * np.cos(PI * s), np.sqrt(2 * a) * np.sin(PI * s)), (0.55, 5.0), 1.5, lambda a: (a - 1, np.sqrt(np.maximum(2 * a - 1, 0))), (-1.5, 7.5, -4.5, 4.5), "y^2=2x+1"),
}


def _nv_fig():
    st.subheader("曲線群をかいてみる")
    name = st.radio("曲線群", list(NV), key="nv_f")
    g, (lo, hi), a0, env, (x0, x1, y0, y1), tex = NV[name]
    a = st.slider("$\\alpha$", lo, round(hi, 2), a0, 0.05, key=f"nv_a_{name}")
    on = st.toggle("包絡線を表示", key="nv_on")
    s = np.linspace(-1, 1, 161)
    fig = go.Figure()
    A = np.linspace(lo, hi, 29) if not name.startswith("$y") else np.tan(np.linspace(np.arctan(lo), np.arctan(hi), 23))
    for i, b in enumerate(A):
        fig.add_trace(_line(*g(float(b), s), "曲線群" if i == 0 else None, "#9fb8cc", 1))
    fig.add_trace(_line(*g(a, s), "いまの α の曲線", C1, 3.5))
    if on:
        b = np.linspace(lo, hi, 400) if not name.startswith("$y") else np.linspace(1.0, 60.0, 4000)
        X, Y = env(b)
        fig.add_trace(_line(X, Y, "包絡線", C2, 3))
        if name.startswith("$(x"):
            fig.add_trace(_line(X, -Y, None, C2, 3))
        p = env(a)
        if y0 <= float(p[1]) <= y1:
            fig.add_trace(_dot(float(p[0]), float(p[1]), "接点", C4))
    layout(fig, height=440, xlab="x", ylab="y", xrange=(x0, x1), yrange=(y0, y1))
    show(fig, key="nv_fig")
    if on:
        st.markdown(f"包絡線は ${tex}$.")
    if name.startswith("$y"):
        st.caption("原点から, 一定の速さで角度を変えて投げ上げた物体の道すじ(α は最初の向きの傾き, 長さの単位は適当に選んである). 包絡線の外側へは, どの角度で投げても届かない.")


def _nv_throw():
    with st.container(border=True):
        st.markdown("**例2** (投げた物体が届く範囲) 曲線群 $y=\\alpha x-\\dfrac{(1+\\alpha^2)x^2}{2}$ $(x>0)$ の包絡線を求める. $f=\\alpha x-\\dfrac{(1+\\alpha^2)x^2}{2}-y$ とおくと $f_\\alpha=x-\\alpha x^2=0$ より $\\alpha=\\dfrac1x$. もとの式に代入して")
        st.latex(r"y=1-\frac{x^2+1}{2}=\frac{1-x^2}{2}")
    st.caption("2式から α を消去して得られる曲線には, 包絡線でないもの(曲線のとがった点などの集まり)が混じることがある. 図で確かめるとよい.")


def _nv_practice():
    st.subheader("練習問題")
    st.markdown("**問** $\\alpha$ をパラメータとする次の曲線群の包絡線の方程式を求めよ. (1) $y=\\alpha x+\\dfrac1\\alpha$　(2) $(x-\\alpha)^2+y^2=2\\alpha$")
    if st.toggle("解答・解説を表示", key="pr_nv"):
        st.markdown(
            "**答** (1) $\\alpha$ で偏微分して $x-\\dfrac{1}{\\alpha^2}=0$. $x=\\dfrac{1}{\\alpha^2}$ を代入して $y=\\dfrac1\\alpha+\\dfrac1\\alpha=\\dfrac2\\alpha$. よって $y^2=\\dfrac{4}{\\alpha^2}=4x$.\n\n"
            "(2) $\\alpha$ で偏微分して $-2(x-\\alpha)=2$, $\\alpha=x+1$. もとの式に代入して $1+y^2=2(x+1)$, すなわち $y^2=2x+1$.")


def tab_envelope():
    _nv_def()
    _nv_throw()
    _nv_fig()
    _nv_practice()


# ------------------------------------------------------------
# コラム 関数の不連続性
# ------------------------------------------------------------
def tab_column():
    st.subheader("限りなく細かく振動する関数")
    st.markdown("ある点で連続でないとき, 関数はその点で**不連続**であるという. グラフが飛ぶだけが不連続ではない. 例えば $f(x)=\\cos\\dfrac1x$ $(x\\neq 0)$, $f(0)=0$ は, $x=0$ に近づくほど細かく振動し, 極限値をもたない.")
    m = st.slider("見る範囲の幅(10 の何乗か)", -3.0, 0.0, -0.3, 0.1, key="dn_m")
    w = 10.0 ** m
    u = np.linspace(1 / w, 1 / w + 120, 4000)
    x = 1 / u
    fig = go.Figure()
    fig.add_trace(_line(np.concatenate([-x, [0.0], x[::-1]]), np.concatenate([np.cos(u), [0.0], np.cos(u[::-1])]), "cos(1/x)", C1, 1.5))
    layout(fig, height=300, xlab="x", ylab="y", xrange=(-w, w), yrange=(-1.2, 1.2), legend=False)
    show(fig, key="dn_fig")
    st.caption("どれだけ拡大しても, 原点の近くの振動はなくならない(原点のごく近くは, かききれないので省いてある).")
    st.subheader("直線では見つからない不連続")
    st.markdown("2変数関数には, もっと気づきにくい不連続がある.")
    st.latex(r"f(x,\ y)=\frac{x^2y}{x^4+y^2}\quad((x,\ y)\neq(0,\ 0)),\qquad f(0,\ 0)=0")
    st.markdown("直線 $y=mx$ $(m\\neq 0)$ に沿って原点に近づくと $f(x,\\ mx)=\\dfrac{mx}{x^2+m^2}\\to 0$ となり, $x$ 軸, $y$ 軸の上では, いつも $0$ である. つまり, **どの直線**に沿っても $0$ に近づく. ところが, 放物線 $y=cx^2$ に沿って近づくと")
    st.latex(r"f(x,\ cx^2)=\frac{cx^4}{x^4+c^2x^4}=\frac{c}{1+c^2}")
    st.markdown("で, 一定の値のままである. したがって極限は存在せず, 原点で不連続である.")
    kind = st.radio("近づく道", ["直線 $y=mx$", "放物線 $y=cx^2$"], horizontal=True, key="dn_k")
    c = st.slider("$m$ または $c$ の値", -3.0, 3.0, 1.0, 0.25, key="dn_c")
    f = lambda x, y: x * x * y / (x ** 4 + y * y)             # noqa: E731
    # 放物線に沿った格子(y = s x², |s| を tan で広げる)で, 原点の近くの谷と山をきれいにかく
    a, q = np.linspace(0.02, 1, 40), np.linspace(-1.5, 1.5, 81)
    fig = go.Figure()
    for sg in (1, -1):
        X, Q = np.meshgrid(a, np.tan(q))
        Y = np.clip(Q * X ** 2, -1, 1)
        fig.add_trace(surface(sg * X, Y, f(X, Y), op=0.9))
    t = np.linspace(0.03, 1, 80)
    y = c * t if kind.startswith("直線") else c * t * t
    k = np.abs(y) <= 1
    fig.add_trace(curve3(t[k], y[k], f(t[k], y[k]), C2, 9))
    scene3(fig, (-1, 1), (-1, 1), (-0.6, 0.6), 440, eye=(1.2, -1.9, 1.5))
    show(fig, key="dn_fig2")
    e = 0.01
    v = f(e, c * e) if kind.startswith("直線") else f(e, c * e * e)
    st.markdown(f"$x=0.01$ まで近づいたときの値は ${float(v) + 0.0 if c else 0.0:.4f}$.")
    st.caption("1変数の関数では, 近づき方は右からと左からの2通りだけだった. 2変数では, 近づき方が無数にある. 「近づき方によらず」という言葉は, 直線だけでなく, あらゆる道を指している.")
