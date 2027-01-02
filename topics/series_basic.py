"""数学IIIA 1章 1節 1. 多項式による近似(1), 2. 多項式による近似(2), 3. 数列の極限, 4. 級数"""
from math import factorial

import numpy as np
import plotly.graph_objects as go
import streamlit as st

from common import C1, C3, C4, GRAY, layout, show
from topics.int_basic import _dot, _line
from topics.practice import answer

PI = float(np.pi)


def clip(y, lo, hi):
    """図の外へ大きくはみ出す値をおさえる"""
    h = hi - lo
    return np.clip(y, lo - h, hi + h)


# ------------------------------------------------------------
# 1. 多項式による近似(1)
# ------------------------------------------------------------
# 名前 → (f, f', f'', 左端, 右端, a の範囲, a の最初の値)
AP1 = {
    "$\\dfrac1x$": (lambda x: 1 / x, lambda x: -1 / x ** 2, lambda x: 2 / x ** 3, 0.2, 4.0, (0.5, 3.0), 1.0),
    "$e^x$": (np.exp, np.exp, np.exp, -2.5, 2.5, (-1.5, 1.5), 0.0),
    "$\\sin x$": (np.sin, np.cos, lambda x: -np.sin(x), -4.0, 4.0, (-3.0, 3.0), 1.0),
    "$\\log x$": (np.log, lambda x: 1 / x, lambda x: -1 / x ** 2, 0.1, 5.0, (0.5, 4.0), 1.0),
}


def _a1_linear():
    st.subheader("1次式による近似")
    st.markdown("$f(x)$ は $a$ を含む区間で微分可能とする. 曲線 $y=f(x)$ の点 $(a,\\ f(a))$ の近くでは, 曲線と接線はほとんど重なる. したがって, $x$ が $a$ に十分近いとき")
    st.latex(r"f(x)\fallingdotseq f(a)+f'(a)(x-a)")
    st.markdown("右辺を, $f(x)$ の $x=a$ における**1次近似式**という. 左辺と右辺の差を $\\varepsilon_1$ とおくと, 微分係数の定義から")
    st.latex(r"f(x)=f(a)+f'(a)(x-a)+\varepsilon_1,\qquad\lim_{x\to a}\frac{\varepsilon_1}{x-a}=0")
    st.markdown("つまり, 誤差 $\\varepsilon_1$ は, $x-a$ に比べてずっと速く $0$ に近づく.")


def _a1_quad():
    st.subheader("2次式による近似")
    st.markdown("$f(x)$ が2回微分可能で $f''(x)$ が連続のときは, 次の2次式を使うと, 近似がさらによくなる.")
    st.latex(r"f(x)=f(a)+f'(a)(x-a)+\frac{f''(a)}{2}(x-a)^2+\varepsilon_2,\qquad\lim_{x\to a}\frac{\varepsilon_2}{(x-a)^2}=0")
    st.markdown("右辺から $\\varepsilon_2$ を除いた式を, $x=a$ における**2次近似式**という. この2次式は, $x=a$ での値, 微分係数, 第2次微分係数が, すべて $f(x)$ と一致する.")
    name = st.radio("関数 $f(x)$", list(AP1), horizontal=True, key="t1_f")
    f, d, dd, lo, hi, ar, a0 = AP1[name]
    c1, c2 = st.columns(2)
    with c1:
        a = st.slider("$a$", ar[0], ar[1], a0, 0.1, key=f"t1_a_{name}")
    with c2:
        h = st.select_slider("$x-a$", [-0.4, -0.2, -0.1, -0.05, 0.05, 0.1, 0.2, 0.4], value=0.4, key="t1_h")
    x = np.linspace(lo, hi, 500)
    y = f(x)
    yl = (max(float(y.min()), float(f(a)) - 5) - 0.5, min(float(y.max()), float(f(a)) + 5) + 0.5)
    p1 = lambda t: f(a) + d(a) * (t - a)                     # noqa: E731
    p2 = lambda t: p1(t) + dd(a) / 2 * (t - a) ** 2          # noqa: E731
    fig = go.Figure()
    fig.add_trace(_line(x, y, "y = f(x)", C1, 4))
    fig.add_trace(_line(x, clip(p1(x), *yl), "1次近似式", C3, 2, "dash"))
    fig.add_trace(_line(x, clip(p2(x), *yl), "2次近似式", C4, 2))
    fig.add_trace(_dot(a, float(f(a))))
    fig.add_trace(_line([a + h, a + h], list(yl), None, GRAY, 1, "dot"))
    layout(fig, height=400, xlab="x", ylab="y", yrange=yl)
    show(fig, key="t1_fig")
    t = a + h
    e1, e2 = float(f(t) - p1(t)), float(f(t) - p2(t))
    st.markdown(f"| $x={t:.2f}$ | 値 | 誤差 $\\varepsilon$ | 誤差の割合 |\n|:-:|:-:|:-:|:-:|\n| $f(x)$ | ${float(f(t)):.6f}$ | | |\n"
                f"| 1次近似式 | ${float(p1(t)):.6f}$ | ${e1 + 0.0:.6f}$ | $\\varepsilon_1/(x-a)={e1 / h + 0.0:.4f}$ |\n| 2次近似式 | ${float(p2(t)):.6f}$ | ${e2 + 0.0:.6f}$ | $\\varepsilon_2/(x-a)^2={e2 / h ** 2 + 0.0:.4f}$ |")
    st.caption("x − a を 0 に近づけると, 誤差だけでなく, 誤差の割合も 0 に近づく.")


