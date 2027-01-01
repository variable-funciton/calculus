"""数学IIA 1章 2節 5. 関数の連続, コラム 二分法とニュートン法"""
import numpy as np
import plotly.graph_objects as go
import streamlit as st

from common import C1, C2, C3, C4, GRAY, layout, show


def _line(x, y, name=None, color=C1, width=3, dash="solid"):
    return go.Scatter(x=x, y=y, mode="lines", line=dict(color=color, width=width, dash=dash), name=name, showlegend=name is not None)


def _dot(x, y, name=None, color=C2, hollow=False):
    mk = dict(color="white", size=11, line=dict(color=color, width=2)) if hollow else dict(color=color, size=11)
    return go.Scatter(x=[x], y=[y], mode="markers", marker=mk, name=name, showlegend=name is not None)


# ------------------------------------------------------------
# 5. 関数の連続
# ------------------------------------------------------------
# 名前 → (x > 0 での関数, x < 0 での関数, 右側極限, 左側極限, 説明, 縦の範囲)
SIDE = {
    "$|x|$": (lambda x: x, lambda x: -x, "0", "0", "右側極限値と左側極限値がともに $0$ なので, $\\displaystyle\\lim_{x\\to 0}|x|=0$.", (-0.5, 3)),
    "$\\dfrac{|x|}{x}$": (lambda x: 1 + 0 * x, lambda x: -1 + 0 * x, "1", "-1", "右側と左側で値がちがうので, $x\\to 0$ の極限値は**ない**.", (-2, 2)),
    "$\\dfrac1x$": (lambda x: 1 / x, lambda x: 1 / x, r"\infty", r"-\infty", "右側と左側で行き先がちがうので, $x\\to 0$ の極限はない.", (-10, 10)),
}


def _one_sided():
    st.subheader("右側極限と左側極限")
    st.markdown("$x$ が $a$ より大きい値をとりながら $a$ に限りなく近づくことを $x\\to a+0$, 小さい値をとりながら近づくことを $x\\to a-0$ と書く"
                "($a=0$ のときは $x\\to +0$, $x\\to -0$). それぞれの極限値を**右側極限値**, **左側極限値**という. "
                "両方があって等しいときに限り, $x\\to a$ の極限値があり, その値になる.")
    c1, c2 = st.columns([1, 2])
    with c1:
        name = st.radio("関数 $f(x)$", list(SIDE), key="cn_side_f")
        f, g, R, L, memo, yr = SIDE[name]
        st.latex(rf"\begin{{aligned}}\lim_{{x\to +0}}f(x)&={R}\\ \lim_{{x\to -0}}f(x)&={L}\end{{aligned}}")
        st.markdown(memo)
    with c2:
        u, v = np.linspace(-3, -0.02, 300), np.linspace(0.02, 3, 300)
        fig = go.Figure()
        fig.add_trace(_line(u, g(u), "左側 (x < 0)", C3))
        fig.add_trace(_line(v, f(v), "右側 (x > 0)", C2))
        layout(fig, height=340, xlab="x", ylab="y", xrange=(-3, 3), yrange=yr)
        show(fig, key="cn_side_fig")


def _definition():
    st.subheader("関数の連続")
    st.markdown("関数 $f(x)$ が $x=a$ を含む区間で定義されていて")
    st.latex(r"\lim_{x\to a}f(x)=f(a)")
    st.markdown("が成り立つとき, $f(x)$ は $x=a$ で**連続**であるという. グラフが $x=a$ でつながっているということである. この式は, 次の3つをまとめて表している.\n\n"
                "1. $f(a)$ の値がある.\n"
                "2. 極限値 $\\displaystyle\\lim_{x\\to a}f(x)$ がある(右からと左からの極限値が一致する).\n"
                "3. その2つが等しい.")
    st.markdown("区間のすべての点で連続であるとき, その**区間で連続**であるという. 区間の端の点では, 区間の内側からの片側極限で考える.")


