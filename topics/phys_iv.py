"""数学IV の物理への応用: 慣性モーメント, マクスウェル分布(3章2節)"""
import numpy as np
import plotly.graph_objects as go
import streamlit as st

from common import C1, C2, C3, C4, layout, show
from topics.int_basic import _dot, _line
from topics.phys_iia import REF
from topics.practice import answer

PI = float(np.pi)
G = 9.8


# ------------------------------------------------------------
# 慣性モーメント
# ------------------------------------------------------------
def _in_def():
    st.subheader("慣性モーメント")
    st.markdown("直線運動では, 質量が大きいほど動かしにくい. 回転運動で質量の役目をするのが**慣性モーメント** $I$ である. 軸から距離 $l$ にある小さな部分の質量を $dm$ とすると, $I$ は $l^2dm$ の合計である. $xy$ 平面上の薄い板 $D$ (面密度 $\\rho$)を, 原点を通り板に垂直な軸($z$ 軸)のまわりに回すとき")
    st.latex(r"I_z=\iint_D(x^2+y^2)\,\rho\,dxdy")
    st.markdown("質量は $M=\\displaystyle\\iint_D\\rho\\,dxdy$. 角速度 $\\omega$ で回るときの運動エネルギーは $\\dfrac12I\\omega^2$ である.")
    with st.container(border=True):
        st.markdown("**例1** (円板) 半径 $a$ の一様な円板を, 中心を通り板に垂直な軸のまわりに回す. $\\rho=\\dfrac{M}{\\pi a^2}$ なので, 極座標を用いて")
        st.latex(r"I=\frac{M}{\pi a^2}\int_0^{2\pi}\left\{\int_0^ar^2\cdot r\,dr\right\}d\theta=\frac{M}{\pi a^2}\cdot\frac{\pi a^4}{2}=\frac12Ma^2")
    with st.container(border=True):
        st.markdown("**例2** (長方形の板) 2辺の長さが $a,\\ b$ の一様な板を, 中心を通り板に垂直な軸のまわりに回す. $\\rho=\\dfrac{M}{ab}$ なので")
        st.latex(r"I=\frac{M}{ab}\int_{-\frac a2}^{\frac a2}\left\{\int_{-\frac b2}^{\frac b2}(x^2+y^2)\,dy\right\}dx=\frac{M}{12}(a^2+b^2)")
        st.markdown("$b\\to 0$ とすると, 長さ $a$ の細い棒の慣性モーメント $\\dfrac{1}{12}Ma^2$ になる.")


def _in_perp():
    st.subheader("薄い板の性質")
    st.markdown("$x$ 軸, $y$ 軸のまわりに回すときは, 軸からの距離がそれぞれ $|y|,\\ |x|$ なので")
    st.latex(r"I_x=\iint_Dy^2\rho\,dxdy,\qquad I_y=\iint_Dx^2\rho\,dxdy,\qquad I_z=I_x+I_y")
    st.markdown("例えば円板では, 対称性から $I_x=I_y$ なので, 直径のまわりの慣性モーメントは, 計算しなくても $\\dfrac12\\cdot\\dfrac12Ma^2=\\dfrac14Ma^2$ とわかる.")


def _in_axis():
    st.subheader("平行軸の定理")
    st.markdown("重心 G を通る軸のまわりの慣性モーメントを $I_G$ とする. それと平行で, 距離 $h$ だけ離れた軸のまわりの慣性モーメントは")
    st.latex(r"I=I_G+Mh^2")
    with st.container(border=True):
        st.markdown("**証明** (薄い板, 軸は板に垂直) 重心を原点にとり, 軸の位置を $(h,\\ 0)$ とすると")
        st.latex(r"""\begin{aligned}
I&=\iint_D\{(x-h)^2+y^2\}\rho\,dxdy\\
&=\iint_D(x^2+y^2)\rho\,dxdy\\
&\quad-2h\iint_Dx\rho\,dxdy+h^2\iint_D\rho\,dxdy
\end{aligned}""")
        st.markdown("重心が原点なので第2項の積分は $0$. よって $I=I_G+Mh^2$.")
    h = st.slider("重心から軸までの距離 $\\dfrac hL$ (長さ $L$ の棒)", 0.0, 0.5, 0.5, 0.05, key="phi_h")
    u = np.linspace(0, 0.5, 100)
    fig = go.Figure()
    fig.add_trace(_line(u, 1 / 12 + u * u, "I / (ML²)", C1, 3))
    fig.add_trace(_line([0, 0.5], [1 / 12, 1 / 12], "重心を通る軸", C4, 1.5, "dash"))
    fig.add_trace(_dot(h, 1 / 12 + h * h, "選んだ軸"))
    layout(fig, height=300, xlab="h / L", ylab="I / (ML²)", xrange=(0, 0.52), yrange=(0, 0.38))
    show(fig, key="phi_fig1")
    st.markdown(f"$I={1 / 12 + h * h:.4f}\\,ML^2$. 重心を通る軸のまわりが最も小さく, 棒の端($h=\\dfrac L2$)では $\\dfrac13ML^2$ になる.")


