"""数学IIIA 1章1節 3+. 漸化式で表された数列の極限(教科書にない補足)"""
import numpy as np
import plotly.graph_objects as go
import streamlit as st

from common import C1, C2, C4, GRAY, layout, show
from topics.int_basic import _dot, _line
from topics.practice import answer

# 名前 → (f, 図の範囲, 初項の範囲, 最初の初項, 説明)
REC = {
    "$a_{n+1}=\\dfrac12a_n+1$": (lambda x: x / 2 + 1, (0, 6), (0.0, 6.0), 5.5, "傾きが $\\dfrac12$ なので, **階段のように**進み, $2$ に一方から近づく."),
    "$a_{n+1}=-\\dfrac45a_n+\\dfrac{18}5$": (lambda x: -0.8 * x + 3.6, (0, 5), (0.0, 4.5), 4.0, "傾きが負なので, **うず巻きのように**進み, $2$ の両側を行き来しながら近づく. 傾きの絶対値が $1$ に近いほど, 近づき方は遅い."),
    "$a_{n+1}=\\sqrt{a_n+2}$": (lambda x: np.sqrt(np.maximum(x + 2, 0)), (-2, 6), (-2.0, 6.0), -1.5, "$2$ に近づく. 交点での接線の傾きは $\\dfrac14$ で, 速く近づく."),
    "$a_{n+1}=\\cos a_n$": (np.cos, (-1.5, 2), (-1.5, 1.5), 0.0, "方程式 $x=\\cos x$ の解 $0.739\\cdots$ に, 両側を行き来しながら近づく. 電卓で $\\cos$ (ラジアン)を何度も押すと確かめられる."),
    "$a_{n+1}=2a_n-1$": (lambda x: 2 * x - 1, (-3, 5), (-1.0, 3.0), 1.2, "交点は $x=1$ であるが, 傾きが $2$ なので, 初項がちょうど $1$ のとき以外は**はなれていく**."),
    "$a_{n+1}=3.2a_n(1-a_n)$": (lambda x: 3.2 * x * (1 - x), (0, 1), (0.05, 0.95), 0.2, "どの値にも収束せず, 2つの値を交互にとる状態に近づく. 式は簡単でも, 数列の動きは簡単とは限らない."),
}


def _linear():
    st.subheader("1次の漸化式")
    st.markdown("数列の隣りあう項の関係を表す式を**漸化式**という. $a_{n+1}=pa_n+q$ $(p\\neq 1)$ で表される数列では, $\\alpha=p\\alpha+q$ を満たす $\\alpha$ を使うと, 2つの式の差から")
    st.latex(r"a_{n+1}-\alpha=p(a_n-\alpha)\quad\text{より}\quad a_n=\alpha+(a_1-\alpha)p^{n-1}")
    st.markdown("となる. 等比数列の極限から, $|p|<1$ ならば, 初項によらず $\\displaystyle\\lim_{n\\to\\infty}a_n=\\alpha$ である.")
    with st.container(border=True):
        st.markdown("**例1** $a_1=1,\\ a_{n+1}=\\dfrac12a_n+1$ では, $\\alpha=\\dfrac12\\alpha+1$ より $\\alpha=2$. よって $a_n=2-\\left(\\dfrac12\\right)^{n-1}\\to 2$.")


def _web():
    st.subheader("グラフで数列の動きを見る")
    st.markdown("漸化式 $a_{n+1}=f(a_n)$ の数列は, 曲線 $y=f(x)$ と直線 $y=x$ を使ってかくことができる.\n\n"
                "1. $x$ 軸上の点 $a_1$ から, 曲線 $y=f(x)$ まで縦に進む. 高さが $a_2$ である.\n"
                "2. 直線 $y=x$ まで横に進む. $x$ 座標が $a_2$ になる.\n"
                "3. これをくり返す.")
    name = st.radio("漸化式", list(REC), horizontal=True, key="rc_f")
    f, (lo, hi), (s, t), a0, msg = REC[name]
    i = list(REC).index(name)
    c1, c2 = st.columns(2)
    with c1:
        a = st.slider("初項 $a_1$", s, t, a0, 0.05, key=f"rc_a{i}")
    with c2:
        n = st.slider("項の数 $n$", 1, 30, 5, 1, key="rc_n")
    T = [a]
    while len(T) < n and abs(T[-1]) < 1e6:
        T.append(float(f(T[-1])))
    x = np.linspace(lo, hi, 500)
    X, Y = [T[0]], [0.0]
    for p, q in zip(T, T[1:]):
        X += [p, q]
        Y += [q, q]
    fig = go.Figure()
    fig.add_trace(_line([lo, hi], [lo, hi], "y = x", GRAY, 2))
    fig.add_trace(_line(x, f(x), "y = f(x)", C1, 3.5))
    fig.add_trace(_line(X, Y, "数列の動き", C4, 2))
    fig.add_trace(_dot(X[-1], Y[-1], "最後の項"))
    layout(fig, height=420, xlab="x", ylab="y", xrange=(lo, hi), yrange=(lo, hi))
    show(fig, key="rc_fig")
    st.markdown("$" + ",\\ ".join(f"a_{{{k}}}={v:.4f}" for k, v in list(enumerate(T, 1))[-3:]) + "$")
    st.markdown(msg)


