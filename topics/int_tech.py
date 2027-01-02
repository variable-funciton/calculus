"""数学IIA 3章 2節 1. 置換積分法, 2. 部分積分法, 3. 置換積分法・部分積分法の応用, 4. いろいろな関数の積分, コラム 区分求積法と微分積分学の基本定理

この節では, 教科書と同じく積分定数 C を省略する。
"""
import numpy as np
import plotly.graph_objects as go
import streamlit as st

from common import C1, C2, C3, C4, GRAY, layout, show
from topics.int_basic import _dot, _fill, _line, riemann
from topics.practice import answer

PI = float(np.pi)
E = float(np.e)
OMIT = "この節では, 不定積分の積分定数 $C$ を省略する."


def _poly(x, y, name, color, op=0.3):
    """折れ線で囲まれた部分をぬる"""
    r, g, b = (int(color[i:i + 2], 16) for i in (1, 3, 5))
    return go.Scatter(x=x, y=y, mode="lines", line=dict(color=color, width=1), fill="toself", fillcolor=f"rgba({r},{g},{b},{op})", name=name, hoverinfo="skip")


# ------------------------------------------------------------
# 1. 置換積分法
# ------------------------------------------------------------
# 名前 → (x の関数, φ, t の関数, 左端, 右端, 置きかえの説明)
SUB = {
    "$2x(x^2+1)$": (lambda x: 2 * x * (x * x + 1), lambda x: x * x + 1, lambda t: t, 0.0, 1.5, r"t=x^2+1,\quad 2x\,dx=dt,\quad \int 2x(x^2+1)\,dx=\int t\,dt"),
    "$\\sin^2x\\cos x$": (lambda x: np.sin(x) ** 2 * np.cos(x), np.sin, lambda t: t * t, 0.0, PI / 2, r"t=\sin x,\quad \cos x\,dx=dt,\quad \int\sin^2x\cos x\,dx=\int t^2\,dt"),
    "$\\dfrac{2x}{x^2+1}$": (lambda x: 2 * x / (x * x + 1), lambda x: x * x + 1, lambda t: 1 / t, 0.0, 2.0, r"t=x^2+1,\quad 2x\,dx=dt,\quad \int\frac{2x}{x^2+1}\,dx=\int\frac1t\,dt"),
}


def _sb_rule():
    st.subheader("不定積分の置換積分法")
    st.markdown(OMIT)
    st.markdown("$F'(t)=f(t)$, $t=\\varphi(x)$ とすると, 合成関数の微分法から $\\{F(\\varphi(x))\\}'=f(\\varphi(x))\\varphi'(x)$ である. これを積分の式に直すと, 次の公式が得られる.")
    st.latex(r"\int f(\varphi(x))\,\varphi'(x)\,dx=\int f(t)\,dt\qquad(t=\varphi(x))")
    st.markdown("計算では, $t=\\varphi(x)$ の両辺を微分した $\\varphi'(x)\\,dx=dt$ を使って, **$x$ の式をすべて $t$ の式におきかえる**.")
    with st.container(border=True):
        st.markdown("**例1** $\\displaystyle\\int\\cos^4x\\sin x\\,dx$. $\\cos x=t$ とおくと $-\\sin x\\,dx=dt$ なので")
        st.latex(r"\int\cos^4x\sin x\,dx=-\int t^4\,dt=-\frac15t^5=-\frac15\cos^5x")
    with st.container(border=True):
        st.markdown("**例2** $\\displaystyle\\int x\\sqrt{x^2+1}\\,dx$. $x^2+1=t$ とおくと $2x\\,dx=dt$, すなわち $x\\,dx=\\dfrac12\\,dt$ なので")
        st.latex(r"\int x\sqrt{x^2+1}\,dx=\frac12\int\sqrt t\,dt=\frac12\cdot\frac23t^{\frac32}=\frac13\sqrt{(x^2+1)^3}")
    st.info("**何を $t$ とおくか**: かたまり $\\varphi(x)$ のほかに, その導関数 $\\varphi'(x)$ の定数倍がかけられているかをさがす. 最後に $t$ を $x$ の式にもどすのを忘れないこと.")


def _sb_log():
    st.subheader("$\\dfrac{f'(x)}{f(x)}$ の不定積分")
    st.markdown("$f(x)=t$ とおくと $f'(x)\\,dx=dt$ なので")
    st.latex(r"\int\frac{f'(x)}{f(x)}\,dx=\int\frac{dt}{t}=\log|t|=\log|f(x)|")
    st.markdown("**例3** 分子が分母の導関数の定数倍になっていないかを見る.")
    st.latex(r"""\begin{aligned}
&\int\tan x\,dx=-\int\frac{(\cos x)'}{\cos x}\,dx=-\log|\cos x|\\
&\int\frac{x+1}{x^2+2x+5}\,dx=\frac12\int\frac{(x^2+2x+5)'}{x^2+2x+5}\,dx\\
&\qquad=\frac12\log(x^2+2x+5)
\end{aligned}""")
    st.caption("2つ目の例では, 分母は (x + 1)² + 4 で, つねに正なので, 絶対値の記号はいらない.")


