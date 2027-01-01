"""数学IIA 2章 2節 4. 媒介変数表示と微分法, 5. 速度と加速度, コラム リサジュー曲線"""
from math import gcd

import numpy as np
import plotly.graph_objects as go
import streamlit as st

from common import C1, C2, C3, C4, GRAY, layout, show

PI = float(np.pi)


def _line(x, y, name=None, color=C1, width=3, dash="solid"):
    return go.Scatter(x=x, y=y, mode="lines", line=dict(color=color, width=width, dash=dash), name=name, showlegend=name is not None)


def _dot(x, y, name=None, color=C2):
    return go.Scatter(x=[x], y=[y], mode="markers", marker=dict(color=color, size=12), name=name, showlegend=name is not None)


def _arrow(x, y, u, v, name, color):
    """点 (x, y) から (u, v) だけのびる矢印(縦と横の目盛りの幅をそろえた図で使う)"""
    L = float(np.hypot(u, v))
    if L < 1e-9:
        return _line([x, x], [y, y], name, color)
    h = min(0.3 * L, 0.35)
    e, n = np.array([u, v]) / L * h, np.array([-v, u]) / L * h * 0.5
    p = np.array([x + u, y + v])
    pts = [np.array([x, y]), p, p - e + n, p, p - e - n]
    return _line([float(q[0]) for q in pts], [float(q[1]) for q in pts], name, color, 3)


# ------------------------------------------------------------
# 4. 媒介変数表示と微分法
# ------------------------------------------------------------
# 名前 → (x, y, dx/dt, dy/dt, t の左端, 右端, 最初の t, x の式, y の式, dy/dx の式)
CURVES = {
    "楕円": (lambda t: 3 * np.cos(t), lambda t: 2 * np.sin(t), lambda t: -3 * np.sin(t), lambda t: 2 * np.cos(t), 0.0, 2 * PI, 0.8,
           r"3\cos t", r"2\sin t", r"-\dfrac{2\cos t}{3\sin t}"),
    "サイクロイド": (lambda t: t - np.sin(t), lambda t: 1 - np.cos(t), lambda t: 1 - np.cos(t), lambda t: np.sin(t), 0.0, 4 * PI, 2.0,
               r"t-\sin t", r"1-\cos t", r"\dfrac{\sin t}{1-\cos t}"),
    "アステロイド": (lambda t: np.cos(t) ** 3, lambda t: np.sin(t) ** 3, lambda t: -3 * np.cos(t) ** 2 * np.sin(t), lambda t: 3 * np.sin(t) ** 2 * np.cos(t), 0.0, 2 * PI, 0.8,
               r"\cos^3t", r"\sin^3t", r"-\tan t"),
    "自分と交わる曲線": (lambda t: t ** 2 - 1, lambda t: t ** 3 - 3 * t, lambda t: 2 * t, lambda t: 3 * t ** 2 - 3, -2.2, 2.2, -1.6,
                 "t^2-1", "t^3-3t", r"\dfrac{3t^2-3}{2t}"),
}


def _par_def():
    st.subheader("媒介変数表示")
    st.markdown("曲線上の点 $(x,\\ y)$ の座標が, 1つの変数 $t$ の関数として")
    st.latex(r"x=f(t),\qquad y=g(t)")
    st.markdown("と表されるとき, これをその曲線の**媒介変数表示**といい, $t$ を**媒介変数**(パラメータ)という. $t$ を時刻と考えると, 動く点の位置を表していると思ってよい.")
    st.markdown("- 円 $x^2+y^2=r^2$ は $x=r\\cos t$, $y=r\\sin t$\n"
                "- 楕円 $\\dfrac{x^2}{a^2}+\\dfrac{y^2}{b^2}=1$ は $x=a\\cos t$, $y=b\\sin t$")
    st.caption("円や楕円の全体は, 1つの関数 y = f(x) では表せないが, 媒介変数を使うと1組の式で表せる.")


