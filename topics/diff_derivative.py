"""数学IIA 1章 1節 4. 導関数, 5. 導関数の性質"""
import numpy as np
import plotly.graph_objects as go
import streamlit as st

from common import C1, C2, C3, C4, GRAY, layout, show
from topics.diff_function import PI_TICKS
from topics.practice import answer

# 名前 → (関数, 導関数, 図の左端, 右端, 導関数の式)
FUNCS = {
    "$x^2$": (lambda x: x ** 2, lambda x: 2 * x, -3.0, 3.0, "2x"),
    "$x^3-3x$": (lambda x: x ** 3 - 3 * x, lambda x: 3 * x ** 2 - 3, -2.5, 2.5, "3x^2-3"),
    "$\\dfrac{1}{x}$ ($x>0$)": (lambda x: 1 / x, lambda x: -1 / x ** 2, 0.3, 5.0, r"-\dfrac{1}{x^2}"),
    "$\\sqrt{x}$ ($x>0$)": (np.sqrt, lambda x: 0.5 / np.sqrt(x), 0.1, 6.0, r"\dfrac{1}{2\sqrt{x}}"),
}


def _definition():
    st.subheader("導関数")
    st.markdown("微分係数 $f'(a)$ の $a$ をいろいろ動かすと, $a$ に $f'(a)$ を対応させる新しい関数ができる. "
                "これを $f(x)$ の**導関数**といい, $f'(x)$ と書く. 導関数を求めることを**微分する**という.")
    st.latex(r"f'(x)=\lim_{h\to 0}\frac{f(x+h)-f(x)}{h}")
    st.markdown("この極限をとるとき, 動くのは $h$ だけで, $x$ は止めて考える. $y=f(x)$ の導関数は, 次のようにも書く.")
    st.latex(r"y',\qquad \frac{dy}{dx},\qquad \frac{d}{dx}f(x)")
    st.markdown("$x=a$ での微分係数 $f'(a)$ は, 導関数 $f'(x)$ に $x=a$ を代入した値である.")


def trace(funcs, key, text, pi=False):
    """接線の傾きをたどって導関数のグラフを作る図(6, 7 の項でも使う)。funcs は FUNCS と同じ形"""
    st.subheader("接線の傾きから導関数のグラフを作る")
    st.markdown(text)
    name = st.radio("関数 $f(x)$", list(funcs), horizontal=True, key=f"{key}_f")
    f, df, lo, hi, tex = funcs[name]
    t = st.slider("$x$", lo, hi, min(1.0, hi), 0.05 if hi - lo <= 5 else 0.1, key=f"{key}_t_{name}")
    x = np.linspace(lo, hi, 400)
    m = float(df(t))
    c1, c2 = st.columns(2)
    with c1:
        w = (hi - lo) * 0.22
        fig = go.Figure()
        fig.add_trace(go.Scatter(x=x, y=f(x), mode="lines", line=dict(color=C1, width=3), name="y = f(x)"))
        fig.add_trace(go.Scatter(x=[t - w, t + w], y=[float(f(t)) - m * w, float(f(t)) + m * w], mode="lines", line=dict(color=C4, width=3), name="接線"))
        fig.add_trace(go.Scatter(x=[t], y=[float(f(t))], mode="markers", marker=dict(color=C2, size=11), showlegend=False))
        y = f(x)
        pad = 0.15 * float(np.max(y) - np.min(y))
        layout(fig, height=360, xlab="x", ylab="y", xrange=(lo, hi), yrange=(float(np.min(y)) - pad, float(np.max(y)) + pad))
        if pi:
            fig.update_xaxes(**PI_TICKS)
        show(fig, key=f"{key}_fig1")
    with c2:
        u = x[x <= t]
        fig = go.Figure()
        fig.add_trace(go.Scatter(x=x, y=df(x), mode="lines", line=dict(color=GRAY, width=1, dash="dot"), name="y = f ′(x)"))
        if len(u):
            fig.add_trace(go.Scatter(x=u, y=df(u), mode="lines", line=dict(color=C4, width=3), name="たどった部分"))
        fig.add_trace(go.Scatter(x=[t], y=[m], mode="markers", marker=dict(color=C2, size=11), showlegend=False))
        y = df(x)
        pad = 0.15 * float(np.max(y) - np.min(y))
        layout(fig, height=360, xlab="x", ylab="接線の傾き", xrange=(lo, hi), yrange=(float(np.min(y)) - pad, float(np.max(y)) + pad))
        if pi:
            fig.update_xaxes(**PI_TICKS)
        show(fig, key=f"{key}_fig2")
    st.markdown(f"$x={t:g}$ のとき, 接線の傾きは ${m:.3f}$. 導関数は $f'(x)={tex}$.")
    st.caption("接線が右上がりのところでは導関数は正, 右下がりのところでは負, 水平なところでは 0 になる.")


