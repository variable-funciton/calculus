"""数学IIA 2章 2節 6. 平均値の定理"""
import numpy as np
import plotly.graph_objects as go
import streamlit as st

from common import C1, C2, C4, GRAY, layout, show
from topics.practice import answer


def _line(x, y, name=None, color=C1, width=3, dash="solid"):
    return go.Scatter(x=x, y=y, mode="lines", line=dict(color=color, width=width, dash=dash), name=name, showlegend=name is not None)


# 名前 → (f, f', 動かせる範囲, 最初の区間)
FUNCS = {
    "$x^2$": (lambda x: x ** 2, lambda x: 2 * x, -2.0, 3.0, (-1.0, 2.0)),
    "$x^3-3x$": (lambda x: x ** 3 - 3 * x, lambda x: 3 * x ** 2 - 3, -2.5, 2.5, (-2.0, 2.0)),
    "$\\sqrt x$": (lambda x: np.sqrt(x), lambda x: 1 / (2 * np.sqrt(x)), 0.0, 5.0, (0.0, 4.0)),
    "$\\sin x$": (lambda x: np.sin(x), lambda x: np.cos(x), 0.0, 6.5, (0.5, 5.5)),
}


def points(f, df, a, b):
    """a < c < b で f'(c) = {f(b) - f(a)}/(b - a) となる c をすべて求める(符号の変化をさがして二分法)"""
    m = float(f(b) - f(a)) / (b - a)
    x = np.linspace(a, b, 2002)[1:-1]
    y = df(x) - m
    out = []
    for i in range(len(x) - 1):
        if y[i] == 0:
            out.append(float(x[i]))
        elif y[i] * y[i + 1] < 0:
            u, v, s = float(x[i]), float(x[i + 1]), y[i] > 0
            for _ in range(50):
                w = (u + v) / 2
                u, v = (w, v) if (df(w) - m > 0) == s else (u, w)
            out.append((u + v) / 2)
    return m, out


def _rolle():
    st.subheader("ロルの定理")
    st.info("関数 $f(x)$ が閉区間 $a\\leqq x\\leqq b$ で**連続**, 開区間 $a<x<b$ で**微分可能**で, $f(a)=f(b)$ ならば, $f'(c)=0$, $a<c<b$ を満たす $c$ が少なくとも1つある.")
    with st.expander("証明"):
        st.markdown("$f(x)$ が定数ならば, つねに $f'(x)=0$ なので明らか.\n\n"
                    "定数でないとき, $f(x)$ は閉区間で連続なので, 最大値と最小値をとる. 両端の値は等しいので, 最大値と最小値の少なくとも一方は, $f(a)=f(b)$ とは異なり, 区間の中の点 $x=c$ でとる. "
                    "そこは極値をとる点で, $f(x)$ は微分可能なので $f'(c)=0$ である.")


def _mvt():
    st.subheader("平均値の定理")
    st.info("関数 $f(x)$ が閉区間 $a\\leqq x\\leqq b$ で**連続**, 開区間 $a<x<b$ で**微分可能**ならば, 次を満たす $c$ が少なくとも1つある.")
    st.latex(r"\frac{f(b)-f(a)}{b-a}=f'(c),\qquad a<c<b")
    st.markdown("左辺は, 2点 A$(a,\\ f(a))$, B$(b,\\ f(b))$ を通る直線の傾き(平均変化率), 右辺は $x=c$ での接線の傾きである. "
                "つまり, **直線 AB に平行な接線**が, A と B の間のどこかで引ける. 車で $2$ 時間に $100\\ \\mathrm{km}$ 進んだなら, 途中で速度がちょうど時速 $50\\ \\mathrm{km}$ になる瞬間が必ずある, ということである.")
    name = st.radio("関数 $f(x)$", list(FUNCS), horizontal=True, key="mv_f")
    f, df, lo, hi, ini = FUNCS[name]
    a, b = st.slider("区間 $a\\leqq x\\leqq b$", lo, hi, ini, 0.1, key=f"mv_ab_{name}")
    if b - a < 0.05:
        st.info("区間に幅をもたせよう.")
        return
    m, cs = points(f, df, a, b)
    x = np.linspace(lo, hi, 400)
    y = f(x)
    fa, w = float(f(a)), (hi - lo) * 0.16
    fig = go.Figure()
    fig.add_trace(_line(x, y, "y = f(x)"))
    fig.add_trace(_line([a, b], [fa, float(f(b))], "直線 AB", GRAY, 2.5, "dash"))
    for i, c in enumerate(cs):
        fc = float(f(c))
        fig.add_trace(_line([c - w, c + w], [fc - m * w, fc + m * w], "AB に平行な接線" if i == 0 else None, C4))
    fig.add_trace(go.Scatter(x=[a, b], y=[fa, float(f(b))], mode="markers", marker=dict(color=GRAY, size=10), showlegend=False))
    fig.add_trace(go.Scatter(x=cs, y=[float(f(c)) for c in cs], mode="markers", marker=dict(color=C2, size=12), name="x = c の点"))
    p, q = float(np.min(y)), float(np.max(y))
    layout(fig, height=400, xlab="x", ylab="y", xrange=(lo, hi), yrange=(p - 0.15 * (q - p), q + 0.15 * (q - p)))
    show(fig, key="mv_fig")
    st.markdown(f"直線 AB の傾きは ${m + 0.0:.3f}$, $c={',\\ '.join(f'{c:.3f}' for c in cs)}$")
    if name == "$x^2$":
        st.caption("2次関数では, c はいつも区間の中点になる.")


