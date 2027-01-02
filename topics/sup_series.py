"""数学IIIA 1章 の補章(教科書II 5章 1節): マクローリンの定理と誤差の限界, いろいろな数列の極限, いろいろな級数, べき級数の収束半径, マクローリン展開"""
from math import factorial, lgamma, log

import numpy as np
import plotly.graph_objects as go
import streamlit as st

from common import C1, C2, C3, C4, GRAY, layout, show
from topics.int_basic import _dot, _line
from topics.practice import answer
from topics.series_basic import _bar, _dots, clip


# ------------------------------------------------------------
# 補章 マクローリンの定理と誤差の限界
# ------------------------------------------------------------
def _rm_thm():
    st.subheader("マクローリンの定理")
    st.markdown("$n$ 次式による近似では, もとの関数との差を $\\varepsilon_n$ と書いた. ここでは, 差を**式で表して**, その大きさを見積もる.")
    st.info("関数 $f(x)$ は, $0$ を含む区間 $I$ で $n$ 回微分可能とする. $I$ に含まれる任意の $x$ に対して, 次の等式を満たす $\\theta$ がある.")
    st.latex(r"""\begin{aligned}
f(x)&=f(0)+f'(0)x+\frac{f''(0)}{2!}x^2+\cdots\\
&\qquad+\frac{f^{(n-1)}(0)}{(n-1)!}x^{n-1}+R_n\\
R_n&=\frac{f^{(n)}(\theta x)}{n!}x^n\qquad(0<\theta<1)
\end{aligned}""")
    st.markdown("これを**マクローリンの定理**といい, $R_n$ を**剰余項**(ラグランジュの剰余項)という. $n=1$ のときは $f(x)=f(0)+f'(\\theta x)x$ で, 平均値の定理そのものである. $\\theta$ は, $x$ と $n$ によって変わる.")
    with st.expander("証明(ロルの定理を使う)"):
        st.markdown("$x\\neq 0$ を定数とみて, $0$ と $x$ の間の $t$ の関数 $\\varphi(t)$ を")
        st.latex(r"""\begin{aligned}
\varphi(t)&=f(x)-\sum_{k=0}^{n-1}\frac{f^{(k)}(t)}{k!}(x-t)^k\\
&\qquad-R_n\left(\frac{x-t}{x}\right)^n
\end{aligned}""")
        st.markdown("とおく. $R_n$ の決め方から $\\varphi(0)=0$, また $\\varphi(x)=f(x)-f(x)=0$ である. ロルの定理より, $\\varphi'(c)=0$ となる $c$ が $0$ と $x$ の間にある. $\\varphi'(t)$ を計算すると, 和の部分は隣どうしの項が打ち消し合って")
        st.latex(r"\varphi'(t)=-\frac{f^{(n)}(t)}{(n-1)!}(x-t)^{n-1}+\frac{nR_n}{x^n}(x-t)^{n-1}")
        st.markdown("$t=c$ とし, $(x-c)^{n-1}\\neq 0$ で割ると $R_n=\\dfrac{f^{(n)}(c)}{n!}x^n$. $c=\\theta x$ $(0<\\theta<1)$ とおけばよい. $x=0$ のときは明らかである.")
    with st.container(border=True):
        st.markdown("**例1** $f(x)=\\dfrac{1}{1+x}$ $(x>-1)$ に, $n=3$ として適用する. $f'(x)=-\\dfrac{1}{(1+x)^2}$, $f''(x)=\\dfrac{2}{(1+x)^3}$, $f'''(x)=-\\dfrac{6}{(1+x)^4}$ なので")
        st.latex(r"\frac{1}{1+x}=1-x+x^2-\frac{x^3}{(1+\theta x)^4}\qquad(0<\theta<1)")


# 名前 → (f, 係数, 剰余項 R_n(桁落ちしないように級数の続きで計算), θ, x の範囲, y の範囲)
def _tail(c, x, n, m=400):
    return float(sum(c(k) * x ** k for k in range(n, n + m)))


RM = {
    "$e^x$": (np.exp, lambda k: np.exp(-lgamma(k + 1)), lambda x, n, R: log(R * factorial(n) / x ** n) / x, (-2.0, 2.0), (-1.5, 8)),
    "$\\log(1+x)$": (np.log1p, lambda k: 0.0 if k == 0 else (-1.0) ** (k - 1) / k, lambda x, n, R: ((-((-x) ** n) / (n * R)) ** (1 / n) - 1) / x, (-0.9, 0.9), (-2.5, 1.5)),
    "$\\dfrac{1}{1-x}$": (lambda x: 1 / (1 - x), lambda k: 1.0, lambda x, n, R: (1 - (1 - x) ** (1 / (n + 1))) / x, (-0.9, 0.9), (-1, 8)),
}


