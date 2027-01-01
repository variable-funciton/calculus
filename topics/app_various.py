"""数学IIA 4章 2節 1. 媒介変数表示による図形, 2. 極座標による図形, 3. 広義積分, 4. 変化率と積分, コラム ニュートンによるケプラーの3法則の証明"""
import numpy as np
import plotly.graph_objects as go
import streamlit as st

from common import C1, C3, C4, GRAY, layout, show, trapz
from topics.int_basic import _dot, _fill, _line, _signed
from topics.int_tech import _poly

PI = float(np.pi)


# ------------------------------------------------------------
# 1. 媒介変数表示による図形
# ------------------------------------------------------------
# 名前 → (x, y, dx/dt, dy/dt, α, β, 式)
PAR = {
    "サイクロイド": (lambda t: t - np.sin(t), lambda t: 1 - np.cos(t), lambda t: 1 - np.cos(t), np.sin, 0.0, 2 * PI, r"x=t-\sin t,\quad y=1-\cos t\quad(0\leqq t\leqq 2\pi)"),
    "楕円の上半分": (lambda t: 3 * np.cos(t), lambda t: 2 * np.sin(t), lambda t: -3 * np.sin(t), lambda t: 2 * np.cos(t), 0.0, PI, r"x=3\cos t,\quad y=2\sin t\quad(0\leqq t\leqq\pi)"),
    "整式の曲線": (lambda t: t * t, lambda t: 2 * t - t * t, lambda t: 2 * t, lambda t: 2 - 2 * t, 0.0, 2.0, r"x=t^2,\quad y=2t-t^2\quad(0\leqq t\leqq 2)"),
}


def _pc_formula():
    st.subheader("面積・長さ・体積の公式")
    st.markdown("曲線が $x=f(t)$, $y=g(t)$ $(\\alpha\\leqq t\\leqq\\beta)$ と表されているとする. $y=g(t)$ と $f'(t)$ は連続で, $f'(t)$ の符号は $\\alpha<t<\\beta$ で**一定**とする. このとき, $x$ についての定積分を, $dx=f'(t)\\,dt$ と置換すると, 次の公式が得られる.")
    st.markdown("**面積** 曲線と $x$ 軸, および両端を通り $x$ 軸に垂直な2直線で囲まれた図形の面積")
    st.latex(r"S=\int_\alpha^\beta\left|y\,\frac{dx}{dt}\right|dt")
    st.markdown("**回転体の体積** この図形を $x$ 軸のまわりに回転してできる立体の体積")
    st.latex(r"V=\pi\int_\alpha^\beta y^2\left|\frac{dx}{dt}\right|dt")
    st.markdown("**曲線の長さ** ($f'(t)$, $g'(t)$ が連続ならばよい. $f'(t)$ の符号が変わっても使える)")
    st.latex(r"l=\int_\alpha^\beta\sqrt{\left(\frac{dx}{dt}\right)^2+\left(\frac{dy}{dt}\right)^2}\,dt")
    st.caption("長さの公式の根号の部分は, t を時刻とみたときの点の速さである. 速さを積分すると, 動いた道のりになる.")


def _pc_figure():
    st.subheader("点を動かして面積と長さをためる")
    name = st.radio("曲線", list(PAR), horizontal=True, key="pc_f")
    X, Y, dX, dY, a, b, tex = PAR[name]
    st.latex(tex)
    t = st.slider("$t$", a, b, float(round(a + (b - a) * 0.6, 2)), 0.01, key=f"pc_t_{name}")
    u, s = np.linspace(a, b, 500), np.linspace(a, t, 1501)
    fig = go.Figure()
    fig.add_trace(_poly([float(X(a)), *X(s), float(X(t))], [0, *Y(s), 0], "面積", C3))
    fig.add_trace(_line(X(u), Y(u), "曲線", GRAY, 2))
    fig.add_trace(_line(X(s), Y(s), "通った部分", C1, 4))
    fig.add_trace(_line([float(X(t))] * 2, [0, float(Y(t))], color=C4, width=3))
    fig.add_trace(_dot(float(X(t)), float(Y(t))))
    layout(fig, height=360, xlab="x", ylab="y", equal=True)
    show(fig, key="pc_fig")
    S, L = float(trapz(np.abs(Y(s) * dX(s)), s)), float(trapz(np.hypot(dX(s), dY(s)), s))
    V = PI * float(trapz(Y(s) ** 2 * np.abs(dX(s)), s))
    st.markdown(f"ここまでの面積 $S={S:.3f}$, 長さ $l={L:.3f}$, 回転体の体積 $V={V:.3f}$.")
    st.caption("楕円では, t がふえると点は右から左へ動く. dx/dt < 0 なので, 絶対値が必要になる.")


def _pc_examples():
    st.subheader("計算のしかた")
    with st.container(border=True):
        st.markdown("**例1** 楕円 $x=3\\cos t$, $y=2\\sin t$ の上半分 $(0\\leqq t\\leqq\\pi)$ と $x$ 軸で囲まれた図形の面積. $\\dfrac{dx}{dt}=-3\\sin t\\leqq 0$ なので")
        st.latex(r"S=\int_0^\pi 2\sin t\cdot 3\sin t\,dt=6\int_0^\pi\sin^2t\,dt=6\cdot\frac{\pi}{2}=3\pi")
        st.markdown("同じように計算すると, 楕円 $\\dfrac{x^2}{a^2}+\\dfrac{y^2}{b^2}=1$ $(a>0,\\ b>0)$ 全体の面積は $\\pi ab$ である.")
    with st.container(border=True):
        st.markdown("**例2** 曲線 $x=3t^2$, $y=3t-t^3$ $(0\\leqq t\\leqq 1)$ の長さ. $\\dfrac{dx}{dt}=6t$, $\\dfrac{dy}{dt}=3-3t^2$ なので")
        st.latex(r"""\begin{aligned}
&(6t)^2+(3-3t^2)^2=9(1+t^2)^2\\
&l=\int_0^13(1+t^2)\,dt=\Bigl[3t+t^3\Bigr]_0^1=4
\end{aligned}""")
    with st.container(border=True):
        st.markdown("**例3** 曲線 $x=t^2$, $y=2t-t^2$ $(0\\leqq t\\leqq 2)$ と $x$ 軸で囲まれた図形を, $x$ 軸のまわりに回転してできる立体の体積")
        st.latex(r"""\begin{aligned}
V&=\pi\int_0^2(2t-t^2)^2\cdot 2t\,dt=2\pi\int_0^2(4t^3-4t^4+t^5)\,dt\\
&=2\pi\left[t^4-\frac45t^5+\frac16t^6\right]_0^2=\frac{32\pi}{15}
\end{aligned}""")
    st.markdown("**サイクロイド** $x=a(t-\\sin t)$, $y=a(1-\\cos t)$ $(0\\leqq t\\leqq 2\\pi,\\ a>0)$ では, $1-\\cos t=2\\sin^2\\dfrac t2$ を使うと, すべて計算できる. $x$ 軸との間の面積は $3\\pi a^2$, 長さは $8a$, 回転体の体積は $5\\pi^2a^3$ である.")


