"""数学IIA 2章2節 3+. グラフの補足: 定数を分離して方程式の解の個数を調べる, 凸性と不等式(教科書にない補足)"""
from math import e

import numpy as np
import plotly.graph_objects as go
import streamlit as st

from common import C1, C2, C3, C4, layout, show
from topics.int_basic import _dot, _line
from topics.practice import answer


def _g(f, x):
    with np.errstate(all="ignore"):
        return f(x)


# 方程式 → (右辺を k にした式, 関数, 定義域の区切り, 図の範囲, k の範囲, 最初の k, 個数の表, 説明, 極値)
SEP = {
    "$\\log x=kx$": (r"\dfrac{\log x}{x}=k", lambda x: np.log(x) / x, [(0.05, 12)], (0, 12, -1.5, 0.8), (-1.0, 0.6), 0.2,
                     "| $k$ の範囲 | $k\\leqq 0$ | $0<k<\\dfrac1e$ | $k=\\dfrac1e$ | $k>\\dfrac1e$ |\n|---|---|---|---|---|\n| 個数 | $1$ | $2$ | $1$ | $0$ |",
                     "$x=e$ で極大値 $\\dfrac1e$ をとり, $x\\to +0$ のとき $-\\infty$, $x\\to\\infty$ のとき $0$ に近づく.", (e, 1 / e)),
    "$e^x=kx$": (r"\dfrac{e^x}{x}=k", lambda x: np.exp(x) / x, [(-5, -0.02), (0.02, 4)], (-5, 4, -4, 9), (-3.0, 8.0), 4.0,
                 "| $k$ の範囲 | $k<0$ | $0\\leqq k<e$ | $k=e$ | $k>e$ |\n|---|---|---|---|---|\n| 個数 | $1$ | $0$ | $1$ | $2$ |",
                 "$x=0$ は方程式の解ではないので, 両辺を $x$ で割ってよい. $x=1$ で極小値 $e$ をとる.", (1, e)),
    "$x^2=ke^x$": (r"x^2e^{-x}=k", lambda x: x * x * np.exp(-x), [(-1.5, 9)], (-1.5, 9, -0.4, 1.4), (-0.3, 1.3), 0.3,
                   "| $k$ の範囲 | $k<0$ | $k=0$ | $0<k<\\dfrac4{e^2}$ | $k=\\dfrac4{e^2}$ | $k>\\dfrac4{e^2}$ |\n|---|---|---|---|---|---|\n| 個数 | $0$ | $1$ | $3$ | $2$ | $1$ |",
                   "$x=0$ で極小値 $0$, $x=2$ で極大値 $\\dfrac4{e^2}$ をとり, $x\\to\\infty$ のとき $0$ に近づく.", (2, 4 / e ** 2)),
}


def _sep():
    st.subheader("定数を分離する")
    st.markdown("方程式に定数 $k$ が含まれるとき, **$f(x)=k$ の形に変形する**と, 実数解の個数は, 動かない曲線 $y=f(x)$ と, 水平な直線 $y=k$ の共有点の個数になる. $k$ を変えたときに動くのが直線だけなので, 調べやすい.")
    n = st.radio("方程式", list(SEP), horizontal=True, key="iq_f")
    tex, f, parts, (a, b, c, d), (lo, hi), k0, tab, msg, (p, q) = SEP[n]
    i = list(SEP).index(n)
    st.markdown(f"変形すると ${tex}$. {msg}")
    k = st.slider("$k$", lo, hi, k0, 0.01 if i != 1 else 0.05, key=f"iq_k{i}")
    fig = go.Figure()
    R = []
    for j, (u, v) in enumerate(parts):
        x = np.linspace(u, v, 4001)
        y = _g(f, x)
        w = (y > c - 3) & (y < d + 3)                    # 図の外の部分を除く
        fig.add_trace(_line(x[w], y[w], "y = f(x)" if not j else None, C1, 3.5))
        s = np.nonzero((y[:-1] - k) * (y[1:] - k) < 0)[0]
        R += [(float(x[t]), k) for t in s]
    fig.add_trace(_line([a, b], [k, k], "y = k", C4, 2.5))
    fig.add_trace(_dot(p, q, "極値の点"))
    if R:
        fig.add_trace(go.Scatter(x=[z[0] for z in R], y=[z[1] for z in R], mode="markers", marker=dict(color=C3, size=11), name="共有点", showlegend=True))
    layout(fig, height=380, xlab="x", ylab="y", xrange=(a, b), yrange=(c, d))
    show(fig, key="iq_fig1")
    st.markdown("異なる実数解の個数は, 次のようになる.\n\n" + tab)
    st.caption("図に入りきらない共有点もある. 個数は, 図だけで決めず, 両端での極限と極値から求める.")


CV = {
    "$e^x$": (np.exp, np.exp, (-2.0, 2.0), (-1, 8), 0.5, (-1.5, 1.8)),
    "$x^2$": (lambda x: x * x, lambda x: 2 * x, (-2.0, 2.0), (-2, 5), 0.5, (-1.5, 1.0)),
    "$-\\log x$": (lambda x: -np.log(x), lambda x: -1 / x, (0.1, 5.0), (-2.2, 3), 1.0, (0.4, 4.0)),
    "$\\dfrac1x$": (lambda x: 1 / x, lambda x: -1 / x ** 2, (0.15, 5.0), (-0.5, 5), 1.0, (0.4, 4.0)),
}


