"""数学IIA 2章 1節 4. 関数の最大・最小, 5. 不定形の極限"""
import numpy as np
import plotly.graph_objects as go
import streamlit as st

from common import C1, C2, C3, C4, GRAY, layout, show
from topics.appl_extrema import sign_table


def _line(x, y, name=None, color=C1, width=3, dash="solid"):
    return go.Scatter(x=x, y=y, mode="lines", line=dict(color=color, width=width, dash=dash), name=name, showlegend=name is not None)


def _dots(x, y, name, color):
    return go.Scatter(x=x, y=y, mode="markers", marker=dict(color=color, size=12), name=name)


# ------------------------------------------------------------
# 4. 関数の最大・最小
# ------------------------------------------------------------
# 名前 → (関数, f'(x) = 0 となる x, 動かせる範囲)
MAXF = {
    "$x^3-3x$": (lambda x: x ** 3 - 3 * x, [-1.0, 1.0], -2.5, 2.5),
    "$xe^{-x}$": (lambda x: x * np.exp(-x), [1.0], -0.5, 5.0),
    "$x+\\sqrt2\\cos x$": (lambda x: x + np.sqrt(2) * np.cos(x), [float(np.pi / 4), float(3 * np.pi / 4), float(9 * np.pi / 4)], 0.0, 7.0),
}


def extremes(f, crit, a, b):
    """閉区間 [a, b] での (最大値, それをとる x のリスト, 最小値, x のリスト)。候補は両端と, 区間の中の f'(x) = 0 の点"""
    xs = [a, b] + [c for c in crit if a < c < b]
    ys = [float(f(x)) for x in xs]
    M, m = max(ys), min(ys)
    return M, sorted({x for x, y in zip(xs, ys) if abs(y - M) < 1e-9}), m, sorted({x for x, y in zip(xs, ys) if abs(y - m) < 1e-9})


def _closed():
    st.subheader("閉区間での最大・最小")
    st.markdown("閉区間 $a\\leqq x\\leqq b$ で連続な関数は, 必ず最大値と最小値をとる. それらをとる点は, **区間の中の極値をとる点**か**区間の端**のどちらかなので, "
                "極値と両端の値を比べればよい.")
    name = st.radio("関数 $f(x)$", list(MAXF), horizontal=True, key="mx_f")
    f, crit, lo, hi = MAXF[name]
    a, b = st.slider("区間 $a\\leqq x\\leqq b$", lo, hi, (lo + 0.5, hi - 0.5), 0.1, key=f"mx_ab_{name}")
    if b - a < 0.05:
        st.info("区間に幅をもたせよう.")
        return
    M, xM, m, xm = extremes(f, crit, a, b)
    x, xs = np.linspace(lo, hi, 400), np.linspace(a, b, 300)
    fig = go.Figure()
    fig.add_trace(_line(x, f(x), "グラフ全体", GRAY, 1.5, "dot"))
    fig.add_trace(_line(xs, f(xs), "区間の部分", C1, 4))
    fig.add_trace(_dots(xM, [M] * len(xM), "最大", C2))
    fig.add_trace(_dots(xm, [m] * len(xm), "最小", C3))
    layout(fig, height=380, xlab="x", ylab="y")
    show(fig, key="mx_fig")

    def where(vs):
        return ", ".join(f"$x={v:.2f}$ は{'区間の端' if min(abs(v - a), abs(v - b)) < 1e-9 else '極値の点'}" for v in vs)
    st.markdown(f"- 最大値 ${M + 0.0:.3f}$ ({where(xM)})\n"
                f"- 最小値 ${m + 0.0:.3f}$ ({where(xm)})")
    st.caption("区間を動かすと, 最大・最小をとる点が, 極値の点から区間の端に移ることがある.")


def _max_examples():
    st.subheader("計算のしかた")
    with st.container(border=True):
        st.markdown("**例1** $f(x)=x^3-3x^2+1$ $(-1\\leqq x\\leqq 4)$. $f'(x)=3x(x-2)$ より")
        st.latex(sign_table(["-1", "0", "2", "4"], [1, -1, 1], [("", "-3"), ("0", "1"), ("0", "-3"), ("", "17")], left=False, right=False))
        st.markdown("$x=4$ で最大値 $17$, $x=-1,\\ 2$ で最小値 $-3$ をとる.")
    with st.container(border=True):
        st.markdown("**例2** $f(x)=x-\\log x$ $(x>0)$. $f'(x)=\\dfrac{x-1}{x}$ より")
        st.latex(sign_table(["(0)", "1"], [-1, 1], [("", ""), ("0", "1")], left=False))
        st.markdown("$x=1$ で最小値 $1$ をとる. $x\\to\\infty$ のとき $f(x)\\to\\infty$ なので, **最大値はない**.")
    st.warning("区間が閉区間でないときは, 最大値や最小値がないことがある. 端に近づくときの $f(x)$ のようすも調べよう.")