def _a1_example():
    st.subheader("近似値を求める")
    with st.container(border=True):
        st.markdown("**例1** $f(x)=\\sqrt{4+x}$ の $x=0$ における近似式. $f'(x)=\\dfrac{1}{2\\sqrt{4+x}}$, $f''(x)=-\\dfrac{1}{4\\sqrt{(4+x)^3}}$ より $f(0)=2$, $f'(0)=\\dfrac14$, $f''(0)=-\\dfrac{1}{32}$ なので")
        st.latex(r"\sqrt{4+x}\fallingdotseq 2+\frac14x,\qquad\sqrt{4+x}\fallingdotseq 2+\frac14x-\frac{1}{64}x^2")
        st.markdown("$x=0.1$ を代入すると, $\\sqrt{4.1}$ の近似値は, 1次近似式で $2.025$, 2次近似式で $2.02484\\cdots$. 正しい値は $2.0248456\\cdots$ である.")
    st.warning("2次の項の係数は $f''(a)$ ではなく $\\dfrac{f''(a)}{2}$ である. また, $a\\neq 0$ のときは $x$ ではなく $(x-a)$ の式になる.")


def _a1_practice():
    st.subheader("練習問題")
    st.markdown(
        "**問1** 次の関数の, ( ) 内の点における1次近似式と2次近似式を求めよ.\n\n"
        "(1) $e^{3x}$ $(x=0)$　(2) $\\dfrac1x$ $(x=1)$　(3) $\\tan x$ $\\left(x=\\dfrac{\\pi}{4}\\right)$\n\n"
        "**問2** $f(x)=\\dfrac{1}{\\sqrt{1+x}}$ の $x=0$ における2次近似式を求め, $\\dfrac{1}{\\sqrt{1.1}}$ の近似値を求めよ.")
    if answer("pr_t1"):
        st.markdown(
            "**答1** 1次近似式は, それぞれの2次近似式から2次の項を除いたもの.\n\n"
            "(1) $1+3x+\\dfrac92x^2$. (2) $f'(1)=-1$, $f''(1)=2$ より $1-(x-1)+(x-1)^2$. (3) $f'(x)=\\dfrac{1}{\\cos^2x}$, $f''(x)=\\dfrac{2\\sin x}{\\cos^3x}$ より $f'\\left(\\dfrac{\\pi}{4}\\right)=2$, $f''\\left(\\dfrac{\\pi}{4}\\right)=4$. "
            "$1+2\\left(x-\\dfrac{\\pi}{4}\\right)+2\\left(x-\\dfrac{\\pi}{4}\\right)^2$.\n\n"
            "**答2** $f'(0)=-\\dfrac12$, $f''(0)=\\dfrac34$ より $1-\\dfrac12x+\\dfrac38x^2$. $x=0.1$ を代入して $1-0.05+0.00375=0.95375$. (正しい値は $0.95346\\cdots$)")


