"""数学IIA 2章 2節 1. 高次導関数, 2. 曲線の凹凸, 3. いろいろな関数のグラフ"""
import math
import re

import numpy as np
import plotly.graph_objects as go
import streamlit as st

from common import C1, C2, C3, C4, GRAY, layout, show
from topics.appl_extrema import _runs

E = math.e


# 曲がった矢印: (増加, 下に凸) → (app.py の CSS のクラス, 読み上げ用の説明)
ARROWS = {(False, True): ("lb", "減少, 下に凸"), (True, False): ("lt", "増加, 上に凸"), (True, True): ("rb", "増加, 下に凸"), (False, False): ("rt", "減少, 上に凸")}


def curve_table(xs, s1, s2, vals, left=True, right=True):
    """凹凸まで入れた増減表(Markdown)。xs: 区切りの x, s1, s2: 区間ごとの f', f'' の符号, vals: [(f', f'', f の値), ...](TeX)
    KaTeX では曲がった矢印がかけないので, 表は HTML にし, 矢印は CSS の図でかく。表示は show_table で行う"""
    rows = [[], [], [], []]
    k = 0

    def gap():
        nonlocal k
        up, cup = s1[k] > 0, s2[k] > 0
        c, t = ARROWS[up, cup]
        for r, v in zip(rows, (r"$\cdots$", "$+$" if up else "$-$", "$+$" if cup else "$-$", f'<span class="cv {c}" role="img" aria-label="{t}" title="{t}"></span>')):
            r.append(v)
        k += 1
    if left:
        gap()
    for i, x in enumerate(xs):
        for r, v in zip(rows, (x, *vals[i])):
            r.append("$" + re.sub(r"^(-?)\\frac", r"\1\\dfrac", v) + "$")
        if i < len(xs) - 1 or right:
            gap()
    lines = [f"| ${h}$ | " + " | ".join(r) + " |" for h, r in zip(("x", "f'(x)", "f''(x)", "f(x)"), rows)]
    return "\n".join([lines[0], "|" + ":-:|" * (len(rows[0]) + 1), *lines[1:]])


def show_table(t):
    st.markdown(t, unsafe_allow_html=True)


TABLE_NOTE = "曲がった矢印は, 増減と凹凸をまとめて表している."


def _line(x, y, name=None, color=C1, width=3, dash="solid"):
    return go.Scatter(x=x, y=y, mode="lines", line=dict(color=color, width=width, dash=dash), name=name, showlegend=name is not None)


def _dots(pts, name, color):
    return go.Scatter(x=[p[0] for p in pts], y=[p[1] for p in pts], mode="markers", marker=dict(color=color, size=12), name=name)


# ------------------------------------------------------------
# 1. 高次導関数
# ------------------------------------------------------------
def _sin_n(n):
    return ("\\sin x", "\\cos x", "-\\sin x", "-\\cos x")[n % 4]


def _quart(x, n):
    c = math.perm(4, n) if n <= 4 else 0
    return c * x ** max(4 - n, 0) + 0.0 * x


# 名前 → (第 n 次導関数 (x, n) -> y, その式 n -> TeX, 左端, 右端)
HI = {
    "$\\sin x$": (lambda x, n: np.sin(x + n * np.pi / 2), _sin_n, -6.5, 6.5),
    "$e^{-x}$": (lambda x, n: (-1) ** n * np.exp(-x), lambda n: "e^{-x}" if n % 2 == 0 else "-e^{-x}", -2.0, 4.0),
    "$xe^x$": (lambda x, n: (x + n) * np.exp(x), lambda n: "xe^x" if n == 0 else f"(x+{n})e^x", -7.0, 1.0),
    "$x^4$": (_quart, lambda n: ("x^4", "4x^3", "12x^2", "24x", "24")[n] if n <= 4 else "0", -2.0, 2.0),
}


def _hi_def():
    st.subheader("高次導関数")
    st.markdown("$y=f(x)$ の導関数 $f'(x)$ が微分可能であるとき, $f'(x)$ の導関数を $f(x)$ の**第2次導関数**といい, 次のように表す.")
    st.latex(r"y'',\quad f''(x),\quad \frac{d^2y}{dx^2},\quad \frac{d^2}{dx^2}f(x)")
    st.markdown("同じように, $n$ 回続けて微分して得られる関数を**第 $n$ 次導関数**といい, $y^{(n)}$, $f^{(n)}(x)$, $\\dfrac{d^ny}{dx^n}$ などと表す. "
                "第2次以上の導関数をまとめて**高次導関数**という.")
    st.caption("f の右肩の (n) には必ず括弧をつける. 括弧がないと, 累乗とまちがえる.")


