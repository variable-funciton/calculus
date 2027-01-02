"""数学IIA の物理への応用: 波の重ね合わせ(1章1節), 位置エネルギーと力(2章2節), 仕事と位置エネルギー(4章2節), 気体のする仕事(4章2節)"""
import numpy as np
import plotly.graph_objects as go
import streamlit as st

from common import C1, C2, C3, C4, layout, show
from topics.int_basic import _dot, _line
from topics.practice import answer

PI = float(np.pi)
REF = "物理の用語や法則は, 参考文献のページの「物理の教科書」でくわしく学べる."


def rect(x0, x1, y):
    """高さ y の長方形の頂点"""
    return dict(x=[x0, x0, x1, x1], y=[0, y, y, 0])


# ------------------------------------------------------------
# 波の重ね合わせ
# ------------------------------------------------------------
def _wv_form():
    st.subheader("正弦波の式")
    st.markdown("$x$ 軸の正の向きに速さ $v$ で進む波を考える. 原点での変位が $A\\sin\\omega t$ であるとき, 位置 $x$ には時間 $\\dfrac xv$ だけ遅れて同じ動きが伝わる. よって, 時刻 $t$, 位置 $x$ での変位は")
    st.latex(r"y=A\sin\omega\left(t-\frac xv\right)=A\sin(\omega t-kx)\qquad\left(k=\frac\omega v\right)")
    st.markdown("$A$ を**振幅**, $\\omega$ を**角振動数**, $k$ を**波数**という. 1秒間の振動の回数は $f=\\dfrac{\\omega}{2\\pi}$ (**振動数**, 単位は Hz), 波長は $\\lambda=\\dfrac{2\\pi}{k}$ である. 負の向きに進む波では, $-kx$ が $+kx$ になる.")
    st.markdown("2つの波が出会うと, 変位は**たし算**になる(**重ね合わせの原理**). このとき, 三角関数の和を積に直す公式が役に立つ.")
    st.latex(r"\sin\alpha+\sin\beta=2\sin\frac{\alpha+\beta}{2}\cos\frac{\alpha-\beta}{2}")


def _wv_beat():
    st.subheader("うなり")
    st.markdown("振動数が少しだけ違う2つの音 $\\sin 2\\pi f_1t$ と $\\sin 2\\pi f_2t$ が重なると")
    st.latex(r"\sin 2\pi f_1t+\sin 2\pi f_2t=2\cos\{\pi(f_2-f_1)t\}\,\sin\{\pi(f_1+f_2)t\}")
    st.markdown("となる. $\\sin$ の部分は速い振動, $2\\cos$ の部分はゆっくり変わる振幅である. 音が大きくなったり小さくなったりして聞こえる. これを**うなり**という. 振幅の大きさ $|2\\cos\\{\\pi(f_2-f_1)t\\}|$ が最大になるのは1秒間に $|f_2-f_1|$ 回なので, うなりの回数は $|f_2-f_1|$ である.")
    c1, c2 = st.columns(2)
    with c1:
        f1 = st.slider("$f_1$", 8.0, 20.0, 12.0, 0.5, key="phw_f1")
    with c2:
        d = st.slider("$f_2-f_1$", 0.0, 4.0, 1.0, 0.5, key="phw_d")
    t = np.linspace(0, 3, 3000)
    e = 2 * np.cos(PI * d * t)
    fig = go.Figure()
    fig.add_trace(_line(t, np.sin(2 * PI * f1 * t) + np.sin(2 * PI * (f1 + d) * t), "合成した波", C1, 1.2))
    fig.add_trace(_line(t, np.abs(e), "振幅", C2, 2.5, "dash"))
    fig.add_trace(_line(t, -np.abs(e), None, C2, 2.5, "dash"))
    layout(fig, height=320, xlab="t (秒)", ylab="変位", xrange=(0, 3), yrange=(-2.4, 2.4))
    show(fig, key="phw_fig1")
    st.markdown(f"うなりは1秒間に ${d:g}$ 回." if d else "振動数が等しいので, うなりは起こらない. 振幅が2倍の波になる.")
    st.caption("実際の音の振動数は数百 Hz なので, 速い振動は1つ1つ見分けられない. 耳に聞こえるのは, 赤い線の音の強弱である.")


