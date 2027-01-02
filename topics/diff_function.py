"""数学IIA 1章 1節 1. 関数とその性質(1年生の復習: 基本的な関数のグラフと, 三角関数の公式)"""
import numpy as np
import plotly.graph_objects as go
import streamlit as st

from common import C1, C2, C3, C4, GRAY, fold, layout, show
from topics.practice import answer

KINDS = ["$y=x^n$", "$y=\\sqrt{x}$", "$y=a^x$", "$y=\\log_a x$", "$y=\\sin x$", "$y=\\cos x$", "$y=\\tan x$"]
BASES = {"1/3": 1 / 3, "1/2": 1 / 2, "2": 2.0, "3": 3.0, "10": 10.0}
PI_TICKS = dict(tickvals=[k * np.pi / 2 for k in range(-4, 5)],
                ticktext=["−2π", "−3π/2", "−π", "−π/2", "0", "π/2", "π", "3π/2", "2π"])


def base_tex(name):
    return rf"\frac{{1}}{{{name[2:]}}}" if "/" in name else name


def facts(kind, n=2, a="2"):
    """(定義域, 値域, 特徴のリスト)"""
    up = BASES[a] > 1
    mono = "増加する($a>1$)" if up else "減少する($0<a<1$)"
    if kind == KINDS[0]:
        if n % 2:
            return "実数全体", "実数全体", ["原点に関して対称(奇関数)", "つねに増加する", "点 $(0,\\ 0)$, $(1,\\ 1)$, $(-1,\\ -1)$ を通る"]
        return "実数全体", "$y\\geqq 0$", ["$y$ 軸に関して対称(偶関数)", "$x\\leqq 0$ で減少, $x\\geqq 0$ で増加", "点 $(0,\\ 0)$, $(1,\\ 1)$, $(-1,\\ 1)$ を通る"]
    return {
        KINDS[1]: ("$x\\geqq 0$", "$y\\geqq 0$", ["つねに増加する", "$y=x^2\\ (x\\geqq 0)$ と直線 $y=x$ に関して対称", "点 $(0,\\ 0)$, $(1,\\ 1)$ を通る"]),
        KINDS[2]: ("実数全体", "$y>0$", ["つねに" + mono, "点 $(0,\\ 1)$, $(1,\\ a)$ を通る", "漸近線は $x$ 軸", "$y=\\log_a x$ と直線 $y=x$ に関して対称"]),
        KINDS[3]: ("$x>0$", "実数全体", ["つねに" + mono, "点 $(1,\\ 0)$, $(a,\\ 1)$ を通る", "漸近線は $y$ 軸", "$y=a^x$ と直線 $y=x$ に関して対称"]),
        KINDS[4]: ("実数全体", "$-1\\leqq y\\leqq 1$", ["周期 $2\\pi$", "原点に関して対称(奇関数)"]),
        KINDS[5]: ("実数全体", "$-1\\leqq y\\leqq 1$", ["周期 $2\\pi$", "$y$ 軸に関して対称(偶関数)", "$y=\\sin x$ を $x$ 軸方向に $-\\dfrac{\\pi}{2}$ 平行移動したグラフ"]),
        KINDS[6]: ("$x\\neq\\dfrac{\\pi}{2}+m\\pi$ ($m$ は整数)", "実数全体",
                   ["周期 $\\pi$", "原点に関して対称(奇関数)", "漸近線は直線 $x=\\dfrac{\\pi}{2}+m\\pi$"]),
    }[kind]


def _line(x, y, name, color=C1, width=3, dash="solid"):
    return go.Scatter(x=x, y=y, mode="lines", line=dict(color=color, width=width, dash=dash), name=name)


