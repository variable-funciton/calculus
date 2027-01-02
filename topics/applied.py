"""応用: 電気・熱・化学・生活の題材

tab_maxmin (IIA 2章1節)  最大電力, 帯電した輪の電場, 保温材の厚さ
tab_mean   (IIA 4章2節)  交流の実効値と電力, 帯電した棒
tab_models (IIIA 4章1節) 刺激と感覚, 広告と売り上げ, 表面への吸着
tab_fin    (IIIA 4章2節) フィンの温度
tab_laplace(IIIB 2章2節) 定常な温度・電位とラプラスの方程式
tab_pipe   (IV 3章2節)   円管の流量, 帯電した円板
"""
import numpy as np
import plotly.graph_objects as go
import streamlit as st

from common import C1, C2, C3, C4, GRAY, layout, show
from topics.int_basic import _dot, _line
from topics.partial_extrema import contour
from topics.practice import answer

PI = float(np.pi)
REF = "題材をくわしく知りたい人は, 参考文献のページの「応用の文献」を見よう."


# ------------------------------------------------------------
# 最大・最小
# ------------------------------------------------------------
def _mm_power():
    st.subheader("電池から取り出せる電力の最大")
    st.markdown("起電力 $E$ (V)の電池には, 内部に小さな抵抗 $r$ (Ω)がある. これに抵抗 $R$ (Ω)をつなぐと, 電流は $I=\\dfrac{E}{R+r}$ (A)で, 抵抗 $R$ で使われる電力は")
    st.latex(r"P=I^2R=\frac{E^2R}{(R+r)^2}\ (\mathrm{W})")
    st.markdown("である. $R$ が小さいと電圧がかからず, $R$ が大きいと電流が流れない. 途中に最大になるところがある. 商の導関数を求めると")
    st.latex(r"\frac{dP}{dR}=E^2\cdot\frac{(R+r)^2-2R(R+r)}{(R+r)^4}=\frac{E^2(r-R)}{(R+r)^3}")
    st.markdown("$R=r$ の前後で符号が正から負に変わるので, **$R=r$ のとき最大**で, 最大値は $\\dfrac{E^2}{4r}$ である.")
    r = st.slider("内部の抵抗 $r$ (Ω), $E=6$ V", 0.5, 4.0, 1.5, 0.5, key="apm_r")
    x = np.linspace(0, 12, 500)
    fig = go.Figure()
    fig.add_trace(_line(x, 36 * x / (x + r) ** 2, "電力 P", C1, 3.5))
    fig.add_trace(_dot(r, 9 / r, "最大"))
    layout(fig, height=320, xlab="R (Ω)", ylab="P (W)", xrange=(0, 12), yrange=(0, 11.5 / r))
    show(fig, key="apm_fig1")
    st.markdown(f"最大値は $R={r:g}$ のとき ${9 / r:.2f}$ W. このとき, 電池の内部でも同じ大きさの電力が熱になる.")


def _mm_ring():
    st.subheader("帯電した輪がつくる電場")
    st.markdown("半径 $a$ の輪に電荷が一様に分布している. 輪の中心を通り, 輪の面に垂直な直線上で, 中心から距離 $x$ の点の電場の強さは, 比例定数を $K$ として")
    st.latex(r"E(x)=\frac{Kx}{(x^2+a^2)^{\frac32}}")
    st.markdown("である. 中心 $x=0$ では, 輪の各部分からの力が打ち消しあって $0$ になり, 遠くでも $0$ に近づく. 導関数は")
    st.latex(r"E'(x)=K\cdot\frac{a^2-2x^2}{(x^2+a^2)^{\frac52}}")
    st.markdown("なので, $x=\\dfrac{a}{\\sqrt2}$ のとき最大になる.")
    a = st.slider("輪の半径 $a$", 0.5, 2.0, 1.0, 0.1, key="apm_a")
    x = np.linspace(0, 6, 500)
    f = lambda z: z / (z * z + a * a) ** 1.5                  # noqa: E731
    fig = go.Figure()
    fig.add_trace(_line(x, f(x), "E / K", C1, 3.5))
    fig.add_trace(_dot(a / 2 ** 0.5, f(a / 2 ** 0.5), "最大"))
    layout(fig, height=300, xlab="x", ylab="E / K", xrange=(0, 6), yrange=(0, 1.2 * f(a / 2 ** 0.5)))
    show(fig, key="apm_fig2")