def _wv_stand():
    st.subheader("定常波")
    st.markdown("同じ振幅, 同じ速さの波が, **反対向き**に進みながら重なると")
    st.latex(r"A\sin(\omega t-kx)+A\sin(\omega t+kx)=2A\cos kx\,\sin\omega t")
    st.markdown("となる. $x$ の式と $t$ の式の**積**になるので, 波形は左右に進まず, その場で振動する. これを**定常波**という. $\\cos kx=0$ の点はまったく動かない(**節**). $|\\cos kx|=1$ の点は最も大きく振動する(**腹**).")
    w = st.slider("時刻 ($\\omega t$, 度)", 0, 360, 60, 10, key="phw_t")
    p = float(np.radians(w))
    x = np.linspace(0, 4 * PI, 500)
    fig = go.Figure()
    fig.add_trace(_line(x, np.sin(p - x), "右へ進む波", C3, 1.5, "dash"))
    fig.add_trace(_line(x, np.sin(p + x), "左へ進む波", C4, 1.5, "dash"))
    fig.add_trace(_line(x, 2 * np.cos(x) * np.sin(p), "合成した波", C1, 3.5))
    n = (np.arange(4) + 0.5) * PI
    fig.add_trace(go.Scatter(x=n, y=0 * n, mode="markers", marker=dict(color=C2, size=9), name="節", showlegend=True))
    layout(fig, height=340, xlab="kx", ylab="y / A", xrange=(0, 4 * PI), yrange=(-2.4, 2.4))
    show(fig, key="phw_fig2")
    st.caption("時刻を変えても, 赤い点(節)は動かない. 隣り合う節の間隔は, もとの波の波長の半分である.")


def _wv_practice():
    st.subheader("練習問題")
    st.markdown(
        "**問1** $y=0.3\\sin(50\\pi t-4\\pi x)$ ($x,\\ y$ の単位は m, $t$ の単位は秒)で表される波の, 振動数 $f$, 波長 $\\lambda$, 速さ $v$ を求めよ.\n\n"
        "**問2** 振動数 $442$ Hz の音さと, 振動数のわからない音さを同時に鳴らすと, $4$ 秒間に $6$ 回のうなりが聞こえた. わからないほうの振動数として考えられる値をすべて求めよ.\n\n"
        "**問3** $\\cos\\alpha-\\cos\\beta=-2\\sin\\dfrac{\\alpha+\\beta}{2}\\sin\\dfrac{\\alpha-\\beta}{2}$ を用いて, $\\cos(\\omega t-kx)-\\cos(\\omega t+kx)$ を積に直し, 節の位置を求めよ.")
    if answer("pr_phw"):
        st.markdown(
            "**答1** $2\\pi f=50\\pi$ より $f=25$ (Hz). $\\dfrac{2\\pi}{\\lambda}=4\\pi$ より $\\lambda=0.5$ (m). $v=f\\lambda=12.5$ (m/s).\n\n"
            "**答2** 1秒間のうなりは $\\dfrac64=1.5$ 回なので, $442\\pm 1.5$ より $440.5$ Hz または $443.5$ Hz.\n\n"
            "**答3** $-2\\sin\\omega t\\sin(-kx)=2\\sin kx\\sin\\omega t$. 節は $\\sin kx=0$ より $x=\\dfrac{n\\pi}{k}$ ($n$ は整数).")


def tab_wave():
    _wv_form()
    _wv_beat()
    _wv_stand()
    _wv_practice()
    st.caption(REF)


# ------------------------------------------------------------
# 位置エネルギーと力
# ------------------------------------------------------------
# 名前 → (U, F, x の範囲, 縦の範囲, 説明)
UF = {
    "ばね $U=\\dfrac12x^2$": (lambda x: x * x / 2, lambda x: -x, (-3.0, 3.0), (-3.5, 5), "$x=0$ だけでつりあう. ずれると, もどす向きの力がはたらくので安定である."),
    "2つの谷 $U=\\dfrac{x^4}{4}-\\dfrac{x^2}{2}$": (lambda x: x ** 4 / 4 - x * x / 2, lambda x: x - x ** 3, (-1.8, 1.8), (-1.5, 1.5), "$x=\\pm 1$ は谷底で安定, $x=0$ は山の頂上で不安定である."),
    "分子の間の力 $U=\\dfrac{1}{x^2}-\\dfrac2x$": (lambda x: 1 / x ** 2 - 2 / x, lambda x: 2 / x ** 3 - 2 / x ** 2, (0.45, 5.0), (-1.5, 2), "$x=1$ でつりあう. 近づきすぎると反発し, 離れると引き合う."),
}


