"""数学IIIA 4章 1節 1. 微分方程式の意味, 2. 微分方程式の解, 3. 変数分離形, 4. 1階線形微分方程式, 5. 同次形

教科書と同じく, 独立変数を t, 従属変数(未知関数)を x とする。
"""
import numpy as np
import plotly.graph_objects as go
import streamlit as st

from common import C1, C2, C3, C4, GRAY, layout, show
from topics.int_basic import _dot, _line

PI = float(np.pi)
ANY = "$C$ は任意定数とする."


# ------------------------------------------------------------
# 図の部品: 方向の場と解曲線
# ------------------------------------------------------------
def field(F, tr, xr, asp, nt=21, nx=15):
    """dx/dt = F(t, x) の方向の場。asp: 図の縦横の長さの比(縦/横)"""
    T, X = [], []
    lt, lx = tr[1] - tr[0], xr[1] - xr[0]
    for t in np.linspace(tr[0] + lt / nt / 2, tr[1] - lt / nt / 2, nt):
        for x in np.linspace(xr[0] + lx / nx / 2, xr[1] - lx / nx / 2, nx):
            with np.errstate(all="ignore"):
                m = float(F(np.float64(t), np.float64(x)))
            if not np.isfinite(m):
                continue
            s = m * lt / lx * asp                            # 画面の上での傾き
            h = 0.32 / float(np.hypot(1, s))
            dt, dx = h * lt / nt, h * lt / nt * m
            T += [t - dt, t + dt, None]
            X += [x - dx, x + dx, None]
    return go.Scatter(x=T, y=X, mode="lines", line=dict(color="#b8c0c8", width=1.5), name="方向の場", showlegend=True, hoverinfo="skip")


def solve(F, t0, x0, tr, xr, n=1500):
    """点 (t0, x0) を通る解曲線(ルンゲ・クッタ法)。図の外へ出るか, 傾きが大きくなりすぎたら止める"""
    out = []
    pad = (xr[1] - xr[0]) * 0.3
    big = 25 * (xr[1] - xr[0]) / (tr[1] - tr[0])
    for end in (tr[0], tr[1]):
        h, t, x, P = (end - t0) / n, t0, x0, [(t0, x0)]
        if abs(h) < 1e-12:
            out.append(P)
            continue
        for _ in range(n):
            with np.errstate(all="ignore"):
                a = F(t, x)
                b = F(t + h / 2, x + h / 2 * a)
                c = F(t + h / 2, x + h / 2 * b)
                d = F(t + h, x + h * c)
                y = x + h / 6 * (a + 2 * b + 2 * c + d)
            if not np.isfinite(y) or abs(y - x) > pad or not xr[0] - pad <= y <= xr[1] + pad:
                break
            if abs(a) > big and a * F(t + h, y) < 0:          # 傾きが ∞ になる所を飛びこえた
                break
            t, x = t + h, float(y)
            P.append((t, x))
        out.append(P)
    P = out[0][::-1] + out[1][1:]
    return [p[0] for p in P], [p[1] for p in P]


def ode_figure(key, F, tr, xr, t0, x0, family=(), height=400):
    """方向の場の上に, 点 (t0, x0) を通る解曲線をかく。family: ほかの解曲線の通る点"""
    fig = go.Figure()
    fig.add_trace(field(F, tr, xr, 0.55))
    for i, (a, b) in enumerate(family):
        fig.add_trace(_line(*solve(F, a, b, tr, xr), "ほかの解曲線" if i == 0 else None, C3, 1.2))
    fig.add_trace(_line(*solve(F, t0, x0, tr, xr), "点を通る解曲線", C1, 3.5))
    fig.add_trace(_dot(t0, x0, "初期条件の点"))
    layout(fig, height=height, xlab="t", ylab="x", xrange=tr, yrange=xr)
    show(fig, key=key)