def _glue():
    st.subheader("つながるように定数を決める")
    st.markdown("次の関数が $x=1$ で連続になるように, $c$ の値を動かそう.")
    st.latex(r"f(x)=\begin{cases}x^2&(x<1)\\ -x+c&(x\geqq 1)\end{cases}")
    c1, c2 = st.columns([1, 2])
    with c1:
        c = st.slider("$c$", 0.0, 4.0, 3.0, 0.25, key="cn_c")
        st.markdown(f"左からの極限値: $1$\n\n$f(1)=-1+c={c - 1:g}$")
        if c == 2:
            st.success("一致した. $x=1$ で連続である.")
        else:
            st.info("一致しないので, $x=1$ で連続でない.")
    with c2:
        x, y = np.linspace(-1, 1, 200), np.linspace(1, 3, 100)
        fig = go.Figure()
        fig.add_trace(_line(x, x ** 2, "x < 1 の部分"))
        fig.add_trace(_line(y, -y + c, "x ≧ 1 の部分", C3))
        fig.add_trace(_dot(1, 1, color=C1, hollow=True))
        fig.add_trace(_dot(1, c - 1, color=C3))
        layout(fig, height=360, xlab="x", ylab="y", xrange=(-1, 3), yrange=(-3.2, 3.4))
        show(fig, key="cn_glue_fig")
    st.caption("c = 2 でつながるが, つなぎ目はとがっている. 連続であっても, 微分可能とは限らない.")


def _not_diff():
    st.markdown("**逆は成り立たない**. $f(x)=|x|$ は $x=0$ で連続だが")
    st.latex(r"\lim_{h\to +0}\frac{|h|}{h}=1,\qquad \lim_{h\to -0}\frac{|h|}{h}=-1")
    st.markdown("となり, 右と左の極限値が一致しない. よって $f(x)=|x|$ は $x=0$ で**微分可能でない**. "
                "グラフは原点でとがっていて, 接線が1本に決まらない.")
    x = np.linspace(-2, 2, 201)
    fig = go.Figure()
    fig.add_trace(go.Scatter(x=x, y=np.abs(x), mode="lines", line=dict(color=C1, width=3), name="y = |x|"))
    fig.add_trace(go.Scatter(x=[-2, 2], y=[-2, 2], mode="lines", line=dict(color=C2, width=1.5, dash="dot"), name="傾き 1(右側)"))
    fig.add_trace(go.Scatter(x=[-2, 2], y=[2, -2], mode="lines", line=dict(color=GRAY, width=1.5, dash="dot"), name="傾き −1(左側)"))
    layout(fig, height=300, xlab="x", ylab="y", yrange=(-1, 2.2))
    show(fig, key="cn_abs_fig")


def _diff_cont():
    st.subheader("微分可能と連続")
    st.markdown("$f(x)$ が $x=a$ で**微分可能ならば**, $x=a$ で**連続**である.")
    with st.container(border=True):
        st.markdown("**証明** $x\\neq a$ のとき")
        st.latex(r"f(x)-f(a)=\frac{f(x)-f(a)}{x-a}\cdot(x-a)\ \to\ f'(a)\cdot 0=0\quad(x\to a)")
        st.markdown("よって $\\displaystyle\\lim_{x\\to a}f(x)=f(a)$.")
    _not_diff()


def _basic():
    st.subheader("連続関数の性質")
    st.markdown("$f(x)$, $g(x)$ が $x=a$ で連続ならば, 次の関数も $x=a$ で連続である($c$ は定数).")
    st.latex(r"c\,f(x),\quad f(x)\pm g(x),\quad f(x)g(x),\quad \frac{f(x)}{g(x)}\ (g(a)\neq 0)")
    st.markdown("連続な関数の合成関数も連続である. 整式, 分数関数, 無理関数, 三角関数, 指数関数, 対数関数, 逆三角関数は, 定義域のすべての点で連続である(端の点では片側で考える).")