def _sb_definite():
    st.subheader("定積分の置換積分法")
    st.markdown("$\\varphi(a)=\\alpha$, $\\varphi(b)=\\beta$ とする. $\\varphi'(x)$ と, $\\varphi(x)$ のとる値の範囲で $f(t)$ が, どちらも**連続**ならば")
    st.latex(r"\int_a^bf(\varphi(x))\,\varphi'(x)\,dx=\int_\alpha^\beta f(t)\,dt")
    name = st.radio("関数", list(SUB), horizontal=True, key="sb_f")
    g, ph, f, a, b, tex = SUB[name]
    x = st.slider("$x$ の上端", a, b, float(round(b * 0.7, 2)), 0.01, key=f"sb_x_{name}")
    st.latex(r"\begin{aligned}&" + tex.replace(r",\quad \int", r"\\&\int") + r"\end{aligned}")
    al, t, be = float(ph(a)), float(ph(x)), float(ph(b))
    u, v = np.linspace(a, b, 400), np.linspace(al, be, 400)
    c1, c2 = st.columns(2)
    with c1:
        fig = go.Figure()
        s = np.linspace(a, x, 300)
        fig.add_trace(_fill(s, g(s), "x で見た面積", C3))
        fig.add_trace(_line(u, g(u), "もとの関数"))
        layout(fig, height=330, xlab="x", ylab="y")
        show(fig, key="sb_fig1")
    with c2:
        fig = go.Figure()
        s = np.linspace(al, t, 300)
        fig.add_trace(_fill(s, f(s), "t で見た面積", C4))
        fig.add_trace(_line(v, f(v), "y = f(t)", C2))
        layout(fig, height=330, xlab="t", ylab="y", yrange=(0, float(np.max(f(v))) * 1.1))
        show(fig, key="sb_fig2")
    s = np.linspace(al, t, 2001)
    y = f(s)
    A = float(np.sum((y[1:] + y[:-1]) / 2) * (t - al) / 2000)
    st.markdown(f"$x$ が ${a:g}$ から ${x:.2f}$ まで変わると, $t$ は ${al:g}$ から ${t:.3f}$ まで変わる. 2つの図の面積は等しく, どちらも ${A:.4f}$.")
    st.caption("図形の形は変わるが, 面積は変わらない. 積分する範囲を t の範囲に直すことが大切である.")
    with st.container(border=True):
        st.markdown("**例4** $\\displaystyle\\int_0^1x(x^2+1)^3\\,dx$. $x^2+1=t$ とおくと $x\\,dx=\\dfrac12\\,dt$. $x$ が $0$ から $1$ まで変わるとき, $t$ は $1$ から $2$ まで変わるので")
        st.latex(r"\int_0^1x(x^2+1)^3\,dx=\frac12\int_1^2t^3\,dt=\frac12\left[\frac14t^4\right]_1^2=\frac{15}{8}")
    st.warning("積分の範囲を $t$ の範囲に直したら, $x$ の式にもどす必要はない. 範囲を直さずに $x$ の範囲のまま計算する間違いが多い.")


def _sb_practice():
    st.subheader("練習問題")
    st.markdown(
        "**問1** 次の不定積分を求めよ. (1) $\\displaystyle\\int\\sin^5x\\cos x\\,dx$　(2) $\\displaystyle\\int xe^{-x^2}\\,dx$　(3) $\\displaystyle\\int\\dfrac{(\\log x)^3}{x}\\,dx$\n\n"
        "**問2** 次の不定積分を求めよ. (1) $\\displaystyle\\int\\dfrac{x^2}{x^3+1}\\,dx$　(2) $\\displaystyle\\int\\dfrac{e^{2x}}{e^{2x}+3}\\,dx$\n\n"
        "**問3** 次の定積分の値を求めよ. (1) $\\displaystyle\\int_0^{\\frac{\\pi}{2}}\\dfrac{\\cos x}{1+\\sin x}\\,dx$　(2) $\\displaystyle\\int_0^2x\\sqrt{4-x^2}\\,dx$")
    if answer("pr_sb"):
        st.markdown(
            "**答1** (1) $\\sin x=t$ とおいて $\\dfrac16\\sin^6x$. (2) $-x^2=t$ とおくと $x\\,dx=-\\dfrac12\\,dt$ なので $-\\dfrac12e^{-x^2}$. (3) $\\log x=t$ とおいて $\\dfrac14(\\log x)^4$.\n\n"
            "**答2** (1) $(x^3+1)'=3x^2$ なので $\\dfrac13\\log|x^3+1|$. (2) $(e^{2x}+3)'=2e^{2x}$ なので $\\dfrac12\\log(e^{2x}+3)$.\n\n"
            "**答3** (1) $1+\\sin x=t$ とおくと $\\displaystyle\\int_1^2\\dfrac{dt}{t}=\\log 2$. (2) $4-x^2=t$ とおくと $x\\,dx=-\\dfrac12\\,dt$, $t$ は $4$ から $0$ まで変わる. "
            "$\\displaystyle-\\dfrac12\\int_4^0\\sqrt t\\,dt=\\dfrac12\\int_0^4\\sqrt t\\,dt=\\dfrac12\\cdot\\dfrac23\\cdot 8=\\dfrac83$.")


def tab_subst():
    _sb_rule()
    _sb_log()
    _sb_definite()
    _sb_practice()


# ------------------------------------------------------------
# 2. 部分積分法
# ------------------------------------------------------------
# 名前 → (f, G, 下端, 上端の最大, f の TeX, g の TeX, G の TeX)
PAR = {
    "$\\log x\\cdot 1$": (np.log, lambda x: x, 1.0, 4.0, r"\log x", "1", "x"),
    "$x\\cdot e^x$": (lambda x: x, np.exp, 0.0, 1.5, "x", "e^x", "e^x"),
    "$x\\cdot\\cos x$": (lambda x: x, np.sin, 0.0, PI / 2, "x", r"\cos x", r"\sin x"),
}


