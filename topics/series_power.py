"""数学IIIA 1章 1節 5. べき級数とマクローリン展開, 6. オイラーの公式, コラム べき級数"""
from math import atan, factorial

import numpy as np
import plotly.graph_objects as go
import streamlit as st

from common import C1, C3, C4, GRAY, layout, show
from topics.int_basic import _dot, _line
from topics.practice import answer
from topics.series_basic import _dots, taylor_figure

PI = float(np.pi)


# ------------------------------------------------------------
# 5. べき級数とマクローリン展開
# ------------------------------------------------------------
def _pw_def():
    st.subheader("べき級数")
    st.markdown("数列 $a_0,\\ a_1,\\ a_2,\\ \\cdots$ と変数 $x$ から作られる級数")
    st.latex(r"\sum_{n=0}^\infty a_nx^n=a_0+a_1x+a_2x^2+\cdots+a_nx^n+\cdots")
    st.markdown("を $x$ の**べき級数**という. べき級数が収束するかどうかは, $x$ の値によって変わる. 収束するとき, その和は $x$ の関数になる.")
    with st.container(border=True):
        st.markdown("**例1** $1-2x+4x^2-8x^3+\\cdots$ は, 公比 $-2x$ の等比級数である. $|-2x|<1$ すなわち $|x|<\\dfrac12$ のときに限り収束し")
        st.latex(r"1-2x+4x^2-8x^3+\cdots+(-2)^nx^n+\cdots=\frac{1}{1+2x}\qquad\left(|x|<\frac12\right)")


def _pw_mac():
    st.subheader("マクローリン展開")
    st.markdown("$f(x)$ は $0$ を含む区間で何回でも微分可能とする. $x=0$ における $n$ 次近似式を $P_n(x)$ とおく.")
    st.latex(r"P_n(x)=f(0)+f'(0)x+\frac{f''(0)}{2!}x^2+\cdots+\frac{f^{(n)}(0)}{n!}x^n")
    st.markdown("$\\displaystyle\\lim_{n\\to\\infty}\\{f(x)-P_n(x)\\}=0$ が成り立つ $x$ については, $f(x)$ をべき級数で表せる.")
    st.latex(r"f(x)=f(0)+f'(0)x+\frac{f''(0)}{2!}x^2+\cdots+\frac{f^{(n)}(0)}{n!}x^n+\cdots")
    st.markdown("右辺を $f(x)$ の**マクローリン級数**といい, $f(x)$ をこの形に表すことを**マクローリン展開**するという. 次の展開が知られている.")
    st.latex(r"""\begin{aligned}
&e^x=1+x+\frac{x^2}{2!}+\cdots+\frac{x^n}{n!}+\cdots\\
&\sin x=x-\frac{x^3}{3!}+\cdots+\frac{(-1)^n}{(2n+1)!}x^{2n+1}+\cdots\\
&\cos x=1-\frac{x^2}{2!}+\cdots+\frac{(-1)^n}{(2n)!}x^{2n}+\cdots
\end{aligned}""")
    st.markdown("以上の3つは, **すべての実数** $x$ について成り立つ. 次の5つは $|x|<1$ のとき成り立つ.")
    st.latex(r"""\begin{aligned}
&\frac{1}{1-x}=1+x+x^2+\cdots+x^n+\cdots\\
&\frac{1}{(1-x)^2}=1+2x+3x^2\\
&\qquad+\cdots+(n+1)x^n+\cdots\\
&\frac{1}{1+x^2}=1-x^2+x^4-\cdots+(-1)^nx^{2n}+\cdots\\
&\log(1+x)=x-\frac{x^2}{2}+\frac{x^3}{3}\\
&\qquad-\cdots+\frac{(-1)^{n-1}}{n}x^n+\cdots\\
&\tan^{-1}x=x-\frac{x^3}{3}+\frac{x^5}{5}\\
&\qquad-\cdots+\frac{(-1)^n}{2n+1}x^{2n+1}+\cdots
\end{aligned}""")
    st.subheader("収束する範囲を見る")
    name, k, fig, f, P = taylor_figure("pw", 30)
    if name not in ("$\\sin x$", "$\\cos x$", "$e^x$"):
        for s in (-1, 1):
            fig.add_trace(_line([s, s], [-20, 20], "x = ±1" if s < 0 else None, GRAY, 1.5, "dot"))
    x = st.slider("$x$", -2.0, 2.0, 0.5, 0.1, key="pw_x")
    show(fig, key="pw_fig")
    ok = {"$\\log(1+x)$": x > -1, "$\\dfrac{1}{1-x}$": abs(x - 1) > 1e-9}.get(name, True)
    st.markdown(f"$x={x + 0.0:.1f}$, $n={k}$ のとき $P_n(x)={float(P(np.float64(x))) + 0.0:.6g}$, $f(x)$ の値は " + (f"${float(f(np.float64(x))) + 0.0:.6g}$." if ok else "ない."))
    st.caption("1/(1 + x²) は, すべての実数 x で値がある. それでも, 級数は |x| < 1 でしか収束しない. 関数の値があることと, 級数が収束することは別である.")