def _mm_insul():
    st.subheader("保温材は厚いほどよいか")
    st.markdown("半径 $a$ の管に保温材を巻き, 外側の半径を $x$ にする. 管の中と外気の温度の差が一定のとき, 逃げる熱の量は「熱の伝わりにくさ」(**熱抵抗**)に反比例する. 保温材の熱伝導率を $k$, 表面から空気への熱の伝わりやすさ(熱伝達率)を $h$ とすると, 熱抵抗は")
    st.latex(r"R(x)=C\left(\frac1k\log\frac xa+\frac{1}{hx}\right)\qquad(x\geqq a,\ C\text{ は正の定数})")
    st.markdown("と表される. 第1項は保温材の中の伝わりにくさで, 厚くすると増える. 第2項は表面での伝わりにくさで, 表面積が増えると**減る**. 導関数は")
    st.latex(r"R'(x)=C\left(\frac{1}{kx}-\frac{1}{hx^2}\right)=\frac{C}{kx^2}\left(x-\frac kh\right)")
    st.markdown("なので, $x=\\dfrac kh$ のとき熱抵抗は**最小**, つまり最も熱が逃げやすい. 管が細く $a<\\dfrac kh$ のときは, 薄い保温材を巻くと, 巻かないときより熱が逃げてしまう.")
    c1, c2 = st.columns(2)
    with c1:
        a = st.slider("管の半径 $a$ (mm)", 2, 30, 5, 1, key="apm_i")
    with c2:
        h = st.select_slider("$h$ ($\\mathrm{W/(m^2K)}$)", [5, 10, 20, 50], value=10, key="apm_h")
    k = 0.15
    x = np.linspace(a, 60, 500)
    q = lambda z: 1 / (np.log(z / a) / k + 1000 / (h * z))    # noqa: E731
    fig = go.Figure()
    fig.add_trace(_line(x, q(x) / q(a), "逃げる熱(巻かないとき = 1)", C2, 3.5))
    xc = 1000 * k / h
    if xc > a:
        fig.add_trace(_dot(xc, q(xc) / q(a), "最も逃げやすい"))
    fig.add_trace(_line([a, 60], [1, 1], None, GRAY, 1.5, "dot"))
    layout(fig, height=320, xlab="外側の半径 x (mm)", ylab="逃げる熱", xrange=(0, 60), yrange=(0, max(1.3, 1.15 * float(np.max(q(x) / q(a))))))
    show(fig, key="apm_fig3")
    st.markdown(f"$k=0.15\\ \\mathrm{{W/(mK)}}$ のとき $\\dfrac kh={xc:.1f}$ mm. " + ("この管では, 厚さが足りないと逆効果になる." if xc > a else "この管では, 巻けば巻くほど熱が逃げにくくなる."))


def _mm_practice():
    st.subheader("練習問題")
    st.markdown(
        "**問1** 起電力 $12$ V, 内部の抵抗 $2$ Ω の電池に抵抗 $R$ をつなぐ. $R$ で使われる電力の最大値を求めよ.\n\n"
        "**問2** $x>0$ のとき, $y=\\dfrac{x}{(x^2+8)^{\\frac32}}$ が最大になる $x$ の値を求めよ.\n\n"
        "**問3** $x>0$ のとき, $R(x)=5\\log x+\\dfrac{0.1}{x}$ が最小になる $x$ の値を求めよ.")
    if answer("pr_apm"):
        st.markdown(
            "**答1** $R=2$ のとき最大で, $\\dfrac{12^2\\cdot 2}{4^2}=18$ (W).\n\n"
            "**答2** $y'=\\dfrac{8-2x^2}{(x^2+8)^{\\frac52}}$ より, $x=2$ の前後で正から負に変わる. $x=2$.\n\n"
            "**答3** $R'=\\dfrac5x-\\dfrac{0.1}{x^2}=\\dfrac{5x-0.1}{x^2}$ より $x=0.02$.")


def tab_maxmin():
    _mm_power()
    _mm_ring()
    _mm_insul()
    _mm_practice()
    st.caption(REF)


# ------------------------------------------------------------
# 平均と和
# ------------------------------------------------------------
# 波形(1周期を 0〜1 とし, 最大値を 1 とする) → (関数, 2乗の平均, 説明)
WAVE = {
    "正弦波": (lambda t: np.sin(2 * PI * t), 0.5, "\\dfrac{1}{\\sqrt2}"),
    "三角波": (lambda t: 1 - 4 * np.abs(((t + 0.25) % 1) - 0.5), 1 / 3, "\\dfrac{1}{\\sqrt3}"),
    "半波整流(正弦波の正の部分だけ)": (lambda t: np.maximum(np.sin(2 * PI * t), 0), 0.25, "\\dfrac12"),
    "方形波": (lambda t: np.where((t % 1) < 0.5, 1.0, -1.0), 1.0, "1"),
}