def tab_approx1():
    _a1_linear()
    _a1_quad()
    _a1_example()
    _a1_practice()


# ------------------------------------------------------------
# 2. 多項式による近似(2)
# ------------------------------------------------------------
# 名前 → (f, x^k の係数, 左端, 右端, 下端, 上端)
MAC = {
    "$\\sin x$": (np.sin, lambda k: [0, 1, 0, -1][k % 4] / factorial(k), -10.0, 10.0, -3.0, 3.0),
    "$\\cos x$": (np.cos, lambda k: [1, 0, -1, 0][k % 4] / factorial(k), -10.0, 10.0, -3.0, 3.0),
    "$e^x$": (np.exp, lambda k: 1 / factorial(k), -5.0, 3.0, -4.0, 15.0),
    "$\\log(1+x)$": (np.log1p, lambda k: 0 if k == 0 else (-1) ** (k - 1) / k, -0.95, 3.0, -3.0, 3.0),
    "$\\dfrac{1}{1-x}$": (lambda x: 1 / (1 - x), lambda k: 1.0, -3.0, 0.95, -3.0, 8.0),
    "$\\dfrac{1}{1+x^2}$": (lambda x: 1 / (1 + x * x), lambda k: [1, 0, -1, 0][k % 4], -3.0, 3.0, -2.0, 3.0),
}


def taylor_figure(key, n):
    """マクローリン級数の n 次までの和と, もとの関数を重ねた図"""
    name = st.radio("関数 $f(x)$", list(MAC), horizontal=True, key=f"{key}_f")
    f, c, lo, hi, y0, y1 = MAC[name]
    k = st.slider("次数 $n$", 0, n, 3, key=f"{key}_n")
    w = 0.0 if hi < 1 or lo > -1 else 0.05 * (hi - lo)
    x, u = np.linspace(lo, hi, 800), np.linspace(-max(-lo, hi), max(-lo, hi), 1200)
    P = lambda t: sum(c(j) * t ** j for j in range(k + 1)) + 0.0 * t                                                # noqa: E731
    fig = go.Figure()
    fig.add_trace(_line(x, clip(f(x), y0, y1), "y = f(x)", C1, 4))
    fig.add_trace(_line(u, clip(P(u), y0, y1), f"{k}次までの式", C4, 2.5))
    layout(fig, height=400, xlab="x", ylab="y", xrange=(u[0] - w, u[-1] + w), yrange=(y0, y1))
    return name, k, fig, f, P


