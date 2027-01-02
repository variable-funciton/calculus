"""数学IIA 3章 1節 1. 不定積分, 2. 定積分の定義, 3. 微分積分学の基本定理, 4. 定積分の計算, 5. いろいろな不定積分の公式"""
import numpy as np
import plotly.graph_objects as go
import streamlit as st

from common import C1, C2, C3, C4, GRAY, layout, show
from topics.practice import answer

PI = float(np.pi)
E = float(np.e)


def _line(x, y, name=None, color=C1, width=3, dash="solid"):
    return go.Scatter(x=x, y=y, mode="lines", line=dict(color=color, width=width, dash=dash), name=name, showlegend=name is not None)


def _dot(x, y, name=None, color=C2):
    return go.Scatter(x=[x], y=[y], mode="markers", marker=dict(color=color, size=12), name=name, showlegend=name is not None)


def _fill(x, y, name, color, op=0.3):
    """曲線と x 軸の間をぬる"""
    r, g, b = (int(color[i:i + 2], 16) for i in (1, 3, 5))
    return go.Scatter(x=x, y=y, mode="lines", line=dict(color=color, width=0.5), fill="tozeroy", fillcolor=f"rgba({r},{g},{b},{op})", name=name, showlegend=name is not None)


def _signed(fig, f, a, b, pos="正の部分", neg="負の部分"):
    """a から b までを, f(x) の符号で色を分けてぬる"""
    x = np.linspace(a, b, 601)
    y = f(x)
    for s, nm, col in ((1, pos, C3), (-1, neg, C2)):
        if np.any(s * y > 1e-9):
            fig.add_trace(_fill(x, np.where(s * y > 0, y, 0.0), nm, col))


# ------------------------------------------------------------
# 1. 不定積分
# ------------------------------------------------------------
# 名前 → (f, F, 左端, 右端, F の式)
FAM = {
    "$2x$": (lambda x: 2 * x, lambda x: x ** 2, -2.5, 2.5, "x^2"),
    "$x^2-1$": (lambda x: x ** 2 - 1, lambda x: x ** 3 / 3 - x, -2.5, 2.5, r"\dfrac13x^3-x"),
    "$\\cos x$": (np.cos, np.sin, -5.0, 5.0, r"\sin x"),
    "$e^x$": (np.exp, np.exp, -3.0, 1.5, "e^x"),
}


def _in_def():
    st.subheader("不定積分")
    st.markdown("関数 $f(x)$ に対して, 微分すると $f(x)$ になる関数, すなわち $F'(x)=f(x)$ を満たす関数 $F(x)$ を, $f(x)$ の**不定積分**または**原始関数**という.")
    st.markdown("$(x^2)'=2x$ なので $x^2$ は $2x$ の不定積分である. $x^2+1$ も $x^2-3$ も, 微分すれば $2x$ になる. 一般に, 次が成り立つ.")
    st.info("$F(x)$ を $f(x)$ の不定積分の1つとすると, $f(x)$ の不定積分はすべて $F(x)+C$ ($C$ は定数)と表される.")
    st.latex(r"\int f(x)\,dx=F(x)+C")
    with st.expander("理由"):
        st.markdown("$F(x)$, $G(x)$ がどちらも $f(x)$ の不定積分ならば $\\{G(x)-F(x)\\}'=f(x)-f(x)=0$. 区間で導関数がつねに $0$ である関数は定数なので(2章2節「6. 平均値の定理」), $G(x)=F(x)+C$ と書ける.")
    st.markdown("不定積分を求めることを**積分する**という. $f(x)$ を**被積分関数**, $C$ を**積分定数**という.")


def _in_figure():
    st.subheader("積分定数のはたらき")
    name = st.radio("関数 $f(x)$", list(FAM), horizontal=True, key="ii_f")
    f, F, lo, hi, tex = FAM[name]
    c1, c2 = st.columns(2)
    with c1:
        C = st.slider("積分定数 $C$", -3.0, 3.0, 1.0, 0.5, key="ii_C")
    with c2:
        t = st.slider("$x$", lo, hi, float(round((lo + 2 * hi) / 3, 1)), 0.05, key=f"ii_t_{name}")
    x = np.linspace(lo, hi, 400)
    w = (hi - lo) * 0.12
    m, y = float(f(t)), float(F(t))
    fig = go.Figure()
    for i, k in enumerate((-3, -2, -1, 0, 1, 2, 3)):
        fig.add_trace(_line(x, F(x) + k, "F(x) + C の仲間" if i == 0 else None, GRAY, 1, "dot"))
    fig.add_trace(_line(x, F(x) + C, f"C = {C:g}", C1, 4))
    fig.add_trace(_line([t - w, t + w], [y + C - m * w, y + C + m * w], "接線", C4))
    fig.add_trace(_dot(t, y + C))
    layout(fig, height=400, xlab="x", ylab="y")
    show(fig, key="ii_fig")
    st.markdown(f"$\\displaystyle\\int f(x)\\,dx={tex}+C$. $x={t:.2f}$ での接線の傾きは $f({t:.2f})={m + 0.0:.3f}$.")
    st.caption("C を変えると, グラフは上下に平行移動する. 同じ x での接線の傾きは変わらない. だから, 導関数だけからは C は決まらない.")