def _box():
    st.subheader("応用1: 箱の容積")
    st.markdown("1辺 $12\\ \\mathrm{cm}$ の正方形の厚紙の四隅から, 1辺 $x\\ \\mathrm{cm}$ の正方形を切り取って折り曲げ, ふたのない箱をつくる. 容積が最大になる $x$ を求めよう.")
    c1, c2 = st.columns(2)
    with c1:
        x = st.slider("$x$ (cm)", 0.0, 6.0, 1.0, 0.1, key="mx_box")
        fig = go.Figure()
        fig.add_trace(_line([0, 12, 12, 0, 0], [0, 0, 12, 12, 0], "厚紙", GRAY, 2))
        for i, (u, v) in enumerate(((0, 0), (12 - x, 0), (0, 12 - x), (12 - x, 12 - x))):
            fig.add_trace(go.Scatter(x=[u, u + x, u + x, u, u], y=[v, v, v + x, v + x, v], mode="lines", fill="toself", line=dict(color=C2, width=1), name="切り取る部分", showlegend=i == 0))
        fig.add_trace(_line([x, 12 - x, 12 - x, x, x], [x, x, 12 - x, 12 - x, x], "箱の底", C1, 2, "dash"))
        layout(fig, height=330, equal=True, xrange=(-0.5, 12.5), yrange=(-0.5, 12.5))
        show(fig, key="mx_box_fig1")
    with c2:
        t = np.linspace(0, 6, 200)
        V = x * (12 - 2 * x) ** 2
        st.markdown(f"容積 $V={V + 0.0:.1f}\\ \\mathrm{{cm^3}}$")
        fig = go.Figure()
        fig.add_trace(_line(t, t * (12 - 2 * t) ** 2, "V = x(12 − 2x)²"))
        fig.add_trace(_dots([x], [V], "今の x", C2))
        layout(fig, height=300, xlab="x (cm)", ylab="V (cm³)")
        show(fig, key="mx_box_fig2")
    with st.expander("計算で求める"):
        st.markdown("$0<x<6$ で $V=x(12-2x)^2=4x^3-48x^2+144x$. $V'=12x^2-96x+144=12(x-2)(x-6)$.")
        st.latex(sign_table(["(0)", "2", "(6)"], [1, -1], [("", ""), ("0", "128"), ("", "")], left=False, right=False))
        st.markdown("よって, $x=2$ のとき最大で, 容積は $128\\ \\mathrm{cm^3}$.")


def _can():
    st.subheader("応用2: 材料が最も少ない缶")
    st.markdown("容積 $V$ が一定の円柱形の缶で, 表面積が最小になるのは, 底面の半径 $r$ と高さ $h$ がどのような比のときか.")
    r = st.slider("底面の半径 $r$ (cm) — 容積は $350\\ \\mathrm{cm^3}$", 2.0, 7.0, 3.0, 0.1, key="mx_can")
    V = 350.0
    t = np.linspace(2, 7, 200)
    S = 2 * np.pi * r * r + 2 * V / r
    h = V / (np.pi * r * r)
    fig = go.Figure()
    fig.add_trace(_line(t, 2 * np.pi * t ** 2 + 2 * V / t, "表面積 S"))
    fig.add_trace(_dots([r], [S], "今の r", C2))
    layout(fig, height=300, xlab="r (cm)", ylab="S (cm²)")
    show(fig, key="mx_can_fig")
    st.markdown(f"$r={r:g}$, $h={h:.2f}$, $S={S:.1f}$, $\\ \\dfrac{{h}}{{2r}}={h / (2 * r):.2f}$")
    with st.expander("計算で求める"):
        st.markdown("$V=\\pi r^2h$ より $h=\\dfrac{V}{\\pi r^2}$ なので")
        st.latex(r"""\begin{aligned}
S&=2\pi r^2+2\pi rh=2\pi r^2+\frac{2V}{r}\\
\frac{dS}{dr}&=4\pi r-\frac{2V}{r^2}=\frac{2(2\pi r^3-V)}{r^2}
\end{aligned}""")
        st.markdown("$2\\pi r^3=V$ のとき最小になる. このとき $2\\pi r^3=\\pi r^2h$ から $h=2r$, つまり**高さと直径が等しい**缶である.")


