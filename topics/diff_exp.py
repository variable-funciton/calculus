"""数学IIA 1章 1節 7. 指数関数と対数関数の導関数, 8. ネピアの数 e の性質"""
import math

import numpy as np
import plotly.graph_objects as go
import streamlit as st

from common import C1, C2, C3, C4, GRAY, layout, show
from topics.diff_derivative import trace

L2 = math.log(2)
FUNCS = {
    "$e^x$": (np.exp, np.exp, -3.0, 2.0, "e^x"),
    "$2^x$": (lambda x: 2.0 ** x, lambda x: L2 * 2.0 ** x, -3.0, 3.0, r"2^x\log 2"),
    "$\\log x$ ($x>0$)": (np.log, lambda x: 1 / x, 0.2, 5.0, r"\dfrac{1}{x}"),
}


# ------------------------------------------------------------
# 7. 指数関数と対数関数の導関数
# ------------------------------------------------------------
def _define_e():
    st.subheader("ネピアの数 $e$")
    st.markdown("指数関数 $f(x)=a^x$ $(a>0,\\ a\\neq 1)$ を, 定義にしたがって微分すると")
    st.latex(r"""\begin{aligned}
f'(x)&=\lim_{h\to 0}\frac{a^{x+h}-a^x}{h}\\
&=a^x\lim_{h\to 0}\frac{a^h-1}{h}
\end{aligned}""")
    st.markdown("右辺の極限値は $x$ によらない定数で, $x=0$ における微分係数 $f'(0)$, つまり点 $(0,\\ 1)$ での**接線の傾き**である. "
                "底 $a$ を動かして, この傾きがちょうど $1$ になる $a$ をさがそう.")
    c1, c2 = st.columns([1, 2])
    with c1:
        a = st.slider("底 $a$", 1.5, 4.0, 2.0, 0.01, key="ep_a")
        m = math.log(a)
        rows = "\n".join(f"| ${h:g}$ | ${(a ** h - 1) / h:.5f}$ |" for h in (0.1, 0.01, 0.001, 0.0001))
        st.markdown("| $h$ | $\\dfrac{a^h-1}{h}$ |\n|---|---|\n" + rows)
    with c2:
        x = np.linspace(-2.5, 2.5, 300)
        fig = go.Figure()
        fig.add_trace(go.Scatter(x=x, y=a ** x, mode="lines", line=dict(color=C1, width=3), name=f"y = {a:g}^x"))
        fig.add_trace(go.Scatter(x=x, y=1 + m * x, mode="lines", line=dict(color=C4, width=2.5), name="接線"))
        fig.add_trace(go.Scatter(x=x, y=1 + x, mode="lines", line=dict(color=GRAY, width=1.5, dash="dot"), name="傾き 1 の直線"))
        fig.add_trace(go.Scatter(x=[0], y=[1], mode="markers", marker=dict(color=C2, size=11), showlegend=False))
        layout(fig, height=400, xlab="x", ylab="y", xrange=(-2.5, 2.5), yrange=(-1.5, 6))
        show(fig, key="ep_a_fig")
    st.markdown(f"$a={a:g}$ のとき, 接線の傾きは約 ${m:.4f}$" + (". ほぼ $1$ になった!" if abs(m - 1) < 0.003 else "."))
    st.markdown("傾きが $1$ になる底はただ1つあることが知られている. この数を**ネピアの数**といい, $e$ で表す.")
    st.latex(r"\lim_{h\to 0}\frac{e^h-1}{h}=1,\qquad e=2.71828\cdots")
    st.markdown("底が $e$ の対数 $\\log_e x$ を**自然対数**という. 微分積分では, 底 $e$ を省略して $\\log x$ と書く.")