def _graph(kind, n, a, pair):
    """基本的な関数の図"""
    fig = go.Figure()
    b = BASES[a]
    trig = kind in KINDS[4:]
    if kind == KINDS[0]:
        x = np.linspace(-3, 3, 601)
        fig.add_trace(_line(x, x ** n, f"y = x^{n}"))
    elif kind == KINDS[1]:
        x = np.linspace(0, 4, 400) ** 2 / 4
        fig.add_trace(_line(x, np.sqrt(x), "y = √x"))
        if pair:
            x = np.linspace(0, 2, 200)
            fig.add_trace(_line(x, x ** 2, "y = x² (x ≧ 0)", C3, 2))
    elif kind in KINDS[2:4]:
        t = np.linspace(-4, 4, 500)                  # 指数のほう
        t = t[b ** t <= 12]
        ex = _line(t, b ** t, f"y = ({a})^x", C1 if kind == KINDS[2] else C3, 3 if kind == KINDS[2] else 2)
        lo = _line(b ** t, t, f"y = log_({a}) x", C1 if kind == KINDS[3] else C3, 3 if kind == KINDS[3] else 2)
        main, other = (ex, lo) if kind == KINDS[2] else (lo, ex)
        fig.add_trace(main)
        if pair:
            fig.add_trace(other)
    elif kind == KINDS[6]:
        for k in range(-2, 3):
            x = np.linspace(k * np.pi - 1.45, k * np.pi + 1.45, 200)
            tr = _line(x, np.tan(x), "y = tan x")
            tr.showlegend = k == 0
            fig.add_trace(tr)
        for k in range(-2, 2):
            c = k * np.pi + np.pi / 2
            tr = _line([c, c], [-5, 5], "漸近線", GRAY, 1, "dash")
            tr.showlegend = k == 0
            fig.add_trace(tr)
    else:
        x = np.linspace(-2 * np.pi, 2 * np.pi, 600)
        f, nm = (np.sin, "sin") if kind == KINDS[4] else (np.cos, "cos")
        fig.add_trace(_line(x, f(x), f"y = {nm} x"))
    if pair and kind in KINDS[1:4]:
        fig.add_trace(_line([-4, 6], [-4, 6], "y = x", GRAY, 1, "dash"))
    if trig:
        layout(fig, height=400, xlab="x", ylab="y", xrange=(-6.5, 6.5), yrange=(-4, 4) if kind == KINDS[6] else (-1.6, 1.6))
        fig.update_xaxes(**PI_TICKS)
    elif kind == KINDS[0]:
        layout(fig, height=400, xlab="x", ylab="y", xrange=(-2.6, 2.6), yrange=(-4, 5))
    else:
        layout(fig, height=420, xlab="x", ylab="y", xrange=(-4, 6), yrange=(-4, 6))
    return fig


def _basic():
    st.subheader("基本的な関数のグラフ")
    st.markdown("微分積分で使う基本的な関数である. グラフの形, $x$ のとりうる値の範囲(**定義域**), $y$ のとる値の範囲(**値域**)を思い出そう.")
    c1, c2 = st.columns([1, 2])
    with c1:
        kind = st.radio("関数", KINDS, key="fn_kind")
        n, a, pair = 2, "2", False
        if kind == KINDS[0]:
            n = st.slider("$n$", 1, 6, 2, key="fn_n")
        if kind in KINDS[2:4]:
            a = st.select_slider("底 $a$", list(BASES), value="2", key="fn_a")
        if kind in KINDS[1:4]:
            pair = st.checkbox("対になる関数と $y=x$ も表示", key="fn_pair")
    with c2:
        show(_graph(kind, n, a, pair), key="fn_basic_fig")
    dom, ran, feats = facts(kind, n, a)
    head = {KINDS[0]: f"$y=x^{n}$", KINDS[2]: rf"$y=\left({base_tex(a)}\right)^x$" if "/" in a else f"$y={a}^x$",
            KINDS[3]: rf"$y=\log_{{{base_tex(a)}}}x$"}.get(kind, kind)
    st.markdown(f"{head}　定義域: {dom}　値域: {ran}\n\n" + "\n".join(f"- {t}" for t in feats))
    with fold("指数と対数の計算の復習"):
        st.markdown("$a>0$, $a\\neq 1$, $M>0$, $N>0$ とする. 対数は $\\ y=\\log_a x\\iff x=a^y\\ $ で定められる.")
        st.latex(r"""\begin{aligned}
&a^{p}a^{q}=a^{p+q},\quad (a^{p})^{q}=a^{pq}\\
&a^{-p}=\frac{1}{a^{p}},\quad a^{\frac{m}{n}}=\sqrt[n]{a^{m}}\\
&\log_a MN=\log_a M+\log_a N\\
&\log_a\frac{M}{N}=\log_a M-\log_a N\\
&\log_a M^{p}=p\log_a M\\
&\log_a M=\frac{\log_b M}{\log_b a}\quad(b>0,\ b\neq 1)
\end{aligned}""")


