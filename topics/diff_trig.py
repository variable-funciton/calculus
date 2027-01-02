"""数学IIA 1章 1節 6. 三角関数の導関数"""
import numpy as np
import plotly.graph_objects as go
import streamlit as st

from common import C1, C2, C3, C4, GRAY, layout, show
from topics.diff_derivative import trace
from topics.practice import answer

FUNCS = {
    "$\\sin x$": (np.sin, np.cos, -6.3, 6.3, r"\cos x"),
    "$\\cos x$": (np.cos, lambda x: -np.sin(x), -6.3, 6.3, r"-\sin x"),
    "$\\tan x$ ($-\\dfrac{\\pi}{2}<x<\\dfrac{\\pi}{2}$)": (np.tan, lambda x: 1 / np.cos(x) ** 2, -1.2, 1.2, r"\dfrac{1}{\cos^2x}"),
}


def _key_limit():
    st.subheader("基本になる極限")
    st.markdown("角の単位は**ラジアン**(弧度法)とする.")
    st.latex(r"\lim_{\theta\to 0}\frac{\sin\theta}{\theta}=1")
    st.markdown("$0<\\theta<\\dfrac{\\pi}{2}$ のとき, 半径 $1$ の円で, 面積を比べる. A における接線と直線 OP の交点を T とすると")
    st.latex(r"""\begin{aligned}
&\triangle\mathrm{OAP}<\text{扇形}\,\mathrm{OAP}<\triangle\mathrm{OAT}\\
&\frac12\sin\theta<\frac12\theta<\frac12\tan\theta
\end{aligned}""")
    c1, c2 = st.columns([1, 2])
    with c1:
        t = st.slider("$\\theta$ (ラジアン)", 0.05, 1.2, 0.9, 0.05, key="tg_theta")
        s, c = float(np.sin(t)), float(np.cos(t))
        st.markdown(f"$\\sin\\theta={s:.5f}$\n\n$\\theta={t:.5f}$\n\n$\\tan\\theta={s / c:.5f}$")
        st.markdown(f"$\\cos\\theta={c:.5f}$\n\n$\\dfrac{{\\sin\\theta}}{{\\theta}}={s / t:.5f}$")
    with c2:
        arc = np.linspace(0, t, 60)
        fig = go.Figure()

        def area(x, y, col, name):
            fig.add_trace(go.Scatter(x=x, y=y, mode="lines", fill="toself", line=dict(color=col, width=2), name=name))
        area([0, 1, 1, 0], [0, 0, s / c, 0], C4, "三角形 OAT")
        area([0, *np.cos(arc), 0], [0, *np.sin(arc), 0], C3, "扇形 OAP")
        area([0, 1, c, 0], [0, 0, s, 0], C1, "三角形 OAP")
        fig.add_trace(go.Scatter(x=[0, 1, c, 1], y=[0, 0, s, s / c], mode="markers+text", text=["O", "A", "P", "T"],
                                 textposition=["bottom left", "bottom right", "top left", "top right"], marker=dict(color=C2, size=8), showlegend=False))
        top = max(1.1, s / c + 0.15)
        layout(fig, height=430, equal=True, xlab="x", ylab="y", xrange=(-0.2, 1.4), yrange=(-0.15, top))
        show(fig, key="tg_area_fig")
    st.markdown("$\\theta<\\tan\\theta=\\dfrac{\\sin\\theta}{\\cos\\theta}$ と $\\sin\\theta<\\theta$ から")
    st.latex(r"\cos\theta<\frac{\sin\theta}{\theta}<1")
    st.markdown("$\\theta\\to +0$ のとき $\\cos\\theta\\to 1$ なので, 間にはさまれた $\\dfrac{\\sin\\theta}{\\theta}$ も $1$ に近づく(**はさみうちの原理**). "
                "$\\theta<0$ のときは, $\\dfrac{\\sin(-\\theta)}{-\\theta}=\\dfrac{\\sin\\theta}{\\theta}$ なので, 極限値は同じである.")
    st.warning("度数法では $\\dfrac{\\sin x^\\circ}{x}\\to\\dfrac{\\pi}{180}$ となり, $1$ にならない. 微分積分で角をラジアンで表すのはこのためである.")


def _limits():
    st.subheader("三角関数の極限の計算")
    st.markdown("$\\dfrac{\\sin\\square}{\\square}$ の $\\square$ が同じ形になるように直す.")
    with st.container(border=True):
        st.markdown("**例1**")
        st.latex(r"\lim_{x\to 0}\frac{\sin 3x}{2x}=\lim_{x\to 0}\frac32\cdot\frac{\sin 3x}{3x}=\frac32")
    with st.container(border=True):
        st.markdown("**例2** 分母と分子に $1+\\cos x$ をかける")
        st.latex(r"""\begin{aligned}
\lim_{x\to 0}\frac{1-\cos x}{x^2}&=\lim_{x\to 0}\frac{1-\cos^2x}{x^2(1+\cos x)}\\
&=\lim_{x\to 0}\left(\frac{\sin x}{x}\right)^2\cdot\frac{1}{1+\cos x}=\frac12
\end{aligned}""")