def _pt_rule():
    st.subheader("不定積分の部分積分法")
    st.markdown(OMIT)
    st.markdown("$G'(x)=g(x)$ とする. 積の微分法 $\\{f(x)G(x)\\}'=f'(x)G(x)+f(x)g(x)$ を積分の式に直すと, 次の公式が得られる.")
    st.latex(r"\int f(x)g(x)\,dx=f(x)G(x)-\int f'(x)G(x)\,dx")
    st.markdown("**積の一方 $g(x)$ を積分し, もう一方 $f(x)$ を微分する**. 右辺に残る積分が, もとの積分より簡単になるように選ぶ.")
    st.markdown("| 積の形 | 微分する方 $f(x)$ | 積分する方 $g(x)$ |\n|:-:|:-:|:-:|\n"
                "| (整式)×(指数関数・三角関数) | 整式 | $e^{kx},\\ \\sin kx,\\ \\cos kx$ |\n| (整式)×(対数関数) | 対数関数 | 整式 |")
    with st.container(border=True):
        st.markdown("**例1** $f(x)=x$, $g(x)=e^{3x}$ とすると")
        st.latex(r"""\begin{aligned}
\int xe^{3x}\,dx&=x\cdot\frac13e^{3x}-\int 1\cdot\frac13e^{3x}\,dx\\
&=\frac13xe^{3x}-\frac19e^{3x}
\end{aligned}""")
    with st.container(border=True):
        st.markdown("**例2** 対数関数は微分する方に選ぶ. $f(x)=\\log x$, $g(x)=x^3$ とすると")
        st.latex(r"""\begin{aligned}
\int x^3\log x\,dx&=\frac14x^4\log x-\int\frac14x^4\cdot\frac1x\,dx\\
&=\frac14x^4\log x-\frac{1}{16}x^4
\end{aligned}""")
        st.markdown("$\\log x$ だけのときは $1\\cdot\\log x$ とみて, $\\displaystyle\\int\\log x\\,dx=x\\log x-x$.")
    with st.container(border=True):
        st.markdown("**例3** $x^2$ があるときは, 部分積分法を2回くり返す.")
        st.latex(r"""\begin{aligned}
&\int x^2\sin x\,dx\\
&=-x^2\cos x+2\int x\cos x\,dx\\
&=-x^2\cos x+2\left(x\sin x-\int\sin x\,dx\right)\\
&=-x^2\cos x+2x\sin x+2\cos x
\end{aligned}""")


def _pt_definite():
    st.subheader("定積分の部分積分法")
    st.markdown("$f'(x)$, $g(x)$ が区間 $a\\leqq x\\leqq b$ で連続で, $G'(x)=g(x)$ のとき")
    st.latex(r"\int_a^bf(x)g(x)\,dx=\Bigl[f(x)G(x)\Bigr]_a^b-\int_a^bf'(x)G(x)\,dx")
    st.markdown("**図で見る** 横に $G(x)$, 縦に $f(x)$ をとって点 $(G(x),\\ f(x))$ を動かすと, 曲線がかける. 曲線の下の部分と左の部分を合わせると, 長方形になる.")
    name = st.radio("関数 $f(x)\\cdot g(x)$", list(PAR), horizontal=True, key="pt_f")
    f, G, a, hi, ft, gt, Gt = PAR[name]
    b = st.slider("上端 $b$", a + 0.1, hi, float(round(a + (hi - a) * 0.8, 2)), 0.01, key=f"pt_b_{name}")
    u = np.linspace(a, b, 400)
    X, Y = G(u) * np.ones_like(u), f(u) * np.ones_like(u)
    fig = go.Figure()
    fig.add_trace(_poly([X[0], *X, X[-1], X[0]], [0, *Y, 0, 0], "∫ f g dx", C3))
    fig.add_trace(_poly([0, *X, 0, 0], [Y[0], *Y, Y[-1], Y[0]], "∫ f ′ G dx", C4))
    fig.add_trace(_line(X, Y, "点 (G(x), f(x)) のえがく曲線"))
    fig.add_trace(_dot(float(X[-1]), float(Y[-1])))
    layout(fig, height=380, xlab="G(x)", ylab="f(x)")
    show(fig, key="pt_fig")
    A = float(np.sum((Y[1:] + Y[:-1]) / 2 * np.diff(X)))
    B = float(np.sum((X[1:] + X[:-1]) / 2 * np.diff(Y)))
    st.markdown(f"$f(x)={ft}$, $g(x)={gt}$, $G(x)={Gt}$, 下端 $a={a:g}$.")
    st.latex(rf"\underbrace{{{A:.3f}}}_{{\int f g\,dx}}+\underbrace{{{B:.3f}}}_{{\int f'G\,dx}}={A + B:.3f}=\Bigl[f(x)G(x)\Bigr]_a^b")
    with st.container(border=True):
        st.markdown("**例4**")
        st.latex(r"""\begin{aligned}
\int_0^1xe^{2x}\,dx&=\left[\frac12xe^{2x}\right]_0^1-\frac12\int_0^1e^{2x}\,dx\\
&=\frac12e^2-\frac14\Bigl[e^{2x}\Bigr]_0^1=\frac{e^2+1}{4}
\end{aligned}""")


def _pt_practice():
    st.subheader("練習問題")
    st.markdown(
        "**問1** 次の不定積分を求めよ. (1) $\\displaystyle\\int x\\cos 2x\\,dx$　(2) $\\displaystyle\\int(x+1)e^{-x}\\,dx$　(3) $\\displaystyle\\int\\sqrt x\\log x\\,dx$\n\n"
        "**問2** 次の不定積分を求めよ. (1) $\\displaystyle\\int x^2e^{-x}\\,dx$　(2) $\\displaystyle\\int x(\\log x)^2\\,dx$\n\n"
        "**問3** 次の定積分の値を求めよ. (1) $\\displaystyle\\int_0^{\\pi}x\\sin x\\,dx$　(2) $\\displaystyle\\int_1^ex^2\\log x\\,dx$")
    if answer("pr_pt"):
        st.markdown(
            "**答1** (1) $\\dfrac12x\\sin 2x-\\displaystyle\\int\\dfrac12\\sin 2x\\,dx=\\dfrac12x\\sin 2x+\\dfrac14\\cos 2x$. (2) $-(x+1)e^{-x}+\\displaystyle\\int e^{-x}\\,dx=-(x+2)e^{-x}$. "
            "(3) $\\dfrac23x^{\\frac32}\\log x-\\displaystyle\\int\\dfrac23x^{\\frac12}\\,dx=\\dfrac23x\\sqrt x\\log x-\\dfrac49x\\sqrt x$.\n\n"
            "**答2** (1) $-x^2e^{-x}+2\\displaystyle\\int xe^{-x}\\,dx=-(x^2+2x+2)e^{-x}$. (2) $\\dfrac12x^2(\\log x)^2-\\displaystyle\\int x\\log x\\,dx=\\dfrac12x^2(\\log x)^2-\\dfrac12x^2\\log x+\\dfrac14x^2$.\n\n"
            "**答3** (1) $\\Bigl[-x\\cos x\\Bigr]_0^{\\pi}+\\displaystyle\\int_0^{\\pi}\\cos x\\,dx=\\pi$. (2) $\\left[\\dfrac13x^3\\log x\\right]_1^e-\\displaystyle\\int_1^e\\dfrac13x^2\\,dx=\\dfrac13e^3-\\dfrac19(e^3-1)=\\dfrac{2e^3+1}{9}$.")