def _in_formula():
    st.subheader("不定積分の公式")
    st.markdown("微分法の公式を逆に読むと, 次の公式が得られる($k$, $\\alpha$ は定数).")
    st.latex(r"""\begin{aligned}
&\int k\,dx=kx+C\\
&\int x^\alpha\,dx=\frac{1}{\alpha+1}x^{\alpha+1}+C\quad(\alpha\neq -1)\\
&\int\frac1x\,dx=\log|x|+C\\
&\int e^x\,dx=e^x+C\\
&\int\sin x\,dx=-\cos x+C\\
&\int\cos x\,dx=\sin x+C
\end{aligned}""")
    st.markdown("また, $f(x)$, $g(x)$ の不定積分があるとき")
    st.latex(r"""\begin{aligned}
&\int k\,f(x)\,dx=k\int f(x)\,dx\\
&\int\{f(x)\pm g(x)\}\,dx\\
&\qquad=\int f(x)\,dx\pm\int g(x)\,dx
\end{aligned}""")
    with st.container(border=True):
        st.markdown("**例1** 根号や分数は, **指数の形に直してから**公式を使う.")
        st.latex(r"""\begin{aligned}
&\int\frac{dx}{x^5}=\int x^{-5}\,dx\\
&\qquad=\frac{1}{-4}x^{-4}+C=-\frac{1}{4x^4}+C\\
&\int x\sqrt x\,dx=\int x^{\frac32}\,dx\\
&\qquad=\frac25x^{\frac52}+C=\frac25x^2\sqrt x+C
\end{aligned}""")
    with st.container(border=True):
        st.markdown("**例2** 積や商は, **展開や割り算で和の形に直してから**積分する.")
        st.latex(r"""\begin{aligned}
\int\frac{(x+1)^2}{x}\,dx&=\int\left(x+2+\frac1x\right)dx\\
&=\frac12x^2+2x+\log|x|+C
\end{aligned}""")
    st.warning("積の不定積分は, 不定積分の積**ではない**. $\\displaystyle\\int x\\cdot x\\,dx=\\dfrac13x^3+C$ であって, $\\dfrac12x^2\\cdot\\dfrac12x^2$ ではない. 求めた答えは, **微分して**もとにもどるか確かめよう.")


def _in_linear():
    st.subheader("$f(ax+b)$ の不定積分")
    st.markdown("$\\displaystyle\\int f(x)\\,dx=F(x)+C$ のとき, 定数 $a$, $b$ $(a\\neq 0)$ について")
    st.latex(r"\int f(ax+b)\,dx=\frac1aF(ax+b)+C")
    st.markdown("**理由** $\\{F(ax+b)\\}'=a\\,f(ax+b)$ なので, 両辺を $a$ で割れば $\\left\\{\\dfrac1aF(ax+b)\\right\\}'=f(ax+b)$.")
    st.markdown("**例**")
    st.latex(r"""\begin{aligned}
&\int(3x-1)^4\,dx=\frac13\cdot\frac15(3x-1)^5+C\\
&\qquad=\frac{1}{15}(3x-1)^5+C\\
&\int e^{-2x}\,dx=-\frac12e^{-2x}+C\\
&\int\frac{dx}{5x+2}=\frac15\log|5x+2|+C
\end{aligned}""")
    st.caption("微分では a をかけ, 積分では a で割る. この公式が使えるのは, 中身が1次式のときだけである.")


def _in_practice():
    st.subheader("練習問題")
    st.markdown(
        "次の不定積分を求めよ.\n\n"
        "**問1** (1) $\\displaystyle\\int(6x^2-4x+3)\\,dx$　(2) $\\displaystyle\\int\\dfrac{dx}{\\sqrt[3]{x}}$　(3) $\\displaystyle\\int\\left(5e^x-2\\sin x\\right)dx$\n\n"
        "**問2** (1) $\\displaystyle\\int\\dfrac{x^3-2x+1}{x^2}\\,dx$　(2) $\\displaystyle\\int\\left(\\sqrt x+1\\right)^2dx$\n\n"
        "**問3** (1) $\\displaystyle\\int(2-3x)^5\\,dx$　(2) $\\displaystyle\\int\\cos 4x\\,dx$　(3) $\\displaystyle\\int\\sqrt{2x+1}\\,dx$\n\n"
        "**問4** $F'(x)=3x^2-2$, $F(1)=4$ を満たす関数 $F(x)$ を求めよ.")
    if answer("pr_ii"):
        st.markdown(
            "$C$ は積分定数とする.\n\n"
            "**答1** (1) $2x^3-2x^2+3x+C$. (2) $\\displaystyle\\int x^{-\\frac13}\\,dx=\\dfrac32x^{\\frac23}+C=\\dfrac32\\sqrt[3]{x^2}+C$. (3) $5e^x+2\\cos x+C$.\n\n"
            "**答2** (1) $\\displaystyle\\int\\left(x-\\dfrac2x+x^{-2}\\right)dx=\\dfrac12x^2-2\\log|x|-\\dfrac1x+C$. (2) $\\displaystyle\\int\\left(x+2\\sqrt x+1\\right)dx=\\dfrac12x^2+\\dfrac43x\\sqrt x+x+C$.\n\n"
            "**答3** (1) $-\\dfrac13\\cdot\\dfrac16(2-3x)^6+C=-\\dfrac{1}{18}(2-3x)^6+C$. (2) $\\dfrac14\\sin 4x+C$. (3) $\\dfrac12\\cdot\\dfrac23(2x+1)^{\\frac32}+C=\\dfrac13\\sqrt{(2x+1)^3}+C$.\n\n"
            "**答4** $F(x)=x^3-2x+C$. $F(1)=-1+C=4$ より $C=5$. $F(x)=x^3-2x+5$.")


def tab_indefinite():
    _in_def()
    _in_figure()
    _in_formula()
    _in_linear()
    _in_practice()