def _par_rule():
    st.subheader("媒介変数で表された関数の導関数")
    st.markdown("$x=f(t)$, $y=g(t)$ が微分可能で, $x=f(t)$ が逆関数をもち, $\\dfrac{dx}{dt}\\neq 0$ であるとき")
    st.latex(r"\frac{dy}{dx}=\frac{\dfrac{dy}{dt}}{\dfrac{dx}{dt}}=\frac{g'(t)}{f'(t)}")
    with st.container(border=True):
        st.markdown("**理由** $t$ を $x$ の関数とみて, 合成関数の微分法と逆関数の微分法を使う.")
        st.latex(r"\frac{dy}{dx}=\frac{dy}{dt}\cdot\frac{dt}{dx}=\frac{dy}{dt}\cdot\frac{1}{\dfrac{dx}{dt}}")
    st.markdown("結果は $x$ の式ではなく, **$t$ の式**で表される. また")
    st.markdown("- $\\dfrac{dy}{dt}=0$, $\\dfrac{dx}{dt}\\neq 0$ の点では, 接線は $x$ 軸に平行\n"
                "- $\\dfrac{dx}{dt}=0$, $\\dfrac{dy}{dt}\\neq 0$ の点では, 接線は $y$ 軸に平行\n"
                "- どちらも $0$ の点では, この公式からは何もいえない")


def _par_figure():
    st.subheader("点を動かして接線を見る")
    name = st.radio("曲線", list(CURVES), horizontal=True, key="pm_c")
    f, g, df, dg, lo, hi, t0, fx, gx, slope = CURVES[name]
    t = st.slider("$t$", lo, hi, t0, 0.05, key=f"pm_t_{name}")
    s, u = np.linspace(lo, hi, 800), np.linspace(lo, t, 400)
    x, y, a, b = (float(h(t)) for h in (f, g, df, dg))
    fig = go.Figure()
    fig.add_trace(_line(f(s), g(s), "曲線", GRAY, 1.5, "dot"))
    fig.add_trace(_line(f(u), g(u), "ここまでの動き", C1, 4))
    L = float(np.hypot(a, b))
    w = 0.35 * float(max(np.ptp(f(s)), np.ptp(g(s))))
    if L > 1e-9:
        fig.add_trace(_line([x - a / L * w, x + a / L * w], [y - b / L * w, y + b / L * w], "接線", C4))
    fig.add_trace(_dot(x, y))
    layout(fig, height=400, xlab="x", ylab="y", equal=True)
    show(fig, key="pm_fig")
    st.latex(rf"x={fx},\quad y={gx},\qquad \frac{{dy}}{{dx}}={slope}")
    if L < 1e-9:
        msg = "どちらも $0$ なので, 公式は使えない."
    elif abs(a) < 1e-9:
        msg = "接線は $y$ 軸に平行."
    else:
        msg = f"$\\dfrac{{dy}}{{dx}}={b / a + 0.0:.3f}$."
    st.markdown(f"$t={t:.2f}$ のとき $\\dfrac{{dx}}{{dt}}={a + 0.0:.3f}$, $\\dfrac{{dy}}{{dt}}={b + 0.0:.3f}$. {msg}")
    st.caption({"楕円": "t は, 原点と点を結ぶ線分の角とは一致しない(円のときは一致する).",
                "サイクロイド": "半径 1 の円が x 軸の上をすべらずに転がるとき, 円周上の1点がえがく曲線. t は円が回転した角.",
                "アステロイド": "とがった4つの点では, dx/dt と dy/dt がどちらも 0 になる.",
                "自分と交わる曲線": "原点ではなく点 (2, 0) を, t = −√3 と t = √3 の2回通る. 同じ点でも, t によって接線がちがう."}[name])


def _par_examples():
    st.subheader("計算のしかた")
    with st.container(border=True):
        st.markdown("**例1** サイクロイド $x=t-\\sin t$, $y=1-\\cos t$ の, $t=\\dfrac{\\pi}{3}$ の点における接線")
        st.latex(r"\frac{dx}{dt}=1-\cos t,\qquad \frac{dy}{dt}=\sin t,\qquad \frac{dy}{dx}=\frac{\sin t}{1-\cos t}")
        st.markdown("$t=\\dfrac{\\pi}{3}$ のとき, 点は $\\left(\\dfrac{\\pi}{3}-\\dfrac{\\sqrt3}{2},\\ \\dfrac12\\right)$, 傾きは $\\dfrac{\\sqrt3}{2}\\div\\dfrac12=\\sqrt3$ なので, 接線は")
        st.latex(r"y-\frac12=\sqrt3\left(x-\frac{\pi}{3}+\frac{\sqrt3}{2}\right)\quad\text{すなわち}\quad y=\sqrt3x+2-\frac{\sqrt3\,\pi}{3}")
    with st.container(border=True):
        st.markdown("**例2** (媒介変数の消去) $x=t+1$, $y=t^2-2$ では, $t=x-1$ を代入して $y=(x-1)^2-2=x^2-2x-1$.\n\n"
                    "$x=3\\cos t$, $y=2\\sin t$ では, $\\cos^2t+\\sin^2t=1$ を使って $\\dfrac{x^2}{9}+\\dfrac{y^2}{4}=1$.")
    st.warning("媒介変数を消去するときは, $x$ や $y$ の**とりうる値の範囲**にも注意する. $x=e^t$, $y=e^{2t}$ は $y=x^2$ の全体ではなく, $x>0$ の部分だけを表す.")


