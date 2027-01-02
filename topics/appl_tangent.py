"""数学IIA 2章 1節 1. 接線と法線"""
import numpy as np
import plotly.graph_objects as go
import streamlit as st

from common import C1, C2, C3, C4, GRAY, layout, show
from topics.practice import answer

E = float(np.e)
# 名前 → (関数, 導関数, a の左端, 右端, 図の左端, 右端)
FUNCS = {
    "$y=x^2$": (lambda x: x ** 2, lambda x: 2 * x, -1.5, 1.5, -3.5, 3.5),
    "$y=x^3-3x$": (lambda x: x ** 3 - 3 * x, lambda x: 3 * x ** 2 - 3, -2.0, 2.0, -4.0, 4.0),
    "$y=e^x$": (np.exp, np.exp, -2.0, 1.2, -4.0, 4.0),
    "$y=\\log x$": (np.log, lambda x: 1 / x, 0.3, 4.0, 0.02, 7.0),
}


def _line(x, y, name=None, color=C1, width=3, dash="solid"):
    return go.Scatter(x=x, y=y, mode="lines", line=dict(color=color, width=width, dash=dash), name=name, showlegend=name is not None)


def _dot(x, y, name=None, color=C2):
    return go.Scatter(x=[x], y=[y], mode="markers", marker=dict(color=color, size=11), name=name, showlegend=name is not None)


def line_text(m, k):
    """y = mx + k(小数第2位まで)"""
    return f"y={m + 0.0:.2f}x{'+' if k >= 0 else '-'}{abs(k):.2f}"


def _equations():
    st.subheader("接線と法線の方程式")
    st.markdown("曲線 $y=f(x)$ 上の点 $(a,\\ f(a))$ における接線は, この点を通り傾き $f'(a)$ の直線なので")
    st.latex(r"y-f(a)=f'(a)(x-a)")
    st.markdown("接点を通り, 接線に垂直な直線を**法線**という. 垂直な2直線の傾きの積は $-1$ なので, $f'(a)\\neq 0$ のとき")
    st.latex(r"y-f(a)=-\frac{1}{f'(a)}(x-a)")
    st.markdown("$f'(a)=0$ のとき, 接線は $y=f(a)$ ($x$ 軸に平行), 法線は $x=a$ ($y$ 軸に平行)である.")
    c1, c2 = st.columns([1, 2])
    with c1:
        name = st.radio("曲線", list(FUNCS), key="tn_f")
        f, df, lo, hi, xl, xr = FUNCS[name]
        a = st.slider("接点の $x$ 座標 $a$", lo, hi, 1.0, 0.1, key=f"tn_a_{name}")
        y0, m = float(f(a)), float(df(a))
        st.markdown(f"接点 $({a:g},\\ {y0:.2f})$, $\\ f'(a)={m + 0.0:.2f}$")
        st.markdown(f"接線: ${line_text(m, y0 - m * a)}$")
        flat = abs(m) < 1e-9
        st.markdown(f"法線: $x={a:g}$" if flat else f"法線: ${line_text(-1 / m, y0 + a / m)}$")
    with c2:
        x = np.linspace(xl, xr, 400)
        R = 3.5
        fig = go.Figure()
        fig.add_trace(_line(x, f(x), "曲線"))
        d = 6 / np.hypot(1, m)
        fig.add_trace(_line([a - d, a + d], [y0 - m * d, y0 + m * d], "接線", C4, 2.5))
        fig.add_trace(_line([a + m * d, a - m * d], [y0 - d, y0 + d], "法線", C3, 2.5))
        fig.add_trace(_dot(a, y0, "接点"))
        layout(fig, height=450, equal=True, xlab="x", ylab="y", xrange=(a - R, a + R), yrange=(y0 - R, y0 + R))
        show(fig, key="tn_fig")
    st.caption("縦と横の目盛りの幅をそろえてあるので, 接線と法線が垂直に見える.")


