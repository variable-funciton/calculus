"""数学IIA 1章 2節 4. 逆三角関数とその導関数"""
import numpy as np
import plotly.graph_objects as go
import streamlit as st

from common import C1, C2, C3, C4, GRAY, layout, show
from topics.diff_derivative import trace
from topics.practice import answer

P = np.pi
# 名前 → (もとの関数, 導関数, 制限した範囲, 全体をかく範囲, 図の範囲, 範囲の式)
TRIG = {
    "$\\sin^{-1}x$": (np.sin, np.cos, (-P / 2, P / 2), 1.9, r"-\dfrac{\pi}{2}\leqq y\leqq\dfrac{\pi}{2}"),
    "$\\cos^{-1}x$": (np.cos, lambda t: -np.sin(t), (0.0, P), 3.4, r"0\leqq y\leqq\pi"),
    "$\\tan^{-1}x$": (np.tan, lambda t: 1 / np.cos(t) ** 2, (-P / 2, P / 2), 4.0, r"-\dfrac{\pi}{2}<y<\dfrac{\pi}{2}"),
}
FUNCS = {
    "$\\sin^{-1}x$": (np.arcsin, lambda x: 1 / np.sqrt(1 - x ** 2), -0.95, 0.95, r"\dfrac{1}{\sqrt{1-x^2}}"),
    "$\\cos^{-1}x$": (np.arccos, lambda x: -1 / np.sqrt(1 - x ** 2), -0.95, 0.95, r"-\dfrac{1}{\sqrt{1-x^2}}"),
    "$\\tan^{-1}x$": (np.arctan, lambda x: 1 / (1 + x ** 2), -5.0, 5.0, r"\dfrac{1}{1+x^2}"),
}


def _definition():
    st.subheader("逆三角関数")
    st.markdown("三角関数は周期関数なので, 同じ値をとる $x$ がいくつもあり, そのままでは逆関数を考えられない. "
                "そこで, **つねに増加**(または**つねに減少**)する範囲に制限して, その逆関数を考える.")
    st.latex(r"""\begin{aligned}
&y=\sin^{-1}x\iff x=\sin y\ \left(-\frac{\pi}{2}\leqq y\leqq\frac{\pi}{2}\right)\\
&y=\cos^{-1}x\iff x=\cos y\ (0\leqq y\leqq\pi)\\
&y=\tan^{-1}x\iff x=\tan y\ \left(-\frac{\pi}{2}<y<\frac{\pi}{2}\right)
\end{aligned}""")
    st.markdown("定義域は, $\\sin^{-1}x$ と $\\cos^{-1}x$ では $-1\\leqq x\\leqq 1$, $\\tan^{-1}x$ では実数全体である.")
    st.warning("$\\sin^{-1}x$ の $-1$ は逆関数を表す記号で, $\\dfrac{1}{\\sin x}$ ではない. 「$\\sin$ の値が $x$ になる**角**」と読むとよい. "
               "$\\arcsin x$, $\\mathrm{Sin}^{-1}x$ などと書く本もある.")