def _a2_formula():
    st.subheader("$n$ 次式による近似")
    st.markdown("$f(x)$ が $a$ を含む区間で何回でも微分可能とする. 1次, 2次の場合と同じ考え方をくり返すと, すべての自然数 $n$ について次の式が成り立つ.")
    st.latex(r"""\begin{aligned}
f(x)&=f(a)+f'(a)(x-a)\\
&\quad+\frac{f''(a)}{2!}(x-a)^2+\cdots\\
&\quad+\frac{f^{(n)}(a)}{n!}(x-a)^n+\varepsilon_n,\\
&\qquad\lim_{x\to a}\frac{\varepsilon_n}{(x-a)^n}=0
\end{aligned}""")
    st.markdown("右辺から $\\varepsilon_n$ を除いた式を, $x=a$ における $n$ 次**近似式**という.")
    st.markdown("**ランダウの記号** $\\displaystyle\\lim_{x\\to a}\\varepsilon=0$ で, さらに $\\displaystyle\\lim_{x\\to a}\\dfrac{\\varepsilon}{(x-a)^n}=0$ となる関数をまとめて $o\\left((x-a)^n\\right)$ と表す. 上の $\\varepsilon_n$ は $o\\left((x-a)^n\\right)$ と書ける.")
    st.markdown("$x=0$ の近くでの, 代表的な関数の近似は次のようになる.")
    st.latex(r"""\begin{aligned}
&e^x=1+x+\frac{1}{2!}x^2+\cdots+\frac{1}{n!}x^n+o(x^n)\\
&\sin x=x-\frac{1}{3!}x^3+\frac{1}{5!}x^5-\cdots\\
&\qquad+\frac{(-1)^n}{(2n+1)!}x^{2n+1}+o(x^{2n+1})\\
&\cos x=1-\frac{1}{2!}x^2+\frac{1}{4!}x^4-\cdots\\
&\qquad+\frac{(-1)^n}{(2n)!}x^{2n}+o(x^{2n})\\
&\log(1+x)=x-\frac12x^2+\frac13x^3-\cdots\\
&\qquad+\frac{(-1)^{n-1}}{n}x^n+o(x^n)
\end{aligned}""")
    st.subheader("次数を上げて近づける")
    name, k, fig, f, P = taylor_figure("t2", 15)
    show(fig, key="t2_fig")
    st.caption("三角関数や指数関数では, 次数を上げるほど, 広い範囲で近似がよくなる. log(1 + x) や 1/(1 − x) では, |x| が 1 より大きいところは, 次数を上げてもよくならない(理由は「5. べき級数とマクローリン展開」).")
    with st.container(border=True):
        st.markdown("**例1** $f(x)=\\sqrt{1+x}$ の $x=0$ における3次近似式. $f'(0)=\\dfrac12$, $f''(0)=-\\dfrac14$, $f'''(0)=\\dfrac38$ なので")
        st.latex(r"\sqrt{1+x}=1+\frac12x-\frac18x^2+\frac{1}{16}x^3+o(x^3)")


def _a2_extreme():
    st.subheader("極値をとるための十分条件")
    st.markdown("$f'(a)=0$ のとき, 2次近似から, $a$ に近い $x$ $(x\\neq a)$ について")
    st.latex(r"f(x)-f(a)=\left\{\frac{f''(a)}{2}+\frac{o\left((x-a)^2\right)}{(x-a)^2}\right\}(x-a)^2")
    st.markdown("$x\\to a$ のとき { } の中は $\\dfrac{f''(a)}{2}$ に近づくので, $f''(a)\\neq 0$ ならば, $a$ の近くで右辺の符号は $f''(a)$ の符号と同じになる.")
    st.info("$f'(a)=0$ のとき, $f''(a)>0$ ならば $x=a$ で**極小**, $f''(a)<0$ ならば $x=a$ で**極大**. ($f''(a)=0$ のときは, この方法では判定できない)")
    with st.container(border=True):
        st.markdown("**例2** $f(x)=x-2\\log x$ $(x>0)$. $f'(x)=1-\\dfrac2x=0$ より $x=2$. $f''(x)=\\dfrac{2}{x^2}$, $f''(2)=\\dfrac12>0$ なので, $x=2$ で極小値 $2-2\\log 2$ をとる.")


def _a2_practice():
    st.subheader("練習問題")
    st.markdown(
        "**問1** 次の関数の $x=0$ における3次近似式を求めよ. (1) $e^{-2x}$　(2) $\\dfrac{1}{(1-x)^2}$\n\n"
        "**問2** $e^x$ の3次近似式を用いて, $e^{0.1}$ の近似値を小数第4位まで求めよ.\n\n"
        "**問3** $f(x)=x^2e^{-x}$ の極値を, 第2次導関数を用いて調べよ.")
    if answer("pr_t2"):
        st.markdown(
            "**答1** (1) $f^{(k)}(0)=(-2)^k$ より $1-2x+2x^2-\\dfrac43x^3$. (2) $f'(0)=2$, $f''(0)=6$, $f'''(0)=24$ より $1+2x+3x^2+4x^3$.\n\n"
            "**答2** $1+0.1+0.005+0.000166\\cdots=1.10516\\cdots$. よって $1.1052$.\n\n"
            "**答3** $f'(x)=(2x-x^2)e^{-x}=0$ より $x=0,\\ 2$. $f''(x)=(x^2-4x+2)e^{-x}$. $f''(0)=2>0$ より $x=0$ で極小値 $0$. $f''(2)=-2e^{-2}<0$ より $x=2$ で極大値 $4e^{-2}$.")