def _pc_practice():
    st.subheader("練習問題")
    st.markdown(
        "**問1** 曲線 $x=t^3$, $y=1-t^2$ $(-1\\leqq t\\leqq 1)$ と $x$ 軸で囲まれた図形の面積を求めよ.\n\n"
        "**問2** 曲線 $x=\\cos t+t\\sin t$, $y=\\sin t-t\\cos t$ $(0\\leqq t\\leqq\\pi)$ の長さを求めよ.\n\n"
        "**問3** 曲線 $x=2\\cos t$, $y=3\\sin t$ $(0\\leqq t\\leqq\\pi)$ と $x$ 軸で囲まれた図形を, $x$ 軸のまわりに回転してできる立体の体積を求めよ.")
    if st.toggle("解答・解説を表示", key="pr_pc"):
        st.markdown(
            "**答1** $\\dfrac{dx}{dt}=3t^2\\geqq 0$. $\\displaystyle\\int_{-1}^1(1-t^2)\\cdot 3t^2\\,dt=2\\left[t^3-\\dfrac35t^5\\right]_0^1=\\dfrac45$.\n\n"
            "**答2** $\\dfrac{dx}{dt}=t\\cos t$, $\\dfrac{dy}{dt}=t\\sin t$ なので, 速さは $t$. $\\displaystyle\\int_0^\\pi t\\,dt=\\dfrac{\\pi^2}{2}$.\n\n"
            "**答3** $\\displaystyle\\pi\\int_0^\\pi 9\\sin^2t\\cdot 2\\sin t\\,dt=18\\pi\\int_0^\\pi\\sin^3t\\,dt=18\\pi\\cdot 2\\cdot\\dfrac23=24\\pi$.")


def tab_param():
    _pc_formula()
    _pc_figure()
    _pc_examples()
    _pc_practice()


# ------------------------------------------------------------
# 2. 極座標による図形
# ------------------------------------------------------------
# 名前 → (r, r', α, β)
POL = {
    "$r=1+\\cos\\theta$": (lambda t: 1 + np.cos(t), lambda t: -np.sin(t), 0.0, 2 * PI),
    "$r=2+\\cos\\theta$": (lambda t: 2 + np.cos(t), lambda t: -np.sin(t), 0.0, 2 * PI),
    "$r=\\dfrac{\\theta}{\\pi}$": (lambda t: t / PI, lambda t: np.full_like(t, 1 / PI), 0.0, 4 * PI),
    "$r=|\\sin 3\\theta|$": (lambda t: np.abs(np.sin(3 * t)), lambda t: 3 * np.cos(3 * t), 0.0, 2 * PI),
}


def _rings(R):
    """同心円と, 30° ごとの半直線"""
    t = np.linspace(0, 2 * PI, 121)
    st_ = 1.0 if R > 1.5 else 0.5
    out = [_line(k * st_ * np.cos(t), k * st_ * np.sin(t), None, "#d5dae0", 1) for k in range(1, int(R / st_) + 2)]
    out += [_line([0, 1.15 * R * np.cos(k * PI / 6)], [0, 1.15 * R * np.sin(k * PI / 6)], None, "#d5dae0", 1, "dot") for k in range(12)]
    return out


def _pl_def():
    st.subheader("極座標")
    st.markdown("点 P の位置は, 原点 O からの距離 $r$ と, $x$ 軸の正の方向から半直線 OP まで測った角 $\\theta$ の組でも表せる. $(r,\\ \\theta)$ を P の**極座標**といい, $r$ を**動径**, $\\theta$ を**偏角**という. これまでの座標 $(x,\\ y)$ は**直交座標**という. $r>0$ のとき")
    st.latex(r"\begin{cases}x=r\cos\theta\\y=r\sin\theta\end{cases}\qquad\begin{cases}r=\sqrt{x^2+y^2}\\\cos\theta=\dfrac xr,\ \sin\theta=\dfrac yr\end{cases}")
    c1, c2 = st.columns(2)
    with c1:
        r = st.slider("動径 $r$", 0.5, 3.0, 2.0, 0.1, key="pl_r")
    with c2:
        d = st.slider("偏角 $\\theta$ (度)", 0, 345, 120, 15, key="pl_d")
    th = float(np.radians(d))
    x, y = r * float(np.cos(th)), r * float(np.sin(th))
    a = np.linspace(0, th, 60)
    fig = go.Figure()
    for q in _rings(3.0):
        fig.add_trace(q)
    fig.add_trace(_line(0.5 * np.cos(a), 0.5 * np.sin(a), "偏角", C4))
    fig.add_trace(_line([0, x], [0, y], "動径", C1, 4))
    fig.add_trace(_line([x, x, 0], [0, y, y], None, GRAY, 1.5, "dash"))
    fig.add_trace(_dot(x, y))
    layout(fig, height=400, xlab="x", ylab="y", xrange=(-3.5, 3.5), yrange=(-3.5, 3.5), equal=True)
    show(fig, key="pl_fig1")
    st.markdown(f"極座標 $(r,\\ \\theta)=({r:g},\\ {d}^\\circ)$, 直交座標 $(x,\\ y)=({x + 0.0:.3f},\\ {y + 0.0:.3f})$.")
    with st.container(border=True):
        st.markdown("**例1** 直交座標が $(-1,\\ \\sqrt3)$ の点では $r=\\sqrt{1+3}=2$, $\\cos\\theta=-\\dfrac12$, $\\sin\\theta=\\dfrac{\\sqrt3}{2}$ なので, 極座標は $\\left(2,\\ \\dfrac{2\\pi}{3}\\right)$.")
    st.warning("$\\tan\\theta=\\dfrac yx$ だけで $\\theta$ を決めてはいけない. $(-1,\\ \\sqrt3)$ と $(1,\\ -\\sqrt3)$ では $\\dfrac yx$ の値が同じである. $\\cos\\theta$ と $\\sin\\theta$ の**両方の符号**から, どの象限にあるかを確かめる.")