def _power():
    st.subheader("定数と $x^n$ の導関数")
    st.latex(r"\begin{aligned}&(c)'=0\quad(c\ \text{は定数})\\ &(x^n)'=nx^{n-1}\quad(n\ \text{は正の整数})\end{aligned}")
    st.markdown("**証明** 定数関数 $f(x)=c$ では $f(x+h)-f(x)=c-c=0$ なので, 導関数は $0$ である.")
    st.markdown("$f(x)=x^n$ では, 二項定理で $(x+h)^n$ を展開すると")
    st.latex(r"""\begin{aligned}
&(x+h)^n=x^n+nx^{n-1}h\\
&\qquad+\frac{n(n-1)}{2}x^{n-2}h^2+\cdots+h^n\\
&\frac{(x+h)^n-x^n}{h}=nx^{n-1}\\
&\qquad+\frac{n(n-1)}{2}x^{n-2}h+\cdots+h^{n-1}
\end{aligned}""")
    st.markdown("2番目以降の項は, どれも $h$ を因数にもつので $h\\to 0$ で $0$ に近づく. よって $(x^n)'=nx^{n-1}$. "
                "($n=1$ のときは, 2番目以降の項がなく $(x)'=1$ である.)")


def _by_definition():
    st.subheader("定義にしたがって微分する")
    with st.container(border=True):
        st.markdown("**例1** $f(x)=\\dfrac1x\\ (x\\neq 0)$")
        st.latex(r"""\begin{aligned}
f'(x)&=\lim_{h\to 0}\frac1h\left(\frac{1}{x+h}-\frac1x\right)\\
&=\lim_{h\to 0}\frac{1}{h}\cdot\frac{-h}{x(x+h)}\\
&=\lim_{h\to 0}\frac{-1}{x(x+h)}=-\frac{1}{x^2}
\end{aligned}""")
    with st.container(border=True):
        st.markdown("**例2** $f(x)=\\sqrt{x}\\ (x>0)$")
        st.latex(r"""\begin{aligned}
f'(x)&=\lim_{h\to 0}\frac{\sqrt{x+h}-\sqrt{x}}{h}\\
&=\lim_{h\to 0}\frac{(x+h)-x}{h\left(\sqrt{x+h}+\sqrt{x}\right)}\\
&=\lim_{h\to 0}\frac{1}{\sqrt{x+h}+\sqrt{x}}=\frac{1}{2\sqrt{x}}
\end{aligned}""")


def _practice_d():
    st.subheader("練習問題")
    st.markdown(
        "**問1** 定義にしたがって, 次の関数を微分せよ. (1) $f(x)=x^2+3x$　(2) $f(x)=\\dfrac{1}{x+1}$\n\n"
        "**問2** 公式を使って, $y=x^5$ を微分せよ. また, $x=-1$ における微分係数を求めよ.\n\n"
        "**問3** $f(x)=x^3$ のグラフで, 接線の傾きが $12$ になる点の座標をすべて求めよ.")
    if answer("pr_dd"):
        st.markdown(
            "**答1** (1) $f(x+h)-f(x)=2xh+h^2+3h$ なので $f'(x)=\\displaystyle\\lim_{h\\to 0}(2x+h+3)=2x+3$. "
            "(2) $\\dfrac{1}{x+h+1}-\\dfrac{1}{x+1}=\\dfrac{-h}{(x+h+1)(x+1)}$ なので "
            "$f'(x)=\\displaystyle\\lim_{h\\to 0}\\dfrac{-1}{(x+h+1)(x+1)}=-\\dfrac{1}{(x+1)^2}$.\n\n"
            "**答2** $y'=5x^4$. $x=-1$ での微分係数は $5\\cdot(-1)^4=5$.\n\n"
            "**答3** $f'(x)=3x^2=12$ より $x=\\pm 2$. よって $(2,\\ 8)$, $(-2,\\ -8)$.")


def tab_derivative():
    _definition()
    trace(FUNCS, "dd", "$x$ を動かすと, 左の図の接線の傾きが, 右の図の点の高さになる. 点を左から右に動かして, 導関数のグラフが現れるようすを見よう.")
    _power()
    _by_definition()
    _practice_d()