def _pw_use():
    st.subheader("知っている展開を利用する")
    with st.container(border=True):
        st.markdown("**例2** $e^x$ の展開で, $x$ を $-3x$ におきかえると")
        st.latex(r"e^{-3x}=1-3x+\frac{9}{2!}x^2-\frac{27}{3!}x^3+\cdots+\frac{(-3)^n}{n!}x^n+\cdots")
    with st.container(border=True):
        st.markdown("**例3** $\\log(1+x)$ の展開で, $x$ を $2x$ におきかえると, $|2x|<1$ のとき")
        st.latex(r"\log(1+2x)=2x-\frac{4}{2}x^2+\frac83x^3-\cdots+\frac{(-1)^{n-1}2^n}{n}x^n+\cdots\quad\left(|x|<\frac12\right)")
    st.warning("おきかえたときは, **収束する範囲もいっしょに変わる**. $|x|<1$ の $x$ を $2x$ におきかえると $|2x|<1$ になる.")


def _pw_taylor():
    st.subheader("テイラー展開")
    st.markdown("同じように, $f(x)$ を $x-a$ のべき級数で表すこともできる. これを $x=a$ における**テイラー展開**という.")
    st.latex(r"f(x)=f(a)+f'(a)(x-a)+\frac{f''(a)}{2!}(x-a)^2+\cdots+\frac{f^{(n)}(a)}{n!}(x-a)^n+\cdots")
    st.markdown("マクローリン展開は, $x=0$ におけるテイラー展開である.")
    with st.container(border=True):
        st.markdown("**例4** $\\dfrac1x$ の $x=2$ におけるテイラー展開. $x-2$ を1つのかたまりとみて変形すると")
        st.latex(r"""\begin{aligned}
\frac1x&=\frac{1}{2+(x-2)}=\frac12\cdot\frac{1}{1-\left(-\dfrac{x-2}{2}\right)}\\
&=\frac12-\frac{1}{4}(x-2)+\frac18(x-2)^2-\cdots\\
&\qquad+\frac{(-1)^n}{2^{n+1}}(x-2)^n+\cdots
\end{aligned}""")
        st.markdown("$\\left|\\dfrac{x-2}{2}\\right|<1$ すなわち $|x-2|<2$ のとき成り立つ.")