# ------------------------------------------------------------
# 2. 定積分の定義
# ------------------------------------------------------------
# 名前 → (f, a, b, 定積分の値, 値の TeX)
RIE = {
    "$x^2$ ($0\\leqq x\\leqq 2$)": (lambda x: x ** 2, 0.0, 2.0, 8 / 3, r"\dfrac83"),
    "$\\sqrt x$ ($0\\leqq x\\leqq 4$)": (np.sqrt, 0.0, 4.0, 16 / 3, r"\dfrac{16}{3}"),
    "$\\sin x$ ($0\\leqq x\\leqq\\pi$)": (np.sin, 0.0, PI, 2.0, "2"),
    "$x^2-4$ ($0\\leqq x\\leqq 2$)": (lambda x: x ** 2 - 4, 0.0, 2.0, -16 / 3, r"-\dfrac{16}{3}"),
}
POS = {"右端": 1.0, "中点": 0.5, "左端": 0.0}


def riemann(f, a, b, n, r=1.0):
    """[a, b] を n 等分し, 各小区間の左端から r·Δx の点の値を高さとする長方形の面積の和"""
    d = (b - a) / n
    return float(np.sum(f(a + (np.arange(n) + r) * d)) * d)


def _de_def():
    st.subheader("定積分の定義")
    st.markdown("区間 $a\\leqq x\\leqq b$ で $f(x)\\geqq 0$ とする. 区間を $n$ 個の小区間に分け, その分点を $a=x_0,\\ x_1,\\ \\cdots,\\ x_n=b$, 小区間の長さを $\\Delta x_k=x_k-x_{k-1}$ とする. "
                "高さ $f(x_k)$, 幅 $\\Delta x_k$ の長方形の面積の和は")
    st.latex(r"S_\Delta=\sum_{k=1}^{n}f(x_k)\,\Delta x_k")
    st.markdown("分割を限りなく細かくしたとき(すべての $\\Delta x_k\\to 0$), $S_\\Delta$ が一定の値に限りなく近づくならば, $f(x)$ は**積分可能**であるといい, その極限値を $a$ から $b$ までの**定積分**という.")
    st.latex(r"\int_a^bf(x)\,dx=\lim_{\Delta x_k\to 0}\sum_{k=1}^{n}f(x_k)\,\Delta x_k")
    st.markdown("$a$ を**下端**, $b$ を**上端**という. この値は, 曲線 $y=f(x)$ と $x$ 軸, 2直線 $x=a$, $x=b$ で囲まれた図形の**面積**である. 閉区間で連続な関数は積分可能であることが知られている.")


def _de_figure():
    st.subheader("長方形の和を細かくする")
    name = st.radio("関数", list(RIE), horizontal=True, key="df_f")
    f, a, b, val, tex = RIE[name]
    c1, c2 = st.columns(2)
    with c1:
        n = st.select_slider("分ける数 $n$", [1, 2, 4, 6, 10, 20, 50, 100, 200], value=6, key="df_n")
    with c2:
        pos = st.radio("高さをとる点", list(POS), horizontal=True, key="df_p")
    r, d = POS[pos], (b - a) / n
    X, Y = [], []
    for k in range(n):
        h = float(f(a + (k + r) * d))
        X += [a + k * d, a + k * d, a + (k + 1) * d, a + (k + 1) * d]
        Y += [0.0, h, h, 0.0]
    x = np.linspace(a, b, 400)
    fig = go.Figure()
    fig.add_trace(_fill(X, Y, "長方形", C3))
    if n <= 50:
        fig.add_trace(_line(X, Y, color=C3, width=1))
    fig.add_trace(_line(x, f(x), "y = f(x)"))
    layout(fig, height=380, xlab="x", ylab="y")
    show(fig, key="df_fig")
    S = riemann(f, a, b, n, r)
    st.markdown(f"$S_\\Delta={S:.5f}$, 定積分の値は ${tex}={val:.5f}$, 差は ${S - val + 0.0:.5f}$.")
    st.caption("高さを右端, 中点, 左端のどこでとっても, n を大きくすると同じ値に近づく.")
    if val < 0:
        st.info("$f(x)\\leqq 0$ の区間では, 長方形の「高さ」が負になるので, 定積分も負になる. 図形の面積 $S$ は $\\displaystyle S=-\\int_a^bf(x)\\,dx$ である.")


def _de_example():
    st.subheader("定義にしたがって計算する")
    with st.container(border=True):
        st.markdown("**例1** $\\displaystyle\\int_0^2x^2\\,dx$. 区間を $n$ 等分すると $x_k=\\dfrac{2k}{n}$, $\\Delta x_k=\\dfrac2n$ なので")
        st.latex(r"""\begin{aligned}
S_\Delta&=\sum_{k=1}^n\left(\frac{2k}{n}\right)^2\cdot\frac2n=\frac{8}{n^3}\sum_{k=1}^nk^2\\
&=\frac{8}{n^3}\cdot\frac16n(n+1)(2n+1)\\
&=\frac43\left(1+\frac1n\right)\left(2+\frac1n\right)\ \to\ \frac83
\end{aligned}""")
    st.caption("毎回この計算をするのは大変である. 次の項の「微分積分学の基本定理」を使うと, 不定積分から簡単に求められる.")


def _de_rules():
    st.subheader("定積分の性質")
    st.markdown("$f(x)$, $g(x)$ が積分可能であるとき($k$ は定数)")
    st.latex(r"""\begin{aligned}
&\int_a^bk\,dx=k(b-a)\\
&\int_a^bk\,f(x)\,dx=k\int_a^bf(x)\,dx\\
&\int_a^b\{f(x)\pm g(x)\}\,dx\\
&\qquad=\int_a^bf(x)\,dx\pm\int_a^bg(x)\,dx\\
&\int_a^bf(x)\,dx=\int_a^cf(x)\,dx+\int_c^bf(x)\,dx
\end{aligned}""")
    st.markdown("**大小関係** 区間 $a\\leqq x\\leqq b$ で $f(x)\\geqq g(x)$ ならば")
    st.latex(r"\int_a^bf(x)\,dx\geqq\int_a^bg(x)\,dx")
    st.markdown("$a\\geqq b$ の場合は, 次のように定める. こう決めておくと, 上の最後の式は $a$, $b$, $c$ の大小に関係なく成り立つ.")
    st.latex(r"\int_a^af(x)\,dx=0,\qquad \int_a^bf(x)\,dx=-\int_b^af(x)\,dx\quad(a>b)")


