"""数学IIA 1章 1節 2. 関数の極限"""
import numpy as np
import plotly.graph_objects as go
import streamlit as st

from common import C1, C2, C3, C4, GRAY, layout, show

STEPS = [1.0, 0.5, 0.1, 0.01, 0.001]        # a からの距離 h

# 名前 → (計算する関数, a, 図の左端, 右端, 右から近づく極限値, 左から近づく極限値)
NEAR = {
    "$\\dfrac{x^2-1}{x-1}$": (lambda x: (x ** 2 - 1) / (x - 1), 1.0, -1.0, 3.0, 2.0, 2.0),
    "$\\dfrac{\\sqrt{x+3}-2}{x-1}$": (lambda x: (np.sqrt(x + 3) - 2) / (x - 1), 1.0, -2.5, 5.0, 0.25, 0.25),
    "$\\dfrac{|x|}{x}$": (lambda x: np.abs(x) / x, 0.0, -2.0, 2.0, 1.0, -1.0),
}

# 名前 → (計算する関数, 極限値, 図の左端, 図の説明)
FAR = {
    "$\\dfrac{1}{x}$": (lambda x: 1 / x, 0.0, 0.2, "分母だけが限りなく大きくなるので, 値は $0$ に近づく."),
    "$\\dfrac{2x^2+1}{x^2+x+1}$": (lambda x: (2 * x ** 2 + 1) / (x ** 2 + x + 1), 2.0, 0.0,
                                   "分母と分子を $x^2$ で割ると $\\dfrac{2+\\frac{1}{x^2}}{1+\\frac{1}{x}+\\frac{1}{x^2}}$ となり, $2$ に近づく."),
    "$\\sqrt{x^2+2x}-x$": (lambda x: np.sqrt(x ** 2 + 2 * x) - x, 1.0, 0.0,
                           "分子を有理化すると $\\dfrac{2x}{\\sqrt{x^2+2x}+x}=\\dfrac{2}{\\sqrt{1+\\frac{2}{x}}+1}$ となり, $1$ に近づく."),
}


def near_table(f, a, k):
    """a から距離 STEPS[0..k] の点での値の表(Markdown)"""
    rows = ["| $h$ | 左 $f(a-h)$ | 右 $f(a+h)$ |", "|---|---|---|"]
    rows += [f"| ${h:g}$ | ${float(f(a - h)):.5f}$ | ${float(f(a + h)):.5f}$ |" for h in STEPS[:k + 1]]
    return "\n".join(rows)


def _meaning():
    st.subheader("極限値の意味")
    st.markdown("$x$ が $a$ と**異なる値をとりながら** $a$ に限りなく近づくとき, $f(x)$ の値が一定の値 $\\alpha$ に限りなく近づくならば, "
                "$\\alpha$ を $x\\to a$ のときの $f(x)$ の**極限値**といい")
    st.latex(r"\lim_{x\to a}f(x)=\alpha\qquad\text{または}\qquad f(x)\to\alpha\ (x\to a)")
    st.markdown("と書く. $x=a$ での値 $f(a)$ は関係がない. $f(a)$ がなくても極限値はあることがある.")
    c1, c2 = st.columns([1, 2])
    with c1:
        name = st.radio("関数 $f(x)$", list(NEAR), key="lm_near_f")
        f, a, lo, hi, R, L = NEAR[name]
        h = st.select_slider("$a$ からの距離 $h$", STEPS, value=0.5, key="lm_near_h")
    with c2:
        gap = 1e-6
        fig = go.Figure()
        for s, e, nm in ((lo, a - gap, "y = f(x)"), (a + gap, hi, None)):
            x = np.linspace(s, e, 200)
            fig.add_trace(go.Scatter(x=x, y=f(x), mode="lines", line=dict(color=C1, width=3), name=nm, showlegend=nm is not None))
        fig.add_trace(go.Scatter(x=[a, a] if R != L else [a], y=[R, L] if R != L else [R], mode="markers",
                                 marker=dict(color="white", size=11, line=dict(color=C1, width=2)), name="x = a(値がない)"))
        fig.add_trace(go.Scatter(x=[a - h], y=[float(f(a - h))], mode="markers", marker=dict(color=C3, size=11), name="左から近づく点"))
        fig.add_trace(go.Scatter(x=[a + h], y=[float(f(a + h))], mode="markers", marker=dict(color=C2, size=11), name="右から近づく点"))
        layout(fig, height=420, xlab="x", ylab="y")
        show(fig, key="lm_near_fig")
    st.markdown(f"$a={a:g}$ からの距離 $h$ と, 左右の点での値")
    st.markdown(near_table(f, a, STEPS.index(h)))
    if R == L:
        st.success(f"左からも右からも ${R:g}$ に近づくので, 極限値は ${R:g}$ である.")
    else:
        st.warning(f"右からは ${R:g}$, 左からは ${L:g}$ に近づき, 一致しない. このとき $x\\to {a:g}$ の極限値は**ない**.")


