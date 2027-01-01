"""数学IIA 2章 1節 2. 関数の増減, 3. 極大と極小"""
import numpy as np
import plotly.graph_objects as go
import streamlit as st

from common import C1, C2, C3, C4, GRAY, layout, show


def sign_table(xs, signs, vals, left=True, right=True):
    """増減表の TeX。xs: 区切りの x, signs: 区間ごとの f' の符号(+1 / -1), vals: [(f' の値, f の値), ...](TeX)
    left, right: 両端の外側にも区間があるか(False なら xs の端から始まる・終わる)"""
    row1, row2, row3, k = [], [], [], 0

    def gap():
        nonlocal k
        row1.append(r"\cdots")
        row2.append("+" if signs[k] > 0 else "-")
        row3.append(r"\nearrow" if signs[k] > 0 else r"\searrow")
        k += 1
    if left:
        gap()
    for i, x in enumerate(xs):
        row1.append(x)
        row2.append(vals[i][0])
        row3.append(vals[i][1])
        if i < len(xs) - 1 or right:
            gap()
    cols = "c|" + "c" * len(row1)
    return (rf"\begin{{array}}{{{cols}}}x&" + "&".join(row1) + r"\\\hline f'(x)&" + "&".join(row2)
            + r"\\\hline f(x)&" + "&".join(row3) + r"\end{array}")


def _runs(x, mask):
    """mask が True の連続した部分に分ける"""
    idx = np.flatnonzero(mask)
    return [x[g] for g in np.split(idx, np.flatnonzero(np.diff(idx) > 1) + 1)] if len(idx) else []


def colored(fig, f, df, lo, hi):
    """増加する部分を赤, 減少する部分を青でかく"""
    x = np.linspace(lo, hi, 800)
    d = df(x)
    for mask, col, nm in ((d >= 0, C2, "増加 (f ′ > 0)"), (d <= 0, C1, "減少 (f ′ < 0)")):
        for i, r in enumerate(_runs(x, mask)):
            if len(r) > 1:
                fig.add_trace(go.Scatter(x=r, y=f(r), mode="lines", line=dict(color=col, width=4), name=nm, showlegend=i == 0))


# ------------------------------------------------------------
# 2. 関数の増減
# ------------------------------------------------------------
# 名前 → (関数, 導関数, 左端, 右端, 導関数の式, 増減表の引数)
INC = {
    "$x^3-3x$": (lambda x: x ** 3 - 3 * x, lambda x: 3 * x ** 2 - 3, -2.3, 2.3, "3x^2-3=3(x+1)(x-1)",
                 (["-1", "1"], [1, -1, 1], [("0", "2"), ("0", "-2")])),
    "$x^3$": (lambda x: x ** 3, lambda x: 3 * x ** 2, -1.6, 1.6, r"3x^2\geqq 0", (["0"], [1, 1], [("0", "0")])),
    "$xe^{-x}$": (lambda x: x * np.exp(-x), lambda x: (1 - x) * np.exp(-x), -0.8, 5.0, "(1-x)e^{-x}", (["1"], [1, -1], [("0", r"\dfrac1e")])),
    "$x-\\log x$": (lambda x: x - np.log(x), lambda x: 1 - 1 / x, 0.05, 5.0, r"1-\dfrac1x=\dfrac{x-1}{x}", (["(0)", "1"], [-1, 1], [("", ""), ("0", "1")])),
}


def _inc_def():
    st.subheader("増加と減少")
    st.markdown("ある区間の任意の $x_1$, $x_2$ について, $x_1<x_2$ ならばつねに $f(x_1)<f(x_2)$ となるとき, $f(x)$ はその区間で**増加**するという. "
                "$x_1<x_2$ ならばつねに $f(x_1)>f(x_2)$ となるとき, **減少**するという.")
    st.markdown("接線の傾きを調べると, 増減がわかる. $f(x)$ が区間で微分可能であるとき, その区間で\n\n"
                "- つねに $f'(x)>0$ ならば, $f(x)$ は**増加**する.\n"
                "- つねに $f'(x)<0$ ならば, $f(x)$ は**減少**する.\n"
                "- つねに $f'(x)=0$ ならば, $f(x)$ は**定数**である.")
    st.caption("きちんとした証明には, 2節で学ぶ平均値の定理を使う. ここでは接線の傾きから直感的に理解しておこう.")