def _max_steps():
    st.markdown("**文章題の手順**\n\n"
                "1. 変数 $x$ を決め, 最大・最小を考える量を $x$ の式で表す.\n"
                "2. $x$ のとりうる値の範囲(定義域)を求める.\n"
                "3. 微分して増減表をつくる.")


def _max_ineq():
    st.subheader("不等式の証明")
    st.markdown("$f(x)$ の**最小値が $0$ 以上**であることを示せば, $f(x)\\geqq 0$ が証明できる. (左辺)$-$(右辺)を $f(x)$ とおくとよい.")
    with st.container(border=True):
        st.markdown("**例3** $x>0$ のとき $x-1\\geqq\\log x$ を示す. $f(x)=x-1-\\log x$ とおくと $f'(x)=1-\\dfrac1x=\\dfrac{x-1}{x}$ より")
        st.latex(sign_table(["(0)", "1"], [-1, 1], [("", ""), ("0", "0")], left=False))
        st.markdown("$x=1$ で最小値 $0$ をとるので $f(x)\\geqq 0$, すなわち $x-1\\geqq\\log x$. 等号は $x=1$ のときに成り立つ.")


def _max_practice():
    st.subheader("練習問題")
    st.markdown(
        "**問1** 次の関数の最大値と最小値を求めよ. (1) $f(x)=x^3-12x+2$ $(-3\\leqq x\\leqq 3)$　(2) $f(x)=x\\sqrt{4-x^2}$ $(-2\\leqq x\\leqq 2)$　(3) $f(x)=xe^{-2x}$ $(0\\leqq x\\leqq 2)$\n\n"
        "**問2** 放物線 $y=3-x^2$ と $x$ 軸で囲まれた部分に, 1辺が $x$ 軸上にある長方形を内接させる. 長方形の面積の最大値を求めよ.")
    if st.toggle("解答・解説を表示", key="pr_mx"):
        st.markdown(
            "**答1** (1) $f'(x)=3(x+2)(x-2)$. $f(-3)=11$, $f(-2)=18$, $f(2)=-14$, $f(3)=-7$ より, $x=-2$ で最大値 $18$, $x=2$ で最小値 $-14$.\n\n"
            "(2) $f'(x)=\\sqrt{4-x^2}-\\dfrac{x^2}{\\sqrt{4-x^2}}=\\dfrac{2(2-x^2)}{\\sqrt{4-x^2}}$. $f(\\pm 2)=0$, $f(\\sqrt2)=2$, $f(-\\sqrt2)=-2$ より, $x=\\sqrt2$ で最大値 $2$, $x=-\\sqrt2$ で最小値 $-2$.\n\n"
            "(3) $f'(x)=(1-2x)e^{-2x}$. $f(0)=0$, $f\\left(\\dfrac12\\right)=\\dfrac{1}{2e}$, $f(2)=\\dfrac{2}{e^4}$. $\\dfrac{1}{2e}>\\dfrac{2}{e^4}$ ($e^3>4$)なので, $x=\\dfrac12$ で最大値 $\\dfrac{1}{2e}$, $x=0$ で最小値 $0$.\n\n"
            "**答2** 長方形の右上の頂点を $(x,\\ 3-x^2)$ $(0<x<\\sqrt3)$ とすると, 面積は $S=2x(3-x^2)=6x-2x^3$. $S'=6(1-x^2)$ より $x=1$ のとき最大で, $S=4$.")


def tab_maxmin():
    _closed()
    _max_examples()
    _max_ineq()
    _max_steps()
    _box()
    _can()
    _max_practice()


