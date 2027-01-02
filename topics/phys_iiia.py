"""数学IIIA の物理への応用: 近似と物理(1章), 空気抵抗と気圧(4章1節), ばねの振動(4章2節)"""
import numpy as np
import plotly.graph_objects as go
import streamlit as st

from common import C1, C2, C3, C4, GRAY, layout, show
from topics.int_basic import _dot, _line
from topics.ode_second import respond
from topics.phys_iia import REF
from topics.practice import answer

PI = float(np.pi)
G = 9.8


# ------------------------------------------------------------
# 近似と物理(振り子, 音速)
# ------------------------------------------------------------
def period_ratio(a):
    """振れ角の最大 a (ラジアン)の振り子の周期と, 2π√(l/g) の比。算術幾何平均で計算する"""
    x, y = 1.0, float(np.cos(a / 2))
    for _ in range(40):
        x, y = (x + y) / 2, float(np.sqrt(x * y))
    return 1 / x


def _ap_pend():
    st.subheader("単振り子と $\\sin\\theta\\fallingdotseq\\theta$")
    st.markdown("長さ $l$ の糸に質量 $m$ のおもりをつけた振り子で, 糸が鉛直方向となす角を $\\theta$ (ラジアン)とする. 円弧に沿った向きの運動方程式は $ml\\dfrac{d^2\\theta}{dt^2}=-mg\\sin\\theta$, すなわち")
    st.latex(r"\frac{d^2\theta}{dt^2}=-\frac gl\sin\theta")
    st.markdown("である. $\\sin\\theta$ があるので, このままでは簡単な関数で解けない. 振れが小さいとき, マクローリン展開 $\\sin\\theta=\\theta-\\dfrac{\\theta^3}{6}+\\cdots$ の**1次の項だけ**をとると")
    st.latex(r"\frac{d^2\theta}{dt^2}=-\frac gl\theta")
    st.markdown("となり, 単振動 $\\theta=\\theta_0\\cos\\left(\\sqrt{\\dfrac gl}\\,t\\right)$ が解になる. 周期は $T_0=2\\pi\\sqrt{\\dfrac lg}$ で, **振れの大きさによらない**(等時性).")
    c1, c2 = st.columns(2)
    with c1:
        d = st.slider("最大の振れ角 (度)", 2, 120, 30, 2, key="pha_d")
    with c2:
        L = st.slider("長さ $l$ (m)", 0.2, 3.0, 1.0, 0.1, key="pha_l")
    a = float(np.radians(d))
    T0 = 2 * PI * float(np.sqrt(L / G))
    t = np.linspace(0, 3 * T0, 1500)
    h, th, om, out = t[1] - t[0], a, 0.0, [a]
    acc = lambda q: -G / L * float(np.sin(q))                 # noqa: E731
    for _ in range(len(t) - 1):                               # 速度ベルレ法
        w = om + acc(th) * h / 2
        th += w * h
        om = w + acc(th) * h / 2
        out.append(th)
    fig = go.Figure()
    fig.add_trace(_line(t, np.degrees(out), "sin θ のまま(数値計算)", C1, 3))
    fig.add_trace(_line(t, d * np.cos(2 * PI * t / T0), "sin θ ≒ θ とした解", C4, 2, "dash"))
    layout(fig, height=340, xlab="t (秒)", ylab="θ (度)", xrange=(0, 3 * T0), yrange=(-1.15 * d, 1.15 * d))
    show(fig, key="pha_fig1")
    r = period_ratio(a)
    st.markdown(f"$T_0={T0:.4f}$ 秒, 実際の周期は ${T0 * r:.4f}$ 秒. 近似の誤差は ${100 * (r - 1):.2f}$ %である.")
    st.caption("振れ角が 20° くらいまでなら, 周期の誤差は 1% より小さい. 時間がたつと, わずかな周期の違いが積み重なって, 2つの曲線はずれていく.")