def _exp():
    st.subheader("指数関数の導関数")
    st.latex(r"(e^x)'=e^x,\qquad (a^x)'=a^x\log a")
    st.markdown("**証明** $e$ の定め方から, $(e^x)'=e^x\\cdot 1=e^x$. 微分しても変わらないことが, $e$ を底に使う理由である.")
    st.markdown("$a^x$ では, $a=e^{\\log a}$ より $a^h=e^{h\\log a}$. $k=h\\log a$ とおくと, $h\\to 0$ のとき $k\\to 0$ なので")
    st.latex(r"""\begin{aligned}
\lim_{h\to 0}\frac{a^h-1}{h}&=\lim_{k\to 0}\frac{e^k-1}{k}\cdot\log a\\
&=\log a
\end{aligned}""")


def _log():
    st.subheader("対数関数の導関数")
    st.latex(r"(\log x)'=\frac1x,\qquad (\log_a x)'=\frac{1}{x\log a}\qquad(x>0)")
    st.markdown("**証明** $y=\\log x$, $k=\\log(x+h)-\\log x$ とおくと $x=e^y$, $x+h=e^{y+k}$ なので")
    st.latex(r"h=e^{y+k}-e^y=e^y(e^k-1)=x(e^k-1)")
    st.markdown("$h\\to 0$ のとき $k\\to 0$ なので")
    st.latex(r"""\begin{aligned}
\lim_{h\to 0}\frac{\log(x+h)-\log x}{h}&=\lim_{k\to 0}\frac{k}{x(e^k-1)}\\
&=\frac1x\cdot\lim_{k\to 0}\frac{1}{\dfrac{e^k-1}{k}}=\frac1x
\end{aligned}""")
    st.markdown("底が $a$ のときは, 底の変換公式 $\\log_a x=\\dfrac{\\log x}{\\log a}$ の両辺を微分すればよい($\\dfrac{1}{\\log a}$ は定数).")
    st.markdown("**例**\n\n"
                "- $(x^2e^x)'=2xe^x+x^2e^x=(x^2+2x)e^x$\n"
                "- $(x\\log x)'=1\\cdot\\log x+x\\cdot\\dfrac1x=\\log x+1$\n"
                "- $(3^x)'=3^x\\log 3$")
    st.warning("$(a^x)'$ を $xa^{x-1}$ としないこと. $(x^n)'=nx^{n-1}$ は**底**が変数の関数の公式で, $a^x$ は**指数**が変数である.")


def _log_abs():
    st.subheader("$\\log|x|$ の導関数")
    st.latex(r"(\log|x|)'=\frac1x\qquad(x\neq 0)")
    st.markdown("**証明** $x>0$ のときは $\\log|x|=\\log x$ なので $\\dfrac1x$. $x<0$ のときは $\\log|x|=\\log(-x)$ で, $\\{f(ax+b)\\}'=a\\,f'(ax+b)$ から")
    st.latex(r"\{\log(-x)\}'=(-1)\cdot\frac{1}{-x}=\frac1x")
    st.markdown("**例** $(e^{4x})'=4e^{4x}$, $\\quad(\\log|5x-1|)'=\\dfrac{5}{5x-1}$")


def _practice_e():
    st.subheader("練習問題")
    st.markdown(
        "**問1** 次の関数を微分せよ. (1) $y=xe^x$　(2) $y=3^x+x^3$　(3) $y=\\log_2 x$　(4) $y=\\dfrac{\\log x}{x}$　(5) $y=e^{1-2x}$　(6) $y=\\log|4-3x|$\n\n"
        "**問2** 曲線 $y=\\log x$ 上の点で, 接線の傾きが $\\dfrac12$ になる点の座標を求めよ.")
    if st.toggle("解答・解説を表示", key="pr_ep"):
        st.markdown(
            "**答1** (1) $y'=e^x+xe^x=(x+1)e^x$. (2) $y'=3^x\\log 3+3x^2$. (3) $y'=\\dfrac{1}{x\\log 2}$. "
            "(4) $y'=\\dfrac{\\frac1x\\cdot x-\\log x\\cdot 1}{x^2}=\\dfrac{1-\\log x}{x^2}$. (5) $y'=-2e^{1-2x}$. (6) $y'=\\dfrac{-3}{4-3x}=\\dfrac{3}{3x-4}$.\n\n"
            "**答2** $y'=\\dfrac1x=\\dfrac12$ より $x=2$. 点 $(2,\\ \\log 2)$.")