def _hi_figure():
    st.subheader("くり返し微分してみよう")
    name = st.radio("関数 $f(x)$", list(HI), horizontal=True, key="hi_f")
    f, tex, lo, hi = HI[name]
    n = st.slider("微分する回数 $n$", 0, 8, 2, key="hi_n")
    x = np.linspace(lo, hi, 500)
    fig = go.Figure()
    fig.add_trace(_line(x, f(x, 0), "f(x)", GRAY, 2, "dot"))
    fig.add_trace(_line(x, f(x, n), f"{n} 回微分した関数", C4, 4))
    layout(fig, height=360, xlab="x", ylab="y")
    show(fig, key="hi_fig")
    st.markdown(f"$f^{{({n})}}(x)={tex(n)}$")
    st.markdown({"$\\sin x$": "4回微分すると, もとの $\\sin x$ にもどる. グラフは1回微分するごとに, 左へ $\\dfrac{\\pi}{2}$ ずつ動く.",
                 "$e^{-x}$": "1回微分するごとに符号が変わり, 2回微分すると, もとの $e^{-x}$ にもどる.",
                 "$xe^x$": "1回微分するごとに, $x$ に加える数が $1$ ずつ増える.",
                 "$x^4$": "1回微分するごとに次数が $1$ ずつ下がり, 5回以上微分すると $0$ になる."}[name])


def _hi_formula():
    st.subheader("第 $n$ 次導関数の公式")
    st.latex(r"""\begin{aligned}
&(e^x)^{(n)}=e^x\\
&(\sin x)^{(n)}=\sin\left(x+\frac{n\pi}{2}\right)\\
&(\cos x)^{(n)}=\cos\left(x+\frac{n\pi}{2}\right)
\end{aligned}""")
    with st.container(border=True):
        st.markdown("**$\\sin x$ の公式が成り立つ理由** $\\cos\\theta=\\sin\\left(\\theta+\\dfrac{\\pi}{2}\\right)$ なので, 1回微分するごとに, 角に $\\dfrac{\\pi}{2}$ が加わる.")
        st.latex(r"(\sin x)'=\cos x=\sin\left(x+\frac{\pi}{2}\right),\qquad (\sin x)''=\cos\left(x+\frac{\pi}{2}\right)=\sin\left(x+\frac{2\pi}{2}\right)")
    with st.container(border=True):
        st.markdown("**例1** $y=x^3\\log x$ の第2次導関数")
        st.latex(r"y'=3x^2\log x+x^2,\qquad y''=6x\log x+3x+2x=6x\log x+5x")
    with st.container(border=True):
        st.markdown("**例2** $y=\\dfrac1x$ の第 $n$ 次導関数. $y=x^{-1}$ と書いて, 規則をさがす.")
        st.latex(r"y'=-x^{-2},\quad y''=2x^{-3},\quad y'''=-3\cdot 2x^{-4},\ \cdots")
        st.markdown("符号は交互に変わり, 係数は $1,\\ 2,\\ 3\\cdot 2,\\ \\cdots$ となるので")
        st.latex(r"y^{(n)}=(-1)^n\,n!\,x^{-(n+1)}=\frac{(-1)^n\,n!}{x^{n+1}}")
        st.caption("きちんと示すには, 数学的帰納法を使う.")


def _leibniz():
    st.subheader("積の高次導関数(ライプニッツの公式)")
    st.markdown("積の微分公式をくり返し使うと")
    st.latex(r"""\begin{aligned}
&(fg)''=f''g+2f'g'+fg''\\
&(fg)'''=f'''g+3f''g'+3f'g''+fg'''
\end{aligned}""")
    st.markdown("となる. 係数は, $(a+b)^n$ を展開したときの二項係数と同じである. 一般に, $f(x)$, $g(x)$ が $n$ 回微分可能であるとき, 次の**ライプニッツの公式**が成り立つ.")
    st.latex(r"(fg)^{(n)}=\sum_{k=0}^{n}{}_n\mathrm{C}_k\,f^{(n-k)}g^{(k)}")
    with st.container(border=True):
        st.markdown("**例3** $y=x^2e^{2x}$ の第3次導関数. $e^{2x}$ を $f$, $x^2$ を $g$ とみると, $x^2$ は3回微分すると $0$ になるので, 3つの項だけが残る.")
        st.latex(r"""\begin{aligned}
y'''&=8e^{2x}\cdot x^2+3\cdot 4e^{2x}\cdot 2x+3\cdot 2e^{2x}\cdot 2\\
&=(8x^2+24x+12)e^{2x}
\end{aligned}""")
    st.caption("微分をくり返すと 0 になる整式を g とみると, 計算する項が少なくなる.")