def _inc_figure():
    st.subheader("導関数の符号と増減表")
    st.markdown("$f'(x)$ の符号と $f(x)$ の増減をまとめた表を**増減表**という. 点を動かして, 接線の傾きの符号と表を見比べよう.")
    name = st.radio("関数 $f(x)$", list(INC), horizontal=True, key="in_f")
    f, df, lo, hi, tex, args = INC[name]
    t = st.slider("$x$", lo, hi, float(round((lo + hi) / 3, 1)) if lo < 0.1 else lo, 0.05, key=f"in_x_{name}")
    y, m = float(f(t)), float(df(t))
    w = (hi - lo) * 0.15
    fig = go.Figure()
    colored(fig, f, df, lo, hi)
    fig.add_trace(go.Scatter(x=[t - w, t + w], y=[y - m * w, y + m * w], mode="lines", line=dict(color=C4, width=3), name="接線"))
    fig.add_trace(go.Scatter(x=[t], y=[y], mode="markers", marker=dict(color=GRAY, size=11), showlegend=False))
    ys = f(np.linspace(lo, hi, 300))
    a, b = float(np.min(ys)), float(np.max(ys))
    layout(fig, height=380, xlab="x", ylab="y", xrange=(lo, hi), yrange=(a - 0.12 * (b - a), b + 0.12 * (b - a)))
    show(fig, key="in_fig")
    word = "増加の状態" if m > 1e-9 else "減少の状態" if m < -1e-9 else "接線は水平"
    st.markdown(f"$f'(x)={tex}$. $x={t:.2f}$ のとき $f'(x)={m + 0.0:.3f}$ で, **{word}**.")
    xs, signs, vals = args
    st.latex(sign_table(xs, signs, vals, left=xs[0] != "(0)"))
    if name == "$x^3$":
        st.info("$f'(0)=0$ だが, $x=0$ の前後で $f'(x)>0$ なので, $x^3$ は実数全体で増加する. $f'(x)=0$ となる点が途中に1つあっても, 増加していることは変わらない.")


def _inc_steps():
    st.subheader("増減の調べ方")
    st.markdown("1. 定義域を確かめ, $f'(x)$ を求める.\n"
                "2. $f'(x)=0$ となる $x$ と, $f'(x)$ が存在しない $x$ を求める.\n"
                "3. それらで区切った各区間での $f'(x)$ の符号を調べ, 増減表をつくる.")
    with st.container(border=True):
        st.markdown("**例** $f(x)=2x^3-9x^2+12x$")
        st.markdown("$f'(x)=6x^2-18x+12=6(x-1)(x-2)$. $f'(x)=0$ となるのは $x=1,\\ 2$.")
        st.latex(sign_table(["1", "2"], [1, -1, 1], [("0", "5"), ("0", "4")]))
        st.markdown("よって, $x\\leqq 1$, $2\\leqq x$ で増加し, $1\\leqq x\\leqq 2$ で減少する.")
    with st.container(border=True):
        st.markdown("**不等式の証明への応用** $x>0$ のとき $e^x>1+x$ を示す.")
        st.markdown("$f(x)=e^x-(1+x)$ とおくと $f'(x)=e^x-1$ で, $x>0$ では $f'(x)>0$. よって $f(x)$ は $x\\geqq 0$ で増加し, $x>0$ のとき $f(x)>f(0)=0$.")


def _inc_practice():
    st.subheader("練習問題")
    st.markdown(
        "**問1** 次の関数の増減を調べよ. (1) $f(x)=x^3-6x^2+9x+1$　(2) $f(x)=\\dfrac{\\log x}{x}$　(3) $f(x)=x+\\sin x$\n\n"
        "**問2** 関数 $f(x)=x^3+ax^2+3x$ がつねに増加するような定数 $a$ の値の範囲を求めよ.\n\n"
        "**問3** $x>0$ のとき $x>\\log(1+x)$ を示せ.")
    if st.toggle("解答・解説を表示", key="pr_in"):
        st.markdown("**答1** (1) $f'(x)=3x^2-12x+9=3(x-1)(x-3)$.")
        st.latex(sign_table(["1", "3"], [1, -1, 1], [("0", "5"), ("0", "1")]))
        st.markdown("(2) 定義域は $x>0$. $f'(x)=\\dfrac{1-\\log x}{x^2}$ で, $f'(x)=0$ となるのは $x=e$.")
        st.latex(sign_table(["(0)", "e"], [1, -1], [("", ""), ("0", r"\dfrac1e")], left=False))
        st.markdown(
            "(3) $f'(x)=1+\\cos x\\geqq 0$ で, $f'(x)=0$ となるのは $x=(2m+1)\\pi$ ($m$ は整数)のとびとびの点だけなので, 実数全体で増加する.\n\n"
            "**答2** $f'(x)=3x^2+2ax+3$ がつねに $0$ 以上であればよい. 判別式 $\\dfrac D4=a^2-9\\leqq 0$ より $-3\\leqq a\\leqq 3$. "
            "($a=\\pm 3$ のとき $f'(x)=0$ となるのは1点だけなので, つねに増加する.)\n\n"
            "**答3** $f(x)=x-\\log(1+x)$ とおくと $f'(x)=1-\\dfrac{1}{1+x}=\\dfrac{x}{1+x}$ で, $x>0$ では $f'(x)>0$. よって $x>0$ のとき $f(x)>f(0)=0$.")