# ------------------------------------------------------------
# 5. 導関数の性質
# ------------------------------------------------------------
def _rules():
    st.subheader("導関数の性質")
    st.markdown("$f(x)$, $g(x)$ が**微分可能**であるとき, 次が成り立つ($c$ は定数).")
    st.latex(r"""\begin{aligned}
\text{(1)}\quad&\{c\,f(x)\}'=c\,f'(x)\\
\text{(2)}\quad&\{f(x)\pm g(x)\}'=f'(x)\pm g'(x)\\
&\qquad\quad(\text{複号同順})\\
\text{(3)}\quad&\{f(x)g(x)\}'=f'(x)g(x)+f(x)g'(x)\\
\text{(4)}\quad&\left\{\frac{f(x)}{g(x)}\right\}'=\frac{f'(x)g(x)-f(x)g'(x)}{\{g(x)\}^2}\\
&\qquad\quad(g(x)\neq 0)\\
&\left\{\frac{1}{g(x)}\right\}'=-\frac{g'(x)}{\{g(x)\}^2}\quad(g(x)\neq 0)
\end{aligned}""")
    st.warning("積の導関数は $f'(x)g'(x)$ **ではなく**, 商の導関数は $\\dfrac{f'(x)}{g'(x)}$ **ではない**. "
               "商の分子は引き算なので, 順番にも注意する.")
    st.markdown("**例**\n\n"
                "- $(4x^3-5x^2+7)'=4\\cdot 3x^2-5\\cdot 2x+0=12x^2-10x$\n"
                "- $\\{(x^2+1)(3x-2)\\}'=2x(3x-2)+(x^2+1)\\cdot 3=9x^2-4x+3$\n"
                "- $\\left(\\dfrac{2x}{x^2+1}\\right)'=\\dfrac{2(x^2+1)-2x\\cdot 2x}{(x^2+1)^2}=\\dfrac{-2x^2+2}{(x^2+1)^2}$")


def _product_figure():
    st.subheader("積の導関数を長方形の面積で見る")
    st.markdown("縦 $f(x)$, 横 $g(x)$ の長方形の面積が $f(x)g(x)$ である. $x$ が $h$ だけ増えると, 面積は3つの部分だけ増える"
                "(図は $f$, $g$ がどちらも増える場合). ここでは $f(x)=x$, $g(x)=x^2$ の $x=1$ での例をかく.")
    c1, c2 = st.columns([1, 2])
    with c1:
        h = st.select_slider("$h$", [0.5, 0.4, 0.3, 0.2, 0.1, 0.05, 0.01], value=0.5, key="dr_h")
    f0, g0, f1, g1 = 1.0, 1.0, 1 + h, (1 + h) ** 2
    d_f, d_g = f1 - f0, g1 - g0
    with c2:
        fig = go.Figure()

        def rect(x0, y0, x1, y1, col, name):
            fig.add_trace(go.Scatter(x=[x0, x1, x1, x0, x0], y=[y0, y0, y1, y1, y0], mode="lines", fill="toself",
                                     line=dict(color=col, width=1), name=name))
        rect(0, 0, g0, f0, C1, "f(x)g(x)")
        rect(0, f0, g0, f1, C2, "① f の増加 × g(x)")
        rect(g0, 0, g1, f0, C3, "② f(x) × g の増加")
        rect(g0, f0, g1, f1, GRAY, "③ 増加 × 増加")
        layout(fig, height=400, xlab="g の長さ", ylab="f の長さ", xrange=(0, 2.4), yrange=(0, 1.7))
        show(fig, key="dr_rect")
    st.markdown(f"面積の増加を $h={h:g}$ で割ると\n\n"
                f"- ① $\\dfrac{{f(x+h)-f(x)}}{{h}}\\,g(x)={d_f * g0 / h:.3f}$ → $f'(x)g(x)=1$\n"
                f"- ② $f(x)\\,\\dfrac{{g(x+h)-g(x)}}{{h}}={f0 * d_g / h:.3f}$ → $f(x)g'(x)=2$\n"
                f"- ③ 増加どうしの積 $\\div h={d_f * d_g / h:.3f}$ → $0$")
    st.markdown("$h\\to 0$ で ③ は消え, ① と ② が残る. これが $f'(x)g(x)+f(x)g'(x)$ である.")