def _pf_def():
    st.subheader("位置エネルギーを微分すると力になる")
    st.markdown("直線上を動く物体の位置を $x$, 位置エネルギーを $U(x)$ とすると, 物体にはたらく力は")
    st.latex(r"F=-\frac{dU}{dx}")
    st.markdown("である. 負の符号は, 力が位置エネルギーの**小さくなる向き**にはたらくことを表す. 坂道で, 物体が低いほうへ動こうとするのと同じである.")
    st.markdown("| | 位置エネルギー $U$ | 力 $F=-\\dfrac{dU}{dx}$ |\n|:-:|:-:|:-:|\n| 重力(上向きを正) | $mgx$ | $-mg$ |\n| ばね($x$ は伸び) | $\\dfrac12kx^2$ | $-kx$ |\n| 万有引力($x$ は中心からの距離) | $-\\dfrac{GMm}{x}$ | $-\\dfrac{GMm}{x^2}$ |")
    st.markdown("力が $0$ になる位置を**つりあいの位置**という. $U'(x)=0$ となる点である. そこで $U$ が極小なら, 少しずれてももとにもどる向きの力がはたらくので**安定**, 極大なら**不安定**である.")


def _pf_fig():
    name = st.radio("位置エネルギー", list(UF), key="phf_f")
    U, F, xr, yr, msg = UF[name]
    x0 = st.slider("物体の位置 $x$", xr[0] + 0.05, xr[1], float(np.round(xr[0] + 0.65 * (xr[1] - xr[0]), 1)), 0.05, key=f"phf_x_{name}")
    x = np.linspace(xr[0], xr[1], 500)
    u, f = float(U(x0)), float(F(x0))
    fig = go.Figure()
    fig.add_trace(_line(x, np.clip(U(x), yr[0] - 2, yr[1] + 2), "位置エネルギー U", C1, 3.5))
    fig.add_trace(_line(x, np.clip(F(x), yr[0] - 2, yr[1] + 2), "力 F", C4, 2, "dash"))
    s = np.array([-0.35, 0.35]) * (xr[1] - xr[0]) / 3
    fig.add_trace(_line(x0 + s, u - f * s, "接線", C3, 2))
    fig.add_trace(_dot(x0, u, "物体"))
    fig.add_trace(_dot(x0, max(min(f, yr[1]), yr[0]), None, C4))
    layout(fig, height=380, xlab="x", xrange=xr, yrange=yr)
    show(fig, key="phf_fig")
    way = "つりあっている" if abs(f) < 1e-6 else "右向き" if f > 0 else "左向き"
    st.markdown(f"$x={x0 + 0.0:.2f}$ のとき, 接線の傾き $\\dfrac{{dU}}{{dx}}={-f + 0.0:.3f}$, 力 $F={f + 0.0:.3f}$ ({way}).")
    st.markdown(msg)


def _pf_energy():
    st.subheader("力学的エネルギーは変わらない")
    st.markdown("速度を $v=\\dfrac{dx}{dt}$, 質量を $m$ とし, 力学的エネルギー $E=\\dfrac12mv^2+U(x)$ を時刻 $t$ で微分してみよう. 合成関数の微分法と, 運動方程式 $m\\dfrac{dv}{dt}=F$ から")
    st.latex(r"\frac{dE}{dt}=mv\frac{dv}{dt}+\frac{dU}{dx}\cdot\frac{dx}{dt}=vF-Fv=0")
    st.markdown("よって, $E$ は時間がたっても変わらない(**力学的エネルギー保存則**). 導関数がつねに $0$ である関数は定数である, という性質の応用である.")
    with st.container(border=True):
        st.markdown("**例1** ばねにつけた物体の運動 $x=A\\cos\\omega t$ $\\left(\\omega=\\sqrt{\\dfrac km}\\right)$ では $v=-A\\omega\\sin\\omega t$ なので")
        st.latex(r"E=\frac12mA^2\omega^2\sin^2\omega t+\frac12kA^2\cos^2\omega t=\frac12kA^2")
        st.markdown("となり, $m\\omega^2=k$ から, 確かに一定である.")