def _mvt_proof():
    with st.expander("平均値の定理の証明"):
        st.markdown("曲線 $y=f(x)$ と直線 AB の高さの差を考える. 直線 AB の傾きを $m=\\dfrac{f(b)-f(a)}{b-a}$ とし")
        st.latex(r"F(x)=f(x)-\{f(a)+m(x-a)\}")
        st.markdown("とおくと, $F(x)$ は閉区間で連続, 開区間で微分可能で, $F(a)=F(b)=0$ である. ロルの定理より $F'(c)=0$ となる $c$ $(a<c<b)$ があり, $F'(x)=f'(x)-m$ なので $f'(c)=m$.")
    st.warning("仮定を確かめずに使ってはいけない. $f(x)=|x|$ は $x=0$ で微分可能でないので, 区間 $-1\\leqq x\\leqq 1$ では定理が成り立たない. 実際, 直線 AB の傾きは $0$ だが, $f'(c)=0$ となる $c$ はない.")
    st.markdown("**別の形** $b=a+h$ とおくと, $c$ は $a$ と $a+h$ の間にあるので, $c=a+\\theta h$ $(0<\\theta<1)$ と書ける.")
    st.latex(r"f(a+h)=f(a)+hf'(a+\theta h),\qquad 0<\theta<1")
    st.caption("この形は, h < 0 のときにも使える.")


def _mono():
    st.subheader("増減の判定の証明")
    st.markdown("1節で使った「導関数の符号と増減」の関係を, 平均値の定理で証明する. $f(x)$ はある区間で微分可能とし, 区間の中から $x_1<x_2$ である2つの数をとる. 平均値の定理より")
    st.latex(r"f(x_2)-f(x_1)=f'(c)(x_2-x_1),\qquad x_1<c<x_2")
    st.markdown("となる $c$ がある. $x_2-x_1>0$ なので\n\n"
                "- つねに $f'(x)>0$ ならば $f(x_1)<f(x_2)$, すなわち $f(x)$ は**増加**する.\n"
                "- つねに $f'(x)<0$ ならば $f(x_1)>f(x_2)$, すなわち $f(x)$ は**減少**する.\n"
                "- つねに $f'(x)=0$ ならば $f(x_1)=f(x_2)$, すなわち $f(x)$ は**定数**である.")
    st.markdown("最後の結果から, 同じ区間で $f'(x)=g'(x)$ ならば, $f(x)-g(x)$ は定数である. これは, 3章の不定積分で「積分定数」が出てくる理由になる.")


def _examples():
    st.subheader("使い方")
    with st.container(border=True):
        st.markdown("**例1** $f(x)=x^3$, $a=0$, $b=3$ のとき, 平均値の定理の $c$ を求める. $\\dfrac{27-0}{3-0}=9$, $f'(c)=3c^2=9$ より $c=\\pm\\sqrt3$. $0<c<3$ なので $c=\\sqrt3$.")
    with st.container(border=True):
        st.markdown("**例2** (不等式の証明) $0<a<b$ のとき, 次を示す.")
        st.latex(r"\frac1b<\frac{\log b-\log a}{b-a}<\frac1a")
        st.markdown("$f(x)=\\log x$ は $x>0$ で微分可能で $f'(x)=\\dfrac1x$. 平均値の定理より $\\dfrac{\\log b-\\log a}{b-a}=\\dfrac1c$, $a<c<b$ となる $c$ がある. $0<a<c<b$ より $\\dfrac1b<\\dfrac1c<\\dfrac1a$ なので, 不等式が成り立つ.")