# 名前 → I/(M a^2)
BODY = {"輪 (I = Ma²)": 1.0, "円板・円柱 (I = Ma²/2)": 0.5, "球 (I = 2Ma²/5)": 0.4}


def _in_roll():
    st.subheader("斜面を転がる競走")
    st.markdown("水平面と角 $\\varphi$ をなす斜面を, 半径 $a$, 質量 $M$ の物体が**すべらずに**転がる. 摩擦力を $F$, 重心の速度を $v$, 角速度を $\\omega$ とすると")
    st.latex(r"M\frac{dv}{dt}=Mg\sin\varphi-F,\qquad I\frac{d\omega}{dt}=aF,\qquad v=a\omega")
    st.markdown("$F$ と $\\omega$ を消去すると, 加速度は")
    st.latex(r"\frac{dv}{dt}=\frac{g\sin\varphi}{1+\dfrac{I}{Ma^2}}")
    st.markdown("となり, 質量や半径にはよらず, **形だけで決まる**.")
    c1, c2 = st.columns(2)
    with c1:
        d = st.slider("斜面の角 $\\varphi$ (度)", 5, 30, 15, 1, key="phi_d")
    with c2:
        t = st.slider("時刻 $t$ (秒)", 0.0, 2.0, 1.0, 0.1, key="phi_t")
    g = G * float(np.sin(np.radians(d)))
    u = np.linspace(0, 2, 100)
    fig = go.Figure()
    txt = []
    for (nm, k), c in zip(BODY.items(), (C3, C1, C2)):
        a = g / (1 + k)
        fig.add_trace(_line(u, a * u * u / 2, nm, c, 3))
        fig.add_trace(_dot(t, a * t * t / 2, None, c))
        txt.append(f"{nm.split(' ')[0]} ${a * t * t / 2:.2f}$ m")
    fig.add_trace(_line(u, g * u * u / 2, "摩擦なしですべる物体", C4, 1.5, "dash"))
    layout(fig, height=360, xlab="t (秒)", ylab="進んだ距離 (m)", xrange=(0, 2), yrange=(0, 2.1 * g))
    show(fig, key="phi_fig2")
    st.markdown(f"$t={t:.1f}$ 秒までに進む距離: " + ", ".join(txt) + ".")
    st.caption("質量が軸から遠くに集まっている輪が最も遅い. エネルギーが回転のほうにも使われるからである.")
    with st.container(border=True):
        st.markdown("**例3** (球) 半径 $a$ の一様な球を, 中心を通る軸に垂直な薄い円板に分ける. 中心から $z$ の位置の円板は, 半径の2乗が $a^2-z^2$, 質量が $\\rho\\pi(a^2-z^2)dz$ なので, 例1から慣性モーメントは $\\dfrac12\\rho\\pi(a^2-z^2)^2dz$. これを合計して")
        st.latex(r"I=\frac{\pi\rho}2\int_{-a}^a(a^2-z^2)^2\,dz=\frac{8}{15}\pi\rho a^5=\frac25Ma^2\qquad\left(M=\frac43\pi a^3\rho\right)")