def tab_parts():
    _pt_rule()
    _pt_definite()
    _pt_practice()


# ------------------------------------------------------------
# 3. 置換積分法・部分積分法の応用
# ------------------------------------------------------------
def _ap_linear():
    st.subheader("1次式を $t$ とおく")
    st.markdown(OMIT)
    st.markdown("$(ax+b)^n$ や $\\sqrt{ax+b}$ に $x$ の整式がかけられているときは, $ax+b=t$ とおき, **残りの $x$ も $t$ で表す**.")
    with st.container(border=True):
        st.markdown("**例1** $\\displaystyle\\int x(x-2)^4\\,dx$. $x-2=t$ とおくと $dx=dt$, $x=t+2$ なので")
        st.latex(r"""\begin{aligned}
&\int x(x-2)^4\,dx\\
&=\int(t+2)t^4\,dt=\int(t^5+2t^4)\,dt\\
&=\frac16t^6+\frac25t^5\\
&=\frac16(x-2)^6+\frac25(x-2)^5
\end{aligned}""")
    with st.container(border=True):
        st.markdown("**例2** $\\displaystyle\\int\\dfrac{x}{\\sqrt{x+3}}\\,dx$. $x+3=t$ とおくと $x=t-3$ なので")
        st.latex(r"""\begin{aligned}
&\int\frac{x}{\sqrt{x+3}}\,dx\\
&=\int\frac{t-3}{\sqrt t}\,dt=\int\left(t^{\frac12}-3t^{-\frac12}\right)dt\\
&=\frac23t^{\frac32}-6t^{\frac12}\\
&=\frac23\sqrt{(x+3)^3}-6\sqrt{x+3}
\end{aligned}""")


def _ap_circle():
    st.subheader("$x=a\\sin t$ とおく")
    st.markdown("置換積分法の公式は, $x=\\varphi(t)$ とおく形でも使える. $x=\\varphi(t)$, $dx=\\varphi'(t)\\,dt$ とおきかえ, 積分の範囲も $t$ の範囲に直す. $\\sqrt{a^2-x^2}$ $(a>0)$ には $x=a\\sin t$ が役に立つ.")
    with st.container(border=True):
        st.markdown("**例3** $\\displaystyle\\int_0^2\\sqrt{16-x^2}\\,dx$. $x=4\\sin t$ とおくと $dx=4\\cos t\\,dt$. $x$ が $0$ から $2$ まで変わるとき, $t$ は $0$ から $\\dfrac{\\pi}{6}$ まで変わる. この範囲で $\\cos t>0$ なので $\\sqrt{16-16\\sin^2t}=4\\cos t$.")
        st.latex(r"""\begin{aligned}
&\int_0^2\sqrt{16-x^2}\,dx\\
&=16\int_0^{\frac{\pi}{6}}\cos^2t\,dt\\
&=8\int_0^{\frac{\pi}{6}}(1+\cos 2t)\,dt\\
&=8\left[t+\frac12\sin 2t\right]_0^{\frac{\pi}{6}}=\frac{4\pi}{3}+2\sqrt3
\end{aligned}""")
    c1, c2 = st.columns(2)
    with c1:
        a = st.slider("半径 $a$", 1.0, 4.0, 4.0, 0.5, key="ap_a")
    with c2:
        d = st.slider("角 $t$ (度)", 0, 90, 30, 1, key="ap_t")
    t = float(np.radians(d))
    x0, y0 = a * float(np.sin(t)), a * float(np.cos(t))
    s, u = np.linspace(0, t, 120), np.linspace(-a, a, 400)
    fig = go.Figure()
    fig.add_trace(_poly([0, *(a * np.sin(s)), 0], [0, *(a * np.cos(s)), 0], "おうぎ形", C3))
    fig.add_trace(_poly([0, x0, x0, 0], [0, y0, 0, 0], "三角形", C4))
    fig.add_trace(_line(u, np.sqrt(np.maximum(a * a - u * u, 0)), "y = √(a² − x²)"))
    fig.add_trace(_dot(x0, y0))
    layout(fig, height=380, xlab="x", ylab="y", xrange=(-4.3, 4.3), yrange=(-0.3, 4.3), equal=True)
    show(fig, key="ap_fig")
    st.markdown(f"$x=a\\sin t={x0:.3f}$. おうぎ形の面積 $\\dfrac12a^2t={a * a * t / 2:.3f}$, 三角形の面積 $\\dfrac12a\\sin t\\cdot a\\cos t={x0 * y0 / 2:.3f}$.")
    st.latex(rf"\int_0^{{a\sin t}}\sqrt{{a^2-x^2}}\,dx=\frac{{a^2}}{{2}}\left(t+\frac12\sin 2t\right)={a * a * t / 2 + x0 * y0 / 2:.3f}")
    st.caption("t = 90° のとき, 値は半径 a の円の4分の1の面積になる. t は, 縦の軸から測った角である.")