def _rules():
    st.subheader("極限値の性質")
    st.markdown("極限値 $\\displaystyle\\lim_{x\\to a}f(x)=\\alpha$, $\\displaystyle\\lim_{x\\to a}g(x)=\\beta$ が**どちらもある**とき, 次が成り立つ.")
    st.latex(r"""\begin{aligned}
&\lim_{x\to a}\{f(x)\pm g(x)\}=\alpha\pm\beta\\
&\lim_{x\to a}c\,f(x)=c\,\alpha\quad (c\ \text{は定数})\\
&\lim_{x\to a}f(x)\,g(x)=\alpha\beta\\
&\lim_{x\to a}\frac{f(x)}{g(x)}=\frac{\alpha}{\beta}\quad (\beta\neq 0)
\end{aligned}""")
    st.markdown("整式や, 分母が $0$ にならないところの分数式では, $x=a$ を代入した値が極限値になる. たとえば "
                "$\\displaystyle\\lim_{x\\to 2}(x^2+3x)=4+6=10$.")


def _zero_over_zero():
    st.subheader("代入すると分母も分子も 0 になる場合")
    st.markdown("$x\\to a$ では $x\\neq a$ なので, 共通の因数 $x-a$ で**約分してから**代入する.")
    with st.container(border=True):
        st.markdown("**例1** 因数分解して約分する")
        st.latex(r"""\begin{aligned}
\lim_{x\to 1}\frac{x^2+x-2}{x^2-1}&=\lim_{x\to 1}\frac{(x-1)(x+2)}{(x-1)(x+1)}\\
&=\lim_{x\to 1}\frac{x+2}{x+1}=\frac{3}{2}
\end{aligned}""")
    with st.container(border=True):
        st.markdown("**例2** 分子を有理化して約分する")
        st.latex(r"""\begin{aligned}
\lim_{x\to 1}\frac{\sqrt{x+3}-2}{x-1}&=\lim_{x\to 1}\frac{(x+3)-4}{(x-1)(\sqrt{x+3}+2)}\\
&=\lim_{x\to 1}\frac{1}{\sqrt{x+3}+2}=\frac{1}{4}
\end{aligned}""")
    st.caption("約分する前の式に極限の記号 lim を付け忘れないこと. 代入した行から lim を外す.")


def _one_sided():
    st.subheader("片側からの極限と, 無限大になる極限")
    st.markdown("$x>a$ の範囲で $a$ に近づくことを $x\\to a+0$, $x<a$ の範囲で近づくことを $x\\to a-0$ と書く"
                "($a=0$ のときは $x\\to +0$, $x\\to -0$). 両方の極限値があって一致するときに限り, $x\\to a$ の極限値がある.")
    st.markdown("$f(x)$ の値が限りなく大きくなることを $f(x)\\to\\infty$, 負の値で絶対値が限りなく大きくなることを $f(x)\\to-\\infty$ と書く. "
                "$\\infty$ は数ではないので, 極限**値**があるとはいわない.")
    c1, c2 = st.columns([1, 2])
    with c1:
        kind = st.radio("関数", ["$\\dfrac{1}{x}$", "$\\dfrac{1}{x^2}$"], key="lm_inf_f")
        n = 2 if "^2" in kind else 1
        st.latex(r"\begin{aligned}\lim_{x\to +0}\frac1x&=\infty\\ \lim_{x\to -0}\frac1x&=-\infty\end{aligned}" if n == 1
                 else r"\lim_{x\to 0}\frac{1}{x^2}=\infty")
        st.markdown("右と左で行き先が違うので, $x\\to 0$ の極限はない." if n == 1 else "右からも左からも, 限りなく大きくなる.")
    with c2:
        fig = go.Figure()
        for s, e, nm in ((-3, -0.05, "左側(x < 0)"), (0.05, 3, "右側(x > 0)")):
            x = np.linspace(s, e, 300)
            fig.add_trace(go.Scatter(x=x, y=1 / x ** n, mode="lines", line=dict(color=C3 if s < 0 else C2, width=3), name=nm))
        layout(fig, height=360, xlab="x", ylab="y", xrange=(-3, 3), yrange=(-10, 10) if n == 1 else (-1, 12))
        show(fig, key="lm_inf_fig")