# 名前 → (関数, 左端 a, 右端 b)
IVT = {"$x^3-x$": (lambda x: x ** 3 - x, -1.0, 2.0), "$\\cos x$": (np.cos, 0.0, 3.0), "$e^x-2$": (lambda x: np.exp(x) - 2, -1.0, 1.5)}


def crossings(f, a, b, k, n=6000):
    """区間 [a, b] で f(x) = k となる点(図に印をつけるため。数値計算)"""
    x = np.linspace(a, b, n + 1)
    y = f(x) - k
    out = [float(x[i]) for i in range(n + 1) if y[i] == 0]
    out += [float((x[i] * y[i + 1] - x[i + 1] * y[i]) / (y[i + 1] - y[i])) for i in range(n) if y[i] * y[i + 1] < 0]
    return sorted(out)


def _ivt():
    st.subheader("中間値の定理")
    st.markdown("$f(x)$ が区間 $a\\leqq x\\leqq b$ で**連続**で, $f(a)\\neq f(b)$ ならば, $f(a)$ と $f(b)$ の間の任意の値 $k$ に対して")
    st.latex(r"f(c)=k,\qquad a<c<b")
    st.markdown("を満たす $c$ が少なくとも1つある. つながっているグラフは, 途中の高さを飛びこえられないということである.")
    c1, c2 = st.columns([1, 2])
    with c1:
        name = st.radio("関数 $f(x)$", list(IVT), key="cn_ivt_f")
        f, a, b = IVT[name]
        fa, fb = float(f(a)), float(f(b))
        r = st.slider("$k$ の位置 ($f(a)$ から $f(b)$ までの何%か)", 1, 99, 30, key="cn_ivt_k")
        k = fa + (fb - fa) * r / 100
        cs = crossings(f, a, b, k)
        st.markdown(f"$f({a:g})={fa:.3f}$, $f({b:g})={fb:.3f}$\n\n$k={k:.3f}$\n\n$c$ は ${len(cs)}$ 個: " + ", ".join(f"${z:.3f}$" for z in cs))
    with c2:
        x = np.linspace(a, b, 300)
        fig = go.Figure()
        fig.add_trace(_line(x, f(x), "y = f(x)"))
        fig.add_trace(_line([a, b], [k, k], "y = k", C4, 2, "dash"))
        for i, z in enumerate(cs):
            fig.add_trace(_dot(z, k, "f(c) = k の点" if i == 0 else None))
        fig.add_trace(go.Scatter(x=[a, b], y=[fa, fb], mode="markers", marker=dict(color=C1, size=9), name="両端"))
        layout(fig, height=380, xlab="x", ylab="y")
        show(fig, key="cn_ivt_fig")
    st.markdown("とくに, $f(a)$ と $f(b)$ の**符号が異なる**ならば, 方程式 $f(x)=0$ は $a<x<b$ に少なくとも1つの実数解をもつ.")
    with st.container(border=True):
        st.markdown("**例** 方程式 $x^3+x-1=0$ は $0<x<1$ に実数解をもつことを示す.")
        st.markdown("$f(x)=x^3+x-1$ は整式なので連続である. $f(0)=-1<0$, $f(1)=1>0$ なので, 中間値の定理より $f(c)=0$, $0<c<1$ を満たす $c$ がある.")
    st.warning("連続でない関数では成り立たない. $f(x)=\\dfrac1x$ は $f(-1)=-1$, $f(1)=1$ で符号が異なるが, $\\dfrac1x=0$ の解はない. $x=0$ で定義されていないからである.")
    st.markdown("また, 閉区間 $a\\leqq x\\leqq b$ で連続な関数は, その区間で必ず**最大値**と**最小値**をとる(最大値・最小値の定理).")