def _ap_sound():
    st.subheader("1次近似でわかる音の速さ")
    st.markdown("空気中の音の速さは, 絶対温度の平方根に比例することが知られている. 気温 $0$ ℃での速さを $331.5\\ \\mathrm{m/s}$ とすると, 気温 $t$ ℃では")
    st.latex(r"v=331.5\sqrt{1+\frac{t}{273.15}}")
    st.markdown("$\\dfrac{t}{273.15}$ は小さいので, $\\sqrt{1+x}\\fallingdotseq 1+\\dfrac x2$ を使うと")
    st.latex(r"v\fallingdotseq 331.5\left(1+\frac{t}{2\cdot 273.15}\right)\fallingdotseq 331.5+0.61t")
    st.markdown("となる. 「気温が $1$ ℃上がると, 音の速さは毎秒約 $0.6$ m 速くなる」という公式は, 1次近似から得られる.")
    t = st.slider("気温 $t$ (℃)", -50, 100, 30, 5, key="pha_t")
    u = np.linspace(-50, 100, 200)
    fig = go.Figure()
    fig.add_trace(_line(u, 331.5 * np.sqrt(1 + u / 273.15), "√ の式", C1, 3.5))
    fig.add_trace(_line(u, 331.5 * (1 + u / 546.3), "1次近似", C4, 2, "dash"))
    fig.add_trace(_dot(t, 331.5 * float(np.sqrt(1 + t / 273.15)), None))
    layout(fig, height=320, xlab="気温 (℃)", ylab="音の速さ (m/s)", xrange=(-50, 100), yrange=(290, 395))
    show(fig, key="pha_fig2")
    st.markdown(f"${t}$ ℃のとき, $\\sqrt{{\\ }}$ の式では ${331.5 * float(np.sqrt(1 + t / 273.15)):.2f}$, 1次近似では ${331.5 * (1 + t / 546.3):.2f}$ (m/s).")


def _ap_grav():
    with st.container(border=True):
        st.markdown("**例1** 地球の半径を $R$ とすると, 地表から高さ $h$ での重力加速度は $g\\left(\\dfrac{R}{R+h}\\right)^2=g\\left(1+\\dfrac hR\\right)^{-2}$ である. $\\dfrac hR$ が小さいとき, $(1+x)^{-2}\\fallingdotseq 1-2x$ より $g\\left(1-\\dfrac{2h}{R}\\right)$ と近似できる. $R=6400$ km, $h=3.2$ km のとき, 重力加速度は地表の約 $0.1$ %だけ小さい.")


def _ap_practice():
    st.subheader("練習問題")
    st.markdown(
        "**問1** 周期が $T_0=2\\pi\\sqrt{\\dfrac lg}$ の振り子の長さ $l$ が $2$ %長くなった. 周期は約何%長くなるか. $\\sqrt{1+x}\\fallingdotseq 1+\\dfrac x2$ を用いて求めよ.\n\n"
        "**問2** 速さ $v$ で運動する質量 $m$ の物体のエネルギーは, 相対性理論では $E=\\dfrac{mc^2}{\\sqrt{1-\\frac{v^2}{c^2}}}$ ($c$ は光の速さ)である. $v$ が $c$ に比べて十分小さいとき, $\\dfrac{1}{\\sqrt{1-x}}\\fallingdotseq 1+\\dfrac x2$ を用いて $E$ を近似せよ.\n\n"
        "**問3** 速度に比例する抵抗を受けて落下する物体の速さは $v=\\dfrac{g}{\\gamma}(1-e^{-\\gamma t})$ である. $\\gamma t$ が小さいとき, $e^{-\\gamma t}$ を2次の項まで展開して $v$ を近似せよ.")
    if answer("pr_pha"):
        st.markdown(
            "**答1** $\\sqrt{1.02}\\fallingdotseq 1+0.01$ なので, 約 $1$ %長くなる.\n\n"
            "**答2** $E\\fallingdotseq mc^2\\left(1+\\dfrac{v^2}{2c^2}\\right)=mc^2+\\dfrac12mv^2$. 第2項は, ふつうの運動エネルギーである.\n\n"
            "**答3** $1-e^{-\\gamma t}\\fallingdotseq\\gamma t-\\dfrac{\\gamma^2t^2}{2}$ より $v\\fallingdotseq gt-\\dfrac12\\gamma gt^2$. 第1項は, 抵抗がないときの速さである.")


def tab_approx():
    _ap_pend()
    _ap_sound()
    _ap_grav()
    _ap_practice()
    st.caption(REF)