def _hi_practice():
    st.subheader("練習問題")
    st.markdown(
        "**問1** 次の関数の第2次導関数を求めよ. (1) $y=x^4-3x^2+5$　(2) $y=\\sin 3x$　(3) $y=e^{-x^2}$\n\n"
        "**問2** 次の関数の第 $n$ 次導関数を求めよ. (1) $y=e^{2x}$　(2) $y=\\log x$\n\n"
        "**問3** $y=e^{-x}\\sin x$ は $y''+2y'+2y=0$ を満たすことを示せ.")
    if st.toggle("解答・解説を表示", key="pr_hi"):
        st.markdown(
            "**答1** (1) $y'=4x^3-6x$, $y''=12x^2-6$. (2) $y'=3\\cos 3x$, $y''=-9\\sin 3x$. (3) $y'=-2xe^{-x^2}$, $y''=-2e^{-x^2}+4x^2e^{-x^2}=(4x^2-2)e^{-x^2}$.\n\n"
            "**答2** (1) 1回微分するごとに $2$ がかかるので $y^{(n)}=2^ne^{2x}$. (2) $y'=\\dfrac1x$ なので, $\\dfrac1x$ を $n-1$ 回微分したもので $y^{(n)}=\\dfrac{(-1)^{n-1}(n-1)!}{x^n}$.\n\n"
            "**答3** $y'=e^{-x}(\\cos x-\\sin x)$, $y''=-e^{-x}(\\cos x-\\sin x)+e^{-x}(-\\sin x-\\cos x)=-2e^{-x}\\cos x$. よって")
        st.latex(r"y''+2y'+2y=e^{-x}\{-2\cos x+2(\cos x-\sin x)+2\sin x\}=0")


def tab_higher():
    _hi_def()
    _hi_figure()
    _hi_formula()
    _leibniz()
    _hi_practice()


# ------------------------------------------------------------
# 2. 曲線の凹凸
# ------------------------------------------------------------
# 名前 → (f, f', f'', 左端, 右端, f'' の式, 変曲点の x)
CC = {
    "$x^3-3x$": (lambda x: x ** 3 - 3 * x, lambda x: 3 * x ** 2 - 3, lambda x: 6 * x, -2.3, 2.3, "6x", [0.0]),
    "$x^4-6x^2$": (lambda x: x ** 4 - 6 * x ** 2, lambda x: 4 * x ** 3 - 12 * x, lambda x: 12 * (x * x - 1), -2.6, 2.6, "12x^2-12=12(x+1)(x-1)", [-1.0, 1.0]),
    "$xe^{-x}$": (lambda x: x * np.exp(-x), lambda x: (1 - x) * np.exp(-x), lambda x: (x - 2) * np.exp(-x), -0.6, 6.0, "(x-2)e^{-x}", [2.0]),
    "$x^4$": (lambda x: x ** 4, lambda x: 4 * x ** 3, lambda x: 12 * x ** 2, -1.5, 1.5, "12x^2", []),
}


def _cc_def():
    st.subheader("下に凸と上に凸")
    st.markdown("曲線 $y=f(x)$ 上の点 P の近くで, 曲線が P における接線の**上側**にあるとき, 曲線は P において**下に凸**であるといい, **下側**にあるとき, **上に凸**であるという. "
                "区間のすべての点で下に凸(上に凸)であるとき, その区間で下に凸(上に凸)であるという.")
    st.markdown("$f''(x)>0$ の区間では, 接線の傾き $f'(x)$ が増加するので, 曲線は下に凸になる. $f(x)$ が2回微分可能であるとき, その区間で\n\n"
                "- つねに $f''(x)>0$ ならば, 曲線は**下に凸**\n"
                "- つねに $f''(x)<0$ ならば, 曲線は**上に凸**")
    st.markdown("凹凸が入れかわる曲線上の点を**変曲点**という. $f''(x)$ が連続ならば, 変曲点の $x$ 座標では $f''(x)=0$ である.")