def _pf_practice():
    st.subheader("練習問題")
    st.markdown(
        "**問1** 位置エネルギーが $U=x^3-12x$ である物体について, (1) 力 $F$ を求めよ.　(2) つりあいの位置をすべて求め, 安定か不安定かを調べよ.\n\n"
        "**問2** 2つの原子の間の距離を $r$ とする. 位置エネルギーが $U=\\dfrac{a}{r^{12}}-\\dfrac{b}{r^6}$ ($a,\\ b$ は正の定数)であるとき, つりあいの距離を求めよ.\n\n"
        "**問3** 質量 $2$ kg の物体が, 直線上を $x=3\\sin 2t$ (m)で動く. 運動エネルギー $\\dfrac12mv^2$ を $t$ の式で表し, その最大値を求めよ.")
    if answer("pr_phf"):
        st.markdown(
            "**答1** (1) $F=-(3x^2-12)=12-3x^2$. (2) $F=0$ より $x=\\pm 2$. $U''=6x$ なので, $x=2$ で $U$ は極小で安定, $x=-2$ で極大で不安定.\n\n"
            "**答2** $U'=-\\dfrac{12a}{r^{13}}+\\dfrac{6b}{r^7}=0$ より $r^6=\\dfrac{2a}{b}$. $r=\\sqrt[6]{\\dfrac{2a}{b}}$. ($r$ がこれより小さいと $U'<0$, 大きいと $U'>0$ なので極小で, 安定である)\n\n"
            "**答3** $v=6\\cos 2t$. $\\dfrac12\\cdot 2\\cdot 36\\cos^22t=36\\cos^22t$. 最大値は $36$ J ($x=0$ を通るとき).")


def tab_force():
    _pf_def()
    _pf_fig()
    _pf_energy()
    _pf_practice()
    st.caption(REF)


# ------------------------------------------------------------
# 仕事と位置エネルギー
# ------------------------------------------------------------
WK = {
    "ばねを伸ばす力 $F=kx$ $(k=20)$": (lambda x: 20 * x, lambda a, b: 10 * (b * b - a * a), 0.0, 2.0, 50, "x (m)", r"\int_0^{b}20x\,dx"),
    "万有引力に逆らう力 $F=\\dfrac{100}{x^2}$": (lambda x: 100 / x ** 2, lambda a, b: 100 * (1 / a - 1 / b), 2.0, 20.0, 30, "x", r"\int_2^{b}\dfrac{100}{x^2}\,dx"),
}


def _wk_def():
    st.subheader("力が変わるときの仕事")
    st.markdown("一定の力 $F$ (N)で, 力の向きに距離 $s$ (m)だけ物体を動かしたとき, 力がした**仕事**は $W=Fs$ (J)である. 力が位置 $x$ によって変わるときは, 動く区間を細かく分ける. 幅 $\\Delta x$ の間の仕事はおよそ $F(x)\\Delta x$ なので, $x=a$ から $x=b$ までの仕事は, それらの和の極限である.")
    st.latex(r"W=\int_a^bF(x)\,dx")
    name = st.radio("力", list(WK), horizontal=True, key="phk_f")
    F, W, a, bm, ym, xl, tex = WK[name]
    c1, c2 = st.columns(2)
    with c1:
        b = st.slider("$b$", a + (bm - a) / 20, bm, a + (bm - a) / 2, (bm - a) / 20, key=f"phk_b_{name}")
    with c2:
        n = st.select_slider("分ける数", [2, 4, 8, 16, 32, 64], value=8, key="phk_n")
    fig = go.Figure()
    h = (b - a) / n
    for i in range(n):
        fig.add_trace(go.Scatter(**rect(a + i * h, a + (i + 1) * h, F(a + (i + 0.5) * h)), mode="lines", fill="toself", line=dict(color=C3, width=1), name="F(x)Δx", showlegend=i == 0))
    x = np.linspace(0.8 * a + 0.01, bm, 400)
    fig.add_trace(_line(x, np.minimum(F(x), ym * 1.5), "力 F(x)", C1, 3))
    layout(fig, height=340, xlab=xl, ylab="F", xrange=(0, bm), yrange=(0, ym))
    show(fig, key="phk_fig")
    s = sum(F(a + (i + 0.5) * h) for i in range(n)) * h
    st.markdown(f"長方形の和 $={s:.4f}$, 仕事 $W=\\displaystyle{tex}={W(a, b):.4f}$ $(b={b:g})$.")
    with st.container(border=True):
        st.markdown("**例1** ばね定数 $k$ のばねを, 自然の長さから $a$ だけ伸ばすのに必要な仕事は, 力が $F=kx$ なので")
        st.latex(r"W=\int_0^akx\,dx=\frac12ka^2")
        st.markdown("これが, 伸びたばねにたくわえられる**弾性力による位置エネルギー**である.")