def _in_practice():
    st.subheader("練習問題")
    st.markdown(
        "**問1** 内半径 $b$, 外半径 $a$ の一様な円環状の板(質量 $M$)の, 中心を通り板に垂直な軸のまわりの慣性モーメントを求めよ.\n\n"
        "**問2** 半径 $a$, 質量 $M$ の一様な円板を, 円周上の1点を通り板に垂直な軸のまわりに回すときの慣性モーメントを求めよ.\n\n"
        "**問3** 3点 $(0,\\ 0),\\ (a,\\ 0),\\ (0,\\ a)$ を頂点とする一様な三角形の板(質量 $M$)の, 原点を通り板に垂直な軸のまわりの慣性モーメントを求めよ.")
    if answer("pr_phi"):
        st.markdown(
            "**答1** $\\rho=\\dfrac{M}{\\pi(a^2-b^2)}$. $I=\\rho\\cdot 2\\pi\\cdot\\dfrac{a^4-b^4}{4}=\\dfrac12M(a^2+b^2)$.\n\n"
            "**答2** 平行軸の定理で $h=a$ として $\\dfrac12Ma^2+Ma^2=\\dfrac32Ma^2$.\n\n"
            "**答3** $\\rho=\\dfrac{2M}{a^2}$. $\\displaystyle\\iint_Dx^2\\,dxdy=\\int_0^ax^2(a-x)\\,dx=\\dfrac{a^4}{12}$ で, $y^2$ の積分も同じ値なので $I=\\dfrac{2M}{a^2}\\cdot\\dfrac{a^4}{6}=\\dfrac13Ma^2$.")


def tab_inertia():
    _in_def()
    _in_perp()
    _in_axis()
    _in_roll()
    _in_practice()
    st.caption(REF)


# ------------------------------------------------------------
# マクスウェル分布
# ------------------------------------------------------------
GAS = {"水素 $\\mathrm{H_2}$": 2.0, "ヘリウム $\\mathrm{He}$": 4.0, "窒素 $\\mathrm{N_2}$": 28.0, "二酸化炭素 $\\mathrm{CO_2}$": 44.0}


def _mx_def():
    st.subheader("気体分子の速度の分布")
    st.markdown("気体の分子は, さまざまな速度で飛び回っている. 速度の1つの成分 $v_x$ が $v_x$ と $v_x+dv_x$ の間にある分子の割合は, 分子の質量を $m$, 絶対温度を $T$, ボルツマン定数を $k$ とすると, $Ae^{-\\frac{mv_x^2}{2kT}}dv_x$ と表される. 割合の合計は $1$ なので")
    st.latex(r"A\int_{-\infty}^\infty e^{-\alpha x^2}dx=1\qquad\left(\alpha=\frac{m}{2kT}\right)")
    st.markdown("**広義積分**で学んだ $\\displaystyle\\int_{-\\infty}^\\infty e^{-x^2}dx=\\sqrt\\pi$ から, $\\displaystyle\\int_{-\\infty}^\\infty e^{-\\alpha x^2}dx=\\sqrt{\\dfrac\\pi\\alpha}$. よって $A=\\sqrt{\\dfrac\\alpha\\pi}$ と決まる.")


def _mx_speed():
    st.subheader("速さの分布")
    st.markdown("3つの成分 $(v_x,\\ v_y,\\ v_z)$ を座標とする空間で考える. 3つの成分の分布は互いに無関係なので, 割合は積 $A^3e^{-\\alpha(v_x^2+v_y^2+v_z^2)}$ になり, 速さ $v=\\sqrt{v_x^2+v_y^2+v_z^2}$ だけで決まる. 速さが $v$ と $v+dv$ の間の分子は, 半径 $v$, 厚さ $dv$ の**球殻**の中にある. その体積はおよそ $4\\pi v^2dv$ なので, 速さの分布は")
    st.latex(r"f(v)=4\pi\left(\frac\alpha\pi\right)^{\frac32}v^2e^{-\alpha v^2}\qquad(v\geqq 0)")
    st.markdown("となる. これを**マクスウェル分布**という. 平面の極座標で $dxdy$ が $r\\,drd\\theta$ になったのと同じように, 空間では $4\\pi v^2$ が現れる.")
    name = st.radio("気体", list(GAS), index=2, horizontal=True, key="phm_g")
    T = st.slider("温度 (℃)", -100, 1000, 25, 25, key="phm_T")
    al = GAS[name] * 1e-3 / (2 * 8.314 * (T + 273.15))
    v = np.linspace(0, 4000, 800)
    f = lambda a: 4 * PI * (a / PI) ** 1.5 * v ** 2 * np.exp(-a * v ** 2) * 1000   # noqa: E731
    vp, vm, vr = al ** -0.5, 2 / float(np.sqrt(PI * al)), float(np.sqrt(1.5 / al))
    xm = 4000 if vp > 1300 else 2000
    y = f(al)
    fig = go.Figure()
    fig.add_trace(_line(v, y, "f(v)", C1, 3.5))
    top = float(np.max(y))
    for s, nm, c in ((vp, "最も多い速さ", C2), (vm, "平均の速さ", C3), (vr, "2乗平均の平方根", C4)):
        fig.add_trace(_line([s, s], [0, top * 1.1], nm, c, 1.8, "dash"))
    layout(fig, height=380, xlab="速さ v (m/s)", ylab="f(v) × 1000", xrange=(0, xm), yrange=(0, 1.15 * top))
    show(fig, key="phm_fig")
    st.markdown(f"最も多い速さ ${vp:.0f}$, 平均の速さ ${vm:.0f}$, 2乗平均の平方根 ${vr:.0f}$ (m/s).")
    st.caption("温度が高いほど, また分子が軽いほど, 分布は右へ広がる.")