def _cc_figure():
    st.subheader("接線を動かして凹凸を見る")
    name = st.radio("関数 $f(x)$", list(CC), horizontal=True, key="cc_f")
    f, d, dd, lo, hi, tex, inf = CC[name]
    t = st.slider("接点の $x$ 座標", lo, hi, float(round(lo + (hi - lo) * 0.25, 1)), 0.05, key=f"cc_t_{name}")
    x = np.linspace(lo, hi, 801)
    y, s = f(x), dd(x)
    fig = go.Figure()
    for mask, col, nm in ((s >= 0, C3, "下に凸 (f ″ > 0)"), (s <= 0, C1, "上に凸 (f ″ < 0)")):
        for i, r in enumerate([r for r in _runs(x, mask) if len(r) > 1]):
            fig.add_trace(_line(r, f(r), nm if i == 0 else None, col, 4))
    w = (hi - lo) * 0.2
    y0, m, k = float(f(t)), float(d(t)), float(dd(t))
    fig.add_trace(_line([t - w, t + w], [y0 - m * w, y0 + m * w], "接線", C4))
    fig.add_trace(go.Scatter(x=[t], y=[y0], mode="markers", marker=dict(color=GRAY, size=11), showlegend=False))
    if inf:
        fig.add_trace(_dots([(v, float(f(v))) for v in inf], "変曲点", C2))
    a, b = float(np.min(y)), float(np.max(y))
    layout(fig, height=400, xlab="x", ylab="y", xrange=(lo, hi), yrange=(a - 0.12 * (b - a), b + 0.12 * (b - a)))
    show(fig, key="cc_fig")
    word = "下に凸" if k > 1e-9 else "上に凸" if k < -1e-9 else "ちょうど $f''(x)=0$ の点"
    st.markdown(f"$f''(x)={tex}$. $x={t:.2f}$ のとき, 接線の傾きは ${m + 0.0:.3f}$, $f''(x)={k + 0.0:.3f}$ で, {word}.")
    st.caption("下に凸のところでは曲線は接線の上側に, 上に凸のところでは接線の下側にある. 変曲点では, 曲線が接線の反対側へ通りぬける.")
    if name == "$x^4$":
        st.warning("$f''(0)=0$ だが, $x=0$ の前後でどちらも $f''(x)>0$ なので, 原点は**変曲点ではない**. $f''(x)$ の符号が変わることを必ず確かめよう.")


def _cc_examples():
    st.subheader("凹凸の調べ方")
    with st.container(border=True):
        st.markdown("**例1** $f(x)=x^3-6x^2+9x+2$. $f'(x)=3(x-1)(x-3)$, $f''(x)=6(x-2)$ より")
        show_table(curve_table(["1", "2", "3"], [1, -1, -1, 1], [-1, -1, 1, 1], [("0", "-", "6"), ("-", "0", "4"), ("0", "+", "2")]))
        st.caption(TABLE_NOTE)
        st.markdown("$x<2$ で上に凸, $2<x$ で下に凸. 変曲点は $(2,\\ 4)$.")
    with st.container(border=True):
        st.markdown("**例2** $f(x)=x^4-6x^2$. $f''(x)=12x^2-12=12(x+1)(x-1)$ より, $x<-1$, $1<x$ で下に凸, $-1<x<1$ で上に凸. 変曲点は $(\\pm 1,\\ -5)$.")


def _cc_practice():
    st.subheader("練習問題")
    st.markdown(
        "**問1** 次の曲線の凹凸を調べ, 変曲点を求めよ. (1) $y=-x^3+6x^2-5$　(2) $y=\\log(x^2+1)$　(3) $y=x^2\\log x$\n\n"
        "**問2** 曲線 $y=x^3+ax^2+bx$ の変曲点が $(1,\\ -3)$ であるように, 定数 $a$, $b$ の値を定めよ.")
    if st.toggle("解答・解説を表示", key="pr_cc"):
        st.markdown(
            "**答1** (1) $y''=-6x+12=-6(x-2)$. $x<2$ で下に凸, $2<x$ で上に凸. 変曲点は $(2,\\ 11)$.\n\n"
            "(2) $y'=\\dfrac{2x}{x^2+1}$, $y''=\\dfrac{2(1-x^2)}{(x^2+1)^2}$. $-1<x<1$ で下に凸, $x<-1$, $1<x$ で上に凸. 変曲点は $(\\pm 1,\\ \\log 2)$.\n\n"
            "(3) 定義域は $x>0$. $y'=2x\\log x+x$, $y''=2\\log x+3$. $0<x<e^{-\\frac32}$ で上に凸, $e^{-\\frac32}<x$ で下に凸. 変曲点は $\\left(e^{-\\frac32},\\ -\\dfrac{3}{2e^3}\\right)$.\n\n"
            "**答2** $y''=6x+2a$ が $x=1$ で $0$ になるので $a=-3$. 点 $(1,\\ -3)$ を通るので $1+a+b=-3$ より $b=-1$. "
            "このとき $y''=6(x-1)$ は $x=1$ の前後で符号が変わるので, 条件を満たす.")


def tab_concave():
    _cc_def()
    _cc_figure()
    _cc_examples()
    _cc_practice()