# ------------------------------------------------------------
# 5. 不定形の極限
# ------------------------------------------------------------
# 名前 → (f/g, f'/g', f, g, 極限値, f'/g' の式)
LH = {
    "$\\dfrac{e^x-1}{\\sin x}$": (lambda x: np.expm1(x) / np.sin(x), lambda x: np.exp(x) / np.cos(x), lambda x: np.expm1(x), np.sin, 1.0, r"\dfrac{e^x}{\cos x}"),
    "$\\dfrac{\\log(1+x)}{2x}$": (lambda x: np.log1p(x) / (2 * x), lambda x: 1 / (2 * (1 + x)), np.log1p, lambda x: 2 * x, 0.5, r"\dfrac{1}{2(1+x)}"),
    "$\\dfrac{1-\\cos 2x}{x^2}$": (lambda x: 2 * (np.sin(x) / x) ** 2, lambda x: np.sin(2 * x) / x, lambda x: 1 - np.cos(2 * x), lambda x: x ** 2, 2.0, r"\dfrac{2\sin 2x}{2x}"),
}


def _theorem():
    st.subheader("不定形とロピタルの定理")
    st.markdown("$x\\to a$ のとき分母も分子も $0$ に近づく $\\dfrac00$ の形や, どちらも限りなく大きくなる $\\dfrac{\\infty}{\\infty}$ の形の極限を, **不定形**の極限という. "
                "不定形の極限には, 次の**ロピタルの定理**が役に立つ.")
    st.info("$f(x)$, $g(x)$ が $x=a$ の近く($x=a$ は除いてよい)で微分可能で $g'(x)\\neq 0$ とする. $\\displaystyle\\lim_{x\\to a}\\dfrac{f(x)}{g(x)}$ が $\\dfrac00$ または $\\dfrac{\\infty}{\\infty}$ の不定形で, "
            "$\\displaystyle\\lim_{x\\to a}\\dfrac{f'(x)}{g'(x)}$ があるならば")
    st.latex(r"\lim_{x\to a}\frac{f(x)}{g(x)}=\lim_{x\to a}\frac{f'(x)}{g'(x)}")
    st.markdown("$x\\to a+0$, $x\\to a-0$, $x\\to\\infty$, $x\\to-\\infty$ の場合や, 右辺が $\\pm\\infty$ の場合にも成り立つ.")
    with st.container(border=True):
        st.markdown("**成り立つ理由** $f(a)=g(a)=0$ で, $f'(x)$, $g'(x)$ が連続, $g'(a)\\neq 0$ の場合は, 微分係数の定義からすぐにわかる.")
        st.latex(r"\frac{f(x)}{g(x)}=\frac{f(x)-f(a)}{g(x)-g(a)}=\frac{\dfrac{f(x)-f(a)}{x-a}}{\dfrac{g(x)-g(a)}{x-a}}\to\frac{f'(a)}{g'(a)}")
        st.markdown("$x=a$ の近くでは, 曲線を接線でおきかえてよいので, 値の比が傾きの比になる. 一般の場合の証明は, 2節の「6. 平均値の定理」で述べる.")


def _lh_figure():
    name = st.radio("関数", list(LH), horizontal=True, key="lh_f")
    q, r, f, g, lim, tex = LH[name]
    w = st.select_slider("$x=0$ のまわりの幅", [1.0, 0.5, 0.2, 0.1, 0.05], value=1.0, key="lh_w")
    x = np.linspace(-0.8, 0.8, 400) * w
    c1, c2 = st.columns(2)
    with c1:
        fig = go.Figure()
        fig.add_trace(_line(x, f(x), "分子 f(x)"))
        fig.add_trace(_line(x, g(x), "分母 g(x)", C3))
        layout(fig, height=320, xlab="x", ylab="y")
        show(fig, key="lh_fig1")
    with c2:
        fig = go.Figure()
        fig.add_trace(_line(x, q(x), "f(x) / g(x)", C1, 4))
        fig.add_trace(_line(x, r(x), "f ′(x) / g ′(x)", C4, 2.5, "dash"))
        fig.add_trace(go.Scatter(x=[0], y=[lim], mode="markers", marker=dict(color="white", size=11, line=dict(color=C2, width=2)), name=f"極限値 {lim:g}"))
        layout(fig, height=320, xlab="x", ylab="y")
        show(fig, key="lh_fig2")
    st.markdown(f"$\\dfrac{{f(x)}}{{g(x)}}$ と $\\dfrac{{f'(x)}}{{g'(x)}}={tex}$ は**別の関数**だが, $x\\to 0$ での極限値は同じ ${lim:g}$ になる.")