def _convex():
    st.subheader("下に凸な曲線と不等式")
    st.markdown("ある区間で $f''(x)>0$ ならば, 曲線 $y=f(x)$ はその区間で下に凸である. このとき, 曲線は\n\n- 接線よりも**上**(接点では等しい)\n- 曲線上の2点を結ぶ線分よりも**下**(両端では等しい)\n\nにある. 式で表すと, 区間内の $a,\\ b$ について")
    st.latex(r"""\begin{aligned}
&f(x)\geqq f(a)+f'(a)(x-a)\\
&f\left(\frac{a+b}2\right)\leqq\frac{f(a)+f(b)}2
\end{aligned}""")
    st.markdown("等号は, それぞれ $x=a$, $a=b$ のときだけ成り立つ. $f''(x)<0$ (上に凸)のときは, 不等号の向きが逆になる.")
    n = st.radio("関数", list(CV), horizontal=True, key="iq_c")
    f, df, (lo, hi), (c, d), t0, (a0, b0) = CV[n]
    i = list(CV).index(n)
    c1, c2 = st.columns(2)
    with c1:
        t = st.slider("接点の $x$ 座標", lo, hi, t0, 0.05, key=f"iq_t{i}")
    with c2:
        a, b = st.slider("線分の両端 $a,\\ b$", lo, hi, (a0, b0), 0.05, key=f"iq_ab{i}")
    x = np.linspace(lo, hi, 500)
    fig = go.Figure()
    fig.add_trace(_line(x, f(x), "y = f(x)", C1, 3.5))
    fig.add_trace(_line(x, f(t) + df(t) * (x - t), "接線", C2, 2, "dash"))
    fig.add_trace(_line([a, b], [f(a), f(b)], "線分", C4, 2.5))
    m = (a + b) / 2
    fig.add_trace(_line([m, m], [f(m), (f(a) + f(b)) / 2], "中点での差", C3, 4))
    layout(fig, height=380, xlab="x", ylab="y", xrange=(lo, hi), yrange=(c, d))
    show(fig, key="iq_fig2")
    st.markdown(f"$f\\left(\\dfrac{{a+b}}2\\right)={f(m):.3f}$, $\\dfrac{{f(a)+f(b)}}2={(f(a) + f(b)) / 2:.3f}$")
    with st.container(border=True):
        st.markdown("**例1** $f(x)=e^x$ の $x=0$ での接線は $y=x+1$. $f''(x)=e^x>0$ なので, すべての $x$ について $e^x\\geqq x+1$.")
    with st.container(border=True):
        st.markdown("**例2** (相加平均と相乗平均) $f(x)=-\\log x$ は $f''(x)=\\dfrac1{x^2}>0$. $a>0,\\ b>0$ のとき, 2番目の不等式は $-\\log\\dfrac{a+b}2\\leqq-\\dfrac{\\log a+\\log b}2=-\\log\\sqrt{ab}$. $\\log x$ は増加するので")
        st.latex(r"\frac{a+b}2\geqq\sqrt{ab}")
    with st.expander("接線より上にあることの証明"):
        st.markdown("$g(x)=f(x)-f(a)-f'(a)(x-a)$ とおくと, $g'(x)=f'(x)-f'(a)$. $f''(x)>0$ より $f'(x)$ は増加するので, $x<a$ で $g'(x)<0$, $x>a$ で $g'(x)>0$. よって $g(x)$ は $x=a$ で最小値 $g(a)=0$ をとる. 線分についての不等式は, $a\\neq b$ のとき, 点 $\\dfrac{a+b}2$ での接線の不等式に $x=a,\\ b$ を代入して, 2つをたすと得られる.")


def _practice():
    st.subheader("練習問題")
    st.markdown(
        "**問1** 方程式 $\\log x=kx^2$ が異なる2つの実数解をもつような, 定数 $k$ の値の範囲を求めよ.\n\n"
        "**問2** 曲線 $y=\\log x$ の点 $(e,\\ 1)$ における接線を利用して, $x>0$ のとき $\\log x\\leqq\\dfrac xe$ であることを示せ.\n\n"
        "**問3** $0<A<\\pi,\\ 0<B<\\pi$ のとき, $\\sin A+\\sin B\\leqq 2\\sin\\dfrac{A+B}2$ を示せ.")
    if answer("pr_iq"):
        st.markdown(
            "**答1** $f(x)=\\dfrac{\\log x}{x^2}$ とおくと $f'(x)=\\dfrac{1-2\\log x}{x^3}$ で, $x=\\sqrt e$ で極大値 $\\dfrac1{2e}$ をとる. $x\\to +0$ で $f(x)\\to-\\infty$, $x\\to\\infty$ で $f(x)\\to 0$ (このとき $f(x)>0$) なので $0<k<\\dfrac1{2e}$.\n\n"
            "**答2** 接線は $y=1+\\dfrac1e(x-e)=\\dfrac xe$. $(\\log x)''=-\\dfrac1{x^2}<0$ で曲線は上に凸なので, 接線より下にある. 等号は $x=e$ のとき.\n\n"
            "**答3** $0<x<\\pi$ で $(\\sin x)''=-\\sin x<0$ なので上に凸. よって $\\dfrac{\\sin A+\\sin B}2\\leqq\\sin\\dfrac{A+B}2$. 等号は $A=B$ のとき.")


def tab_ineq():
    st.caption("教科書にない補足. グラフをかく力を, 方程式と不等式に役立てる.")
    _sep()
    _convex()
    _practice()