def _mn_rms():
    st.subheader("交流の実効値")
    st.markdown("家庭の電気は, 電圧が時間とともに正弦波で変わる**交流**である. 1周期 $T$ での電圧の平均は $0$ になってしまうので, 大きさを表すには, 電力に注目する. 抵抗 $R$ にかかる電圧が $V(t)$ のとき, 電力は $\\dfrac{V(t)^2}{R}$. その平均が, 一定の電圧 $V_e$ のときの電力 $\\dfrac{V_e^2}{R}$ と等しくなるように")
    st.latex(r"V_e=\sqrt{\frac1T\int_0^TV(t)^2\,dt}")
    st.markdown("と定め, **実効値**という. $V=V_0\\sin\\omega t$ $\\left(T=\\dfrac{2\\pi}{\\omega}\\right)$ のときは, 半角の公式を用いて")
    st.latex(r"\frac1T\int_0^TV_0^2\sin^2\omega t\,dt=\frac{V_0^2}{2T}\int_0^T(1-\cos 2\omega t)\,dt=\frac{V_0^2}2")
    st.markdown("より $V_e=\\dfrac{V_0}{\\sqrt2}$. 「$100$ V」の交流の最大値は, 約 $141$ V である.")
    nm = st.radio("波形", list(WAVE), horizontal=True, key="apn_w")
    f, m, tx = WAVE[nm]
    t = np.linspace(0, 2, 1201)
    fig = go.Figure()
    fig.add_trace(_line(t, f(t), "V / V₀", C1, 3))
    fig.add_trace(go.Scatter(x=t, y=f(t) ** 2, mode="lines", line=dict(color=C3, width=1.5), fill="tozeroy", fillcolor="rgba(44,160,44,0.18)", name="(V / V₀)²", showlegend=True))
    fig.add_trace(_line([0, 2], [m, m], "2乗の平均", C2, 2, "dash"))
    layout(fig, height=320, xlab="t / T", xrange=(0, 2), yrange=(-1.15, 1.3))
    show(fig, key="apn_fig1")
    st.markdown(f"2乗の平均は ${m:.3f}$, 実効値は $V_0$ の ${tx}$ 倍.")


def _mn_phase():
    with st.container(border=True):
        st.markdown("**例1** (交流の電力) コイルやコンデンサーのある回路では, 電流が電圧から $\\varphi$ だけずれる. $V=V_0\\sin\\omega t$, $I=I_0\\sin(\\omega t-\\varphi)$ のとき, 積を和に直す公式から")
        st.latex(r"""\begin{aligned}
VI&=\frac{V_0I_0}2\{\cos\varphi-\cos(2\omega t-\varphi)\}\\
\frac1T\int_0^TVI\,dt&=\frac{V_0I_0}{2}\cos\varphi
\end{aligned}""")
        st.markdown("$\\varphi=\\dfrac\\pi2$ のとき, 電流は流れても, 平均の電力は $0$ である. $\\cos\\varphi$ を**力率**という.")


def _mn_rod():
    st.subheader("帯電した棒がつくる電場と電位")
    st.markdown("点電荷から距離 $s$ の点では, 電場の強さは $\\dfrac{1}{s^2}$ に, 電位は $\\dfrac1s$ に比例する. 長さ $l$ の細い棒に電荷が一様に分布しているとき, 棒の延長線上で, 端から距離 $d$ の点 P を考える. 棒を細かく分け, P から距離 $s$ にある長さ $\\Delta s$ の部分の影響を**合計**すると, 比例定数を $K$ として")
    st.latex(r"""\begin{aligned}
E&=\int_d^{d+l}\frac{K}{s^2}\,ds=K\left(\frac1d-\frac1{d+l}\right)\\
V&=\int_d^{d+l}\frac Ks\,ds=K\log\frac{d+l}{d}
\end{aligned}""")
    l = st.slider("棒の長さ $l$", 0.5, 5.0, 2.0, 0.5, key="apn_l")                                # noqa: E741
    d = np.linspace(0.15, 6, 500)
    fig = go.Figure()
    fig.add_trace(_line(d, 1 / d - 1 / (d + l), "電場 E / K", C1, 3))
    fig.add_trace(_line(d, np.log((d + l) / d), "電位 V / K", C2, 3))
    fig.add_trace(_line(d, l / (d + l / 2) ** 2, "棒の中心に集めた点電荷の電場", GRAY, 1.5, "dot"))
    layout(fig, height=330, xlab="端からの距離 d", xrange=(0, 6), yrange=(0, 4))
    show(fig, key="apn_fig2")
    st.caption("遠くから見ると, 棒は点電荷と区別がつかない. 近くでは, 近い部分の影響が大きいので, 電場は点電荷より強い. また, 電位を d で微分して符号を変えると電場になる.")