def _practice():
    st.subheader("練習問題")
    st.markdown(
        "**問1** 次の関数が $x=2$ で連続になるように, 定数 $k$ の値を定めよ.")
    st.latex(r"f(x)=\begin{cases}\dfrac{x^2-4}{x-2}&(x\neq 2)\\ k&(x=2)\end{cases}")
    st.markdown("**問2** 次の関数が $x=1$ で微分可能になるように, 定数 $a$, $b$ の値を定めよ.")
    st.latex(r"f(x)=\begin{cases}x^2&(x\leqq 1)\\ ax+b&(x>1)\end{cases}")
    st.markdown("**問3** 方程式 $\\cos x=x$ は $0<x<\\dfrac{\\pi}{2}$ に実数解をもつことを示せ.")
    if st.toggle("解答・解説を表示", key="pr_cn"):
        st.markdown(
            "**答1** $\\displaystyle\\lim_{x\\to 2}\\dfrac{(x-2)(x+2)}{x-2}=4$ なので $k=4$.\n\n"
            "**答2** 微分可能ならば連続なので $a+b=1$. 左側の接線の傾きは $2\\cdot 1=2$, 右側は $a$ なので $a=2$. よって $a=2$, $b=-1$.\n\n"
            "**答3** $f(x)=x-\\cos x$ は連続で, $f(0)=-1<0$, $f\\left(\\dfrac{\\pi}{2}\\right)=\\dfrac{\\pi}{2}>0$. "
            "中間値の定理より, $f(c)=0$, つまり $\\cos c=c$ となる $c$ が $0<c<\\dfrac{\\pi}{2}$ にある.")


def tab_continuity():
    _one_sided()
    _definition()
    _glue()
    _diff_cont()
    _basic()
    _ivt()
    _practice()


# ------------------------------------------------------------
# コラム 二分法とニュートン法
# ------------------------------------------------------------
# 名前 → (f, f', 二分法の区間, ニュートン法の初期値の候補, 図の範囲, 解の説明)
EQS = {
    "$x^2-2=0$": (lambda x: x ** 2 - 2, lambda x: 2 * x, (1.0, 2.0), (0.3, 3.0, 2.0), (-0.2, 3.3), "$\\sqrt2$"),
    "$x^3+x-1=0$": (lambda x: x ** 3 + x - 1, lambda x: 3 * x ** 2 + 1, (0.0, 1.0), (-1.0, 2.0, 1.5), (-1.2, 2.2), "ただ1つの実数解"),
    "$\\cos x-x=0$": (lambda x: np.cos(x) - x, lambda x: -np.sin(x) - 1, (0.0, 1.0), (-0.5, 2.5, 2.0), (-1.0, 2.8), "ただ1つの実数解"),
}


def bisect(f, a, b, n):
    """二分法。[(a, b), ...] を n 回分返す(最初の区間を含む)"""
    out = [(a, b)]
    for _ in range(n):
        c = (a + b) / 2
        fc = f(c)
        if fc == 0:
            a = b = c
        elif (f(a) < 0) == (fc < 0):
            a = c
        else:
            b = c
        out.append((a, b))
    return out


def newton(f, df, x, n):
    """ニュートン法。[x0, x1, ..., xn](接線が水平になったら, そこで止める)"""
    out = [x]
    for _ in range(n):
        d = df(x)
        if abs(d) < 1e-12 or abs(x) > 1e6:
            break
        x = float(x - f(x) / d)
        out.append(x)
    return out


def _intro():
    st.subheader("方程式の解を数値で求める")
    st.markdown("$x^3+x-1=0$ や $\\cos x=x$ の解を, 簡単な式で表すことは難しい. しかし, 近似値ならいくらでも正確に求められる. "
                "中間値の定理を使う**二分法**と, 接線を使う**ニュートン法**を比べよう.")
    return st.radio("方程式", list(EQS), horizontal=True, key="nb_f")