def tab_increase():
    _inc_def()
    _inc_figure()
    _inc_steps()
    _inc_practice()


# ------------------------------------------------------------
# 3. 極大と極小
# ------------------------------------------------------------
def _ext_def():
    st.subheader("極大値と極小値")
    st.markdown("$x=a$ を境目として, 連続な関数 $f(x)$ が**増加から減少**に変わるとき, $f(x)$ は $x=a$ で**極大**であるといい, $f(a)$ を**極大値**という. "
                "**減少から増加**に変わるとき, **極小**であるといい, $f(a)$ を**極小値**という. 極大値と極小値を合わせて**極値**という.")
    st.markdown("極値は, その点の**近く**だけで比べた値である. 全体で最も大きい(小さい)とは限らず, 極大値より大きい極小値があることもある.")


def _ext_cond():
    st.subheader("極値と導関数")
    st.markdown("$f(x)$ が $x=a$ で**微分可能**で, 極値をとるならば")
    st.latex(r"f'(a)=0")
    st.markdown("である. 極大や極小の点では, 接線が水平になる. ただし, 次の2つに注意する.\n\n"
                "- **逆は成り立たない**. $f(x)=x^3$ は $f'(0)=0$ だが, $x=0$ の前後でどちらも増加なので, 極値をとらない.\n"
                "- **微分可能でない点**で極値をとることもある. $f(x)=|x|$ は $x=0$ で微分可能でないが, 極小である.")
    st.warning("$f'(a)=0$ となる $a$ は, 極値をとる点の**候補**にすぎない. 増減表で, 前後の $f'(x)$ の符号が変わることを必ず確かめよう.")


def _ext_figure():
    st.subheader("3次関数の極値")
    st.markdown("$f(x)=x^3-3ax$ の $a$ を動かして, 極値があるときとないときを比べよう.")
    c1, c2 = st.columns([1, 2])
    with c1:
        a = st.slider("$a$", -1.0, 2.0, 1.0, 0.25, key="ex_a")
        st.markdown(f"$f'(x)=3x^2{'' if a == 0 else '-' if a > 0 else '+'}{'' if a == 0 else f'{abs(3 * a):g}'}$")
        if a > 0:
            r = float(np.sqrt(a))
            st.markdown(f"$f'(x)=0$ となるのは $x=\\pm{r:.3f}$\n\n極大値 ${2 * a * r:.3f}$, 極小値 ${-2 * a * r:.3f}$")
        elif a == 0:
            st.info("$f'(0)=0$ だが符号が変わらない. 極値はない.")
        else:
            st.info("つねに $f'(x)>0$. 極値はない.")
    with c2:
        def f(x):
            return x ** 3 - 3 * a * x

        def df(x):
            return 3 * x ** 2 - 3 * a
        fig = go.Figure()
        colored(fig, f, df, -2.8, 2.8)
        x = np.linspace(-2.8, 2.8, 300)
        fig.add_trace(go.Scatter(x=x, y=df(x), mode="lines", line=dict(color=GRAY, width=1.5, dash="dash"), name="y = f ′(x)"))
        if a > 0:
            fig.add_trace(go.Scatter(x=[-r, r], y=[2 * a * r, -2 * a * r], mode="markers", marker=dict(color=C3, size=12), name="極値の点"))
        layout(fig, height=420, xlab="x", ylab="y", xrange=(-2.8, 2.8), yrange=(-8, 8))
        show(fig, key="ex_fig")


def _ext_examples():
    st.subheader("極値の求め方")
    st.markdown("増減表をつくり, $f'(x)$ の符号が $+$ から $-$ に変わる点が極大, $-$ から $+$ に変わる点が極小である.")
    with st.container(border=True):
        st.markdown("**例1** $f(x)=x^3-3x^2+4$. $f'(x)=3x^2-6x=3x(x-2)$ より")
        st.latex(sign_table(["0", "2"], [1, -1, 1], [("0", "4"), ("0", "0")]))
        st.markdown("$x=0$ で極大値 $4$, $x=2$ で極小値 $0$ をとる.")
    with st.container(border=True):
        st.markdown("**例2** $f(x)=x^4-4x^3$. $f'(x)=4x^3-12x^2=4x^2(x-3)$ より")
        st.latex(sign_table(["0", "3"], [-1, -1, 1], [("0", "0"), ("0", "-27")]))
        st.markdown("$x=3$ で極小値 $-27$ をとる. $x=0$ では $f'(0)=0$ だが, 前後で符号が変わらないので極値ではない.")
    with st.container(border=True):
        st.markdown("**例3** $f(x)=x^2e^{-x}$. $f'(x)=(2x-x^2)e^{-x}=-x(x-2)e^{-x}$ で, $e^{-x}>0$ より")
        st.latex(sign_table(["0", "2"], [-1, 1, -1], [("0", "0"), ("0", r"\dfrac{4}{e^2}")]))
        st.markdown("$x=0$ で極小値 $0$, $x=2$ で極大値 $\\dfrac{4}{e^2}$ をとる.")


