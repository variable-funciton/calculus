"""数学IV 3章 1節 1. 2重積分の定義, 2. 2重積分の計算, 3. 積分順序の変更, 4. 立体の体積"""
import numpy as np
import plotly.graph_objects as go
import streamlit as st

from common import C1, C2, C3, C4, GRAY, layout, show
from topics.int_basic import _line
from topics.partial_basic import curve3, grid, scene3, surface


def wall(x, y, z, color, op=0.5):
    """底面の曲線 (x, y) の上に立つ, 高さ z の壁"""
    x, y, z = np.broadcast_arrays(np.asarray(x, float), np.asarray(y, float), np.asarray(z, float))
    return surface(np.array([x, x]), np.array([y, y]), np.array([0 * z, z]), color, op)


def area(x, lo, hi, name, color="rgba(31,119,180,0.25)"):
    """2曲線の間をぬる"""
    return go.Scatter(x=np.concatenate([x, x[::-1]]), y=np.concatenate([lo, hi[::-1]]), fill="toself", fillcolor=color, mode="lines", line=dict(color=C1, width=2), name=name, hoverinfo="skip")


def simpson(f, a, b, n=200):
    """定積分(a, b は配列でもよい)"""
    t = np.linspace(0, 1, n + 1)
    w = np.ones(n + 1)
    w[1:-1:2], w[2:-1:2] = 4, 2
    a, b = np.asarray(a, float)[..., None], np.asarray(b, float)[..., None]
    return np.sum(w * f(a + (b - a) * t), axis=-1) * (b - a)[..., 0] / (3 * n)


# ------------------------------------------------------------
# 1. 2重積分の定義
# ------------------------------------------------------------
def _dd_def():
    st.subheader("体積を直方体で近似する")
    st.markdown("長方形の領域 $D:\\ a\\leqq x\\leqq b,\\ c\\leqq y\\leqq d$ で連続な関数 $f(x,\\ y)\\geqq 0$ について, 曲面 $z=f(x,\\ y)$ と $D$ の間にある立体の体積を考える. $D$ を $mn$ 個の小さな長方形に分け, それぞれの上に, その中の1点 $(\\xi_{ij},\\ \\eta_{ij})$ での値を高さとする直方体を立てると, 体積の和は")
    st.latex(r"R_{mn}=\sum_{i=1}^{m}\sum_{j=1}^{n}f(\xi_{ij},\ \eta_{ij})\,\Delta x_i\Delta y_j")
    st.markdown("である. 分け方を限りなく細かくするとき, 点のとり方によらず $R_{mn}$ が一定の値に近づくならば, $f(x,\\ y)$ は $D$ で**積分可能**であるといい, その値を**2重積分**といって次のように書く. 連続な関数は積分可能である.")
    st.latex(r"\iint_Df(x,\ y)\,dxdy")


def _dd_fig():
    f = lambda x, y: 4 - x * x - y * y                        # noqa: E731
    c1, c2 = st.columns(2)
    with c1:
        n = st.select_slider("1辺を分ける数", [1, 2, 3, 4, 6, 8, 12, 16, 24], value=4, key="dd_n")
    with c2:
        r = st.radio("高さをとる点", ["中央", "左下の角"], horizontal=True, key="dd_r")
    g = np.linspace(-1, 1, n + 1)
    p = (g[:-1] + g[1:]) / 2 if r == "中央" else g[:-1]
    H = f(*np.meshgrid(p, p))
    R = float(H.sum()) * (2 / n) ** 2
    e = np.repeat(g, 2)                                       # 階段の形の曲面(ふちは高さ 0)
    Z = np.zeros((2 * n + 2, 2 * n + 2))
    Z[1:-1, 1:-1] = np.repeat(np.repeat(H, 2, axis=0), 2, axis=1)
    fig = go.Figure()
    X, Y = np.meshgrid(e, e)
    fig.add_trace(go.Surface(x=X, y=Y, z=Z, showscale=False, colorscale=[[0, C1], [1, C1]], opacity=0.95, hoverinfo="skip", lighting=dict(ambient=0.75, diffuse=0.45, specular=0.05)))
    fig.add_trace(surface(*grid(f, (-1, 1), (-1, 1)), C4, 0.35))
    scene3(fig, (-1.2, 1.2), (-1.2, 1.2), (0, 4.2), 430)
    show(fig, key="dd_fig")
    st.markdown(f"$z=4-x^2-y^2$, $D:\\ -1\\leqq x\\leqq 1,\\ -1\\leqq y\\leqq 1$. ${n * n}$ 個の直方体の体積の和は $R={R:.4f}$. 体積の正確な値は $\\dfrac{{40}}{{3}}=13.3333\\cdots$ である(計算の方法は次の項で学ぶ).")