def _mn_practice():
    st.subheader("練習問題")
    st.markdown(
        "**問1** 1周期 $0\\leqq t\\leqq 2$ で $V(t)=3t$ となるのこぎり波の, 平均と実効値を求めよ.\n\n"
        "**問2** $V=10\\sin\\omega t$, $I=4\\sin\\left(\\omega t-\\dfrac\\pi3\\right)$ のとき, 1周期での電力 $VI$ の平均を求めよ.\n\n"
        "**問3** 帯電した長さ $6$ の棒の端から距離 $2$ の点の電場 $E=\\displaystyle\\int_2^8\\dfrac{K}{s^2}\\,ds$ と電位 $V=\\displaystyle\\int_2^8\\dfrac Ks\\,ds$ を $K$ を用いて表せ.")
    if answer("pr_apn"):
        st.markdown(
            "**答1** 平均は $\\dfrac12\\displaystyle\\int_0^23t\\,dt=3$. 実効値は $\\sqrt{\\dfrac12\\displaystyle\\int_0^29t^2\\,dt}=\\sqrt{12}=2\\sqrt3$.\n\n"
            "**答2** $\\dfrac{10\\cdot 4}{2}\\cos\\dfrac\\pi3=10$.\n\n"
            "**答3** $E=K\\left(\\dfrac12-\\dfrac18\\right)=\\dfrac38K$, $V=K\\log\\dfrac82=2K\\log 2$.")


def tab_mean():
    _mn_rms()
    _mn_phase()
    _mn_rod()
    _mn_practice()
    st.caption(REF)


# ------------------------------------------------------------
# 1階微分方程式のモデル
# ------------------------------------------------------------
def _md_steps():
    st.subheader("モデルを作る手順")
    st.markdown("現象を微分方程式で表し, 解いて, 実際と比べることを**モデル化**という.\n\n1. 何を変数にするかを決め, 変化の割合についての**仮定**を言葉で書く.\n2. 仮定を微分方程式で表す.\n3. 微分方程式を解く.\n4. 解の意味を考え, 実際のデータと比べる. 合わなければ仮定を見直す.")


def _md_sense():
    st.subheader("刺激と感覚")
    st.markdown("暗い部屋でろうそくを1本増やすと, とても明るくなったと感じる. 明るい部屋で1本増やしても, ほとんど変わらない. そこで, 刺激の強さ $s$ が $\\Delta s$ だけ増えたときの感覚 $r$ の変化は, 増えた**割合** $\\dfrac{\\Delta s}{s}$ に比例すると仮定する.")
    st.latex(r"\frac{dr}{ds}=\frac ks\quad\text{より}\quad r=k\log\frac{s}{s_0}")
    st.markdown("$s_0$ は, 感じることのできる最も弱い刺激($r=0$)である. これを**ウェーバー・フェヒナーの法則**という. 刺激が2倍, 4倍, 8倍になると, 感覚は同じ量ずつ増える. 音の大きさを表すデシベルや, 星の等級も, このように対数で決められている.")


def _md_ad():
    st.subheader("広告と売り上げ")
    st.markdown("ある商品の売り上げ(1か月あたり)を $S(t)$ とする. 次の2つを仮定する.\n\n- 広告をしないと, 売り上げはそのときの量に比例して減る(比例定数 $\\lambda$).\n- 広告の効果は, まだ買っていない人の割合 $1-\\dfrac SM$ に比例する($M$ は売り上げの上限, 比例定数は広告の量で決まる $a$).")
    st.latex(r"\frac{dS}{dt}=a\left(1-\frac SM\right)-\lambda S=a-bS\qquad\left(b=\frac aM+\lambda\right)")
    st.markdown("これは1階線形微分方程式で, 解は $S=\\dfrac ab+Ce^{-bt}$. 広告を続けると, 売り上げは $M$ ではなく $\\dfrac ab$ に近づく.")
    c1, c2 = st.columns(2)
    with c1:
        a = st.slider("広告の強さ $a$", 5.0, 60.0, 30.0, 5.0, key="apo_a")
    with c2:
        te = st.slider("広告をやめる時刻(月)", 1.0, 12.0, 6.0, 1.0, key="apo_t")
    M, lam, s0 = 100.0, 0.15, 20.0
    b = a / M + lam
    t = np.linspace(0, 18, 721)
    on = lambda z: a / b + (s0 - a / b) * np.exp(-b * z)      # noqa: E731
    s = np.where(t <= te, on(np.minimum(t, te)), on(te) * np.exp(-lam * np.maximum(t - te, 0)))
    fig = go.Figure()
    fig.add_trace(_line(t, s, "売り上げ S", C1, 3.5))
    fig.add_trace(_line(t, s0 * np.exp(-lam * t), "広告をしない場合", GRAY, 2, "dot"))
    fig.add_trace(_line([0, 18], [a / b, a / b], "広告を続けたときの極限", C4, 1.5, "dash"))
    layout(fig, height=340, xlab="t (月)", ylab="S", xrange=(0, 18), yrange=(0, 100))
    show(fig, key="apo_fig1")
    st.markdown(f"$M=100,\\ \\lambda=0.15,\\ S(0)=20$ のとき, 広告を続けると ${a / b:.1f}$ に近づく. 広告を2倍にしても, 売り上げは2倍にはならない.")


