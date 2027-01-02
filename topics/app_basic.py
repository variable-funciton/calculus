"""数学IIA 4章 1節 1. 図形の面積, 2. 曲線の長さ, 3. 立体の体積(不定積分の積分定数は省略する)"""
import numpy as np
import plotly.graph_objects as go
import streamlit as st

from common import C1, C2, C3, C4, GRAY, layout, show, trapz
from topics.int_basic import _line
from topics.int_tech import _poly
from topics.practice import answer

PI = float(np.pi)


# ------------------------------------------------------------
# 1. 図形の面積
# ------------------------------------------------------------
# 名前 → (f, g, a, b)
ARE = {
    "$y=x$ と $y=x^2-2x$": (lambda x: x, lambda x: x * x - 2 * x, 0.0, 3.0),
    "$y=\\sin x$ と $y=\\sin 2x$ $\\left(0\\leqq x\\leqq\\dfrac{\\pi}{2}\\right)$": (np.sin, lambda x: np.sin(2 * x), 0.0, PI / 2),
    "$y=x^3-x$ と $y=3x$": (lambda x: x ** 3 - x, lambda x: 3 * x, -2.0, 2.0),
}


def _ar_formula():
    st.subheader("2曲線の間の面積")
    st.markdown("$f(x)$, $g(x)$ が区間 $a\\leqq x\\leqq b$ で連続で, この区間で $f(x)\\geqq g(x)$ とする. 2曲線 $y=f(x)$, $y=g(x)$ と2直線 $x=a$, $x=b$ で囲まれた図形の面積 $S$ は")
    st.latex(r"S=\int_a^b\{f(x)-g(x)\}\,dx")
    st.markdown("**理由** 図形を, 幅 $\\Delta x$ の縦に細い帯に分ける. 1本の帯の高さは (上の曲線)−(下の曲線) $=f(x)-g(x)$ なので, 面積はおよそ $\\{f(x)-g(x)\\}\\Delta x$. これを加えて極限をとると, 上の定積分になる.")
    st.caption("曲線が x 軸より下にあっても, そのままこの公式が使える. 2つの曲線を同じだけ上へ平行移動しても, 差 f(x) − g(x) は変わらないからである.")
    st.markdown("$f(x)$ と $g(x)$ の大小が途中で変わるときは, 絶対値を使って次のように書ける. 計算では, **大小の変わるところで区間を分ける**.")
    st.latex(r"S=\int_a^b|f(x)-g(x)|\,dx")


def _ar_figure():
    st.subheader("帯を動かして面積をためる")
    name = st.radio("2つの曲線", list(ARE), horizontal=True, key="ar_f")
    f, g, a, b = ARE[name]
    x = st.slider("$x$", a, b, float(round(a + (b - a) * 0.6, 2)), 0.01, key=f"ar_x_{name}")
    w = (b - a) * 0.12
    u, s = np.linspace(a - w, b + w, 500), np.linspace(a, x, 400)
    fu, gu = f(s), g(s)
    fig = go.Figure()
    for sg, nm, col in ((1, "青が上の部分", C3), (-1, "赤が上の部分", C4)):
        m = sg * (fu - gu) > 1e-9
        if np.any(m):
            top = np.where(m, fu, gu)
            fig.add_trace(_poly([*s, *s[::-1]], [*top, *gu[::-1]], nm, col))
    fig.add_trace(_line(u, f(u), "y = f(x)", C1))
    fig.add_trace(_line(u, g(u), "y = g(x)", C2))
    fig.add_trace(_line([x, x], [float(g(x)), float(f(x))], "帯の高さ", GRAY, 5))
    layout(fig, height=400, xlab="x", ylab="y")
    show(fig, key="ar_fig")
    h = float(f(x) - g(x))
    st.markdown(f"$x={x:.2f}$ での帯の高さは $|f(x)-g(x)|={abs(h):.3f}$. ここまでの面積は ${float(trapz(np.abs(fu - gu), s)):.3f}$, 絶対値をつけない定積分は ${float(trapz(fu - gu, s)) + 0.0:.3f}$.")
    st.caption("2番目と3番目の例では, 途中で上下が入れかわる. 絶対値をつけずに積分すると, 打ち消し合って面積にならない.")


