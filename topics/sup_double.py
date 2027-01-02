"""数学IV 3章 の補章(教科書II 5章 3節): 極座標変換(境界の円が原点を通る領域)"""
import numpy as np
import plotly.graph_objects as go
import streamlit as st

from common import C1, C2, C3, C4, GRAY, layout, show
from topics.double_basic import simpson
from topics.double_change import fill
from topics.int_basic import _dot, _line
from topics.partial_basic import curve3, scene3, surface
from topics.practice import answer

PI = float(np.pi)


def _oc_idea():
    st.subheader("円周が原点を通る円")
    st.markdown("円 $(x-a)^2+y^2=a^2$ $(a>0)$ は, 原点を通る. 展開すると $x^2+y^2=2ax$ で, 極座標では $r^2=2ar\\cos\\theta$, すなわち")
    st.latex(r"r=2a\cos\theta\qquad\left(-\frac{\pi}{2}\leqq\theta\leqq\frac{\pi}{2}\right)")
    st.markdown("となる. 図形でも確かめられる. 円の直径を OA, 円周上の点を P とすると, $\\angle\\mathrm{OPA}$ は直角なので $\\mathrm{OP}=\\mathrm{OA}\\cos\\theta=2a\\cos\\theta$ である.")
    kind = st.radio("円", ["$x^2+y^2\\leqq 2ax$", "$x^2+y^2\\leqq 2ay$"], horizontal=True, key="ocd_k")
    X = "2ax" in kind
    c1, c2 = st.columns(2)
    with c1:
        a = st.slider("$a$", 0.5, 2.0, 1.5, 0.25, key="ocd_a")
    with c2:
        lo, hi = (-85, 85) if X else (5, 175)
        d = st.slider("$\\theta$ (度)", lo, hi, 35, 5, key=f"ocd_d_{X}")
    t = float(np.radians(d))
    R = 2 * a * float(np.cos(t) if X else np.sin(t))
    u = np.linspace(0, 2 * PI, 300)
    cx, cy = (a, 0.0) if X else (0.0, a)
    A = (2 * a, 0.0) if X else (0.0, 2 * a)
    P = (R * float(np.cos(t)), R * float(np.sin(t)))
    s = np.linspace(-PI / 2 if X else 0, t, 80)
    q = 2 * a * (np.cos(s) if X else np.sin(s))
    fig = go.Figure()
    fig.add_trace(_line(cx + a * np.cos(u), cy + a * np.sin(u), "円", C1, 3))
    fig.add_trace(fill(np.append(q * np.cos(s), 0), np.append(q * np.sin(s), 0), "rgba(31,119,180,0.25)", C1))
    fig.add_trace(_line([0, P[0]], [0, P[1]], "OP = r の範囲", C2, 4))
    fig.add_trace(_line([P[0], A[0]], [P[1], A[1]], None, GRAY, 1.5, "dash"))
    fig.add_trace(_line([0, A[0]], [0, A[1]], None, GRAY, 1.5, "dash"))
    fig.add_trace(go.Scatter(x=[0, A[0], P[0]], y=[0, A[1], P[1]], mode="markers+text", text=["O", "A", "P"], textposition=["bottom left", "bottom right" if X else "top right", "top right"],
                             marker=dict(color=C2, size=8), showlegend=False))
    layout(fig, height=430, xlab="x", ylab="y", xrange=(-0.6, 4.4) if X else (-2.5, 2.5), yrange=(-2.5, 2.5) if X else (-0.6, 4.4), equal=True, legend=False)
    show(fig, key="ocd_fig")
    st.markdown(f"$\\theta={d}^\\circ$ の半直線の上では, $r$ は $0$ から $2a\\{'cos' if X else 'sin'}\\theta={R:.3f}$ まで動く.")
    st.markdown("| 領域 $D$ | $r$ の範囲 | $\\theta$ の範囲 |\n|:-:|:-:|:-:|\n"
                "| $x^2+y^2\\leqq 2ax$ | $0\\leqq r\\leqq 2a\\cos\\theta$ | $-\\dfrac{\\pi}{2}\\leqq\\theta\\leqq\\dfrac{\\pi}{2}$ |\n"
                "| $x^2+y^2\\leqq 2ax,\\ y\\geqq 0$ | $0\\leqq r\\leqq 2a\\cos\\theta$ | $0\\leqq\\theta\\leqq\\dfrac{\\pi}{2}$ |\n"
                "| $x^2+y^2\\leqq 2ay$ | $0\\leqq r\\leqq 2a\\sin\\theta$ | $0\\leqq\\theta\\leqq\\pi$ |\n"
                "| $x^2+y^2\\leqq 2ay,\\ x\\geqq 0$ | $0\\leqq r\\leqq 2a\\sin\\theta$ | $0\\leqq\\theta\\leqq\\dfrac{\\pi}{2}$ |")
    st.warning("$r$ の範囲の端が $\\theta$ の式になるので, **先に $r$ で積分**し, その結果を $\\theta$ で積分する. $r$ の積分と $\\theta$ の積分の積に分けることはできない.")