def _rm_fig():
    st.subheader("$\\theta$ の値をさがす")
    name = st.radio("関数 $f(x)$", list(RM), horizontal=True, key="rmd_f")
    f, c, th, xr, yr = RM[name]
    c1, c2 = st.columns(2)
    with c1:
        n = st.slider("$n$", 1, 8, 3, key="rmd_n")
    with c2:
        x = st.slider("$x$", xr[0], xr[1], 0.8, 0.1, key=f"rmd_x_{name}")
    u = np.linspace(xr[0], xr[1], 400)
    P = sum(c(k) * u ** k for k in range(n)) + 0.0 * u
    fig = go.Figure()
    fig.add_trace(_line(u, clip(f(u), *yr), "y = f(x)", C1, 3.5))
    fig.add_trace(_line(u, clip(P, *yr), f"{n - 1}次までの式", C4, 2.5))
    if abs(x) > 1e-9:
        R = _tail(c, x, n)
        fx = float(f(np.float64(x)))
        fig.add_trace(_line([x, x], [fx - R, fx], "剰余項 R_n", C2, 4))
    layout(fig, height=380, xlab="x", ylab="y", xrange=xr, yrange=yr)
    show(fig, key="rmd_fig")
    if abs(x) > 1e-9:
        t = float(th(x, n, R))
        st.markdown(f"$x={x:.1f},\\ n={n}$ のとき $R_{{{n}}}={R:.6g}$, 定理の等式を満たす $\\theta$ は $\\theta={t:.4f}$.")
        st.caption("θ は必ず 0 と 1 の間にある. x や n を変えると θ の値も変わるので, θ を定数と考えてはいけない.")
    else:
        st.markdown("$x=0$ のとき $R_n=0$.")


def _rm_err():
    st.subheader("誤差の限界")
    st.markdown("$n$ 次近似式の誤差 $\\varepsilon_n$ は, 剰余項 $R_{n+1}$ である. $\\theta$ の値はわからなくても, $|R_{n+1}|\\leqq M$ となる定数 $M$ が見つかれば, 誤差は $M$ を超えない. この $M$ を**誤差の限界**という.")
    with st.container(border=True):
        st.markdown("**例2** $\\sin x$ の $x=0$ における $4$ 次までの近似式は $\\sin x\\fallingdotseq x-\\dfrac{x^3}{6}$ ($x^4$ の係数は $0$). $(\\sin x)^{(5)}=\\cos x$ なので, $x=0.2$ のとき")
        st.latex(r"""\begin{aligned}
\sin 0.2&\fallingdotseq 0.2-\frac{0.008}{6}=0.198666\cdots\\
|\varepsilon_4|&=\left|\frac{\cos 0.2\theta}{5!}\cdot 0.2^5\right|\\
&\leqq\frac{0.00032}{120}<0.000003
\end{aligned}""")
        st.markdown(f"実際の値は $\\sin 0.2={np.sin(0.2):.7f}\\cdots$ で, 誤差はこの範囲に入っている.")
    st.warning("誤差の限界は, 誤差そのものではなく「これより大きくはならない」という値である. $|f^{(n+1)}(\\theta x)|$ を, $0<\\theta<1$ でのどの値よりも小さくない数でおきかえる.")


def _rm_practice():
    st.subheader("練習問題")
    st.markdown(
        "**問1** $f(x)=e^{-x}$ に, $n=3$ としてマクローリンの定理を適用せよ.\n\n"
        "**問2** $f(x)=\\dfrac{1}{\\sqrt{1+x}}$ $(x>-1)$ に, $n=2$ としてマクローリンの定理を適用せよ.\n\n"
        "**問3** $\\cos x$ の $3$ 次までの近似式を用いて, $\\cos 0.1$ の近似値と誤差の限界を求めよ.")
    if answer("pr_rmd"):
        st.markdown(
            "**答1** $f'(x)=-e^{-x},\\ f''(x)=e^{-x},\\ f'''(x)=-e^{-x}$ より $e^{-x}=1-x+\\dfrac{x^2}{2}-\\dfrac{e^{-\\theta x}}{6}x^3$ $(0<\\theta<1)$.\n\n"
            "**答2** $f'(x)=-\\dfrac12(1+x)^{-\\frac32},\\ f''(x)=\\dfrac34(1+x)^{-\\frac52}$ より $\\dfrac{1}{\\sqrt{1+x}}=1-\\dfrac12x+\\dfrac38(1+\\theta x)^{-\\frac52}x^2$ $(0<\\theta<1)$.\n\n"
            "**答3** $x^3$ の係数は $0$ なので $\\cos x\\fallingdotseq 1-\\dfrac{x^2}{2}$, $\\cos 0.1\\fallingdotseq 0.995$. $|\\varepsilon_3|=\\left|\\dfrac{\\cos 0.1\\theta}{4!}\\cdot 0.1^4\\right|\\leqq\\dfrac{0.0001}{24}<0.0000042$.")


def tab_remainder():
    _rm_thm()
    _rm_fig()
    _rm_err()
    _rm_practice()


