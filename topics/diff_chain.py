"""数学IIA 1章 2節 1. 合成関数の導関数, 2. 対数関数の性質を用いた微分法, 3. 逆関数の導関数"""
import numpy as np
import plotly.graph_objects as go
import streamlit as st

from common import C1, C2, C3, C4, GRAY, layout, show
from topics.diff_derivative import trace


def _line(x, y, name, color=C1, width=3, dash="solid"):
    return go.Scatter(x=x, y=y, mode="lines", line=dict(color=color, width=width, dash=dash), name=name)


def _dot(x, y, name=None, color=C2):
    return go.Scatter(x=[x], y=[y], mode="markers", marker=dict(color=color, size=11), name=name, showlegend=name is not None)


# ------------------------------------------------------------
# 1. 合成関数の導関数
# ------------------------------------------------------------
# 名前 → (u=g(x), g', y=f(u), f', x の左端, 右端, du/dx の式, dy/du の式, dy/dx の式)
CHAINS = {
    "$y=\\sin 2x$": (lambda x: 2 * x, lambda x: 2 + 0 * x, np.sin, np.cos, -2.0, 2.0, "2", r"\cos u", r"2\cos 2x"),
    "$y=(x^2-1)^3$": (lambda x: x ** 2 - 1, lambda x: 2 * x, lambda u: u ** 3, lambda u: 3 * u ** 2, -1.5, 1.5, "2x", "3u^2", r"6x(x^2-1)^2"),
    "$y=e^{-x^2}$": (lambda x: -x ** 2, lambda x: -2 * x, np.exp, np.exp, -2.0, 2.0, "-2x", "e^u", r"-2xe^{-x^2}"),
}
INNER = {"$y=\\sin 2x$": ("2x", r"\sin u"), "$y=(x^2-1)^3$": ("x^2-1", "u^3"), "$y=e^{-x^2}$": ("-x^2", "e^u")}


def _chain_rule():
    st.subheader("合成関数の導関数")
    st.markdown("$y=f(u)$, $u=g(x)$ のとき, $y$ は $x$ の関数 $y=f(g(x))$ になる. これを $f(u)$ と $g(x)$ の**合成関数**という. "
                "たとえば $y=(x^2-1)^3$ は, $y=u^3$ と $u=x^2-1$ の合成関数である.")
    st.markdown("$g(x)$ が $x$ で微分可能, $f(u)$ が $u=g(x)$ で微分可能ならば, 合成関数も微分可能で")
    st.latex(r"\begin{aligned}&\frac{dy}{dx}=\frac{dy}{du}\cdot\frac{du}{dx}\\ &\{f(g(x))\}'=f'(g(x))\,g'(x)\end{aligned}")
    st.markdown("つまり, **外側の微分 × 内側の微分**である. 外側を微分するとき, 内側の式 $g(x)$ はそのまま残す.")


def _rates():
    st.subheader("変化の割合のかけ算")
    st.markdown("$x$ が少し変わると $u$ はその $\\dfrac{du}{dx}$ 倍, $u$ が少し変わると $y$ はその $\\dfrac{dy}{du}$ 倍だけ変わる. "
                "続けて起こるので, 割合は**かけ算**になる.")
    name = st.radio("関数", list(CHAINS), horizontal=True, key="ch_f")
    g, dg, f, df, lo, hi, tg, tf, t_all = CHAINS[name]
    x0 = st.slider("$x$", lo, hi, 0.5, 0.1, key=f"ch_x_{name}")
    u0, y0 = float(g(x0)), float(f(g(x0)))
    k1, k2 = float(dg(x0)), float(df(u0))
    x = np.linspace(lo, hi, 300)
    u = np.linspace(float(np.min(g(x))), float(np.max(g(x))), 300)
    c1, c2, c3 = st.columns(3)
    for col, xs, ys, px, py, k, xl, yl, key in ((c1, x, g(x), x0, u0, k1, "x", "u", "ch_fig1"), (c2, u, f(u), u0, y0, k2, "u", "y", "ch_fig2"),
                                                (c3, x, f(g(x)), x0, y0, k1 * k2, "x", "y", "ch_fig3")):
        with col:
            w = (xs[-1] - xs[0]) * 0.2
            fig = go.Figure()
            fig.add_trace(_line(xs, ys, f"{yl} ({xl} の関数)"))
            fig.add_trace(_line([px - w, px + w], [py - k * w, py + k * w], "接線", C4, 2.5))
            fig.add_trace(_dot(px, py))
            a, b = float(np.min(ys)), float(np.max(ys))
            pad = 0.15 * (b - a)
            layout(fig, height=300, xlab=xl, ylab=yl, yrange=(a - pad, b + pad), legend=False)
            show(fig, key=key)
    inner, outer = INNER[name]
    st.markdown(f"$u={inner}$, $y={outer}$ で, $x={x0:g}$ のとき")
    st.markdown(f"- 左: $\\dfrac{{du}}{{dx}}={tg}={k1 + 0.0:.3f}$\n- 中央: $\\dfrac{{dy}}{{du}}={tf}={k2 + 0.0:.3f}$\n"
                f"- 右: $\\dfrac{{dy}}{{dx}}={t_all}={k1 * k2 + 0.0:.3f}$(左と中央の積)")


