"""数学IIIB 2章 の補章(教科書II 5章 2節): 関数の連続性, 合成関数の微分法(極座標), テイラーの定理(2変数関数), 極値の判定条件"""
import numpy as np
import plotly.graph_objects as go
import streamlit as st

from common import C1, C2, C3, C4, GRAY, layout, show
from topics.int_basic import _dot, _line
from topics.partial_basic import curve3, grid, point3, scene3, surface
from topics.partial_extrema import contour
from topics.practice import answer

PI = float(np.pi)


# ------------------------------------------------------------
# 補章 関数の連続性
# ------------------------------------------------------------
def _ct_method():
    st.subheader("極座標で極限を調べる")
    st.markdown("分母と分子がともに $0$ になる点での極限を考える. 原点に近づく場合は, $x=r\\cos\\theta,\\ y=r\\sin\\theta$ $(r>0)$ とおくとよい. $(x,\\ y)\\to(0,\\ 0)$ は $r=\\sqrt{x^2+y^2}\\to 0$ と同じことで, $\\theta$ はどのように変わってもよい.")
    with st.container(border=True):
        st.markdown("**例1** $\\displaystyle\\lim_{(x,y)\\to(0,0)}\\dfrac{x^3-xy^2}{x^2+y^2}$ を求める. 極座標で表すと")
        st.latex(r"\frac{x^3-xy^2}{x^2+y^2}=\frac{r^3\cos\theta(\cos^2\theta-\sin^2\theta)}{r^2}=r\cos\theta\cos 2\theta")
        st.markdown("$|\\cos\\theta\\cos 2\\theta|\\leqq 1$ なので, **$\\theta$ によらず**")
        st.latex(r"0\leqq\left|\frac{x^3-xy^2}{x^2+y^2}\right|\leqq r\to 0")
        st.markdown("よって, 極限値は $0$ である.")
    st.info("$|f(x,\\ y)-\\alpha|\\leqq g(r)$ で, $g(r)$ が $\\theta$ を含まず, $r\\to +0$ のとき $g(r)\\to 0$ ならば, $\\displaystyle\\lim_{(x,y)\\to(0,0)}f(x,\\ y)=\\alpha$ である.")


# 名前 → (r, θ の関数, 説明)
CT = {
    "$\\dfrac{x^3-xy^2}{x^2+y^2}$": (lambda r, t: r * np.cos(t) * np.cos(2 * t), "$=r\\cos\\theta\\cos 2\\theta$. 値の幅は $r$ とともに $0$ に縮む. 極限値は $0$."),
    "$\\dfrac{x^2+3y^2}{x^2+y^2}$": (lambda r, t: 1 + 2 * np.sin(t) ** 2 + 0.0 * r, "$=1+2\\sin^2\\theta$. $r$ を小さくしても, $1$ から $3$ までの値をとり続ける. 極限は存在しない."),
    "$\\dfrac{x^2y}{x^4+y^2}$": (lambda r, t: r * np.cos(t) ** 2 * np.sin(t) / (r * r * np.cos(t) ** 4 + np.sin(t) ** 2 + 1e-300), "どの方向でも, $\\theta$ を**止めて** $r\\to 0$ とすると $0$ に近づく. しかし, 山と谷の高さは $\\pm\\dfrac12$ のまま低くならない. 極限は存在しない."),
}