# ------------------------------------------------------------
# 補章 いろいろな数列の極限
# ------------------------------------------------------------
def _qs_fn():
    st.subheader("関数の極限を利用する")
    st.markdown("数列 $\\{a_n\\}$ に対して, $f(n)=a_n$ を満たす関数 $f(x)$ を考える. $x$ が実数の値をとりながら大きくなるとき $f(x)\\to l$ ならば, 自然数だけをとって大きくしても同じ値に近づく.")
    st.info("$\\displaystyle\\lim_{x\\to\\infty}f(x)=l$ ならば $\\displaystyle\\lim_{n\\to\\infty}a_n=l$. ($l=\\pm\\infty$ でもよい)")
    st.markdown("これによって, ロピタルの定理や, $\\dfrac{\\sin x}{x}\\to 1$ などの関数の極限を, 数列に使うことができる.")
    with st.container(border=True):
        st.markdown("**例1** $a_n=n\\log\\left(1+\\dfrac2n\\right)$. $\\dfrac1x=y$ とおくと, $x\\to\\infty$ のとき $y\\to +0$ なので")
        st.latex(r"\lim_{x\to\infty}x\log\left(1+\frac2x\right)=\lim_{y\to +0}\frac{\log(1+2y)}{y}=\lim_{y\to +0}\frac{2}{1+2y}=2")
        st.markdown("よって $\\displaystyle\\lim_{n\\to\\infty}n\\log\\left(1+\\dfrac2n\\right)=2$.")
    st.warning("逆は成り立たない. $a_n=\\sin n\\pi=0$ は $0$ に収束するが, $f(x)=\\sin\\pi x$ は $x\\to\\infty$ のとき振動する.")
    with st.expander("等比数列の極限の証明(二項定理)"):
        st.markdown("$r>1$ のとき, $r=1+h$ $(h>0)$ とおくと, 二項定理から $n\\geqq 2$ で $r^n=(1+h)^n>1+nh$. $n\\to\\infty$ のとき右辺は $\\infty$ に発散するので $r^n\\to\\infty$.")
        st.markdown("$0<|r|<1$ のとき, $\\dfrac{1}{|r|}>1$ なので $\\left(\\dfrac{1}{|r|}\\right)^n\\to\\infty$. よって $|r|^n\\to 0$, したがって $r^n\\to 0$ となる.")


def _qs_speed():
    st.subheader("発散の速さを比べる")
    st.markdown("$\\log n,\\ n^\\lambda\\ (\\lambda>0),\\ a^n\\ (a>1),\\ n!$ は, どれも $\\infty$ に発散する. 速さは, 右にあるものほど速い.")
    st.latex(r"\lim_{n\to\infty}\frac{\log n}{n^\lambda}=0,\quad\lim_{n\to\infty}\frac{n^\lambda}{a^n}=0,\quad\lim_{n\to\infty}\frac{a^n}{n!}=0")
    c1, c2, c3 = st.columns(3)
    with c1:
        kind = st.radio("比べるもの", ["$\\dfrac{n^\\lambda}{a^n}$", "$\\dfrac{a^n}{n!}$"], horizontal=True, key="qs_k")
    with c2:
        lam = st.slider("$\\lambda$", 1, 6, 3, key="qs_l")
    with c3:
        a = st.slider("$a$", 1.5, 8.0, 2.0, 0.5, key="qs_a")
    n = np.arange(1, 41, dtype=float)
    first = "lambda" in kind
    y = np.array([lam * log(k) - k * log(a) if first else k * log(a) - lgamma(k + 1) for k in n])
    y = np.exp(y)
    fig = go.Figure()
    fig.add_trace(_dots(n, y, "比の値"))
    layout(fig, height=340, xlab="n", ylab="", yrange=(0, float(np.max(y)) * 1.1))
    show(fig, key="qs_fig")
    k = int(np.argmax(y)) + 1
    st.markdown(f"値は $n={k}$ のとき最も大きく ${float(np.max(y)):.4g}$ で, その後は $0$ に近づく. $n=40$ のときの値は ${float(y[-1]):.3g}$.")
    st.caption("はじめのうちは分子のほうが速く増えることもある. 極限で決め手になるのは, n が十分大きいところでの増え方である.")
    with st.expander("証明"):
        st.markdown("**$\\dfrac{n^\\lambda}{a^n}\\to 0$** ($\\lambda=2$ の場合) ロピタルの定理を2回使うと")
        st.latex(r"\lim_{x\to\infty}\frac{x^2}{a^x}=\lim_{x\to\infty}\frac{2x}{a^x\log a}=\lim_{x\to\infty}\frac{2}{a^x(\log a)^2}=0")
        st.markdown("ほかの $\\lambda$ でも, 分子の指数が $0$ 以下になるまでくり返せばよい.")
        st.markdown("**$\\dfrac{a^n}{n!}\\to 0$** $N\\geqq 2a$ となる自然数 $N$ を1つとる. $k>N$ ならば $\\dfrac ak<\\dfrac12$ なので, $n>N$ のとき")
        st.latex(r"0<\frac{a^n}{n!}=\frac{a^N}{N!}\cdot\frac{a}{N+1}\cdots\frac an<\frac{a^N}{N!}\left(\frac12\right)^{n-N}\to 0")
        st.markdown("$a$ が負のときも, 絶対値を考えれば $\\dfrac{a^n}{n!}\\to 0$ である.")