# ------------------------------------------------------------
# 2+. 曲線の凹凸の補足
# ------------------------------------------------------------
def _second_test():
    st.subheader("第2次導関数による極値の判定")
    st.markdown("$f''(x)$ が $x=a$ の近くで連続で, $f'(a)=0$ であるとき\n\n"
                "- $f''(a)>0$ ならば, $f(x)$ は $x=a$ で**極小**\n"
                "- $f''(a)<0$ ならば, $f(x)$ は $x=a$ で**極大**")
    st.markdown("接線が水平で, 下に凸なら谷, 上に凸なら山になる, と考えればよい. 増減表をつくらずに極大か極小かを判定できる.")
    with st.container(border=True):
        st.markdown("**例** $f(x)=\\sqrt3\\sin x+\\cos x$ $(0\\leqq x\\leqq 2\\pi)$. $f'(x)=\\sqrt3\\cos x-\\sin x=0$ より $\\tan x=\\sqrt3$, $x=\\dfrac{\\pi}{3},\\ \\dfrac{4\\pi}{3}$. $f''(x)=-\\sqrt3\\sin x-\\cos x$ なので")
        st.latex(r"f''\left(\frac{\pi}{3}\right)=-2<0,\qquad f''\left(\frac{4\pi}{3}\right)=2>0")
        st.markdown("$x=\\dfrac{\\pi}{3}$ で極大値 $2$, $x=\\dfrac{4\\pi}{3}$ で極小値 $-2$ をとる.")
    st.warning("$f'(a)=0$ かつ $f''(a)=0$ のときは, この方法では**判定できない**. $x^4$ は $x=0$ で極小だが, $x^3$ は $x=0$ で極値をとらない. このときは増減表で調べる.")
    st.subheader("練習問題")
    st.markdown("第2次導関数を用いて, $f(x)=x^2e^{-x}$ の極値を求めよ.")
    if st.toggle("解答・解説を表示", key="pr_ccx"):
        st.markdown("$f'(x)=(2x-x^2)e^{-x}=0$ より $x=0,\\ 2$. $f''(x)=(x^2-4x+2)e^{-x}$ で, $f''(0)=2>0$, $f''(2)=-\\dfrac{2}{e^2}<0$. $x=0$ で極小値 $0$, $x=2$ で極大値 $\\dfrac{4}{e^2}$.")


def tab_concave_extra():
    _second_test()


# ------------------------------------------------------------
# 3. いろいろな関数のグラフ
# ------------------------------------------------------------
R3 = math.sqrt(3)
GR = {
    "$\\dfrac{x}{x^2+1}$": dict(
        f=lambda x: x / (x * x + 1), x=(-6, 6), y=(-0.75, 0.75), vert=[], lines=[(0, 0)], ext=[(-1, -0.5), (1, 0.5)], inf=[(-R3, -R3 / 4), (0, 0), (R3, R3 / 4)],
        first="定義域は実数全体. $f(-x)=-f(x)$ なので**奇関数**で, グラフは原点について対称. $x\\to\\pm\\infty$ のとき $f(x)\\to 0$ なので, $x$ 軸が漸近線.",
        d1=r"f'(x)=\frac{1-x^2}{(x^2+1)^2}", d2=r"f''(x)=\frac{2x(x^2-3)}{(x^2+1)^3}",
        ext_t="$x=-1$ で極小値 $-\\dfrac12$, $x=1$ で極大値 $\\dfrac12$.", inf_t="変曲点は $\\left(-\\sqrt3,\\ -\\dfrac{\\sqrt3}{4}\\right)$, $(0,\\ 0)$, $\\left(\\sqrt3,\\ \\dfrac{\\sqrt3}{4}\\right)$.",
        memo="奇関数なので, 表は $x\\geqq 0$ の部分だけでよい. ",
        table=curve_table(["0", "1", r"\sqrt3"], [1, -1, -1], [-1, -1, 1], [("+", "0", "0"), ("0", "-", r"\frac12"), ("-", "0", r"\frac{\sqrt3}{4}")], left=False)),
    "$e^{-x^2}$": dict(
        f=lambda x: np.exp(-x * x), x=(-3, 3), y=(-0.2, 1.25), vert=[], lines=[(0, 0)], ext=[(0, 1)], inf=[(-1 / math.sqrt(2), math.exp(-0.5)), (1 / math.sqrt(2), math.exp(-0.5))],
        first="定義域は実数全体. $f(-x)=f(x)$ なので**偶関数**で, グラフは $y$ 軸について対称. つねに $f(x)>0$ で, $x\\to\\pm\\infty$ のとき $f(x)\\to 0$ なので, $x$ 軸が漸近線.",
        d1=r"f'(x)=-2xe^{-x^2}", d2=r"f''(x)=(4x^2-2)e^{-x^2}", ext_t="$x=0$ で極大値 $1$.", inf_t="変曲点は $\\left(\\pm\\dfrac{1}{\\sqrt2},\\ \\dfrac{1}{\\sqrt e}\\right)$.",
        table=curve_table([r"-\frac{1}{\sqrt2}", "0", r"\frac{1}{\sqrt2}"], [1, 1, -1, -1], [1, -1, -1, 1], [("+", "0", r"\frac{1}{\sqrt e}"), ("0", "-", "1"), ("-", "0", r"\frac{1}{\sqrt e}")])),
    "$\\dfrac{\\log x}{x}$": dict(
        f=lambda x: np.where(x > 0, np.log(np.maximum(x, 1e-9)) / np.maximum(x, 1e-9), np.nan), x=(-0.8, 12), y=(-1.2, 0.6), vert=[0], lines=[(0, 0)], ext=[(E, 1 / E)], inf=[(E ** 1.5, 1.5 / E ** 1.5)],
        first="定義域は $x>0$. $x\\to +0$ で $f(x)\\to-\\infty$ なので, $y$ 軸が漸近線. ロピタルの定理より $x\\to\\infty$ で $f(x)\\to 0$ なので, $x$ 軸も漸近線. $x$ 軸とは点 $(1,\\ 0)$ で交わる.",
        d1=r"f'(x)=\frac{1-\log x}{x^2}", d2=r"f''(x)=\frac{2\log x-3}{x^3}", ext_t="$x=e$ で極大値 $\\dfrac1e$.", inf_t="変曲点は $\\left(e^{\\frac32},\\ \\dfrac{3}{2}e^{-\\frac32}\\right)$.",
        table=curve_table(["(0)", "e", r"e^{\frac32}"], [1, -1, -1], [-1, -1, 1], [("/", "/", "/"), ("0", "-", r"\frac1e"), ("-", "0", r"\frac32e^{-\frac32}")], left=False)),
}
STEPS = ["1. 定義域と漸近線", "2. 極値", "3. 変曲点", "4. グラフ"]