def _pw_practice():
    st.subheader("練習問題")
    st.markdown(
        "**問1** べき級数 $1+\\dfrac{x}{4}+\\dfrac{x^2}{16}+\\cdots+\\dfrac{x^n}{4^n}+\\cdots$ が収束する $x$ の範囲と, そのときの和を求めよ.\n\n"
        "**問2** 次の関数のマクローリン展開を, $x^n$ または $x^{2n}$ の項まで書け. (1) $\\dfrac{1}{1+5x}$　(2) $\\cos 3x$　(3) $e^{-x^2}$\n\n"
        "**問3** $e^x$ の $x=1$ におけるテイラー展開を求めよ.")
    if answer("pr_pw"):
        st.markdown(
            "**答1** 公比 $\\dfrac x4$ の等比級数なので, $|x|<4$ のときに限り収束し, 和は $\\dfrac{1}{1-\\frac x4}=\\dfrac{4}{4-x}$.\n\n"
            "**答2** (1) $1-5x+25x^2-\\cdots+(-5)^nx^n+\\cdots$ $\\left(|x|<\\dfrac15\\right)$. (2) $1-\\dfrac{9}{2!}x^2+\\dfrac{81}{4!}x^4-\\cdots+\\dfrac{(-1)^n9^n}{(2n)!}x^{2n}+\\cdots$. (3) $1-x^2+\\dfrac{x^4}{2!}-\\cdots+\\dfrac{(-1)^n}{n!}x^{2n}+\\cdots$.\n\n"
            "**答3** $f^{(n)}(1)=e$ なので $e+e(x-1)+\\dfrac{e}{2!}(x-1)^2+\\cdots+\\dfrac{e}{n!}(x-1)^n+\\cdots$. ($e^x=e\\cdot e^{x-1}$ と変形してもよい)")


def tab_power():
    _pw_def()
    _pw_mac()
    _pw_use()
    _pw_taylor()
    _pw_practice()


# ------------------------------------------------------------
# 6. オイラーの公式
# ------------------------------------------------------------
def _eu_formula():
    st.subheader("オイラーの公式")
    st.markdown("$e^x$ のマクローリン級数の $x$ を複素数 $z$ におきかえた級数も, つねに収束することが知られている. そこで, 複素数 $z$ に対する $e^z$ を, この級数の和で**定義する**.")
    st.latex(r"e^z=1+z+\frac{z^2}{2!}+\frac{z^3}{3!}+\cdots+\frac{z^n}{n!}+\cdots")
    st.markdown("$z=ix$ ($x$ は実数, $i$ は虚数単位)とすると, $i^2=-1$, $i^3=-i$, $i^4=1$, $\\cdots$ なので")
    st.latex(r"e^{ix}=\left(1-\frac{x^2}{2!}+\frac{x^4}{4!}-\cdots\right)+i\left(x-\frac{x^3}{3!}+\frac{x^5}{5!}-\cdots\right)")
    st.markdown("実部は $\\cos x$, 虚部は $\\sin x$ のマクローリン級数である. これを**オイラーの公式**という.")
    st.latex(r"e^{ix}=\cos x+i\sin x")


def _eu_figure():
    st.subheader("級数が単位円の上の点に近づく")
    c1, c2 = st.columns(2)
    with c1:
        d = st.slider("$x$ (度)", 0, 360, 120, 5, key="eu_d")
    with c2:
        n = st.slider("$n$ (項の番号)", 0, 20, 6, key="eu_n")
    x = float(np.radians(d))
    z = np.cumsum([0j] + [(1j * x) ** k / factorial(k) for k in range(n + 1)])
    t = np.linspace(0, 2 * PI, 200)
    fig = go.Figure()
    fig.add_trace(_line(np.cos(t), np.sin(t), "単位円", GRAY, 1.5))
    fig.add_trace(go.Scatter(x=z.real, y=z.imag, mode="lines+markers", line=dict(color=C4, width=2.5), marker=dict(size=6, color=C4), name="項を順にたす", showlegend=True))
    fig.add_trace(_dot(float(np.cos(x)), float(np.sin(x)), "cos x + i sin x", C1))
    R = max(1.5, float(np.max(np.abs(np.concatenate([z.real, z.imag])))) * 1.1)
    layout(fig, height=430, xlab="実部", ylab="虚部", xrange=(-R, R), yrange=(-R, R), equal=True)
    show(fig, key="eu_fig1")
    w = z[-1]
    st.markdown(f"第 ${n}$ 次までの和: ${w.real + 0.0:.4f}{w.imag + 0.0:+.4f}\\,i$, $\\cos x+i\\sin x$: ${np.cos(x) + 0.0:.4f}{np.sin(x) + 0.0:+.4f}\\,i$")
    st.caption("i をかけると向きが 90° 回るので, 矢印は1本ごとに直角に曲がる. 長さは xⁿ/n! で, いつかは急に短くなる.")
    st.markdown("$x=\\pi$ とおくと $e^{i\\pi}=-1$ となる. また, $e^{-ix}=\\cos x-i\\sin x$ と合わせると, 三角関数を指数関数で表せる.")
    st.latex(r"\cos x=\frac{e^{ix}+e^{-ix}}{2},\qquad\sin x=\frac{e^{ix}-e^{-ix}}{2i}")