def _qs_ex():
    with st.container(border=True):
        st.markdown("**例2** 分母と分子を, **最も速く大きくなるもの**で割る.")
        st.latex(r"\lim_{n\to\infty}\frac{3\cdot 2^n+n^3}{2^n-5n}=\lim_{n\to\infty}\frac{3+\dfrac{n^3}{2^n}}{1-\dfrac{5n}{2^n}}=3")


def _qs_practice():
    st.subheader("練習問題")
    st.markdown(
        "次の数列の極限値を求めよ.\n\n"
        "**問1** (1) $n\\tan\\dfrac2n$　(2) $n\\{\\log(n+3)-\\log n\\}$\n\n"
        "**問2** (1) $\\dfrac{n^3}{2^n}$　(2) $\\dfrac{\\log n}{n}$　(3) $\\dfrac{5^n+2\\cdot n!}{n!-n^2}$")
    if answer("pr_qs"):
        st.markdown(
            "**答1** (1) $\\dfrac1n=y$ とおくと $\\dfrac{\\tan 2y}{y}=2\\cdot\\dfrac{\\sin 2y}{2y}\\cdot\\dfrac{1}{\\cos 2y}\\to 2$. (2) $n\\log\\left(1+\\dfrac3n\\right)$ で, 例1と同じようにして $3$.\n\n"
            "**答2** (1) $0$. (2) $\\displaystyle\\lim_{x\\to\\infty}\\dfrac{\\log x}{x}=\\lim_{x\\to\\infty}\\dfrac1x=0$ より $0$. (3) $n!$ で割ると $\\dfrac{\\frac{5^n}{n!}+2}{1-\\frac{n^2}{n!}}\\to 2$.")


def tab_seqlim():
    _qs_fn()
    _qs_speed()
    _qs_ex()
    _qs_practice()


# ------------------------------------------------------------
# 補章 いろいろな級数
# ------------------------------------------------------------
def _ps_area():
    st.subheader("面積と比べる")
    st.markdown("各項 $\\dfrac{1}{n^p}$ を, 幅 $1$ の長方形の面積とみて, 曲線 $y=\\dfrac{1}{x^p}$ $(p>0)$ と $x$ 軸の間の面積と比べる.")
    side = st.radio("長方形の置き方", ["曲線の上に出る(下から評価)", "曲線の下に入る(上から評価)"], horizontal=True, key="ps_side")
    c1, c2 = st.columns(2)
    with c1:
        p = st.slider("$p$", 0.5, 3.0, 1.0, 0.25, key="ps_p")
    with c2:
        n = st.slider("$n$", 2, 30, 6, key="ps_n")
    I = lambda m: float(np.log(m)) if abs(p - 1) < 1e-9 else (m ** (1 - p) - 1) / (1 - p)             # noqa: E731,E741
    k = np.arange(1, n + 1, dtype=float)
    up = side.startswith("曲線の上")
    fig = go.Figure()
    pos = k + 0.5 if up else k - 0.5
    fig.add_trace(go.Bar(x=pos, y=k ** -p, width=1.0, marker=dict(color=C3, line=dict(color="white", width=1)), opacity=0.45, name="長方形", showlegend=True))
    u = np.linspace(0.3, n + 1.5, 400)
    fig.add_trace(_line(u, np.minimum(u ** -p, 2), "y = 1/xᵖ", C1, 3))
    layout(fig, height=340, xlab="x", ylab="y", xrange=(0, n + 1.5), yrange=(0, 1.5))
    show(fig, key="ps_fig")
    S = float(np.sum(k ** -p))
    pt = "" if abs(p - 1) < 1e-9 else f"^{{{p:g}}}"
    if up:
        st.markdown(f"$S_{{{n}}}={S:.4f}>\\displaystyle\\int_1^{{{n + 1}}}\\dfrac{{1}}{{x{pt}}}\\,dx={I(n + 1):.4f}$")
    else:
        st.markdown(f"$S_{{{n}}}={S:.4f}<1+\\displaystyle\\int_1^{{{n}}}\\dfrac{{1}}{{x{pt}}}\\,dx={1 + I(n):.4f}$")
    st.caption("上に出る置き方では k 番目の長方形を [k, k + 1] に, 下に入る置き方では [k − 1, k] に置く. 下に入る置き方では, 1番目の長方形だけは曲線と比べず, 面積 1 のまま使う.")
    with st.container(border=True):
        st.markdown("**例1** $\\displaystyle\\sum_{n=1}^\\infty\\dfrac1n$ は発散する. $S_n>\\displaystyle\\int_1^{n+1}\\dfrac1x\\,dx=\\log(n+1)\\to\\infty$.")
    with st.container(border=True):
        st.markdown("**例2** $\\displaystyle\\sum_{n=1}^\\infty\\dfrac{1}{n^3}$ は収束する.")
        st.latex(r"S_n<1+\int_1^n\frac{1}{x^3}\,dx=1+\left[-\frac{1}{2x^2}\right]_1^n=\frac32-\frac{1}{2n^2}<\frac32")
    st.markdown("同じように計算すると, 次のことがわかる.")
    st.info("$\\displaystyle\\sum_{n=1}^\\infty\\dfrac{1}{n^p}$ は, $p>1$ のとき収束し, $0<p\\leqq 1$ のとき発散する.")