def _de_practice():
    st.subheader("練習問題")
    st.markdown(
        "**問1** 区間 $0\\leqq x\\leqq 3$ を $3$ 等分し, 各小区間の右端の値を高さとして, $f(x)=x^2+1$ の $S_\\Delta$ を求めよ.\n\n"
        "**問2** 定義にしたがって $\\displaystyle\\int_0^3x\\,dx$ の値を求めよ. $\\displaystyle\\sum_{k=1}^nk=\\dfrac{n(n+1)}{2}$ を用いてよい.\n\n"
        "**問3** $\\displaystyle\\int_0^2x^2\\,dx=\\dfrac83$, $\\displaystyle\\int_0^2x\\,dx=2$ を用いて, $\\displaystyle\\int_0^2(3x^2-2x+5)\\,dx$ の値を求めよ.\n\n"
        "**問4** $\\displaystyle\\int_1^4f(x)\\,dx=7$, $\\displaystyle\\int_3^4f(x)\\,dx=2$ のとき, $\\displaystyle\\int_1^3f(x)\\,dx$ と $\\displaystyle\\int_3^1f(x)\\,dx$ を求めよ.")
    if answer("pr_df"):
        st.markdown(
            "**答1** $\\Delta x_k=1$, $f(1)+f(2)+f(3)=2+5+10=17$.\n\n"
            "**答2** $x_k=\\dfrac{3k}{n}$, $\\Delta x_k=\\dfrac3n$ より $S_\\Delta=\\dfrac{9}{n^2}\\cdot\\dfrac{n(n+1)}{2}=\\dfrac92\\left(1+\\dfrac1n\\right)\\to\\dfrac92$.\n\n"
            "**答3** $3\\cdot\\dfrac83-2\\cdot 2+5\\cdot(2-0)=8-4+10=14$.\n\n"
            "**答4** $\\displaystyle\\int_1^3f(x)\\,dx=7-2=5$, $\\displaystyle\\int_3^1f(x)\\,dx=-5$.")


def tab_definite():
    _de_def()
    _de_figure()
    _de_example()
    _de_rules()
    _de_practice()


# ------------------------------------------------------------
# 3. 微分積分学の基本定理
# ------------------------------------------------------------
# 名前 → (f, F, 左端, 右端)
FTC = {
    "$\\cos t$": (np.cos, np.sin, 0.0, 6.0),
    "$t^2-2t$": (lambda t: t ** 2 - 2 * t, lambda t: t ** 3 / 3 - t ** 2, 0.0, 3.5),
    "$e^{-t}$": (lambda t: np.exp(-t), lambda t: -np.exp(-t), 0.0, 4.0),
}


def _ft_mean():
    st.subheader("定積分に関する平均値の定理")
    st.info("$f(x)$ が区間 $a\\leqq x\\leqq b$ で**連続**ならば, 次を満たす $c$ が少なくとも1つある.")
    st.latex(r"\frac{1}{b-a}\int_a^bf(x)\,dx=f(c),\qquad a<c<b")
    st.markdown("左辺は, 区間での $f(x)$ の**平均の高さ**である. 曲線の下の面積が, 高さ $f(c)$, 幅 $b-a$ の長方形の面積と等しくなる.")
    b = st.slider("$b$ — $f(x)=\\dfrac14x^2+1$, 区間 $0\\leqq x\\leqq b$", 1.0, 4.0, 3.0, 0.1, key="ft_b")
    K = b * b / 12 + 1                                       # (1/b)∫_0^b (x²/4 + 1)dx
    c = b / float(np.sqrt(3))
    x, s = np.linspace(0, 4.2, 300), np.linspace(0, b, 200)
    fig = go.Figure()
    fig.add_trace(_fill(s, s ** 2 / 4 + 1, "定積分", C3))
    fig.add_trace(_line(x, x ** 2 / 4 + 1, "y = f(x)"))
    fig.add_trace(_line([0, 0, b, b], [0, K, K, 0], "同じ面積の長方形", C4))
    fig.add_trace(_dot(c, K, "x = c の点"))
    layout(fig, height=360, xlab="x", ylab="y", xrange=(-0.2, 4.3), yrange=(0, 5.5))
    show(fig, key="ft_fig1")
    st.markdown(f"平均の高さは ${K:.3f}$, $c=\\dfrac{{b}}{{\\sqrt3}}={c:.3f}$.")
    with st.expander("証明"):
        st.markdown("$f(x)$ は閉区間で連続なので, 最大値 $M$ と最小値 $m$ をとる. $m\\leqq f(x)\\leqq M$ と大小関係の性質から")
        st.latex(r"m(b-a)\leqq\int_a^bf(x)\,dx\leqq M(b-a)")
        st.markdown("よって, 平均の高さ $K=\\displaystyle\\dfrac{1}{b-a}\\int_a^bf(x)\\,dx$ は $m$ と $M$ の間にある. $f(x)$ は連続なので, 中間値の定理から $f(c)=K$ となる $c$ がある.")