def _oc_ex():
    with st.container(border=True):
        st.markdown("**例1** $D:\\ x^2+y^2\\leqq 2x,\\ y\\geqq 0$ のとき")
        st.latex(r"""\begin{aligned}
&\iint_Dxy\,dxdy\\
&=\int_0^{\frac{\pi}{2}}\left\{\int_0^{2\cos\theta}r^3\cos\theta\sin\theta\,dr\right\}d\theta\\
&=\int_0^{\frac{\pi}{2}}\left[\frac{r^4}{4}\right]_0^{2\cos\theta}\cos\theta\sin\theta\,d\theta\\
&=4\int_0^{\frac{\pi}{2}}\cos^5\theta\sin\theta\,d\theta\\
&=4\left[-\frac{\cos^6\theta}{6}\right]_0^{\frac{\pi}{2}}=\frac23
\end{aligned}""")


SOL = {  # 名前 → (r の関数 f, z の最大, 体積の式, 説明)
    "$z=\\dfrac{x^2+y^2}{2}$": (lambda r: r * r / 2, 2.0, r"\dfrac{3\pi}{4}", 0.75 * PI),
    "$z=\\sqrt{4-x^2-y^2}$": (lambda r: np.sqrt(np.maximum(4 - r * r, 0)), 2.0, r"\dfrac{8\pi}{3}-\dfrac{32}{9}", 8 * PI / 3 - 32 / 9),
    "$z=2-\\sqrt{x^2+y^2}$": (lambda r: 2 - r, 2.0, r"2\pi-\dfrac{32}{9}", 2 * PI - 32 / 9),
}


def _oc_vol():
    st.subheader("円柱で切り取った立体の体積")
    st.markdown("円 $x^2+y^2=2x$ の周を通って $z$ 軸に平行な直線の作る円柱を考え, 曲面 $z=f(x,\\ y)$ の下, $xy$ 平面の上にある部分の体積を求める. 底面は $D:\\ 0\\leqq r\\leqq 2\\cos\\theta,\\ -\\dfrac{\\pi}{2}\\leqq\\theta\\leqq\\dfrac{\\pi}{2}$ である.")
    name = st.radio("曲面", list(SOL), horizontal=True, key="ocd_s")
    f, zm, tex, V = SOL[name]
    d = st.slider("どこまで積分するか $\\theta$ (度)", -85, 90, 40, 5, key="ocd_t")
    t1 = float(np.radians(d))
    S, T = np.meshgrid(np.linspace(0, 1, 25), np.linspace(-PI / 2, t1, 60))
    R = S * 2 * np.cos(T)
    fig = go.Figure()
    R0, T0 = np.meshgrid(np.linspace(0, 2, 25), np.linspace(0, 2 * PI, 61))
    fig.add_trace(surface(R0 * np.cos(T0), R0 * np.sin(T0), f(R0), "#c8cdd3", 0.25))
    fig.add_trace(surface(R * np.cos(T), R * np.sin(T), f(R)))
    b, H = np.linspace(-PI / 2, t1, 60), np.array([0.0, 1.0])
    q = 2 * np.cos(b)
    fig.add_trace(surface(np.tile(q * np.cos(b), (2, 1)), np.tile(q * np.sin(b), (2, 1)), np.outer(H, f(q)), C4, 0.5))
    rr = np.linspace(0, 2 * np.cos(t1), 30)
    fig.add_trace(surface(np.tile(rr * np.cos(t1), (2, 1)), np.tile(rr * np.sin(t1), (2, 1)), np.outer(H, f(rr)), C3, 0.5))
    u = np.linspace(0, 2 * PI, 200)
    fig.add_trace(curve3(1 + np.cos(u), np.sin(u), 0, C2, 5))
    scene3(fig, (-2, 2), (-2, 2), (0, zm + 0.1), 430, eye=(1.6, -2.1, 1.2), az=0.7)
    show(fig, key="ocd_fig2")
    r = np.linspace(0, 1, 41)
    inner = lambda th: float(simpson(lambda s: f(s * 2 * np.cos(th)) * s * (2 * np.cos(th)) ** 2, 0.0, 1.0))             # noqa: E731
    th = np.linspace(-PI / 2, t1, 201)
    w = np.array([inner(z) for z in th])
    v = float(np.sum((w[1:] + w[:-1]) / 2 * np.diff(th)))
    st.markdown(f"ここまでの体積は約 ${v:.3f}$. 全体の体積は $V={tex}\\fallingdotseq{V:.3f}$.")
    with st.container(border=True):
        st.markdown("**例2** 曲面が $z=\\dfrac{x^2+y^2}{2}$ の場合. 立体は $zx$ 平面について対称なので, $y\\geqq 0$ の部分の2倍を考えて")
        st.latex(r"""\begin{aligned}
V&=2\int_0^{\frac{\pi}{2}}\left\{\int_0^{2\cos\theta}\frac{r^2}{2}\cdot r\,dr\right\}d\theta\\
&=2\int_0^{\frac{\pi}{2}}2\cos^4\theta\,d\theta\\
&=4\cdot\frac34\cdot\frac12\cdot\frac{\pi}{2}=\frac{3\pi}{4}
\end{aligned}""")
    with st.expander("曲面が $z=\\sqrt{4-x^2-y^2}$ の場合の注意"):
        st.markdown("$r$ で積分すると")
        st.latex(r"\left[-\frac13(4-r^2)^{\frac32}\right]_0^{2\cos\theta}=\frac83-\frac83(1-\cos^2\theta)^{\frac32}")
        st.markdown("$(1-\\cos^2\\theta)^{\\frac32}=|\\sin\\theta|^3$ であり, $\\sin^3\\theta$ ではない. $y\\geqq 0$ の部分 $\\left(0\\leqq\\theta\\leqq\\dfrac{\\pi}{2}\\right)$ の2倍とすれば $\\sin\\theta\\geqq 0$ となるので, 絶対値を気にしなくてよい.")
        st.latex(r"V=2\cdot\frac83\int_0^{\frac{\pi}{2}}(1-\sin^3\theta)\,d\theta=\frac{16}{3}\left(\frac{\pi}{2}-\frac23\right)=\frac{8\pi}{3}-\frac{32}{9}")