def _ar_examples():
    st.subheader("計算のしかた")
    with st.container(border=True):
        st.markdown("**例1** 放物線 $y=x^2-2x$ と直線 $y=x$ で囲まれた図形. 共有点の $x$ 座標は $x^2-2x=x$ から $x=0,\\ 3$. この間で $x\\geqq x^2-2x$ なので")
        st.latex(r"S=\int_0^3\{x-(x^2-2x)\}\,dx=\left[\frac32x^2-\frac13x^3\right]_0^3=\frac92")
    with st.container(border=True):
        st.markdown("**例2** 2曲線 $y=\\sin x$, $y=\\sin 2x$ $\\left(0\\leqq x\\leqq\\dfrac{\\pi}{2}\\right)$ と直線 $x=\\dfrac{\\pi}{2}$ で囲まれた図形. $\\sin 2x-\\sin x=\\sin x(2\\cos x-1)$ なので, 大小は $x=\\dfrac{\\pi}{3}$ で入れかわる.")
        st.latex(r"""\begin{aligned}
S&=\int_0^{\frac{\pi}{3}}(\sin 2x-\sin x)\,dx\\
&\qquad+\int_{\frac{\pi}{3}}^{\frac{\pi}{2}}(\sin x-\sin 2x)\,dx\\
&=\left[-\frac12\cos 2x+\cos x\right]_0^{\frac{\pi}{3}}\\
&\qquad+\left[-\cos x+\frac12\cos 2x\right]_{\frac{\pi}{3}}^{\frac{\pi}{2}}\\
&=\frac14+\frac14=\frac12
\end{aligned}""")
    st.info("**手順**: (1) 共有点の $x$ 座標を求める. (2) どちらの曲線が上にあるかを, グラフや差の符号で調べる. (3) (上)−(下) を積分する. 面積は必ず正の値になる.")


def _ar_practice():
    st.subheader("練習問題")
    st.markdown(
        "次の図形の面積を求めよ.\n\n"
        "**問1** 曲線 $y=x^2$ と直線 $y=2x+3$ で囲まれた図形\n\n"
        "**問2** 曲線 $y=x^3-x$ と直線 $y=3x$ で囲まれた2つの図形の面積の和\n\n"
        "**問3** 2曲線 $y=e^x$, $y=e^{-x}$ と直線 $x=1$ で囲まれた図形\n\n"
        "**問4** 曲線 $y=x^2$, この曲線上の点 $(1,\\ 1)$ における接線, および $y$ 軸で囲まれた図形")
    if answer("pr_ar"):
        st.markdown(
            "**答1** 共有点は $x=-1,\\ 3$. $\\displaystyle\\int_{-1}^3(2x+3-x^2)\\,dx=\\left[x^2+3x-\\dfrac13x^3\\right]_{-1}^3=9+\\dfrac53=\\dfrac{32}{3}$.\n\n"
            "**答2** 共有点は $x=0,\\ \\pm 2$. 差 $x^3-4x$ は奇関数なので, 2つの面積は等しい. $\\displaystyle2\\int_0^2(4x-x^3)\\,dx=2\\left[2x^2-\\dfrac14x^4\\right]_0^2=8$.\n\n"
            "**答3** 共有点は $x=0$. $0\\leqq x\\leqq 1$ で $e^x\\geqq e^{-x}$. $\\displaystyle\\int_0^1(e^x-e^{-x})\\,dx=\\Bigl[e^x+e^{-x}\\Bigr]_0^1=e+\\dfrac1e-2$.\n\n"
            "**答4** 接線は $y=2x-1$. $x^2-(2x-1)=(x-1)^2\\geqq 0$ なので $\\displaystyle\\int_0^1(x-1)^2\\,dx=\\left[\\dfrac13(x-1)^3\\right]_0^1=\\dfrac13$.")