# ------------------------------------------------------------
# 1. 微分方程式の意味
# ------------------------------------------------------------
def _mn_def():
    st.subheader("微分方程式とは")
    st.markdown("$90$℃のお茶を, 室温 $20$℃の部屋に置く. 時刻 $t$ での温度を $x=x(t)$ とすると, 温度の下がる割合は, 室温との差 $x-20$ に比例するという. 比例定数を $k$ $(k>0)$ とすると, 温度の変化率 $\\dfrac{dx}{dt}$ について")
    st.latex(r"\frac{dx}{dt}=-k(x-20)")
    st.markdown("が成り立つ. 温度は下がっていくので, 右辺に $-$ がついている. このように, 未知の関数 $x$ とその導関数をふくむ等式を**微分方程式**という. 微分方程式にふくまれる導関数の最高次数を**階数**という. 上の式は1階微分方程式である.")
    st.markdown("| 微分方程式 | 階数 | 表すもの |\n|:-:|:-:|:-:|\n| $\\dfrac{dx}{dt}=\\lambda x$ | $1$ | 量に比例する増加・減少 |\n| $\\dfrac{d^2x}{dt^2}=-g$ | $2$ | 自由落下($g$ は重力加速度) |\n| $\\dfrac{d^2x}{dt^2}=-\\omega^2x$ | $2$ | ばねの振動 |")
    st.caption("dx/dt の2乗があっても, 2階ではない. 階数は「何回微分したか」で決まる.")


def _mn_cool():
    st.subheader("解と解曲線")
    st.markdown("微分方程式を満たす関数を**解**といい, 解のグラフを**解曲線**という. 上の微分方程式の解は, $C$ を定数として")
    st.latex(r"x=20+Ce^{-kt}")
    st.markdown("である. 実際, 左辺は $\\dfrac{dx}{dt}=-kCe^{-kt}$, 右辺は $-k(x-20)=-kCe^{-kt}$ となり, 一致する. $C$ の値を1つ決めるごとに, 解曲線が1つ決まる.")
    c1, c2 = st.columns(2)
    with c1:
        x0 = st.slider("最初の温度 $x(0)$", 0, 100, 90, 5, key="mn_x0")
    with c2:
        k = st.slider("比例定数 $k$", 0.05, 0.5, 0.15, 0.05, key="mn_k")
    t = np.linspace(0, 30, 300)
    fig = go.Figure()
    fig.add_trace(field(lambda t, x: -k * (x - 20), (0, 30), (0, 100), 0.55))
    for i, c in enumerate((0, 40, 60, 80, 100)):
        fig.add_trace(_line(t, 20 + (c - 20) * np.exp(-k * t), "ほかの解曲線" if i == 0 else None, C3, 1.2))
    fig.add_trace(_line(t, 20 + (x0 - 20) * np.exp(-k * t), "x(0) を決めた解曲線", C1, 3.5))
    fig.add_trace(_line([0, 30], [20, 20], "室温", C4, 1.5, "dash"))
    layout(fig, height=400, xlab="t", ylab="x", xrange=(0, 30), yrange=(0, 100))
    show(fig, key="mn_fig")
    st.markdown(f"$C=x(0)-20={x0 - 20}$, $t=10$ のときの温度は ${20 + (x0 - 20) * float(np.exp(-10 * k)):.1f}$℃.")
    st.caption("灰色の短い線は, その点での傾き dx/dt を表す(方向の場). 解曲線は, どの点でもこの線に接している.")


def _mn_make():
    st.subheader("解曲線から微分方程式を作る")
    st.markdown("定数 $C$ をふくむ曲線の集まりが与えられたとき, $x$ と $\\dfrac{dx}{dt}$ の式から $C$ を**消去する**と, それらを解曲線とする微分方程式が得られる.")
    with st.container(border=True):
        st.markdown("**例1** 曲線 $x=Ct^3$ ($C$ は $0$ でない定数). $\\dfrac{dx}{dt}=3Ct^2$ に $C=\\dfrac{x}{t^3}$ を代入して")
        st.latex(r"\frac{dx}{dt}=3\cdot\frac{x}{t^3}\cdot t^2\quad\text{すなわち}\quad\frac{dx}{dt}=\frac{3x}{t}")


def _mn_practice():
    st.subheader("練習問題")
    st.markdown(
        "**問1** 次の微分方程式の階数を答えよ. (1) $\\dfrac{d^2x}{dt^2}+3\\dfrac{dx}{dt}+x=0$　(2) $\\left(\\dfrac{dx}{dt}\\right)^2=x+t$\n\n"
        "**問2** $C$ を $0$ でない定数とするとき, 次の曲線が解曲線となる微分方程式を作れ. (1) $x=Ce^{-t^2}$　(2) $x=\\dfrac{C}{t^2}$\n\n"
        "**問3** 池の水にふくまれる物質の量 $x$ は, 毎日 $5$ g ずつ流れこみ, その時点の量に比例する割合(比例定数 $k>0$)で流れ出ていく. 時刻 $t$ (日)における $x$ (g)の微分方程式を作れ.")
    if st.toggle("解答・解説を表示", key="pr_mn"):
        st.markdown(
            "**答1** (1) $2$ 階. (2) $1$ 階(2乗しているが, 導関数は第1次だけである).\n\n"
            "**答2** (1) $\\dfrac{dx}{dt}=-2tCe^{-t^2}=-2tx$. (2) $\\dfrac{dx}{dt}=-\\dfrac{2C}{t^3}$ に $C=t^2x$ を代入して $\\dfrac{dx}{dt}=-\\dfrac{2x}{t}$.\n\n"
            "**答3** (変化率)=(入る割合)−(出る割合) なので $\\dfrac{dx}{dt}=5-kx$.")