def _ct_fig():
    st.subheader("半径 $r$ の円の上での値")
    st.markdown("原点を中心とする半径 $r$ の円の上で, $f(x,\\ y)$ がとる値を見よう. 極限値が存在するのは, $r$ を小さくしたとき, **円の上の値の全体**が1つの値に集まる場合である.")
    name = st.radio("関数 $f(x,\\ y)$", list(CT), horizontal=True, key="ctp_f")
    r = st.select_slider("$r$", [0.02, 0.05, 0.1, 0.2, 0.3, 0.5, 0.7, 1.0], value=0.7, key="ctp_r")
    f, msg = CT[name]
    t = np.unique(np.concatenate([np.linspace(0, 2 * PI, 721)] + [c + s * np.logspace(-4, -0.5, 60) for c in (0, PI, 2 * PI) for s in (1, -1)]))
    t = t[(t >= 0) & (t <= 2 * PI)]
    v = f(r, t)
    z = (-0.6, 3.2) if "3y" in name else (-1, 1)
    c1, c2 = st.columns(2)
    with c1:
        R, T = np.meshgrid(np.linspace(0.02, 1, 30), np.linspace(0, 2 * PI, 181))
        fig = go.Figure()
        fig.add_trace(surface(R * np.cos(T), R * np.sin(T), f(R, T), op=0.8))
        fig.add_trace(curve3(r * np.cos(t), r * np.sin(t), v, C2, 8))
        scene3(fig, (-1, 1), (-1, 1), z, 380)
        show(fig, key="ctp_fig")
    with c2:
        fig = go.Figure()
        fig.add_trace(_line(t, v, "円の上の値", C2, 3))
        layout(fig, height=380, xlab="θ", ylab="f", xrange=(0, 2 * PI), yrange=z, legend=False)
        show(fig, key="ctp_fig2")
    st.markdown(f"$r={r:g}$ のとき, 円の上での最大は ${float(np.max(v)) + 0.0:.3f}$, 最小は ${float(np.min(v)) + 0.0:.3f}$.")
    st.markdown(msg)
    st.caption("3番目の関数は, 放物線 y = x² に沿って近づくと値がつねに 1/2 である. 直線に沿った近づき方だけを調べても, 極限値があるとはいえない.")


def _ct_cont():
    st.subheader("連続かどうかを調べる")
    st.markdown("点 $(0,\\ 0)$ での連続は, 次の2つを確かめる. (i) 極限値 $\\displaystyle\\lim_{(x,y)\\to(0,0)}f(x,\\ y)$ が存在する. (ii) その値が $f(0,\\ 0)$ に等しい.")
    with st.container(border=True):
        st.markdown("**例2** $f(0,\\ 0)=0$ とし, $(x,\\ y)\\neq(0,\\ 0)$ では次の式で定める.")
        st.markdown("(1) $f(x,\\ y)=\\dfrac{x^2+3y^2}{x^2+y^2}$. $x=r\\cos\\theta,\\ y=r\\sin\\theta$ とおくと $1+2\\sin^2\\theta$ となり, $\\theta$ によっていろいろな値をとる. 極限値が存在しないので, 連続でない.")
        st.markdown("(2) $f(x,\\ y)=\\dfrac{x^3-xy^2}{x^2+y^2}$. 例1より極限値は $0$ で, $f(0,\\ 0)$ に等しいので, 連続である.")


def _ct_practice():
    st.subheader("練習問題")
    st.markdown(
        "**問1** 次の極限値を求めよ. (1) $\\displaystyle\\lim_{(x,y)\\to(0,0)}\\dfrac{3xy^2}{x^2+y^2}$　(2) $\\displaystyle\\lim_{(x,y)\\to(0,0)}\\dfrac{x^2y^2+y^4}{x^2+y^2}$\n\n"
        "**問2** 次の式と「$f(0,\\ 0)=0$」で定められた関数は, 点 $(0,\\ 0)$ で連続か. (1) $f(x,\\ y)=\\dfrac{x^2-xy}{x^2+y^2}$　(2) $f(x,\\ y)=\\dfrac{xy}{\\sqrt{x^2+y^2}}$\n\n"
        "**問3** $f(x,\\ y)=\\dfrac{2x^2+2y^2+x^3}{x^2+y^2}$ $((x,\\ y)\\neq(0,\\ 0))$ が点 $(0,\\ 0)$ でも連続になるように, $f(0,\\ 0)$ の値を定めよ.")
    if answer("pr_ctp"):
        st.markdown(
            "**答1** (1) $|3r\\cos\\theta\\sin^2\\theta|\\leqq 3r\\to 0$. 極限値は $0$. (2) 分子は $y^2(x^2+y^2)$ なので $y^2\\to 0$. 極限値は $0$.\n\n"
            "**答2** (1) $\\cos^2\\theta-\\cos\\theta\\sin\\theta$ となり, $\\theta=0$ のとき $1$, $\\theta=\\dfrac{\\pi}{4}$ のとき $0$. 極限値が存在しないので, 連続でない. (2) $|r\\cos\\theta\\sin\\theta|\\leqq r\\to 0$ で, 極限値 $0$ は $f(0,\\ 0)$ に等しいので連続.\n\n"
            "**答3** $f(x,\\ y)=2+\\dfrac{x^3}{x^2+y^2}=2+r\\cos^3\\theta\\to 2$. $f(0,\\ 0)=2$ とすればよい.")