def _circle():
    st.subheader("単位円と三角関数")
    st.markdown("角 $\\theta$ の動径と単位円の交点を $\\mathrm{P}(x,\\ y)$ とすると $\\cos\\theta=x$, $\\sin\\theta=y$, $\\tan\\theta=\\dfrac{y}{x}\\ (x\\neq 0)$.")
    c1, c2 = st.columns([1, 2])
    with c1:
        k = st.slider("$\\theta$ ($\\pi/12$ の何倍か)", -24, 24, 4, key="fn_theta")
        t = k * np.pi / 12
        c, s = np.cos(t), np.sin(t)
        st.markdown(f"$\\theta=\\dfrac{{{k}\\pi}}{{12}}={k * 15}^\\circ$")
        st.markdown(f"$\\cos\\theta={c + 0.0:.3f}$\n\n$\\sin\\theta={s + 0.0:.3f}$\n\n"
                    + (f"$\\tan\\theta={s / c:.3f}$" if abs(c) > 1e-9 else "$\\tan\\theta$ は定義されない"))
    with c2:
        u = np.linspace(0, 2 * np.pi, 200)
        arc = np.linspace(0, t, 60)
        fig = go.Figure()
        fig.add_trace(_line(np.cos(u), np.sin(u), "単位円", GRAY, 1.5))
        fig.add_trace(_line([0, c], [0, s], "動径", C4, 3))
        fig.add_trace(_line(0.2 * np.cos(arc), 0.2 * np.sin(arc), "角 θ", C4, 2))
        fig.add_trace(_line([0, c], [0, 0], "cos θ", C1, 5))
        fig.add_trace(_line([c, c], [0, s], "sin θ", C2, 5))
        layout(fig, height=420, equal=True, xlab="x", ylab="y", xrange=(-1.3, 1.3), yrange=(-1.3, 1.3))
        show(fig, key="fn_circle_fig")