def _ap_exp():
    st.subheader("$e^{ax}\\sin bx$, $e^{ax}\\cos bx$ の不定積分")
    st.markdown("部分積分法を2回行うと, もとと同じ積分が現れる. それを移項して求める. $a$, $b$ が $0$ でない定数のとき")
    st.latex(r"""\begin{aligned}
&\int e^{ax}\sin bx\,dx=\frac{e^{ax}}{a^2+b^2}(a\sin bx-b\cos bx)\\
&\int e^{ax}\cos bx\,dx=\frac{e^{ax}}{a^2+b^2}(a\cos bx+b\sin bx)
\end{aligned}""")
    with st.container(border=True):
        st.markdown("**例4** $\\displaystyle I=\\int e^x\\sin 2x\\,dx$ とおく. $e^x$ を積分する方に選ぶと")
        st.latex(r"""\begin{aligned}
I&=e^x\sin 2x-2\int e^x\cos 2x\,dx\\
&=e^x\sin 2x\\
&\qquad-2\left(e^x\cos 2x+2\int e^x\sin 2x\,dx\right)\\
&=e^x\sin 2x-2e^x\cos 2x-4I
\end{aligned}""")
        st.markdown("よって $5I=e^x(\\sin 2x-2\\cos 2x)$ から $I=\\dfrac{e^x}{5}(\\sin 2x-2\\cos 2x)$.")
    st.caption("1回目と2回目で, 積分する方を同じ種類の関数にすること. 入れかえると, もとの式にもどってしまう.")


def _ap_practice():
    st.subheader("練習問題")
    st.markdown(
        "**問1** 次の不定積分を求めよ. (1) $\\displaystyle\\int x(x+1)^6\\,dx$　(2) $\\displaystyle\\int x\\sqrt{x-4}\\,dx$　(3) $\\displaystyle\\int\\dfrac{x}{(x+2)^3}\\,dx$\n\n"
        "**問2** $x=\\sqrt2\\sin t$ とおいて, $\\displaystyle\\int_0^1\\sqrt{2-x^2}\\,dx$ の値を求めよ.\n\n"
        "**問3** 次の不定積分を求めよ. (1) $\\displaystyle\\int e^{-x}\\cos x\\,dx$　(2) $\\displaystyle\\int e^{2x}\\sin x\\,dx$")
    if answer("pr_ap"):
        st.markdown(
            "**答1** (1) $x+1=t$ とおくと $\\displaystyle\\int(t-1)t^6\\,dt=\\dfrac18(x+1)^8-\\dfrac17(x+1)^7$. (2) $x-4=t$ とおくと $\\displaystyle\\int(t+4)\\sqrt t\\,dt=\\dfrac25\\sqrt{(x-4)^5}+\\dfrac83\\sqrt{(x-4)^3}$. "
            "(3) $x+2=t$ とおくと $\\displaystyle\\int(t^{-2}-2t^{-3})\\,dt=-\\dfrac{1}{x+2}+\\dfrac{1}{(x+2)^2}=-\\dfrac{x+1}{(x+2)^2}$.\n\n"
            "**答2** $t$ は $0$ から $\\dfrac{\\pi}{4}$ まで変わる. $\\displaystyle2\\int_0^{\\frac{\\pi}{4}}\\cos^2t\\,dt=\\left[t+\\dfrac12\\sin 2t\\right]_0^{\\frac{\\pi}{4}}=\\dfrac{\\pi}{4}+\\dfrac12$.\n\n"
            "**答3** (1) $a=-1$, $b=1$ として $\\dfrac{e^{-x}}{2}(\\sin x-\\cos x)$. (2) $a=2$, $b=1$ として $\\dfrac{e^{2x}}{5}(2\\sin x-\\cos x)$.")


def tab_applied():
    _ap_linear()
    _ap_circle()
    _ap_exp()
    _ap_practice()


# ------------------------------------------------------------
# 4. いろいろな関数の積分
# ------------------------------------------------------------
def _vr_rational():
    st.subheader("分数関数")
    st.markdown(OMIT)
    st.markdown("1. 分子の次数が分母の次数以上ならば, **割り算をして**「整式+分数式」に直す.\n2. 分母が因数分解できるときは, **部分分数に分解する**.")
    with st.container(border=True):
        st.markdown("**例1** 割り算をすると")
        st.latex(r"\int\frac{x^2}{x+1}\,dx=\int\left(x-1+\frac{1}{x+1}\right)dx=\frac12x^2-x+\log|x+1|")
    with st.container(border=True):
        st.markdown("**例2** $\\dfrac{5x-1}{(x-2)(x+1)}=\\dfrac{a}{x-2}+\\dfrac{b}{x+1}$ とおき, 両辺に $(x-2)(x+1)$ をかけると $5x-1=a(x+1)+b(x-2)$. $x=2$, $x=-1$ を代入して $a=3$, $b=2$. よって")
        st.latex(r"\int\frac{5x-1}{(x-2)(x+1)}\,dx=3\log|x-2|+2\log|x+1|")
    fig = go.Figure()
    for p, nm, col, w, dash, cuts in ((lambda x: 3 / (x - 2), "3/(x−2)", C3, 2, "dash", (-4, 2, 5)), (lambda x: 2 / (x + 1), "2/(x+1)", C4, 2, "dash", (-4, -1, 5)),
                                      (lambda x: 3 / (x - 2) + 2 / (x + 1), "2つの和", C1, 3, "solid", (-4, -1, 2, 5))):
        for k in range(len(cuts) - 1):                       # 漸近線で区切ってかく
            x = np.linspace(cuts[k] + 0.02, cuts[k + 1] - 0.02, 500)
            fig.add_trace(_line(x, np.clip(p(x), -40, 40), nm if k == 0 else None, col, w, dash))
    layout(fig, height=340, xlab="x", ylab="y", xrange=(-4, 5), yrange=(-10, 10))
    show(fig, key="vr_fig1")
    st.caption("青い曲線(例2の関数)は, 緑と橙の曲線の高さをたしたもの. 積分も, 2つに分けてできる.")
    with st.container(border=True):
        st.markdown("**例3** 分母に $x^2$ のような2乗の因数があるときは, $\\dfrac{2}{x^2(x+2)}=\\dfrac{ax+b}{x^2}+\\dfrac{c}{x+2}$ とおく. 分母をはらって係数を比べると $a=-\\dfrac12$, $b=1$, $c=\\dfrac12$ なので")
        st.latex(r"""\begin{aligned}
&\int\frac{2}{x^2(x+2)}\,dx\\
&=\int\left(-\frac{1}{2x}+\frac{1}{x^2}+\frac{1}{2(x+2)}\right)dx\\
&=\frac12\log\left|\frac{x+2}{x}\right|-\frac1x
\end{aligned}""")
    st.markdown("また, $\\dfrac{1}{x^2-a^2}=\\dfrac{1}{2a}\\left(\\dfrac{1}{x-a}-\\dfrac{1}{x+a}\\right)$ から, 正の定数 $a$ について")
    st.latex(r"\int\frac{dx}{x^2-a^2}=\frac{1}{2a}\log\left|\frac{x-a}{x+a}\right|")