def _bisection(name):
    st.subheader("二分法")
    st.markdown("$f(x)$ が連続で, $f(a)$ と $f(b)$ の符号が異なるとき, 解は $a<x<b$ にある. 中点 $c=\\dfrac{a+b}{2}$ での $f(c)$ の符号を調べ, **符号が変わるほうの半分**を残す. これをくり返す.")
    f, _, (a0, b0), _, _, _ = EQS[name]
    n = st.slider("くり返しの回数", 0, 12, 2, key="nb_n")
    steps = bisect(f, a0, b0, n)
    a, b = steps[-1]
    c1, c2 = st.columns([1, 2])
    with c1:
        rows = ["| 回 | 区間 | 幅 |", "|---|---|---|"] + [f"| {i} | ${u:.5f}\\sim{v:.5f}$ | ${v - u:.5f}$ |" for i, (u, v) in list(enumerate(steps))[-6:]]
        st.markdown("\n".join(rows))
    with c2:
        x = np.linspace(a0, b0, 300)
        fig = go.Figure()
        fig.add_trace(_line(x, f(x), "y = f(x)"))
        fig.add_trace(_line([a0, b0], [0, 0], color=GRAY, width=1))
        y = f(x)
        h = float(np.max(y) - np.min(y))
        for i, (u, v) in enumerate(steps[:7]):
            fig.add_trace(_line([u, v], [float(np.min(y)) - 0.07 * h * (i + 1)] * 2, "残した区間" if i == 0 else None, C3, 5))
        fig.add_trace(_line([a, a], [float(np.min(y)) - 0.55 * h, float(np.max(y))], color=C4, width=1.5, dash="dot"))
        fig.add_trace(_line([b, b], [float(np.min(y)) - 0.55 * h, float(np.max(y))], color=C4, width=1.5, dash="dot"))
        layout(fig, height=380, xlab="x", ylab="y")
        show(fig, key="nb_fig1")
    st.markdown("1回ごとに区間の幅が半分になるので, $n$ 回後の幅は $\\dfrac{b-a}{2^n}$. $10$ 回で約 $\\dfrac{1}{1000}$ ($2^{10}=1024$)になり, $10$ 回ごとに小数で約 $3$ 桁ずつ正確になる. 遅いが, **必ず解に近づく**.")


def _newton(name):
    st.subheader("ニュートン法")
    st.markdown("解に近い値 $x_0$ から出発する. 曲線 $y=f(x)$ の, $x=x_0$ の点での**接線**が $x$ 軸と交わる点を $x_1$ とし, これをくり返す. "
                "接線は点 $(x_n,\\ f(x_n))$ を通り傾き $f'(x_n)$ の直線なので, $x$ 軸まで下がる(上がる)のに必要な横の移動は $\\dfrac{f(x_n)}{f'(x_n)}$ である. よって")
    st.latex(r"x_{n+1}=x_n-\frac{f(x_n)}{f'(x_n)}\qquad(f'(x_n)\neq 0)")
    f, df, _, (lo, hi, ini), rg, memo = EQS[name]
    c1, c2 = st.columns([1, 2])
    with c1:
        x0 = st.slider("初期値 $x_0$", lo, hi, ini, 0.1, key=f"nb_x0_{name}")
        n = st.slider("くり返しの回数", 0, 6, 1, key="nb_m")
        xs = newton(f, df, x0, n)
        st.markdown("\n".join(["| $n$ | $x_n$ |", "|---|---|"] + [f"| {i} | ${v:.10f}$ |" for i, v in enumerate(xs)]))
    with c2:
        x = np.linspace(*rg, 400)
        fig = go.Figure()
        fig.add_trace(_line(x, f(x), "y = f(x)"))
        fig.add_trace(_line(list(rg), [0, 0], color=GRAY, width=1))
        for i, (u, v) in enumerate(zip(xs, xs[1:])):
            fig.add_trace(_line([u, u], [0, float(f(u))], color=GRAY, width=1, dash="dot"))
            fig.add_trace(_line([u, v], [float(f(u)), 0], "接線" if i == 0 else None, C4, 2))
        fig.add_trace(go.Scatter(x=xs, y=[float(f(v)) for v in xs], mode="markers", marker=dict(color=C2, size=9), name="曲線上の点"))
        y = f(x)
        lim = max(3.0, abs(float(f(x0))) * 1.15)
        layout(fig, height=420, xlab="x", ylab="y", xrange=rg, yrange=(max(float(np.min(y)) - 0.5, -lim), min(float(np.max(y)) + 0.5, lim)))
        show(fig, key="nb_fig2")
    st.markdown(f"求めている解は{memo}である. 解に近づくと, 正しい桁数が1回ごとに**およそ2倍**になる(解で $f'(x)\\neq 0$ のとき).")