def _examples():
    st.subheader("計算のしかた")
    with st.container(border=True):
        st.markdown("**例1** $y=x^3-2x$ の $x=1$ の点における接線と法線")
        st.markdown("接点は $(1,\\ -1)$. $y'=3x^2-2$ より傾きは $1$.\n\n接線: $y+1=1\\cdot(x-1)$, すなわち $y=x-2$.\n\n法線: $y+1=-1\\cdot(x-1)$, すなわち $y=-x$.")
    with st.container(border=True):
        st.markdown("**例2** 点 $(1,\\ -3)$ から曲線 $y=x^2$ に引いた接線")
        st.markdown("**接点がわからないので**, 接点を $(t,\\ t^2)$ とおく. 接線は $y-t^2=2t(x-t)$, すなわち $y=2tx-t^2$. これが点 $(1,\\ -3)$ を通るので")
        st.latex(r"-3=2t-t^2,\qquad t^2-2t-3=0,\qquad t=-1,\ 3")
        st.markdown("よって, 接線は $y=-2x-1$ と $y=6x-9$ の2本である.")
    st.warning("例2 の点 $(1,\\ -3)$ は曲線の上にない. $x=1$ を $y'$ に代入して傾きを求めるのは誤りである.")


def _outside():
    st.subheader("曲線の外の点から引いた接線")
    st.markdown("接点 $(t,\\ t^2)$ を動かして, 接線が点 $\\mathrm{P}$ を通るところをさがそう.")
    c1, c2 = st.columns([1, 2])
    with c1:
        q = st.slider("P の $y$ 座標 (P の $x$ 座標は $1$)", -4.0, 3.0, -3.0, 0.5, key="tn_q")
        t = st.slider("接点の $x$ 座標 $t$", -2.0, 4.0, 0.0, 0.1, key="tn_t")
        gap = 2 * t - t * t - q
        st.markdown(f"接線の $x=1$ での高さ: ${2 * t - t * t + 0.0:.2f}$")
        if abs(gap) < 0.005:
            st.success("P を通っている.")
        D = 1 - q
        st.markdown(f"$t^2-2t{'+' if q >= 0 else '-'}{abs(q):g}=0$ の実数解: " + ("2個(接線は2本)" if D > 0 else "1個(P は曲線上の点)" if D == 0 else "なし(接線は引けない)"))
    with c2:
        x = np.linspace(-3, 5, 300)
        fig = go.Figure()
        fig.add_trace(_line(x, x ** 2, "y = x²"))
        fig.add_trace(_line(x, 2 * t * x - t * t, "接線", C4, 2.5))
        fig.add_trace(_dot(t, t * t, "接点"))
        fig.add_trace(_dot(1, q, "P", C3))
        layout(fig, height=400, xlab="x", ylab="y", xrange=(-3, 5), yrange=(-6, 14))
        show(fig, key="tn_fig2")


def _practice():
    st.subheader("練習問題")
    st.markdown(
        "**問1** 次の曲線の, ( ) の $x$ の値に対応する点における接線と法線の方程式を求めよ. (1) $y=x^2-3x$ ($x=2$)　(2) $y=e^{2x}$ ($x=0$)　(3) $y=\\sin x$ $\\left(x=\\dfrac{\\pi}{2}\\right)$\n\n"
        "**問2** 原点から曲線 $y=e^x$ に引いた接線の方程式を求めよ.\n\n"
        "**問3** 曲線 $y=x^3-x$ の接線で, 直線 $y=2x$ に平行なものを求めよ.")
    if answer("pr_tn"):
        st.markdown(
            "**答1** (1) 点 $(2,\\ -2)$, $y'=2x-3=1$. 接線 $y=x-4$, 法線 $y=-x$. "
            "(2) 点 $(0,\\ 1)$, $y'=2e^{2x}=2$. 接線 $y=2x+1$, 法線 $y=-\\dfrac12x+1$. "
            "(3) 点 $\\left(\\dfrac{\\pi}{2},\\ 1\\right)$, $y'=\\cos x=0$. 接線 $y=1$, 法線 $x=\\dfrac{\\pi}{2}$.\n\n"
            "**答2** 接点を $(t,\\ e^t)$ とおくと, 接線は $y=e^tx+(1-t)e^t$. 原点を通るので $(1-t)e^t=0$, $t=1$. よって $y=ex$.\n\n"
            "**答3** $3x^2-1=2$ より $x=\\pm 1$. 接点は $(1,\\ 0)$, $(-1,\\ 0)$ で, 接線は $y=2x-2$, $y=2x+2$.")


def tab_tangent():
    _equations()
    _examples()
    _outside()
    _practice()