def _gr_steps():
    st.subheader("グラフのかき方")
    st.markdown("次のことを順に調べてから, なめらかな曲線でかく.\n\n"
                "1. **定義域**と, 対称性(偶関数・奇関数)\n"
                "2. $f'(x)$ の符号と**増減, 極値**\n"
                "3. $f''(x)$ の符号と**凹凸, 変曲点**\n"
                "4. 定義域の端や $x\\to\\pm\\infty$ での極限と**漸近線**\n"
                "5. 座標軸との共有点など, 求めやすい点")
    st.subheader("漸近線")
    st.markdown("曲線が限りなく近づいていく直線を**漸近線**という.\n\n"
                "- $x\\to a+0$ または $x\\to a-0$ のとき $f(x)\\to\\infty$ または $f(x)\\to-\\infty$ ならば, 直線 $x=a$\n"
                "- $x\\to\\infty$ または $x\\to-\\infty$ のとき $f(x)\\to b$ ならば, 直線 $y=b$")


def _gr_figure():
    st.subheader("順番にかいてみよう")
    name = st.radio("関数 $f(x)$", list(GR), horizontal=True, key="gr_f")
    n = STEPS.index(st.radio("どこまで調べたか", STEPS, horizontal=True, key="gr_n")) + 1
    g = GR[name]
    (lo, hi), (a, b) = g["x"], g["y"]
    fig = go.Figure()
    first = True
    for v in g["vert"]:
        fig.add_trace(_line([v, v], [a, b], "漸近線", C4, 2, "dash"))
        first = False
    for m, k in g["lines"]:
        fig.add_trace(_line([lo, hi], [m * lo + k, m * hi + k], "漸近線" if first else None, C4, 2, "dash"))
        first = False
    if n >= 4:
        cuts = [lo, *[v for v in g["vert"] if lo < v < hi], hi]
        name = "y = f(x)"
        for p, q in zip(cuts, cuts[1:]):
            e = (hi - lo) * 1e-3
            x = np.linspace(p + e, q - e, 600)
            x = x[np.abs(g["f"](x)) < 50]                     # 定義域の外(値が nan)と, 図の外の部分を除く
            if len(x) > 1:
                fig.add_trace(_line(x, g["f"](x), name, C1, 4))
                name = None
    if n >= 2:
        fig.add_trace(_dots(g["ext"], "極値の点", C2))
    if n >= 3 and g["inf"]:
        fig.add_trace(_dots(g["inf"], "変曲点", C3))
    layout(fig, height=400, xlab="x", ylab="y", xrange=(lo, hi), yrange=(a, b))
    show(fig, key="gr_fig")
    if n == 1:
        st.markdown(g["first"])
    elif n == 2:
        st.latex(g["d1"])
        st.markdown(g["ext_t"])
    elif n == 3:
        st.latex(g["d2"])
        st.markdown(g["inf_t"])
    else:
        if "memo" in g:
            st.markdown(g["memo"])
        show_table(g["table"])
        st.caption(TABLE_NOTE + " 「/」は, 定義されないことを表す.")
    st.caption("次の段階へ進む前に, 点と漸近線だけからグラフの形を予想して, ノートにかいてみよう.")