def _par_practice():
    st.subheader("練習問題")
    st.markdown(
        "**問1** $\\dfrac{dy}{dx}$ を $t$ の式で表せ. (1) $x=t^2+1$, $y=t^3-t$　(2) $x=e^t$, $y=e^{-2t}$　(3) $x=\\cos^3t$, $y=\\sin^3t$\n\n"
        "**問2** 楕円 $x=4\\cos t$, $y=3\\sin t$ の, $t=\\dfrac{\\pi}{4}$ の点における接線の方程式を求めよ.\n\n"
        "**問3** 曲線 $x=t^2-1$, $y=t^3-3t$ で, 接線が $x$ 軸に平行になる点と, $y$ 軸に平行になる点を求めよ.")
    if st.toggle("解答・解説を表示", key="pr_pm"):
        st.markdown(
            "**答1** (1) $\\dfrac{3t^2-1}{2t}$. (2) $\\dfrac{-2e^{-2t}}{e^t}=-2e^{-3t}$. (3) $\\dfrac{3\\sin^2t\\cos t}{-3\\cos^2t\\sin t}=-\\dfrac{\\sin t}{\\cos t}=-\\tan t$.\n\n"
            "**答2** $\\dfrac{dy}{dx}=-\\dfrac{3\\cos t}{4\\sin t}$ より傾きは $-\\dfrac34$. 点 $\\left(2\\sqrt2,\\ \\dfrac{3\\sqrt2}{2}\\right)$ を通るので $y=-\\dfrac34x+3\\sqrt2$.\n\n"
            "**答3** $\\dfrac{dx}{dt}=2t$, $\\dfrac{dy}{dt}=3t^2-3$. $x$ 軸に平行になるのは $\\dfrac{dy}{dt}=0$ の $t=\\pm 1$ で, 点 $(0,\\ -2)$, $(0,\\ 2)$. "
            "$y$ 軸に平行になるのは $\\dfrac{dx}{dt}=0$ の $t=0$ で, 点 $(-1,\\ 0)$.")


def tab_param():
    _par_def()
    _par_rule()
    _par_figure()
    _par_examples()
    _par_practice()


# ------------------------------------------------------------
# 5. 速度と加速度
# ------------------------------------------------------------
def _vel_line():
    st.subheader("直線上を動く点")
    st.markdown("数直線上を動く点 P の, 時刻 $t$ における座標が $x=f(t)$ であるとき")
    st.latex(r"v=\frac{dx}{dt}=f'(t),\qquad \alpha=\frac{dv}{dt}=\frac{d^2x}{dt^2}=f''(t)")
    st.markdown("を, それぞれ時刻 $t$ における P の**速度**, **加速度**という. 速度の絶対値 $|v|$ を**速さ**という. "
                "$v>0$ のとき正の向きに, $v<0$ のとき負の向きに動く.")
    st.markdown("**真上に投げ上げたボール** 地面から初速度 $v_0$ (m/s)で真上に投げ上げると, $t$ 秒後の高さは $x=v_0t-4.9t^2$ (m)である. (空気の抵抗は考えない.)")
    c1, c2 = st.columns([1, 2])
    with c1:
        v0 = st.slider("初速度 $v_0$ (m/s)", 9.8, 29.4, 19.6, 4.9, key="ve_v0")
        T = v0 / 4.9
        t = st.slider("時刻 $t$ (秒)", 0.0, float(round(T, 2)), 1.0, 0.1, key=f"ve_t_{v0}")
        x, v = v0 * t - 4.9 * t * t, v0 - 9.8 * t
        st.markdown(f"高さ $x={x + 0.0:.2f}$ m\n\n速度 $v=v_0-9.8t={v + 0.0:.2f}$ m/s\n\n加速度 $\\alpha=-9.8$ m/s²")
        st.markdown("**上昇中**" if v > 1e-9 else "**下降中**" if v < -1e-9 else "**最高点** (速度が $0$)")
    with c2:
        s = np.linspace(0, T, 200)
        fig = go.Figure()
        fig.add_trace(_line(s, v0 * s - 4.9 * s * s, "高さ x"))
        fig.add_trace(_line(s, v0 - 9.8 * s, "速度 v", C3, 2, "dash"))
        fig.add_trace(_line([t - T * 0.12, t + T * 0.12], [x - v * T * 0.12, x + v * T * 0.12], "接線(傾きが速度)", C4))
        fig.add_trace(_dot(t, x))
        fig.add_trace(_dot(t, v, color=C3))
        layout(fig, height=380, xlab="t (秒)")
        show(fig, key="ve_fig1")
    st.caption("最高点でも加速度は 0 ではない. 速度が 0 になるのは一瞬だけで, つねに下向きに 9.8 m/s² の割合で変化している.")


