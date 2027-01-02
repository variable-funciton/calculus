"""数学IV 3章 2節 1. 極座標による2重積分, 2. 変数変換, 3. 広義積分, 4. 2重積分のいろいろな応用, コラム 3重積分とその応用"""
import numpy as np
import plotly.graph_objects as go
import streamlit as st

from common import C1, C2, C3, C4, GRAY, layout, show
from topics.double_basic import simpson
from topics.int_basic import _dot, _line
from topics.partial_basic import curve3, grid, point3, scene3, surface

PI = np.pi


def mesh_lines(fx, fy, us, vs, n=40):
    """(u, v) の格子を (x, y) 平面にうつした線。None で区切って1本の線にまとめる"""
    X, Y = [], []
    for u in us:
        t = np.linspace(vs[0], vs[-1], n)
        X += [*fx(u, t), None]
        Y += [*fy(u, t), None]
    for v in vs:
        t = np.linspace(us[0], us[-1], n)
        X += [*fx(t, v), None]
        Y += [*fy(t, v), None]
    return go.Scatter(x=X, y=Y, mode="lines", line=dict(color=C1, width=1), hoverinfo="skip")


def cell(fx, fy, u0, u1, v0, v1, n=20):
    """(u, v) の小さな長方形をうつした図形の周"""
    s, a, b, o = np.linspace(0, 1, n), np.linspace(u0, u1, n), np.linspace(v0, v1, n), np.ones(n)
    U, V = np.concatenate([a, o * u1, a[::-1], o * u0]), np.concatenate([o * v0, b, o * v1, b[::-1]])
    return fx(U, V) + 0 * np.concatenate([s] * 4), fy(U, V)


def fill(x, y, color="rgba(224,123,0,0.6)", line=C4):
    return go.Scatter(x=x, y=y, fill="toself", fillcolor=color, mode="lines", line=dict(color=line, width=2), hoverinfo="skip")


def poly_area(x, y):
    return 0.5 * abs(float(np.sum(x * np.roll(y, -1) - np.roll(x, -1) * y)))