def _special():
    st.subheader("よく使う形")
    st.markdown("$a$, $b$ は定数, $n$ は整数とする(それぞれの関数が微分可能な範囲で考える. $n$ が負のときは $f(x)\\neq 0$).")
    st.latex(r"""\begin{aligned}
&\{f(ax+b)\}'=a\,f'(ax+b)\\
&[\{f(x)\}^n]'=n\{f(x)\}^{n-1}f'(x)\\
&\{e^{f(x)}\}'=e^{f(x)}f'(x)
\end{aligned}""")
    with st.container(border=True):
        st.markdown("**例1** $y=(3x+2)^5$. $u=3x+2$ とおくと $y=u^5$ で")
        st.latex(r"y'=5u^4\cdot 3=15(3x+2)^4")
    with st.container(border=True):
        st.markdown("**例2** $y=\\sqrt{x^2+1}$. $u=x^2+1$ とおくと $y=u^{\\frac12}$ で")
        st.latex(r"y'=\frac12u^{-\frac12}\cdot 2x=\frac{x}{\sqrt{x^2+1}}")
    with st.container(border=True):
        st.markdown("**例3** $y=\\sin^3 2x$. 3重の合成では, 外側から順に微分してかける.")
        st.latex(r"""\begin{aligned}
y'&=3\sin^2 2x\cdot(\sin 2x)'\\
&=3\sin^2 2x\cdot\cos 2x\cdot 2=6\sin^2 2x\cos 2x
\end{aligned}""")
    st.warning("よくある間違いは, 内側の微分のかけ忘れである. $(\\sin 2x)'=\\cos 2x$ ではなく $2\\cos 2x$.")


def _chain_proof():
    with st.expander("合成関数の導関数の証明"):
        st.markdown("$u=g(x)$ とし, $x$ が $h$ だけ変わるときの $u$ の変化を $k=g(x+h)-g(x)$ とおく. $k\\neq 0$ ならば")
        st.latex(r"\frac{f(u+k)-f(u)}{h}=\frac{f(u+k)-f(u)}{k}\cdot\frac kh")
        st.markdown("$h\\to 0$ のとき $k\\to 0$ なので, 右辺は $f'(u)g'(x)$ に近づく. ただし, $h\\neq 0$ でも $k=0$ になることがあり, そのときは $k$ で割れない. そこで")
        st.latex(r"\varphi(k)=\begin{cases}\dfrac{f(u+k)-f(u)}{k}&(k\neq 0)\\[2mm] f'(u)&(k=0)\end{cases}")
        st.markdown("とおく. $k\\to 0$ のとき $\\varphi(k)\\to f'(u)$ であり, $f(u+k)-f(u)=\\varphi(k)\\,k$ は $k=0$ でも成り立つ(両辺とも $0$). よって, いつでも")
        st.latex(r"\frac{f(g(x+h))-f(g(x))}{h}=\varphi(k)\cdot\frac{g(x+h)-g(x)}{h}\to f'(g(x))\,g'(x)")