def _vr_root():
    st.subheader("無理関数")
    st.markdown("次の公式は, $\\sqrt{a^2-x^2}=1\\cdot\\sqrt{a^2-x^2}$ とみて部分積分法を使うと得られる($a>0$, $A\\neq 0$).")
    st.latex(r"""\begin{aligned}
&\int\sqrt{a^2-x^2}\,dx\\
&\qquad=\frac12\left(x\sqrt{a^2-x^2}+a^2\sin^{-1}\frac xa\right)\\
&\int\sqrt{x^2+A}\,dx\\
&\qquad=\frac12\left(x\sqrt{x^2+A}+A\log\left|x+\sqrt{x^2+A}\right|\right)
\end{aligned}""")
    with st.expander("2番目の公式の証明"):
        st.markdown("$I=\\displaystyle\\int\\sqrt{x^2+A}\\,dx$ とおくと")
        st.latex(r"""\begin{aligned}
I&=x\sqrt{x^2+A}-\int\frac{x^2}{\sqrt{x^2+A}}\,dx\\
&=x\sqrt{x^2+A}-\int\frac{(x^2+A)-A}{\sqrt{x^2+A}}\,dx\\
&=x\sqrt{x^2+A}-I+A\log\left|x+\sqrt{x^2+A}\right|
\end{aligned}""")
        st.markdown("$-I$ を左辺に移項して $2$ で割ればよい.")
    with st.container(border=True):
        st.markdown("**例4** 根号の中が2次式のときは, **平方完成**して $t$ とおく. $8-2x-x^2=9-(x+1)^2$ なので, $x+1=t$ とおくと")
        st.latex(r"""\begin{aligned}
&\int_{-1}^{2}\sqrt{8-2x-x^2}\,dx\\
&=\int_0^3\sqrt{9-t^2}\,dt\\
&=\frac12\left[t\sqrt{9-t^2}+9\sin^{-1}\frac t3\right]_0^3=\frac{9\pi}{4}
\end{aligned}""")


def wallis(n):
    """∫_0^{π/2} sin^n x dx"""
    v = PI / 2 if n % 2 == 0 else 1.0
    for k in range(n, 1, -2):
        v *= (k - 1) / k
    return v


def _vr_trig():
    st.subheader("三角関数")
    st.markdown("**積を和に直す** 次の公式を使うと, $\\sin$, $\\cos$ の積を積分できる.")
    st.latex(r"""\begin{aligned}
&\sin\alpha\cos\beta=\frac12\{\sin(\alpha+\beta)+\sin(\alpha-\beta)\}\\
&\cos\alpha\cos\beta=\frac12\{\cos(\alpha+\beta)+\cos(\alpha-\beta)\}\\
&\sin\alpha\sin\beta=-\frac12\{\cos(\alpha+\beta)-\cos(\alpha-\beta)\}
\end{aligned}""")
    with st.container(border=True):
        st.markdown("**例5**")
        st.latex(r"\int\sin 3x\cos x\,dx=\frac12\int(\sin 4x+\sin 2x)\,dx=-\frac18\cos 4x-\frac14\cos 2x")
    with st.container(border=True):
        st.markdown("**例6** $\\displaystyle\\int\\dfrac{dx}{\\sin x}=\\int\\dfrac{\\sin x}{1-\\cos^2x}\\,dx$. $\\cos x=t$ とおくと $\\displaystyle\\int\\dfrac{dt}{t^2-1}$ になるので")
        st.latex(r"\int\frac{dx}{\sin x}=\frac12\log\left|\frac{t-1}{t+1}\right|=\frac12\log\frac{1-\cos x}{1+\cos x}")
    st.markdown("**$\\sin^nx$ の定積分** $I_n=\\displaystyle\\int_0^{\\frac{\\pi}{2}}\\sin^nx\\,dx$ とおく. $\\sin^nx=\\sin^{n-1}x\\cdot\\sin x$ とみて部分積分法を使うと, $n\\geqq 2$ のとき")
    st.latex(r"I_n=(n-1)I_{n-2}-(n-1)I_n\quad\text{すなわち}\quad I_n=\frac{n-1}{n}I_{n-2}")
    st.markdown("$I_0=\\dfrac{\\pi}{2}$, $I_1=1$ なので, これをくり返すと")
    st.latex(r"""I_n=\begin{cases}
\dfrac{n-1}{n}\cdot\dfrac{n-3}{n-2}\cdots\dfrac34\cdot\dfrac12\cdot\dfrac{\pi}{2}&(n\ \text{は偶数})\\[1.2em]
\dfrac{n-1}{n}\cdot\dfrac{n-3}{n-2}\cdots\dfrac45\cdot\dfrac23&(n\ \text{は奇数})
\end{cases}""")
    st.markdown("$\\cos x=\\sin\\left(\\dfrac{\\pi}{2}-x\\right)$ なので, $\\displaystyle\\int_0^{\\frac{\\pi}{2}}\\cos^nx\\,dx$ も同じ値になる.")
    n = st.slider("$n$", 0, 12, 3, key="vr_n")
    x = np.linspace(0, PI / 2, 300)
    s = np.sin(x) ** n
    fig = go.Figure()
    fig.add_trace(_fill(x, s, "面積 I_n", C3))
    for k in range(0, 13, 2):
        fig.add_trace(_line(x, np.sin(x) ** k, "n = 0, 2, 4, …" if k == 0 else None, GRAY, 1, "dot"))
    fig.add_trace(_line(x, s, f"y = (sin x)^{n}"))
    fig.add_trace(_line(x, np.cos(x) ** n, f"y = (cos x)^{n}", C4, 2, "dash"))
    layout(fig, height=340, xlab="x", ylab="y", yrange=(0, 1.1))
    show(fig, key="vr_fig2")
    st.markdown(f"$n={n}$ のとき $I_n={wallis(n):.4f}$." + (f" $I_{{{n}}}=\\dfrac{{{n - 1}}}{{{n}}}I_{{{n - 2}}}=\\dfrac{{{n - 1}}}{{{n}}}\\times {wallis(n - 2):.4f}$." if n >= 2 else ""))
    with st.container(border=True):
        st.markdown("**例7**")
        st.latex(r"""\begin{aligned}
&\int_0^{\frac{\pi}{2}}\sin^6x\,dx=\frac56\cdot\frac34\cdot\frac12\cdot\frac{\pi}{2}=\frac{5\pi}{32}\\
&\int_0^{\frac{\pi}{2}}\cos^3x\,dx=\frac23
\end{aligned}""")