def _proof():
    st.subheader("性質の証明")
    st.markdown("(1), (2) は, 極限値の性質からすぐに導ける. (3), (4) では次のことを使う.")
    st.markdown("**準備** $f(x)$ が微分可能ならば, $h\\to 0$ のとき $f(x+h)\\to f(x)$. 実際, $h\\neq 0$ で")
    st.latex(r"f(x+h)-f(x)=\frac{f(x+h)-f(x)}{h}\cdot h\ \to\ f'(x)\cdot 0=0")
    with st.expander("(3) 積の導関数の証明", expanded=True):
        st.markdown("分子に $f(x)g(x+h)$ を引いて足す.")
        st.latex(r"""\begin{aligned}
&\frac{f(x+h)g(x+h)-f(x)g(x)}{h}\\
&=\frac{f(x+h)-f(x)}{h}\,g(x+h)\\
&\qquad+f(x)\,\frac{g(x+h)-g(x)}{h}\\
&\to f'(x)g(x)+f(x)g'(x)\quad(h\to 0)
\end{aligned}""")
    with st.expander("(4) 商の導関数の証明"):
        st.markdown("まず $\\dfrac{1}{g(x)}$ を微分する. $g(x)\\neq 0$ で $g(x+h)\\to g(x)$ なので, $h$ が $0$ に十分近ければ $g(x+h)\\neq 0$ である.")
        st.latex(r"""\begin{aligned}
&\frac1h\left\{\frac{1}{g(x+h)}-\frac{1}{g(x)}\right\}\\
&=-\frac{g(x+h)-g(x)}{h}\cdot\frac{1}{g(x+h)g(x)}\\
&\to-\frac{g'(x)}{\{g(x)\}^2}\quad(h\to 0)
\end{aligned}""")
        st.markdown("これと積の導関数から")
        st.latex(r"""\begin{aligned}
&\left\{f(x)\cdot\frac{1}{g(x)}\right\}'\\
&=f'(x)\cdot\frac{1}{g(x)}-f(x)\cdot\frac{g'(x)}{\{g(x)\}^2}\\
&=\frac{f'(x)g(x)-f(x)g'(x)}{\{g(x)\}^2}
\end{aligned}""")


def _negative_power():
    st.subheader("$n$ が負の整数のときの $x^n$")
    st.markdown("$n$ を正の整数とすると, $x\\neq 0$ で, 商の導関数から")
    st.latex(r"""\begin{aligned}
(x^{-n})'&=\left(\frac{1}{x^n}\right)'=-\frac{nx^{n-1}}{x^{2n}}\\
&=-nx^{-n-1}
\end{aligned}""")
    st.markdown("$x^0=1$ の導関数は $0$ なので, 公式 $(x^n)'=nx^{n-1}$ は, $x\\neq 0$ で**すべての整数** $n$ について成り立つ.")
    st.markdown("**例** $\\left(\\dfrac{3}{x^2}\\right)'=(3x^{-2})'=-6x^{-3}=-\\dfrac{6}{x^3}$")


def _rational_power():
    st.subheader("指数が有理数のときの $x^r$")
    st.markdown("$x>0$ のとき, 公式は**有理数**の指数 $r$ についても成り立つ.")
    st.latex(r"(x^r)'=rx^{r-1}\quad(x>0,\ r\ \text{は有理数})")
    st.markdown("**例**\n\n"
                "- $(\\sqrt{x})'=(x^{\\frac12})'=\\dfrac12x^{-\\frac12}=\\dfrac{1}{2\\sqrt{x}}$\n"
                "- $(\\sqrt[3]{x^2})'=(x^{\\frac23})'=\\dfrac23x^{-\\frac13}=\\dfrac{2}{3\\sqrt[3]{x}}$\n"
                "- $\\left(\\dfrac{1}{\\sqrt{x}}\\right)'=(x^{-\\frac12})'=-\\dfrac12x^{-\\frac32}=-\\dfrac{1}{2x\\sqrt{x}}$")
    st.caption("根号は, まず指数の形に直してから微分し, 最後に必要なら根号の形にもどす.")
    with st.expander("公式の証明"):
        st.markdown("$n$ を正の整数とする. **はじめに** $x^{\\frac1n}$ を微分する. $u=(x+h)^{\\frac1n}$, $v=x^{\\frac1n}$ とおくと, $h=u^n-v^n$ で")
        st.latex(r"""\begin{aligned}
&u^n-v^n\\
&=(u-v)(u^{n-1}+u^{n-2}v+\cdots+v^{n-1})\\
&\frac{u-v}{h}=\frac{1}{u^{n-1}+u^{n-2}v+\cdots+v^{n-1}}
\end{aligned}""")
        st.markdown("右辺の分母は $v^{n-1}$ 以上なので $|u-v|\\leqq\\dfrac{|h|}{v^{n-1}}$ となり, $h\\to 0$ のとき $u\\to v$. よって分母は $nv^{n-1}$ に近づき")
        st.latex(r"(x^{\frac1n})'=\frac{1}{nv^{n-1}}=\frac1n\left(x^{\frac1n}\right)^{1-n}=\frac1nx^{\frac1n-1}")
        st.markdown("**次に** $m$ を正の整数とし, $g(x)=x^{\\frac1n}$ とおく. 積の導関数の公式をくり返し使うと $\\{g(x)^m\\}'=m\\,g(x)^{m-1}g'(x)$ なので")
        st.latex(r"(x^{\frac mn})'=m\,x^{\frac{m-1}{n}}\cdot\frac1nx^{\frac1n-1}=\frac mnx^{\frac mn-1}")
        st.markdown("**最後に**, 負の指数は $x^{-\\frac mn}=\\dfrac{1}{x^{\\frac mn}}$ として, 商の導関数の公式を使えばよい.")