def _graph():
    st.subheader("グラフ")
    c1, c2 = st.columns([1, 2])
    with c1:
        name = st.radio("関数", list(TRIG), key="it_f")
        f, df, (lo, hi), r, rg = TRIG[name]
        k = st.slider("角 $y$ ($\\pi/12$ の何倍か)", 0 if lo == 0 else -5, 11 if lo == 0 else 5, 3, key=f"it_k_{lo:.2f}_{name}")
        t = k * P / 12
        x = float(f(t))
        st.markdown(f"値域: ${rg}$")
        st.markdown(f"{name[:-2]}({x + 0.0:.3f})$ $=\\dfrac{{{k}\\pi}}{{12}}\\fallingdotseq{t:.3f}$")
    with c2:
        eps = 0.12 if "tan" in name else 0.0
        s = np.linspace(lo + eps, hi - eps, 300)
        fig = go.Figure()
        if "tan" not in name:
            w = np.linspace(-r, r, 400)
            fig.add_trace(go.Scatter(x=w, y=f(w), mode="lines", line=dict(color=GRAY, width=1, dash="dot"), name="もとの三角関数の全体"))
        fig.add_trace(go.Scatter(x=s, y=f(s), mode="lines", line=dict(color=C1, width=3), name="制限した部分"))
        fig.add_trace(go.Scatter(x=f(s), y=s, mode="lines", line=dict(color=C3, width=3), name="逆関数"))
        fig.add_trace(go.Scatter(x=[-r, r], y=[-r, r], mode="lines", line=dict(color=GRAY, width=1, dash="dash"), name="y = x"))
        fig.add_trace(go.Scatter(x=[t, x], y=[x, t], mode="markers", marker=dict(color=C2, size=11), name="対応する点"))
        layout(fig, height=440, equal=True, xlab="x", ylab="y", xrange=(-r, r), yrange=(-r, r))
        show(fig, key="it_fig")
    st.markdown("**値の求め方** $\\sin^{-1}\\dfrac12$ は, $\\sin y=\\dfrac12$ となる $y$ のうち $-\\dfrac{\\pi}{2}\\leqq y\\leqq\\dfrac{\\pi}{2}$ にあるものなので $\\dfrac{\\pi}{6}$. "
                "$\\cos^{-1}\\left(-\\dfrac12\\right)$ は, $0\\leqq y\\leqq\\pi$ で考えて $\\dfrac{2\\pi}{3}$ である.")


def _derivative():
    st.subheader("逆三角関数の導関数")
    st.latex(r"""\begin{aligned}
&(\sin^{-1}x)'=\frac{1}{\sqrt{1-x^2}}\quad(-1<x<1)\\
&(\cos^{-1}x)'=-\frac{1}{\sqrt{1-x^2}}\quad(-1<x<1)\\
&(\tan^{-1}x)'=\frac{1}{1+x^2}
\end{aligned}""")
    with st.container(border=True):
        st.markdown("**証明** ($\\sin^{-1}x$) $y=\\sin^{-1}x$ とすると $x=\\sin y$. $-1<x<1$ では $-\\dfrac{\\pi}{2}<y<\\dfrac{\\pi}{2}$ で $\\cos y>0$ なので $\\cos y=\\sqrt{1-\\sin^2y}=\\sqrt{1-x^2}$. 逆関数の導関数から")
        st.latex(r"\frac{dy}{dx}=\frac{1}{\dfrac{dx}{dy}}=\frac{1}{\cos y}=\frac{1}{\sqrt{1-x^2}}")
    with st.container(border=True):
        st.markdown("**証明** ($\\tan^{-1}x$) $y=\\tan^{-1}x$ とすると $x=\\tan y$ で, $\\dfrac{1}{\\cos^2y}=1+\\tan^2y$ なので")
        st.latex(r"\frac{dy}{dx}=\cos^2y=\frac{1}{1+\tan^2y}=\frac{1}{1+x^2}")
    with st.expander("$\\cos^{-1}x$ の証明と, $\\sin^{-1}x$ との関係"):
        st.markdown("$y=\\cos^{-1}x$ とすると $x=\\cos y$. $-1<x<1$ では $0<y<\\pi$ で $\\sin y>0$ なので")
        st.latex(r"\frac{dy}{dx}=\frac{1}{-\sin y}=-\frac{1}{\sqrt{1-x^2}}")
        st.markdown("$\\sin^{-1}x$ の導関数と符号だけが違う. これは, $\\cos\\left(\\dfrac{\\pi}{2}-y\\right)=\\sin y$ から得られる次の関係とも合っている.")
        st.latex(r"\sin^{-1}x+\cos^{-1}x=\frac{\pi}{2}\qquad(-1\leqq x\leqq 1)")