def _vr_practice():
    st.subheader("練習問題")
    st.markdown(
        "**問1** 次の不定積分を求めよ. (1) $\\displaystyle\\int\\dfrac{x^2+3x}{x-1}\\,dx$　(2) $\\displaystyle\\int\\dfrac{x+7}{(x-1)(x+3)}\\,dx$　(3) $\\displaystyle\\int\\dfrac{dx}{x^2-9}$\n\n"
        "**問2** 次の定積分の値を求めよ. (1) $\\displaystyle\\int_0^{\\sqrt2}\\sqrt{4-x^2}\\,dx$　(2) $\\displaystyle\\int_2^4\\sqrt{4x-x^2}\\,dx$　(3) $\\displaystyle\\int_0^3\\sqrt{x^2+16}\\,dx$\n\n"
        "**問3** 次の不定積分を求めよ. (1) $\\displaystyle\\int\\cos 5x\\cos 3x\\,dx$　(2) $\\displaystyle\\int\\sin 4x\\sin x\\,dx$\n\n"
        "**問4** 次の定積分の値を求めよ. (1) $\\displaystyle\\int_0^{\\frac{\\pi}{2}}\\sin^7x\\,dx$　(2) $\\displaystyle\\int_{-\\frac{\\pi}{2}}^{\\frac{\\pi}{2}}\\cos^4x\\,dx$　(3) $\\displaystyle\\int_0^{\\frac{\\pi}{2}}\\sin^2x\\cos^2x\\,dx$")
    if answer("pr_vr"):
        st.markdown(
            "**答1** (1) $\\displaystyle\\int\\left(x+4+\\dfrac{4}{x-1}\\right)dx=\\dfrac12x^2+4x+4\\log|x-1|$. (2) $\\dfrac{x+7}{(x-1)(x+3)}=\\dfrac{2}{x-1}-\\dfrac{1}{x+3}$ より $2\\log|x-1|-\\log|x+3|$. (3) $\\dfrac16\\log\\left|\\dfrac{x-3}{x+3}\\right|$.\n\n"
            "**答2** (1) $\\dfrac12\\left[x\\sqrt{4-x^2}+4\\sin^{-1}\\dfrac x2\\right]_0^{\\sqrt2}=\\dfrac12(2+\\pi)=1+\\dfrac{\\pi}{2}$. (2) $4x-x^2=4-(x-2)^2$. $x-2=t$ とおくと $\\displaystyle\\int_0^2\\sqrt{4-t^2}\\,dt=\\pi$. "
            "(3) $\\dfrac12\\left[x\\sqrt{x^2+16}+16\\log\\left|x+\\sqrt{x^2+16}\\right|\\right]_0^3=\\dfrac12(15+16\\log 8-16\\log 4)=\\dfrac{15}{2}+8\\log 2$.\n\n"
            "**答3** (1) $\\displaystyle\\dfrac12\\int(\\cos 8x+\\cos 2x)\\,dx=\\dfrac{1}{16}\\sin 8x+\\dfrac14\\sin 2x$. (2) $\\displaystyle-\\dfrac12\\int(\\cos 5x-\\cos 3x)\\,dx=-\\dfrac{1}{10}\\sin 5x+\\dfrac16\\sin 3x$.\n\n"
            "**答4** (1) $\\dfrac67\\cdot\\dfrac45\\cdot\\dfrac23=\\dfrac{16}{35}$. (2) 偶関数なので $2\\cdot\\dfrac34\\cdot\\dfrac12\\cdot\\dfrac{\\pi}{2}=\\dfrac{3\\pi}{8}$. "
            "(3) $\\sin^2x(1-\\sin^2x)=\\sin^2x-\\sin^4x$ より $I_2-I_4=\\dfrac{\\pi}{4}-\\dfrac{3\\pi}{16}=\\dfrac{\\pi}{16}$.")