def _ps_pos():
    st.subheader("正項級数")
    st.markdown("すべての項が $0$ 以上である級数を**正項級数**という. 部分和は $S_1\\leqq S_2\\leqq S_3\\leqq\\cdots$ と増加するので, 振動することはない. 次のどちらかになることが知られている.")
    st.markdown("- $S_n$ がいくらでも大きくなるとき, $\\infty$ に発散する.\n- すべての $n$ で $S_n\\leqq C$ となる定数 $C$ があるとき, 収束する(和は $C$ 以下).")
    st.markdown("**比べて判定する** すべての $n$ で $0\\leqq a_n\\leqq b_n$ のとき")
    st.latex(r"""\begin{aligned}
&\sum_{n=1}^\infty b_n\ \text{が収束}\ \Longrightarrow\ \sum_{n=1}^\infty a_n\ \text{も収束}\\
&\sum_{n=1}^\infty a_n\ \text{が発散}\ \Longrightarrow\ \sum_{n=1}^\infty b_n\ \text{も発散}
\end{aligned}""")
    with st.container(border=True):
        st.markdown("**例3** $\\displaystyle\\sum_{n=1}^\\infty\\dfrac{1}{2^n+n}$ は, $\\dfrac{1}{2^n+n}<\\dfrac{1}{2^n}$ で, 等比級数 $\\displaystyle\\sum_{n=1}^\\infty\\dfrac{1}{2^n}$ が収束するので収束する.")
        st.markdown("**例4** $\\displaystyle\\sum_{n=1}^\\infty\\dfrac{1}{2n-1}$ は, $\\dfrac{1}{2n-1}>\\dfrac{1}{2n}$ で, $\\displaystyle\\sum_{n=1}^\\infty\\dfrac{1}{2n}$ が発散するので発散する.")
    st.warning("「発散する級数より小さい」「収束する級数より大きい」ことがわかっても, 何も判定できない. 不等号の向きに注意する.")


def _ps_abs():
    st.subheader("負の項を含む級数")
    st.info("$\\displaystyle\\sum_{n=1}^\\infty|a_n|$ が収束すれば, $\\displaystyle\\sum_{n=1}^\\infty a_n$ も収束する.")
    with st.container(border=True):
        st.markdown("**例5** $\\displaystyle\\sum_{n=1}^\\infty\\dfrac{\\cos n}{2^n}$ は, $\\left|\\dfrac{\\cos n}{2^n}\\right|\\leqq\\dfrac{1}{2^n}$ なので収束する.")
    st.markdown("逆は成り立たない. 例えば $1-\\dfrac12+\\dfrac13-\\dfrac14+\\cdots$ は $\\log 2$ に収束するが, 絶対値をとった $1+\\dfrac12+\\dfrac13+\\cdots$ は発散する.")


def _ps_practice():
    st.subheader("練習問題")
    st.markdown(
        "次の級数の収束・発散を調べよ.\n\n"
        "**問1** $\\displaystyle\\sum_{n=1}^\\infty\\dfrac{1}{\\sqrt[3]{n}}$ (曲線 $y=\\dfrac{1}{\\sqrt[3]{x}}$ の面積と比べよ)\n\n"
        "**問2** (1) $\\displaystyle\\sum_{n=1}^\\infty\\dfrac{1}{n^3+2n}$　(2) $\\displaystyle\\sum_{n=1}^\\infty\\dfrac{n+1}{n^2}$\n\n"
        "**問3** $\\displaystyle\\sum_{n=1}^\\infty\\dfrac{(-1)^n}{n\\sqrt n+1}$")
    if answer("pr_ps"):
        st.markdown(
            "**答1** $S_n>\\displaystyle\\int_1^{n+1}x^{-\\frac13}\\,dx=\\dfrac32\\left\\{(n+1)^{\\frac23}-1\\right\\}\\to\\infty$ なので発散.\n\n"
            "**答2** (1) $\\dfrac{1}{n^3+2n}<\\dfrac{1}{n^3}$ で, $\\displaystyle\\sum\\dfrac{1}{n^3}$ は収束するので収束. (2) $\\dfrac{n+1}{n^2}>\\dfrac{n}{n^2}=\\dfrac1n$ で, $\\displaystyle\\sum\\dfrac1n$ は発散するので発散.\n\n"
            "**答3** 絶対値は $\\dfrac{1}{n\\sqrt n+1}<\\dfrac{1}{n^{\\frac32}}$ で, $\\dfrac32>1$ より $\\displaystyle\\sum\\dfrac{1}{n^{\\frac32}}$ は収束する. よって収束.")