def _lh_examples():
    st.subheader("計算のしかた")
    with st.container(border=True):
        st.markdown("**例1** ($\\dfrac00$)")
        st.latex(r"\lim_{x\to 0}\frac{e^{2x}-1}{\sin 3x}=\lim_{x\to 0}\frac{2e^{2x}}{3\cos 3x}=\frac23")
    with st.container(border=True):
        st.markdown("**例2** (くり返し使う) 1回使ってもまだ不定形なら, もう一度使う.")
        st.latex(r"\lim_{x\to 0}\frac{x-\sin x}{x^3}=\lim_{x\to 0}\frac{1-\cos x}{3x^2}=\lim_{x\to 0}\frac{\sin x}{6x}=\frac16")
    with st.container(border=True):
        st.markdown("**例3** ($\\dfrac{\\infty}{\\infty}$)")
        st.latex(r"\lim_{x\to\infty}\frac{\log x}{x}=\lim_{x\to\infty}\frac{\dfrac1x}{1}=0,\qquad \lim_{x\to\infty}\frac{x^2}{e^x}=\lim_{x\to\infty}\frac{2x}{e^x}=\lim_{x\to\infty}\frac{2}{e^x}=0")
    st.warning("使う前に, **不定形であることを必ず確かめる**. $\\displaystyle\\lim_{x\\to 0}\\dfrac{x+1}{\\cos x}=1$ は不定形ではないので, 分母と分子を微分して $\\dfrac{1}{-\\sin x}$ とするのは誤りである. "
               "また, 商の導関数 $\\left(\\dfrac fg\\right)'$ と混同しないこと. 分母と分子を**別々に**微分する.")
    with st.expander("使えない例: $f'(x)/g'(x)$ の極限がない場合"):
        st.markdown("$\\displaystyle\\lim_{x\\to\\infty}\\dfrac{x+\\sin x}{x}$ は $\\dfrac{\\infty}{\\infty}$ だが, 分母と分子を微分した $1+\\cos x$ には極限がない. "
                    "この場合, 定理からは何もいえない. 実際には $1+\\dfrac{\\sin x}{x}\\to 1$ で, 極限値はある.")


def _other_forms():
    st.subheader("積の形の不定形")
    st.markdown("$0\\cdot\\infty$ の形も不定形である. 積を商に直し, $\\dfrac00$ か $\\dfrac{\\infty}{\\infty}$ の形にしてから定理を使う.")
    with st.container(border=True):
        st.markdown("**例4** ($0\\cdot\\infty$)")
        st.latex(r"\lim_{x\to +0}x^2\log x=\lim_{x\to +0}\frac{\log x}{\dfrac{1}{x^2}}=\lim_{x\to +0}\frac{\dfrac1x}{-\dfrac{2}{x^3}}=\lim_{x\to +0}\left(-\frac{x^2}{2}\right)=0")


def _more_forms():
    st.markdown("教科書で扱う形のほかに, $\\infty-\\infty$, $0^0$, $1^\\infty$, $\\infty^0$ の形も不定形である. 式を変形して, $\\dfrac00$ か $\\dfrac{\\infty}{\\infty}$ の形に直せば, ロピタルの定理が使える.")
    st.subheader("計算のしかた")
    with st.container(border=True):
        st.markdown("**例1** ($0^0$) 対数をとる. $y=x^x$ とおくと $\\log y=x\\log x=\\dfrac{\\log x}{\\frac1x}\\to 0$ なので")
        st.latex(r"\lim_{x\to +0}x^x=e^0=1")
    with st.container(border=True):
        st.markdown("**例2** ($\\infty-\\infty$) 通分する.")
        st.latex(r"""\begin{aligned}
\lim_{x\to 0}\left(\frac1x-\frac{1}{e^x-1}\right)&=\lim_{x\to 0}\frac{e^x-1-x}{x(e^x-1)}\\
&=\lim_{x\to 0}\frac{e^x-1}{e^x-1+xe^x}\\
&=\lim_{x\to 0}\frac{e^x}{2e^x+xe^x}=\frac12
\end{aligned}""")