def tab_continuity():
    _ct_method()
    _ct_fig()
    _ct_cont()
    _ct_practice()


# ------------------------------------------------------------
# 補章 合成関数の微分法(極座標)
# ------------------------------------------------------------
def _pl_first():
    st.subheader("極座標と偏導関数")
    st.markdown("$z=f(x,\\ y)$ を全微分可能な関数とし, $x=r\\cos\\theta,\\ y=r\\sin\\theta$ とする. 合成関数の微分法から")
    st.latex(r"""\begin{aligned}
\frac{\partial z}{\partial r}&=\frac{\partial z}{\partial x}\cos\theta+\frac{\partial z}{\partial y}\sin\theta\\
\frac1r\frac{\partial z}{\partial\theta}&=-\frac{\partial z}{\partial x}\sin\theta+\frac{\partial z}{\partial y}\cos\theta
\end{aligned}""")
    st.markdown("第2式は $\\dfrac{\\partial z}{\\partial\\theta}$ を $r$ で割ったものである. 両辺をそれぞれ2乗してたすと, $\\cos\\theta\\sin\\theta$ の項が打ち消し合い, $\\cos^2\\theta+\\sin^2\\theta=1$ から")
    st.latex(r"\left(\frac{\partial z}{\partial r}\right)^2+\frac{1}{r^2}\left(\frac{\partial z}{\partial\theta}\right)^2=\left(\frac{\partial z}{\partial x}\right)^2+\left(\frac{\partial z}{\partial y}\right)^2")


def _pl_fig():
    st.subheader("向きを変えて測る")
    st.markdown("$z=\\dfrac{x^2}{4}+\\dfrac{xy}{2}$ の等高線の上で, ベクトル $(z_x,\\ z_y)$ を2通りに分けてみよう. 左は $x$ 軸・$y$ 軸の方向, 右は原点から遠ざかる方向($r$ の方向)と, それに垂直な方向($\\theta$ の方向)である.")
    c1, c2 = st.columns(2)
    with c1:
        r = st.slider("$r$", 0.5, 2.5, 2.0, 0.1, key="pld_r")
    with c2:
        d = st.slider("$\\theta$ (度)", 0, 360, 40, 5, key="pld_d")
    t = float(np.radians(d))
    c, s = float(np.cos(t)), float(np.sin(t))
    x, y = r * c, r * s
    zx, zy = x / 2 + y / 2, x / 2
    zr, zt = zx * c + zy * s, -zx * s + zy * c
    f = lambda X, Y: X * X / 4 + X * Y / 2                    # noqa: E731
    for col, key, A, B, na, nb in ((c1, "pld_f1", (zx, 0.0), (0.0, zy), "z_x", "z_y"), (c2, "pld_f2", (zr * c, zr * s), (-zt * s, zt * c), "z_r", "z_θ / r")):
        with col:
            fig = go.Figure()
            fig.add_trace(contour(f, (-4, 4), (-4, 4)))
            fig.add_trace(_line([0, x], [0, y], None, GRAY, 1.5, "dash"))
            fig.add_trace(_line([x, x + A[0]], [y, y + A[1]], na, C3, 4))
            fig.add_trace(_line([x, x + B[0]], [y, y + B[1]], nb, C4, 4))
            fig.add_trace(_line([x, x + zx], [y, y + zy], "(z_x, z_y)", C2, 3))
            fig.add_trace(_dot(x, y, "点"))
            layout(fig, height=380, xlab="x", ylab="y", xrange=(-4, 4), yrange=(-4, 4), equal=True)
            show(fig, key=key)
    q = lambda v: f"({v:.3f})" if v < -0.0005 else f"{abs(v):.3f}"                         # noqa: E731
    st.latex(rf"""\begin{{aligned}}
z_x^2+z_y^2&={q(zx)}^2+{q(zy)}^2={zx * zx + zy * zy:.3f}\\
z_r^2+\left(\frac{{z_\theta}}{{r}}\right)^2&={q(zr)}^2+{q(zt)}^2={zr * zr + zt * zt:.3f}
\end{{aligned}}""")
    st.caption("同じベクトル(赤)を, 直交する2つの方向に分けているので, どちらで計算しても長さの2乗は等しい.")


