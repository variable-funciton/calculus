"""数学IIA 1章 1節 3. 微分係数"""
import numpy as np
import plotly.graph_objects as go
import streamlit as st

from common import C1, C2, C3, C4, GRAY, layout, show

# 名前 → (計算する関数, 微分係数の値, a の左端, 右端, 図の左端, 右端)
FUNCS = {
    "$x^2$": (lambda x: x ** 2, lambda a: 2 * a, -2.0, 2.0, -3.5, 3.5),
    "$x^3-3x$": (lambda x: x ** 3 - 3 * x, lambda a: 3 * a ** 2 - 3, -2.0, 2.0, -3.0, 3.0),
    "$\\sqrt{x}$": (np.sqrt, lambda a: 0.5 / np.sqrt(a), 0.5, 4.0, 0.0, 6.0),
    "$\\dfrac{1}{x}$": (lambda x: 1 / x, lambda a: -1 / a ** 2, 0.5, 3.0, 0.15, 5.0),
}
STEPS = [2.0, 1.0, 0.5, 0.1, 0.01, 0.001]


def slope(f, a, h):
    """a から a+h までの平均変化率"""
    return float((f(a + h) - f(a)) / h)


def _average():
    st.subheader("平均変化率")
    st.markdown("関数 $y=f(x)$ で, $x$ が $a$ から $b$ まで変わるとき, $y$ の変化量と $x$ の変化量の比")
    st.latex(r"\frac{f(b)-f(a)}{b-a}\qquad(a\neq b)")
    st.markdown("を, $x=a$ から $x=b$ までの**平均変化率**という. "
                "これは, グラフ上の2点 $\\mathrm{A}(a,\\ f(a))$, $\\mathrm{B}(b,\\ f(b))$ を通る直線の傾きである.")
    st.markdown("**例** $f(x)=x^2$ で, $x$ が $1$ から $3$ まで変わるときの平均変化率は $\\dfrac{3^2-1^2}{3-1}=\\dfrac{8}{2}=4$.")


def _definition():
    st.subheader("微分係数")
    st.markdown("$b=a+h$ とおいて, $h$ を限りなく $0$ に近づける. 平均変化率が一定の値に限りなく近づくとき, その極限値を "
                "$x=a$ における $f(x)$ の**微分係数**といい, $f'(a)$ と書く.")
    st.latex(r"f'(a)=\lim_{h\to 0}\frac{f(a+h)-f(a)}{h}")
    st.markdown("この極限値があるとき, $f(x)$ は $x=a$ で**微分可能**であるという. "
                "$a+h=x$ とおくと, $h\\to 0$ のとき $x\\to a$ なので, 次のようにも書ける.")
    st.latex(r"f'(a)=\lim_{x\to a}\frac{f(x)-f(a)}{x-a}")
    st.markdown("B を A に近づけると, 直線 AB は, 点 A を通り傾き $f'(a)$ の直線に近づく. この直線を, 点 A における**接線**という. "
                "つまり**微分係数は接線の傾き**である.")
    c1, c2 = st.columns([1, 2])
    with c1:
        name = st.radio("関数 $f(x)$", list(FUNCS), key="dc_f")
        f, df, alo, ahi, lo, hi = FUNCS[name]
        a = st.slider("$a$", alo, ahi, 1.0, 0.1, key=f"dc_a_{name}")
        side = st.radio("B の位置", ["右側 ($h>0$)", "左側 ($h<0$)"], key="dc_side")
        k = st.select_slider("$h$ の大きさ", STEPS, value=1.0, key="dc_h")
        h = k if side.startswith("右") else -k
        inside = a + h > 0 or name in list(FUNCS)[:2] or (a + h == 0 and name == "$\\sqrt{x}$")
    d = float(df(a))
    with c2:
        x = np.linspace(lo, hi, 400)
        fig = go.Figure()
        fig.add_trace(go.Scatter(x=x, y=f(x), mode="lines", line=dict(color=C1, width=3), name="y = f(x)"))
        fig.add_trace(go.Scatter(x=x, y=f(a) + d * (x - a), mode="lines", line=dict(color=C4, width=2, dash="dash"), name="接線"))
        if inside:
            m = slope(f, a, h)
            fig.add_trace(go.Scatter(x=x, y=f(a) + m * (x - a), mode="lines", line=dict(color=C3, width=2), name="直線 AB"))
            fig.add_trace(go.Scatter(x=[a + h], y=[float(f(a + h))], mode="markers", marker=dict(color=C3, size=11), name="B"))
        fig.add_trace(go.Scatter(x=[a], y=[float(f(a))], mode="markers", marker=dict(color=C2, size=11), name="A"))
        y = f(x)
        ylo, yhi = float(np.min(y)), float(np.max(y))
        layout(fig, height=430, xlab="x", ylab="y", xrange=(lo, hi), yrange=(max(ylo, -7) - 0.8, min(yhi, 9) + 0.8))
        show(fig, key="dc_fig")
    if inside:
        st.markdown(f"$a={a:g}$, $h={h:g}$ のとき, 直線 AB の傾き(平均変化率)は ${slope(f, a, h):.4f}$, 接線の傾き(微分係数)は ${d:.4f}$.")
    else:
        st.info("$a+h$ が定義域に入っていない. $h$ の大きさを小さくしよう.")