def _dd_gen():
    st.subheader("一般の領域と, 2重積分の性質")
    st.markdown("$D$ が長方形でないときは, $D$ をふくむ長方形を考え, $D$ の外では $f=0$ として同じように定める. $f(x,\\ y)\\geqq 0$ のとき, 2重積分は, 曲面 $z=f(x,\\ y)$ と領域 $D$ にはさまれた, 柱のような形の立体の体積である. $f(x,\\ y)<0$ の部分は, 体積に $-$ をつけたものになる. 特に $f(x,\\ y)=1$ のとき, 2重積分は $D$ の**面積**に等しい.")
    with st.container(border=True):
        st.markdown("**例1** 四角柱 $0\\leqq x\\leqq 2,\\ 0\\leqq y\\leqq 1,\\ z\\geqq 0$ を, 平面 $x+2y+z=6$ で切り取った立体の体積は, $D:\\ 0\\leqq x\\leqq 2,\\ 0\\leqq y\\leqq 1$ として")
        st.latex(r"V=\iint_D(6-x-2y)\,dxdy")
    st.markdown("$f,\\ g$ が $D$ で積分可能, $a,\\ b$ が定数のとき, 次の性質が成り立つ.")
    st.latex(r"""\begin{aligned}
&\iint_D\{af+bg\}\,dxdy=a\iint_Df\,dxdy+b\iint_Dg\,dxdy\\
&\iint_Df\,dxdy=\iint_{D_1}f\,dxdy+\iint_{D_2}f\,dxdy\\
&m\leqq f\leqq M\ \text{ならば}\ \ mS\leqq\iint_Df\,dxdy\leqq MS
\end{aligned}""")
    st.caption("2番目は, D を2つの領域 D₁, D₂ に分けたとき. 3番目の S は D の面積である.")


def _dd_practice():
    st.subheader("練習問題")
    st.markdown(
        "**問1** $D:\\ x^2+y^2\\leqq 9$ のとき, $\\displaystyle\\iint_D2\\,dxdy$ の値を, 立体の体積を考えて求めよ.\n\n"
        "**問2** $x^2+y^2\\leqq 1,\\ z\\geqq 0$ で表される円柱を, 平面 $x+3z=6$ で切り取った立体の体積を, 2重積分で表せ.\n\n"
        "**問3** $D:\\ 0\\leqq x\\leqq 1,\\ 0\\leqq y\\leqq 2$ のとき, $2\\leqq\\displaystyle\\iint_De^{xy}\\,dxdy\\leqq 2e^2$ であることを示せ.")
    if st.toggle("解答・解説を表示", key="pr_dd"):
        st.markdown(
            "**答1** 底面の半径 $3$, 高さ $2$ の円柱の体積なので $18\\pi$.\n\n"
            "**答2** $z=\\dfrac{6-x}{3}$ で, 円柱の中では正なので $V=\\displaystyle\\iint_D\\dfrac{6-x}{3}\\,dxdy$, $D:\\ x^2+y^2\\leqq 1$.\n\n"
            "**答3** $D$ で $0\\leqq xy\\leqq 2$ なので $1\\leqq e^{xy}\\leqq e^2$. $D$ の面積は $2$ なので, 性質より成り立つ.")


def tab_def():
    _dd_def()
    _dd_fig()
    _dd_gen()
    _dd_practice()