def _oc_practice():
    st.subheader("練習問題")
    st.markdown(
        "**問1** $D$ を( )内の不等式の表す領域とするとき, 極座標を用いて, 次の2重積分の値を求めよ.\n\n"
        "(1) $\\displaystyle\\iint_Dx\\,dxdy$ $(x^2+y^2\\leqq 2x)$　(2) $\\displaystyle\\iint_D\\sqrt{x^2+y^2}\\,dxdy$ $(x^2+y^2\\leqq 2y)$　(3) $\\displaystyle\\iint_Dy\\,dxdy$ $(x^2+y^2\\leqq 4x,\\ y\\geqq 0)$\n\n"
        "**問2** 円柱 $x^2+y^2\\leqq 2x$ のうち, 曲面 $z=4-x^2-y^2$ の下, $xy$ 平面の上にある部分の体積を求めよ.")
    if answer("pr_ocd"):
        st.markdown(
            "**答1** (1) $\\displaystyle\\int_{-\\frac{\\pi}{2}}^{\\frac{\\pi}{2}}\\cos\\theta\\cdot\\dfrac{(2\\cos\\theta)^3}{3}\\,d\\theta=\\dfrac{16}{3}\\int_0^{\\frac{\\pi}{2}}\\cos^4\\theta\\,d\\theta=\\dfrac{16}{3}\\cdot\\dfrac{3\\pi}{16}=\\pi$.\n\n"
            "(2) $0\\leqq r\\leqq 2\\sin\\theta,\\ 0\\leqq\\theta\\leqq\\pi$. $\\displaystyle\\int_0^\\pi\\dfrac{(2\\sin\\theta)^3}{3}\\,d\\theta=\\dfrac83\\cdot\\dfrac43=\\dfrac{32}{9}$.\n\n"
            "(3) $0\\leqq r\\leqq 4\\cos\\theta,\\ 0\\leqq\\theta\\leqq\\dfrac{\\pi}{2}$. $\\displaystyle\\int_0^{\\frac{\\pi}{2}}\\sin\\theta\\cdot\\dfrac{64\\cos^3\\theta}{3}\\,d\\theta=\\dfrac{64}{3}\\cdot\\dfrac14=\\dfrac{16}{3}$.\n\n"
            "**答2** $V=2\\displaystyle\\int_0^{\\frac{\\pi}{2}}\\left\\{\\int_0^{2\\cos\\theta}(4-r^2)\\,r\\,dr\\right\\}d\\theta=2\\int_0^{\\frac{\\pi}{2}}(8\\cos^2\\theta-4\\cos^4\\theta)\\,d\\theta=2\\left(2\\pi-\\dfrac{3\\pi}{4}\\right)=\\dfrac{5\\pi}{2}$.")


def tab_polar():
    _oc_idea()
    _oc_ex()
    _oc_vol()
    _oc_practice()