def _chain_practice():
    st.subheader("練習問題")
    st.markdown(
        "次の関数を微分せよ.\n\n"
        "**問1** (1) $y=(2x-3)^5$　(2) $y=\\sin(4x+1)$　(3) $y=e^{-x^2}$　(4) $y=\\sqrt{x^2+5}$\n\n"
        "**問2** (1) $y=\\cos^3x$　(2) $y=xe^{-2x}$　(3) $y=\\sin^2 3x$\n\n"
        "**問3** $y=\\dfrac{1}{(x^2+1)^2}$")
    if st.toggle("解答・解説を表示", key="pr_ch"):
        st.markdown(
            "**答1** (1) $5(2x-3)^4\\cdot 2=10(2x-3)^4$. (2) $4\\cos(4x+1)$. (3) $-2xe^{-x^2}$. "
            "(4) $\\dfrac{2x}{2\\sqrt{x^2+5}}=\\dfrac{x}{\\sqrt{x^2+5}}$.\n\n"
            "**答2** (1) $3\\cos^2x\\cdot(-\\sin x)=-3\\sin x\\cos^2x$. "
            "(2) $e^{-2x}+x\\cdot(-2)e^{-2x}=(1-2x)e^{-2x}$. "
            "(3) $2\\sin 3x\\cdot 3\\cos 3x=6\\sin 3x\\cos 3x=3\\sin 6x$.\n\n"
            "**答3** $y=(x^2+1)^{-2}$ より $y'=-2(x^2+1)^{-3}\\cdot 2x=-\\dfrac{4x}{(x^2+1)^3}$.")


def tab_chain():
    _chain_rule()
    _rates()
    _special()
    _chain_proof()
    _chain_practice()


# ------------------------------------------------------------
# 2. 対数関数の性質を用いた微分法
# ------------------------------------------------------------
LOGS = {
    "$\\log|x|$ ($x>0$)": (lambda x: np.log(np.abs(x)), lambda x: 1 / x, 0.3, 4.0, r"\dfrac{1}{x}"),
    "$\\log|x|$ ($x<0$)": (lambda x: np.log(np.abs(x)), lambda x: 1 / x, -4.0, -0.3, r"\dfrac{1}{x}"),
}


def _log_abs():
    st.subheader("$\\log|x|$ の導関数")
    st.latex(r"(\log|x|)'=\frac1x\qquad(x\neq 0)")
    st.markdown("**証明** $x>0$ のときは $\\log|x|=\\log x$ なので $\\dfrac1x$. $x<0$ のときは $\\log|x|=\\log(-x)$ で, 合成関数の導関数から")
    st.latex(r"\{\log(-x)\}'=\frac{1}{-x}\cdot(-1)=\frac1x")
    st.markdown("したがって, $f(x)$ が微分可能で $f(x)\\neq 0$ のとき, 合成関数の導関数から")
    st.latex(r"(\log|f(x)|)'=\frac{f'(x)}{f(x)}")
    st.markdown("**例** $(\\log|3x-1|)'=\\dfrac{3}{3x-1}$, $\\quad(\\log|\\cos x|)'=\\dfrac{-\\sin x}{\\cos x}=-\\tan x$")


def _log_laws():
    st.subheader("対数の性質で簡単にしてから微分する")
    st.markdown("対数の性質を使うと, 積は和に, 商は差に, 指数は係数に変わる. **先に分解してから**微分すると, 計算が楽になる.")
    with st.container(border=True):
        st.markdown("**例** $y=\\log\\left|\\dfrac{x^2}{x+1}\\right|$")
        st.latex(r"""\begin{aligned}
y&=2\log|x|-\log|x+1|\\
y'&=\frac2x-\frac{1}{x+1}=\frac{x+2}{x(x+1)}
\end{aligned}""")