# ------------------------------------------------------------
# 2. 2重積分の計算
# ------------------------------------------------------------
def _dc_rect():
    st.subheader("累次積分")
    st.markdown("$D:\\ a\\leqq x\\leqq b,\\ c\\leqq y\\leqq d$ とする. 立体を, $x$ 軸に垂直な平面で切った切り口の面積は $S(x)=\\displaystyle\\int_c^df(x,\\ y)\\,dy$ である. 体積は $S(x)$ を積分すれば得られる. $y$ 軸に垂直な平面で切っても同じなので")
    st.latex(r"""\begin{aligned}
\iint_Df(x,\ y)\,dxdy&=\int_a^b\left\{\int_c^df(x,\ y)\,dy\right\}dx\\
&=\int_c^d\left\{\int_a^bf(x,\ y)\,dx\right\}dy
\end{aligned}""")
    st.markdown("右辺のような積分を**累次積分**という. 内側の積分では, もう一方の変数を**定数とみなす**.")
    with st.container(border=True):
        st.markdown("**例1** $D:\\ 0\\leqq x\\leqq 2,\\ 1\\leqq y\\leqq 3$ のとき")
        st.latex(r"""\begin{aligned}
\iint_D(x+2xy)\,dxdy&=\int_0^2\left\{\int_1^3(x+2xy)\,dy\right\}dx\\
&=\int_0^2\Bigl[xy+xy^2\Bigr]_1^3dx=\int_0^210x\,dx=20
\end{aligned}""")


def _dc_gen():
    st.subheader("曲線で囲まれた領域")
    st.markdown("領域が $D:\\ a\\leqq x\\leqq b,\\ \\varphi_1(x)\\leqq y\\leqq\\varphi_2(x)$ と表されるときは, 内側の積分の端が $x$ の関数になる. $D:\\ c\\leqq y\\leqq d,\\ \\psi_1(y)\\leqq x\\leqq\\psi_2(y)$ のときは, 先に $x$ で積分する.")
    st.latex(r"""\begin{aligned}
\iint_Df\,dxdy&=\int_a^b\left\{\int_{\varphi_1(x)}^{\varphi_2(x)}f(x,\ y)\,dy\right\}dx\\
\iint_Df\,dxdy&=\int_c^d\left\{\int_{\psi_1(y)}^{\psi_2(y)}f(x,\ y)\,dx\right\}dy
\end{aligned}""")
    st.warning("**外側**の積分の端は, いつも定数である. 外側に文字の関数が残っていたら, 順序がまちがっている.")
    with st.container(border=True):
        st.markdown("**例2** $D:\\ 0\\leqq x\\leqq 1,\\ x^2\\leqq y\\leqq 1$ のとき")
        st.latex(r"\iint_Dxy\,dxdy=\int_0^1\left[\frac12xy^2\right]_{x^2}^1dx=\frac12\int_0^1(x-x^5)\,dx=\frac16")
    with st.container(border=True):
        st.markdown("**例3** $D:\\ 1\\leqq y\\leqq 2,\\ 0\\leqq x\\leqq y^2$ のとき")
        st.latex(r"\iint_D\frac xy\,dxdy=\int_1^2\left[\frac{x^2}{2y}\right]_0^{y^2}dy=\frac12\int_1^2y^3\,dy=\frac{15}{8}")


def _dc_fig():
    st.subheader("切り口の面積を積分する")
    f = lambda x, y: 4 - x * x / 2 - y * y / 2                # noqa: E731
    lo = lambda x: x * x / 4                                  # noqa: E731
    hi = lambda x: 1 + x / 2                                  # noqa: E731
    S = lambda x: (4 - x * x / 2) * (hi(x) - lo(x)) - (hi(x) ** 3 - lo(x) ** 3) / 6                                         # noqa: E731
    x0 = st.slider("切る位置 $x$", 0.0, 2.0, 0.8, 0.05, key="di_x")
    x, s = np.linspace(0, 2, 41), np.linspace(0, 1, 21)
    X, T = np.meshgrid(x, s)
    Y = lo(X) + (hi(X) - lo(X)) * T
    y = lo(x0) + (hi(x0) - lo(x0)) * s
    c1, c2 = st.columns(2)
    with c1:
        fig = go.Figure()
        fig.add_trace(surface(X, Y, 0 * X, C1, 0.35))
        fig.add_trace(surface(X, Y, f(X, Y), op=0.6))
        fig.add_trace(wall(np.full_like(y, x0), y, f(x0, y), C4, 0.95))
        fig.add_trace(curve3([x0, x0], [lo(x0), hi(x0)], [0, 0], C2, 8))
        scene3(fig, (0, 2.2), (0, 2.2), (0, 4.2), 380)
        show(fig, key="di_fig")
    with c2:
        fig = go.Figure()
        u = np.linspace(0, x0, 60)
        fig.add_trace(_line(x, S(x), "S(x)", C1, 3))
        fig.add_trace(area(u, 0 * u, S(u), "ここまでの体積", "rgba(224,123,0,0.3)"))
        layout(fig, height=380, xlab="x", ylab="S(x)", xrange=(0, 2), yrange=(0, 4.5), legend=False)
        show(fig, key="di_fig2")
    V, v = float(simpson(S, 0, 2)), float(simpson(S, 0, x0))
    st.markdown(f"$z=4-\\dfrac{{x^2+y^2}}{{2}}$, $D:\\ 0\\leqq x\\leqq 2,\\ \\dfrac{{x^2}}{{4}}\\leqq y\\leqq 1+\\dfrac x2$. 切り口の面積は $S({x0:.2f})={float(S(x0)):.3f}$, $0$ から $x$ までの体積は ${v:.3f}$, 全体の体積は ${V:.3f}$.")
    st.caption("赤い線分が, 内側の積分の範囲(φ₁(x) から φ₂(x) まで)である.")