def tab_area():
    _ar_formula()
    _ar_figure()
    _ar_examples()
    _ar_practice()


# ------------------------------------------------------------
# 2. 曲線の長さ
# ------------------------------------------------------------
# 名前 → (f, f', a, b)
LEN = {
    "$y=\\dfrac{e^x+e^{-x}}{2}$": (np.cosh, np.sinh, -1.5, 1.5),
    "$y=\\sin x$": (np.sin, np.cos, 0.0, 2 * PI),
    "$y=\\dfrac14x^3-x$": (lambda x: x ** 3 / 4 - x, lambda x: 0.75 * x * x - 1, -2.5, 2.5),
}


def _ln_formula():
    st.subheader("折れ線で近づける")
    st.markdown("曲線の上に分点をとって順に線分で結ぶと, 折れ線ができる. すべての線分の長さが $0$ に近づくように分点を増やしたとき, 折れ線の長さが一定の値 $l$ に近づくならば, $l$ を**曲線の長さ**という.")
    name = st.radio("曲線", list(LEN), horizontal=True, key="ln_f")
    f, d, a, b = LEN[name]
    n = st.select_slider("線分の数 $n$", [1, 2, 3, 4, 6, 8, 12, 20, 50, 100], value=4, key="ln_n")
    u, p = np.linspace(a, b, 500), np.linspace(a, b, n + 1)
    fig = go.Figure()
    fig.add_trace(_line(u, f(u), "曲線"))
    fig.add_trace(go.Scatter(x=p, y=f(p), mode="lines+markers" if n <= 20 else "lines", line=dict(color=C4, width=2.5), marker=dict(size=7, color=C4), name="折れ線", showlegend=True))
    layout(fig, height=400, xlab="x", ylab="y", equal=True)
    show(fig, key="ln_fig")
    s = np.linspace(a, b, 20001)
    L, Ln = float(trapz(np.sqrt(1 + d(s) ** 2), s)), float(np.sum(np.hypot(np.diff(p), np.diff(f(p)))))
    st.markdown(f"折れ線の長さ ${Ln:.4f}$, 曲線の長さ $l={L:.4f}$, 差 ${L - Ln + 0.0:.4f}$.")
    st.subheader("曲線の長さの公式")
    st.markdown("1本の線分の横の長さを $\\Delta x$, 縦の長さを $\\Delta y$ とすると, 線分の長さは")
    st.latex(r"\sqrt{(\Delta x)^2+(\Delta y)^2}=\sqrt{1+\left(\frac{\Delta y}{\Delta x}\right)^2}\,\Delta x\qquad(\Delta x>0)")
    st.markdown("平均値の定理から, $\\dfrac{\\Delta y}{\\Delta x}$ は小区間の中のある点での微分係数 $f'(x_k)$ に等しい. よって, 加えて極限をとると定積分になる. $f'(x)$ が区間 $a\\leqq x\\leqq b$ で**連続**のとき, 曲線 $y=f(x)$ $(a\\leqq x\\leqq b)$ の長さ $l$ は")
    st.latex(r"l=\int_a^b\sqrt{1+\{f'(x)\}^2}\,dx=\int_a^b\sqrt{1+(y')^2}\,dx")