def _pl_second():
    st.subheader("第2次偏導関数")
    st.markdown("$z_x,\\ z_y$ も $x,\\ y$ の関数なので, もう一度合成関数の微分法を使う. $z$ の第2次偏導関数は連続とする. $z_r=z_x\\cos\\theta+z_y\\sin\\theta$ を $r$ で偏微分すると ($\\theta$ は定数とみる)")
    st.latex(r"""\begin{aligned}
z_{rr}&=(z_{xx}\cos\theta+z_{xy}\sin\theta)\cos\theta\\
&\qquad+(z_{yx}\cos\theta+z_{yy}\sin\theta)\sin\theta\\
&=z_{xx}\cos^2\theta+2z_{xy}\cos\theta\sin\theta+z_{yy}\sin^2\theta
\end{aligned}""")
    with st.expander("$z_{\\theta\\theta}$ の計算"):
        st.markdown("$z_\\theta=r(-z_x\\sin\\theta+z_y\\cos\\theta)$ を $\\theta$ で偏微分する. $\\sin\\theta,\\ \\cos\\theta$ と $z_x,\\ z_y$ の**両方**に $\\theta$ が入っているので, 積の微分になる.")
        st.latex(r"""\begin{aligned}
z_{\theta\theta}&=r(-z_x\cos\theta-z_y\sin\theta)\\
&\quad+r^2(z_{xx}\sin^2\theta-2z_{xy}\cos\theta\sin\theta\\
&\qquad\quad+z_{yy}\cos^2\theta)
\end{aligned}""")
        st.markdown("第1行は $-rz_r$ に等しい.")
    st.markdown("$z_{\\theta\\theta}$ も計算して組み合わせると, 次の等式が得られる.")
    st.latex(r"\frac{\partial^2z}{\partial x^2}+\frac{\partial^2z}{\partial y^2}=\frac{\partial^2z}{\partial r^2}+\frac1r\frac{\partial z}{\partial r}+\frac{1}{r^2}\frac{\partial^2z}{\partial\theta^2}")
    with st.container(border=True):
        st.markdown("**例1** $z=\\log\\sqrt{x^2+y^2}$ のとき $z=\\log r$ で, $z_r=\\dfrac1r,\\ z_{rr}=-\\dfrac{1}{r^2},\\ z_{\\theta\\theta}=0$. よって")
        st.latex(r"z_{xx}+z_{yy}=-\frac{1}{r^2}+\frac1r\cdot\frac1r+0=0")
        st.markdown("$x,\\ y$ のまま計算するより, ずっと簡単である.")
    st.warning("$z_{rr}$ と $\\dfrac{1}{r^2}z_{\\theta\\theta}$ だけをたしても, $z_{xx}+z_{yy}$ にはならない. $\\dfrac1rz_r$ の項を忘れない.")


def _pl_practice():
    st.subheader("練習問題")
    st.markdown(
        "$x=r\\cos\\theta,\\ y=r\\sin\\theta$ とする.\n\n"
        "**問1** $z=xy$ を $r,\\ \\theta$ で表し, $\\left(\\dfrac{\\partial z}{\\partial r}\\right)^2+\\dfrac{1}{r^2}\\left(\\dfrac{\\partial z}{\\partial\\theta}\\right)^2=x^2+y^2$ を確かめよ.\n\n"
        "**問2** $z=(x^2+y^2)^{\\frac n2}$ について, $z_{xx}+z_{yy}$ を $r$ の式で表せ.\n\n"
        "**問3** $z=r^3\\cos 3\\theta$ は $z_{xx}+z_{yy}=0$ を満たすことを示せ.")
    if answer("pr_pld"):
        st.markdown(
            "**答1** $z=r^2\\sin\\theta\\cos\\theta=\\dfrac{r^2}{2}\\sin 2\\theta$. $z_r=r\\sin 2\\theta,\\ z_\\theta=r^2\\cos 2\\theta$ なので, 左辺 $=r^2\\sin^2 2\\theta+r^2\\cos^2 2\\theta=r^2=x^2+y^2$. ($z_x=y,\\ z_y=x$ なので, 公式とも合う)\n\n"
            "**答2** $z=r^n$. $z_r=nr^{n-1},\\ z_{rr}=n(n-1)r^{n-2},\\ z_{\\theta\\theta}=0$ より $z_{xx}+z_{yy}=n(n-1)r^{n-2}+nr^{n-2}=n^2r^{n-2}$.\n\n"
            "**答3** $z_{rr}=6r\\cos 3\\theta,\\ \\dfrac1rz_r=3r\\cos 3\\theta,\\ \\dfrac{1}{r^2}z_{\\theta\\theta}=-9r\\cos 3\\theta$. たすと $0$.")