def tab_approx2():
    _a2_formula()
    _a2_extreme()
    _a2_practice()


# ------------------------------------------------------------
# 3. 数列の極限
# ------------------------------------------------------------
# 名前 → (a_n, 極限値または None, 説明)
SEQ = {
    "$\\dfrac{2n+1}{n+3}$": (lambda n: (2 * n + 1) / (n + 3), 2.0, "$2$ に収束する."),
    "$\\sqrt{n^2+3n}-n$": (lambda n: np.sqrt(n * n + 3 * n) - n, 1.5, "$\\dfrac32$ に収束する."),
    "$1+\\dfrac{(-1)^n}{n}$": (lambda n: 1 + (-1.0) ** n / n, 1.0, "振れながら $1$ に収束する."),
    "$\\dfrac{n^2}{n+10}$": (lambda n: n * n / (n + 10), None, "$\\infty$ に発散する."),
    "$(-1)^n$": (lambda n: (-1.0) ** n, None, "振動する(発散する)."),
}


def _dots(x, y, name, color=C1):
    return go.Scatter(x=x, y=y, mode="markers", marker=dict(color=color, size=7), name=name, showlegend=True)


def _sq_def():
    st.subheader("数列の収束と発散")
    st.markdown("無限数列 $\\{a_n\\}$ で, $n$ を限りなく大きくするとき, $a_n$ が一定の値 $\\alpha$ に限りなく近づくならば, $\\{a_n\\}$ は $\\alpha$ に**収束する**といい, $\\alpha$ を**極限値**という.")
    st.latex(r"\lim_{n\to\infty}a_n=\alpha\quad\text{または}\quad a_n\to\alpha\ (n\to\infty)")
    st.markdown("収束しないとき**発散する**という. 発散には, $\\infty$ に発散する場合, $-\\infty$ に発散する場合, どれでもない場合(**振動する**という)がある.")
    name = st.radio("数列 $a_n$", list(SEQ), horizontal=True, key="sq_f")
    f, L, msg = SEQ[name]
    N = st.select_slider("$n$ の範囲", [10, 20, 50, 100], value=20, key="sq_N")
    n = np.arange(1, N + 1, dtype=float)
    fig = go.Figure()
    fig.add_trace(_dots(n, f(n), "a_n"))
    if L is not None:
        fig.add_trace(_line([0, N + 1], [L, L], "極限値", C4, 2, "dash"))
    layout(fig, height=340, xlab="n", ylab="a_n")
    show(fig, key="sq_fig1")
    st.markdown(f"$a_{{{N}}}={float(f(np.float64(N))):.5f}$. この数列は" + msg)


def _sq_rules():
    st.subheader("極限値の計算")
    st.markdown("$\\{a_n\\}$, $\\{b_n\\}$ が**どちらも収束する**とき, 和・差・定数倍・積の極限値は, それぞれの極限値の和・差・定数倍・積になる. 商についても, 分母の極限値が $0$ でなければ同じである.")
    with st.container(border=True):
        st.markdown("**例1** 分数の形では, 分母と分子を, 分母の最も次数の高い項で割る.")
        st.latex(r"\lim_{n\to\infty}\frac{4n^2-n}{3n^2+5}=\lim_{n\to\infty}\frac{4-\dfrac1n}{3+\dfrac{5}{n^2}}=\frac43")
    with st.container(border=True):
        st.markdown("**例2** 根号の差は, 分子を有理化する.")
        st.latex(r"""\begin{aligned}
&\lim_{n\to\infty}(\sqrt{n^2+3n}-n)\\
&=\lim_{n\to\infty}\frac{(n^2+3n)-n^2}{\sqrt{n^2+3n}+n}\\
&=\lim_{n\to\infty}\frac{3}{\sqrt{1+\dfrac3n}+1}=\frac32
\end{aligned}""")
    st.warning("$\\infty-\\infty$ や $\\dfrac{\\infty}{\\infty}$ の形のままでは, 極限値は決まらない. 式を変形してから考える.")