def _gr_example():
    st.subheader("分数関数のグラフ")
    with st.container(border=True):
        st.markdown("**例** $f(x)=\\dfrac{x^2}{x^2+3}$. 定義域は実数全体で, 偶関数である. $f(x)=1-\\dfrac{3}{x^2+3}$ と変形してから微分すると")
        st.latex(r"f'(x)=\frac{6x}{(x^2+3)^2},\qquad f''(x)=\frac{18(1-x^2)}{(x^2+3)^3}")
        show_table(curve_table(["-1", "0", "1"], [-1, -1, 1, 1], [-1, 1, 1, -1], [("-", "0", r"\frac14"), ("0", "+", "0"), ("+", "0", r"\frac14")]))
        st.markdown("$x=0$ で極小値 $0$, 変曲点は $\\left(\\pm 1,\\ \\dfrac14\\right)$. $x\\to\\pm\\infty$ で $f(x)\\to 1$ なので, 漸近線は $y=1$.")
    st.info("分子の次数が分母の次数以上のときは, 割り算をして「整式+分数式」の形にすると, 極限が読みとりやすく, 微分も簡単になる.")


def _gr_practice():
    st.subheader("練習問題")
    st.markdown(
        "次の関数の増減, 極値, 凹凸, 変曲点, 漸近線を調べて, グラフをかけ.\n\n"
        "(1) $y=\\dfrac{x^2-1}{x^2}$　(2) $y=xe^{-x}$　(3) $y=\\dfrac{1}{x^2+3}$")
    if st.toggle("解答・解説を表示", key="pr_gr"):
        ans = st.radio("グラフ", ["(1)", "(2)", "(3)"], horizontal=True, key="gr_ans")
        fig = go.Figure()
        if ans == "(1)":
            st.markdown("$y=1-\\dfrac{1}{x^2}$ $(x\\neq 0)$. 偶関数. $y'=\\dfrac{2}{x^3}$, $y''=-\\dfrac{6}{x^4}$.\n\n"
                        "$x<0$ で減少, $0<x$ で増加し, 極値はない. つねに上に凸で, 変曲点もない. $x\\to 0$ で $y\\to-\\infty$, $x\\to\\pm\\infty$ で $y\\to 1$ なので, 漸近線は $x=0$ と $y=1$.")
            for i, x in enumerate((np.linspace(-5, -0.35, 300), np.linspace(0.35, 5, 300))):
                fig.add_trace(_line(x, 1 - 1 / x ** 2, "y = f(x)" if i == 0 else None))
            fig.add_trace(_line([-5, 5], [1, 1], "漸近線", C4, 2, "dash"))
            fig.add_trace(_line([0, 0], [-6, 2], None, C4, 2, "dash"))
            pts, inf, xr, yr = [], [], (-5, 5), (-6, 2)
        elif ans == "(2)":
            st.markdown("$y'=(1-x)e^{-x}$, $y''=(x-2)e^{-x}$.\n\n$x=1$ で極大値 $\\dfrac1e$. $x<2$ で上に凸, $2<x$ で下に凸で, 変曲点は $\\left(2,\\ \\dfrac{2}{e^2}\\right)$. "
                        "$x\\to-\\infty$ で $y\\to-\\infty$. ロピタルの定理より $x\\to\\infty$ で $y\\to 0$ なので, $x$ 軸が漸近線.")
            x = np.linspace(-1, 7, 400)
            fig.add_trace(_line(x, x * np.exp(-x), "y = f(x)"))
            fig.add_trace(_line([-1, 7], [0, 0], "漸近線", C4, 2, "dash"))
            pts, inf, xr, yr = [(1, 1 / E)], [(2, 2 / E ** 2)], (-1, 7), (-1, 0.6)
        else:
            st.markdown("偶関数. $y'=-\\dfrac{2x}{(x^2+3)^2}$, $y''=\\dfrac{6(x^2-1)}{(x^2+3)^3}$.\n\n$x=0$ で極大値 $\\dfrac13$. $x<-1$, $1<x$ で下に凸, $-1<x<1$ で上に凸で, "
                        "変曲点は $\\left(\\pm 1,\\ \\dfrac14\\right)$. $x$ 軸が漸近線.")
            x = np.linspace(-6, 6, 400)
            fig.add_trace(_line(x, 1 / (x * x + 3), "y = f(x)"))
            fig.add_trace(_line([-6, 6], [0, 0], "漸近線", C4, 2, "dash"))
            pts, inf, xr, yr = [(0, 1 / 3)], [(-1, 0.25), (1, 0.25)], (-6, 6), (-0.08, 0.42)
        if pts:
            fig.add_trace(_dots(pts, "極値の点", C2))
        if inf:
            fig.add_trace(_dots(inf, "変曲点", C3))
        layout(fig, height=360, xlab="x", ylab="y", xrange=xr, yrange=yr)
        show(fig, key="gr_ans_fig")