def tab_polar():
    _pl_first()
    _pl_fig()
    _pl_second()
    _pl_practice()


# ------------------------------------------------------------
# 補章 テイラーの定理(2変数関数の場合)
# ------------------------------------------------------------
def _ty_thm():
    st.subheader("1変数の定理から導く")
    st.markdown("$f(x,\\ y)$ は, 点 $(a,\\ b)$ の近くで必要な回数だけ偏微分可能で, 偏導関数はすべて連続とする. 点 $(a,\\ b)$ から $(a+h,\\ b+k)$ まで, 線分の上をまっすぐ動くことにして")
    st.latex(r"z(t)=f(a+ht,\ b+kt)\qquad(0\leqq t\leqq 1)")
    st.markdown("とおくと, $z$ は1変数 $t$ の関数になる. 合成関数の微分法から")
    st.latex(r"""\begin{aligned}
\frac{dz}{dt}&=hf_x+kf_y\\
\frac{d^2z}{dt^2}&=h^2f_{xx}+2hkf_{xy}+k^2f_{yy}
\end{aligned}""")
    st.markdown("「$t$ で1回微分する」ことは, $h\\dfrac{\\partial}{\\partial x}+k\\dfrac{\\partial}{\\partial y}$ を1回ほどこすことである. そこで, $n$ 回微分したものを")
    st.latex(r"\frac{d^nz}{dt^n}=\left(h\frac{\partial}{\partial x}+k\frac{\partial}{\partial y}\right)^nf")
    st.markdown("と書く. 係数は二項定理と同じになる. 例えば, $3$ 乗は $h^3f_{xxx}+3h^2kf_{xxy}+3hk^2f_{xyy}+k^3f_{yyy}$ である. $z(t)$ にマクローリンの定理を使って $t=1$ とおくと, 次の**テイラーの定理**が得られる.")
    st.latex(r"""\begin{aligned}
&f(a+h,\ b+k)\\
&=f(a,\ b)+\left(h\frac{\partial}{\partial x}+k\frac{\partial}{\partial y}\right)f(a,\ b)+\cdots\\
&\quad+\frac{1}{(n-1)!}\left(h\frac{\partial}{\partial x}+k\frac{\partial}{\partial y}\right)^{n-1}f(a,\ b)+R_n
\end{aligned}""")
    st.latex(r"R_n=\frac{1}{n!}\left(h\frac{\partial}{\partial x}+k\frac{\partial}{\partial y}\right)^nf(a+\theta h,\ b+\theta k)\quad(0<\theta<1)")
    st.markdown("$a=b=0,\\ h=x,\\ k=y$ とおいたものを, 2変数関数の**マクローリンの定理**という.")


def _ty_ex():
    with st.container(border=True):
        st.markdown("**例1** $f(x,\\ y)=\\log(1+x+2y)$ に, $n=2$ としてマクローリンの定理を適用する. $f_x=\\dfrac{1}{1+x+2y},\\ f_y=\\dfrac{2}{1+x+2y}$ より $f_x(0,\\ 0)=1,\\ f_y(0,\\ 0)=2$. また")
        st.latex(r"f_{xx}=\frac{-1}{(1+x+2y)^2},\ f_{xy}=\frac{-2}{(1+x+2y)^2},\ f_{yy}=\frac{-4}{(1+x+2y)^2}")
        st.markdown("$x^2f_{xx}+2xyf_{xy}+y^2f_{yy}$ の分子は $-(x^2+4xy+4y^2)=-(x+2y)^2$ なので")
        st.latex(r"\log(1+x+2y)=x+2y-\frac{(x+2y)^2}{2\{1+\theta(x+2y)\}^2}\quad(0<\theta<1)")
    with st.container(border=True):
        st.markdown("**例2** $f(x,\\ y)=e^x\\cos y$ の, 原点における2次までの近似式を求める. $f=1,\\ f_x=1,\\ f_y=0,\\ f_{xx}=1,\\ f_{xy}=0,\\ f_{yy}=-1$ (原点での値)なので")
        st.latex(r"e^x\cos y\fallingdotseq 1+x+\frac12(x^2-y^2)")