def tab_meaning():
    _mn_def()
    _mn_cool()
    _mn_make()
    _mn_practice()


# ------------------------------------------------------------
# 2. 微分方程式の解
# ------------------------------------------------------------
def _sl_general():
    st.subheader("一般解と特殊解")
    st.markdown("1階微分方程式の解で, **1個の任意定数をふくむ**ものを**一般解**という. 一般解の任意定数に特別な値を代入して得られる解を**特殊解**という.")
    st.markdown("「$t=0$ のとき $x=3$」のように, 特定の $t$ の値に対する $x$ の値を決める条件を**初期条件**という. 初期条件を満たす特殊解は, 一般解に代入して任意定数を決めれば求められる.")
    with st.container(border=True):
        st.markdown("**例1** $\\dfrac{dx}{dt}=x-t$ について, $x=t+1+Ce^t$ ($C$ は任意定数)が一般解であることを確かめる.")
        st.latex(r"\text{左辺}=\frac{dx}{dt}=1+Ce^t,\qquad\text{右辺}=x-t=1+Ce^t")
        st.markdown("左辺と右辺が一致し, 1個の任意定数をふくむので, 一般解である. 初期条件「$t=0$ のとき $x=3$」を代入すると $3=1+C$, $C=2$. よって, 特殊解は $x=t+1+2e^t$.")


def _sl_figure():
    st.subheader("初期条件で解曲線を選ぶ")
    c1, c2 = st.columns(2)
    with c1:
        t0 = st.slider("$t_0$", -2.0, 2.0, 0.0, 0.25, key="sl_t0")
    with c2:
        x0 = st.slider("$x_0$", -3.0, 4.0, 2.0, 0.25, key="sl_x0")
    ode_figure("sl_fig", lambda t, x: x - t, (-3, 3), (-4, 5), t0, x0, [(0, c) for c in (-1, 0, 0.5, 1, 1.5, 3)])
    C = (x0 - t0 - 1) * float(np.exp(-t0))
    st.markdown(f"$\\dfrac{{dx}}{{dt}}=x-t$ で「$t={t0:g}$ のとき $x={x0:g}$」を満たす特殊解は, $C=(x_0-t_0-1)e^{{-t_0}}={C + 0.0:.3f}$ の $x=t+1+Ce^t$.")
    st.caption("平面上の点を1つ決めると, そこを通る解曲線がただ1つ決まる. 解曲線どうしは交わらない.")


def _sl_singular():
    st.subheader("特異解")
    st.markdown("一般解の任意定数に, **どんな値を代入しても得られない解**が存在することがある. このような解を**特異解**という.")
    with st.container(border=True):
        st.markdown("**例2** $\\left(\\dfrac{dx}{dt}\\right)^2-t\\dfrac{dx}{dt}+x=0$ の一般解は, 直線の集まり $x=Ct-C^2$ である. 一方, 放物線 $x=\\dfrac{t^2}{4}$ も, $\\dfrac{dx}{dt}=\\dfrac t2$ を代入すると $\\dfrac{t^2}{4}-\\dfrac{t^2}{2}+\\dfrac{t^2}{4}=0$ となるので解である. これは $C$ にどんな定数を代入しても得られない特異解である.")
    c = st.slider("$C$", -2.0, 2.0, 1.0, 0.1, key="sl_C")
    t = np.linspace(-4, 4, 200)
    fig = go.Figure()
    for i, q in enumerate(np.linspace(-2, 2, 17)):
        fig.add_trace(_line(t, q * t - q * q, "一般解の直線" if i == 0 else None, GRAY, 1))
    fig.add_trace(_line(t, t * t / 4, "特異解 x = t²/4", C2, 3.5))
    fig.add_trace(_line(t, c * t - c * c, f"C = {c:.1f} の直線", C1, 3))
    fig.add_trace(_dot(2 * c, c * c, "接点", C4))
    layout(fig, height=380, xlab="t", ylab="x", xrange=(-4, 4), yrange=(-4, 4))
    show(fig, key="sl_fig2")
    st.caption("一般解の直線は, どれも放物線に接している.")