def _sq_geometric():
    st.subheader("等比数列 $\\{r^n\\}$ の極限")
    st.markdown("| $r$ の範囲 | 極限 |\n|:-:|:-:|\n| $r>1$ | $\\infty$ に発散 |\n| $r=1$ | $1$ に収束 |\n| $-1<r<1$ | $0$ に収束 |\n| $r\\leqq -1$ | 振動(発散) |")
    r = st.slider("$r$", -1.3, 1.3, 0.8, 0.05, key="sq_r")
    n = np.arange(1, 21, dtype=float)
    fig = go.Figure()
    fig.add_trace(_line(n, np.power(r, n) if abs(r) > 1e-9 else 0 * n, None, GRAY, 1, "dot"))
    fig.add_trace(_dots(n, np.power(r, n) if abs(r) > 1e-9 else 0 * n, "rⁿ"))
    layout(fig, height=320, xlab="n", ylab="rⁿ")
    show(fig, key="sq_fig2")
    k = "$\\infty$ に発散する." if r > 1 + 1e-9 else "$1$ に収束する." if abs(r - 1) < 1e-9 else "$0$ に収束する." if r > -1 + 1e-9 else "振動する."
    st.markdown(f"$r={r + 0.0:.2f}$ のとき, 数列 $\\{{r^n\\}}$ は{k}")
    with st.container(border=True):
        st.markdown("**例3** いくつかの等比数列が混ざっているときは, $|r|$ の最も大きいもので割る.")
        st.latex(r"\lim_{n\to\infty}\frac{2^n-3^n}{3^n+1}=\lim_{n\to\infty}\frac{\left(\dfrac23\right)^n-1}{1+\left(\dfrac13\right)^n}=-1")


def _sq_practice():
    st.subheader("練習問題")
    st.markdown(
        "次の数列の収束・発散を調べ, 収束するときは極限値を求めよ.\n\n"
        "**問1** (1) $\\dfrac{5n-2}{2n+7}$　(2) $\\dfrac{3n+1}{n^2+2}$　(3) $\\dfrac{n^3+1}{2n^2+n}$\n\n"
        "**問2** (1) $\\sqrt{n+2}-\\sqrt n$　(2) $\\sqrt{n^2+n}-\\sqrt{n^2-n}$\n\n"
        "**問3** (1) $\\left(-\\dfrac{2}{\\sqrt5}\\right)^n$　(2) $\\dfrac{4^{n+1}+3^n}{4^n-2^n}$")
    if answer("pr_sq"):
        st.markdown(
            "**答1** (1) $\\dfrac52$ に収束. (2) $\\dfrac{\\frac3n+\\frac{1}{n^2}}{1+\\frac{2}{n^2}}\\to 0$. $0$ に収束. (3) $\\dfrac{n+\\frac{1}{n^2}}{2+\\frac1n}\\to\\infty$. $\\infty$ に発散.\n\n"
            "**答2** (1) $\\dfrac{2}{\\sqrt{n+2}+\\sqrt n}\\to 0$. (2) $\\dfrac{2n}{\\sqrt{n^2+n}+\\sqrt{n^2-n}}=\\dfrac{2}{\\sqrt{1+\\frac1n}+\\sqrt{1-\\frac1n}}\\to 1$.\n\n"
            "**答3** (1) $\\left|-\\dfrac{2}{\\sqrt5}\\right|<1$ より $0$ に収束. (2) $4^n$ で割ると $\\dfrac{4+\\left(\\frac34\\right)^n}{1-\\left(\\frac12\\right)^n}\\to 4$.")


def tab_sequence():
    _sq_def()
    _sq_rules()
    _sq_geometric()
    _sq_practice()