# ------------------------------------------------------------
# 空気抵抗と気圧
# ------------------------------------------------------------
def _dr_eq():
    st.subheader("空気の抵抗を受ける落下")
    st.markdown("質量 $m$ の物体が静かに落ちはじめる. 下向きを正として, 速度を $v$ とする. 空気の抵抗は運動と逆向きにはたらき, 大きさは, ゆっくり動くときは $v$ に, 速く動くときは $v^2$ に, ほぼ比例する.")
    with st.container(border=True):
        st.markdown("**例1** (速度に比例する抵抗 $m\\gamma v$) 運動方程式 $m\\dfrac{dv}{dt}=mg-m\\gamma v$ を $m$ で割ると $\\dfrac{dv}{dt}=g-\\gamma v$. 変数分離形として解くと")
        st.latex(r"v=\frac g\gamma+Ce^{-\gamma t},\quad v(0)=0\ \text{より}\quad v=\frac g\gamma(1-e^{-\gamma t})")
    with st.container(border=True):
        st.markdown("**例2** (速度の2乗に比例する抵抗 $m\\beta v^2$) $\\dfrac{dv}{dt}=g-\\beta v^2$. $V=\\sqrt{\\dfrac g\\beta}$ とおくと $\\dfrac{dv}{dt}=\\dfrac{g}{V^2}(V^2-v^2)$. 部分分数に分解して")
        st.latex(r"""\begin{aligned}
&\int\frac{dv}{V^2-v^2}=\int\frac{g}{V^2}\,dt\\
&\frac{1}{2V}\log\frac{V+v}{V-v}=\frac{g}{V^2}t+c
\end{aligned}""")
        st.markdown("$v(0)=0$ より $c=0$. $v$ について解くと")
        st.latex(r"v=V\,\frac{1-e^{-2gt/V}}{1+e^{-2gt/V}}")
    st.markdown("どちらの場合も, $t\\to\\infty$ のとき $v$ は一定の値に近づく. これを**終端速度**という. 終端速度では $\\dfrac{dv}{dt}=0$ となり, 重力と抵抗がつりあっている. 方程式を**解かなくても**, 右辺を $0$ とおけば求められる.")


def _dr_fig():
    V = st.slider("終端速度 $V$ (m/s)", 5.0, 60.0, 20.0, 1.0, key="phd_v")
    t = np.linspace(0, 12, 500)
    fig = go.Figure()
    fig.add_trace(_line(t, G * t, "抵抗なし v = gt", GRAY, 2, "dot"))
    fig.add_trace(_line(t, V * (1 - np.exp(-G * t / V)), "速度に比例する抵抗", C1, 3))
    fig.add_trace(_line(t, V * np.tanh(G * t / V), "速度の2乗に比例する抵抗", C2, 3))
    fig.add_trace(_line([0, 12], [V, V], "終端速度", C4, 1.5, "dash"))
    layout(fig, height=380, xlab="t (秒)", ylab="v (m/s)", xrange=(0, 12), yrange=(0, 1.3 * V))
    show(fig, key="phd_fig")
    st.markdown(f"$t=\\dfrac Vg={V / G:.2f}$ 秒のとき, 速度に比例する抵抗では終端速度の ${100 * (1 - float(np.exp(-1))):.0f}$ %, 2乗に比例する抵抗では ${100 * float(np.tanh(1)):.0f}$ %になる.")
    st.caption("落ちはじめは, どちらも v = gt にほぼ重なる. 抵抗は速くなってから効いてくる.")


def _dr_baro():
    st.subheader("高さと気圧")
    st.markdown("高さ $z$ での気圧を $p(z)$, 空気の密度を $\\rho$ とする. 高さ $z$ と $z+\\Delta z$ の間の薄い空気の層の重さの分だけ, 上のほうが圧力が小さいので $\\Delta p\\fallingdotseq-\\rho g\\Delta z$. 空気 $1$ mol の質量を $M$, 絶対温度を $T$ (高さによらず一定とする)とすると, 理想気体の状態方程式から $\\rho=\\dfrac{Mp}{RT}$ なので")
    st.latex(r"\frac{dp}{dz}=-\frac{Mg}{RT}p")
    st.markdown("変化の割合が, そのときの値に比例する. 地表での気圧を $p_0$ とすると, 解は")
    st.latex(r"p=p_0e^{-\frac{Mg}{RT}z}")
    c1, c2 = st.columns(2)
    with c1:
        T = st.slider("気温 (℃)", -40, 40, 0, 5, key="phd_T")
    with c2:
        z0 = st.slider("高さ $z$ (m)", 0, 12000, 3800, 100, key="phd_z")
    H = 8.31 * (T + 273) / (0.029 * G)
    z = np.linspace(0, 12000, 300)
    fig = go.Figure()
    fig.add_trace(_line(z, np.exp(-z / H), "p / p₀", C1, 3))
    fig.add_trace(_dot(z0, float(np.exp(-z0 / H)), "選んだ高さ"))
    layout(fig, height=320, xlab="高さ (m)", ylab="p / p₀", xrange=(0, 12000), yrange=(0, 1.05))
    show(fig, key="phd_fig2")
    st.markdown(f"高さ ${z0}$ m の気圧は, 地表の約 ${100 * float(np.exp(-z0 / H)):.1f}$ %. 気圧が半分になる高さは約 ${H * float(np.log(2)):.0f}$ m である. ($M=0.029\\ \\mathrm{{kg/mol}},\\ R=8.31\\ \\mathrm{{J/(mol\\cdot K)}}$)")
    st.caption("実際の大気では, 高いところほど気温が低いので, 値は少し異なる.")