def _log_diff():
    st.subheader("対数微分法")
    st.markdown("両辺の(絶対値の)対数をとってから微分する方法を, **対数微分法**という. 左辺は $y$ が $x$ の関数なので $(\\log|y|)'=\\dfrac{y'}{y}$ となる.")
    with st.container(border=True):
        st.markdown("**例1** $y=x^x\\ (x>0)$. 両辺の対数をとると $\\log y=x\\log x$. 両辺を $x$ で微分して")
        st.latex(r"""\begin{aligned}
\frac{y'}{y}&=\log x+x\cdot\frac1x=\log x+1\\
y'&=x^x(\log x+1)
\end{aligned}""")
    with st.container(border=True):
        st.markdown("**例2** $y=\\dfrac{(x+1)^2}{(x-2)^3}$. $\\log|y|=2\\log|x+1|-3\\log|x-2|$ より")
        st.latex(r"""\begin{aligned}
\frac{y'}{y}&=\frac{2}{x+1}-\frac{3}{x-2}=\frac{-x-7}{(x+1)(x-2)}\\
y'&=-\frac{(x+1)(x+7)}{(x-2)^4}
\end{aligned}""")
    st.caption("例2 の計算では y ≠ 0 (x ≠ −1) としているが, 最後の式は x = −1 でも正しい.")
    st.warning("$x^x$ は, 底も指数も変数なので, $(x^n)'=nx^{n-1}$ も $(a^x)'=a^x\\log a$ も使えない.")
    st.markdown("**実数の指数** $\\alpha$ を実数とすると, $x>0$ で $y=x^\\alpha$ の対数をとって $\\log y=\\alpha\\log x$. 微分すると $\\dfrac{y'}{y}=\\dfrac{\\alpha}{x}$ なので")
    st.latex(r"(x^\alpha)'=\alpha x^{\alpha-1}\qquad(x>0,\ \alpha\ \text{は実数})")


def _xx_figure():
    st.subheader("$y=x^x$ のグラフ")
    x0 = st.slider("$x$", 0.1, 2.2, 1.0, 0.1, key="lg_x")
    x = np.linspace(0.01, 2.3, 300)
    y0, k = x0 ** x0, x0 ** x0 * (np.log(x0) + 1)
    fig = go.Figure()
    fig.add_trace(_line(x, x ** x, "y = x^x"))
    fig.add_trace(_line(x, x * x ** (x - 1) * (np.log(x) + 1), "導関数 x^x(log x + 1)", C4, 2, "dash"))
    fig.add_trace(_line([x0 - 0.4, x0 + 0.4], [y0 - 0.4 * k, y0 + 0.4 * k], "接線", C3, 2.5))
    fig.add_trace(_dot(x0, y0))
    layout(fig, height=380, xlab="x", ylab="y", xrange=(0, 2.3), yrange=(-2, 6))
    show(fig, key="lg_fig")
    st.markdown(f"$x={x0:g}$ のとき, 接線の傾きは ${k:.3f}$. $\\log x+1=0$, つまり $x=\\dfrac1e$ のところで接線は水平になる.")


def _log_practice():
    st.subheader("練習問題")
    st.markdown(
        "**問1** 次の関数を微分せよ. (1) $y=\\log|2x+5|$　(2) $y=\\log|\\sin x|$　(3) $y=\\log\\sqrt{\\dfrac{x-1}{x+1}}$ $(x>1)$　"
        "(4) $y=\\log\\left(x+\\sqrt{x^2+1}\\right)$\n\n"
        "**問2** 対数微分法で微分せよ. (1) $y=x^{2x}$ $(x>0)$　(2) $y=(x+1)^2(x-2)^3$")
    if st.toggle("解答・解説を表示", key="pr_lg"):
        st.markdown(
            "**答1** (1) $\\dfrac{2}{2x+5}$. (2) $\\dfrac{\\cos x}{\\sin x}=\\dfrac{1}{\\tan x}$. "
            "(3) $y=\\dfrac12\\{\\log(x-1)-\\log(x+1)\\}$ より $y'=\\dfrac12\\left(\\dfrac{1}{x-1}-\\dfrac{1}{x+1}\\right)=\\dfrac{1}{x^2-1}$. "
            "(4) $y'=\\dfrac{1}{x+\\sqrt{x^2+1}}\\left(1+\\dfrac{x}{\\sqrt{x^2+1}}\\right)=\\dfrac{1}{x+\\sqrt{x^2+1}}\\cdot\\dfrac{\\sqrt{x^2+1}+x}{\\sqrt{x^2+1}}=\\dfrac{1}{\\sqrt{x^2+1}}$.\n\n"
            "**答2** (1) $\\log y=2x\\log x$ より $\\dfrac{y'}{y}=2\\log x+2$. $y'=2x^{2x}(\\log x+1)$. "
            "(2) $\\dfrac{y'}{y}=\\dfrac{2}{x+1}+\\dfrac{3}{x-2}=\\dfrac{5x-1}{(x+1)(x-2)}$ より $y'=(x+1)(x-2)^2(5x-1)$.")