def _mx_mean():
    st.subheader("平均の計算")
    st.markdown("最も多い速さは $f'(v)=0$ から $v=\\dfrac{1}{\\sqrt\\alpha}=\\sqrt{\\dfrac{2kT}{m}}$. 平均の速さは, $\\alpha v^2=s$ とおいて")
    st.latex(r"""\begin{aligned}
\overline v&=\int_0^\infty vf(v)\,dv=4\pi\left(\frac\alpha\pi\right)^{\frac32}\int_0^\infty v^3e^{-\alpha v^2}dv\\
&=4\pi\left(\frac\alpha\pi\right)^{\frac32}\cdot\frac{1}{2\alpha^2}=\frac{2}{\sqrt{\pi\alpha}}=\sqrt{\frac{8kT}{\pi m}}
\end{aligned}""")
    st.markdown("速さの2乗の平均は, 部分積分で $\\displaystyle\\int_0^\\infty v^4e^{-\\alpha v^2}dv=\\dfrac{3}{8\\alpha^2}\\sqrt{\\dfrac\\pi\\alpha}$ となることから")
    st.latex(r"\overline{v^2}=\frac{3}{2\alpha}=\frac{3kT}{m},\qquad\frac12m\overline{v^2}=\frac32kT")
    st.markdown("分子1個の平均の運動エネルギーは, 気体の種類によらず, 絶対温度に比例する.")


def _mx_practice():
    st.subheader("練習問題")
    st.markdown(
        "**問1** $\\displaystyle\\int_0^\\infty e^{-4x^2}dx$ と $\\displaystyle\\int_0^\\infty x^3e^{-4x^2}dx$ の値を求めよ.\n\n"
        "**問2** $\\displaystyle\\int_0^\\infty v^2e^{-\\alpha v^2}dv=\\dfrac{1}{4\\alpha}\\sqrt{\\dfrac\\pi\\alpha}$ を示し, マクスウェル分布の $f(v)$ が $\\displaystyle\\int_0^\\infty f(v)\\,dv=1$ を満たすことを確かめよ.\n\n"
        "**問3** 同じ温度の水素(分子量 $2$)と酸素(分子量 $32$)では, 分子の平均の速さの比はいくらか.")
    if answer("pr_phm"):
        st.markdown(
            "**答1** $2x=t$ とおくと $\\dfrac12\\cdot\\dfrac{\\sqrt\\pi}{2}=\\dfrac{\\sqrt\\pi}{4}$. $4x^2=s$ とおくと $\\dfrac{1}{32}\\displaystyle\\int_0^\\infty se^{-s}ds=\\dfrac1{32}$.\n\n"
            "**答2** $\\displaystyle\\int_0^\\infty v\\cdot ve^{-\\alpha v^2}dv=\\left[-\\dfrac{v}{2\\alpha}e^{-\\alpha v^2}\\right]_0^\\infty+\\dfrac{1}{2\\alpha}\\int_0^\\infty e^{-\\alpha v^2}dv=\\dfrac{1}{2\\alpha}\\cdot\\dfrac12\\sqrt{\\dfrac\\pi\\alpha}$. "
            "これに $4\\pi\\left(\\dfrac\\alpha\\pi\\right)^{\\frac32}$ をかけると $1$ になる.\n\n"
            "**答3** $\\overline v$ は $\\dfrac{1}{\\sqrt m}$ に比例するので, $\\sqrt{\\dfrac{32}{2}}=4$. 水素は酸素の $4$ 倍の速さである.")


def tab_maxwell():
    _mx_def()
    _mx_speed()
    _mx_mean()
    _mx_practice()
    st.caption(REF)