def _md_ads():
    st.subheader("固体の表面への吸着")
    st.markdown("気体の分子が固体の表面にくっつくことを**吸着**という. 触媒のはたらきを知るために重要な現象である. 表面のうち分子でおおわれた割合を $\\theta$ とする. くっつく速さは空いている割合 $1-\\theta$ と圧力 $p$ に比例し, はなれる速さは $\\theta$ に比例すると仮定すると")
    st.latex(r"\frac{d\theta}{dt}=k_1p(1-\theta)-k_2\theta")
    st.markdown("広告のモデルと**同じ形**の方程式である. 十分に時間がたつと $\\dfrac{d\\theta}{dt}=0$ となり, $K=\\dfrac{k_1}{k_2}$ とおくと")
    st.latex(r"\theta=\frac{Kp}{1+Kp}")
    st.markdown("が得られる. これを**ラングミュアの吸着等温式**という. 圧力を上げても, 表面が埋まってしまうと, それ以上は吸着しない.")


def _md_practice():
    st.subheader("練習問題")
    st.markdown(
        "**問1** $\\dfrac{dr}{ds}=\\dfrac ks$, $r(1)=0$, $r(10)=20$ のとき, $r(1000)$ を求めよ.\n\n"
        "**問2** 売り上げ $S$ が $\\dfrac{dS}{dt}=24-0.4S$, $S(0)=10$ を満たす. (1) $S$ を求めよ.　(2) $t\\to\\infty$ のときの極限値を求めよ.\n\n"
        "**問3** $\\dfrac{d\\theta}{dt}=3(1-\\theta)-\\theta$, $\\theta(0)=0$ を解け.")
    if answer("pr_apo"):
        st.markdown(
            "**答1** $r=k\\log s$ で, $k\\log 10=20$. $r(1000)=k\\log 10^3=3\\cdot 20=60$.\n\n"
            "**答2** (1) 一般解は $S=60+Ce^{-0.4t}$. $S(0)=10$ より $S=60-50e^{-0.4t}$. (2) $60$.\n\n"
            "**答3** $\\dfrac{d\\theta}{dt}=3-4\\theta$ より $\\theta=\\dfrac34(1-e^{-4t})$.")


def tab_models():
    _md_steps()
    _md_sense()
    _md_ad()
    _md_ads()
    _md_practice()
    st.caption(REF)


# ------------------------------------------------------------
# フィンの温度
# ------------------------------------------------------------
def _fn_eq():
    st.subheader("フィンの中の熱の流れ")
    st.markdown("エンジンや CPU の冷却器には, 熱を逃がすために薄い板や棒(**フィン**)がついている. 根元から距離 $x$ の位置での, 外気との温度の差を $y(x)$ とする. 断面積を $A$, 断面の周の長さを $P$, フィンの熱伝導率を $k$, 表面の熱伝達率を $h$ とする.")
    st.markdown("- 断面を通って $x$ の正の向きに流れる熱は, 1秒あたり $-kA\\dfrac{dy}{dx}$.\n- 長さ $\\Delta x$ の部分の表面から空気へ逃げる熱は, 1秒あたり $hP\\Delta x\\cdot y$.")
    st.markdown("温度が時間によって変わらない状態(**定常状態**)では, 長さ $\\Delta x$ の部分に入る熱と出る熱が等しいので")
    st.latex(r"kA\frac{d^2y}{dx^2}=hPy\quad\text{より}\quad\frac{d^2y}{dx^2}-m^2y=0\qquad\left(m=\sqrt{\frac{hP}{kA}}\right)")
    st.markdown("ばねの運動と似ているが, 符号がちがう. 特性方程式 $\\lambda^2-m^2=0$ の解は $\\pm m$ で, 一般解は $y=C_1e^{mx}+C_2e^{-mx}$. 振動はしない.")
    st.warning("ばねの問題では $x=0$ での値と微分係数(**初期条件**)を与えた. ここでは, 両端 $x=0$ と $x=L$ での条件(**境界条件**)から $C_1,\\ C_2$ を決める.")