def _ln_examples():
    st.subheader("計算のしかた")
    with st.container(border=True):
        st.markdown("**例1** 曲線 $y=\\dfrac23\\sqrt{x^3}$ $(0\\leqq x\\leqq 3)$. $y'=\\sqrt x$ なので")
        st.latex(r"l=\int_0^3\sqrt{1+x}\,dx=\left[\frac23\sqrt{(1+x)^3}\right]_0^3=\frac23(8-1)=\frac{14}{3}")
    with st.container(border=True):
        st.markdown("**例2** 曲線 $y=\\dfrac14x^2-\\dfrac12\\log x$ $(1\\leqq x\\leqq 2)$. $y'=\\dfrac x2-\\dfrac{1}{2x}$ なので")
        st.latex(r"1+(y')^2=1+\frac{x^2}{4}-\frac12+\frac{1}{4x^2}=\left(\frac x2+\frac{1}{2x}\right)^2")
        st.latex(r"l=\int_1^2\left(\frac x2+\frac{1}{2x}\right)dx=\left[\frac14x^2+\frac12\log x\right]_1^2=\frac34+\frac12\log 2")
    st.info("$1+(y')^2$ を計算したら, **2乗の形になおせないか**を見る. なおせれば根号がはずれる.")
    st.markdown("**カテナリー** ロープの両端を固定してつるしたときにできる曲線を**カテナリー**(懸垂線)という. $y=\\dfrac{e^x+e^{-x}}{2}$ はその1つで, $y'=\\dfrac{e^x-e^{-x}}{2}$ から")
    st.latex(r"1+(y')^2=\left(\frac{e^x+e^{-x}}{2}\right)^2")
    st.markdown("となり, 長さが簡単に求められる. 一方, $y=\\sin x$ のように, 見た目は簡単でも, 長さの定積分が, これまで学んだ関数では計算できない曲線も多い.")


def _ln_practice():
    st.subheader("練習問題")
    st.markdown(
        "次の曲線の長さを求めよ.\n\n"
        "**問1** $y=\\dfrac{e^x+e^{-x}}{2}$ $(0\\leqq x\\leqq\\log 2)$\n\n"
        "**問2** $y=\\dfrac13x^3+\\dfrac{1}{4x}$ $(1\\leqq x\\leqq 2)$\n\n"
        "**問3** $y=\\sqrt{4-x^2}$ $(0\\leqq x\\leqq 1)$\n\n"
        "**問4** $y=x^2$ $(0\\leqq x\\leqq 1)$")
    if answer("pr_ln"):
        st.markdown(
            "**答1** $\\displaystyle\\int_0^{\\log 2}\\dfrac{e^x+e^{-x}}{2}\\,dx=\\left[\\dfrac{e^x-e^{-x}}{2}\\right]_0^{\\log 2}=\\dfrac12\\left(2-\\dfrac12\\right)=\\dfrac34$.\n\n"
            "**答2** $y'=x^2-\\dfrac{1}{4x^2}$, $1+(y')^2=\\left(x^2+\\dfrac{1}{4x^2}\\right)^2$. $\\displaystyle\\int_1^2\\left(x^2+\\dfrac{1}{4x^2}\\right)dx=\\left[\\dfrac13x^3-\\dfrac{1}{4x}\\right]_1^2=\\dfrac73+\\dfrac18=\\dfrac{59}{24}$.\n\n"
            "**答3** $y'=-\\dfrac{x}{\\sqrt{4-x^2}}$, $1+(y')^2=\\dfrac{4}{4-x^2}$. $\\displaystyle\\int_0^1\\dfrac{2}{\\sqrt{4-x^2}}\\,dx=2\\left[\\sin^{-1}\\dfrac x2\\right]_0^1=\\dfrac{\\pi}{3}$. これは, 半径 $2$, 中心角 $\\dfrac{\\pi}{6}$ の弧の長さである.\n\n"
            "**答4** $\\displaystyle\\int_0^1\\sqrt{1+4x^2}\\,dx=2\\int_0^1\\sqrt{x^2+\\dfrac14}\\,dx=\\left[x\\sqrt{x^2+\\dfrac14}+\\dfrac14\\log\\left|x+\\sqrt{x^2+\\dfrac14}\\right|\\right]_0^1=\\dfrac{\\sqrt5}{2}+\\dfrac14\\log(2+\\sqrt5)$.")


def tab_length():
    _ln_formula()
    _ln_examples()
    _ln_practice()