def _ft_theorem():
    st.subheader("微分積分学の基本定理")
    st.markdown("$a$ を定数とする. 上端 $x$ を動かすと, 定積分は $x$ の関数になる. 積分変数は, 上端の $x$ と区別して $t$ と書く.")
    st.latex(r"S(x)=\int_a^xf(t)\,dt")
    st.info("$f(x)$ が $a$ を含む区間で**連続**ならば, その区間で $S(x)$ は微分可能で, $S'(x)=f(x)$ である.")
    st.latex(r"\frac{d}{dx}\int_a^xf(t)\,dt=f(x)")
    st.markdown("つまり, **積分してから微分すると, もとにもどる**. 面積を求めることと, 微分の逆の計算が結びつく.")
    name = st.radio("関数 $f(t)$", list(FTC), horizontal=True, key="ft_f")
    f, F, lo, hi = FTC[name]
    x = st.slider("上端 $x$ (下端は $a=0$)", lo, hi, float(round(hi * 0.45, 1)), 0.05, key=f"ft_x_{name}")
    u = np.linspace(lo, hi, 400)
    S0 = float(F(0.0))
    Sx, m, w = float(F(x)) - S0, float(f(x)), (hi - lo) * 0.13
    c1, c2 = st.columns(2)
    with c1:
        fig = go.Figure()
        if x > 0:
            _signed(fig, f, 0.0, x)
        fig.add_trace(_line(u, f(u), "y = f(t)"))
        fig.add_trace(_line([x, x], [0, m], "高さ f(x)", C4))
        layout(fig, height=340, xlab="t", ylab="y")
        show(fig, key="ft_fig2")
    with c2:
        fig = go.Figure()
        fig.add_trace(_line(u, F(u) - S0, "y = S(x)", C3))
        fig.add_trace(_line([x - w, x + w], [Sx - m * w, Sx + m * w], "接線", C4))
        fig.add_trace(_dot(x, Sx))
        layout(fig, height=340, xlab="x", ylab="S")
        show(fig, key="ft_fig3")
    st.markdown(f"$x={x:.2f}$ のとき $S(x)={Sx + 0.0:.3f}$. 左の図の高さ $f(x)$ と, 右の図の接線の傾き $S'(x)$ は, どちらも ${m + 0.0:.3f}$.")
    with st.expander("証明"):
        st.markdown("$z\\neq x$ とする. $S(z)-S(x)$ は $x$ から $z$ までの定積分なので, 定積分に関する平均値の定理から, $x$ と $z$ の間に")
        st.latex(r"\frac{S(z)-S(x)}{z-x}=\frac{1}{z-x}\int_x^zf(t)\,dt=f(c)")
        st.markdown("となる $c$ がある. $z\\to x$ のとき $c\\to x$ で, $f$ は連続なので $f(c)\\to f(x)$. よって $S'(x)=f(x)$.")


def _ft_calc():
    st.subheader("定積分の計算法")
    st.markdown("$f(x)$ が連続で, $F(x)$ が $f(x)$ の不定積分の1つであるとき")
    st.latex(r"\int_a^bf(x)\,dx=\Bigl[F(x)\Bigr]_a^b=F(b)-F(a)")
    st.markdown("**理由** 基本定理から $S(x)$ も $f(x)$ の不定積分なので $S(x)=F(x)+C$. $S(a)=0$ より $C=-F(a)$. $x=b$ とおけばよい.")
    with st.container(border=True):
        st.markdown("**例1** 前の項で定義から求めた定積分が, 1行で求められる.")
        st.latex(r"\int_0^2x^2\,dx=\left[\frac13x^3\right]_0^2=\frac83-0=\frac83")
    with st.container(border=True):
        st.markdown("**例2** $\\displaystyle\\dfrac{d}{dx}\\int_1^xe^{t^2}\\,dt=e^{x^2}$. $e^{t^2}$ の不定積分は, これまで学んだ関数の式では表せないが, 基本定理を使えば導関数はすぐにわかる.")
    st.caption("定積分の計算では, 積分定数 C は F(b) − F(a) で消えるので, 書かなくてよい.")


def _ft_practice():
    st.subheader("練習問題")
    st.markdown(
        "**問1** 次の定積分の値を求めよ. (1) $\\displaystyle\\int_1^3x^3\\,dx$　(2) $\\displaystyle\\int_0^{\\frac{\\pi}{3}}\\sin x\\,dx$　(3) $\\displaystyle\\int_1^{e^2}\\dfrac{dx}{x}$\n\n"
        "**問2** 次の関数を $x$ で微分せよ. (1) $\\displaystyle\\int_2^x\\dfrac{dt}{1+t^4}$　(2) $\\displaystyle\\int_x^0\\sin(t^2)\\,dt$\n\n"
        "**問3** すべての $x$ について $\\displaystyle\\int_a^xf(t)\\,dt=x^2-5x+4$ が成り立つとき, $f(x)$ と定数 $a$ の値を求めよ.\n\n"
        "**問4** $f(x)=x^2$ $(0\\leqq x\\leqq 6)$ について, 定積分に関する平均値の定理の $c$ を求めよ.")
    if answer("pr_ft"):
        st.markdown(
            "**答1** (1) $\\left[\\dfrac14x^4\\right]_1^3=\\dfrac{81-1}{4}=20$. (2) $\\Bigl[-\\cos x\\Bigr]_0^{\\frac{\\pi}{3}}=-\\dfrac12+1=\\dfrac12$. (3) $\\Bigl[\\log|x|\\Bigr]_1^{e^2}=2$.\n\n"
            "**答2** (1) $\\dfrac{1}{1+x^4}$. (2) $\\displaystyle-\\int_0^x\\sin(t^2)\\,dt$ なので $-\\sin(x^2)$.\n\n"
            "**答3** 両辺を微分して $f(x)=2x-5$. $x=a$ とおくと左辺は $0$ なので $a^2-5a+4=0$, $a=1,\\ 4$.\n\n"
            "**答4** $\\displaystyle\\dfrac16\\int_0^6x^2\\,dx=\\dfrac16\\cdot 72=12$. $c^2=12$, $0<c<6$ より $c=2\\sqrt3$.")