def tab_series2():
    _ps_area()
    _ps_pos()
    _ps_abs()
    _ps_practice()


# ------------------------------------------------------------
# 補章 べき級数の収束半径
# ------------------------------------------------------------
def _cr_def():
    st.subheader("収束半径")
    st.markdown("べき級数 $\\displaystyle\\sum_{n=0}^\\infty a_nx^n$ が $x=\\alpha$ $(\\alpha\\neq 0)$ で収束すれば, $|x|<|\\alpha|$ であるすべての $x$ で収束する.")
    with st.expander("理由"):
        st.markdown("$x=\\alpha$ で収束するので $a_n\\alpha^n\\to 0$. よって, すべての $n$ で $|a_n\\alpha^n|\\leqq C$ となる定数 $C$ がある. このとき")
        st.latex(r"|a_nx^n|=|a_n\alpha^n|\left|\frac x\alpha\right|^n\leqq C\left|\frac x\alpha\right|^n")
        st.markdown("右辺は公比 $\\left|\\dfrac x\\alpha\\right|<1$ の等比数列で, その級数は収束する. 比べて $\\displaystyle\\sum|a_nx^n|$ も収束し, したがって $\\displaystyle\\sum a_nx^n$ も収束する.")
    st.markdown("このことから, 次のような $R$ が定まる. $R$ を**収束半径**という.")
    st.latex(r"|x|<R\ \text{のとき収束},\qquad|x|>R\ \text{のとき発散}")
    st.markdown("すべての $x$ で収束するときは $R=\\infty$, $x=0$ でしか収束しないときは $R=0$ とする. $x=\\pm R$ では, 収束することも発散することもある.")
    with st.container(border=True):
        st.markdown("**例1** $1+3x^2+9x^4+\\cdots+3^nx^{2n}+\\cdots$ は, 公比 $3x^2$ の等比級数なので, $3x^2<1$ のとき, すなわち $|x|<\\dfrac{1}{\\sqrt3}$ のときに限り収束する. よって $R=\\dfrac{1}{\\sqrt3}$.")
        st.markdown("**例2** $\\displaystyle\\sum_{n=0}^\\infty n!\\,x^n$ は $R=0$. $x\\neq 0$ とすると, $\\dfrac{1}{|n!\\,x^n|}=\\dfrac{(1/|x|)^n}{n!}\\to 0$ より $|n!\\,x^n|\\to\\infty$ となり, 項が $0$ に近づかないからである.")


# 名前 → (R, a_k, もとの関数, 導関数, 0 から x までの積分)
CR = {
    "$1-x+x^2-x^3+\\cdots$": (1.0, lambda k: (-1.0) ** k, lambda x: 1 / (1 + x), lambda x: -1 / (1 + x) ** 2, np.log1p, r"\dfrac{1}{1+x}", r"-\dfrac{1}{(1+x)^2}", r"\log(1+x)"),
    "$1+2x+4x^2+8x^3+\\cdots$": (0.5, lambda k: 2.0 ** k, lambda x: 1 / (1 - 2 * x), lambda x: 2 / (1 - 2 * x) ** 2, lambda x: -np.log(1 - 2 * x) / 2, r"\dfrac{1}{1-2x}", r"\dfrac{2}{(1-2x)^2}", r"-\dfrac12\log(1-2x)"),
    "$1-x^2+x^4-x^6+\\cdots$": (1.0, lambda k: [1.0, 0, -1.0, 0][k % 4], lambda x: 1 / (1 + x * x), lambda x: -2 * x / (1 + x * x) ** 2, np.arctan, r"\dfrac{1}{1+x^2}", r"-\dfrac{2x}{(1+x^2)^2}", r"\tan^{-1}x"),
}