def _dc_practice():
    st.subheader("練習問題")
    st.markdown(
        "**問** $D$ を( )内の不等式の表す領域とするとき, 次の2重積分の値を求めよ.\n\n"
        "(1) $\\displaystyle\\iint_D(3x^2-y)\\,dxdy$ $(0\\leqq x\\leqq 1,\\ 0\\leqq y\\leqq 4)$　(2) $\\displaystyle\\iint_De^{x+y}\\,dxdy$ $(0\\leqq x\\leqq 1,\\ 0\\leqq y\\leqq 2)$\n\n"
        "(3) $\\displaystyle\\iint_D(x+y)\\,dxdy$ $(0\\leqq x\\leqq 1,\\ x\\leqq y\\leqq 2x)$　(4) $\\displaystyle\\iint_D\\cos(x+y)\\,dxdy$ $\\left(0\\leqq y\\leqq\\dfrac{\\pi}{2},\\ 0\\leqq x\\leqq y\\right)$")
    if st.toggle("解答・解説を表示", key="pr_di"):
        st.markdown(
            "**答** (1) $\\displaystyle\\int_0^1\\left[3x^2y-\\dfrac12y^2\\right]_0^4dx=\\int_0^1(12x^2-8)\\,dx=-4$.\n\n"
            "(2) $\\displaystyle\\int_0^1e^x\\,dx\\int_0^2e^y\\,dy=(e-1)(e^2-1)$.\n\n"
            "(3) $\\displaystyle\\int_0^1\\left[xy+\\dfrac12y^2\\right]_x^{2x}dx=\\int_0^1\\dfrac52x^2\\,dx=\\dfrac56$.\n\n"
            "(4) $\\displaystyle\\int_0^{\\frac{\\pi}{2}}\\Bigl[\\sin(x+y)\\Bigr]_0^ydy=\\int_0^{\\frac{\\pi}{2}}(\\sin 2y-\\sin y)\\,dy=1-1=0$.")
        st.caption("(2) のように, D が長方形で f(x, y) = g(x)h(y) の形のときは, 2つの定積分の積になる.")


def tab_calc():
    _dc_rect()
    _dc_gen()
    _dc_fig()
    _dc_practice()


# ------------------------------------------------------------
# 3. 積分順序の変更
# ------------------------------------------------------------
# 名前 → (x の範囲, φ1, φ2, [(y の範囲, ψ1, ψ2), ...], 縦に見た不等式, 横に見た不等式, 図の範囲)
REG = {
    "$x^2\\leqq y\\leqq x$": ((0, 1), lambda x: x * x, lambda x: x, [((0, 1), lambda y: y, np.sqrt)],
                              r"0\leqq x\leqq 1,\ x^2\leqq y\leqq x", r"0\leqq y\leqq 1,\ y\leqq x\leqq\sqrt y", (-0.2, 1.3, -0.2, 1.2)),
    "$0\\leqq x\\leqq 1,\\ 0\\leqq y\\leqq x^3$": ((0, 1), lambda x: 0 * x, lambda x: x ** 3, [((0, 1), np.cbrt, lambda y: 0 * y + 1)],
                                                   r"0\leqq x\leqq 1,\ 0\leqq y\leqq x^3", r"0\leqq y\leqq 1,\ \sqrt[3]y\leqq x\leqq 1", (-0.2, 1.3, -0.2, 1.2)),
    "$x\\geqq 0,\\ y\\geqq x,\\ x+y\\leqq 2$": ((0, 1), lambda x: x, lambda x: 2 - x, [((0, 1), lambda y: 0 * y, lambda y: y), ((1, 2), lambda y: 0 * y, lambda y: 2 - y)],
                                               r"0\leqq x\leqq 1,\ x\leqq y\leqq 2-x", r"\begin{cases}0\leqq y\leqq 1,\ 0\leqq x\leqq y\\1\leqq y\leqq 2,\ 0\leqq x\leqq 2-y\end{cases}", (-0.8, 2.0, -0.2, 2.2)),
}