# ------------------------------------------------------------
# 1. 極座標による2重積分
# ------------------------------------------------------------
def _po_idea():
    st.subheader("小さな領域の面積")
    st.markdown("直交座標と極座標の関係は $x=r\\cos\\theta,\\ y=r\\sin\\theta$ である. 円や扇形の領域は, 極座標を使うと $a\\leqq r\\leqq b,\\ \\alpha\\leqq\\theta\\leqq\\beta$ のように簡単に表される. この領域を, 原点を中心とする円と, 原点から出る半直線で細かく分ける.")
    c1, c2, c3 = st.columns(3)
    with c1:
        m = st.select_slider("$r$ を分ける数", [2, 4, 8, 16], value=4, key="pz_m")
    with c2:
        n = st.select_slider("$\\theta$ を分ける数", [2, 4, 8, 16], value=4, key="pz_n")
    with c3:
        k = st.slider("内側から何番目か", 1, m, max(1, m // 2), key=f"pz_k_{m}")
    fx, fy = (lambda r, t: r * np.cos(t)), (lambda r, t: r * np.sin(t))
    rs, ts = np.linspace(1, 3, m + 1), np.linspace(0, PI / 2, n + 1)
    dr, dt, r0 = 2 / m, PI / 2 / n, rs[k - 1]
    j = n // 2
    fig = go.Figure()
    fig.add_trace(mesh_lines(fx, fy, rs, ts))
    fig.add_trace(fill(*cell(fx, fy, r0, r0 + dr, ts[j], ts[j] + dt)))
    fig.add_trace(_line([0, fx(r0, ts[j])], [0, fy(r0, ts[j])], None, GRAY, 1, "dot"))
    fig.add_trace(_line([0, fx(r0, ts[j] + dt)], [0, fy(r0, ts[j] + dt)], None, GRAY, 1, "dot"))
    layout(fig, height=420, xlab="x", ylab="y", xrange=(-0.2, 3.3), yrange=(-0.2, 3.3), legend=False)
    fig.update_yaxes(scaleanchor="x")
    show(fig, key="pz_fig")
    ex, ap = (r0 + dr / 2) * dr * dt, r0 * dr * dt
    st.markdown(f"橙の部分は $r={r0:.3f},\\ \\Delta r={dr:.3f},\\ \\Delta\\theta={dt:.4f}$. 面積は ${ex:.5f}$, $r\\,\\Delta r\\,\\Delta\\theta={ap:.5f}$, 比は ${ap / ex:.4f}$ である. 細かく分けるほど, 比は $1$ に近づく.")
    st.markdown("橙の部分は, 2つの扇形の差なので, 面積は")
    st.latex(r"\frac12(r+\Delta r)^2\Delta\theta-\frac12r^2\Delta\theta=\left(r+\frac12\Delta r\right)\Delta r\,\Delta\theta\fallingdotseq r\,\Delta r\,\Delta\theta")
    st.markdown("つまり, 同じ $\\Delta r,\\ \\Delta\\theta$ でも, 原点から遠いほど面積は大きい. 体積の和をとって, 分割を限りなく細かくすると, 次の公式が得られる. $f(x,\\ y)$ は $D$ で連続とする.")
    st.latex(r"\iint_Df(x,\ y)\,dxdy=\iint_Df(r\cos\theta,\ r\sin\theta)\,r\,drd\theta")
    st.warning("$dxdy$ を $drd\\theta$ と書きかえるだけではいけない. $r$ をかけて, $dxdy$ を $r\\,drd\\theta$ とする.")


def _po_ex():
    with st.container(border=True):
        st.markdown("**例1** $D:\\ x\\geqq 0,\\ y\\geqq 0,\\ 1\\leqq x^2+y^2\\leqq 4$ のとき, $D$ は $1\\leqq r\\leqq 2,\\ 0\\leqq\\theta\\leqq\\dfrac{\\pi}{2}$ と表されるので")
        st.latex(r"""\begin{aligned}
\iint_Dxy\,dxdy&=\int_0^{\frac{\pi}{2}}\left\{\int_1^2r\cos\theta\cdot r\sin\theta\cdot r\,dr\right\}d\theta\\
&=\int_0^{\frac{\pi}{2}}\sin\theta\cos\theta\,d\theta\int_1^2r^3\,dr=\frac12\cdot\frac{15}{4}=\frac{15}{8}
\end{aligned}""")
    with st.container(border=True):
        st.markdown("**例2** 曲面 $z=3-\\sqrt{x^2+y^2}$ と $xy$ 平面で囲まれた立体(円錐)の体積. $z=0$ のとき $x^2+y^2=9$ なので, 底面は $D:\\ 0\\leqq r\\leqq 3,\\ 0\\leqq\\theta\\leqq 2\\pi$.")
        st.latex(r"V=\int_0^{2\pi}\left\{\int_0^3(3-r)\,r\,dr\right\}d\theta=2\pi\left[\frac32r^2-\frac13r^3\right]_0^3=9\pi")


def _po_practice():
    st.subheader("練習問題")
    st.markdown(
        "**問1** $D$ を( )内の不等式の表す領域とするとき, 次の2重積分の値を求めよ.\n\n"
        "(1) $\\displaystyle\\iint_Dx\\,dxdy$ $(x\\geqq 0,\\ x^2+y^2\\leqq 4)$　(2) $\\displaystyle\\iint_D\\dfrac{1}{x^2+y^2}\\,dxdy$ $(1\\leqq x^2+y^2\\leqq e^2)$\n\n"
        "(3) $\\displaystyle\\iint_De^{x^2+y^2}\\,dxdy$ $(0\\leqq y\\leqq x,\\ x^2+y^2\\leqq 1)$\n\n"
        "**問2** 曲面 $z=x^2+y^2$ と平面 $z=4$ で囲まれた立体の体積を求めよ.")
    if st.toggle("解答・解説を表示", key="pr_pz"):
        st.markdown(
            "**答1** (1) $D:\\ 0\\leqq r\\leqq 2,\\ -\\dfrac{\\pi}{2}\\leqq\\theta\\leqq\\dfrac{\\pi}{2}$. $\\displaystyle\\int_{-\\frac{\\pi}{2}}^{\\frac{\\pi}{2}}\\cos\\theta\\,d\\theta\\int_0^2r^2\\,dr=2\\cdot\\dfrac83=\\dfrac{16}{3}$.\n\n"
            "(2) $\\displaystyle\\int_0^{2\\pi}\\left\\{\\int_1^e\\dfrac{1}{r^2}\\cdot r\\,dr\\right\\}d\\theta=2\\pi\\Bigl[\\log r\\Bigr]_1^e=2\\pi$.\n\n"
            "(3) $D:\\ 0\\leqq r\\leqq 1,\\ 0\\leqq\\theta\\leqq\\dfrac{\\pi}{4}$. $\\dfrac{\\pi}{4}\\displaystyle\\int_0^1re^{r^2}\\,dr=\\dfrac{\\pi}{4}\\left[\\dfrac12e^{r^2}\\right]_0^1=\\dfrac{\\pi(e-1)}{8}$.\n\n"
            "**答2** 底面は $x^2+y^2\\leqq 4$ で, 平面 $z=4$ が上にある. $V=\\displaystyle\\int_0^{2\\pi}\\left\\{\\int_0^2(4-r^2)\\,r\\,dr\\right\\}d\\theta=2\\pi\\cdot 4=8\\pi$.")


def tab_polar():
    _po_idea()
    _po_ex()
    _po_practice()


# ------------------------------------------------------------
# 2. 変数変換
# ------------------------------------------------------------
TR = {  # 名前 → (x, y, u の範囲, v の範囲, ヤコビアンの TeX, 値, 図の範囲)
    "$x=\\dfrac{2u+v}{3},\\ y=\\dfrac{v-u}{3}$": (lambda u, v: (2 * u + v) / 3, lambda u, v: (v - u) / 3, (0, 1), (1, 4), r"\dfrac13", lambda u, v: 1 / 3, (0, 2.4, -0.2, 1.6)),
    "$x=u\\cos v,\\ y=u\\sin v$": (lambda u, v: u * np.cos(v), lambda u, v: u * np.sin(v), (0, 2), (0, PI / 2), "u", lambda u, v: u, (-0.2, 2.4, -0.2, 2.2)),
    "$x=3u\\cos v,\\ y=2u\\sin v$": (lambda u, v: 3 * u * np.cos(v), lambda u, v: 2 * u * np.sin(v), (0, 1), (0, 2 * PI), "6u", lambda u, v: 6 * u, (-3.4, 3.4, -2.6, 2.6)),
    "$x=u^2-v^2,\\ y=2uv$": (lambda u, v: u * u - v * v, lambda u, v: 2 * u * v, (0, 1), (0, 1), "4(u^2+v^2)", lambda u, v: 4 * (u * u + v * v), (-1.2, 1.2, -0.2, 2.2)),
}


def _ch_idea():
    st.subheader("変数変換とヤコビアン")
    st.markdown("変数の組 $(x,\\ y)$ と $(u,\\ v)$ が $x=\\varphi(u,\\ v),\\ y=\\psi(u,\\ v)$ で対応しているとき, この関係を**変数変換**という. 極座標の式もその1つである. $uv$ 平面の小さな長方形は, $xy$ 平面の小さな図形にうつる.")
    name = st.radio("変数変換", list(TR), horizontal=True, key="jc_f")
    fx, fy, (a, b), (c, d), Jt, J, (x0, x1, y0, y1) = TR[name]
    c1, c2, c3 = st.columns(3)
    with c1:
        n = st.select_slider("分ける数", [4, 8, 16], value=8, key="jc_n")
    du, dv = (b - a) / n, (d - c) / n
    with c2:
        i = st.slider("$u$ の番号", 1, n, n // 2 + 1, key=f"jc_i_{n}")
    with c3:
        j = st.slider("$v$ の番号", 1, n, n // 4 + 1, key=f"jc_j_{n}")
    u, v = a + (i - 1) * du, c + (j - 1) * dv
    us, vs = np.linspace(a, b, n + 1), np.linspace(c, d, n + 1)
    X, Y = cell(fx, fy, u, u + du, v, v + dv)
    c1, c2 = st.columns(2)
    with c1:
        fig = go.Figure()
        fig.add_trace(mesh_lines(lambda p, q: p + 0 * q, lambda p, q: q + 0 * p, us, vs, 2))
        fig.add_trace(fill(*cell(lambda p, q: p, lambda p, q: q, u, u + du, v, v + dv)))
        layout(fig, height=360, xlab="u", ylab="v", xrange=(a - 0.1 * (b - a), b + 0.1 * (b - a)), yrange=(c - 0.1 * (d - c), d + 0.1 * (d - c)), legend=False)
        show(fig, key="jc_fig1")
    with c2:
        fig = go.Figure()
        fig.add_trace(mesh_lines(fx, fy, us, vs))
        fig.add_trace(fill(X, Y))
        layout(fig, height=360, xlab="x", ylab="y", xrange=(x0, x1), yrange=(y0, y1), legend=False)
        show(fig, key="jc_fig2")
    S = poly_area(X, Y)
    st.markdown(f"左の長方形の面積は $\\Delta u\\,\\Delta v={du * dv:.5f}$, 右の図形の面積は ${S:.5f}$. 面積の比は ${S / (du * dv):.4f}$ で, 長方形の左下の点でのヤコビアン ${Jt}$ の値は ${J(u, v):.4f}$ である.")
    st.markdown("$\\varphi,\\ \\psi$ の偏導関数が連続のとき, 小さな図形は, 次の2つのベクトルを隣り合う2辺とする平行四辺形で近似できる.")
    st.latex(r"(\varphi_u\,\Delta u,\ \psi_u\,\Delta u),\qquad(\varphi_v\,\Delta v,\ \psi_v\,\Delta v)")
    st.markdown("その面積は, 次の行列式の絶対値に $\\Delta u\\,\\Delta v$ をかけたものになる. この行列式を**ヤコビアン**(ヤコビの関数行列式)という.")
    st.latex(r"\frac{\partial(x,\ y)}{\partial(u,\ v)}=\begin{vmatrix}\varphi_u&\varphi_v\\\psi_u&\psi_v\end{vmatrix}=\varphi_u\psi_v-\varphi_v\psi_u")
    st.markdown("$(u,\\ v)$ の領域と $D$ が1対1に対応し, ヤコビアンが $0$ にならないとき, 次の公式が成り立つ(境界だけは例外があってもよい).")
    st.latex(r"\iint_Df(x,\ y)\,dxdy=\iint_Df(\varphi(u,\ v),\ \psi(u,\ v))\left|\frac{\partial(x,\ y)}{\partial(u,\ v)}\right|dudv")
    st.caption("右辺では, 領域 D を u, v の不等式で表す. 極座標では, ヤコビアンは r cos²θ + r sin²θ = r になる.")


def _ch_ex():
    with st.container(border=True):
        st.markdown("**例1** $D:\\ 0\\leqq x-y\\leqq 1,\\ 1\\leqq x+2y\\leqq 4$ のとき, $\\displaystyle\\iint_D(x-y)(x+2y)\\,dxdy$ を求める. $x-y=u,\\ x+2y=v$ とおくと, $x=\\dfrac{2u+v}{3},\\ y=\\dfrac{v-u}{3}$ となるので")
        st.latex(r"\frac{\partial(x,\ y)}{\partial(u,\ v)}=\begin{vmatrix}\frac23&\frac13\\[2pt]-\frac13&\frac13\end{vmatrix}=\frac29+\frac19=\frac13")
        st.markdown("$D$ は $0\\leqq u\\leqq 1,\\ 1\\leqq v\\leqq 4$ と表されるので")
        st.latex(r"\iint_Duv\cdot\frac13\,dudv=\frac13\int_0^1u\,du\int_1^4v\,dv=\frac13\cdot\frac12\cdot\frac{15}{2}=\frac54")
    with st.container(border=True):
        st.markdown("**例2** $D:\\ \\dfrac{x^2}{9}+\\dfrac{y^2}{4}\\leqq 1$ のとき, $\\displaystyle\\iint_Dx^2\\,dxdy$ を求める. $x=3u\\cos v,\\ y=2u\\sin v$ とおくと, $D$ は $0\\leqq u\\leqq 1,\\ 0\\leqq v\\leqq 2\\pi$, ヤコビアンは $6u$ となるので")
        st.latex(r"\int_0^{2\pi}\left\{\int_0^19u^2\cos^2v\cdot 6u\,du\right\}dv=54\int_0^1u^3\,du\int_0^{2\pi}\cos^2v\,dv=\frac{27}{2}\pi")


def _ch_practice():
    st.subheader("練習問題")
    st.markdown(
        "**問1** 次の変数変換のヤコビアン $\\dfrac{\\partial(x,\\ y)}{\\partial(u,\\ v)}$ を求めよ. (1) $x=2u+v,\\ y=u-3v$　(2) $x=uv,\\ y=v$\n\n"
        "**問2** $D:\\ |x-y|\\leqq 1,\\ |x+y|\\leqq 2$ のとき, $x-y=u,\\ x+y=v$ とおいて, $\\displaystyle\\iint_D(x+y)^2\\,dxdy$ の値を求めよ.\n\n"
        "**問3** $D:\\ \\dfrac{x^2}{4}+y^2\\leqq 1,\\ y\\geqq 0$ のとき, $\\displaystyle\\iint_Dy\\,dxdy$ の値を求めよ.")
    if st.toggle("解答・解説を表示", key="pr_jc"):
        st.markdown(
            "**答1** (1) $2\\cdot(-3)-1\\cdot 1=-7$. (2) $v\\cdot 1-u\\cdot 0=v$.\n\n"
            "**答2** $x=\\dfrac{u+v}{2},\\ y=\\dfrac{v-u}{2}$ より, ヤコビアンは $\\dfrac12\\cdot\\dfrac12-\\dfrac12\\cdot\\left(-\\dfrac12\\right)=\\dfrac12$. $D:\\ -1\\leqq u\\leqq 1,\\ -2\\leqq v\\leqq 2$ なので $\\dfrac12\\displaystyle\\int_{-1}^1du\\int_{-2}^2v^2\\,dv=\\dfrac12\\cdot 2\\cdot\\dfrac{16}{3}=\\dfrac{16}{3}$.\n\n"
            "**答3** $x=2u\\cos v,\\ y=u\\sin v$ とおくと, $0\\leqq u\\leqq 1,\\ 0\\leqq v\\leqq\\pi$, ヤコビアンは $2u$. $\\displaystyle\\int_0^12u^2\\,du\\int_0^{\\pi}\\sin v\\,dv=\\dfrac23\\cdot 2=\\dfrac43$.")


def tab_change():
    _ch_idea()
    _ch_ex()
    _ch_practice()


# ------------------------------------------------------------
# 3. 広義積分
# ------------------------------------------------------------
def _im_def():
    st.subheader("領域を近づけて極限をとる")
    st.markdown("領域 $D$ の中に関数の値が定義されない点があるときや, $D$ が無限に広がっているときは, 都合の悪い部分を除いた領域で2重積分を計算し, その極限を $D$ における2重積分と定める. これを**広義積分**という. 極限が有限な値にならないときは, 広義積分は定義できない.")
    with st.container(border=True):
        st.markdown("**例1** $D:\\ x^2+y^2\\leqq 1$ のとき, $\\displaystyle\\iint_D\\dfrac{1}{\\sqrt[4]{x^2+y^2}}\\,dxdy$ を求める. 原点で定義されないので, $0<\\varepsilon<1$ として $D_{\\varepsilon}:\\ \\varepsilon^2\\leqq x^2+y^2\\leqq 1$ で計算する.")
        st.latex(r"\int_0^{2\pi}\left\{\int_{\varepsilon}^1r^{-\frac12}\cdot r\,dr\right\}d\theta=2\pi\left[\frac23r^{\frac32}\right]_{\varepsilon}^1=\frac43\pi\left(1-\varepsilon^{\frac32}\right)")
        st.markdown("$\\varepsilon\\to +0$ として, 求める値は $\\dfrac43\\pi$.")
    with st.container(border=True):
        st.markdown("**例2** $D$ を平面全体とするとき, $\\displaystyle\\iint_D\\dfrac{1}{(x^2+y^2+1)\\sqrt{x^2+y^2+1}}\\,dxdy$ を求める. $D_a:\\ x^2+y^2\\leqq a^2$ で計算する.")
        st.latex(r"\int_0^{2\pi}\left\{\int_0^a(r^2+1)^{-\frac32}\,r\,dr\right\}d\theta=2\pi\left[-(r^2+1)^{-\frac12}\right]_0^a=2\pi\left(1-\frac{1}{\sqrt{a^2+1}}\right)")
        st.markdown("$a\\to\\infty$ として, 求める値は $2\\pi$.")
    st.caption("関数の値がいつも 0 以上のときは, 領域をどのように D に近づけても, 極限の値は変わらない.")


def _im_fig():
    st.subheader("有限な値になる場合とならない場合")
    c1, c2 = st.columns(2)
    with c1:
        W = st.radio("領域 $D$", ["$x^2+y^2\\leqq 1$", "$x^2+y^2\\geqq 1$"], horizontal=True, key="wi_d")
    near = "leqq" in W
    with c2:
        p = st.slider("$f=\\dfrac{1}{r^p}$ の $p$", 0.5, 4.0, 1.5 if near else 3.0, 0.5, key=f"wi_p_{near}")
    F = (lambda r: np.log(r)) if p == 2 else (lambda r: r ** (2 - p) / (2 - p))
    fig = go.Figure()
    if near:
        s = np.linspace(0.02, 1, 300)
        y = 2 * PI * (F(1) - F(s))
        xl, L = "ε", 2 * PI / (2 - p) if p < 2 else None
    else:
        s = np.linspace(1, 30, 300)
        y = 2 * PI * (F(s) - F(1))
        xl, L = "a", 2 * PI / (p - 2) if p > 2 else None
    fig.add_trace(_line(s, y, "2重積分の値", C1, 3))
    if L is not None:
        fig.add_trace(_line([0, s[-1]], [L, L], "極限の値", C2, 1.5, "dash"))
    layout(fig, height=340, xlab=xl, ylab="値", xrange=(0, s[-1]), yrange=(0, 1.3 * L if L is not None else 40))
    show(fig, key="wi_fig")
    dom = "\\varepsilon\\leqq r\\leqq 1" if near else "1\\leqq r\\leqq a"
    lim = "\\varepsilon\\to +0" if near else "a\\to\\infty"
    st.markdown(f"$r=\\sqrt{{x^2+y^2}}$ とおいた. グラフは ${dom}$ での2重積分の値である. ${lim}$ のとき, " + (f"極限は ${L:.4f}$ となる." if L is not None else "値は限りなく大きくなるので, 広義積分は定義できない."))
    st.caption("r をかけるので, 積分する関数は r の (1−p) 乗になる. 原点の近くでは p < 2, 遠くでは p > 2 のとき, 有限な値になる.")


def _im_gauss():
    st.subheader("広義積分の応用")
    st.markdown("関数 $e^{-x^2}$ の不定積分は, 知っている関数では表せない. それでも, 2重積分を使うと次の値が求められる.")
    st.latex(r"\int_0^{\infty}e^{-x^2}\,dx=\frac{\sqrt{\pi}}{2}")
    a = st.slider("$a$", 0.2, 3.0, 1.0, 0.1, key="wi_a")
    t = np.linspace(0, PI / 2, 60)
    c1, c2 = st.columns(2)
    with c1:
        fig = go.Figure()
        R = np.sqrt(2) * a
        fig.add_trace(fill([0, *(R * np.cos(t)), 0], [0, *(R * np.sin(t)), 0], "rgba(31,119,180,0.15)", C1))
        fig.add_trace(fill([0, a, a, 0, 0], [0, 0, a, a, 0], "rgba(224,123,0,0.3)", C4))
        fig.add_trace(fill([0, *(a * np.cos(t)), 0], [0, *(a * np.sin(t)), 0], "rgba(44,160,44,0.35)", C3))
        layout(fig, height=340, xlab="x", ylab="y", xrange=(0, 4.4), yrange=(0, 4.4), legend=False)
        fig.update_yaxes(scaleanchor="x")
        show(fig, key="wi_fig2")
    with c2:
        s = np.linspace(0.01, 3, 150)
        I = simpson(lambda x: np.exp(-x * x), 0 * s, s) ** 2                                  # noqa: E741
        fig = go.Figure()
        fig.add_trace(_line(s, PI / 4 * (1 - np.exp(-2 * s * s)), "大きい四分円", C1, 2))
        fig.add_trace(_line(s, I, "正方形", C4, 3))
        fig.add_trace(_line(s, PI / 4 * (1 - np.exp(-s * s)), "小さい四分円", C3, 2))
        fig.add_trace(_line([a, a], [0, 1], None, GRAY, 1, "dot"))
        layout(fig, height=340, xlab="a", ylab="2重積分の値", xrange=(0, 3), yrange=(0, 0.9))
        show(fig, key="wi_fig3")
    st.markdown("関数 $e^{-(x^2+y^2)}$ を, 半径 $a$ の四分円(緑), 1辺 $a$ の正方形(橙), 半径 $\\sqrt2a$ の四分円(青)で積分する. 関数は正で, 領域はこの順に大きくなるので, 2重積分の値もこの順に大きくなる. 正方形での値は")
    st.latex(r"\int_0^a\left\{\int_0^ae^{-x^2}e^{-y^2}\,dx\right\}dy=\left(\int_0^ae^{-x^2}\,dx\right)^2")
    st.markdown("四分円での値は極座標で計算できて, 次の不等式が得られる.")
    st.latex(r"\frac{\pi}{4}\left(1-e^{-a^2}\right)<\left(\int_0^ae^{-x^2}\,dx\right)^2<\frac{\pi}{4}\left(1-e^{-2a^2}\right)")
    st.markdown("$a\\to\\infty$ とすると, 両端がどちらも $\\dfrac{\\pi}{4}$ に近づくので, はさみうちにより, 上の等式が得られる.")
    with st.container(border=True):
        st.markdown("**例3** $\\displaystyle\\int_0^{\\infty}e^{-9x^2}\\,dx$ は, $3x=t$ とおくと $\\dfrac13\\displaystyle\\int_0^{\\infty}e^{-t^2}\\,dt=\\dfrac{\\sqrt{\\pi}}{6}$.")


def _im_practice():
    st.subheader("練習問題")
    st.markdown(
        "**問1** $D$ を( )内の不等式の表す領域とするとき, 次の広義積分の値を求めよ.\n\n"
        "(1) $\\displaystyle\\iint_D\\dfrac{1}{\\sqrt{4-x^2-y^2}}\\,dxdy$ $(x^2+y^2\\leqq 4)$　(2) $\\displaystyle\\iint_De^{-2x-3y}\\,dxdy$ $(x\\geqq 0,\\ y\\geqq 0)$\n\n"
        "(3) $\\displaystyle\\iint_D\\dfrac{1}{(x^2+y^2)^3}\\,dxdy$ $(x^2+y^2\\geqq 1)$\n\n"
        "**問2** $x=2t$ とおいて, $\\displaystyle\\int_{-\\infty}^{\\infty}e^{-\\frac{x^2}{4}}\\,dx$ の値を求めよ.")
    if st.toggle("解答・解説を表示", key="pr_wi"):
        st.markdown(
            "**答1** (1) 円周の上で定義されないので, $0\\leqq r\\leqq 2-\\varepsilon$ で計算する. $2\\pi\\Bigl[-\\sqrt{4-r^2}\\Bigr]_0^{2-\\varepsilon}\\to 2\\pi\\cdot 2=4\\pi$ $(\\varepsilon\\to +0)$.\n\n"
            "(2) $0\\leqq x\\leqq a,\\ 0\\leqq y\\leqq a$ で計算すると $\\dfrac12\\left(1-e^{-2a}\\right)\\cdot\\dfrac13\\left(1-e^{-3a}\\right)\\to\\dfrac16$ $(a\\to\\infty)$.\n\n"
            "(3) $2\\pi\\displaystyle\\int_1^ar^{-6}\\cdot r\\,dr=2\\pi\\cdot\\dfrac14\\left(1-\\dfrac{1}{a^4}\\right)\\to\\dfrac{\\pi}{2}$ $(a\\to\\infty)$.\n\n"
            "**答2** 関数は偶関数なので $2\\displaystyle\\int_0^{\\infty}e^{-\\frac{x^2}{4}}\\,dx=4\\int_0^{\\infty}e^{-t^2}\\,dt=2\\sqrt{\\pi}$.")


def tab_improper():
    _im_def()
    _im_fig()
    _im_gauss()
    _im_practice()


# ------------------------------------------------------------
# 4. 2重積分のいろいろな応用
# ------------------------------------------------------------
def _ap_surface():
    st.subheader("曲面積")
    st.markdown("曲面 $z=f(x,\\ y)$ の, 領域 $D$ に対応する部分の面積を求める. $f$ の偏導関数は連続とする. $D$ を小さな長方形に分け, それぞれの上で, 曲面を**接平面の一部**(平行四辺形)で近似する.")
    n = st.slider("1辺を分ける数", 1, 6, 3, key="sa_n")
    f = lambda x, y: 2 - (x * x + y * y) / 2                  # noqa: E731
    fig = go.Figure()
    fig.add_trace(surface(*grid(f, (0, 1), (0, 1), 25), C1, 0.45))
    S, h = 0.0, 1 / n
    for i in range(n):
        for j in range(n):
            a, b = (i + 0.5) * h, (j + 0.5) * h
            X, Y = np.meshgrid([i * h, (i + 1) * h], [j * h, (j + 1) * h])
            fig.add_trace(surface(X, Y, f(a, b) - a * (X - a) - b * (Y - b), C4, 0.85))
            S += float(np.sqrt(a * a + b * b + 1)) * h * h
    fig.add_trace(surface(*grid(lambda x, y: 0 * x, (0, 1), (0, 1), 2), C3, 0.35))
    scene3(fig, (0, 1.1), (0, 1.1), (0, 2.3), 400, eye=(1.9, 1.6, 1.3))
    show(fig, key="sa_fig")
    T = float(simpson(lambda x: simpson(lambda y: np.sqrt(x[..., None] ** 2 + y ** 2 + 1), 0 * x, 0 * x + 1), 0.0, 1.0))
    st.markdown(f"$z=2-\\dfrac{{x^2+y^2}}{{2}}$, $D:\\ 0\\leqq x\\leqq 1,\\ 0\\leqq y\\leqq 1$. 平行四辺形(橙)の面積の和は ${S:.5f}$, 曲面の面積は ${T:.5f}$ である. $D$(緑)の面積は $1$ である.")
    st.markdown("接平面に垂直なベクトル $(-f_x,\\ -f_y,\\ 1)$ と $z$ 軸のなす角を $\\theta$ とすると, 平行四辺形の面積は, 真下の長方形の面積の $\\dfrac{1}{\\cos\\theta}=\\sqrt{{f_x}^2+{f_y}^2+1}$ 倍になる. よって, 求める面積は")
    st.latex(r"S=\iint_D\sqrt{{f_x}^2+{f_y}^2+1}\,dxdy")
    with st.container(border=True):
        st.markdown("**例1** 曲面 $z=x^2+y^2$ の, $D:\\ x^2+y^2\\leqq 2$ に対応する部分の面積. $z_x=2x,\\ z_y=2y$ なので, 極座標を用いて")
        st.latex(r"""\begin{aligned}
S&=\iint_D\sqrt{4x^2+4y^2+1}\,dxdy=\int_0^{2\pi}\left\{\int_0^{\sqrt2}\sqrt{4r^2+1}\,r\,dr\right\}d\theta\\
&=2\pi\left[\frac{1}{12}(4r^2+1)^{\frac32}\right]_0^{\sqrt2}=\frac{\pi}{6}(27-1)=\frac{13}{3}\pi
\end{aligned}""")


def _ap_mean():
    st.subheader("平均")
    st.markdown("関数 $f(x,\\ y)$ の2重積分の値を, $D$ の面積で割った値を, $f(x,\\ y)$ の $D$ における**平均**という. $f\\geqq 0$ のときは, でこぼこの立体を, 体積を変えずに平らにならしたときの高さである.")
    st.latex(r"\frac{\displaystyle\iint_Df(x,\ y)\,dxdy}{\displaystyle\iint_Ddxdy}")
    with st.container(border=True):
        st.markdown("**例2** $D:\\ x^2+y^2\\leqq a^2$ $(a>0)$ における $x^2+y^2$ の平均は")
        st.latex(r"\frac{1}{\pi a^2}\int_0^{2\pi}\left\{\int_0^ar^2\cdot r\,dr\right\}d\theta=\frac{1}{\pi a^2}\cdot\frac{\pi a^4}{2}=\frac{a^2}{2}")


def _ap_center():
    st.subheader("重心")
    st.markdown("図形 $D$ における $x$ 座標の平均 $\\overline{x}$ と $y$ 座標の平均 $\\overline{y}$ を座標とする点 $(\\overline{x},\\ \\overline{y})$ を, $D$ の**重心**という.")
    st.latex(r"\overline{x}=\frac{\displaystyle\iint_Dx\,dxdy}{\displaystyle\iint_Ddxdy},\qquad\overline{y}=\frac{\displaystyle\iint_Dy\,dxdy}{\displaystyle\iint_Ddxdy}")
    with st.container(border=True):
        st.markdown("**例3** 曲線 $y=x^2$, $x$ 軸, 直線 $x=1$ で囲まれた図形 $D$ の重心. $D$ の面積は $\\displaystyle\\int_0^1x^2\\,dx=\\dfrac13$.")
        st.latex(r"""\begin{aligned}
\iint_Dx\,dxdy&=\int_0^1\left\{\int_0^{x^2}x\,dy\right\}dx=\int_0^1x^3\,dx=\frac14\\
\iint_Dy\,dxdy&=\int_0^1\left\{\int_0^{x^2}y\,dy\right\}dx=\int_0^1\frac12x^4\,dx=\frac1{10}
\end{aligned}""")
        st.markdown("よって, 重心は $\\left(\\dfrac34,\\ \\dfrac{3}{10}\\right)$.")
    c1, c2 = st.columns(2)
    with c1:
        b = st.slider("内側の半径 $b$", 0.0, 1.9, 1.2, 0.1, key="sa_b")
    with c2:
        d = st.slider("角の半分 $\\beta$ (度)", 10, 180, 90, 5, key="sa_d")
    B = d * PI / 180
    t = np.linspace(-B, B, 120)
    x = np.concatenate([2 * np.cos(t), b * np.cos(t[::-1]), [2 * np.cos(-B)]])
    y = np.concatenate([2 * np.sin(t), b * np.sin(t[::-1]), [2 * np.sin(-B)]])
    G = 2 / 3 * (8 - b ** 3) / (4 - b * b) * np.sin(B) / B
    fig = go.Figure()
    fig.add_trace(fill(x, y, "rgba(31,119,180,0.25)", C1))
    fig.add_trace(_dot(G, 0, "重心", C2))
    layout(fig, height=380, xlab="x", ylab="y", xrange=(-2.6, 2.6), yrange=(-2.3, 2.3), legend=False)
    fig.update_yaxes(scaleanchor="x")
    show(fig, key="sa_fig2")
    st.markdown(f"$b\\leqq r\\leqq 2,\\ -\\beta\\leqq\\theta\\leqq\\beta$ で表される図形の重心(赤い点)は $({G + 0.0:.3f},\\ 0)$. 重心が図形の外に出ることもある.")


def _ap_practice():
    st.subheader("練習問題")
    st.markdown(
        "**問1** 次の面積を求めよ. (1) 平面 $2x+2y+z=4$ の $x\\geqq 0,\\ y\\geqq 0,\\ z\\geqq 0$ の部分　(2) 曲面 $z=\\sqrt{x^2+y^2}$ の, $1\\leqq x^2+y^2\\leqq 4$ に対応する部分\n\n"
        "**問2** $D:\\ 0\\leqq x\\leqq 2,\\ 0\\leqq y\\leqq x$ における $x+y$ の平均を求めよ.\n\n"
        "**問3** 曲線 $y=x^2$ と直線 $y=x$ で囲まれた図形の重心の座標を求めよ.")
    if st.toggle("解答・解説を表示", key="pr_sa"):
        st.markdown(
            "**答1** (1) $z=4-2x-2y$, $D:\\ x\\geqq 0,\\ y\\geqq 0,\\ x+y\\leqq 2$ で, $D$ の面積は $2$. $\\displaystyle\\iint_D\\sqrt{4+4+1}\\,dxdy=3\\cdot 2=6$.\n\n"
            "(2) $z_x=\\dfrac{x}{\\sqrt{x^2+y^2}},\\ z_y=\\dfrac{y}{\\sqrt{x^2+y^2}}$ なので ${z_x}^2+{z_y}^2+1=2$. $D$ の面積は $3\\pi$ なので $3\\sqrt2\\,\\pi$.\n\n"
            "**答2** $D$ の面積は $2$. $\\displaystyle\\int_0^2\\left[xy+\\dfrac12y^2\\right]_0^xdx=\\int_0^2\\dfrac32x^2\\,dx=4$ なので, 平均は $2$.\n\n"
            "**答3** 面積は $\\dfrac16$. $\\displaystyle\\iint_Dx\\,dxdy=\\int_0^1(x^2-x^3)\\,dx=\\dfrac1{12}$, $\\displaystyle\\iint_Dy\\,dxdy=\\int_0^1\\dfrac{x^2-x^4}{2}\\,dx=\\dfrac1{15}$. よって $\\left(\\dfrac12,\\ \\dfrac25\\right)$.")


def tab_apply():
    _ap_surface()
    _ap_mean()
    _ap_center()
    _ap_practice()


# ------------------------------------------------------------
# コラム 3重積分とその応用
# ------------------------------------------------------------
def tab_column():
    st.subheader("3重積分")
    st.markdown("空間の中の立体 $D$ が, 場所によって密度のちがう物質でできているとする. 点 $(x,\\ y,\\ z)$ での密度(単位体積あたりの質量)を $\\rho(x,\\ y,\\ z)$ とする. $D$ を小さな直方体に分けると, 1つの質量はおよそ $\\rho(x,\\ y,\\ z)\\,\\Delta x\\Delta y\\Delta z$ なので, これらの和の極限が全体の質量である. これを**3重積分**といい, 次のように書く.")
    st.latex(r"M=\iiint_D\rho(x,\ y,\ z)\,dxdydz")
    st.markdown("2重積分と同じように, 1つの変数ずつ積分して計算できる. 特に, $\\rho=1$ のとき, 3重積分は $D$ の体積である.")
    st.subheader("下のほうが濃い液体")
    st.markdown("直方体の容器 $0\\leqq x\\leqq 2,\\ 0\\leqq y\\leqq 1,\\ 0\\leqq z\\leqq 3$ に, 高さ $z$ での密度が $\\rho=1.2-0.1z$ の液体が入っているとする.")
    z0 = st.slider("高さ $z$", 0.0, 3.0, 1.0, 0.1, key="tz_z")
    c1, c2 = st.columns(2)
    with c1:
        fig = go.Figure()
        for k in range(7):
            fig.add_trace(surface(*grid(lambda x, y, h=k / 2: h + 0 * x, (0, 2), (0, 1), 2), C1, 0.55 - 0.07 * k))
        fig.add_trace(surface(*grid(lambda x, y: z0 + 0 * x, (0, 2), (0, 1), 2), C4, 0.95))
        for p, q in ((0, 0), (2, 0), (0, 1), (2, 1)):
            fig.add_trace(curve3([p, p], [q, q], [0, 3], GRAY, 3))
        fig.add_trace(point3(1, 0.5, 10 / 7))
        scene3(fig, (-0.1, 2.1), (-0.1, 2.1), (0, 3.1), 380, az=1.1)
        show(fig, key="tz_fig")
    with c2:
        u = np.linspace(0, 3, 100)
        fig = go.Figure()
        fig.add_trace(_line(u, 2.4 * u - 0.1 * u * u, "高さ z までの質量", C1, 3))
        fig.add_trace(_dot(z0, 2.4 * z0 - 0.1 * z0 * z0, None, C4))
        layout(fig, height=380, xlab="z", ylab="質量", xrange=(0, 3), yrange=(0, 7), legend=False)
        show(fig, key="tz_fig2")
    st.markdown(f"高さ ${z0:.1f}$ での断面の面積は $2$, 密度は ${1.2 - 0.1 * z0:.2f}$ なので, 薄い層の質量はおよそ ${2 * (1.2 - 0.1 * z0):.2f}\\,\\Delta z$ である. これを積み重ねると, 高さ ${z0:.1f}$ までの質量は ${2.4 * z0 - 0.1 * z0 * z0:.3f}$ になる. 全体の質量は")
    st.latex(r"M=\int_0^3\left\{\int_0^1\left(\int_0^2(1.2-0.1z)\,dx\right)dy\right\}dz=2\int_0^3(1.2-0.1z)\,dz=6.3")
    st.subheader("立体の重心")
    st.markdown("密度が一定でない立体の重心は, 密度の重みをつけた座標の平均で求める. 高さは")
    st.latex(r"\overline{z}=\frac1M\iiint_Dz\,\rho\,dxdydz=\frac{1}{6.3}\cdot 2\int_0^3(1.2z-0.1z^2)\,dz=\frac{9}{6.3}=\frac{10}{7}")
    st.markdown("となる(図の赤い点). $\\dfrac{10}{7}=1.428\\cdots$ は, 容器の高さの半分 $1.5$ より低い. 下のほうが重いからである.")
    st.subheader("回転のしにくさ")
    st.markdown("$z$ 軸のまわりに回る立体の, 回転のしにくさを表す量を**慣性モーメント**という. 軸からの距離の2乗を重みとして")
    st.latex(r"I=\iiint_D(x^2+y^2)\,\rho(x,\ y,\ z)\,dxdydz")
    st.markdown("で求められる. 例えば, 半径 $a$, 高さ $h$, 密度 $\\rho$ が一定の円柱では, $z$ で積分してから極座標を用いると")
    st.latex(r"I=\rho h\int_0^{2\pi}\left\{\int_0^ar^2\cdot r\,dr\right\}d\theta=\frac{\pi\rho ha^4}{2}=\frac12Ma^2\qquad(M=\pi a^2h\rho)")
    st.markdown("質量が同じでも, 軸から遠いところに質量が集まっているほど, 回しにくく, 止まりにくい. このように, 重積分は, 質量, 重心, 慣性モーメントなど, 場所によって変わる量の合計を求めるときに使われる.")