def _fn_bc():
    with st.container(border=True):
        st.markdown("**例1** (とても長いフィン) 根元で $y(0)=y_0$, 先端では $x\\to\\infty$ のとき $y\\to 0$ とする. $C_1=0$ でなければならないので $y=y_0e^{-mx}$.")
    with st.container(border=True):
        st.markdown("**例2** (先端から熱が逃げないフィン) $y(0)=y_0$, $y'(L)=0$ とする. $y'(L)=mC_1e^{mL}-mC_2e^{-mL}=0$ と $C_1+C_2=y_0$ から")
        st.latex(r"y=y_0\,\frac{e^{m(L-x)}+e^{-m(L-x)}}{e^{mL}+e^{-mL}}")
    c1, c2 = st.columns(2)
    with c1:
        m = st.slider("$m$", 0.0, 5.0, 1.5, 0.1, key="apf_m")
    with c2:
        L = st.slider("長さ $L$", 0.5, 3.0, 2.0, 0.1, key="apf_L")
    x = np.linspace(0, L, 300)
    fig = go.Figure()
    fig.add_trace(_line(x, np.cosh(m * (L - x)) / np.cosh(m * L), "長さ L のフィン", C2, 3.5))
    z = np.linspace(0, 3, 300)
    fig.add_trace(_line(z, np.exp(-m * z), "とても長いフィン", GRAY, 2, "dot"))
    layout(fig, height=330, xlab="根元からの距離 x", ylab="y / y₀", xrange=(0, 3), yrange=(0, 1.08))
    show(fig, key="apf_fig")
    e = float(np.tanh(m * L) / (m * L)) if m > 0 else 1.0
    st.markdown(f"フィン全体が根元と同じ温度であるときと比べて, 逃げる熱は ${100 * e:.0f}$ %(**フィン効率**).")
    st.markdown("フィン効率は, 温度の平均 $\\dfrac{1}{L}\\displaystyle\\int_0^L\\dfrac{y}{y_0}\\,dx=\\dfrac{1}{mL}\\cdot\\dfrac{e^{mL}-e^{-mL}}{e^{mL}+e^{-mL}}$ である. 長くしすぎると, 先のほうは冷えていて役に立たない. 熱を伝えやすい($k$ が大きい)材料では $m$ が小さく, 効率がよい.")


def _fn_practice():
    st.subheader("練習問題")
    st.markdown(
        "**問1** $\\dfrac{d^2y}{dx^2}=9y$ の解で, $y(0)=50$, $x\\to\\infty$ のとき $y\\to 0$ となるものを求めよ.\n\n"
        "**問2** $\\dfrac{d^2y}{dx^2}=y$, $y(0)=6$, $y'(\\log 2)=0$ を満たす解を求めよ.\n\n"
        "**問3** 表面から熱が逃げない棒では $h=0$ である. $\\dfrac{d^2y}{dx^2}=0$, $y(0)=80$, $y(4)=20$ を満たす解を求めよ.")
    if answer("pr_apf"):
        st.markdown(
            "**答1** $y=C_1e^{3x}+C_2e^{-3x}$. $C_1=0,\\ C_2=50$ より $y=50e^{-3x}$.\n\n"
            "**答2** $C_1+C_2=6$, $2C_1-\\dfrac12C_2=0$ より $C_1=\\dfrac65,\\ C_2=\\dfrac{24}5$. $y=\\dfrac65(e^x+4e^{-x})$.\n\n"
            "**答3** $y=80-15x$. 温度は直線的に下がる.")


def tab_fin():
    _fn_eq()
    _fn_bc()
    _fn_practice()
    st.caption(REF)


# ------------------------------------------------------------
# ラプラスの方程式
# ------------------------------------------------------------
HARM = {
    "$x^2-y^2$": (lambda x, y: x * x - y * y, True),
    "$xy$": (lambda x, y: x * y, True),
    "$e^x\\cos y$": (lambda x, y: np.exp(x) * np.cos(y), True),
    "$\\log(x^2+y^2)$": (lambda x, y: np.log(x * x + y * y + 0.02), True),
    "$x^2+y^2$": (lambda x, y: x * x + y * y, False),
}


def _lp_def():
    st.subheader("熱がつりあった状態")
    st.markdown("薄い板の温度を $T(x,\\ y)$ とする. 熱は温度の高いほうから低いほうへ流れ, $x$ 軸の向きの流れの強さは $-k\\dfrac{\\partial T}{\\partial x}$, $y$ 軸の向きは $-k\\dfrac{\\partial T}{\\partial y}$ である($k$ は熱伝導率). 小さな長方形に入る熱と出る熱の差を考えると, 温度が時間によって変わらない**定常状態**では")
    st.latex(r"\frac{\partial^2T}{\partial x^2}+\frac{\partial^2T}{\partial y^2}=0")
    st.markdown("が成り立つ. これを**ラプラスの方程式**といい, これを満たす関数を**調和関数**という. 電荷のない場所の電位も, 同じ方程式を満たす. 同じ方程式なので, 温度の問題の答えは, そのまま電位の問題の答えになる.")
    st.markdown("$T_{xx}>0$ ならば $T_{yy}<0$ である. $x$ 軸の向きに谷の形をしていれば, $y$ 軸の向きには山の形をしている. したがって, 熱源のない板の内部で, 温度が($T_{xx}>0,\\ T_{yy}>0$ となるような)極小になることはない.")