def _vel_plane():
    st.subheader("平面上を動く点")
    st.markdown("座標平面上を動く点 P の, 時刻 $t$ における座標が $x=f(t)$, $y=g(t)$ であるとき, 速度と加速度は, 向きと大きさをもつベクトルになる.")
    st.latex(r"\vec v=\left(\frac{dx}{dt},\ \frac{dy}{dt}\right),\qquad \vec\alpha=\left(\frac{d^2x}{dt^2},\ \frac{d^2y}{dt^2}\right)")
    st.latex(r"|\vec v|=\sqrt{\left(\frac{dx}{dt}\right)^2+\left(\frac{dy}{dt}\right)^2},\qquad |\vec\alpha|=\sqrt{\left(\frac{d^2x}{dt^2}\right)^2+\left(\frac{d^2y}{dt^2}\right)^2}")
    st.markdown("速度ベクトルの向きは, 曲線の**接線の方向**と一致する.")
    kind = st.radio("動き", ["等速円運動", "斜めに投げたボール"], horizontal=True, key="ve_k")
    fig = go.Figure()
    if kind == "等速円運動":
        w = st.slider("角速度 $\\omega$", 0.5, 2.0, 1.0, 0.25, key="ve_w")
        t = st.slider("時刻 $t$", 0.0, 6.0, 0.8, 0.1, key="ve_t1")
        r = 2.0
        x, y = r * np.cos(w * t), r * np.sin(w * t)
        u, v, a, b = -r * w * np.sin(w * t), r * w * np.cos(w * t), -w * w * x, -w * w * y
        s = np.linspace(0, 2 * PI, 300)
        fig.add_trace(_line(r * np.cos(s), r * np.sin(s), "円", GRAY, 2, "dot"))
    else:
        t = st.slider("時刻 $t$", 0.0, 3.0, 0.5, 0.1, key="ve_t2")
        x, y, u, v, a, b = 2 * t, 3 * t - t * t, 2.0, 3 - 2 * t, 0.0, -2.0
        s = np.linspace(0, 3, 200)
        fig.add_trace(_line(2 * s, 3 * s - s * s, "えがく曲線", GRAY, 2, "dot"))
    x, y, u, v, a, b = (float(z) for z in (x, y, u, v, a, b))
    fig.add_trace(_arrow(x, y, u, v, "速度", C4))
    fig.add_trace(_arrow(x, y, a, b, "加速度", C3))
    fig.add_trace(_dot(x, y))
    layout(fig, height=420, xlab="x", ylab="y", equal=True)
    show(fig, key="ve_fig2")
    st.markdown(f"速さ $|\\vec v|={np.hypot(u, v):.3f}$, 加速度の大きさ $|\\vec\\alpha|={np.hypot(a, b):.3f}$")
    if kind == "等速円運動":
        st.markdown("$x=r\\cos\\omega t$, $y=r\\sin\\omega t$ のとき $\\vec v=(-r\\omega\\sin\\omega t,\\ r\\omega\\cos\\omega t)$, $\\vec\\alpha=(-r\\omega^2\\cos\\omega t,\\ -r\\omega^2\\sin\\omega t)$. "
                    "よって速さは $r\\omega$ で一定, 加速度の大きさは $r\\omega^2$ で, 向きはつねに**円の中心に向かう**.")
    else:
        st.markdown("$x=2t$, $y=3t-t^2$ のとき $\\vec v=(2,\\ 3-2t)$, $\\vec\\alpha=(0,\\ -2)$. 横向きの速度は一定で, 加速度はつねに下向きで一定である. (数値は図を見やすくするためのもの.)")