def tab_ftc():
    _ft_mean()
    _ft_theorem()
    _ft_calc()
    _ft_practice()


# ------------------------------------------------------------
# 4. 定積分の計算
# ------------------------------------------------------------
# 名前 → (f, F, 偶奇)
SYM = {
    "$x^2+1$": (lambda x: x ** 2 + 1, lambda x: x ** 3 / 3 + x, "偶関数"),
    "$x^3-2x$": (lambda x: x ** 3 - 2 * x, lambda x: x ** 4 / 4 - x ** 2, "奇関数"),
    "$\\cos x$": (np.cos, np.sin, "偶関数"),
    "$x^3+x^2$": (lambda x: x ** 3 + x ** 2, lambda x: x ** 4 / 4 + x ** 3 / 3, "どちらでもない"),
}


def _ca_examples():
    st.subheader("計算のしかた")
    with st.container(border=True):
        st.markdown("**例1**")
        st.latex(r"""\begin{aligned}
&\int_1^2(4x^3-6x+1)\,dx\\
&=\Bigl[x^4-3x^2+x\Bigr]_1^2\\
&=(16-12+2)-(1-3+1)=7
\end{aligned}""")
    with st.container(border=True):
        st.markdown("**例2** $f(ax+b)$ の形では, 不定積分の公式から")
        st.latex(r"\int_0^1(2x+1)^3\,dx=\left[\frac12\cdot\frac14(2x+1)^4\right]_0^1=\frac{81-1}{8}=10")
    st.warning("$F(a)$ を引くときは, **全体にかっこをつける**. $F(0)$ が $0$ とは限らないことにも注意する. $\\displaystyle\\int_0^1e^x\\,dx=\\Bigl[e^x\\Bigr]_0^1=e-1$.")


def _ca_sym():
    st.subheader("偶関数・奇関数の定積分")
    st.markdown("積分する区間が $-a\\leqq x\\leqq a$ のとき")
    st.latex(r"""\begin{aligned}
&f(x)\ \text{が偶関数ならば}\\
&\qquad\int_{-a}^af(x)\,dx=2\int_0^af(x)\,dx\\
&f(x)\ \text{が奇関数ならば}\\
&\qquad\int_{-a}^af(x)\,dx=0
\end{aligned}""")
    name = st.radio("関数 $f(x)$", list(SYM), horizontal=True, key="ca_f")
    a = st.slider("$a$", 0.5, 2.5, 1.5, 0.1, key="ca_a")
    f, F, kind = SYM[name]
    L, R = float(F(0.0) - F(-a)), float(F(a) - F(0.0))
    x = np.linspace(-2.7, 2.7, 400)
    y = f(x)
    fig = go.Figure()
    _signed(fig, f, -a, a)
    fig.add_trace(_line(x, y, "y = f(x)"))
    fig.add_trace(_line([-a, -a], [0, float(f(-a))], color=GRAY, width=1.5))
    fig.add_trace(_line([a, a], [0, float(f(a))], color=GRAY, width=1.5))
    layout(fig, height=360, xlab="x", ylab="y", xrange=(-2.7, 2.7), yrange=(min(-1.5, float(np.min(y[np.abs(x) <= a])) - 1), max(1.5, float(np.max(y[np.abs(x) <= a])) + 1)))
    show(fig, key="ca_fig1")
    st.markdown(f"{kind}. $\\displaystyle\\int_{{-a}}^0f(x)\\,dx={L + 0.0:.3f}$, $\\displaystyle\\int_0^af(x)\\,dx={R + 0.0:.3f}$, 合計 ${L + R + 0.0:.3f}$.")
    st.markdown("整式では, 奇数次の項は消え, 偶数次の項(定数も含む)だけが残る. **例**")
    st.latex(r"\int_{-2}^2(5x^3+3x^2-x+1)\,dx=2\int_0^2(3x^2+1)\,dx=2\Bigl[x^3+x\Bigr]_0^2=20")


def _ca_area():
    st.subheader("定積分と面積")
    st.markdown("曲線 $y=f(x)$ と $x$ 軸で囲まれた図形の面積は, $f(x)\\leqq 0$ の区間では $\\displaystyle-\\int_a^bf(x)\\,dx$ である. $f(x)$ の符号が変わるときは, **区間を分けて**計算する.")
    b = st.slider("$b$ — $f(x)=x^2-2x$, 区間 $0\\leqq x\\leqq b$", 0.5, 3.5, 3.0, 0.1, key="ca_b")

    def F(t):
        return t ** 3 / 3 - t ** 2
    I = F(b)
    S = -I if b <= 2 else -F(2.0) + (F(b) - F(2.0))
    x = np.linspace(-0.5, 3.6, 400)
    fig = go.Figure()
    _signed(fig, lambda t: t * t - 2 * t, 0.0, b, "x 軸の上側", "x 軸の下側")
    fig.add_trace(_line(x, x * x - 2 * x, "y = x² − 2x"))
    layout(fig, height=340, xlab="x", ylab="y")
    show(fig, key="ca_fig2")
    st.markdown(f"定積分 $\\displaystyle\\int_0^bf(x)\\,dx={I + 0.0:.3f}$, 面積 $S={S:.3f}$")
    st.caption("b = 3 のとき, 上側と下側の面積が等しいので, 定積分は 0 になる. 面積は 0 ではない.")
    with st.container(border=True):
        st.markdown("**例3** 曲線 $y=x^2-2x$ と $x$ 軸で囲まれた図形の面積. $0\\leqq x\\leqq 2$ で $y\\leqq 0$ なので")
        st.latex(r"S=-\int_0^2(x^2-2x)\,dx=-\left[\frac13x^3-x^2\right]_0^2=-\left(\frac83-4\right)=\frac43")