def _pl_curve():
    st.subheader("極方程式の曲線, 面積と長さ")
    st.markdown("$\\theta$ の関数 $r=f(\\theta)$ $(f(\\theta)\\geqq 0)$ に対して, 極座標が $(f(\\theta),\\ \\theta)$ の点をすべてとると, 曲線がかける. $r=a(1+\\cos\\theta)$ $(a>0)$ の曲線を**カージオイド**(心臓形)という.")
    name = st.radio("曲線", list(POL), horizontal=True, key="pl_f")
    f, d, a, b = POL[name]
    deg = st.slider("$\\theta$ (度)", 0, int(round(np.degrees(b))), int(round(np.degrees(b) * 0.3)), 1, key=f"pl_t_{name}")
    th = float(np.radians(deg))
    u, s = np.linspace(a, b, 900), np.linspace(a, th, 2001)
    R = float(np.max(f(u)))
    fig = go.Figure()
    for q in _rings(R):
        fig.add_trace(q)
    fig.add_trace(_line(f(u) * np.cos(u), f(u) * np.sin(u), "曲線", GRAY, 2))
    fig.add_trace(_poly([0, *(f(s) * np.cos(s)), 0], [0, *(f(s) * np.sin(s)), 0], "通った部分", C3))
    r = float(f(np.float64(th)))
    fig.add_trace(_line([0, r * np.cos(th)], [0, r * np.sin(th)], "動径", C1, 4))
    fig.add_trace(_dot(r * float(np.cos(th)), r * float(np.sin(th))))
    layout(fig, height=430, xlab="x", ylab="y", xrange=(-1.2 * R, 1.2 * R), yrange=(-1.2 * R, 1.2 * R), equal=True)
    show(fig, key="pl_fig2")
    st.markdown(f"$\\theta={deg}^\\circ$ のとき $r={r:.3f}$. ここまでの $\\displaystyle\\dfrac12\\int r^2\\,d\\theta={float(trapz(f(s) ** 2, s)) / 2:.3f}$, 曲線の長さ ${float(trapz(np.hypot(f(s), d(s)), s)):.3f}$.")
    st.markdown("**面積** $f(\\theta)$ が連続のとき, 曲線 $r=f(\\theta)$ $(\\alpha\\leqq\\theta\\leqq\\beta)$ と2つの半直線 $\\theta=\\alpha$, $\\theta=\\beta$ で囲まれた図形は, 中心角 $\\Delta\\theta$ の細いおうぎ形(面積 $\\dfrac12r^2\\Delta\\theta$)に分けられるので")
    st.latex(r"S=\frac12\int_\alpha^\beta\{f(\theta)\}^2\,d\theta=\frac12\int_\alpha^\beta r^2\,d\theta")
    st.caption("この公式で1つの図形の面積になるのは, 動径が同じところを2度通らないとき(たとえば β − α ≦ 2π)である. うずまきの曲線で2周すると, 内側を2回数えてしまう.")
    st.markdown("**長さ** $x=f(\\theta)\\cos\\theta$, $y=f(\\theta)\\sin\\theta$ を, $\\theta$ を媒介変数とする曲線とみると, $\\left(\\dfrac{dx}{d\\theta}\\right)^2+\\left(\\dfrac{dy}{d\\theta}\\right)^2=r^2+(r')^2$ となる. $f'(\\theta)$ が連続のとき")
    st.latex(r"l=\int_\alpha^\beta\sqrt{r^2+(r')^2}\,d\theta")


def _pl_examples():
    st.subheader("計算のしかた")
    with st.container(border=True):
        st.markdown("**例2** 曲線 $r=2+\\cos\\theta$ $(0\\leqq\\theta\\leqq 2\\pi)$ で囲まれた図形の面積")
        st.latex(r"""\begin{aligned}
S&=\frac12\int_0^{2\pi}(4+4\cos\theta+\cos^2\theta)\,d\theta\\
&=\frac12(8\pi+0+\pi)=\frac{9\pi}{2}
\end{aligned}""")
    with st.container(border=True):
        st.markdown("**例3** 曲線 $r=e^\\theta$ $(0\\leqq\\theta\\leqq\\pi)$ の長さ. $r'=e^\\theta$ なので")
        st.latex(r"l=\int_0^\pi\sqrt{e^{2\theta}+e^{2\theta}}\,d\theta=\sqrt2\int_0^\pi e^\theta\,d\theta=\sqrt2(e^\pi-1)")