def tab_log():
    _log_abs()
    trace(LOGS, "lg", "$x<0$ の部分は, $y$ 軸に関して折り返したグラフなので, 接線の傾きの符号が逆になる. $\\dfrac1x$ の符号と合っている.")
    _log_laws()
    _log_diff()
    _xx_figure()
    _log_practice()


# ------------------------------------------------------------
# 3. 逆関数の導関数
# ------------------------------------------------------------
# 名前 → (もとの関数 f, f', t の左端, 右端, 図の範囲, 逆関数の説明)
INVERSES = {
    "$f(x)=x^2\\ (x\\geqq 0)$": (lambda t: t ** 2, lambda t: 2 * t, 0.0, 2.5, (-0.5, 5), "$f^{-1}(x)=\\sqrt{x}$"),
    "$f(x)=e^x$": (np.exp, np.exp, -2.5, 1.6, (-2.5, 5), "$f^{-1}(x)=\\log x$"),
    "$f(x)=x^3+x$": (lambda t: t ** 3 + t, lambda t: 3 * t ** 2 + 1, -1.5, 1.5, (-4, 4), "$f^{-1}(x)$ は簡単な式では書けない"),
}


def _inverse_def():
    st.subheader("逆関数")
    st.markdown("関数 $y=f(x)$ がつねに増加する(またはつねに減少する)とき, $y$ の値を決めると $x$ の値がただ1つ決まる. "
                "このときの $x$ を $y$ の関数とみて, $x$ と $y$ を入れかえたものを $f(x)$ の**逆関数**といい, $y=f^{-1}(x)$ と書く.")
    st.latex(r"y=f^{-1}(x)\iff x=f(y)")
    st.markdown("$y=f(x)$ と $y=f^{-1}(x)$ のグラフは, 直線 $y=x$ に関して対称である. 定義域と値域は入れかわる.")


def _inverse_rule():
    st.subheader("逆関数の導関数")
    st.markdown("つねに増加(または減少)する関数 $f$ が微分可能で $f'(y)\\neq 0$ のとき, 逆関数 $y=f^{-1}(x)$ も微分可能である. $x=f(y)$ なので")
    st.latex(r"\frac{dy}{dx}=\frac{1}{\dfrac{dx}{dy}}\qquad\left(\frac{dx}{dy}\neq 0\right)")
    c1, c2 = st.columns([1, 2])
    with c1:
        name = st.radio("もとの関数", list(INVERSES), key="iv_f")
        f, df, lo, hi, rg, memo = INVERSES[name]
        t = st.slider("もとのグラフの点の $x$ 座標 $p$", lo, hi, 1.0, 0.1, key=f"iv_t_{name}")
        st.markdown(memo)
    p, q, m = t, float(f(t)), float(df(t))
    with c2:
        s = np.linspace(lo, hi, 300)
        w = 0.9
        fig = go.Figure()
        fig.add_trace(_line(s, f(s), "y = f(x)"))
        fig.add_trace(_line(f(s), s, "逆関数", C3))
        fig.add_trace(_line(list(rg), list(rg), "y = x", GRAY, 1, "dash"))
        d = w / np.hypot(1, m)
        fig.add_trace(_line([p - d, p + d], [q - m * d, q + m * d], "接線", C4, 3))
        tr = _line([q - m * d, q + m * d], [p - d, p + d], "接線", C4, 3)
        tr.showlegend = False
        fig.add_trace(tr)
        fig.add_trace(_dot(p, q))
        fig.add_trace(_dot(q, p))
        layout(fig, height=460, equal=True, xlab="x", ylab="y", xrange=rg, yrange=rg)
        show(fig, key="iv_fig")
    st.markdown(f"- $y=f(x)$ の点 $({p:g},\\ {q:.3f})$ での接線の傾き: ${m:.3f}$")
    if abs(m) < 1e-9:
        st.warning("もとの接線の傾きが $0$ なので, 逆関数の接線は $y$ 軸に平行になり, 逆関数はここで微分可能でない.")
    else:
        st.markdown(f"- 逆関数の点 $({q:.3f},\\ {p:g})$ での接線の傾き: ${1 / m:.3f}$(逆数)")
    st.markdown("直線 $y=x$ に関して折り返すと, 横の変化と縦の変化が入れかわる. だから, 傾きは逆数になる.")
    with st.expander("証明"):
        st.markdown("$y=f^{-1}(x)$, $k=f^{-1}(x+h)-f^{-1}(x)$ とおくと, $x=f(y)$, $x+h=f(y+k)$ なので $h=f(y+k)-f(y)$. "
                    "$h\\neq 0$ ならば $k\\neq 0$ で, 逆関数のグラフもつながっているので $h\\to 0$ のとき $k\\to 0$. よって")
        st.latex(r"\frac{f^{-1}(x+h)-f^{-1}(x)}{h}=\frac{k}{f(y+k)-f(y)}=\frac{1}{\dfrac{f(y+k)-f(y)}{k}}\to\frac{1}{f'(y)}")