def _ca_practice():
    st.subheader("練習問題")
    st.markdown(
        "**問1** 次の定積分の値を求めよ. (1) $\\displaystyle\\int_1^4\\left(3\\sqrt x-\\dfrac{2}{\\sqrt x}\\right)dx$　(2) $\\displaystyle\\int_0^{\\frac{\\pi}{4}}\\cos 2x\\,dx$　(3) $\\displaystyle\\int_0^{\\log 2}e^{3x}\\,dx$\n\n"
        "**問2** 偶関数・奇関数の性質を使って求めよ. (1) $\\displaystyle\\int_{-1}^1(7x^5-3x^2+4x-2)\\,dx$　(2) $\\displaystyle\\int_{-\\frac{\\pi}{2}}^{\\frac{\\pi}{2}}(3\\cos x+x^2\\sin x)\\,dx$\n\n"
        "**問3** 次の図形の面積を求めよ. (1) 曲線 $y=\\cos x$ $\\left(0\\leqq x\\leqq\\dfrac{\\pi}{2}\\right)$ と $x$ 軸, $y$ 軸で囲まれた図形　(2) 曲線 $y=x^3-4x$ と $x$ 軸で囲まれた2つの図形の面積の和")
    if answer("pr_ca"):
        st.markdown(
            "**答1** (1) $\\Bigl[2x\\sqrt x-4\\sqrt x\\Bigr]_1^4=(16-8)-(2-4)=10$. (2) $\\left[\\dfrac12\\sin 2x\\right]_0^{\\frac{\\pi}{4}}=\\dfrac12$. (3) $\\left[\\dfrac13e^{3x}\\right]_0^{\\log 2}=\\dfrac{8-1}{3}=\\dfrac73$.\n\n"
            "**答2** (1) $\\displaystyle2\\int_0^1(-3x^2-2)\\,dx=2\\Bigl[-x^3-2x\\Bigr]_0^1=-6$. (2) $x^2\\sin x$ は奇関数なので $\\displaystyle2\\int_0^{\\frac{\\pi}{2}}3\\cos x\\,dx=6$.\n\n"
            "**答3** (1) $\\Bigl[\\sin x\\Bigr]_0^{\\frac{\\pi}{2}}=1$. (2) $x$ 軸との交点は $x=0,\\ \\pm 2$. 奇関数なので2つの面積は等しい. "
            "$\\displaystyle2\\cdot\\left\\{-\\int_0^2(x^3-4x)\\,dx\\right\\}=-2\\left[\\dfrac14x^4-2x^2\\right]_0^2=-2(4-8)=8$.")


def tab_calc():
    _ca_examples()
    _ca_sym()
    _ca_area()
    _ca_practice()


# ------------------------------------------------------------
# 5. いろいろな不定積分の公式
# ------------------------------------------------------------
def _fo_sec():
    st.subheader("三角関数の逆数")
    st.markdown("三角関数の逆数を, 次の記号で表す.")
    st.latex(r"\operatorname{cosec}x=\frac{1}{\sin x},\qquad \sec x=\frac{1}{\cos x},\qquad \cot x=\frac{1}{\tan x}=\frac{\cos x}{\sin x}")
    st.markdown("順に, コセカント(余割), セカント(正割), コタンジェント(余接)と読む. $(\\tan x)'=\\dfrac{1}{\\cos^2x}$ と $(\\cot x)'=-\\dfrac{1}{\\sin^2x}$ から")
    st.latex(r"""\begin{aligned}
&\int\sec^2x\,dx=\int\frac{dx}{\cos^2x}=\tan x+C\\
&\int\operatorname{cosec}^2x\,dx=\int\frac{dx}{\sin^2x}=-\cot x+C
\end{aligned}""")
    with st.container(border=True):
        st.markdown("**例1** $1+\\tan^2x=\\dfrac{1}{\\cos^2x}$ を使うと, $\\tan^2x$ も積分できる.")
        st.latex(r"\int(2+\tan^2x)\,dx=\int\left(1+\frac{1}{\cos^2x}\right)dx=x+\tan x+C")


def _fo_inv():
    st.subheader("逆三角関数と対数で表される不定積分")
    st.latex(r"""\begin{aligned}
&\int\frac{dx}{\sqrt{a^2-x^2}}=\sin^{-1}\frac xa+C\quad(a>0)\\
&\int\frac{dx}{x^2+a^2}=\frac1a\tan^{-1}\frac xa+C\quad(a\neq 0)\\
&\int\frac{dx}{\sqrt{x^2+A}}=\log\left|x+\sqrt{x^2+A}\right|+C\\
&\qquad\quad(A\neq 0)
\end{aligned}""")
    st.markdown("どれも, **右辺を微分すると左辺の被積分関数になる**ことで確かめられる. 例えば2番目は, 合成関数の微分法から")
    st.latex(r"\left(\frac1a\tan^{-1}\frac xa\right)'=\frac1a\cdot\frac{1}{1+\left(\dfrac xa\right)^2}\cdot\frac1a=\frac{1}{a^2+x^2}")
    with st.expander("3番目の公式の証明"):
        st.markdown("$u=x+\\sqrt{x^2+A}$ とおくと")
        st.latex(r"u'=1+\frac{x}{\sqrt{x^2+A}}=\frac{\sqrt{x^2+A}+x}{\sqrt{x^2+A}}=\frac{u}{\sqrt{x^2+A}}")
        st.markdown("なので $(\\log|u|)'=\\dfrac{u'}{u}=\\dfrac{1}{\\sqrt{x^2+A}}$.")
    st.warning("3つの形をよく見分けよう. 根号があるか, $x^2$ の符号は正か負か. $\\dfrac1a$ が作のは2番目だけである.")