def _pl_practice():
    st.subheader("練習問題")
    st.markdown(
        "**問1** (1) 極座標が $\\left(4,\\ \\dfrac{5\\pi}{6}\\right)$ の点の直交座標を求めよ.　(2) 直交座標が $(3,\\ -3)$ の点の極座標 $(0\\leqq\\theta<2\\pi)$ を求めよ.\n\n"
        "**問2** 次の図形の面積を求めよ.\n\n"
        "(1) 曲線 $r=\\sin 3\\theta$ $\\left(0\\leqq\\theta\\leqq\\dfrac{\\pi}{3}\\right)$ で囲まれた図形\n\n"
        "(2) 曲線 $r=\\dfrac1\\theta$ $(1\\leqq\\theta\\leqq 2)$ と2つの半直線 $\\theta=1$, $\\theta=2$ で囲まれた図形\n\n"
        "**問3** 曲線 $r=\\theta^2$ $(0\\leqq\\theta\\leqq\\sqrt5)$ の長さを求めよ.")
    if st.toggle("解答・解説を表示", key="pr_pl"):
        st.markdown(
            "**答1** (1) $x=4\\cos\\dfrac{5\\pi}{6}=-2\\sqrt3$, $y=4\\sin\\dfrac{5\\pi}{6}=2$. 点 $(-2\\sqrt3,\\ 2)$. (2) $r=3\\sqrt2$, $\\cos\\theta=\\dfrac{1}{\\sqrt2}$, $\\sin\\theta=-\\dfrac{1}{\\sqrt2}$ より $\\left(3\\sqrt2,\\ \\dfrac{7\\pi}{4}\\right)$.\n\n"
            "**答2** (1) $\\displaystyle\\dfrac12\\int_0^{\\frac{\\pi}{3}}\\sin^23\\theta\\,d\\theta=\\dfrac14\\left[\\theta-\\dfrac16\\sin 6\\theta\\right]_0^{\\frac{\\pi}{3}}=\\dfrac{\\pi}{12}$. (2) $\\displaystyle\\dfrac12\\int_1^2\\dfrac{d\\theta}{\\theta^2}=\\dfrac12\\left[-\\dfrac1\\theta\\right]_1^2=\\dfrac14$.\n\n"
            "**答3** $r'=2\\theta$, $\\sqrt{\\theta^4+4\\theta^2}=\\theta\\sqrt{\\theta^2+4}$. $\\displaystyle\\int_0^{\\sqrt5}\\theta\\sqrt{\\theta^2+4}\\,d\\theta=\\left[\\dfrac13\\sqrt{(\\theta^2+4)^3}\\right]_0^{\\sqrt5}=\\dfrac{27-8}{3}=\\dfrac{19}{3}$.")


def tab_polar():
    _pl_def()
    _pl_curve()
    _pl_examples()
    _pl_practice()


# ------------------------------------------------------------
# 3. 広義積分
# ------------------------------------------------------------
def _im_def():
    st.subheader("広義積分")
    st.markdown("これまでの定積分では, $f(x)$ は閉区間 $a\\leqq x\\leqq b$ で連続とした. 端で関数の値がない場合や, 区間が限りなくのびる場合にも, **ふつうの定積分の極限**として値を定める. これを**広義積分**という.")
    st.markdown("**(1) 端の点で定義されない場合** $f(x)$ が $a<x\\leqq b$ で連続のとき, また $a\\leqq x<b$ で連続のとき, 右辺の極限値があれば")
    st.latex(r"\int_a^bf(x)\,dx=\lim_{\varepsilon\to+0}\int_{a+\varepsilon}^bf(x)\,dx,\qquad\int_a^bf(x)\,dx=\lim_{\varepsilon\to+0}\int_a^{b-\varepsilon}f(x)\,dx")
    st.markdown("**(2) 無限区間の場合** 右辺の極限値があれば")
    st.latex(r"\int_a^\infty f(x)\,dx=\lim_{b\to\infty}\int_a^bf(x)\,dx,\qquad\int_{-\infty}^bf(x)\,dx=\lim_{a\to-\infty}\int_a^bf(x)\,dx")
    st.markdown("極限値がないとき, 広義積分は**存在しない**という.")


def _im_figure():
    st.subheader("$\\dfrac{1}{x^k}$ の広義積分")
    c1, c2 = st.columns(2)
    with c1:
        side = st.radio("区間", ["$1$ から $\\infty$", "$0$ から $1$"], horizontal=True, key="im_s")
    with c2:
        k = st.select_slider("$k$", [0.25, 0.5, 0.75, 1.0, 1.5, 2.0, 3.0], value=2.0, key="im_k")
    inf = side.startswith("$1$")
    if inf:
        b = st.select_slider("$b$", [2, 5, 10, 100, 1000, 10000], value=5, key="im_b")
        lo, hi, x, vx = 1.0, min(float(b), 12.0), np.linspace(0.3, 12, 600), (0, 12)
        v = float(np.log(b)) if k == 1 else (b ** (1 - k) - 1) / (1 - k)
        lim = f"\\dfrac{{1}}{{{k:g}-1}}={1 / (k - 1):.4g}" if k > 1 else None
        st_ = rf"\int_1^{{{b}}}\frac{{dx}}{{x^{{{k:g}}}}}={v:.5g}"
        vr = (0, 1.5)
    else:
        eps = st.select_slider("$\\varepsilon$", [0.5, 0.2, 0.1, 0.01, 0.001, 0.0001], value=0.2, key="im_e")
        lo, hi, x, vx = max(eps, 0.01), 1.0, np.linspace(0.01, 1.6, 1200), (0, 1.6)
        v = -float(np.log(eps)) if k == 1 else (1 - eps ** (1 - k)) / (1 - k)
        lim = f"\\dfrac{{1}}{{1-{k:g}}}={1 / (1 - k):.4g}" if k < 1 else None
        st_ = rf"\int_{{{eps:g}}}^1\frac{{dx}}{{x^{{{k:g}}}}}={v:.5g}"
        vr = (0, 8)
    s = np.linspace(lo, hi, 600)
    top = vr[1] * 1.5
    fig = go.Figure()
    fig.add_trace(_fill(s, np.minimum(s ** -k, top), "定積分", C3))
    fig.add_trace(_line(x, np.minimum(x ** -k, top), f"y = 1/x^{k:g}"))
    layout(fig, height=360, xlab="x", ylab="y", xrange=vx, yrange=vr)
    show(fig, key="im_fig")
    st.latex(st_)
    if lim:
        st.success(f"{'$b$ を大きくする' if inf else '$\\varepsilon$ を $0$ に近づける'}と, 値は ${lim}$ に近づく. 広義積分は存在する.")
    else:
        st.error(f"{'$b$ を大きくする' if inf else '$\\varepsilon$ を $0$ に近づける'}と, 値は限りなく大きくなる. 広義積分は**存在しない**.")
    st.info("$\\displaystyle\\int_1^\\infty\\dfrac{dx}{x^k}$ は $k>1$ のときだけ存在し, $\\displaystyle\\int_0^1\\dfrac{dx}{x^k}$ は $0<k<1$ のときだけ存在する(ここでは $k>0$ とする). $k=1$ のときは, どちらも存在しない.")