def _inverse_examples():
    st.subheader("計算のしかた")
    st.markdown("**手順** $y=f^{-1}(x)$ を $x=f(y)$ の形に直す → $y$ で微分して $\\dfrac{dx}{dy}$ を求める → 逆数をとる → 必要なら $x$ の式に直す.")
    with st.container(border=True):
        st.markdown("**例1** $y=\\log x$. $x=e^y$ なので")
        st.latex(r"\frac{dx}{dy}=e^y,\qquad \frac{dy}{dx}=\frac{1}{e^y}=\frac1x")
    with st.container(border=True):
        st.markdown("**例2** $y=\\sqrt[3]{x}\\ (x\\neq 0)$. $x=y^3$ なので")
        st.latex(r"\frac{dy}{dx}=\frac{1}{3y^2}=\frac{1}{3\sqrt[3]{x^2}}")
    with st.container(border=True):
        st.markdown("**例3** $f(x)=x^3+x$ の逆関数を $g(x)$ とするとき, $g'(2)$. $f(1)=2$ なので $g(2)=1$. 式が書けなくても")
        st.latex(r"g'(2)=\frac{1}{f'(1)}=\frac{1}{3\cdot 1^2+1}=\frac14")
    st.warning("例3 で $\\dfrac{1}{f'(2)}$ としないこと. $f'$ に代入するのは $x=2$ ではなく, $y$ の値 $g(2)=1$ である.")


def _inverse_practice():
    st.subheader("練習問題")
    st.markdown(
        "**問1** $x=y^2+2y$ $(y>-1)$ のとき, $\\dfrac{dy}{dx}$ を $y$ の式で表せ.\n\n"
        "**問2** $f(x)=x^3+2x+1$ の逆関数を $g(x)$ とするとき, $g(4)$ と $g'(4)$ の値を求めよ.\n\n"
        "**問3** 逆関数の導関数を使って, $y=\\sqrt[5]{x}$ $(x>0)$ を微分せよ.")
    if st.toggle("解答・解説を表示", key="pr_iv"):
        st.markdown(
            "**答1** $\\dfrac{dx}{dy}=2y+2$ で, $y>-1$ より $0$ でない. $\\dfrac{dy}{dx}=\\dfrac{1}{2(y+1)}$.\n\n"
            "**答2** $f(1)=4$ なので $g(4)=1$. $f'(x)=3x^2+2$ より $g'(4)=\\dfrac{1}{f'(1)}=\\dfrac15$.\n\n"
            "**答3** $x=y^5$ より $\\dfrac{dy}{dx}=\\dfrac{1}{5y^4}=\\dfrac{1}{5\\sqrt[5]{x^4}}$.")


def tab_inverse():
    _inverse_def()
    _inverse_rule()
    _inverse_examples()
    _inverse_practice()