def _infinity():
    st.subheader("$x\\to\\infty$, $x\\to-\\infty$ のときの極限")
    st.markdown("$x$ が限りなく大きくなることを $x\\to\\infty$, 負の値で絶対値が限りなく大きくなることを $x\\to-\\infty$ と書く. 基本になるのは")
    st.latex(r"\lim_{x\to\infty}\frac1x=0,\qquad \lim_{x\to-\infty}\frac1x=0")
    c1, c2 = st.columns([1, 2])
    with c1:
        name = st.radio("関数 $f(x)$", list(FAR), key="lm_far_f")
        f, lim, lo, memo = FAR[name]
        X = st.select_slider("図の右端 $X$", [5, 10, 20, 50, 100, 1000], value=10, key="lm_far_X")
        st.markdown(f"$f({X})={float(f(float(X))):.5f}$")
        st.markdown(memo)
    with c2:
        x = np.linspace(lo, X, 600)
        fig = go.Figure()
        fig.add_trace(go.Scatter(x=x, y=f(x), mode="lines", line=dict(color=C1, width=3), name="y = f(x)"))
        fig.add_trace(go.Scatter(x=[lo, X], y=[lim, lim], mode="lines", line=dict(color=C4, dash="dash"), name=f"極限値 {lim:g}"))
        layout(fig, height=380, xlab="x", ylab="y")
        show(fig, key="lm_far_fig")
    st.markdown("- **分数式**: 分母の最高次の $x^n$ で, 分母と分子を割る.\n"
                "- **根号を含む差**: $\\infty-\\infty$ の形のままでは決まらない. 分子を有理化してから割る.")
    st.warning("$x<0$ のとき $\\sqrt{x^2}=|x|=-x$ である. $x\\to-\\infty$ で根号の中から $x$ を出すときは, 符号に注意する.")


def _practice():
    st.subheader("練習問題")
    st.markdown("次の極限を調べよ.\n\n"
                "**問1** (1) $\\displaystyle\\lim_{x\\to 2}\\dfrac{x^2-4}{x^2-3x+2}$　"
                "(2) $\\displaystyle\\lim_{x\\to 0}\\dfrac{\\sqrt{1+x}-1}{x}$\n\n"
                "**問2** (1) $\\displaystyle\\lim_{x\\to\\infty}\\dfrac{3x^2-x}{x^2+2}$　"
                "(2) $\\displaystyle\\lim_{x\\to\\infty}\\left(\\sqrt{x^2+4x}-x\\right)$\n\n"
                "**問3** $\\displaystyle\\lim_{x\\to-\\infty}\\dfrac{x}{\\sqrt{x^2+1}}$\n\n"
                "**問4** $\\displaystyle\\lim_{x\\to 1}\\dfrac{|x-1|}{x-1}$")
    if st.toggle("解答・解説を表示", key="pr_lm"):
        st.markdown(
            "**答1** (1) $\\displaystyle\\lim_{x\\to 2}\\dfrac{(x-2)(x+2)}{(x-2)(x-1)}=\\lim_{x\\to 2}\\dfrac{x+2}{x-1}=4$. "
            "(2) $\\displaystyle\\lim_{x\\to 0}\\dfrac{(1+x)-1}{x\\left(\\sqrt{1+x}+1\\right)}=\\lim_{x\\to 0}\\dfrac{1}{\\sqrt{1+x}+1}=\\dfrac12$.\n\n"
            "**答2** (1) 分母と分子を $x^2$ で割ると $\\displaystyle\\lim_{x\\to\\infty}\\dfrac{3-\\frac1x}{1+\\frac{2}{x^2}}=3$. "
            "(2) $\\displaystyle\\lim_{x\\to\\infty}\\dfrac{4x}{\\sqrt{x^2+4x}+x}=\\lim_{x\\to\\infty}\\dfrac{4}{\\sqrt{1+\\frac4x}+1}=2$.\n\n"
            "**答3** $x<0$ のとき $\\sqrt{x^2+1}=-x\\sqrt{1+\\dfrac{1}{x^2}}$ なので, "
            "$\\displaystyle\\lim_{x\\to-\\infty}\\dfrac{x}{-x\\sqrt{1+\\frac{1}{x^2}}}=-1$.\n\n"
            "**答4** $x>1$ では $\\dfrac{x-1}{x-1}=1$, $x<1$ では $\\dfrac{-(x-1)}{x-1}=-1$. "
            "右からの極限値 $1$ と左からの極限値 $-1$ が一致しないので, 極限値はない.")


def tab_limit():
    _meaning()
    _rules()
    _zero_over_zero()
    _one_sided()
    _infinity()
    _practice()