def _growth():
    st.subheader("増え方の比較")
    st.markdown("$x\\to\\infty$ のとき, $\\log x$, $x^n$ ($n$ は正の整数), $e^x$ はどれも限りなく大きくなるが, 増え方の速さがまったく違う.")
    st.latex(r"\lim_{x\to\infty}\frac{\log x}{x^n}=0,\qquad \lim_{x\to\infty}\frac{x^n}{e^x}=0")
    n = st.slider("$n$", 1, 8, 3, key="lh_n")
    x = np.linspace(0, 40, 600)
    y = np.exp(n * np.log(np.maximum(x, 1e-12)) - x)
    top = float(np.exp(n * np.log(n) - n))
    fig = go.Figure()
    fig.add_trace(_line(x, y, f"y = x^{n} / e^x"))
    fig.add_trace(_dots([n], [top], f"最大 (x = {n})", C2))
    layout(fig, height=320, xlab="x", ylab="y")
    show(fig, key="lh_grow_fig")
    st.caption("n を大きくすると, はじめは大きな値になるが, 最後には必ず 0 に近づく. 最大になるのは x = n のとき.")


def _lh_practice():
    st.subheader("練習問題")
    st.markdown(
        "次の極限を求めよ.\n\n"
        "**問1** (1) $\\displaystyle\\lim_{x\\to 0}\\dfrac{e^{2x}-e^{-x}}{\\sin x}$　(2) $\\displaystyle\\lim_{x\\to 1}\\dfrac{\\log x}{x^2-1}$　(3) $\\displaystyle\\lim_{x\\to 0}\\dfrac{1-\\cos 3x}{x^2}$\n\n"
        "**問2** (1) $\\displaystyle\\lim_{x\\to\\infty}\\dfrac{x^2+1}{e^{2x}}$　(2) $\\displaystyle\\lim_{x\\to\\infty}x\\left(\\dfrac{\\pi}{2}-\\tan^{-1}x\\right)$")
    if st.toggle("解答・解説を表示", key="pr_lh"):
        st.markdown(
            "**答1** (1) $\\displaystyle\\lim_{x\\to 0}\\dfrac{2e^{2x}+e^{-x}}{\\cos x}=3$. (2) $\\displaystyle\\lim_{x\\to 1}\\dfrac{\\frac1x}{2x}=\\dfrac12$. "
            "(3) $\\displaystyle\\lim_{x\\to 0}\\dfrac{3\\sin 3x}{2x}=\\lim_{x\\to 0}\\dfrac{9\\cos 3x}{2}=\\dfrac92$.\n\n"
            "**答2** (1) $\\displaystyle\\lim_{x\\to\\infty}\\dfrac{2x}{2e^{2x}}=\\lim_{x\\to\\infty}\\dfrac{1}{2e^{2x}}=0$. "
            "(2) $\\displaystyle\\lim_{x\\to\\infty}\\dfrac{\\frac{\\pi}{2}-\\tan^{-1}x}{\\frac1x}=\\lim_{x\\to\\infty}\\dfrac{-\\frac{1}{1+x^2}}{-\\frac{1}{x^2}}=\\lim_{x\\to\\infty}\\dfrac{x^2}{1+x^2}=1$.")


def tab_lhopital():
    _theorem()
    _lh_figure()
    _lh_examples()
    _other_forms()
    _growth()
    _lh_practice()


# ------------------------------------------------------------
# 5+. 不定形の極限の補足
# ------------------------------------------------------------
def tab_lhopital_extra():
    _more_forms()
    with st.container(border=True):
        st.markdown("**例3** ($1^\\infty$) $y=(1+2x)^{\\frac1x}$ とおくと")
        st.latex(r"\log y=\frac{\log(1+2x)}{x}\ \to\ \lim_{x\to 0}\frac{\dfrac{2}{1+2x}}{1}=2\quad\text{なので}\quad \lim_{x\to 0}(1+2x)^{\frac1x}=e^2")
    st.subheader("練習問題")
    st.markdown("次の極限を求めよ. (1) $\\displaystyle\\lim_{x\\to\\infty}x^{\\frac1x}$　(2) $\\displaystyle\\lim_{x\\to 0}\\left(\\dfrac{1}{\\sin x}-\\dfrac1x\\right)$")
    if st.toggle("解答・解説を表示", key="pr_lhx"):
        st.markdown("(1) $\\log x^{\\frac1x}=\\dfrac{\\log x}{x}\\to 0$ なので, 極限値は $e^0=1$.\n\n"
                    "(2) 通分して, 定理を2回使う.")
        st.latex(r"\lim_{x\to 0}\frac{x-\sin x}{x\sin x}=\lim_{x\to 0}\frac{1-\cos x}{\sin x+x\cos x}=\lim_{x\to 0}\frac{\sin x}{2\cos x-x\sin x}=0")