# ------------------------------------------------------------
# 3. 立体の体積
# ------------------------------------------------------------
def _surf(X, Y, Z, color, op=1.0, name=None):
    return go.Surface(x=X, y=Y, z=Z, showscale=False, opacity=op, colorscale=[[0, color], [1, color]], name=name, hoverinfo="skip")


def _scene(fig, xr, r, height=420):
    """縦横奥行きの目盛りの幅をそろえた3次元の図"""
    L = xr[1] - xr[0]
    m = max(L, 2 * r)
    ax = dict(showbackground=False, zeroline=False, gridcolor="#dddddd")
    fig.update_layout(height=height, margin=dict(l=0, r=0, t=10, b=0), showlegend=False,
                      scene=dict(xaxis=dict(title="x", range=list(xr), **ax), yaxis=dict(title="", range=[-r, r], **ax), zaxis=dict(title="", range=[-r, r], **ax),
                                 aspectmode="manual", aspectratio=dict(x=1.15 * L / m, y=1.15 * 2 * r / m, z=1.15 * 2 * r / m), camera=dict(eye=dict(x=1.1, y=-1.9, z=0.8))))


# 底面の円 x²+y²=1 の弦(長さ 2h, h=√(1−x²))を1辺とする切り口。名前 → (切り口の周の点 (y/h, z/h), 切り口の面積/h², 説明)
CUT = {
    "正三角形": ([(-1, 0), (1, 0), (0, 3 ** 0.5), (-1, 0)], 3 ** 0.5, r"\sqrt3(1-x^2)", r"\dfrac{4\sqrt3}{3}"),
    "正方形": ([(-1, 0), (1, 0), (1, 2), (-1, 2), (-1, 0)], 4.0, "4(1-x^2)", r"\dfrac{16}{3}"),
    "半円(弦が直径)": ([(-1, 0), (1, 0), *[(float(np.cos(t)), float(np.sin(t))) for t in np.linspace(0, PI, 25)]], PI / 2, r"\dfrac{\pi}{2}(1-x^2)", r"\dfrac{2\pi}{3}"),
}


def _vl_cut():
    st.subheader("切り口の面積から体積を求める")
    st.markdown("$x$ 軸に垂直な平面で立体を切ったときの切り口の面積を $S(x)$ とする. 立体を厚さ $\\Delta x$ のうすい板に分けると, 1枚の体積はおよそ $S(x)\\Delta x$. これを加えて極限をとると, 2平面 $x=a$, $x=b$ $(a<b)$ の間の体積 $V$ が得られる($S(x)$ は連続とする).")
    st.latex(r"V=\int_a^bS(x)\,dx")
    with st.container(border=True):
        st.markdown("**例1** 底面が, 原点を中心とする半径 $1$ の円で, $x$ 軸に垂直な平面で切った切り口がつねに正三角形である立体. 点 $x$ での切り口の1辺は, 円の弦の長さ $2\\sqrt{1-x^2}$ なので")
        st.latex(r"""\begin{aligned}
S(x)&=\frac12\cdot\left(2\sqrt{1-x^2}\right)^2\cdot\frac{\sqrt3}{2}\\
&=\sqrt3(1-x^2)\\
V&=\int_{-1}^1\sqrt3(1-x^2)\,dx\\
&=2\sqrt3\left[x-\frac13x^3\right]_0^1=\frac{4\sqrt3}{3}
\end{aligned}""")
    name = st.radio("切り口の形", list(CUT), horizontal=True, key="vl_c")
    P, k, tex, vt = CUT[name]
    x = st.slider("切る位置 $x$", -1.0, 1.0, 0.2, 0.05, key="vl_cx")
    u = np.linspace(-1, 1, 41)
    h = np.sqrt(np.maximum(1 - u * u, 0))
    Y, Z = np.array([p[0] for p in P]), np.array([p[1] for p in P])
    m = u <= x + 1e-9
    fig = go.Figure()
    for part, op in ((m, 0.95), (u >= x - 1e-9, 0.18)):
        if part.sum() > 1:
            X_ = np.outer(u[part], np.ones_like(Y))
            fig.add_trace(_surf(X_, np.outer(h[part], Y), np.outer(h[part], Z), C1, op))
    hx = float(np.sqrt(max(1 - x * x, 0)))
    cy, cz = 0.0, float(Z.max()) / 3
    s = np.array([0.0, 1.0])
    fig.add_trace(_surf(np.full((2, len(Y)), x), hx * (np.outer(s, Y - cy) + cy), hx * (np.outer(s, Z - cz) + cz), C4))
    _scene(fig, (-1.1, 1.1), 1.1)
    fig.update_layout(scene_zaxis_range=[-0.1, 2.1])
    show(fig, key="vl_fig1")
    st.markdown(f"橙の切り口の面積は $S({x:.2f})={tex}={k * (1 - x * x) + 0.0:.3f}$, 青い部分の体積は ${k * (x - x ** 3 / 3 + 2 / 3) + 0.0:.3f}$, 全体の体積は $V={vt}={k * 4 / 3:.3f}$.")