def _dr_practice():
    st.subheader("練習問題")
    st.markdown(
        "**問1** $\\dfrac{dv}{dt}=9.8-0.2v,\\ v(0)=0$ の解と, 終端速度を求めよ.\n\n"
        "**問2** 水平な面の上を動く物体が, 速度に比例する抵抗だけを受けるとき $\\dfrac{dv}{dt}=-\\gamma v$ が成り立つ. 初速度を $v_0$ とするとき, (1) 速度 $v$ を求めよ.　(2) 物体が止まるまでに進む距離 $\\displaystyle\\int_0^\\infty v\\,dt$ を求めよ.\n\n"
        "**問3** 温度が一定の大気で, 高さ $5600$ m の気圧が地表の $\\dfrac12$ であった. 高さ $16800$ m の気圧は地表の何倍か.")
    if answer("pr_phd"):
        st.markdown(
            "**答1** 一般解は $v=49+Ce^{-0.2t}$. $v(0)=0$ より $v=49(1-e^{-0.2t})$. 終端速度は $49$ (m/s).\n\n"
            "**答2** (1) $v=v_0e^{-\\gamma t}$. (2) $\\left[-\\dfrac{v_0}{\\gamma}e^{-\\gamma t}\\right]_0^\\infty=\\dfrac{v_0}{\\gamma}$. 止まるまでの時間は無限でも, 進む距離は有限である.\n\n"
            "**答3** $5600$ m 上がるごとに $\\dfrac12$ 倍になる. $16800=3\\cdot 5600$ なので $\\left(\\dfrac12\\right)^3=\\dfrac18$ 倍.")


def tab_drag():
    _dr_eq()
    _dr_fig()
    _dr_baro()
    _dr_practice()
    st.caption(REF)


# ------------------------------------------------------------
# ばねの振動
# ------------------------------------------------------------
def _sp_eq():
    st.subheader("単振動の微分方程式")
    st.markdown("ばね定数 $k$ のばねに質量 $m$ のおもりをつけ, つりあいの位置からのずれを $x$ とする. ばねの力は $-kx$ なので, 運動方程式 $m\\dfrac{d^2x}{dt^2}=-kx$ から, $\\omega=\\sqrt{\\dfrac km}$ とおいて")
    st.latex(r"\frac{d^2x}{dt^2}+\omega^2x=0")
    st.markdown("特性方程式の解は $\\lambda=\\pm\\omega i$ で, 一般解は $x=C_1\\cos\\omega t+C_2\\sin\\omega t$. 三角関数を合成すると, $x=A\\cos(\\omega t-\\varphi)$ とも書ける. 周期は $T=\\dfrac{2\\pi}{\\omega}=2\\pi\\sqrt{\\dfrac mk}$ である.")
    with st.container(border=True):
        st.markdown("**例1** 初期条件から定数を決める. $t=0$ で $x=a,\\ \\dfrac{dx}{dt}=b$ ならば $C_1=a,\\ C_2=\\dfrac b\\omega$ なので")
        st.latex(r"x=a\cos\omega t+\frac b\omega\sin\omega t,\qquad A=\sqrt{a^2+\frac{b^2}{\omega^2}}")