def _lp_fig():
    n = st.radio("関数", list(HARM), horizontal=True, key="apl_f")
    T, ok = HARM[n]
    c1, c2, c3 = st.columns(3)
    with c1:
        a = st.slider("円の中心の $x$ 座標", -1.0, 1.0, 0.8, 0.1, key="apl_a")
    with c2:
        b = st.slider("円の中心の $y$ 座標", -1.0, 1.0, 0.6, 0.1, key="apl_b")
    with c3:
        r = st.slider("円の半径", 0.1, 0.9, 0.5, 0.1, key="apl_r")
    w = np.linspace(0, 2 * PI, 361)
    fig = go.Figure()
    fig.add_trace(contour(T, (-2, 2), (-2, 2)))
    fig.add_trace(_line(a + r * np.cos(w), b + r * np.sin(w), "円", C2, 3))
    fig.add_trace(_dot(a, b, "中心"))
    layout(fig, height=420, xlab="x", ylab="y", xrange=(-2, 2), yrange=(-2, 2), equal=True)
    show(fig, key="apl_fig")
    m = float(np.mean(T(a + r * np.cos(w[:-1]), b + r * np.sin(w[:-1]))))
    st.markdown(f"円周の上の値の平均は ${m:.3f}$, 中心での値は ${float(T(a, b)):.3f}$.")
    if ok:
        st.caption("調和関数では, 円周の上の平均が中心での値に等しい(平均値の性質). まわりとつりあっている, ということである." + (" ただし, log(x²+y²) は原点で定義されないので, 円の内部に原点を含むときは成り立たない." if "log" in n else ""))
    else:
        st.caption("この関数は調和関数ではないので, 平均と中心での値がちがう.")


def _lp_radial():
    with st.container(border=True):
        st.markdown("**例1** (管の壁の温度) 温度が原点からの距離 $r=\\sqrt{x^2+y^2}$ だけで決まるとき, 補章「合成関数の微分法(極座標)」の結果から $T_{xx}+T_{yy}=\\dfrac{d^2T}{dr^2}+\\dfrac1r\\dfrac{dT}{dr}$ なので")
        st.latex(r"\frac{d^2T}{dr^2}+\frac1r\frac{dT}{dr}=\frac1r\frac{d}{dr}\left(r\frac{dT}{dr}\right)=0")
        st.markdown("よって $r\\dfrac{dT}{dr}=A$ (定数), $T=A\\log r+B$. 内側の半径 $r_1$ で $T_1$, 外側の半径 $r_2$ で $T_2$ のとき")
        st.latex(r"T=T_1+(T_2-T_1)\,\frac{\log\frac{r}{r_1}}{\log\frac{r_2}{r_1}}")


def _lp_practice():
    st.subheader("練習問題")
    st.markdown(
        "**問1** 次の関数が調和関数かどうかを調べよ. (1) $x^3-3xy^2$　(2) $e^{-2x}\\sin 2y$　(3) $x^2y$\n\n"
        "**問2** 内側の半径が $1$, 外側の半径が $9$ の管の壁で, 内側の温度が $100$ ℃, 外側の温度が $20$ ℃ である. $T=A\\log r+B$ として, $r=3$ での温度を求めよ.")
    if answer("pr_apl"):
        st.markdown(
            "**答1** (1) $6x-6x=0$ なので調和関数. (2) $4e^{-2x}\\sin 2y-4e^{-2x}\\sin 2y=0$ なので調和関数. (3) $2y+0=2y$ なので調和関数ではない.\n\n"
            "**答2** $B=100$, $A\\log 9+100=20$ より $A\\log 3=-40$. $r=3$ では $100-40=60$ (℃). 直線的に下がる場合($80$ ℃)とはちがう.")


def tab_laplace():
    _lp_def()
    _lp_fig()
    _lp_radial()
    _lp_practice()
    st.caption(REF)