def _cauchy():
    st.subheader("コーシーの平均値の定理")
    st.markdown("2つの関数の変化の割合を比べる形に一般化できる. $f(x)$, $g(x)$ が閉区間 $a\\leqq x\\leqq b$ で連続, 開区間 $a<x<b$ で微分可能で $g'(x)\\neq 0$ ならば, 次を満たす $c$ がある.")
    st.latex(r"\frac{f(b)-f(a)}{g(b)-g(a)}=\frac{f'(c)}{g'(c)},\qquad a<c<b")
    st.markdown("**証明** $g(a)=g(b)$ だとすると, ロルの定理から $g'(x)=0$ となる点があることになり, 仮定に反する. よって $g(b)-g(a)\\neq 0$. 次の関数にロルの定理を使えばよい.")
    st.latex(r"F(x)=\{g(b)-g(a)\}\{f(x)-f(a)\}-\{f(b)-f(a)\}\{g(x)-g(a)\}")
    st.markdown("$F(a)=F(b)=0$ なので $F'(c)=\\{g(b)-g(a)\\}f'(c)-\\{f(b)-f(a)\\}g'(c)=0$ となる $c$ がある.")
    st.subheader("ロピタルの定理の証明")
    st.markdown("$\\dfrac00$ の場合を証明する. $x\\to a$ のとき $f(x)\\to 0$, $g(x)\\to 0$ とする. $f(a)=g(a)=0$ と決めると, $f(x)$, $g(x)$ は $x=a$ でも連続になる. $a$ と $x$ の間でコーシーの平均値の定理を使うと")
    st.latex(r"\frac{f(x)}{g(x)}=\frac{f(x)-f(a)}{g(x)-g(a)}=\frac{f'(c)}{g'(c)}\qquad(c\ \text{は}\ a\ \text{と}\ x\ \text{の間})")
    st.markdown("$x\\to a$ のとき $c\\to a$ なので, $\\displaystyle\\lim_{x\\to a}\\dfrac{f'(x)}{g'(x)}$ があれば, 左辺も同じ値に近づく.")


def _practice():
    st.subheader("練習問題")
    st.markdown(
        "**問1** 次の関数と区間について, 平均値の定理の $c$ を求めよ. (1) $f(x)=x^2-4x$ $(1\\leqq x\\leqq 5)$　(2) $f(x)=\\dfrac1x$ $(1\\leqq x\\leqq 4)$　(3) $f(x)=\\log x$ $(1\\leqq x\\leqq e)$\n\n"
        "**問2** すべての $a$, $b$ について $|\\sin b-\\sin a|\\leqq|b-a|$ が成り立つことを示せ.\n\n"
        "**問3** $x>0$ のとき $\\tan^{-1}x+\\tan^{-1}\\dfrac1x$ が定数であることを示し, その値を求めよ.")
    if answer("pr_mv"):
        st.markdown(
            "**答1** (1) $\\dfrac{5-(-3)}{4}=2$, $2c-4=2$ より $c=3$. (2) $\\dfrac{\\frac14-1}{3}=-\\dfrac14$, $-\\dfrac{1}{c^2}=-\\dfrac14$, $1<c<4$ より $c=2$. "
            "(3) $\\dfrac{1-0}{e-1}=\\dfrac1c$ より $c=e-1$.\n\n"
            "**答2** $a=b$ のときは明らか. $a\\neq b$ のとき, 平均値の定理より $\\dfrac{\\sin b-\\sin a}{b-a}=\\cos c$ となる $c$ が $a$ と $b$ の間にある. $|\\cos c|\\leqq 1$ なので $|\\sin b-\\sin a|\\leqq|b-a|$.\n\n"
            "**答3** $f(x)=\\tan^{-1}x+\\tan^{-1}\\dfrac1x$ とおくと")
        st.latex(r"f'(x)=\frac{1}{1+x^2}+\frac{1}{1+\dfrac{1}{x^2}}\cdot\left(-\frac{1}{x^2}\right)=\frac{1}{1+x^2}-\frac{1}{x^2+1}=0")
        st.markdown("よって $x>0$ で $f(x)$ は定数. $f(1)=\\dfrac{\\pi}{4}+\\dfrac{\\pi}{4}=\\dfrac{\\pi}{2}$ なので, 値は $\\dfrac{\\pi}{2}$.")


def tab_mvt():
    _rolle()
    _mvt()
    _mvt_proof()
    _examples()
    _mono()
    _cauchy()
    _practice()