# 名前 → (f, F, 左端, 右端, 定積分の式)
INV = {
    "$\\dfrac{1}{x^2+1}$": (lambda x: 1 / (x * x + 1), np.arctan, 0.0, 12.0, r"\tan^{-1}b"),
    "$\\dfrac{1}{\\sqrt{4-x^2}}$": (lambda x: 1 / np.sqrt(4 - x * x), lambda x: np.arcsin(x / 2), 0.0, 1.98, r"\sin^{-1}\dfrac b2"),
    "$\\dfrac{1}{\\sqrt{x^2+1}}$": (lambda x: 1 / np.sqrt(x * x + 1), np.arcsinh, 0.0, 12.0, r"\log\left(b+\sqrt{b^2+1}\right)"),
}


def _fo_figure():
    st.subheader("面積で見る")
    name = st.radio("関数 $f(x)$", list(INV), horizontal=True, key="fo_f")
    f, F, lo, hi, tex = INV[name]
    b = st.slider("$b$", lo, hi, float(round(hi / 3, 2)), 0.02 if hi < 3 else 0.1, key=f"fo_b_{name}")
    x, s = np.linspace(lo, hi, 400), np.linspace(0, b, 300)
    fig = go.Figure()
    fig.add_trace(_fill(s, f(s), "定積分", C3))
    fig.add_trace(_line(x, f(x), "y = f(x)"))
    layout(fig, height=320, xlab="x", ylab="y", yrange=(0, 1.2 if hi > 3 else 3))
    show(fig, key="fo_fig")
    st.latex(rf"\int_0^bf(x)\,dx={tex}={float(F(b)) + 0.0:.4f}")
    st.caption({"$\\dfrac{1}{x^2+1}$": "b を大きくすると, 値は π/2 = 1.5708… に近づく.", "$\\dfrac{1}{\\sqrt{4-x^2}}$": "b が 2 に近づくと, 曲線は限りなく高くなるが, 値は π/2 = 1.5708… に近づく.",
                "$\\dfrac{1}{\\sqrt{x^2+1}}$": "b を大きくすると, 値はゆっくり, 限りなく大きくなる."}[name])


def _fo_examples():
    st.subheader("計算のしかた")
    with st.container(border=True):
        st.markdown("**例2** 分子の次数が分母の次数以上のときは, 割り算をして「整式+分数式」に直す.")
        st.latex(r"\int\frac{x^2+12}{x^2+9}\,dx=\int\left(1+\frac{3}{x^2+9}\right)dx=x+\tan^{-1}\frac x3+C")
    with st.container(border=True):
        st.markdown("**例3**")
        st.latex(r"\int_0^3\frac{dx}{x^2+9}=\left[\frac13\tan^{-1}\frac x3\right]_0^3=\frac13\left(\tan^{-1}1-\tan^{-1}0\right)=\frac{\pi}{12}")


def _fo_practice():
    st.subheader("練習問題")
    st.markdown(
        "**問1** 次の不定積分を求めよ. (1) $\\displaystyle\\int\\dfrac{dx}{\\sqrt{25-x^2}}$　(2) $\\displaystyle\\int\\dfrac{dx}{x^2+49}$　(3) $\\displaystyle\\int\\dfrac{dx}{\\sqrt{x^2-3}}$\n\n"
        "**問2** 次の不定積分を求めよ. (1) $\\displaystyle\\int\\dfrac{3-\\sin^3x}{\\sin^2x}\\,dx$　(2) $\\displaystyle\\int\\dfrac{2x^2+9}{x^2+4}\\,dx$\n\n"
        "**問3** 次の定積分の値を求めよ. (1) $\\displaystyle\\int_0^{\\frac32}\\dfrac{dx}{\\sqrt{9-x^2}}$　(2) $\\displaystyle\\int_0^2\\dfrac{dx}{x^2+12}$　(3) $\\displaystyle\\int_0^4\\dfrac{dx}{\\sqrt{x^2+9}}$")
    if answer("pr_fo"):
        st.markdown(
            "$C$ は積分定数とする.\n\n"
            "**答1** (1) $\\sin^{-1}\\dfrac x5+C$. (2) $\\dfrac17\\tan^{-1}\\dfrac x7+C$. (3) $\\log\\left|x+\\sqrt{x^2-3}\\right|+C$.\n\n"
            "**答2** (1) $\\displaystyle\\int\\left(\\dfrac{3}{\\sin^2x}-\\sin x\\right)dx=-3\\cot x+\\cos x+C$. (2) $\\displaystyle\\int\\left(2+\\dfrac{1}{x^2+4}\\right)dx=2x+\\dfrac12\\tan^{-1}\\dfrac x2+C$.\n\n"
            "**答3** (1) $\\left[\\sin^{-1}\\dfrac x3\\right]_0^{\\frac32}=\\sin^{-1}\\dfrac12=\\dfrac{\\pi}{6}$. "
            "(2) $a=2\\sqrt3$ として $\\left[\\dfrac{1}{2\\sqrt3}\\tan^{-1}\\dfrac{x}{2\\sqrt3}\\right]_0^2=\\dfrac{1}{2\\sqrt3}\\tan^{-1}\\dfrac{1}{\\sqrt3}=\\dfrac{\\pi}{12\\sqrt3}$. "
            "(3) $\\left[\\log\\left|x+\\sqrt{x^2+9}\\right|\\right]_0^4=\\log 9-\\log 3=\\log 3$.")


def tab_formulas():
    _fo_sec()
    _fo_inv()
    _fo_figure()
    _fo_examples()
    _fo_practice()