# 回転体。名前 → (f, a, b, {f}² の不定積分, V の TeX)
ROT = {
    "$y=\\sqrt x$ $(0\\leqq x\\leqq 4)$": (np.sqrt, 0.0, 4.0, lambda x: x * x / 2, r"8\pi"),
    "$y=\\sqrt{4-x^2}$ $(-2\\leqq x\\leqq 2)$": (lambda x: np.sqrt(np.maximum(4 - x * x, 0)), -2.0, 2.0, lambda x: 4 * x - x ** 3 / 3, r"\dfrac{32\pi}{3}"),
    "$y=2+\\sin x$ $(0\\leqq x\\leqq 2\\pi)$": (lambda x: 2 + np.sin(x), 0.0, 2 * PI, lambda x: 4.5 * x - 4 * np.cos(x) - np.sin(2 * x) / 4, r"9\pi^2"),
}


def _vl_rotate():
    st.subheader("回転体の体積")
    st.markdown("$f(x)$ が区間 $a\\leqq x\\leqq b$ で連続で $f(x)\\geqq 0$ とする. 曲線 $y=f(x)$ と $x$ 軸, 2直線 $x=a$, $x=b$ で囲まれた図形を $x$ 軸のまわりに1回転すると, 切り口は半径 $f(x)$ の円になる. $S(x)=\\pi\\{f(x)\\}^2$ なので")
    st.latex(r"V=\pi\int_a^b\{f(x)\}^2\,dx=\pi\int_a^by^2\,dx")
    name = st.radio("回転する曲線", list(ROT), horizontal=True, key="vl_r")
    f, a, b, F2, vt = ROT[name]
    x = st.slider("切る位置 $x$", a, b, float(round(a + (b - a) * 0.6, 2)), 0.01, key=f"vl_x_{name}")
    t = np.linspace(0, 2 * PI, 49)
    fig = go.Figure()
    for lo, hi, op in ((a, x, 0.95), (x, b, 0.18)):
        if hi - lo > 1e-6:
            u = np.linspace(lo, hi, 40)
            r = f(u)
            fig.add_trace(_surf(np.outer(u, np.ones_like(t)), np.outer(r, np.cos(t)), np.outer(r, np.sin(t)), C1, op))
    rx = float(f(np.float64(x)))
    s = np.array([0.0, rx])
    fig.add_trace(_surf(np.full((2, 49), x), np.outer(s, np.cos(t)), np.outer(s, np.sin(t)), C4))
    R = float(np.max(f(np.linspace(a, b, 200)))) * 1.05
    _scene(fig, (a - 0.1, b + 0.1), R)
    show(fig, key="vl_fig2")
    st.markdown(f"橙の切り口の半径は $f({x:.2f})={rx:.3f}$, 面積は $\\pi\\{{f(x)\\}}^2={PI * rx * rx:.3f}$. 青い部分の体積は ${PI * float(F2(x) - F2(a)):.3f}$, 全体の体積は $V={vt}={PI * float(F2(b) - F2(a)):.3f}$.")
    with st.container(border=True):
        st.markdown("**例2** 曲線 $y=\\sqrt x$ と $x$ 軸, 直線 $x=4$ で囲まれた図形を $x$ 軸のまわりに回転すると")
        st.latex(r"V=\pi\int_0^4(\sqrt x)^2\,dx=\pi\left[\frac12x^2\right]_0^4=8\pi")
    with st.container(border=True):
        st.markdown("**例3** 曲線 $y=\\sqrt x$ と直線 $y=x$ で囲まれた図形を $x$ 軸のまわりに回転する. $0\\leqq x\\leqq 1$ で $\\sqrt x\\geqq x\\geqq 0$ なので, **外側の回転体から内側の回転体を引く**.")
        st.latex(r"V=\pi\int_0^1(\sqrt x)^2\,dx-\pi\int_0^1x^2\,dx=\pi\left(\frac12-\frac13\right)=\frac{\pi}{6}")
    st.warning("例3で $\\displaystyle\\pi\\int_0^1(\\sqrt x-x)^2\\,dx$ としてはいけない. 切り口は, 大きい円から小さい円をのぞいた形で, 面積は $\\pi(\\sqrt x)^2-\\pi x^2$ である.")