def _im_examples():
    st.subheader("計算のしかた")
    with st.container(border=True):
        st.markdown("**例1** $\\dfrac{1}{\\sqrt x}$ は $x=0$ で定義されない.")
        st.latex(r"\int_0^4\frac{dx}{\sqrt x}=\lim_{\varepsilon\to+0}\Bigl[2\sqrt x\Bigr]_\varepsilon^4=\lim_{\varepsilon\to+0}(4-2\sqrt\varepsilon)=4")
    with st.container(border=True):
        st.markdown("**例2**")
        st.latex(r"""\begin{aligned}
&\int_0^\infty e^{-\frac x2}\,dx=\lim_{b\to\infty}\left[-2e^{-\frac x2}\right]_0^b=\lim_{b\to\infty}\left(2-2e^{-\frac b2}\right)=2\\
&\int_0^\infty\frac{dx}{x^2+4}=\lim_{b\to\infty}\left[\frac12\tan^{-1}\frac x2\right]_0^b=\frac12\cdot\frac{\pi}{2}=\frac{\pi}{4}
\end{aligned}""")
    st.markdown("慣れてきたら, 極限を考えながら $\\displaystyle\\int_0^\\infty\\dfrac{dx}{x^2+4}=\\left[\\dfrac12\\tan^{-1}\\dfrac x2\\right]_0^\\infty=\\dfrac{\\pi}{4}$ のように略記してよい.")
    st.warning("区間の**途中**に定義されない点があるときは, そこで区間を分け, **両方とも存在するときだけ**値を定める. たとえば $\\dfrac{1}{x^2}$ は $x=0$ で定義されず, $\\displaystyle\\int_0^1\\dfrac{dx}{x^2}$ が存在しないので, $\\displaystyle\\int_{-1}^1\\dfrac{dx}{x^2}$ も存在しない. "
               "気づかずに $\\left[-\\dfrac1x\\right]_{-1}^1=-2$ とすると, 正の関数の積分が負になってしまう.")


def _im_practice():
    st.subheader("練習問題")
    st.markdown(
        "次の広義積分を求めよ. 存在しないときは, そのように答えよ.\n\n"
        "**問1** (1) $\\displaystyle\\int_0^8\\dfrac{dx}{\\sqrt[3]{x}}$　(2) $\\displaystyle\\int_0^3\\dfrac{dx}{\\sqrt{9-x^2}}$　(3) $\\displaystyle\\int_1^\\infty\\dfrac{dx}{x^4}$　(4) $\\displaystyle\\int_1^\\infty\\dfrac{dx}{\\sqrt x}$\n\n"
        "**問2** (1) $\\displaystyle\\int_0^\\infty xe^{-x}\\,dx$　(2) $\\displaystyle\\int_0^1\\log x\\,dx$")
    if st.toggle("解答・解説を表示", key="pr_im"):
        st.markdown(
            "**答1** (1) $\\displaystyle\\lim_{\\varepsilon\\to+0}\\left[\\dfrac32x^{\\frac23}\\right]_\\varepsilon^8=\\dfrac32\\cdot 4=6$. (2) $\\displaystyle\\lim_{\\varepsilon\\to+0}\\left[\\sin^{-1}\\dfrac x3\\right]_0^{3-\\varepsilon}=\\sin^{-1}1=\\dfrac{\\pi}{2}$. "
            "(3) $\\displaystyle\\lim_{b\\to\\infty}\\left[-\\dfrac{1}{3x^3}\\right]_1^b=\\dfrac13$. (4) $\\displaystyle\\Bigl[2\\sqrt x\\Bigr]_1^b=2\\sqrt b-2\\to\\infty$. 存在しない.\n\n"
            "**答2** (1) $\\displaystyle\\Bigl[-xe^{-x}-e^{-x}\\Bigr]_0^b=1-\\dfrac{b}{e^b}-\\dfrac{1}{e^b}$. ロピタルの定理から $\\displaystyle\\lim_{b\\to\\infty}\\dfrac{b}{e^b}=0$ なので, 値は $1$. "
            "(2) $\\displaystyle\\Bigl[x\\log x-x\\Bigr]_\\varepsilon^1=-1-\\varepsilon\\log\\varepsilon+\\varepsilon$. $\\displaystyle\\lim_{\\varepsilon\\to+0}\\varepsilon\\log\\varepsilon=0$ なので, 値は $-1$.")


def tab_improper():
    _im_def()
    _im_figure()
    _im_examples()
    _im_practice()


# ------------------------------------------------------------
# 4. 変化率と積分
# ------------------------------------------------------------
# 名前 → (v, x(t) − x(0), 右端)
VEL = {
    "$v=6t-3t^2$": (lambda t: 6 * t - 3 * t * t, lambda t: 3 * t * t - t ** 3, 3.5),
    "$v=2\\cos t$": (lambda t: 2 * np.cos(t), lambda t: 2 * np.sin(t), 6.28),
    "$v=4-2t$": (lambda t: 4 - 2 * t, lambda t: 4 * t - t * t, 5.0),
}