def tab_various():
    _vr_rational()
    _vr_root()
    _vr_trig()
    _vr_practice()


# ------------------------------------------------------------
# コラム 区分求積法と微分積分学の基本定理
# ------------------------------------------------------------
# 名前 → (f, 定積分の値, 値の TeX, 和の TeX)
KB = {
    "$x^2$": (lambda x: x * x, 1 / 3, r"\dfrac13", r"\dfrac{1}{n^3}\sum_{k=1}^{n}k^2"),
    "$\\dfrac{1}{1+x}$": (lambda x: 1 / (1 + x), float(np.log(2)), r"\log 2", r"\sum_{k=1}^{n}\dfrac{1}{n+k}"),
    "$\\dfrac{1}{1+x^2}$": (lambda x: 1 / (1 + x * x), PI / 4, r"\dfrac{\pi}{4}", r"\sum_{k=1}^{n}\dfrac{n}{n^2+k^2}"),
    "$\\sqrt{1-x^2}$": (lambda x: np.sqrt(np.maximum(1 - x * x, 0)), PI / 4, r"\dfrac{\pi}{4}", r"\dfrac{1}{n^2}\sum_{k=1}^{n}\sqrt{n^2-k^2}"),
}


def tab_column():
    st.subheader("区分求積法")
    st.markdown("曲線で囲まれた図形の面積を, 細かく分けた長方形などの面積の和で近似し, 分け方を限りなく細かくしたときの極限として求める方法を**区分求積法**という. 定積分の定義は, この考え方そのものである.")
    st.latex(r"\lim_{\Delta x_k\to 0}\sum_{k=1}^{n}f(x_k)\,\Delta x_k=\int_a^bf(x)\,dx")
    st.markdown("左辺と右辺の記号はよく似ている. $\\displaystyle\\sum$ は和(sum)の S にあたるギリシャ文字, $\\displaystyle\\int$ はライプニッツが S をのばして作った記号で, $\\Delta x_k$ には $dx$ が対応している.")
    st.subheader("和の極限を定積分で求める")
    st.markdown("$f(x)$ が $0\\leqq x\\leqq 1$ で連続のとき, この区間を $n$ 等分すると $x_k=\\dfrac kn$, $\\Delta x_k=\\dfrac1n$ なので")
    st.latex(r"\lim_{n\to\infty}\frac1n\sum_{k=1}^{n}f\left(\frac kn\right)=\int_0^1f(x)\,dx")
    name = st.radio("関数 $f(x)$", list(KB), horizontal=True, key="kb_f")
    f, val, tex, su = KB[name]
    n = st.select_slider("$n$", [2, 5, 10, 20, 50, 100, 200, 1000], value=10, key="kb_n")
    x = np.linspace(0, 1, 400)
    fig = go.Figure()
    if n <= 200:
        X, Y = [], []
        for k in range(n):
            h = float(f((k + 1) / n))
            X += [k / n, k / n, (k + 1) / n, (k + 1) / n]
            Y += [0.0, h, h, 0.0]
        fig.add_trace(_fill(X, Y, "長方形の和", C3))
    else:
        fig.add_trace(_fill(x, f(x), "長方形の和", C3))
    fig.add_trace(_line(x, f(x), "y = f(x)"))
    layout(fig, height=340, xlab="x", ylab="y", yrange=(0, 1.1))
    show(fig, key="kb_fig")
    S = riemann(f, 0.0, 1.0, n)
    st.latex(rf"\begin{{aligned}}&{su}={S:.5f}\quad(n={n})\\&\int_0^1f(x)\,dx={tex}={val:.5f}\end{{aligned}}")
    st.subheader("基本定理の役割")
    st.markdown("区分求積法は自然な考え方だが, 和の極限を直接計算できる関数は限られている. 上の4つの関数のうち, これまでに学んだ和の公式だけで計算できるのは $x^2$ だけである.")
    st.markdown("17世紀に, ニュートンとライプニッツはそれぞれ独立に, 面積を求める計算が微分の逆の計算であることを用いて, 積分法を作り上げた. **微分積分学の基本定理**によって, 和の極限を計算する代わりに, 微分して $f(x)$ になる関数 $F(x)$ を見つければ, $F(b)-F(a)$ として面積が求められる. この節で学んだ置換積分法と部分積分法は, その $F(x)$ を見つけるための方法である.")
    st.subheader("考えてみよう")
    st.markdown(
        "**問1** $\\displaystyle\\lim_{n\\to\\infty}\\dfrac{1}{n^4}\\sum_{k=1}^{n}k^3$ を, 定積分を用いて求めよ.\n\n"
        "**問2** $\\displaystyle\\lim_{n\\to\\infty}\\dfrac1n\\sum_{k=1}^{n}e^{\\frac kn}$ を求めよ.\n\n"
        "**問3** $\\displaystyle\\lim_{n\\to\\infty}\\sum_{k=1}^{n}\\dfrac{k}{n^2+k^2}$ を求めよ.")
    if answer("pr_kb"):
        st.markdown(
            "**答1** $\\displaystyle\\dfrac1n\\sum_{k=1}^{n}\\left(\\dfrac kn\\right)^3\\to\\int_0^1x^3\\,dx=\\dfrac14$.\n\n"
            "**答2** $\\displaystyle\\int_0^1e^x\\,dx=e-1$.\n\n"
            "**答3** 分母と分子を $n^2$ で割ると $\\displaystyle\\dfrac1n\\sum_{k=1}^{n}\\dfrac{\\frac kn}{1+\\left(\\frac kn\\right)^2}\\to\\int_0^1\\dfrac{x}{1+x^2}\\,dx=\\dfrac12\\Bigl[\\log(1+x^2)\\Bigr]_0^1=\\dfrac12\\log 2$.")