def _formulas():
    st.subheader("三角関数の公式")
    st.markdown("**相互関係**")
    st.latex(r"\begin{aligned}&\sin^2\theta+\cos^2\theta=1\\ &\tan\theta=\frac{\sin\theta}{\cos\theta},\quad 1+\tan^2\theta=\frac{1}{\cos^2\theta}\quad(\cos\theta\neq 0)\end{aligned}")
    st.markdown("**加法定理**(複号同順)")
    st.latex(r"""\begin{aligned}
\sin(\alpha\pm\beta)&=\sin\alpha\cos\beta\pm\cos\alpha\sin\beta\\
\cos(\alpha\pm\beta)&=\cos\alpha\cos\beta\mp\sin\alpha\sin\beta\\
\tan(\alpha\pm\beta)&=\frac{\tan\alpha\pm\tan\beta}{1\mp\tan\alpha\tan\beta}
\end{aligned}""")
    st.caption("tan の公式は, 出てくる tan がすべて定義され, 分母が 0 でないときに成り立つ. 下の公式は, すべて加法定理から導ける.")
    t1, t2, t3, t4 = st.tabs(["2倍角・半角", "積 → 和", "和 → 積", "合成"])
    with t1:
        st.latex(r"""\begin{aligned}
\sin 2\alpha&=2\sin\alpha\cos\alpha\\
\cos 2\alpha&=\cos^2\alpha-\sin^2\alpha\\
&=2\cos^2\alpha-1=1-2\sin^2\alpha\\
\sin^2\frac{\alpha}{2}&=\frac{1-\cos\alpha}{2},\quad \cos^2\frac{\alpha}{2}=\frac{1+\cos\alpha}{2}
\end{aligned}""")
        st.markdown("$\\beta=\\alpha$ とした加法定理が2倍角の公式である. $\\sin^2\\alpha=\\dfrac{1-\\cos 2\\alpha}{2}$ の形は, 積分の計算でよく使う.")
    with t2:
        st.latex(r"""\begin{aligned}
\sin\alpha\cos\beta&=\frac12\{\sin(\alpha+\beta)+\sin(\alpha-\beta)\}\\
\cos\alpha\sin\beta&=\frac12\{\sin(\alpha+\beta)-\sin(\alpha-\beta)\}\\
\cos\alpha\cos\beta&=\frac12\{\cos(\alpha+\beta)+\cos(\alpha-\beta)\}\\
\sin\alpha\sin\beta&=-\frac12\{\cos(\alpha+\beta)-\cos(\alpha-\beta)\}
\end{aligned}""")
        st.markdown("加法定理の $\\alpha+\\beta$ の式と $\\alpha-\\beta$ の式を, 足すか引くかすると得られる.")
    with t3:
        st.latex(r"""\begin{aligned}
\sin A+\sin B&=2\sin\frac{A+B}{2}\cos\frac{A-B}{2}\\
\sin A-\sin B&=2\cos\frac{A+B}{2}\sin\frac{A-B}{2}\\
\cos A+\cos B&=2\cos\frac{A+B}{2}\cos\frac{A-B}{2}\\
\cos A-\cos B&=-2\sin\frac{A+B}{2}\sin\frac{A-B}{2}
\end{aligned}""")
        st.markdown("積を和に直す公式で $\\alpha+\\beta=A$, $\\alpha-\\beta=B$ とおいたものである. "
                    "$\\sin A-\\sin B$ の式は, $\\sin x$ の導関数を求めるときに使う.")
    with t4:
        st.latex(r"a\sin x+b\cos x=\sqrt{a^2+b^2}\,\sin(x+\alpha)")
        st.markdown("$a$, $b$ の少なくとも一方は $0$ でないとする. $\\alpha$ は, 点 $(a,\\ b)$ を通る動径の表す角で, "
                    "$\\cos\\alpha=\\dfrac{a}{\\sqrt{a^2+b^2}}$, $\\sin\\alpha=\\dfrac{b}{\\sqrt{a^2+b^2}}$ を満たす.")


def _play():
    st.subheader("公式をグラフで確かめる")
    st.markdown("左辺を太い線, 右辺を破線でかく. 値を変えても, 2つのグラフはいつも重なる.")
    x = np.linspace(-2 * np.pi, 2 * np.pi, 600)
    mode = st.radio("公式", ["加法定理", "積 → 和", "合成"], horizontal=True, key="fn_play")
    fig = go.Figure()
    if mode == "加法定理":
        k = st.slider("$\\beta$ ($\\pi/12$ の何倍か)", -12, 12, 4, key="fn_beta")
        b = k * np.pi / 12
        st.latex(r"\sin(x+\beta)=\sin x\cos\beta+\cos x\sin\beta")
        left, right = np.sin(x + b), np.sin(x) * np.cos(b) + np.cos(x) * np.sin(b)
        parts = [(np.sin(x) * np.cos(b), "sin x cos β"), (np.cos(x) * np.sin(b), "cos x sin β")]
    elif mode == "積 → 和":
        m = st.slider("$m$", 1, 8, 5, key="fn_m")
        n = st.slider("$n$", 1, 8, 3, key="fn_nn")
        st.latex(rf"\sin {m if m > 1 else ''}x\cos {n if n > 1 else ''}x=\frac12\{{\sin({m}+{n})x+\sin({m}-{n})x\}}")
        left = np.sin(m * x) * np.cos(n * x)
        parts = [(np.sin((m + n) * x) / 2, f"½ sin {m + n}x"), (np.sin((m - n) * x) / 2, f"½ sin({m - n}x)")]
        right = parts[0][0] + parts[1][0]
    else:
        a = st.slider("$a$", -3.0, 3.0, 1.0, 0.5, key="fn_sa")
        b = st.slider("$b$", -3.0, 3.0, 2.0, 0.5, key="fn_sb")
        r, al = float(np.hypot(a, b)), float(np.arctan2(b, a))
        if r == 0:
            st.info("$a=b=0$ のときは, つねに $0$ である. $a$ か $b$ を動かそう.")
        else:
            st.markdown(f"振幅 $\\sqrt{{a^2+b^2}}={r:.3f}$, $\\ \\alpha={al:.3f}$ (ラジアン)")
        left, right = a * np.sin(x) + b * np.cos(x), r * np.sin(x + al)
        parts = [(a * np.sin(x), "a sin x"), (b * np.cos(x), "b cos x")]
    for (y, nm), c in zip(parts, (C3, GRAY)):
        fig.add_trace(_line(x, y, nm, c, 1.3))
    fig.add_trace(_line(x, left, "左辺", C1, 6))
    fig.add_trace(_line(x, right, "右辺", C4, 2.5, "dash"))
    layout(fig, height=380, xlab="x", ylab="y")
    fig.update_xaxes(**PI_TICKS)
    show(fig, key="fn_play_fig")