def _sl_practice():
    st.subheader("練習問題")
    st.markdown(
        "**問1** 微分方程式 $\\dfrac{dx}{dt}=2x+e^{3t}$ について, 次の問いに答えよ.\n\n"
        "(1) $x=e^{3t}+Ce^{2t}$ ($C$ は任意定数)は一般解であることを示せ.　(2) 初期条件「$t=0$ のとき $x=5$」を満たす特殊解を求めよ.\n\n"
        "**問2** $x=\\dfrac{t^2}{4}+\\dfrac{C}{t^2}$ ($C$ は任意定数)は, $t\\dfrac{dx}{dt}+2x=t^2$ の一般解であることを示し, 「$t=2$ のとき $x=0$」を満たす特殊解を求めよ.")
    if st.toggle("解答・解説を表示", key="pr_sl"):
        st.markdown(
            "**答1** (1) 左辺 $=3e^{3t}+2Ce^{2t}$, 右辺 $=2(e^{3t}+Ce^{2t})+e^{3t}=3e^{3t}+2Ce^{2t}$. 一致し, 任意定数を1個ふくむので一般解である. (2) $5=1+C$ より $C=4$. $x=e^{3t}+4e^{2t}$.\n\n"
            "**答2** $\\dfrac{dx}{dt}=\\dfrac t2-\\dfrac{2C}{t^3}$ より, 左辺 $=\\dfrac{t^2}{2}-\\dfrac{2C}{t^2}+\\dfrac{t^2}{2}+\\dfrac{2C}{t^2}=t^2$. $0=1+\\dfrac C4$ より $C=-4$. $x=\\dfrac{t^2}{4}-\\dfrac{4}{t^2}$.")


def tab_solution():
    _sl_general()
    _sl_figure()
    _sl_singular()
    _sl_practice()


# ------------------------------------------------------------
# 3. 変数分離形
# ------------------------------------------------------------
# 名前 → (F, t の範囲, x の範囲, 最初の点, 一般解)
SEP = {
    "$\\dfrac{dx}{dt}=x\\cos t$": (lambda t, x: x * np.cos(t), (-6.0, 6.0), (-5.0, 5.0), (0.0, 1.0), r"x=Ce^{\sin t}"),
    "$\\dfrac{dx}{dt}=-\\dfrac tx$": (lambda t, x: -t / x if x != 0 else np.nan, (-4.0, 4.0), (-3.0, 3.0), (0.0, 2.0), r"t^2+x^2=C"),
    "$\\dfrac{dx}{dt}=x(1-x)$": (lambda t, x: x * (1 - x), (-4.0, 6.0), (-0.5, 1.8), (0.0, 0.2), r"\frac{x}{1-x}=Ce^t"),
}


def _sp_method():
    st.subheader("変数分離形の解き方")
    st.markdown("$\\dfrac{dx}{dt}=f(t)g(x)$ のように, 右辺が $t$ の関数と $x$ の関数の**積**に分けられる微分方程式を**変数分離形**という. $g(x)\\neq 0$ のとき, 両辺を $g(x)$ で割って $t$ で積分する.")
    st.latex(r"\frac{1}{g(x)}\frac{dx}{dt}=f(t)\quad\Longrightarrow\quad\int\frac{1}{g(x)}\,dx=\int f(t)\,dt")
    st.markdown("左辺には, 置換積分の公式を使っている. これで, 左辺は $x$ だけ, 右辺は $t$ だけの**積分**になる.")
    with st.container(border=True):
        st.markdown("**例1** $\\dfrac{dx}{dt}=x\\cos t$. $x\\neq 0$ のとき, 両辺を $x$ で割って積分すると")
        st.latex(r"""\begin{aligned}
&\int\frac1x\,dx=\int\cos t\,dt\\
&\log|x|=\sin t+c\quad(c\ \text{は任意定数})\\
&x=\pm e^{\sin t+c}=\pm e^c\cdot e^{\sin t}
\end{aligned}""")
        st.markdown("$C=\\pm e^c$ とおくと $x=Ce^{\\sin t}$ ($C\\neq 0$). また, $C=0$ とした $x=0$ も解なので, 一般解は $x=Ce^{\\sin t}$ ($C$ は任意定数).")
    st.info("$\\log|x|=\\cdots+c$ から $x=Ce^{\\cdots}$ への変形はよく使う. 積分定数は, **指数関数にかける定数**に変わる. $x=e^{\\cdots}+C$ ではない.")
    with st.container(border=True):
        st.markdown("**例2** $\\dfrac{dx}{dt}=-\\dfrac tx$. 両辺に $x$ をかけて積分すると")
        st.latex(r"\int x\,dx=-\int t\,dt,\qquad\frac12x^2=-\frac12t^2+c")
        st.markdown("$C=2c$ とおくと, 一般解は $t^2+x^2=C$. 解曲線は, 原点を中心とする円(の上半分, 下半分)である. このように, $x$ について解かない形で答えてもよい.")