TY = {
    "$e^x\\cos y$": (lambda x, y: np.exp(x) * np.cos(y), [lambda x, y: 1 + 0.0 * x, lambda x, y: x + 0.0 * y, lambda x, y: (x * x - y * y) / 2, lambda x, y: (x ** 3 - 3 * x * y * y) / 6], (-2, 4)),
    "$\\cos(x+y)$": (lambda x, y: np.cos(x + y), [lambda x, y: 1 + 0.0 * x, lambda x, y: 0.0 * x + 0.0 * y, lambda x, y: -(x + y) ** 2 / 2, lambda x, y: 0.0 * x + 0.0 * y], (-2, 2)),
    "$e^{-x^2-y^2}$": (lambda x, y: np.exp(-x * x - y * y), [lambda x, y: 1 + 0.0 * x, lambda x, y: 0.0 * x + 0.0 * y, lambda x, y: -x * x - y * y, lambda x, y: 0.0 * x + 0.0 * y], (-1, 1.5)),
}


def _ty_fig():
    st.subheader("近似の曲面")
    name = st.radio("関数 $f(x,\\ y)$", list(TY), horizontal=True, key="tyd_f")
    f, T, zr = TY[name]
    c1, c2 = st.columns(2)
    with c1:
        n = st.slider("近似式の次数", 0, 3, 2, key="tyd_n")
    with c2:
        d = st.slider("切る方向(度)", 0, 180, 30, 5, key="tyd_d")
    P = lambda x, y: sum(T[j](x, y) for j in range(n + 1))    # noqa: E731
    w = 1.5
    h, k, s = float(np.cos(np.radians(d))), float(np.sin(np.radians(d))), np.linspace(-w, w, 121)
    with c1:
        fig = go.Figure()
        X, Y, Z = grid(f, (-w, w), (-w, w))
        fig.add_trace(surface(X, Y, Z, op=0.85))
        X, Y, Z = grid(P, (-w, w), (-w, w))
        fig.add_trace(surface(X, Y, Z, C4, 0.5))
        fig.add_trace(point3(0, 0, float(f(0.0, 0.0))))
        scene3(fig, (-w, w), (-w, w), zr, 380)
        show(fig, key="tyd_fig")
    with c2:
        fig = go.Figure()
        fig.add_trace(_line(s, f(h * s, k * s), "f の切り口", C1, 3.5))
        fig.add_trace(_line(s, P(h * s, k * s) + 0.0 * s, f"{n}次までの式", C4, 2.5))
        layout(fig, height=380, xlab="t", ylab="z", xrange=(-w, w), yrange=zr)
        show(fig, key="tyd_fig2")
    st.caption("青がもとの曲面, 橙が近似の曲面. 1次までの式は接平面である. 次数を上げると, 原点の近くで重なる範囲が広がる. 右は, 原点を通る直線に沿って切ったときの, 1変数のマクローリンの近似そのものである.")


def _ty_practice():
    st.subheader("練習問題")
    st.markdown(
        "**問1** $f(x,\\ y)=\\sin(x+3y)$ に, $n=2$ としてマクローリンの定理を適用せよ.\n\n"
        "**問2** $f(x,\\ y)=\\sqrt{1+2x+y}$ の, 原点における2次までの近似式を求めよ.\n\n"
        "**問3** $f(x,\\ y)=xy^2$ について, 点 $(1,\\ 1)$ における1次までの近似式を求め, $1.02\\times 0.99^2$ の近似値を求めよ.")
    if answer("pr_tyd"):
        st.markdown(
            "**答1** $f_x=\\cos(x+3y),\\ f_y=3\\cos(x+3y)$. 第2次偏導関数は $f_{xx}=-\\sin(x+3y),\\ f_{xy}=-3\\sin(x+3y),\\ f_{yy}=-9\\sin(x+3y)$. よって $\\sin(x+3y)=x+3y-\\dfrac12(x+3y)^2\\sin\\{\\theta(x+3y)\\}$ $(0<\\theta<1)$.\n\n"
            "**答2** 原点で $f=1,\\ f_x=1,\\ f_y=\\dfrac12,\\ f_{xx}=-1,\\ f_{xy}=-\\dfrac12,\\ f_{yy}=-\\dfrac14$. $1+x+\\dfrac y2-\\dfrac12x^2-\\dfrac12xy-\\dfrac18y^2$. ($\\sqrt{1+u}\\fallingdotseq 1+\\dfrac u2-\\dfrac{u^2}{8}$ で $u=2x+y$ としてもよい)\n\n"
            "**答3** $f_x=y^2,\\ f_y=2xy$ より $f(1+h,\\ 1+k)\\fallingdotseq 1+h+2k$. $h=0.02,\\ k=-0.01$ として $1+0.02-0.02=1$. (正確な値は $0.999702$)")