def _vel_shadow():
    st.subheader("円運動と単振動")
    st.markdown("原点を中心とする半径 $r$ の円周上を, 点 P が毎秒 $\\omega$ ラジアンで回転するとき, P の $x$ 座標は $x=r\\cos\\omega t$ である. この $x$ 座標だけに注目した往復運動を**単振動**という.")
    st.latex(r"v=-r\omega\sin\omega t,\qquad \alpha=-r\omega^2\cos\omega t=-\omega^2x")
    t = st.slider("時刻 $t$ ($r=2$, $\\omega=1$)", 0.0, 12.5, 1.0, 0.1, key="ve_sh")
    s = np.linspace(0, 12.5, 400)
    fig = go.Figure()
    for f, nm, col, d in ((lambda u: 2 * np.cos(u), "座標 x", C1, "solid"), (lambda u: -2 * np.sin(u), "速度 v", C3, "dash"), (lambda u: -2 * np.cos(u), "加速度 α", C4, "dot")):
        fig.add_trace(_line(s, f(s), nm, col, 3, d))
        fig.add_trace(_dot(t, float(f(t)), color=col))
    layout(fig, height=340, xlab="t")
    show(fig, key="ve_fig3")
    st.caption("両端では速度が 0 で, 加速度の大きさが最大になる. 中央では速さが最大で, 加速度は 0 になる. 加速度はつねに x と逆の符号をもつ.")


def _vel_rate():
    st.subheader("いろいろな量の変化率")
    st.markdown("時刻 $t$ とともに変化する量 $y$ について, $\\dfrac{dy}{dt}$ を $y$ の**変化率**(変化する速さ)という. 2つの量の関係式を $t$ で微分すると, 変化率の関係がわかる.")
    with st.container(border=True):
        st.markdown("**例** 球の半径 $r$ が毎秒 $2\\ \\mathrm{cm}$ の割合で大きくなる. $r=5$ になったときの, 体積 $V$ の変化率は, $V=\\dfrac43\\pi r^3$ を $t$ で微分して")
        st.latex(r"\frac{dV}{dt}=\frac{dV}{dr}\cdot\frac{dr}{dt}=4\pi r^2\cdot\frac{dr}{dt}=4\pi\cdot 25\cdot 2=200\pi\ (\mathrm{cm^3/s})")
    st.warning("$r=5$ を代入するのは, **微分した後**である. 先に代入すると定数になり, 変化のようすがわからなくなる.")


def _vel_practice():
    st.subheader("練習問題")
    st.markdown(
        "**問1** 数直線上を動く点 P の座標が $x=t^3-6t^2+9t$ $(t\\geqq 0)$ であるとき, (1) $t=2$ での速度と加速度を求めよ. (2) P が運動の向きを変える時刻を求めよ.\n\n"
        "**問2** 数直線上を動く点 P の座標が $x=e^{-t}\\sin t$ であるとき, P の速度と加速度を求めよ.\n\n"
        "**問3** 長さ $5\\ \\mathrm{m}$ のはしごが壁に立てかけてある. 下の端を毎秒 $0.6\\ \\mathrm{m}$ の速さで壁から離すとき, 下の端が壁から $3\\ \\mathrm{m}$ のところにある瞬間の, 上の端が下がる速さを求めよ.")
    if st.toggle("解答・解説を表示", key="pr_ve"):
        st.markdown(
            "**答1** (1) $v=3t^2-12t+9$, $\\alpha=6t-12$ より, $t=2$ で $v=-3$, $\\alpha=0$. "
            "(2) $v=3(t-1)(t-3)$ の符号は $t=1$ で正から負に, $t=3$ で負から正に変わる. 向きを変えるのは $t=1,\\ 3$.\n\n"
            "**答2** $v=-e^{-t}\\sin t+e^{-t}\\cos t=e^{-t}(\\cos t-\\sin t)$, $\\alpha=-e^{-t}(\\cos t-\\sin t)+e^{-t}(-\\sin t-\\cos t)=-2e^{-t}\\cos t$.\n\n"
            "**答3** 下の端と壁の距離を $x$, 上の端の高さを $y$ とすると $x^2+y^2=25$. $t$ で微分して $2x\\dfrac{dx}{dt}+2y\\dfrac{dy}{dt}=0$. "
            "$x=3$ のとき $y=4$ なので $\\dfrac{dy}{dt}=-\\dfrac{3}{4}\\cdot 0.6=-0.45$. 毎秒 $0.45\\ \\mathrm{m}$ の速さで下がる.")