def _vl_practice():
    st.subheader("練習問題")
    st.markdown(
        "**問1** $x$ 軸上の点 $x$ $(0\\leqq x\\leqq 2)$ を通り $x$ 軸に垂直な平面で切った切り口が, 直径 $x$ の半円である立体の体積を求めよ.\n\n"
        "**問2** 次の図形を $x$ 軸のまわりに回転してできる回転体の体積を求めよ.\n\n"
        "(1) 曲線 $y=x^2+1$ と $x$ 軸, $y$ 軸, 直線 $x=1$ で囲まれた図形\n\n"
        "(2) 曲線 $y=\\cos x$ $\\left(0\\leqq x\\leqq\\dfrac{\\pi}{2}\\right)$ と $x$ 軸, $y$ 軸で囲まれた図形\n\n"
        "(3) 曲線 $y=\\log x$ と $x$ 軸, 直線 $x=e$ で囲まれた図形\n\n"
        "**問3** 楕円 $\\dfrac{x^2}{9}+\\dfrac{y^2}{4}=1$ で囲まれた図形を, $x$ 軸のまわりに回転してできる回転体の体積を求めよ.")
    if answer("pr_vl"):
        st.markdown(
            "**答1** $S(x)=\\dfrac12\\pi\\left(\\dfrac x2\\right)^2=\\dfrac{\\pi}{8}x^2$. $\\displaystyle V=\\dfrac{\\pi}{8}\\int_0^2x^2\\,dx=\\dfrac{\\pi}{3}$.\n\n"
            "**答2** (1) $\\displaystyle\\pi\\int_0^1(x^4+2x^2+1)\\,dx=\\pi\\left(\\dfrac15+\\dfrac23+1\\right)=\\dfrac{28\\pi}{15}$. (2) $\\displaystyle\\pi\\int_0^{\\frac{\\pi}{2}}\\cos^2x\\,dx=\\pi\\cdot\\dfrac12\\cdot\\dfrac{\\pi}{2}=\\dfrac{\\pi^2}{4}$. "
            "(3) 部分積分法を2回使って $\\displaystyle\\pi\\int_1^e(\\log x)^2\\,dx=\\pi\\Bigl[x(\\log x)^2-2x\\log x+2x\\Bigr]_1^e=\\pi(e-2)$.\n\n"
            "**答3** $y^2=4\\left(1-\\dfrac{x^2}{9}\\right)$ なので $\\displaystyle V=\\pi\\int_{-3}^3\\left(4-\\dfrac49x^2\\right)dx=2\\pi\\left[4x-\\dfrac{4}{27}x^3\\right]_0^3=16\\pi$.")


def tab_volume():
    _vl_cut()
    _vl_rotate()
    _vl_practice()