def tab_taylor():
    _ty_thm()
    _ty_ex()
    _ty_fig()
    _ty_practice()


# ------------------------------------------------------------
# 補章 極値の判定条件
# ------------------------------------------------------------
def _qf_idea():
    st.subheader("なぜ $H$ で判定できるか")
    st.markdown("点 $(a,\\ b)$ で $f_x=f_y=0$ とし, $A=f_{xx}(a,\\ b),\\ B=f_{xy}(a,\\ b),\\ C=f_{yy}(a,\\ b)$ とおく. 向き $(h,\\ k)$ $(h^2+k^2=1)$ に $t$ だけ進んだときの変化は, 2次式による近似から")
    st.latex(r"f(a+ht,\ b+kt)-f(a,\ b)=\frac12Qt^2+\varepsilon,\qquad Q=Ah^2+2Bhk+Ck^2")
    st.markdown("となる. $\\varepsilon$ は, $t$ が小さいとき $t^2$ に比べて無視できる($\\dfrac{\\varepsilon}{t^2}\\to 0$. 近づき方は $h,\\ k$ の選び方によらない). つまり, **変化の符号は $Q$ の符号で決まる**.")
    st.markdown("- すべての向きで $Q>0$ ならば, 極小\n- すべての向きで $Q<0$ ならば, 極大\n- 向きによって $Q$ の符号が変わるならば, 極値をとらない")


def _qf_fig():
    st.subheader("向きを変えて $Q$ を見る")
    st.markdown("$h=\\cos\\varphi,\\ k=\\sin\\varphi$ として, すべての向きの $Q$ の値をかく.")
    c1, c2, c3 = st.columns(3)
    with c1:
        A = st.slider("$A$", -3.0, 3.0, 2.0, 0.5, key="qfd_A")
    with c2:
        B = st.slider("$B$", -3.0, 3.0, 1.0, 0.5, key="qfd_B")
    with c3:
        C = st.slider("$C$", -3.0, 3.0, 1.5, 0.5, key="qfd_C")
    p = np.linspace(0, 2 * PI, 361)
    Q = A * np.cos(p) ** 2 + 2 * B * np.cos(p) * np.sin(p) + C * np.sin(p) ** 2
    l, r = st.columns(2)
    with l:
        fig = go.Figure()
        for g, c, nm in ((Q > 0, C3, "Q > 0"), (Q < 0, C2, "Q < 0")):
            fig.add_trace(_line([float(a) if o else None for a, o in zip(np.degrees(p), g)], [float(a) if o else None for a, o in zip(Q, g)], nm, c, 4))
        fig.add_trace(_line([0, 360], [0, 0], None, GRAY, 1))
        layout(fig, height=360, xlab="向き φ (度)", ylab="Q", xrange=(0, 360), yrange=(-6.5, 6.5))
        show(fig, key="qfd_fig")
    with r:
        fig = go.Figure()
        fig.add_trace(surface(*grid(lambda x, y: (A * x * x + 2 * B * x * y + C * y * y) / 2, (-1.5, 1.5), (-1.5, 1.5))))
        fig.add_trace(point3(0, 0, 0))
        scene3(fig, (-1.5, 1.5), (-1.5, 1.5), (-5, 5), 360)
        show(fig, key="qfd_fig2")
    H = A * C - B * B
    lo, hi = float(np.min(Q)), float(np.max(Q))
    msg = "すべての向きで正なので, 極小" if H > 0 and A > 0 else "すべての向きで負なので, 極大" if H > 0 else "正の向きと負の向きがあるので, 極値をとらない" if H < 0 else "$Q=0$ となる向きがあり, これだけでは決まらない"
    st.markdown(f"$AC-B^2={H + 0.0:.2f}$. $Q$ の最小は ${lo + 0.0:.2f}$, 最大は ${hi + 0.0:.2f}$. {msg}.")