def tab_velocity():
    _vel_line()
    _vel_shadow()
    _vel_rate()
    _vel_practice()


# ------------------------------------------------------------
# 5+. 速度と加速度の補足(平面上の運動)
# ------------------------------------------------------------
def tab_velocity_extra():
    _vel_plane()
    st.subheader("練習問題")
    st.markdown("平面上を動く点 P の座標が $x=e^t\\cos t$, $y=e^t\\sin t$ であるとき, 速さを求めよ.")
    if st.toggle("解答・解説を表示", key="pr_vex"):
        st.markdown("$\\dfrac{dx}{dt}=e^t(\\cos t-\\sin t)$, $\\dfrac{dy}{dt}=e^t(\\sin t+\\cos t)$. 2乗の和は $e^{2t}\\cdot 2(\\cos^2t+\\sin^2t)=2e^{2t}$ なので, 速さは $\\sqrt2\\,e^t$.")


# ------------------------------------------------------------
# コラム リサジュー曲線
# ------------------------------------------------------------
PHASE = {"0": 0.0, "π/8": PI / 8, "π/4": PI / 4, "π/2": PI / 2, "3π/4": 3 * PI / 4, "π": PI}


def _lis_figure():
    st.subheader("2つの振動を組み合わせる")
    st.markdown("横方向と縦方向の振動を組み合わせた点の動き")
    st.latex(r"x=\sin(at+\delta),\qquad y=\sin bt")
    st.markdown("がえがく曲線を**リサジュー曲線**という. $a$, $b$ は振動の速さの比, $\\delta$ は振動のずれ(位相差)を表す.")
    c1, c2 = st.columns([1, 2])
    with c1:
        a = st.slider("$a$ (横の振動)", 1, 7, 3, key="li_a")
        b = st.slider("$b$ (縦の振動)", 1, 7, 2, key="li_b")
        name = st.select_slider("$\\delta$ (ずれ)", list(PHASE), value="π/2", key="li_d")
        p = st.slider("えがいた割合 (%)", 1, 100, 100, key="li_p")
    d, g = PHASE[name], gcd(a, b)
    T = 2 * PI / g                                            # もとの点にもどるまでの時間
    s, u = np.linspace(0, T, 2000), np.linspace(0, T * p / 100, 1500)
    with c2:
        fig = go.Figure()
        fig.add_trace(_line(np.sin(a * s + d), np.sin(b * s), "曲線全体", GRAY, 1, "dot"))
        fig.add_trace(_line(np.sin(a * u + d), np.sin(b * u), "ここまでの動き", C1, 3))
        fig.add_trace(_dot(float(np.sin(a * u[-1] + d)), float(np.sin(b * u[-1]))))
        layout(fig, height=440, xlab="x", ylab="y", equal=True, xrange=(-1.15, 1.15), yrange=(-1.15, 1.15))
        show(fig, key="li_fig")
    st.markdown(f"$a:b={a // g}:{b // g}$")
    if a == b:
        st.info({"0": "ずれが 0 なら, 線分 y = x になる.", "π/2": "ずれが π/2 なら, 円 x² + y² = 1 になる.", "π": "ずれが π なら, 線分 y = −x になる."}.get(name, "速さが等しいときは, ななめに傾いた楕円になる."))