def _formulas():
    st.subheader("積分でも使う形")
    st.markdown("$a>0$ を定数とする. 合成関数の導関数から")
    st.latex(r"""\begin{aligned}
&\left(\sin^{-1}\frac xa\right)'=\frac{1}{\sqrt{a^2-x^2}}\quad(-a<x<a)\\
&\left(\frac1a\tan^{-1}\frac xa\right)'=\frac{1}{x^2+a^2}
\end{aligned}""")
    with st.container(border=True):
        st.markdown("**確かめ**")
        st.latex(r"""\begin{aligned}
\left(\sin^{-1}\frac xa\right)'&=\frac{1}{\sqrt{1-\frac{x^2}{a^2}}}\cdot\frac1a=\frac{1}{\sqrt{a^2-x^2}}\\
\left(\frac1a\tan^{-1}\frac xa\right)'&=\frac1a\cdot\frac{1}{1+\frac{x^2}{a^2}}\cdot\frac1a=\frac{1}{a^2+x^2}
\end{aligned}""")
    st.markdown("**例** $(x\\tan^{-1}x)'=\\tan^{-1}x+\\dfrac{x}{1+x^2}$, $\\quad(\\sin^{-1}3x)'=\\dfrac{3}{\\sqrt{1-9x^2}}$")


def _practice():
    st.subheader("練習問題")
    st.markdown(
        "**問1** 次の値を求めよ. (1) $\\sin^{-1}\\left(-\\dfrac{\\sqrt3}{2}\\right)$　(2) $\\cos^{-1}\\left(-\\dfrac{1}{\\sqrt2}\\right)$　"
        "(3) $\\tan^{-1}\\sqrt3$　(4) $\\sin^{-1}\\left(\\sin\\dfrac{2\\pi}{3}\\right)$　(5) $\\cos\\left(\\sin^{-1}\\dfrac35\\right)$\n\n"
        "**問2** 次の関数を微分せよ. (1) $y=\\tan^{-1}2x$　(2) $y=\\sin^{-1}\\dfrac x3$　(3) $y=x\\sin^{-1}x+\\sqrt{1-x^2}$　(4) $y=\\tan^{-1}\\dfrac1x$")
    if answer("pr_it"):
        st.markdown(
            "**答1** (1) $-\\dfrac{\\pi}{3}$. (2) $\\dfrac{3\\pi}{4}$. (3) $\\dfrac{\\pi}{3}$. "
            "(4) $\\sin\\dfrac{2\\pi}{3}=\\dfrac{\\sqrt3}{2}$ なので $\\dfrac{\\pi}{3}$ ($\\dfrac{2\\pi}{3}$ は値域に入っていない). "
            "(5) $y=\\sin^{-1}\\dfrac35$ とおくと $\\sin y=\\dfrac35$, $\\cos y\\geqq 0$ なので $\\cos y=\\sqrt{1-\\dfrac{9}{25}}=\\dfrac45$.\n\n"
            "**答2** (1) $\\dfrac{2}{1+4x^2}$. (2) $\\dfrac{1}{\\sqrt{9-x^2}}$. "
            "(3) $\\sin^{-1}x+\\dfrac{x}{\\sqrt{1-x^2}}-\\dfrac{x}{\\sqrt{1-x^2}}=\\sin^{-1}x$. "
            "(4) $\\dfrac{1}{1+\\frac{1}{x^2}}\\cdot\\left(-\\dfrac{1}{x^2}\\right)=-\\dfrac{1}{x^2+1}$.")


def tab_invtrig():
    _definition()
    _graph()
    _derivative()
    trace(FUNCS, "itd", "$\\sin^{-1}x$ の接線は, $x=\\pm 1$ に近づくと $y$ 軸に平行な向きに近づく. $\\tan^{-1}x$ の接線は, $x$ が大きくなると水平に近づく.")
    _formulas()
    _practice()