# ------------------------------------------------------------
# 円管の流量, 帯電した円板
# ------------------------------------------------------------
def _pp_flow():
    st.subheader("円管を流れる水の量")
    st.markdown("半径 $a$ の円管の中を水がゆっくり流れるとき, 壁では水がくっついて止まり, 中心ほど速い. 中心からの距離を $r$ とすると, 速さは $u=U\\left(1-\\dfrac{r^2}{a^2}\\right)$ となることが知られている($U$ は中心での速さ). 1秒間に断面 $D:x^2+y^2\\leqq a^2$ を通る水の体積(**流量**)は, 小さな面積 $dxdy$ を通る量 $u\\,dxdy$ の合計なので")
    st.latex(r"""\begin{aligned}
Q&=\iint_Du\,dxdy\\
&=\int_0^{2\pi}\left\{\int_0^aU\left(1-\frac{r^2}{a^2}\right)r\,dr\right\}d\theta\\
&=2\pi U\left[\frac{r^2}2-\frac{r^4}{4a^2}\right]_0^a=\frac{\pi a^2U}2
\end{aligned}""")
    st.markdown("断面積 $\\pi a^2$ で割ると, 平均の速さは $\\dfrac U2$. 半径の方向だけで平均すると $\\dfrac1a\\displaystyle\\int_0^au\\,dr=\\dfrac23U$ となり, 正しくない. 壁に近い, 遅い部分の**面積が広い**ためである.")
    st.markdown("分布の形を変えて $u=U\\left\\{1-\\left(\\dfrac ra\\right)^n\\right\\}$ とすると, 平均の速さも変わる.")
    n = st.slider("$n$", 1, 20, 2, 1, key="apq_n")
    r = np.linspace(-1, 1, 401)
    m = n / (n + 2)
    fig = go.Figure()
    fig.add_trace(go.Scatter(x=1 - np.abs(r) ** n, y=r, mode="lines", line=dict(color=C1, width=3.5), name="速さ u / U", showlegend=True))
    fig.add_trace(_line([m, m], [-1, 1], "平均の速さ", C2, 2, "dash"))
    layout(fig, height=320, xlab="u / U", ylab="中心からの位置 r / a", xrange=(0, 1.1), yrange=(-1.05, 1.05))
    show(fig, key="apq_fig1")
    st.markdown(f"平均の速さは $\\dfrac{{n}}{{n+2}}U={m:.3f}\\,U$.")
    st.caption("流れが速くなって乱れると(乱流), 分布は n の大きいときのように平らになり, 平均の速さは中心の速さに近づく.")


def _pp_disk():
    st.subheader("帯電した円板の電位")
    st.markdown("半径 $a$ の円板に電荷が一様に分布している. 中心の真上, 高さ $h$ の点 P の電位は, 円板の点 $(x,\\ y)$ から P までの距離 $\\sqrt{x^2+y^2+h^2}$ の逆数を合計して, 比例定数を $K$ とすると")
    st.latex(r"""\begin{aligned}
V&=\iint_D\frac{K}{\sqrt{x^2+y^2+h^2}}\,dxdy\\
&=2\pi K\int_0^a\frac{r}{\sqrt{r^2+h^2}}\,dr\\
&=2\pi K\left(\sqrt{a^2+h^2}-h\right)
\end{aligned}""")
    st.markdown("電場の強さは $E=-\\dfrac{dV}{dh}=2\\pi K\\left(1-\\dfrac{h}{\\sqrt{a^2+h^2}}\\right)$. 円板に近づくと($h\\to +0$) $2\\pi K$ に近づき, 半径によらない.")
    a = st.slider("円板の半径 $a$", 0.5, 5.0, 2.0, 0.5, key="apq_a")
    h = np.linspace(0, 6, 400)
    fig = go.Figure()
    fig.add_trace(_line(h, 1 - h / np.sqrt(a * a + h * h), "電場 E / (2πK)", C1, 3.5))
    hh = np.linspace(0.2, 6, 300)
    fig.add_trace(_line(hh, np.minimum(a * a / (2 * hh * hh), 3), "中心に集めた点電荷", GRAY, 2, "dot"))
    layout(fig, height=300, xlab="高さ h", ylab="E / (2πK)", xrange=(0, 6), yrange=(0, 1.3))
    show(fig, key="apq_fig2")


def _pp_practice():
    st.subheader("練習問題")
    st.markdown(
        "**問1** 半径 $2$ の円管で, 中心から距離 $r$ での速さが $u=12-3r^2$ のとき, 流量と平均の速さを求めよ.\n\n"
        "**問2** $D:x^2+y^2\\leqq 9$ のとき, $\\displaystyle\\iint_D\\dfrac{1}{\\sqrt{x^2+y^2+16}}\\,dxdy$ を求めよ.\n\n"
        "**問3** 半径 $a$ の円板の温度が, 中心からの距離 $r$ で $T=T_0\\left(1-\\dfrac ra\\right)$ と表されるとき, 円板全体の温度の平均を求めよ.")
    if answer("pr_apq"):
        st.markdown(
            "**答1** $2\\pi\\displaystyle\\int_0^2(12-3r^2)r\\,dr=2\\pi(24-12)=24\\pi$. 平均の速さは $\\dfrac{24\\pi}{4\\pi}=6$.\n\n"
            "**答2** $2\\pi\\Bigl[\\sqrt{r^2+16}\\Bigr]_0^3=2\\pi(5-4)=2\\pi$.\n\n"
            "**答3** $\\dfrac{1}{\\pi a^2}\\cdot 2\\pi T_0\\displaystyle\\int_0^a\\left(1-\\dfrac ra\\right)r\\,dr=\\dfrac{2T_0}{a^2}\\cdot\\dfrac{a^2}6=\\dfrac{T_0}3$.")


def tab_pipe():
    _pp_flow()
    _pp_disk()
    _pp_practice()
    st.caption(REF)