def _do_idea():
    st.subheader("同じ領域を2通りに表す")
    st.markdown("1つの領域 $D$ を, $x$ を先に決めて**縦**に見るか, $y$ を先に決めて**横**に見るかで, 2通りの累次積分ができる. 一方から他方に直すことを**積分順序を変更する**という.")
    name = st.radio("領域 $D$", list(REG), horizontal=True, key="do_f")
    (a, b), lo, hi, H, tv, th, (x0, x1, y0, y1) = REG[name]
    d = st.radio("見る向き", ["縦に見る(先に $y$ で積分)", "横に見る(先に $x$ で積分)"], horizontal=True, key="do_d")
    V = d.startswith("縦")
    c, e = (a, b) if V else (H[0][0][0], H[-1][0][1])
    t = st.slider("線分の位置 " + ("$x$" if V else "$y$"), float(c), float(e), float(c + 0.4 * (e - c)), 0.02, key=f"do_t_{V}_{name}")
    x = np.linspace(a, b, 200)
    fig = go.Figure()
    fig.add_trace(area(x, lo(x), hi(x), "D"))
    if V:
        fig.add_trace(go.Scatter(x=[t, t], y=[float(lo(np.float64(t))), float(hi(np.float64(t)))], mode="lines+markers", line=dict(color=C2, width=4), marker=dict(size=9), name="y の範囲"))
        fig.add_trace(_line([t, t], [y0, y1], None, GRAY, 1, "dot"))
    else:
        (_, p, q) = next(h for h in H if h[0][0] <= t <= h[0][1] + 1e-9)
        fig.add_trace(go.Scatter(x=[float(p(np.float64(t))), float(q(np.float64(t)))], y=[t, t], mode="lines+markers", line=dict(color=C3, width=4), marker=dict(size=9), name="x の範囲"))
        fig.add_trace(_line([x0, x1], [t, t], None, GRAY, 1, "dot"))
    layout(fig, height=400, xlab="x", ylab="y", xrange=(x0, x1), yrange=(y0, y1), legend=False)
    show(fig, key="do_fig")
    st.latex("D:\\ " + (tv if V else th))
    st.caption("3番目の領域は, 横に見ると, 右の端が途中で変わる. このときは, 領域を2つに分けて積分する.")


def _do_ex():
    with st.container(border=True):
        st.markdown("**例1** 累次積分 $\\displaystyle\\int_0^1\\left\\{\\int_{x^2}^xf(x,\\ y)\\,dy\\right\\}dx$ の積分順序を変更する. 領域は $0\\leqq x\\leqq 1,\\ x^2\\leqq y\\leqq x$. 図をかいて横に見ると $0\\leqq y\\leqq 1,\\ y\\leqq x\\leqq\\sqrt y$ なので")
        st.latex(r"\int_0^1\left\{\int_y^{\sqrt y}f(x,\ y)\,dx\right\}dy")
    with st.container(border=True):
        st.markdown("**例2** $\\displaystyle\\int_0^1\\left\\{\\int_x^1e^{y^2}\\,dy\\right\\}dx$ は, $e^{y^2}$ の不定積分を知っている関数で表せないので, このままでは計算できない. 領域 $0\\leqq x\\leqq 1,\\ x\\leqq y\\leqq 1$ は $0\\leqq y\\leqq 1,\\ 0\\leqq x\\leqq y$ とも表されるので, 順序を変更すると")
        st.latex(r"\int_0^1\left\{\int_0^ye^{y^2}\,dx\right\}dy=\int_0^1ye^{y^2}\,dy=\left[\frac12e^{y^2}\right]_0^1=\frac{e-1}{2}")
    st.warning("積分の記号を入れかえるだけではいけない. 必ず領域の図をかいて, 端を求めなおす.")