def _example():
    st.subheader("定義にしたがって微分係数を求める")
    with st.container(border=True):
        st.markdown("**例1** $f(x)=x^2$ の $x=3$ における微分係数")
        st.latex(r"""\begin{aligned}
f'(3)&=\lim_{h\to 0}\frac{(3+h)^2-3^2}{h}\\
&=\lim_{h\to 0}\frac{6h+h^2}{h}=\lim_{h\to 0}(6+h)=6
\end{aligned}""")
    with st.container(border=True):
        st.markdown("**例2** $f(x)=\\sqrt{x}$ の $x=4$ における微分係数")
        st.latex(r"""\begin{aligned}
f'(4)&=\lim_{h\to 0}\frac{\sqrt{4+h}-2}{h}\\
&=\lim_{h\to 0}\frac{(4+h)-4}{h\left(\sqrt{4+h}+2\right)}\\
&=\lim_{h\to 0}\frac{1}{\sqrt{4+h}+2}=\frac14
\end{aligned}""")
    st.markdown("$h$ を $0$ とおくと $\\dfrac00$ の形になる. **$h$ で約分してから** $h\\to 0$ とするのが計算のこつである.")


def _not_diff():
    st.subheader("微分可能でない例")
    st.markdown("$f(x)=|x|$ の $x=0$ では")
    st.latex(r"\lim_{h\to +0}\frac{|h|}{h}=1,\qquad \lim_{h\to -0}\frac{|h|}{h}=-1")
    st.markdown("となり, 右と左の極限値が一致しない. よって $f(x)=|x|$ は $x=0$ で**微分可能でない**. "
                "グラフは原点でとがっていて, 接線が1本に決まらない.")
    x = np.linspace(-2, 2, 201)
    fig = go.Figure()
    fig.add_trace(go.Scatter(x=x, y=np.abs(x), mode="lines", line=dict(color=C1, width=3), name="y = |x|"))
    fig.add_trace(go.Scatter(x=[-2, 2], y=[-2, 2], mode="lines", line=dict(color=C2, width=1.5, dash="dot"), name="傾き 1(右側)"))
    fig.add_trace(go.Scatter(x=[-2, 2], y=[2, -2], mode="lines", line=dict(color=GRAY, width=1.5, dash="dot"), name="傾き −1(左側)"))
    layout(fig, height=300, xlab="x", ylab="y", yrange=(-1, 2.2))
    show(fig, key="dc_abs_fig")


def _practice():
    st.subheader("練習問題")
    st.markdown(
        "**問1** $f(x)=x^2-2x$ で, $x$ が $1$ から $4$ まで変わるときの平均変化率を求めよ.\n\n"
        "**問2** 定義にしたがって, 次の微分係数を求めよ. (1) $f(x)=x^2-2x$, $f'(3)$　(2) $f(x)=\\dfrac1x$, $f'(2)$\n\n"
        "**問3** $f(x)$ が $x=a$ で微分可能なとき, $\\displaystyle\\lim_{h\\to 0}\\dfrac{f(a+3h)-f(a)}{h}$ を $f'(a)$ で表せ.")
    if st.toggle("解答・解説を表示", key="pr_dc"):
        st.markdown(
            "**答1** $f(4)=8$, $f(1)=-1$ より $\\dfrac{8-(-1)}{4-1}=3$.\n\n"
            "**答2** (1) $f(3+h)-f(3)=(3+h)^2-2(3+h)-3=4h+h^2$ なので "
            "$f'(3)=\\displaystyle\\lim_{h\\to 0}(4+h)=4$. "
            "(2) $\\dfrac{1}{2+h}-\\dfrac12=\\dfrac{-h}{2(2+h)}$ なので $f'(2)=\\displaystyle\\lim_{h\\to 0}\\dfrac{-1}{2(2+h)}=-\\dfrac14$.\n\n"
            "**答3** $k=3h$ とおくと $h\\to 0$ のとき $k\\to 0$ で, "
            "$\\displaystyle\\lim_{h\\to 0}\\dfrac{f(a+3h)-f(a)}{h}=\\lim_{k\\to 0}3\\cdot\\dfrac{f(a+k)-f(a)}{k}=3f'(a)$.")


def tab_coef():
    _average()
    _definition()
    _example()
    _not_diff()
    _practice()