def _sp_figure():
    st.subheader("方向の場と解曲線")
    name = st.radio("微分方程式", list(SEP), horizontal=True, key="sp_f")
    F, tr, xr, (a, b), sol = SEP[name]
    c1, c2 = st.columns(2)
    with c1:
        t0 = st.slider("$t_0$", tr[0] / 2, tr[1] / 2, a, 0.25, key=f"sp_t0_{name}")
    with c2:
        x0 = st.slider("$x_0$", xr[0], xr[1], b, 0.1, key=f"sp_x0_{name}")
    ode_figure("sp_fig", F, tr, xr, t0, x0)
    st.latex(r"\text{一般解}\quad " + sol)
    st.caption("3番目は, 増え方がやがて頭打ちになる現象(生物の個体数など)を表す. x = 0 と x = 1 は, 時間がたっても変わらない解である.")


def _sp_practice():
    st.subheader("練習問題")
    st.markdown(
        ANY + "\n\n"
        "**問1** 次の微分方程式の一般解を求めよ.\n\n"
        "(1) $\\dfrac{dx}{dt}=-\\dfrac{4x}{t}$　(2) $\\dfrac{dx}{dt}=2t(1+x^2)$　(3) $\\dfrac{dx}{dt}=x(1-x)$\n\n"
        "**問2** ( )内の初期条件を満たす解を求めよ.\n\n"
        "(1) $\\dfrac{dx}{dt}=x^2$ ($t=0$ のとき $x=1$)　(2) $\\dfrac{dx}{dt}=e^{2t-x}$ ($t=0$ のとき $x=0$)")
    if st.toggle("解答・解説を表示", key="pr_sp"):
        st.markdown(
            "**答1** (1) $\\displaystyle\\int\\dfrac{dx}{x}=-\\int\\dfrac4t\\,dt$, $\\log|x|=-4\\log|t|+c$ より $x=\\dfrac{C}{t^4}$. (2) $\\displaystyle\\int\\dfrac{dx}{1+x^2}=\\int 2t\\,dt$, $\\tan^{-1}x=t^2+C$ より $x=\\tan(t^2+C)$. "
            "(3) $\\dfrac{1}{x(1-x)}=\\dfrac1x+\\dfrac{1}{1-x}$ より $\\log\\left|\\dfrac{x}{1-x}\\right|=t+c$, $\\dfrac{x}{1-x}=Ce^t$. よって $x=\\dfrac{Ce^t}{1+Ce^t}$ (ほかに $x=1$ も解である).\n\n"
            "**答2** (1) $-\\dfrac1x=t+c$, $t=0$, $x=1$ より $c=-1$. $x=\\dfrac{1}{1-t}$. (2) $\\displaystyle\\int e^x\\,dx=\\int e^{2t}\\,dt$, $e^x=\\dfrac12e^{2t}+c$, $c=\\dfrac12$. $x=\\log\\dfrac{e^{2t}+1}{2}$.")


def tab_separable():
    _sp_method()
    _sp_figure()
    _sp_practice()