def _sp_damp():
    st.subheader("抵抗があるとき")
    st.markdown("速度に比例する抵抗 $-m\\gamma\\dfrac{dx}{dt}$ $(\\gamma>0)$ が加わると")
    st.latex(r"\frac{d^2x}{dt^2}+\gamma\frac{dx}{dt}+\omega^2x=0,\qquad\lambda=\frac{-\gamma\pm\sqrt{\gamma^2-4\omega^2}}{2}")
    st.markdown("| 条件 | 特性方程式の解 | 運動 |\n|:-:|:-:|:-:|\n| $\\gamma<2\\omega$ | 虚数解 | **減衰振動**(振動しながら小さくなる) |\n| $\\gamma=2\\omega$ | 2重解 | **臨界減衰** |\n| $\\gamma>2\\omega$ | 異なる2つの負の解 | **過減衰**(振動せず, ゆっくりもどる) |")
    c1, c2 = st.columns(2)
    with c1:
        w = st.slider("$\\omega$", 0.5, 4.0, 2.0, 0.5, key="phs_w")
    with c2:
        g = st.slider("$\\gamma$", 0.0, 12.0, 0.6, 0.2, key="phs_g")
    t = np.linspace(0, 12, 900)
    x = respond(g, w * w, t)[0]
    fig = go.Figure()
    if g < 2 * w - 1e-9 and g > 0:
        q = float(np.sqrt(w * w - g * g / 4))
        A = float(np.hypot(1, g / (2 * q)))
        for s in (1, -1):
            fig.add_trace(_line(t, s * A * np.exp(-g * t / 2), "± A exp(−γt/2)" if s > 0 else None, C4, 1.5, "dash"))
    fig.add_trace(_line(t, x, "ずれ x", C1, 3))
    layout(fig, height=360, xlab="t", ylab="x", xrange=(0, 12), yrange=(-1.3, 1.3))
    show(fig, key="phs_fig")
    kind = "抵抗がないので, いつまでも振動する" if g == 0 else "減衰振動" if g < 2 * w - 1e-9 else "臨界減衰" if g < 2 * w + 1e-9 else "過減衰"
    st.markdown(f"$x(0)=1,\\ \\dfrac{{dx}}{{dt}}(0)=0$, $2\\omega={2 * w:g}$, $\\gamma={g:g}$: {kind}.")
    st.caption("抵抗を大きくすれば速く止まるとは限らない. 振動せずに最も速くもとの位置にもどるのは, 臨界減衰のときである. ドアを静かに閉める装置などでは, これに近い状態に調節する.")


def _sp_energy():
    st.subheader("エネルギーの減り方")
    st.markdown("力学的エネルギー $E=\\dfrac12m\\left(\\dfrac{dx}{dt}\\right)^2+\\dfrac12kx^2$ を $t$ で微分し, 運動方程式を使うと")
    st.latex(r"\frac{dE}{dt}=\frac{dx}{dt}\left(m\frac{d^2x}{dt^2}+kx\right)=-m\gamma\left(\frac{dx}{dt}\right)^2\leqq 0")
    st.markdown("抵抗がなければ $E$ は一定, 抵抗があれば $E$ は減っていく. 解を求めなくても, 微分方程式からわかることである.")


def _sp_pend():
    with st.container(border=True):
        st.markdown("**例2** (剛体振り子) 質量 $M$ の剛体を, 重心から距離 $h$ の軸で支えて小さく振らせる. 重心のまわりの慣性モーメントを $I_G$ とすると, 軸のまわりの慣性モーメントは $I_G+Mh^2$ で, $\\sin\\theta\\fallingdotseq\\theta$ とした運動方程式は")
        st.latex(r"(I_G+Mh^2)\frac{d^2\theta}{dt^2}=-Mgh\theta")
        st.markdown("$\\dfrac{d^2x}{dt^2}+\\omega^2x=0$ と同じ形なので, 周期は $T=2\\pi\\sqrt{\\dfrac{I_G+Mh^2}{Mgh}}$ である. **方程式の形が同じなら, 解も同じ形になる**. 慣性モーメントは, 数学IV の「物理への応用 慣性モーメント」で計算する.")


def _sp_practice():
    st.subheader("練習問題")
    st.markdown(
        "**問1** 質量 $0.5$ kg のおもりを, ばね定数 $8$ N/m のばねにつけて振動させる. 角振動数 $\\omega$ と周期 $T$ を求めよ. また, $x(0)=0.1,\\ \\dfrac{dx}{dt}(0)=0.4$ のときの $x$ を求めよ.\n\n"
        "**問2** $\\dfrac{d^2x}{dt^2}+\\gamma\\dfrac{dx}{dt}+9x=0$ $(\\gamma>0)$ が減衰振動になる $\\gamma$ の範囲を求めよ.\n\n"
        "**問3** $\\dfrac{d^2x}{dt^2}+2\\dfrac{dx}{dt}+10x=0$ の解のうち, $x(0)=0,\\ \\dfrac{dx}{dt}(0)=6$ を満たすものを求めよ.")
    if answer("pr_phs"):
        st.markdown(
            "**答1** $\\omega=\\sqrt{\\dfrac{8}{0.5}}=4$, $T=\\dfrac{2\\pi}{4}=\\dfrac\\pi2$ (秒). $x=0.1\\cos 4t+0.1\\sin 4t$.\n\n"
            "**答2** $\\gamma^2-36<0$ より $0<\\gamma<6$.\n\n"
            "**答3** $\\lambda=-1\\pm 3i$. $x=e^{-t}(C_1\\cos 3t+C_2\\sin 3t)$. $C_1=0,\\ 3C_2=6$ より $x=2e^{-t}\\sin 3t$.")


def tab_spring():
    _sp_eq()
    _sp_damp()
    _sp_energy()
    _sp_pend()
    _sp_practice()
    st.caption(REF)