def _eu_moivre():
    st.subheader("ド・モアブルの公式")
    st.markdown("加法定理から $e^{ix}e^{iy}=e^{i(x+y)}$ が成り立つ. よって, 自然数 $n$ について $(e^{ix})^n=e^{inx}$, すなわち")
    st.latex(r"(\cos x+i\sin x)^n=\cos nx+i\sin nx")
    with st.container(border=True):
        st.markdown("**例1** $1+\\sqrt3\\,i=2\\left(\\cos\\dfrac{\\pi}{3}+i\\sin\\dfrac{\\pi}{3}\\right)$ なので")
        st.latex(r"(1+\sqrt3\,i)^6=2^6(\cos 2\pi+i\sin 2\pi)=64")
    c1, c2, c3 = st.columns(3)
    with c1:
        r = st.slider("$|\\alpha|$", 0.7, 1.3, 1.1, 0.05, key="eu_r")
    with c2:
        d = st.slider("$\\alpha$ の角 (度)", 0, 180, 30, 5, key="eu_a")
    with c3:
        n = st.slider("$n$ (何乗まで)", 1, 24, 12, key="eu_m")
    a = r * np.exp(1j * np.radians(d))
    z = np.array([a ** k for k in range(n + 1)])
    t = np.linspace(0, 2 * PI, 200)
    fig = go.Figure()
    fig.add_trace(_line(np.cos(t), np.sin(t), "単位円", GRAY, 1.5))
    fig.add_trace(go.Scatter(x=z.real, y=z.imag, mode="lines+markers", line=dict(color=C3, width=1.5, dash="dot"), marker=dict(size=8, color=C3), name="1, α, α², …", showlegend=True))
    fig.add_trace(_dot(float(z[-1].real), float(z[-1].imag), "αⁿ"))
    R = max(1.5, float(np.max(np.abs(z))) * 1.1)
    layout(fig, height=430, xlab="実部", ylab="虚部", xrange=(-R, R), yrange=(-R, R), equal=True)
    show(fig, key="eu_fig2")
    st.caption("α をかけるごとに, 原点からの距離は |α| 倍になり, 角は α の角だけ増える.")


def _eu_deriv():
    st.subheader("$e^{\\alpha x}$ の導関数")
    st.markdown("指数法則 $e^ze^w=e^{z+w}$ は, 複素数 $z$, $w$ についても成り立つ. とくに, 実数 $p$, $q$ について")
    st.latex(r"e^{p+iq}=e^p(\cos q+i\sin q)")
    st.markdown("複素数の値をとる関数 $f(x)=\\varphi(x)+i\\psi(x)$ ($x$ は実数)の導関数を, 実部と虚部をそれぞれ微分して $f'(x)=\\varphi'(x)+i\\psi'(x)$ と定める. このとき, 複素数の定数 $\\alpha$ についても")
    st.latex(r"(e^{\alpha x})'=\alpha e^{\alpha x}")
    st.markdown("が成り立つ. この公式は, 4章の微分方程式で使う.")
    with st.container(border=True):
        st.markdown("**例2** $y=e^{\\lambda x}$ が $y''+2y'+5y=0$ を満たす複素数 $\\lambda$ を求める. $y'=\\lambda e^{\\lambda x}$, $y''=\\lambda^2e^{\\lambda x}$ を代入すると $(\\lambda^2+2\\lambda+5)e^{\\lambda x}=0$. $e^{\\lambda x}\\neq 0$ なので $\\lambda^2+2\\lambda+5=0$, よって $\\lambda=-1\\pm 2i$.")