# ------------------------------------------------------------
# 4. 1階線形微分方程式
# ------------------------------------------------------------
def _ln_method():
    st.subheader("1階線形微分方程式と定数変化法")
    st.markdown("$p(t)$, $q(t)$ を $t$ の関数とするとき")
    st.latex(r"\frac{dx}{dt}+p(t)x=q(t)")
    st.markdown("の形の微分方程式を**1階線形微分方程式**という. $q(t)=0$ のとき**斉次**, そうでないとき**非斉次**という. 斉次の場合は変数分離形なので解ける. 非斉次の場合は, 次の手順で一般解を求める(**定数変化法**).")
    st.markdown("1. 右辺を $0$ にした斉次の微分方程式の一般解を求める.\n2. その一般解の任意定数 $C$ を, $t$ の関数 $u$ におきかえ, もとの微分方程式に代入して $u$ を求める.")
    with st.container(border=True):
        st.markdown("**例1** $\\dfrac{dx}{dt}+\\dfrac xt=4t^2$")
        st.markdown("(i) $\\dfrac{dx}{dt}+\\dfrac xt=0$ の一般解は, 変数分離形として解いて $x=\\dfrac Ct$.")
        st.markdown("(ii) $x=\\dfrac ut$ ($u$ は $t$ の関数)とおくと $\\dfrac{dx}{dt}=\\dfrac1t\\dfrac{du}{dt}-\\dfrac{u}{t^2}$. もとの式に代入すると")
        st.latex(r"\frac1t\frac{du}{dt}-\frac{u}{t^2}+\frac1t\cdot\frac ut=4t^2\quad\text{より}\quad\frac{du}{dt}=4t^3")
        st.markdown("よって $u=t^4+C$ となり, 一般解は $x=\\dfrac{t^4+C}{t}=t^3+\\dfrac Ct$ ($C$ は任意定数).")
    st.warning("(ii) の代入では, $u$ のついた項が**必ず打ち消し合う**. 残ったときは, (i) の解か微分の計算がまちがっている.")
    with st.container(border=True):
        st.markdown("**例2** $\\dfrac{dx}{dt}+3x=2te^{-3t}$. 斉次の一般解は $x=Ce^{-3t}$. $x=ue^{-3t}$ とおいて代入すると $\\dfrac{du}{dt}e^{-3t}=2te^{-3t}$, $\\dfrac{du}{dt}=2t$. よって $u=t^2+C$ で, 一般解は $x=(t^2+C)e^{-3t}$.")
    st.caption("一般解は (非斉次の特殊解の1つ) + (斉次の一般解) の形になる. 例1では t³ と C/t である.")


def _ln_circuit():
    st.subheader("応用: 抵抗とコンデンサーの回路")
    st.markdown("抵抗 $R$ とコンデンサー $C$ を直列につなぎ, $t=0$ に電源 $e(t)$ のスイッチを入れる. コンデンサーにかかる電圧 $v$ は, $k=\\dfrac{1}{RC}$ とおくと, 1階線形微分方程式")
    st.latex(r"\frac{dv}{dt}+kv=k\,e(t),\qquad v(0)=0")
    st.markdown("を満たす. 電源が一定の電圧 $E$ のときの解は $v=E(1-e^{-kt})$, 電源が $E\\cos\\omega t$ のときの解は")
    st.latex(r"v=\frac{Ek}{k^2+\omega^2}\left(k\cos\omega t+\omega\sin\omega t-ke^{-kt}\right)")
    mode = st.radio("電源", ["一定の電圧", "$\\cos\\omega t$"], horizontal=True, key="l1_m")
    c1, c2 = st.columns(2)
    with c1:
        k = st.slider("$k=\\dfrac{1}{RC}$", 0.2, 3.0, 1.0, 0.1, key="l1_k")
    with c2:
        w = st.slider("角周波数 $\\omega$", 0.5, 8.0, 2.0, 0.5, key="l1_w")
    t = np.linspace(0, 10, 800)
    if mode.startswith("一定"):
        e, v = np.ones_like(t), 1 - np.exp(-k * t)
    else:
        e, v = np.cos(w * t), k / (k * k + w * w) * (k * np.cos(w * t) + w * np.sin(w * t) - k * np.exp(-k * t))
    fig = go.Figure()
    fig.add_trace(_line(t, e, "電源 e(t)", GRAY, 1.5, "dash"))
    fig.add_trace(_line(t, v, "コンデンサーの電圧 v", C1, 3))
    layout(fig, height=340, xlab="t", ylab="電圧(E = 1)", yrange=(-1.15, 1.15))
    show(fig, key="l1_fig")
    if mode.startswith("一定"):
        st.markdown(f"$t=\\dfrac1k={1 / k:.2f}$ のとき, 電圧は最終の値 $E$ の $1-e^{{-1}}\\fallingdotseq 63$ %になる.")
    else:
        st.markdown(f"しばらくたつと $e^{{-kt}}$ の項は消え, 振幅は $\\dfrac{{k}}{{\\sqrt{{k^2+\\omega^2}}}}E={k / float(np.hypot(k, w)):.3f}E$ になる.")
        st.caption("ω を大きくすると振幅が小さくなる. この回路は, 高い周波数を通しにくい(低域通過フィルタ).")