def _rt_motion():
    st.subheader("速度から位置を求める")
    st.markdown("数直線上を動く点の時刻 $t$ における座標を $x(t)$, 速度を $v(t)$, 加速度を $\\alpha(t)$ とする. $x'(t)=v(t)$, $v'(t)=\\alpha(t)$ なので, $v(t)$, $\\alpha(t)$ が連続のとき, 両辺を積分して")
    st.latex(r"x(t)=x(a)+\int_a^tv(s)\,ds,\qquad v(t)=v(a)+\int_a^t\alpha(s)\,ds")
    st.markdown("**変化率を積分すると, 変化した量が得られる**. 最初の値 $x(a)$ を加えるのを忘れないこと.")
    st.caption("積分変数は, 上端の t と区別するために s と書いた. t のまま書くこともある.")
    name = st.radio("速度 $v(t)$", list(VEL), horizontal=True, key="rt_f")
    v, X, hi = VEL[name]
    c1, c2 = st.columns(2)
    with c1:
        t = st.slider("時刻 $t$", 0.0, hi, float(round(hi * 0.7, 2)), 0.01, key=f"rt_t_{name}")
    with c2:
        x0 = st.slider("最初の座標 $x(0)$", -3.0, 3.0, 1.0, 0.5, key="rt_x0")
    u = np.linspace(0, hi, 400)
    c1, c2 = st.columns(2)
    with c1:
        fig = go.Figure()
        if t > 0:
            _signed(fig, v, 0.0, t, "正の向きに進む", "負の向きに進む")
        fig.add_trace(_line(u, v(u), "速度 v"))
        layout(fig, height=320, xlab="t", ylab="v")
        show(fig, key="rt_fig1")
    with c2:
        fig = go.Figure()
        fig.add_trace(_line(u, x0 + X(u), "座標 x", C3))
        fig.add_trace(_dot(t, x0 + float(X(t))))
        layout(fig, height=320, xlab="t", ylab="x")
        show(fig, key="rt_fig2")
    s = np.linspace(0, t, 2001)
    st.markdown(f"$t={t:.2f}$ での座標は $x(0)+\\displaystyle\\int_0^tv\\,ds={x0:g}+({float(X(t)) + 0.0:.3f})={x0 + float(X(t)) + 0.0:.3f}$, 動いた道のりは $\\displaystyle\\int_0^t|v|\\,ds={float(trapz(np.abs(v(s)), s)):.3f}$.")
    with st.container(border=True):
        st.markdown("**例1** 数直線上を動く点の加速度が $\\alpha(t)=6-6t$ で, $t=0$ のとき座標が $1$, 速度が $0$ であるとき")
        st.latex(r"""\begin{aligned}
&v(t)=0+\int_0^t(6-6s)\,ds=6t-3t^2\\
&x(t)=1+\int_0^t(6s-3s^2)\,ds=1+3t^2-t^3
\end{aligned}""")
    st.info("**位置の変化**は $v$ の定積分, **道のり**(実際に動いた距離)は $|v|$ の定積分である. 途中で向きが変わるときは, $v=0$ となる時刻で区間を分ける.")


def _rt_growth():
    st.subheader("変化率が, その量に比例するとき")
    st.markdown("時刻 $t$ における量 $N(t)$ $(>0)$ の変化率が, そのときの量に比例するとき, $\\lambda$ を定数として")
    st.latex(r"N'(t)=\lambda N(t)")
    st.markdown("両辺を $N(t)$ で割り, $t$ について積分すると")
    st.latex(r"\int\frac{N'(t)}{N(t)}\,dt=\int\lambda\,dt\quad\text{より}\quad\log N(t)=\lambda t+C")
    st.markdown("($C$ は積分定数). よって $N(t)=e^Ce^{\\lambda t}$. $t=0$ とすると $e^C=N(0)$ なので, $N(0)=N_0$ とおくと")
    st.latex(r"N(t)=N_0e^{\lambda t}")
    la = st.slider("$\\lambda$", -1.0, 1.0, -0.5, 0.1, key="rt_l")
    t = np.linspace(0, 6, 400)
    fig = go.Figure()
    fig.add_trace(_line(t, np.exp(la * t), "N(t)/N₀"))
    tx = ""
    if abs(la) > 1e-9:
        T = float(np.log(2)) / abs(la)
        k = 2.0 if la > 0 else 0.5
        for j in (1, 2, 3):
            if j * T <= 6:
                fig.add_trace(_line([j * T, j * T, 0], [0, k ** j, k ** j], f"{'2倍' if la > 0 else '半分'}になるごと" if j == 1 else None, C4, 1.5, "dash"))
                fig.add_trace(_dot(j * T, k ** j))
        tx = f"{'2倍' if la > 0 else '半分'}になるまでの時間は, つねに $\\dfrac{{\\log 2}}{{|\\lambda|}}={T:.3f}$."
    layout(fig, height=340, xlab="t", ylab="N(t) / N₀", yrange=(0, 9 if la > 0 else 1.15))
    show(fig, key="rt_fig3")
    st.markdown(f"$\\lambda={la + 0.0:.1f}$. " + (tx or "量は変化しない."))
    st.markdown("細菌の増殖のように $\\lambda>0$ の場合と, 放射性物質の原子の個数のように $\\lambda<0$ の場合がある. 量が半分になるまでの時間を**半減期**という.")
    with st.container(border=True):
        st.markdown("**例2** 量に比例する割合で減っていく物質があり, 半減期は $6$ 時間である. $N(t)=N_0e^{\\lambda t}$ で $e^{6\\lambda}=\\dfrac12$ なので, $\\lambda=-\\dfrac{\\log 2}{6}$. $24$ 時間後には")
        st.latex(r"N(24)=N_0e^{24\lambda}=N_0(e^{6\lambda})^4=N_0\left(\frac12\right)^4=\frac{1}{16}N_0")