def _eu_practice():
    st.subheader("練習問題")
    st.markdown(
        "**問1** 次の複素数を $a+bi$ の形で表せ. (1) $e^{\\frac{\\pi}{3}i}$　(2) $e^{1-\\pi i}$\n\n"
        "**問2** 次の値を求めよ. (1) $(1-i)^8$　(2) $\\left(\\dfrac{-1+\\sqrt3\\,i}{2}\\right)^{10}$\n\n"
        "**問3** 関数 $e^{(-1+3i)x}$ の導関数を求めよ.\n\n"
        "**問4** ド・モアブルの公式を用いて, $\\cos 2x$, $\\sin 2x$ を $\\cos x$, $\\sin x$ で表せ.")
    if answer("pr_eu"):
        st.markdown(
            "**答1** (1) $\\dfrac12+\\dfrac{\\sqrt3}{2}i$. (2) $e\\{\\cos(-\\pi)+i\\sin(-\\pi)\\}=-e$.\n\n"
            "**答2** (1) $1-i=\\sqrt2\\left\\{\\cos\\left(-\\dfrac{\\pi}{4}\\right)+i\\sin\\left(-\\dfrac{\\pi}{4}\\right)\\right\\}$ より $(\\sqrt2)^8\\{\\cos(-2\\pi)+i\\sin(-2\\pi)\\}=16$. "
            "(2) $\\cos\\dfrac{2\\pi}{3}+i\\sin\\dfrac{2\\pi}{3}$ の $10$ 乗で, 角は $\\dfrac{20\\pi}{3}=6\\pi+\\dfrac{2\\pi}{3}$. よって $\\dfrac{-1+\\sqrt3\\,i}{2}$.\n\n"
            "**答3** $(-1+3i)e^{(-1+3i)x}$.\n\n"
            "**答4** $\\cos 2x+i\\sin 2x=(\\cos x+i\\sin x)^2=(\\cos^2x-\\sin^2x)+2i\\sin x\\cos x$. 実部と虚部を比べて $\\cos 2x=\\cos^2x-\\sin^2x$, $\\sin 2x=2\\sin x\\cos x$.")


def tab_euler():
    _eu_formula()
    _eu_figure()
    _eu_moivre()
    _eu_deriv()
    _eu_practice()


# ------------------------------------------------------------
# コラム べき級数
# ------------------------------------------------------------
def atan_sum(x, n):
    """tan⁻¹ x のマクローリン級数の, はじめの n 項の和"""
    return sum((-1) ** k * x ** (2 * k + 1) / (2 * k + 1) for k in range(n))


def sci(v):
    """1.2e-05 → 1.2 × 10^{-5}"""
    m, e = f"{v:.1e}".split("e")
    return f"${m}\\times 10^{{{int(e)}}}$"


PIS = {
    "$x=1$ を代入": lambda n: 4 * atan_sum(1.0, n),
    "$x=\\dfrac{1}{\\sqrt3}$ を代入": lambda n: 6 * atan_sum(3 ** -0.5, n),
    "マチンの公式": lambda n: 16 * atan_sum(1 / 5, n) - 4 * atan_sum(1 / 239, n),
}