def _lis_math():
    st.subheader("微分法で調べる")
    st.latex(r"\frac{dx}{dt}=a\cos(at+\delta),\qquad \frac{dy}{dt}=b\cos bt,\qquad \frac{dy}{dx}=\frac{b\cos bt}{a\cos(at+\delta)}")
    st.markdown("曲線は正方形 $-1\\leqq x\\leqq 1$, $-1\\leqq y\\leqq 1$ の中にある. 上の辺 $y=1$ に触れるのは $\\sin bt=1$ のときで, そこでは $\\dfrac{dy}{dt}=0$ なので, "
                "$\\dfrac{dx}{dt}\\neq 0$ ならば接線は水平になる. 同じように, 右の辺 $x=1$ に触れる点では, $\\dfrac{dy}{dt}\\neq 0$ ならば接線は垂直になる.")
    st.markdown("$a$ と $b$ が1以外の公約数をもたないとき, $0\\leqq t<2\\pi$ の間に, 上の辺には $b$ 回, 右の辺には $a$ 回触れる. つまり, 角を通ったり同じ線をもどったりしない曲線では")
    st.latex(r"(\text{右の辺に触れる回数}):(\text{上の辺に触れる回数})=a:b")
    st.markdown("となり, 図を見るだけで振動の速さの比がわかる.")
    with st.container(border=True):
        st.markdown("**例1** $x=\\sin t$, $y=\\sin 2t$ では, $y=2\\sin t\\cos t$ の両辺を2乗して")
        st.latex(r"y^2=4\sin^2t\,(1-\sin^2t)=4x^2(1-x^2)")
        st.markdown("$8$ の字を横にした形の曲線になる.")
    with st.container(border=True):
        st.markdown("**例2** $x=\\sin t$, $y=\\sin\\left(2t+\\dfrac{\\pi}{2}\\right)=\\cos 2t$ では, $y=1-2\\sin^2t=1-2x^2$. 放物線の $-1\\leqq x\\leqq 1$ の部分を往復する. 曲線は閉じた輪にならず, 端でもどる.")


def _lis_history():
    st.subheader("歴史と利用")
    st.markdown("この曲線は, アメリカのボーディッチ(Nathaniel Bowditch, 1773–1838)が1815年に, 2点からつるした振り子の動きとして研究した. "
                "その後, フランスのリサジュー(Jules Antoine Lissajous, 1822–1880)が, 直角に置いた2つの音さに小さな鏡をつけ, 順に反射させた光の点の動きとして見えるようにし, 1857年に論文を発表した.")
    st.markdown("耳で聞く代わりに, 図形の形で2つの音の高さの比を調べられる. 比が正確に整数の比なら図形は止まって見え, 少しずれていると, $\\delta$ がゆっくり変わるのと同じなので, 図形が回転するように見える. "
                "電気信号の波形を見るオシロスコープでも, 2つの信号を横と縦に入れると同じ図形が現れ, 周波数の比や位相差を調べるのに使われる.")
    with st.expander("参考にした資料"):
        st.markdown("- [MacTutor: Jules Antoine Lissajous](https://mathshistory.st-andrews.ac.uk/Biographies/Lissajous/)\n"
                    "- [Kenyon College: Lissajous Figures](https://physics.kenyon.edu/EarlyApparatus/Oscillations_and_Waves/Lissajous_Figures/Lissajous_Figures.html)")


def _lis_practice():
    st.subheader("考えてみよう")
    st.markdown(
        "**問1** 上の図で $a=3$, $b=4$, $\\delta=\\dfrac{\\pi}{2}$ とし, 上の辺と右の辺に触れる回数を数えよ.\n\n"
        "**問2** $x=\\sin\\left(t+\\dfrac{\\pi}{2}\\right)$, $y=\\sin t$ が円を表すことを示せ.\n\n"
        "**問3** $x=\\sin t$, $y=\\sin 2t$ の, 原点での2本の接線の傾きを求めよ.")
    if st.toggle("解答・解説を表示", key="pr_li"):
        st.markdown(
            "**答1** 上の辺に $4$ 回, 右の辺に $3$ 回触れる.\n\n"
            "**答2** $x=\\cos t$ なので $x^2+y^2=\\cos^2t+\\sin^2t=1$.\n\n"
            "**答3** 原点を通るのは $\\sin t=0$ のときで, $t=0,\\ \\pi$. $\\dfrac{dy}{dx}=\\dfrac{2\\cos 2t}{\\cos t}$ より, $t=0$ で $2$, $t=\\pi$ で $-2$.")


def tab_lissajous():
    _lis_figure()
    _lis_math()
    _lis_history()
    _lis_practice()