def _rt_practice():
    st.subheader("練習問題")
    st.markdown(
        "**問1** 数直線上を動く点の時刻 $t$ における速度が $v(t)=3t^2-12t+9$ で, $t=0$ のとき座標が $2$ である.\n\n"
        "(1) 時刻 $t$ における座標 $x(t)$ を求めよ.　(2) $t=0$ から $t=3$ までに動いた道のりを求めよ.\n\n"
        "**問2** 加速度が $\\alpha(t)=-10$ で, $t=0$ のとき速度が $20$, 座標が $0$ の点が, もとの位置にもどる時刻を求めよ.\n\n"
        "**問3** ある細菌の個数は, そのときの個数に比例する割合で増え, $3$ 時間で $2$ 倍になる. 最初の個数を $N_0$ とするとき, $t$ 時間後の個数 $N(t)$ を求めよ. また, $10$ 倍になるのは何時間後か.")
    if st.toggle("解答・解説を表示", key="pr_rt"):
        st.markdown(
            "**答1** (1) $x(t)=2+t^3-6t^2+9t$. (2) $v=3(t-1)(t-3)$ なので, $0<t<1$ で $v>0$, $1<t<3$ で $v<0$. $x(0)=2$, $x(1)=6$, $x(3)=2$ より, 道のりは $4+4=8$.\n\n"
            "**答2** $v(t)=20-10t$, $x(t)=20t-5t^2=5t(4-t)$. $x(t)=0$, $t>0$ より $t=4$.\n\n"
            "**答3** $e^{3\\lambda}=2$ より $\\lambda=\\dfrac{\\log 2}{3}$, $N(t)=N_0e^{\\frac{\\log 2}{3}t}=N_0\\cdot 2^{\\frac t3}$. $e^{\\lambda t}=10$ より $t=\\dfrac{3\\log 10}{\\log 2}$ (およそ $10.0$ 時間後).")


def tab_rate():
    _rt_motion()
    _rt_growth()
    _rt_practice()


# ------------------------------------------------------------
# コラム ニュートンによるケプラーの3法則の証明
# ------------------------------------------------------------
def anomaly(M, e):
    """ケプラー方程式 E − e sin E = M をニュートン法で解く"""
    E = np.where(np.asarray(M) % (2 * PI) < PI, M + e / 2, M - e / 2).astype(float)
    for _ in range(60):
        E = E - (E - e * np.sin(E) - M) / (1 - e * np.cos(E))
    return E