def _do_practice():
    st.subheader("練習問題")
    st.markdown(
        "**問1** 次の累次積分の積分順序を変更せよ. (1) $\\displaystyle\\int_0^1\\left\\{\\int_0^{3-3x}f(x,\\ y)\\,dy\\right\\}dx$　(2) $\\displaystyle\\int_0^1\\left\\{\\int_{\\sqrt x}^1f(x,\\ y)\\,dy\\right\\}dx$\n\n"
        "**問2** $\\displaystyle\\int_0^1\\left\\{\\int_{\\sqrt x}^1e^{y^3}\\,dy\\right\\}dx$ の積分順序を変更し, その値を求めよ.")
    if st.toggle("解答・解説を表示", key="pr_do"):
        st.markdown(
            "**答1** (1) 領域は3点 $(0,\\ 0),\\ (1,\\ 0),\\ (0,\\ 3)$ を頂点とする三角形. $\\displaystyle\\int_0^3\\left\\{\\int_0^{1-\\frac y3}f(x,\\ y)\\,dx\\right\\}dy$. "
            "(2) $y=\\sqrt x$ は $x=y^2$. $\\displaystyle\\int_0^1\\left\\{\\int_0^{y^2}f(x,\\ y)\\,dx\\right\\}dy$.\n\n"
            "**答2** 問1 (2) より $\\displaystyle\\int_0^1\\left\\{\\int_0^{y^2}e^{y^3}\\,dx\\right\\}dy=\\int_0^1y^2e^{y^3}\\,dy=\\left[\\dfrac13e^{y^3}\\right]_0^1=\\dfrac{e-1}{3}$.")


def tab_order():
    _do_idea()
    _do_ex()
    _do_practice()


# ------------------------------------------------------------
# 4. 立体の体積
# ------------------------------------------------------------
def _dv_ex():
    st.subheader("2重積分で体積を求める")
    st.markdown("立体の体積を求めるには, まず底面となる $xy$ 平面上の領域 $D$ を図にかき, 不等式で表す. 次に, 立体の上の面を $z=f(x,\\ y)$ の形で表して積分する. 下の面が $z=g(x,\\ y)$ $(g\\leqq f)$ のときは, 差を積分する.")
    st.latex(r"V=\iint_D\{f(x,\ y)-g(x,\ y)\}\,dxdy")
    with st.container(border=True):
        st.markdown("**例1** 曲面 $z=xy$ と3つの平面 $y=x,\\ x=2,\\ z=0$ で囲まれた, $x\\geqq 0,\\ y\\geqq 0$ の部分にある立体の体積. $z=0$ となるのは $x$ 軸と $y$ 軸の上なので, 底面は $D:\\ 0\\leqq x\\leqq 2,\\ 0\\leqq y\\leqq x$.")
        st.latex(r"V=\int_0^2\left\{\int_0^xxy\,dy\right\}dx=\int_0^2\frac12x^3\,dx=2")
    with st.container(border=True):
        st.markdown("**例2** $D:\\ 0\\leqq x\\leqq 1,\\ 0\\leqq y\\leqq 2$ の上で, 平面 $z=y$ と曲面 $z=3-x^2$ にはさまれた立体の体積. $D$ では $y\\leqq 2\\leqq 3-x^2$ なので")
        st.latex(r"V=\int_0^1\left\{\int_0^2(3-x^2-y)\,dy\right\}dx=\int_0^1(4-2x^2)\,dx=\frac{10}{3}")


SOL = {  # 名前 → (f, x の範囲, φ1, φ2, z の範囲, V の TeX, 値, 底面)
    "例1: $z=xy$, 底面は三角形": (lambda x, y: x * y, (0.0, 2.0), lambda x: 0 * x, lambda x: x, (0, 4.2), "2", r"0\leqq x\leqq 2,\ 0\leqq y\leqq x"),
    "三角錐: $z=3-3x-\\dfrac32y$": (lambda x, y: 3 - 3 * x - 1.5 * y, (0.0, 1.0), lambda x: 0 * x, lambda x: 2 - 2 * x, (0, 3.2), "1", r"0\leqq x\leqq 1,\ 0\leqq y\leqq 2-2x"),
    "2つの円柱: $z=\\sqrt{1-x^2}$, 底面は半円": (lambda x, y: np.sqrt(np.maximum(1 - x * x, 0)) + 0 * y, (-1.0, 1.0), lambda x: 0 * x, lambda x: np.sqrt(np.maximum(1 - x * x, 0)), (0, 1.2), r"\dfrac43", r"-1\leqq x\leqq 1,\ 0\leqq y\leqq\sqrt{1-x^2}"),
}