def _ln_practice():
    st.subheader("練習問題")
    st.markdown(
        ANY + "\n\n"
        "**問1** 次の微分方程式の一般解を求めよ. (1) $\\dfrac{dx}{dt}-x=2e^{3t}$　(2) $\\dfrac{dx}{dt}+x\\cos t=\\cos t$\n\n"
        "**問2** $\\dfrac{dx}{dt}+\\dfrac{2x}{t}=5t^2$ の, 「$t=1$ のとき $x=3$」を満たす解を求めよ.\n\n"
        "**問3** 水 $100$ L の入ったタンクに, $1$ L あたり $2$ g の塩をふくむ食塩水を毎分 $5$ L の割合で入れ, よくかき混ぜながら毎分 $5$ L の割合で流し出す. $t$ 分後にふくまれる塩の量 $x$ (g)を求めよ. ただし, 最初は塩をふくまない.")
    if st.toggle("解答・解説を表示", key="pr_ln1"):
        st.markdown(
            "**答1** (1) 斉次の一般解は $x=Ce^t$. $x=ue^t$ とおくと $\\dfrac{du}{dt}=2e^{2t}$, $u=e^{2t}+C$. $x=e^{3t}+Ce^t$. (2) 斉次の一般解は $x=Ce^{-\\sin t}$. $\\dfrac{du}{dt}=e^{\\sin t}\\cos t$, $u=e^{\\sin t}+C$. $x=1+Ce^{-\\sin t}$.\n\n"
            "**答2** 斉次の一般解は $x=\\dfrac{C}{t^2}$. $\\dfrac{du}{dt}=5t^4$, $u=t^5+C$ より $x=t^3+\\dfrac{C}{t^2}$. $3=1+C$ より $C=2$. $x=t^3+\\dfrac{2}{t^2}$.\n\n"
            "**答3** 入る割合は毎分 $10$ g, 出る割合は毎分 $5\\cdot\\dfrac{x}{100}=\\dfrac{x}{20}$ g なので $\\dfrac{dx}{dt}+\\dfrac{x}{20}=10$. 一般解は $x=200+Ce^{-\\frac{t}{20}}$. $x(0)=0$ より $x=200\\left(1-e^{-\\frac{t}{20}}\\right)$.")


def tab_linear():
    _ln_method()
    _ln_circuit()
    _ln_practice()


# ------------------------------------------------------------
# 5. 同次形
# ------------------------------------------------------------
HOM = {
    "$\\dfrac{dx}{dt}=\\dfrac{t+2x}{t}$": (lambda t, x: (t + 2 * x) / t if t != 0 else np.nan, (1.0, 1.0), r"x=Ct^2-t"),
    "$\\dfrac{dx}{dt}=\\dfrac{t^2+3x^2}{2tx}$": (lambda t, x: (t * t + 3 * x * x) / (2 * t * x) if t * x != 0 else np.nan, (1.0, 1.0), r"t^2+x^2=Ct^3"),
}


def _hm_method():
    st.subheader("同次形の解き方")
    st.markdown("右辺が $\\dfrac xt$ だけの式で表される微分方程式")
    st.latex(r"\frac{dx}{dt}=f\left(\frac xt\right)")
    st.markdown("を**同次形**という. 分数式の分母と分子のどの項も, $t$ と $x$ について同じ次数ならば, この形に直せる. $u=\\dfrac xt$ とおくと, $x=tu$ で, $u$ は $t$ の関数なので")
    st.latex(r"\frac{dx}{dt}=u+t\frac{du}{dt}")
    st.markdown("これを代入すると $t\\dfrac{du}{dt}=f(u)-u$ となり, $u$ についての**変数分離形**になる.")
    with st.container(border=True):
        st.markdown("**例1** $\\dfrac{dx}{dt}=\\dfrac{t+2x}{t}=1+2\\cdot\\dfrac xt$. $u=\\dfrac xt$ とおくと $u+t\\dfrac{du}{dt}=1+2u$ より")
        st.latex(r"""\begin{aligned}
&t\frac{du}{dt}=1+u,\qquad\int\frac{du}{1+u}=\int\frac{dt}{t}\\
&\log|1+u|=\log|t|+c,\qquad 1+u=Ct
\end{aligned}""")
        st.markdown("$u=\\dfrac xt$ にもどして $1+\\dfrac xt=Ct$. 一般解は $x=Ct^2-t$ ($C$ は任意定数).")
    with st.container(border=True):
        st.markdown("**例2** $\\dfrac{dx}{dt}=\\dfrac{t^2+3x^2}{2tx}$. 分母と分子を $t^2$ で割ると $\\dfrac{1+3u^2}{2u}$ なので")
        st.latex(r"""\begin{aligned}
&t\frac{du}{dt}=\frac{1+3u^2}{2u}-u=\frac{1+u^2}{2u},\qquad\int\frac{2u}{1+u^2}\,du=\int\frac{dt}{t}\\
&\log(1+u^2)=\log|t|+c,\qquad 1+u^2=Ct
\end{aligned}""")
        st.markdown("$u=\\dfrac xt$ にもどして $t^2$ をかけると, 一般解は $t^2+x^2=Ct^3$.")
    st.warning("$\\dfrac{dx}{dt}$ を $\\dfrac{du}{dt}$ とおきかえてはいけない. $x=tu$ は積なので, $u+t\\dfrac{du}{dt}$ になる. 最後に $u$ を $\\dfrac xt$ にもどすのも忘れないこと.")