def tab_column():
    st.subheader("ケプラーの法則")
    st.markdown("ケプラーは, ティコ・ブラーエの残した観測記録を長い年月をかけて分析し, 惑星の運動について3つの法則を見いだした. 第1, 第2法則は1609年の著書『新天文学』, 第3法則は1619年の著書『世界の調和』で発表された.")
    st.markdown("- **第1法則**: 惑星は, 太陽を1つの焦点とする楕円の上を動く.\n- **第2法則**: 太陽と惑星を結ぶ線分が, 一定の時間にえがく面積は一定である.\n- **第3法則**: 公転周期の2乗は, 楕円の長いほうの半径の3乗に比例する.")
    st.markdown("ケプラーは観測からこれらの法則を見つけたが, なぜ成り立つのかは説明できなかった. ニュートンは1687年の著書『プリンキピア(自然哲学の数学的諸原理)』で, これらを**万有引力の法則**から導いた.")
    st.subheader("図で見る第1法則と第2法則")
    e = st.slider("離心率 $e$ (0 に近いほど円に近い)", 0.0, 0.8, 0.5, 0.05, key="kp_e")
    k = st.slider("時刻(1周を12等分した番号)", 1, 12, 3, key="kp_k")
    b = float(np.sqrt(1 - e * e))
    u = np.linspace(0, 2 * PI, 400)
    pos = lambda E: (np.cos(E) - e, b * np.sin(E))           # noqa: E731
    fig = go.Figure()
    fig.add_trace(_line(*pos(u), "軌道", GRAY, 2))
    ends = anomaly(np.arange(13) * PI / 6, e)
    for j in range(k):
        x, y = pos(np.linspace(ends[j], ends[j + 1], 60))
        fig.add_trace(_poly([0, *x, 0], [0, *y, 0], {0: "奇数番目の区間", 1: "偶数番目の区間"}.get(j), C3 if j % 2 == 0 else C4))
    x, y = pos(ends[k])
    fig.add_trace(go.Scatter(x=[0], y=[0], mode="markers", marker=dict(color="#e0a800", size=18), name="太陽", showlegend=True))
    fig.add_trace(_dot(float(x), float(y), "惑星", C1))
    layout(fig, height=420, xlab="x", ylab="y", xrange=(-2, 1.2), yrange=(-1.15, 1.15), equal=True)
    show(fig, key="kp_fig")
    st.markdown(f"ぬられた {k} 個の部分は形が違うが, 面積はすべて $\\dfrac{{\\pi ab}}{{12}}={PI * b / 12:.4f}$ で等しい(長いほうの半径 $a=1$, 短いほうの半径 $b={b:.3f}$).")
    st.caption("太陽に近いところでは速く, 遠いところではゆっくり動く. 実際の惑星の離心率は小さく, 軌道は円に近い.")
    st.subheader("第2法則の証明")
    st.markdown("太陽を原点 O とし, 時刻 $t$ における惑星の位置を, 直交座標で $(x,\\ y)$, 極座標で $(r,\\ \\theta)$ とする. $r$, $\\theta$ は $t$ の関数である. 時刻 $t_0$ から $t$ までに, 太陽と惑星を結ぶ線分がえがく面積 $A(t)$ は, 極座標の面積の公式を置換して")
    st.latex(r"A(t)=\frac12\int_{\theta(t_0)}^{\theta(t)}r^2\,d\theta=\frac12\int_{t_0}^tr^2\frac{d\theta}{dt}\,dt\quad\text{よって}\quad A'(t)=\frac12r^2\frac{d\theta}{dt}")
    st.markdown("一方, $x=r\\cos\\theta$, $y=r\\sin\\theta$ を $t$ で微分して計算すると")
    st.latex(r"x\frac{dy}{dt}-y\frac{dx}{dt}=r^2\frac{d\theta}{dt}=2A'(t)")
    st.markdown("この左辺を, もう一度 $t$ で微分する. 積の微分法から, $\\dfrac{dx}{dt}\\cdot\\dfrac{dy}{dt}$ の項は打ち消し合って")
    st.latex(r"2A''(t)=x\frac{d^2y}{dt^2}-y\frac{d^2x}{dt^2}")
    st.markdown("万有引力は, つねに太陽(原点)の向きにはたらく. 加速度も同じ向きなので, ある関数 $c(t)$ を使って $\\dfrac{d^2x}{dt^2}=-c(t)\\,x$, $\\dfrac{d^2y}{dt^2}=-c(t)\\,y$ と書ける. 代入すると $2A''(t)=-c(t)(xy-yx)=0$.")
    st.success("$A''(t)=0$ なので $A'(t)$ は定数である. つまり, 一定の時間にえがく面積は一定である.")
    st.caption("この証明では, 力が太陽に向かうことだけを使い, 力の大きさは使っていない.")
    with st.expander("発展: 第1法則の証明"):
        st.markdown("万有引力の大きさは, 距離の2乗に反比例する. $k$ を正の定数として, 加速度は")
        st.latex(r"\frac{d^2x}{dt^2}=-\frac{k}{r^2}\cos\theta,\qquad\frac{d^2y}{dt^2}=-\frac{k}{r^2}\sin\theta")
        st.markdown("第2法則から $r^2\\dfrac{d\\theta}{dt}=h$ (定数, $h>0$ とする)とおけて, $\\dfrac{1}{r^2}=\\dfrac1h\\dfrac{d\\theta}{dt}$. これを代入すると, 右辺は $t$ の関数の導関数の形になる.")
        st.latex(r"\frac{d^2x}{dt^2}=-\frac kh\cos\theta\frac{d\theta}{dt}=\left(-\frac kh\sin\theta\right)',\qquad\frac{d^2y}{dt^2}=-\frac kh\sin\theta\frac{d\theta}{dt}=\left(\frac kh\cos\theta\right)'")
        st.markdown("両辺を積分する. 座標軸の向きをうまくとると, 積分定数を1つにまとめられて($B\\geqq 0$)")
        st.latex(r"\frac{dx}{dt}=-\frac kh\sin\theta,\qquad\frac{dy}{dt}=\frac kh\cos\theta+B")
        st.markdown("これを $x\\dfrac{dy}{dt}-y\\dfrac{dx}{dt}=h$ に代入すると, $x=r\\cos\\theta$, $y=r\\sin\\theta$ から")
        st.latex(r"r\left(\frac kh+B\cos\theta\right)=h\quad\text{すなわち}\quad r=\frac{l}{1+e\cos\theta}\qquad\left(l=\frac{h^2}{k},\ e=\frac{Bh}{k}\right)")
        st.markdown("$r=l-er\\cos\\theta=l-ex$ の両辺を2乗して $x^2+y^2=(l-ex)^2$. $0\\leqq e<1$ のとき, これを整理すると楕円の方程式になり, 原点はその焦点の1つである($e\\geqq 1$ のときは放物線や双曲線になり, 天体はもどってこない).")
    with st.expander("発展: 第3法則の証明"):
        st.markdown("$r=\\dfrac{l}{1+e\\cos\\theta}$ の最小値は $\\dfrac{l}{1+e}$, 最大値は $\\dfrac{l}{1-e}$ なので, 長いほうの半径 $a$ と短いほうの半径 $b$ は")
        st.latex(r"a=\frac12\left(\frac{l}{1+e}+\frac{l}{1-e}\right)=\frac{l}{1-e^2},\qquad b=a\sqrt{1-e^2}\quad\text{よって}\quad b^2=al=\frac{ah^2}{k}")
        st.markdown("$1$ 周する間にえがく面積は, 楕円の面積 $\\pi ab$ である. 面積の増える速さは $\\dfrac h2$ なので, 周期 $T$ は $T=\\pi ab\\div\\dfrac h2=\\dfrac{2\\pi ab}{h}$. したがって")
        st.latex(r"T^2=\frac{4\pi^2a^2b^2}{h^2}=\frac{4\pi^2a^2}{h^2}\cdot\frac{ah^2}{k}=\frac{4\pi^2}{k}a^3")
        st.markdown("$k$ は太陽の質量で決まり, どの惑星でも(惑星の質量を無視すれば)同じ値なので, $T^2$ は $a^3$ に比例する.")
    st.subheader("考えてみよう")
    st.markdown(
        "**問1** $x=r\\cos\\theta$, $y=r\\sin\\theta$ ($r$, $\\theta$ は $t$ の関数)から, $x\\dfrac{dy}{dt}-y\\dfrac{dx}{dt}=r^2\\dfrac{d\\theta}{dt}$ を導け.\n\n"
        "**問2** 長いほうの半径が, 地球の $4$ 倍の惑星があるとすると, その公転周期は何年か.")
    if st.toggle("解答・解説を表示", key="pr_kp"):
        st.markdown(
            "**答1** $\\dfrac{dx}{dt}=\\dfrac{dr}{dt}\\cos\\theta-r\\sin\\theta\\dfrac{d\\theta}{dt}$, $\\dfrac{dy}{dt}=\\dfrac{dr}{dt}\\sin\\theta+r\\cos\\theta\\dfrac{d\\theta}{dt}$. これを代入すると $\\dfrac{dr}{dt}$ の項は打ち消し合い, $r^2(\\cos^2\\theta+\\sin^2\\theta)\\dfrac{d\\theta}{dt}=r^2\\dfrac{d\\theta}{dt}$.\n\n"
            "**答2** 地球の周期は $1$ 年なので $T^2=4^3=64$. よって $T=8$ 年.")