def _cr_term():
    st.subheader("べき級数の微分・積分")
    st.markdown("収束半径を $R$ とする. $|x|<R$ で $f(x)=a_0+a_1x+a_2x^2+\\cdots$ とおくと, 整式と同じように, **項ごとに**微分・積分できることが知られている.")
    st.latex(r"""\begin{aligned}
f'(x)&=a_1+2a_2x+3a_3x^2+\cdots\\
&\qquad+na_nx^{n-1}+\cdots\\
\int_0^xf(t)\,dt&=a_0x+\frac{a_1}{2}x^2+\frac{a_2}{3}x^3+\cdots\\
&\qquad+\frac{a_n}{n+1}x^{n+1}+\cdots
\end{aligned}""")
    st.markdown("どちらの収束半径も, もとと同じ $R$ である.")
    name = st.radio("べき級数", list(CR), key="crd_f")
    R, a, f0, f1, f2, t0, t1, t2 = CR[name]
    c1, c2 = st.columns(2)
    with c1:
        m = st.radio("かくもの", ["もとの級数", "項ごとに微分", "項ごとに積分"], key="crd_m")
    with c2:
        n = st.slider("$x^n$ の項まで", 1, 40, 6, key="crd_n")
    i = ["もとの級数", "項ごとに微分", "項ごとに積分"].index(m)
    f, t = [(f0, t0), (f1, t1), (f2, t2)][i]
    w = 1.5 * R
    u = np.linspace(-w, w, 900)
    b = (lambda k: a(k)) if i == 0 else (lambda k: (k + 1) * a(k + 1)) if i == 1 else (lambda k: a(k - 1) / k if k else 0.0)
    y = (-6, 6) if i < 2 else (-2.5, 2.5)
    with np.errstate(all="ignore"):
        P = sum(b(k) * u ** k for k in range(n + 1)) + 0.0 * u
    k = 1 + u > 0.02 if "1+x}" in t0 else 1 - 2 * u > 0.02 if "2x" in t0 else u == u         # もとの関数が定義される範囲
    fig = go.Figure()
    fig.add_trace(_line(u[k], clip(f(u[k]), *y), "和の関数", C1, 4))
    fig.add_trace(_line(u, clip(P, *y), f"{n}次までの和", C4, 2.5))
    for s in (-1, 1):
        fig.add_trace(_line([s * R, s * R], list(y), "x = ±R" if s < 0 else None, GRAY, 1.5, "dot"))
    layout(fig, height=380, xlab="x", ylab="y", xrange=(-w, w), yrange=y)
    show(fig, key="crd_fig")
    st.markdown(f"$|x|<{'1' if R == 1 else chr(92) + 'dfrac12'}$ のとき, 和は ${t}$.")
    st.caption("2本の点線の間では, 項をふやすほど重なる. 外側ではかえって離れていく. 微分しても積分しても, 点線の位置は変わらない.")


def _cr_ex():
    with st.container(border=True):
        st.markdown("**例3** $|x|<1$ のとき $\\dfrac{1}{1-x^2}=1+x^2+x^4+\\cdots$. 左辺は $\\dfrac12\\left(\\dfrac{1}{1+x}+\\dfrac{1}{1-x}\\right)$ と変形できるので, 両辺を $0$ から $x$ まで積分すると")
        st.latex(r"""\begin{aligned}
&\frac12\log\frac{1+x}{1-x}\\
&=x+\frac{x^3}{3}+\frac{x^5}{5}+\cdots+\frac{x^{2n+1}}{2n+1}+\cdots
\end{aligned}""")


def _cr_practice():
    st.subheader("練習問題")
    st.markdown(
        "**問1** 次のべき級数の収束半径を求めよ. (1) $1-\\dfrac x5+\\dfrac{x^2}{25}-\\cdots+\\dfrac{(-1)^nx^n}{5^n}+\\cdots$　(2) $1+8x^3+64x^6+\\cdots+8^nx^{3n}+\\cdots$\n\n"
        "**問2** $|x|<\\dfrac13$ のとき $\\dfrac{1}{1-3x}=1+3x+9x^2+\\cdots$ である. 両辺を微分して, $\\dfrac{1}{(1-3x)^2}$ をべき級数で表せ.\n\n"
        "**問3** $|x|<1$ のとき, $\\displaystyle\\int_0^x\\dfrac{1}{1+t^3}\\,dt$ をべき級数で表せ.")
    if answer("pr_crd"):
        st.markdown(
            "**答1** (1) 公比 $-\\dfrac x5$ の等比級数で, $|x|<5$ のとき収束. $R=5$. (2) 公比 $8x^3$ で, $|8x^3|<1$ より $|x|<\\dfrac12$. $R=\\dfrac12$.\n\n"
            "**答2** $\\dfrac{3}{(1-3x)^2}=3+18x+81x^2+\\cdots+n\\cdot 3^nx^{n-1}+\\cdots$. $3$ で割って $\\dfrac{1}{(1-3x)^2}=1+6x+27x^2+\\cdots+(n+1)3^nx^n+\\cdots$.\n\n"
            "**答3** $\\dfrac{1}{1+t^3}=1-t^3+t^6-\\cdots$ を項ごとに積分して $x-\\dfrac{x^4}{4}+\\dfrac{x^7}{7}-\\cdots+\\dfrac{(-1)^n}{3n+1}x^{3n+1}+\\cdots$.")


def tab_radius():
    _cr_def()
    _cr_term()
    _cr_ex()
    _cr_practice()