def tab_exp():
    _define_e()
    _exp()
    _log()
    _log_abs()
    trace(FUNCS, "ep", "$e^x$ では, 接線の傾きがその点の高さと等しい. $2^x$, $\\log x$ と比べよう.")
    _practice_e()


# ------------------------------------------------------------
# 8. ネピアの数 e の性質
# ------------------------------------------------------------
def _as_limit():
    st.subheader("$e$ を表す極限")
    st.latex(r"\lim_{h\to 0}(1+h)^{\frac1h}=e,\qquad \lim_{x\to\pm\infty}\left(1+\frac1x\right)^x=e")
    st.markdown("**証明** $f(x)=\\log x$ の $x=1$ における微分係数は $f'(1)=1$ である. 定義の式で書くと, $\\log 1=0$ より")
    st.latex(r"\lim_{h\to 0}\frac{\log(1+h)}{h}=\lim_{h\to 0}\log(1+h)^{\frac1h}=1")
    st.markdown("$(1+h)^{\\frac1h}=e^{\\log(1+h)^{\\frac1h}}$ で, 指数の部分が $1$ に近づくので, $(1+h)^{\\frac1h}\\to e^1=e$. "
                "2番目の式は, $h=\\dfrac1x$ とおくと, $x\\to\\pm\\infty$ のとき $h\\to\\pm 0$ となることからわかる.")
    c1, c2 = st.columns([1, 2])
    with c1:
        k = st.select_slider("$n$", [1, 2, 5, 10, 50, 100, 1000, 10000, 100000], value=10, key="np_n")
        st.markdown(f"$n={k}$ のとき")
        st.markdown(f"$\\left(1+\\dfrac1n\\right)^n={(1 + 1 / k) ** k:.6f}$")
        st.markdown(f"$e$ との差は ${math.e - (1 + 1 / k) ** k:.6f}$")
    with c2:
        h = np.concatenate([np.linspace(-0.9, -1e-4, 200), np.linspace(1e-4, 2, 300)])
        fig = go.Figure()
        fig.add_trace(go.Scatter(x=h, y=(1 + h) ** (1 / h), mode="lines", line=dict(color=C1, width=3), name="y = (1+h)^(1/h)"))
        fig.add_trace(go.Scatter(x=[-0.9, 2], y=[math.e, math.e], mode="lines", line=dict(color=C4, width=1.5, dash="dash"), name="y = e"))
        fig.add_trace(go.Scatter(x=[0], y=[math.e], mode="markers", marker=dict(color="white", size=11, line=dict(color=C1, width=2)), name="h = 0(値がない)"))
        fig.add_trace(go.Scatter(x=[1 / k], y=[(1 + 1 / k) ** k], mode="markers", marker=dict(color=C2, size=11), name="h = 1/n の点"))
        layout(fig, height=400, xlab="h", ylab="y", xrange=(-0.9, 2), yrange=(1, 6))
        show(fig, key="np_fig")
    st.caption("1 に近い数を何度もかけると, 1 より大きい決まった値に近づく. (1+h) が 1 に近づくからといって, 極限値を 1 としないこと.")