def _wk_escape():
    st.subheader("広義積分と宇宙速度")
    st.markdown("地球(質量 $M$, 半径 $R$)の中心から距離 $x$ にある質量 $m$ の物体には, 大きさ $\\dfrac{GMm}{x^2}$ の万有引力がはたらく. 地表から, 限りなく遠くまで引き離すのに必要な仕事は, **広義積分**で求められる.")
    st.latex(r"W=\int_R^\infty\frac{GMm}{x^2}\,dx=\lim_{b\to\infty}GMm\left[-\frac1x\right]_R^b=\frac{GMm}{R}")
    st.markdown("無限に遠くまで運ぶのに, 必要な仕事は**有限**である. 地表での重力は $mg=\\dfrac{GMm}{R^2}$ なので, $W=mgR$ と表せる. 地表で打ち上げた物体の運動エネルギー $\\dfrac12mv^2$ がこれ以上あれば, 物体は地球にもどってこない. その最小の速さは")
    st.latex(r"\frac12mv^2=mgR\quad\text{より}\quad v=\sqrt{2gR}")
    st.markdown("$g=9.8\\ \\mathrm{m/s^2}$, $R=6.4\\times 10^6\\ \\mathrm{m}$ とすると $v\\fallingdotseq 1.12\\times 10^4\\ \\mathrm{m/s}$, 秒速約 $11.2$ km である. これを**第二宇宙速度**という(空気の抵抗や地球の自転は考えない).")
    st.caption("もし引力が距離の2乗ではなく1乗に反比例していたら, 1/x の広義積分は ∞ になり, どれほど速く打ち上げても必ずもどってくることになる.")


def _wk_practice():
    st.subheader("練習問題")
    st.markdown(
        "**問1** 物体の位置が $x$ (m)のとき, 力 $F=6x^2+2x$ (N)を加えて, $x=0$ から $x=2$ まで動かした. この力がした仕事を求めよ.\n\n"
        "**問2** $30$ N の力で $0.1$ m 伸びるばねがある. 自然の長さから $0.2$ m 伸ばすのに必要な仕事を求めよ.\n\n"
        "**問3** 月の表面での重力加速度を $1.6\\ \\mathrm{m/s^2}$, 月の半径を $1.7\\times 10^6$ m とする. 月の引力から脱出するために必要な, 打ち上げの速さを求めよ.")
    if answer("pr_phk"):
        st.markdown(
            "**答1** $\\displaystyle\\int_0^2(6x^2+2x)\\,dx=\\Bigl[2x^3+x^2\\Bigr]_0^2=20$ (J).\n\n"
            "**答2** $k=\\dfrac{30}{0.1}=300$ (N/m). $\\displaystyle\\int_0^{0.2}300x\\,dx=150\\cdot 0.04=6$ (J).\n\n"
            "**答3** $\\sqrt{2\\cdot 1.6\\cdot 1.7\\times 10^6}=\\sqrt{5.44\\times 10^6}\\fallingdotseq 2.3\\times 10^3$ (m/s). 秒速約 $2.3$ km.")


def tab_work():
    _wk_def()
    _wk_escape()
    _wk_practice()
    st.caption(REF)


# ------------------------------------------------------------
# 気体のする仕事
# ------------------------------------------------------------
def _gs_def():
    st.subheader("圧力と体積のグラフの面積")
    st.markdown("なめらかに動くピストンのついた容器に気体を入れる. 圧力を $p$, ピストンの断面積を $S$ とすると, 気体がピストンを押す力は $pS$ である. ピストンが $\\Delta x$ だけ動くとき, 気体がする仕事は $pS\\Delta x=p\\Delta V$ ($\\Delta V$ は体積の増加)なので, 体積が $V_1$ から $V_2$ まで変わる間に気体がする仕事は")
    st.latex(r"W=\int_{V_1}^{V_2}p\,dV")
    st.markdown("である. これは $p$-$V$ グラフの面積にあたる. 圧力 $p$ の変わり方は, 気体に熱をどのように加えるかで決まる.")
    st.markdown("- **等温変化**(温度 $T$ が一定): 理想気体の状態方程式 $pV=nRT$ から $p=\\dfrac{nRT}{V}$. ($n$ は物質量, $R$ は気体定数)\n- **断熱変化**(熱の出入りがない): $pV^\\gamma=$ 一定. $\\gamma$ は気体の種類で決まる $1$ より大きい定数で, 空気では約 $1.4$ である.")