# ------------------------------------------------------------
# 補章 マクローリン展開
# ------------------------------------------------------------
def _mr_thm():
    st.subheader("展開できるための条件")
    st.markdown("関数 $f(x)$ は, $0$ を含む区間で何回でも微分可能とする. マクローリンの定理から, $n-1$ 次までの和と $f(x)$ の差は剰余項 $R_n$ である. したがって")
    st.info("$\\displaystyle\\lim_{n\\to\\infty}R_n=0$ となる $x$ では, マクローリン級数は収束して, その和は $f(x)$ に等しい.")
    with st.container(border=True):
        st.markdown("**例1** $\\sin x$ は, **すべての実数** $x$ でマクローリン展開できる. 何回微分しても $\\pm\\sin x,\\ \\pm\\cos x$ のどれかなので, $|f^{(n)}(\\theta x)|\\leqq 1$. よって")
        st.latex(r"|R_n|=\left|\frac{f^{(n)}(\theta x)}{n!}x^n\right|\leqq\frac{|x|^n}{n!}\to 0\quad(n\to\infty)")
        st.markdown("最後は, 補章「いろいろな数列の極限」の $\\dfrac{a^n}{n!}\\to 0$ を使った. $\\cos x$ も同じである.")


def _mr_fig():
    x = st.slider("$|x|$", 0.5, 12.0, 6.0, 0.5, key="mrd_x")
    n = np.arange(0, 41, dtype=float)
    y = np.exp(np.array([k * log(x) - lgamma(k + 1) for k in n]))
    fig = go.Figure()
    fig.add_trace(_bar(n, y, "|x|ⁿ / n!", C1))
    layout(fig, height=320, xlab="n", ylab="", yrange=(0, float(np.max(y)) * 1.1))
    show(fig, key="mrd_fig")
    k = next((int(j) for j in n if j > x and y[int(j)] < 0.001), None)
    st.markdown(f"$|x|={x:g}$ のとき, $\\dfrac{{|x|^n}}{{n!}}$ が $0.001$ より小さくなるのは " + (f"$n={k}$ から." if k else "$n>40$ のとき."))
    st.caption("|x| が大きいと, はじめは増えるが, n が |x| をこえると減りはじめ, 0 に近づく. 遠くの x ほど, 多くの項が必要になる.")


def _mr_log():
    with st.container(border=True):
        st.markdown("**例2** $f(x)=\\log(1+x)$ では $f^{(n)}(x)=\\dfrac{(-1)^{n-1}(n-1)!}{(1+x)^n}$. $0\\leqq x\\leqq 1$ のとき, $1+\\theta x\\geqq 1$ なので")
        st.latex(r"|R_n|=\frac{1}{n}\left(\frac{x}{1+\theta x}\right)^n\leqq\frac{x^n}{n}\leqq\frac1n\to 0")
        st.markdown("特に $x=1$ とすると, 次の等式が得られる.")
        st.latex(r"\log 2=1-\frac12+\frac13-\frac14+\cdots")
    st.warning("マクローリン級数が収束しても, その和が $f(x)$ に等しいとは限らない. 等しいことは, $R_n\\to 0$ を示してはじめていえる.")


def _mr_practice():
    st.subheader("練習問題")
    st.markdown(
        "**問1** $f(x)=e^{-x}$ について, 次の問いに答えよ. (1) $R_n$ を求め, $|R_n|\\leqq e^{|x|}\\dfrac{|x|^n}{n!}$ を示せ.　(2) すべての実数 $x$ でマクローリン展開できることを示し, 展開式を書け.\n\n"
        "**問2** $f(x)=\\cos 2x$ について, $|R_n|\\leqq\\dfrac{|2x|^n}{n!}$ を示し, マクローリン展開せよ.")
    if answer("pr_mrd"):
        st.markdown(
            "**答1** (1) $f^{(n)}(x)=(-1)^ne^{-x}$ より $R_n=\\dfrac{(-1)^ne^{-\\theta x}}{n!}x^n$. $-\\theta x\\leqq|x|$ なので $e^{-\\theta x}\\leqq e^{|x|}$. (2) $x$ を1つ決めると $e^{|x|}$ は定数で, $\\dfrac{|x|^n}{n!}\\to 0$ なので $R_n\\to 0$. $e^{-x}=1-x+\\dfrac{x^2}{2!}-\\cdots+\\dfrac{(-1)^n}{n!}x^n+\\cdots$.\n\n"
            "**答2** $f^{(n)}(x)$ は $\\pm 2^n\\cos 2x,\\ \\pm 2^n\\sin 2x$ のどれかなので $|f^{(n)}(\\theta x)|\\leqq 2^n$. よって $|R_n|\\leqq\\dfrac{2^n|x|^n}{n!}=\\dfrac{|2x|^n}{n!}\\to 0$. $\\cos 2x=1-\\dfrac{4}{2!}x^2+\\dfrac{16}{4!}x^4-\\cdots+\\dfrac{(-1)^n4^n}{(2n)!}x^{2n}+\\cdots$.")


def tab_maclaurin():
    _mr_thm()
    _mr_fig()
    _mr_log()
    _mr_practice()