def _formulas():
    st.subheader("三角関数の導関数")
    st.latex(r"""\begin{aligned}
&(\sin x)'=\cos x\\
&(\cos x)'=-\sin x\\
&(\tan x)'=\frac{1}{\cos^2x}\quad(\cos x\neq 0)
\end{aligned}""")
    st.markdown("**証明** ($\\sin x$) 差を積に直す公式 $\\sin A-\\sin B=2\\cos\\dfrac{A+B}{2}\\sin\\dfrac{A-B}{2}$ を使う.")
    st.latex(r"""\begin{aligned}
\frac{\sin(x+h)-\sin x}{h}&=\frac{2}{h}\cos\left(x+\frac h2\right)\sin\frac h2\\
&=\cos\left(x+\frac h2\right)\cdot\frac{\sin\frac h2}{\frac h2}\\
&\to\cos x\cdot 1=\cos x\quad(h\to 0)
\end{aligned}""")
    with st.expander("$\\cos x$, $\\tan x$ の証明"):
        st.markdown("$\\cos A-\\cos B=-2\\sin\\dfrac{A+B}{2}\\sin\\dfrac{A-B}{2}$ から")
        st.latex(r"""\begin{aligned}
\frac{\cos(x+h)-\cos x}{h}&=-\sin\left(x+\frac h2\right)\cdot\frac{\sin\frac h2}{\frac h2}\\
&\to-\sin x\quad(h\to 0)
\end{aligned}""")
        st.markdown("$\\tan x$ は, 商の導関数の公式から")
        st.latex(r"""\begin{aligned}
(\tan x)'&=\left(\frac{\sin x}{\cos x}\right)'\\
&=\frac{\cos x\cdot\cos x-\sin x\cdot(-\sin x)}{\cos^2x}\\
&=\frac{\cos^2x+\sin^2x}{\cos^2x}=\frac{1}{\cos^2x}
\end{aligned}""")
    st.markdown("**例**\n\n"
                "- $(x\\sin x)'=1\\cdot\\sin x+x\\cos x=\\sin x+x\\cos x$\n"
                "- $\\left(\\dfrac{1}{\\cos x}\\right)'=-\\dfrac{-\\sin x}{\\cos^2x}=\\dfrac{\\sin x}{\\cos^2x}$\n"
                "- $\\{f(ax+b)\\}'=a\\,f'(ax+b)$ より $\\{\\sin(3x+1)\\}'=3\\cos(3x+1)$, $\\quad(\\cos 2x)'=-2\\sin 2x$")


def _practice():
    st.subheader("練習問題")
    st.markdown(
        "**問1** 次の極限値を求めよ. (1) $\\displaystyle\\lim_{x\\to 0}\\dfrac{\\sin 3x}{x}$　"
        "(2) $\\displaystyle\\lim_{x\\to 0}\\dfrac{\\tan 2x}{\\sin 5x}$　(3) $\\displaystyle\\lim_{x\\to 0}\\dfrac{1-\\cos 2x}{x^2}$\n\n"
        "**問2** 次の関数を微分せよ. (1) $y=3\\sin x-2\\cos x$　(2) $y=x^2\\sin x$　(3) $y=\\dfrac{\\cos x}{1+\\sin x}$　(4) $y=\\tan 4x$\n\n"
        "**問3** $y=\\sin x\\cos x$ を微分し, 2倍角の公式を使って簡単にせよ.")
    if answer("pr_tg"):
        st.markdown(
            "**答1** (1) $3\\cdot\\dfrac{\\sin 3x}{3x}\\to 3$. "
            "(2) $\\dfrac{\\sin 2x}{2x}\\cdot\\dfrac{5x}{\\sin 5x}\\cdot\\dfrac{1}{\\cos 2x}\\cdot\\dfrac25\\to\\dfrac25$. "
            "(3) $1-\\cos 2x=2\\sin^2x$ なので $2\\left(\\dfrac{\\sin x}{x}\\right)^2\\to 2$.\n\n"
            "**答2** (1) $y'=3\\cos x+2\\sin x$. (2) $y'=2x\\sin x+x^2\\cos x$. "
            "(3) $y'=\\dfrac{-\\sin x(1+\\sin x)-\\cos^2x}{(1+\\sin x)^2}=\\dfrac{-(1+\\sin x)}{(1+\\sin x)^2}=-\\dfrac{1}{1+\\sin x}$. (4) $y'=\\dfrac{4}{\\cos^2 4x}$.\n\n"
            "**答3** $y'=\\cos^2x-\\sin^2x=\\cos 2x$.")


def tab_trig():
    _key_limit()
    _limits()
    _formulas()
    trace(FUNCS, "tg", "$\\sin x$ の接線の傾きをたどると, $\\cos x$ のグラフが現れる. $\\cos x$, $\\tan x$ でも確かめよう.", pi=True)
    _practice()