def _linear():
    st.subheader("$f(ax+b)$ の導関数")
    st.markdown("$f(x)$ が微分可能で, $a$, $b$ が定数 ($a\\neq 0$) のとき")
    st.latex(r"\{f(ax+b)\}'=a\,f'(ax+b)")
    st.markdown("右辺の $f'(ax+b)$ は, $f(x)$ を**微分してから** $x$ に $ax+b$ を代入したものである.")
    with st.expander("証明"):
        st.markdown("$u=ax+b$ とおく. $x$ が $h$ だけ増えると $u$ は $ah$ だけ増えるので, $k=ah$ とおくと, $h\\to 0$ のとき $k\\to 0$ で")
        st.latex(r"""\begin{aligned}
&\{f(ax+b)\}'\\
&=\lim_{h\to 0}\frac{f(u+ah)-f(u)}{h}\\
&=\lim_{k\to 0}a\cdot\frac{f(u+k)-f(u)}{k}=a\,f'(u)
\end{aligned}""")
    st.markdown("**例**\n\n"
                "- $\\{(2x+1)^4\\}'=2\\cdot 4(2x+1)^3=8(2x+1)^3$\n"
                "- $(\\sqrt{3x+1})'=3\\cdot\\dfrac12(3x+1)^{-\\frac12}=\\dfrac{3}{2\\sqrt{3x+1}}$")
    st.warning("$x$ の係数 $a$ をかけ忘れやすい. $\\{(2x+1)^4\\}'=4(2x+1)^3$ は誤りである.")


def _practice_r():
    st.subheader("練習問題")
    st.markdown(
        "次の関数を微分せよ.\n\n"
        "**問1** (1) $y=2x^4-3x^2+5x-1$　(2) $y=(x^2-3)(2x+1)$\n\n"
        "**問2** (1) $y=\\dfrac{2x-1}{x+3}$　(2) $y=\\dfrac{1}{x^2+1}$　(3) $y=x-\\dfrac{2}{x^3}$　(4) $y=x\\sqrt{x}$　(5) $y=\\dfrac{1}{\\sqrt[3]{x}}$　(6) $y=(5x-2)^3$\n\n"
        "**問3** $f(x)$, $g(x)$, $k(x)$ が微分可能なとき, $\\{f(x)g(x)k(x)\\}'$ を求めよ.")
    if answer("pr_dr"):
        st.markdown(
            "**答1** (1) $y'=8x^3-6x+5$. (2) $y'=2x(2x+1)+(x^2-3)\\cdot 2=6x^2+2x-6$.\n\n"
            "**答2** (1) $y'=\\dfrac{2(x+3)-(2x-1)}{(x+3)^2}=\\dfrac{7}{(x+3)^2}$. "
            "(2) $y'=-\\dfrac{2x}{(x^2+1)^2}$. "
            "(3) $y=x-2x^{-3}$ より $y'=1+6x^{-4}=1+\\dfrac{6}{x^4}$. "
            "(4) $y=x^{\\frac32}$ より $y'=\\dfrac32x^{\\frac12}=\\dfrac32\\sqrt{x}$. "
            "(5) $y=x^{-\\frac13}$ より $y'=-\\dfrac13x^{-\\frac43}=-\\dfrac{1}{3x\\sqrt[3]{x}}$. (6) $y'=5\\cdot 3(5x-2)^2=15(5x-2)^2$.\n\n"
            "**答3** $f(x)g(x)$ を1つの関数とみて, 積の公式を2回使う. "
            "$f'(x)g(x)k(x)+f(x)g'(x)k(x)+f(x)g(x)k'(x)$.")


def tab_rules():
    _rules()
    _product_figure()
    _proof()
    _negative_power()
    _rational_power()
    _linear()
    _practice_r()