def _roots():
    st.subheader("方程式の実数解の個数への応用")
    st.markdown("方程式 $f(x)=k$ の実数解の個数は, 曲線 $y=f(x)$ と直線 $y=k$ の共有点の個数である. 極値がわかると, $k$ の値によって個数がどう変わるかがわかる.")
    c1, c2 = st.columns([1, 2])
    with c1:
        k = st.slider("$k$", -4.0, 4.0, 1.0, 0.5, key="ex_k")
        n = 3 if abs(k) < 2 else 2 if abs(k) == 2 else 1
        st.markdown(f"$x^3-3x={k:g}$ の異なる実数解は **{n}個**")
        st.markdown("極大値 $2$, 極小値 $-2$ なので\n\n- $-2<k<2$: $3$ 個\n- $k=\\pm 2$: $2$ 個\n- $k<-2$, $2<k$: $1$ 個")
    with c2:
        x = np.linspace(-2.5, 2.5, 400)
        y = x ** 3 - 3 * x - k
        roots = [float(r.real) for r in np.roots([1, 0, -3, -k]) if abs(r.imag) < 1e-6]
        fig = go.Figure()
        fig.add_trace(go.Scatter(x=x, y=y + k, mode="lines", line=dict(color=C1, width=3), name="y = x³ − 3x"))
        fig.add_trace(go.Scatter(x=[-2.5, 2.5], y=[k, k], mode="lines", line=dict(color=C4, width=2), name="y = k"))
        fig.add_trace(go.Scatter(x=roots, y=[k] * len(roots), mode="markers", marker=dict(color=C2, size=11), name="共有点"))
        layout(fig, height=380, xlab="x", ylab="y", xrange=(-2.5, 2.5), yrange=(-5, 5))
        show(fig, key="ex_k_fig")


def _ext_practice():
    st.subheader("練習問題")
    st.markdown(
        "**問1** 次の関数の極値を求めよ. (1) $f(x)=x^3-3x^2-9x+5$　(2) $f(x)=x+\\dfrac4x$　(3) $f(x)=x\\log x$\n\n"
        "**問2** $f(x)=x^3+ax^2+bx+1$ が $x=-1$ で極大, $x=3$ で極小になるように, 定数 $a$, $b$ の値を定めよ.\n\n"
        "**問3** 方程式 $x^3-3x^2-9x=k$ が異なる3つの実数解をもつような, 定数 $k$ の値の範囲を求めよ.")
    if st.toggle("解答・解説を表示", key="pr_ex"):
        st.markdown("**答1** (1) $f'(x)=3(x+1)(x-3)$.")
        st.latex(sign_table(["-1", "3"], [1, -1, 1], [("0", "10"), ("0", "-22")]))
        st.markdown("$x=-1$ で極大値 $10$, $x=3$ で極小値 $-22$.\n\n(2) 定義域は $x\\neq 0$. $f'(x)=1-\\dfrac{4}{x^2}=\\dfrac{(x+2)(x-2)}{x^2}$.")
        st.latex(sign_table(["-2", "0", "2"], [1, -1, -1, 1], [("0", "-4"), ("", ""), ("0", "4")]))
        st.markdown("$x=-2$ で極大値 $-4$, $x=2$ で極小値 $4$. (極大値のほうが極小値より小さい.)\n\n(3) 定義域は $x>0$. $f'(x)=\\log x+1$ で, $f'(x)=0$ となるのは $x=\\dfrac1e$.")
        st.latex(sign_table(["(0)", r"\frac1e"], [-1, 1], [("", ""), ("0", r"-\frac1e")], left=False))
        st.markdown(
            "$x=\\dfrac1e$ で極小値 $-\\dfrac1e$. 極大値はない.\n\n"
            "**答2** $f'(x)=3x^2+2ax+b$ で, $f'(-1)=0$, $f'(3)=0$ が必要. $3(x+1)(x-3)=3x^2-6x-9$ と比べて $a=-3$, $b=-9$. "
            "このとき, 増減表から $x=-1$ で極大, $x=3$ で極小になるので, 条件をみたす.\n\n"
            "**答3** $f(x)=x^3-3x^2-9x$ の極大値は $f(-1)=5$, 極小値は $f(3)=-27$. よって $-27<k<5$.")


def tab_extrema():
    _ext_def()
    _ext_cond()
    _ext_figure()
    _ext_examples()
    _roots()
    _ext_practice()