def _qf_proof():
    st.subheader("平方完成による証明")
    st.markdown("$A\\neq 0$ のとき")
    st.latex(r"Q=A\left\{\left(h+\frac BAk\right)^2+\frac{AC-B^2}{A^2}k^2\right\}")
    st.markdown("**(i) $AC-B^2>0$ の場合** $AC>B^2\\geqq 0$ より $A\\neq 0$. $\\{\\ \\}$ の中は $0$ 以上で, $0$ になるのは $k=0,\\ h=0$ のときだけである. $(h,\\ k)\\neq(0,\\ 0)$ なので, $Q$ の符号は $A$ の符号と同じになる. $A>0$ のとき, $Q$ は向き $\\varphi$ の連続関数なので正の最小値 $m$ をもち, $|t|$ を十分小さくすれば, どの向きでも")
    st.latex(r"f(a+ht,\ b+kt)-f(a,\ b)\geqq\left(\frac m2+\frac{\varepsilon}{t^2}\right)t^2>0")
    st.markdown("となって極小である. $A<0$ のときは, 同じようにして極大である.")
    st.markdown("**(ii) $AC-B^2<0$ の場合** $A\\neq 0$ ならば, $k=0$ の向きでは $Q=Ah^2$, $h=-\\dfrac BAk$ の向きでは $Q=\\dfrac{AC-B^2}{A}k^2$ となり, 2つの符号は反対である. $A=0$ ならば $B\\neq 0$ で, $Q=k(2Bh+Ck)$ は, 向きによって正にも負にもなる. よって, 極値をとらない.")
    with st.container(border=True):
        st.markdown("**例1** $Q=2h^2+4hk+5k^2$ は $A=2,\\ B=2,\\ C=5$ で $AC-B^2=6>0$. $Q=2(h+k)^2+3k^2>0$ である.")
        st.markdown("**例2** $Q=h^2+4hk+k^2$ は $A=1,\\ B=2,\\ C=1$ で $AC-B^2=-3<0$. $(h,\\ k)=(1,\\ 0)$ の向きでは $Q=1>0$, $h=-2k$ の向きでは $Q=-3k^2<0$ である.")
    st.caption("h, k を同じ正の数で割っても, Q の符号は変わらない. 符号だけを見るときは, h, k を整数にとってよい.")


def _qf_practice():
    st.subheader("練習問題")
    st.markdown(
        "**問1** 次の $Q$ を平方完成して, 符号を調べよ. (1) $Q=3h^2-6hk+4k^2$　(2) $Q=-h^2+2hk-5k^2$\n\n"
        "**問2** $Q=h^2-6hk+4k^2$ について, $Q>0$ となる $(h,\\ k)$ と, $Q<0$ となる $(h,\\ k)$ を1組ずつあげよ.\n\n"
        "**問3** $f(x,\\ y)=x^2+2xy+3y^2+x^3$ が, 原点で極小になることを, $Q$ を用いて示せ.")
    if answer("pr_qfd"):
        st.markdown(
            "**答1** (1) $Q=3(h-k)^2+k^2$. $(h,\\ k)\\neq(0,\\ 0)$ で正. (2) $Q=-(h-k)^2-4k^2$. $(h,\\ k)\\neq(0,\\ 0)$ で負.\n\n"
            "**答2** $Q=(h-3k)^2-5k^2$. 例えば $(1,\\ 0)$ のとき $Q=1>0$, $(3,\\ 1)$ のとき $Q=-5<0$.\n\n"
            "**答3** $f_x=2x+2y+3x^2,\\ f_y=2x+6y$ は原点で $0$. 原点で $A=2,\\ B=2,\\ C=6$ なので $Q=2h^2+4hk+6k^2=2(h+k)^2+4k^2>0$. よって極小である.")


def tab_extrema():
    _qf_idea()
    _qf_fig()
    _qf_proof()
    _qf_practice()