def _dv_fig():
    st.subheader("立体を切ってみる")
    name = st.radio("立体", list(SOL), key="vo_f")
    f, (a, b), lo, hi, zr, V, D = SOL[name]
    x0 = st.slider("切る位置 $x$", a, b, a + 0.55 * (b - a), (b - a) / 40, key=f"vo_x_{name}")
    x, s = np.linspace(a, b, 41), np.linspace(0, 1, 21)
    X, T = np.meshgrid(x, s)
    Y = lo(X) + (hi(X) - lo(X)) * T
    y = lo(np.float64(x0)) + (hi(np.float64(x0)) - lo(np.float64(x0))) * s
    fig = go.Figure()
    fig.add_trace(surface(X, Y, 0 * X, C1, 0.4))
    fig.add_trace(surface(X, Y, f(X, Y), op=0.65))
    fig.add_trace(wall(x, hi(x), f(x, hi(x)), C1, 0.35))
    fig.add_trace(wall(x, lo(x), f(x, lo(x)), C1, 0.2))
    fig.add_trace(wall(np.full_like(y, x0), y, f(x0, y), C4, 0.95))
    m = max(b - a, float(np.max(hi(x))))
    c = (a + b) / 2
    scene3(fig, (c - 0.55 * m, c + 0.55 * m), (-0.05 * m, 1.05 * m), zr, 430)
    show(fig, key="vo_fig")
    S = lambda u: simpson(lambda yy: f(np.asarray(u, float)[..., None], yy), lo(np.asarray(u, float)), hi(np.asarray(u, float)))      # noqa: E731
    v = float(simpson(S, a, x0))
    st.markdown(f"$D:\\ {D}$. 橙の切り口の面積は $S({x0 + 0.0:.3f})={float(S(x0)):.3f}$, そこまでの体積は ${v:.3f}$, 全体の体積は $V={V}$.")


def _dv_practice():
    st.subheader("練習問題")
    st.markdown(
        "**問1** 平面 $\\dfrac x2+\\dfrac y3+\\dfrac z6=1$ と3つの座標平面で囲まれた立体の体積を, 2重積分を用いて求めよ.\n\n"
        "**問2** 曲面 $z=4-y^2$ $(0\\leqq y\\leqq 2)$ と平面 $x=0,\\ x=y,\\ z=0$ で囲まれた立体の体積を求めよ.\n\n"
        "**問3** 円柱面 $x^2+y^2=4$ の内側で, 平面 $z=0$ と平面 $z=x$ にはさまれた, $x\\geqq 0$ の部分の体積を求めよ.")
    if st.toggle("解答・解説を表示", key="pr_vo"):
        st.markdown(
            "**答1** $z=6-3x-2y$, $D:\\ 0\\leqq x\\leqq 2,\\ 0\\leqq y\\leqq 3-\\dfrac32x$. $V=\\displaystyle\\int_0^2\\Bigl[(6-3x)y-y^2\\Bigr]_0^{3-\\frac32x}dx=\\int_0^2\\left(3-\\dfrac32x\\right)^2dx=6$.\n\n"
            "**答2** $D:\\ 0\\leqq y\\leqq 2,\\ 0\\leqq x\\leqq y$. $V=\\displaystyle\\int_0^2\\left\\{\\int_0^y(4-y^2)\\,dx\\right\\}dy=\\int_0^2(4y-y^3)\\,dy=4$.\n\n"
            "**答3** $D:\\ -2\\leqq y\\leqq 2,\\ 0\\leqq x\\leqq\\sqrt{4-y^2}$. $V=\\displaystyle\\int_{-2}^2\\left[\\dfrac12x^2\\right]_0^{\\sqrt{4-y^2}}dy=\\int_{-2}^2\\dfrac{4-y^2}{2}\\,dy=\\dfrac{16}{3}$.")


def tab_volume():
    _dv_ex()
    _dv_fig()
    _dv_practice()