def _gs_fig():
    c1, c2 = st.columns(2)
    with c1:
        r = st.slider("$\\dfrac{V_2}{V_1}$", 1.1, 5.0, 3.0, 0.1, key="phg_r")
    with c2:
        g = st.select_slider("$\\gamma$", [1.2, 1.3, 1.4, 1.5, 1.67], value=1.4, key="phg_g")
    v = np.linspace(0.7, 5.2, 400)
    u = np.linspace(1, r, 150)
    fig = go.Figure()
    for p, c, nm in ((1 / u, "rgba(31,119,180,0.25)", "等温変化の仕事"), (u ** -g, "rgba(214,39,40,0.3)", "断熱変化の仕事")):
        fig.add_trace(go.Scatter(x=np.concatenate([[1], u, [r]]), y=np.concatenate([[0], p, [0]]), mode="lines", line=dict(width=0), fill="toself", fillcolor=c, name=nm, showlegend=True))
    fig.add_trace(_line(v, 1 / v, "等温変化", C1, 3))
    fig.add_trace(_line(v, v ** -g, "断熱変化", C2, 3))
    layout(fig, height=380, xlab="V / V₁", ylab="p / p₁", xrange=(0, 5.2), yrange=(0, 1.5))
    show(fig, key="phg_fig")
    st.markdown(f"$p_1V_1$ を $1$ とすると, 等温変化の仕事は $\\log {r:.1f}={np.log(r):.4f}$, 断熱変化の仕事は ${(1 - r ** (1 - g)) / (g - 1):.4f}$. 断熱変化の後の温度は, はじめの ${r ** (1 - g):.3f}$ 倍である.")
    st.caption("断熱変化では, 外から熱をもらえないので, 自分のエネルギーを使って仕事をする. そのため温度が下がり, 圧力は等温変化より速く小さくなる.")


def _gs_ex():
    with st.container(border=True):
        st.markdown("**例1** (等温変化) $p=\\dfrac{nRT}{V}$ で, $nRT$ は定数なので")
        st.latex(r"W=\int_{V_1}^{V_2}\frac{nRT}{V}\,dV=nRT\Bigl[\log V\Bigr]_{V_1}^{V_2}=nRT\log\frac{V_2}{V_1}")
    with st.container(border=True):
        st.markdown("**例2** (断熱変化) $pV^\\gamma=p_1V_1^{\\gamma}=p_2V_2^{\\gamma}=K$ とおくと")
        st.latex(r"""\begin{aligned}
W&=\int_{V_1}^{V_2}KV^{-\gamma}\,dV=\left[\frac{KV^{1-\gamma}}{1-\gamma}\right]_{V_1}^{V_2}\\
&=\frac{p_1V_1-p_2V_2}{\gamma-1}
\end{aligned}""")
    st.warning("$\\gamma=1$ のときだけ積分が $\\log$ になる. 等温変化は $pV^1=$ 一定なので, 断熱変化の公式では計算できない.")


def _gs_practice():
    st.subheader("練習問題")
    st.markdown(
        "**問1** 圧力が $p=6-V$ と変化しながら, 体積が $V=1$ から $V=4$ まで膨張した. 気体のした仕事を求めよ.\n\n"
        "**問2** 温度 $300$ K の理想気体 $1$ mol が, 温度を一定に保って体積が $2$ 倍に膨張した. 気体のした仕事を求めよ. ただし $R=8.31\\ \\mathrm{J/(mol\\cdot K)}$, $\\log 2=0.693$ とする.\n\n"
        "**問3** 断熱変化で $pV^{\\gamma}=$ 一定, 理想気体の状態方程式 $pV=nRT$ が成り立つとき, $TV^{\\gamma-1}$ が一定であることを示せ.")
    if answer("pr_phg"):
        st.markdown(
            "**答1** $\\displaystyle\\int_1^4(6-V)\\,dV=\\left[6V-\\dfrac{V^2}{2}\\right]_1^4=18-7.5=10.5$.\n\n"
            "**答2** $nRT\\log 2=8.31\\cdot 300\\cdot 0.693\\fallingdotseq 1.73\\times 10^3$ (J).\n\n"
            "**答3** $p=\\dfrac{nRT}{V}$ を代入すると $pV^{\\gamma}=nRTV^{\\gamma-1}$. 左辺と $nR$ が一定なので, $TV^{\\gamma-1}$ も一定である.")


def tab_gas():
    _gs_def()
    _gs_fig()
    _gs_ex()
    _gs_practice()
    st.caption(REF)