# ------------------------------------------------------------
# 4. 級数
# ------------------------------------------------------------
# 名前 → (a_n, 和または None, 説明)
SER = {
    "$\\displaystyle\\sum\\dfrac{1}{n(n+1)}$": (lambda n: 1 / (n * (n + 1)), 1.0, "$1$ に収束する."),
    "$\\displaystyle\\sum\\dfrac1n$": (lambda n: 1 / n, None, "$\\infty$ に発散する. 増え方はとてもゆっくりである."),
    "$\\displaystyle\\sum\\dfrac{n}{n+1}$": (lambda n: n / (n + 1), None, "$\\infty$ に発散する. $a_n\\to 1$ で, $0$ に近づかない."),
    "$\\displaystyle\\sum(-1)^{n-1}$": (lambda n: (-1.0) ** (n - 1), None, "部分和が $1$ と $0$ をくり返すので発散する."),
}


def _bar(x, y, name, color):
    return go.Bar(x=x, y=y, marker=dict(color=color), opacity=0.45, name=name, showlegend=True)


def _sr_def():
    st.subheader("級数の和")
    st.markdown("無限数列 $\\{a_n\\}$ の各項を + で結んだ式 $\\displaystyle a_1+a_2+\\cdots+a_n+\\cdots=\\sum_{n=1}^\\infty a_n$ を**級数**(無限級数)という. 初項から第 $n$ 項までの和")
    st.latex(r"S_n=a_1+a_2+\cdots+a_n")
    st.markdown("を**部分和**という. 部分和の数列 $\\{S_n\\}$ が $S$ に収束するとき, 級数は**収束する**といい, $S$ を級数の**和**という. $\\{S_n\\}$ が発散するとき, 級数は**発散する**という.")
    name = st.radio("級数", list(SER), horizontal=True, key="sr_f")
    f, S, msg = SER[name]
    N = st.select_slider("項の数 $n$", [5, 10, 20, 50, 100], value=10, key="sr_N")
    n = np.arange(1, N + 1, dtype=float)
    a = f(n)
    fig = go.Figure()
    fig.add_trace(_bar(n, a, "a_n", C3))
    fig.add_trace(_dots(n, np.cumsum(a), "部分和 S_n"))
    if S is not None:
        fig.add_trace(_line([0, N + 1], [S, S], "和", C4, 2, "dash"))
    layout(fig, height=340, xlab="n", ylab="")
    show(fig, key="sr_fig1")
    st.markdown(f"$S_{{{N}}}={float(np.sum(a)) + 0.0:.5f}$. この級数は" + msg)
    with st.container(border=True):
        st.markdown("**例1** 部分分数に分解すると, 途中の項が打ち消し合う.")
        st.latex(r"""\begin{aligned}
S_n&=\sum_{k=1}^n\frac{1}{(2k-1)(2k+1)}\\
&=\frac12\sum_{k=1}^n\left(\frac{1}{2k-1}-\frac{1}{2k+1}\right)\\
&=\frac12\left(1-\frac{1}{2n+1}\right)\to\frac12
\end{aligned}""")


def _sr_cond():
    st.subheader("級数が発散するための十分条件")
    st.markdown("級数が $S$ に収束するとき, $a_n=S_n-S_{n-1}\\to S-S=0$. したがって, 級数が収束すれば $\\displaystyle\\lim_{n\\to\\infty}a_n=0$ である. 対偶をとると")
    st.info("$\\displaystyle\\lim_{n\\to\\infty}a_n=0$ でなければ, 級数 $\\displaystyle\\sum_{n=1}^\\infty a_n$ は発散する.")
    st.warning("**逆は成り立たない**. $a_n\\to 0$ であっても, 級数が収束するとは限らない. 代表的な例が, 調和級数 $\\displaystyle\\sum_{n=1}^\\infty\\dfrac1n$ である.")
    with st.expander("調和級数が発散する理由"):
        st.markdown("$2$ 個, $4$ 個, $8$ 個, $\\cdots$ とまとめると, どのまとまりも $\\dfrac12$ より大きい.")
        st.latex(r"1+\frac12+\underbrace{\frac13+\frac14}_{>\frac12}+\underbrace{\frac15+\cdots+\frac18}_{>\frac12}+\underbrace{\frac19+\cdots+\frac{1}{16}}_{>\frac12}+\cdots")
        st.markdown("まとまりは限りなくあるので, 部分和はいくらでも大きくなる.")