def tab_graph():
    _gr_steps()
    _gr_figure()
    _gr_example()
    _gr_practice()


# ------------------------------------------------------------
# 3+. いろいろな関数のグラフの補足(斜めの漸近線)
# ------------------------------------------------------------
def _ob_def():
    st.subheader("斜めの漸近線")
    st.markdown("$x\\to\\infty$ または $x\\to-\\infty$ のとき")
    st.latex(r"f(x)-(mx+k)\to 0")
    st.markdown("ならば, 直線 $y=mx+k$ は曲線 $y=f(x)$ の**漸近線**である. 分子の次数が分母の次数より $1$ だけ高い分数関数では, 割り算の商が $mx+k$ になる.")
    k = st.slider("$k$ — $y=x+\\dfrac kx$", 1.0, 4.0, 1.0, 0.5, key="ob_k")
    fig = go.Figure()
    for i, x in enumerate((np.linspace(-8, -0.1, 300), np.linspace(0.1, 8, 300))):
        fig.add_trace(_line(x, x + k / x, "y = x + k/x" if i == 0 else None))
    fig.add_trace(_line([-8, 8], [-8, 8], "漸近線", C4, 2, "dash"))
    fig.add_trace(_line([0, 0], [-10, 10], None, C4, 2, "dash"))
    r = math.sqrt(k)
    fig.add_trace(_dots([(-r, -2 * r), (r, 2 * r)], "極値の点", C2))
    layout(fig, height=380, xlab="x", ylab="y", xrange=(-8, 8), yrange=(-10, 10))
    show(fig, key="ob_fig")
    st.markdown(f"$y'=1-\\dfrac{{k}}{{x^2}}$ より, $x=\\sqrt k$ で極小値 $2\\sqrt k={2 * r:.3f}$, $x=-\\sqrt k$ で極大値 $-2\\sqrt k$ をとる. 漸近線は $y$ 軸と直線 $y=x$.")


def _ob_example():
    st.subheader("グラフをかく")
    with st.container(border=True):
        st.markdown("**例** $f(x)=\\dfrac{x^2}{x-1}$. 定義域は $x\\neq 1$. 分子を分母で割ると")
        st.latex(r"f(x)=x+1+\frac{1}{x-1},\qquad f'(x)=\frac{x(x-2)}{(x-1)^2},\qquad f''(x)=\frac{2}{(x-1)^3}")
        show_table(curve_table(["0", "1", "2"], [1, -1, -1, 1], [-1, -1, 1, 1], [("0", "-", "0"), ("/", "/", "/"), ("0", "+", "4")]))
        st.markdown("$x=0$ で極大値 $0$, $x=2$ で極小値 $4$. $x\\to 1\\pm 0$ で $f(x)\\to\\pm\\infty$ (複号同順), $x\\to\\pm\\infty$ で $f(x)-(x+1)\\to 0$ なので, 漸近線は $x=1$ と $y=x+1$.")


def _ob_practice():
    st.subheader("練習問題")
    st.markdown("$y=\\dfrac{x^2-x+4}{x-1}$ の増減, 極値, 凹凸, 漸近線を調べよ.")
    if st.toggle("解答・解説を表示", key="pr_ob"):
        st.markdown("$y=x+\\dfrac{4}{x-1}$. $y'=1-\\dfrac{4}{(x-1)^2}=\\dfrac{(x+1)(x-3)}{(x-1)^2}$, $y''=\\dfrac{8}{(x-1)^3}$.\n\n"
                    "$x=-1$ で極大値 $-3$, $x=3$ で極小値 $5$. $x<1$ で上に凸, $1<x$ で下に凸で, 変曲点はない. 漸近線は $x=1$, $y=x$.")


def tab_graph_extra():
    _ob_def()
    _ob_example()
    _ob_practice()