def _caution():
    st.subheader("2つの方法の比較")
    st.markdown("| | 二分法 | ニュートン法 |\n|---|---|---|\n"
                "| 必要なもの | 連続, 符号の異なる2点 | 微分可能, 解に近い初期値 |\n"
                "| 速さ | 1回で幅が半分 | 解の近くでは非常に速い |\n"
                "| 確実さ | 必ず解に近づく | 初期値によっては失敗する |")
    st.markdown("**失敗する例** $f(x)=x^3-2x+2$ で $x_0=0$ とすると, $x_1=0-\\dfrac{2}{-2}=1$, $x_2=1-\\dfrac11=0$ となり, $0$ と $1$ を行き来し続ける. "
                "また, $f'(x_n)=0$ になると接線が $x$ 軸と平行になり, 次の値が決まらない. 実際の計算では, 二分法で解のおよその位置を決めてから, ニュートン法に切りかえるとよい.")
    st.markdown("**平方根の計算** $x^2=N$ $(N>0)$ にニュートン法を使うと")
    st.latex(r"x_{n+1}=x_n-\frac{x_n^2-N}{2x_n}=\frac12\left(x_n+\frac{N}{x_n}\right)")
    st.markdown("となる. 四則計算だけで平方根が求められる.")
    with st.expander("Python で計算する"):
        st.code('''from math import cos, sin

def bisect(f, a, b, eps=1e-10):
    while b - a > eps:
        c = (a + b) / 2
        if f(a) * f(c) <= 0:   # 左半分で符号が変わる
            b = c
        else:
            a = c
    return (a + b) / 2

def newton(f, df, x, n=6):
    for _ in range(n):
        x = x - f(x) / df(x)
        print(x)
    return x

f = lambda x: cos(x) - x
print(bisect(f, 0, 1))
newton(f, lambda x: -sin(x) - 1, 1.0)''', language="python")


def _practice_n():
    st.subheader("練習問題")
    st.markdown(
        "**問1** $f(x)=x^3+x-1$ について, 区間 $0<x<1$ から始めて二分法を2回行い, 解のある区間を求めよ.\n\n"
        "**問2** $x^2-3=0$ に, $x_0=2$ としてニュートン法を2回使い, $\\sqrt3$ の近似値を分数で求めよ.\n\n"
        "**問3** 幅 $1$ の区間から二分法を始めて, 幅を $\\dfrac{1}{10000}$ 以下にするには, 何回くり返せばよいか.")
    if st.toggle("解答・解説を表示", key="pr_nb"):
        st.markdown(
            "**答1** $f\\left(\\dfrac12\\right)=\\dfrac18+\\dfrac12-1=-\\dfrac38<0$ なので $\\dfrac12<x<1$. "
            "$f\\left(\\dfrac34\\right)=\\dfrac{27}{64}+\\dfrac34-1=\\dfrac{11}{64}>0$ なので $\\dfrac12<x<\\dfrac34$.\n\n"
            "**答2** $x_{n+1}=\\dfrac12\\left(x_n+\\dfrac{3}{x_n}\\right)$ より $x_1=\\dfrac12\\left(2+\\dfrac32\\right)=\\dfrac74$, "
            "$x_2=\\dfrac12\\left(\\dfrac74+\\dfrac{12}{7}\\right)=\\dfrac{97}{56}=1.73214\\cdots$ ($\\sqrt3=1.73205\\cdots$).\n\n"
            "**答3** $\\dfrac{1}{2^n}\\leqq\\dfrac{1}{10000}$, つまり $2^n\\geqq 10000$. $2^{13}=8192$, $2^{14}=16384$ より $14$ 回.")


def tab_solve():
    name = _intro()
    _bisection(name)
    _newton(name)
    _caution()
    _practice_n()