def _hm_figure():
    st.subheader("同次形の方向の場")
    name = st.radio("微分方程式", list(HOM), horizontal=True, key="hm_f")
    F, (a, b), sol = HOM[name]
    c1, c2 = st.columns(2)
    with c1:
        t0 = st.slider("$t_0$", 0.25, 3.0, a, 0.25, key="hm_t0")
    with c2:
        x0 = st.slider("$x_0$", -2.9, 2.9, b, 0.2, key="hm_x0")
    tr, xr = (0.05, 4.0), (-3.0, 3.0)
    fig = go.Figure()
    fig.add_trace(field(F, tr, xr, 0.55))
    fig.add_trace(_line([0, 4], [0, 4 * x0 / t0], "原点を通る直線", C4, 1.5, "dash"))
    for i, s in enumerate((0.5, 1.5, 2.0)):                  # 原点を中心に拡大・縮小した解曲線
        T, X = solve(F, t0 * s, x0 * s, tr, xr)
        fig.add_trace(_line(T, X, "拡大・縮小した解曲線" if i == 0 else None, C3, 1.5))
    fig.add_trace(_line(*solve(F, t0, x0, tr, xr), "点を通る解曲線", C1, 3.5))
    fig.add_trace(_dot(t0, x0, "初期条件の点"))
    layout(fig, height=400, xlab="t", ylab="x", xrange=(0, 4), yrange=xr)
    show(fig, key="hm_fig")
    st.latex(r"\text{一般解}\quad " + sol)
    st.caption("原点を通る1本の直線の上では x/t が一定なので, 傾きもすべて同じである. そのため, 解曲線を原点を中心に拡大・縮小すると, また解曲線になる.")


def _hm_practice():
    st.subheader("練習問題")
    st.markdown(
        "**問1** 次の微分方程式の一般解を求めよ. " + ANY + "\n\n"
        "(1) $\\dfrac{dx}{dt}=\\dfrac{3x-4t}{t}$　(2) $\\dfrac{dx}{dt}=\\dfrac{x^2+t^2}{2tx}$\n\n"
        "**問2** ( )内の初期条件を満たす解を求めよ.\n\n"
        "(1) $\\dfrac{dx}{dt}=\\dfrac xt+\\left(\\dfrac xt\\right)^2$ ($t=1$ のとき $x=1$)　(2) $t\\dfrac{dx}{dt}=x+t\\cos^2\\dfrac xt$ ($t=1$ のとき $x=0$)")
    if st.toggle("解答・解説を表示", key="pr_hm"):
        st.markdown(
            "$u=\\dfrac xt$ とおく.\n\n"
            "**答1** (1) $t\\dfrac{du}{dt}=2u-4$, $\\displaystyle\\int\\dfrac{du}{u-2}=\\int\\dfrac2t\\,dt$, $u-2=Ct^2$. $x=Ct^3+2t$. (2) $t\\dfrac{du}{dt}=\\dfrac{u^2+1}{2u}-u=\\dfrac{1-u^2}{2u}$, $\\displaystyle\\int\\dfrac{2u}{u^2-1}\\,du=-\\int\\dfrac{dt}{t}$, $u^2-1=\\dfrac Ct$. $x^2-t^2=Ct$.\n\n"
            "**答2** (1) $t\\dfrac{du}{dt}=u^2$, $-\\dfrac1u=\\log|t|+c$. $t=1$, $u=1$ より $c=-1$. $u=\\dfrac{1}{1-\\log t}$ なので $x=\\dfrac{t}{1-\\log t}$. "
            "(2) $t\\dfrac{du}{dt}=\\cos^2u$, $\\tan u=\\log|t|+c$. $t=1$, $u=0$ より $c=0$. $x=t\\tan^{-1}(\\log t)$.")


def tab_homogeneous():
    _hm_method()
    _hm_figure()
    _hm_practice()