def _practice():
    st.subheader("練習問題")
    st.markdown(
        "**問1** 次の関数の定義域と値域を答えよ. (1) $y=\\sqrt{x}$　(2) $y=2^x$　(3) $y=\\log_2 x$\n\n"
        "**問2** $\\dfrac{\\pi}{2}<\\theta<\\pi$, $\\sin\\theta=\\dfrac13$ のとき, $\\cos\\theta$, $\\tan\\theta$ の値を求めよ.\n\n"
        "**問3** $\\sin\\dfrac{5\\pi}{12}$ の値を求めよ.\n\n"
        "**問4** $\\sin x+\\sqrt3\\cos x$ を $r\\sin(x+\\alpha)$ の形に直し, 最大値と最小値を求めよ.\n\n"
        "**問5** $\\sin 3x\\cos x$ を和の形に直せ.")
    if answer("pr_fn"):
        st.markdown(
            "**答1** (1) 定義域 $x\\geqq 0$, 値域 $y\\geqq 0$. (2) 定義域は実数全体, 値域 $y>0$. (3) 定義域 $x>0$, 値域は実数全体.\n\n"
            "**答2** $\\cos^2\\theta=1-\\dfrac19=\\dfrac89$. $\\dfrac{\\pi}{2}<\\theta<\\pi$ では $\\cos\\theta<0$ なので "
            "$\\cos\\theta=-\\dfrac{2\\sqrt2}{3}$. $\\tan\\theta=\\dfrac{\\sin\\theta}{\\cos\\theta}=-\\dfrac{1}{2\\sqrt2}=-\\dfrac{\\sqrt2}{4}$.\n\n"
            "**答3** $\\dfrac{5\\pi}{12}=\\dfrac{\\pi}{4}+\\dfrac{\\pi}{6}$ なので, "
            "$\\sin\\dfrac{\\pi}{4}\\cos\\dfrac{\\pi}{6}+\\cos\\dfrac{\\pi}{4}\\sin\\dfrac{\\pi}{6}=\\dfrac{\\sqrt6+\\sqrt2}{4}$.\n\n"
            "**答4** $r=\\sqrt{1+3}=2$, $\\cos\\alpha=\\dfrac12$, $\\sin\\alpha=\\dfrac{\\sqrt3}{2}$ より $\\alpha=\\dfrac{\\pi}{3}$. "
            "よって $2\\sin\\left(x+\\dfrac{\\pi}{3}\\right)$ で, 最大値 $2$, 最小値 $-2$.\n\n"
            "**答5** $\\dfrac12\\{\\sin(3x+x)+\\sin(3x-x)\\}=\\dfrac12(\\sin 4x+\\sin 2x)$.")


def tab_function():
    _basic()
    _circle()
    _formulas()
    _play()
    _practice()