def _four():
    st.subheader("$e$ に関する極限のまとめ")
    st.latex(r"""\begin{aligned}
&\lim_{h\to 0}\frac{e^h-1}{h}=1,&&\lim_{h\to 0}\frac{\log(1+h)}{h}=1\\
&\lim_{h\to 0}(1+h)^{\frac1h}=e,&&\lim_{x\to\pm\infty}\left(1+\frac1x\right)^x=e
\end{aligned}""")
    st.markdown("計算では, $h$ にあたる部分をそろえる.")
    with st.container(border=True):
        st.markdown("**例1**")
        st.latex(r"\lim_{h\to 0}(1+3h)^{\frac1h}=\lim_{h\to 0}\left\{(1+3h)^{\frac{1}{3h}}\right\}^3=e^3")
    with st.container(border=True):
        st.markdown("**例2** $t=-\\dfrac x2$ とおくと, $x\\to\\infty$ のとき $t\\to-\\infty$ で")
        st.latex(r"\lim_{x\to\infty}\left(1-\frac2x\right)^x=\lim_{t\to-\infty}\left\{\left(1+\frac1t\right)^t\right\}^{-2}=e^{-2}")
    with st.container(border=True):
        st.markdown("**例3**")
        st.latex(r"\lim_{h\to 0}\frac{e^{2h}-1}{h}=\lim_{h\to 0}2\cdot\frac{e^{2h}-1}{2h}=2")


def _interest():
    st.subheader("例: 利息のつく回数を増やすと")
    st.markdown("元金 $1$ を年利 $r$ の複利で $1$ 年預ける. 1年を $n$ 回に分け, 1回ごとに $\\dfrac rn$ の利息をつけると, 1年後には $\\left(1+\\dfrac rn\\right)^n$ になる. "
                "$n$ を限りなく大きくすると $e^r$ に近づく. 回数を増やしても, 際限なく増えるわけではない.")
    c1, c2 = st.columns([1, 2])
    with c1:
        r = st.slider("年利 $r$", 0.1, 1.0, 1.0, 0.1, key="np_r")
        st.markdown("\n".join(["| 回数 $n$ | 1年後 |", "|---|---|"] + [f"| {nm} | ${(1 + r / n) ** n:.5f}$ |" for nm, n in
                              (("$1$ (年1回)", 1), ("$2$ (半年ごと)", 2), ("$12$ (毎月)", 12), ("$365$ (毎日)", 365))] + [f"| 極限 $e^r$ | ${math.exp(r):.5f}$ |"]))
    with c2:
        n = np.arange(1, 41)
        fig = go.Figure()
        fig.add_trace(go.Scatter(x=n, y=(1 + r / n) ** n, mode="markers", marker=dict(color=C3, size=7), name="(1+r/n)^n"))
        fig.add_trace(go.Scatter(x=[1, 40], y=[math.exp(r)] * 2, mode="lines", line=dict(color=C4, dash="dash"), name="e^r"))
        layout(fig, height=320, xlab="回数 n", ylab="1年後の金額")
        show(fig, key="np_r_fig")


def _practice_n():
    st.subheader("練習問題")
    st.markdown(
        "次の極限値を求めよ.\n\n"
        "**問1** (1) $\\displaystyle\\lim_{h\\to 0}(1+2h)^{\\frac1h}$　(2) $\\displaystyle\\lim_{x\\to\\infty}\\left(1-\\dfrac1x\\right)^x$\n\n"
        "**問2** (1) $\\displaystyle\\lim_{h\\to 0}\\dfrac{\\log(1+3h)}{h}$　(2) $\\displaystyle\\lim_{h\\to 0}\\dfrac{e^{h}-e^{-h}}{h}$")
    if st.toggle("解答・解説を表示", key="pr_np"):
        st.markdown(
            "**答1** (1) $\\left\\{(1+2h)^{\\frac{1}{2h}}\\right\\}^2\\to e^2$. "
            "(2) $t=-x$ とおくと $\\left\\{\\left(1+\\dfrac1t\\right)^t\\right\\}^{-1}\\to e^{-1}=\\dfrac1e$.\n\n"
            "**答2** (1) $3\\cdot\\dfrac{\\log(1+3h)}{3h}\\to 3$. "
            "(2) $\\dfrac{e^h-1}{h}+\\dfrac{e^{-h}-1}{-h}\\to 1+1=2$.")


def tab_napier():
    _as_limit()
    _four()
    _interest()
    _practice_n()