def _sr_geometric():
    st.subheader("等比級数")
    st.markdown("初項 $a$ $(a\\neq 0)$, 公比 $r$ の等比級数は, $|r|<1$ のときに限り収束し, その和は")
    st.latex(r"a+ar+ar^2+\cdots+ar^{n-1}+\cdots=\frac{a}{1-r}\qquad(|r|<1)")
    st.markdown("**理由** $r\\neq 1$ のとき $S_n=\\dfrac{a(1-r^n)}{1-r}$ で, $|r|<1$ ならば $r^n\\to 0$. $|r|\\geqq 1$ のときは $ar^{n-1}$ が $0$ に収束しないので発散する.")
    r = st.slider("公比 $r$ (初項は $1$)", -1.1, 1.1, 0.5, 0.05, key="sr_r")
    n = np.arange(1, 21, dtype=float)
    a = np.array([r ** k for k in range(20)])
    fig = go.Figure()
    fig.add_trace(_bar(n, a, "項", C3))
    fig.add_trace(_dots(n, np.cumsum(a), "部分和"))
    if abs(r) < 1 - 1e-9:
        fig.add_trace(_line([0, 21], [1 / (1 - r)] * 2, "和", C4, 2, "dash"))
    layout(fig, height=320, xlab="n", ylab="")
    show(fig, key="sr_fig2")
    st.markdown(f"$r={r + 0.0:.2f}$: " + (f"収束し, 和は $\\dfrac{{1}}{{1-r}}={1 / (1 - r):.4f}$." if abs(r) < 1 - 1e-9 else "発散する."))
    with st.container(border=True):
        st.markdown("**例2** 循環小数 $0.363636\\cdots$ は, 初項 $0.36$, 公比 $0.01$ の等比級数なので")
        st.latex(r"0.36+0.0036+\cdots=\frac{0.36}{1-0.01}=\frac{36}{99}=\frac{4}{11}")


def _sr_practice():
    st.subheader("練習問題")
    st.markdown(
        "**問1** 次の級数の収束・発散を調べ, 収束するときは和を求めよ.\n\n"
        "(1) $\\displaystyle\\sum_{n=1}^\\infty\\dfrac{1}{n(n+2)}$　(2) $\\displaystyle\\sum_{n=1}^\\infty\\dfrac{3n}{2n+1}$　(3) $\\displaystyle\\sum_{n=1}^\\infty(\\sqrt{n+1}-\\sqrt n)$\n\n"
        "**問2** 次の等比級数の収束・発散を調べ, 収束するときは和を求めよ.\n\n"
        "(1) $2-\\dfrac43+\\dfrac89-\\cdots$　(2) $1+\\sqrt2+2+\\cdots$\n\n"
        "**問3** 高さ $1$ m から落としたボールが, 床ではね返るたびに, 直前の高さの $\\dfrac34$ の高さまで上がる. ボールが動く距離の合計を求めよ.")
    if answer("pr_sr"):
        st.markdown(
            "**答1** (1) $\\dfrac{1}{k(k+2)}=\\dfrac12\\left(\\dfrac1k-\\dfrac{1}{k+2}\\right)$ より $S_n=\\dfrac12\\left(1+\\dfrac12-\\dfrac{1}{n+1}-\\dfrac{1}{n+2}\\right)\\to\\dfrac34$. (2) $a_n\\to\\dfrac32\\neq 0$ なので発散. (3) $S_n=\\sqrt{n+1}-1\\to\\infty$ なので発散($a_n\\to 0$ だが収束しない例).\n\n"
            "**答2** (1) 公比 $-\\dfrac23$ なので収束し, 和は $\\dfrac{2}{1+\\frac23}=\\dfrac65$. (2) 公比 $\\sqrt2>1$ なので発散.\n\n"
            "**答3** 落ちる距離 $1$ のあと, 上がって落ちる距離は $2\\cdot\\dfrac34,\\ 2\\cdot\\left(\\dfrac34\\right)^2,\\ \\cdots$. $1+\\dfrac{2\\cdot\\frac34}{1-\\frac34}=1+6=7$ (m).")


def tab_series():
    _sr_def()
    _sr_cond()
    _sr_geometric()
    _sr_practice()