def _limit():
    st.subheader("極限値の候補")
    st.markdown("$f(x)$ が連続で, 数列が $\\alpha$ に**収束するならば**, $a_{n+1}=f(a_n)$ の両辺の極限をとって")
    st.latex(r"\alpha=f(\alpha)")
    st.markdown("が成り立つ. つまり, $\\alpha$ は曲線 $y=f(x)$ と直線 $y=x$ の交点の $x$ 座標である.")
    st.warning("この式からわかるのは, 極限値の**候補**だけである. $a_{n+1}=2a_n-1$ では $\\alpha=1$ となるが, $a_1\\neq 1$ ならば数列は発散する. 収束することは, 別に確かめなければならない.")


def _proof():
    st.subheader("収束することの示し方")
    st.markdown("ある定数 $k$ $(0<k<1)$ について, つねに $|a_{n+1}-\\alpha|\\leqq k|a_n-\\alpha|$ が成り立てば")
    st.latex(r"0\leqq|a_n-\alpha|\leqq k^{n-1}|a_1-\alpha|\to 0")
    st.markdown("なので, 数列は $\\alpha$ に収束する. 一般項を求める必要はない.")
    with st.container(border=True):
        st.markdown("**例2** $a_1=7,\\ a_{n+1}=\\sqrt{a_n+2}$ のとき. 候補は $\\alpha=\\sqrt{\\alpha+2}$ より $\\alpha=2$ ($\\alpha=-1$ は適さない). 分子を有理化すると")
        st.latex(r"|a_{n+1}-2|=\frac{|a_n-2|}{\sqrt{a_n+2}+2}\leqq\frac12|a_n-2|")
        st.markdown("よって $\\displaystyle\\lim_{n\\to\\infty}a_n=2$.")
    st.markdown("$f(x)$ が微分可能なときは, 平均値の定理から $a_{n+1}-\\alpha=f(a_n)-f(\\alpha)=f'(c)(a_n-\\alpha)$ ($c$ は $a_n$ と $\\alpha$ の間の数)である. したがって, $\\alpha$ の近くで $|f'(x)|\\leqq k<1$ ならば, 十分近くから始めた数列は $\\alpha$ に収束する. $f'(\\alpha)>0$ のときは階段のように, $f'(\\alpha)<0$ のときはうず巻きのように近づく.")
    with st.expander("平方根を求める漸化式"):
        st.markdown("$c>0$ のとき, $a_{n+1}=\\dfrac12\\left(a_n+\\dfrac{c}{a_n}\\right)$, $a_1>0$ で表される数列は $\\sqrt c$ に収束する. $f(x)=\\dfrac12\\left(x+\\dfrac cx\\right)$ の導関数は $f'(x)=\\dfrac12\\left(1-\\dfrac{c}{x^2}\\right)$ で, $f'(\\sqrt c)=0$. 交点の近くで曲線が平らなので, とても速く近づく. 例えば $c=3,\\ a_1=2$ では")
        v = [2.0]
        for _ in range(3):
            v.append((v[-1] + 3 / v[-1]) / 2)
        st.markdown("$" + ",\\ ".join(f"a_{{{k}}}={z:.8f}" for k, z in enumerate(v[1:], 2)) + "$ $(\\sqrt3=1.73205080\\cdots)$")
        st.markdown("これは, 方程式 $x^2-c=0$ にニュートン法を使ったものである(数学IIA 1章のコラム).")


def _practice():
    st.subheader("練習問題")
    st.markdown(
        "**問1** $a_1=5,\\ a_{n+1}=\\dfrac13a_n+2$ で表される数列の一般項と極限値を求めよ.\n\n"
        "**問2** $a_1=1,\\ a_{n+1}=\\sqrt{2a_n+3}$ で表される数列について, $|a_{n+1}-3|\\leqq\\dfrac23|a_n-3|$ を示し, 極限値を求めよ.\n\n"
        "**問3** $a_1=1,\\ a_{n+1}=\\dfrac{6}{a_n+1}$ で表される数列は収束する. 極限値を求め, 近づき方が階段のようか, うず巻きのようかを答えよ.")
    if answer("pr_rc"):
        st.markdown(
            "**答1** $\\alpha=\\dfrac13\\alpha+2$ より $\\alpha=3$. $a_n=3+2\\left(\\dfrac13\\right)^{n-1}$, 極限値は $3$.\n\n"
            "**答2** $|a_{n+1}-3|=\\dfrac{|(2a_n+3)-9|}{\\sqrt{2a_n+3}+3}=\\dfrac{2|a_n-3|}{\\sqrt{2a_n+3}+3}\\leqq\\dfrac23|a_n-3|$. よって $|a_n-3|\\leqq\\left(\\dfrac23\\right)^{n-1}|a_1-3|\\to 0$ となり, 極限値は $3$.\n\n"
            "**答3** $\\alpha(\\alpha+1)=6$ で, すべての項が正なので $\\alpha=2$. $f(x)=\\dfrac{6}{x+1}$ では $f'(2)=-\\dfrac{6}{9}=-\\dfrac23<0$ なので, うず巻きのように近づく.")


def tab_recurrence():
    st.caption("教科書にない補足. 漸化式で表された数列の極限は, 大学編入試験でもよく扱われる.")
    _linear()
    _web()
    _limit()
    _proof()
    _practice()