def tab_column():
    st.subheader("べき級数で $\\pi$ を計算する")
    st.markdown("$\\tan^{-1}x$ のマクローリン展開を使うと, $\\pi$ の値を, 四則計算だけで求められる.")
    st.latex(r"\tan^{-1}x=x-\frac13x^3+\frac15x^5-\frac17x^7+\cdots")
    st.markdown("この展開は $x=1$ でも成り立つことが知られている. $\\tan^{-1}1=\\dfrac{\\pi}{4}$ なので")
    st.latex(r"\frac{\pi}{4}=1-\frac13+\frac15-\frac17+\cdots")
    st.markdown("美しい式だが, 収束がとても遅い. $x$ が $0$ に近いほど収束は速いので, マチンは次の等式を使った.")
    st.latex(r"\frac{\pi}{4}=4\tan^{-1}\frac15-\tan^{-1}\frac{1}{239}")
    st.subheader("収束の速さを比べる")
    n = st.slider("級数の項の数 $n$", 1, 20, 5, key="pi_n")
    fig = go.Figure()
    k = np.arange(1, 21)
    rows = []
    for (name, f), col, lab in zip(PIS.items(), (C1, C3, C4), ("x = 1", "x = 1/√3", "マチンの公式")):
        err = np.array([max(abs(f(int(j)) - PI), 1e-16) for j in k])
        fig.add_trace(_dots(k.astype(float), np.log10(err), lab, col))
        rows.append(f"| {name} | ${f(n):.12f}$ | {sci(abs(f(n) - PI))} |")
    fig.add_trace(_line([n, n], [-16, 1], None, GRAY, 1.5, "dot"))
    layout(fig, height=340, xlab="項の数 n", ylab="誤差(10 の何乗か)")
    show(fig, key="pi_fig")
    st.markdown("| 方法 | " + f"${n}$ 項までの値 | 誤差 |\n|:-:|:-:|:-:|\n" + "\n".join(rows) + "\n| $\\pi$ | $3.141592653590$ | |")
    st.caption("マチンの公式では, 10 項ほどで, ふつうの計算機の精度(約 15 けた)に達する.")
    st.subheader("べき級数の歴史から")
    st.markdown(
        "- $\\tan^{-1}x$ の展開は, インドのマーダヴァに始まる学派で15世紀ごろまでに知られていた. ヨーロッパでは, グレゴリー(1671年)とライプニッツ(1673年)が, それぞれ独立に発見した.\n"
        "- マチンは1706年に, 上の等式を使って $\\pi$ を小数点以下100けたまで計算した.\n"
        "- テイラーは1715年の著書で, 一般の関数の展開を発表した.\n"
        "- オイラーは1748年の著書『無限解析入門』で, 指数関数や三角関数を級数で扱い, $e^{ix}=\\cos x+i\\sin x$ を示した.")
    st.subheader("考えてみよう")
    st.markdown("**問1** $\\tan\\theta=\\dfrac15$ のとき, 2倍角の公式を2回使って $\\tan 4\\theta$ を求めよ.\n\n**問2** 問1の結果と加法定理から, $\\tan\\left(4\\theta-\\dfrac{\\pi}{4}\\right)$ を求め, マチンの等式を導け.")
    if answer("pr_pi"):
        st.markdown(
            "**答1** $\\tan 2\\theta=\\dfrac{2\\cdot\\frac15}{1-\\frac{1}{25}}=\\dfrac{5}{12}$, $\\tan 4\\theta=\\dfrac{2\\cdot\\frac{5}{12}}{1-\\frac{25}{144}}=\\dfrac{120}{119}$.\n\n"
            "**答2** $\\tan\\left(4\\theta-\\dfrac{\\pi}{4}\\right)=\\dfrac{\\frac{120}{119}-1}{1+\\frac{120}{119}}=\\dfrac{1}{239}$. "
            f"$4\\theta=4\\tan^{{-1}}\\dfrac15\\fallingdotseq {4 * atan(0.2):.3f}$ は $\\dfrac{{\\pi}}{{4}}\\fallingdotseq {PI / 4:.3f}$ に近く, $4\\theta-\\dfrac{{\\pi}}{{4}}$ は $-\\dfrac{{\\pi}}{{2}}$ と $\\dfrac{{\\pi}}{{2}}$ の間にある. "
            "よって $4\\tan^{-1}\\dfrac15-\\dfrac{\\pi}{4}=\\tan^{-1}\\dfrac{1}{239}$.")
