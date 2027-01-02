"""数学IIA 1章 1節 1+. 関数の補足(式の代入, 定義域と値域, 偶関数・奇関数, 平行移動)"""
import numpy as np
import plotly.graph_objects as go
import streamlit as st

from common import C1, C2, C3, GRAY, layout, show
from topics.practice import answer

# 定義域と値域で使う関数:名前 → (計算する関数, 定義域の左端, 右端, 頂点の x 座標(なければ None))
RANGE_FUNCS = {
    "$y=x^2-2x$": (lambda x: x ** 2 - 2 * x, -3.0, 5.0, 1.0),
    "$y=4-x^2$": (lambda x: 4 - x ** 2, -4.0, 4.0, 0.0),
    "$y=2x-1$": (lambda x: 2 * x - 1, -3.0, 4.0, None),
    "$y=\\sqrt{x}$": (lambda x: np.sqrt(np.maximum(x, 0)), 0.0, 9.0, None),
}

# 偶関数・奇関数:名前 → (計算する関数, f(-x) の計算, 結論)
PARITY_FUNCS = {
    "$x^2$": (lambda x: x ** 2, "f(-x)=(-x)^2=x^2=f(x)", "偶関数"),
    "$\\cos x$": (np.cos, "f(-x)=\\cos(-x)=\\cos x=f(x)", "偶関数"),
    "$x^3$": (lambda x: x ** 3, "f(-x)=(-x)^3=-x^3=-f(x)", "奇関数"),
    "$\\sin x$": (np.sin, "f(-x)=\\sin(-x)=-\\sin x=-f(x)", "奇関数"),
    "$x^3-3x$": (lambda x: x ** 3 - 3 * x, "f(-x)=(-x)^3-3(-x)=-(x^3-3x)=-f(x)", "奇関数"),
    "$x^2+x$": (lambda x: x ** 2 + x, "f(-x)=(-x)^2+(-x)=x^2-x", "どちらでもない"),
    "$2^x$": (lambda x: 2.0 ** x, "f(-x)=2^{-x}", "どちらでもない"),
}


def value_range(f, a, b, vertex=None):
    """区間 [a, b] での最小値と最大値(単調な関数か, 頂点が1つの2次関数)"""
    xs = [a, b] + ([vertex] if vertex is not None and a <= vertex <= b else [])
    ys = [float(f(x)) for x in xs]
    return min(ys), max(ys)


def shifted_tex(kind, p, q):
    """y = f(x - p) + q の式"""
    inner = "x" if p == 0 else f"x{'-' if p > 0 else '+'}{abs(p):g}"
    par = inner if p == 0 else f"({inner})"
    body = {"x^2": f"{par}^2", "sqrt": rf"\sqrt{{{inner}}}", "sin": rf"\sin {par}"}[kind]
    return body + ("" if q == 0 else f"{'+' if q > 0 else '-'}{abs(q):g}")


def _definition():
    st.subheader("関数と記号 $f(x)$")
    st.markdown(
        "$x$ の値を1つ決めると $y$ の値がただ1つ決まるとき, $y$ は $x$ の**関数**であるといい, $y=f(x)$ と書く. "
        "$f(a)$ は, $x=a$ のときの $y$ の値を表す.\n\n"
        "$f(x)$ の $x$ には, 数だけでなく**式**も代入できる. 例えば $f(x)=x^2-3x$ のとき")
    st.latex(r"""\begin{aligned}
f(2)&=2^2-3\cdot 2=-2\\
f(a+h)&=(a+h)^2-3(a+h)\\
&=a^2+2ah+h^2-3a-3h
\end{aligned}""")
    st.info("$f(a+h)$ の計算は, 導関数を定義から求めるときに毎回使う. $f(a)+h$ や $f(a)+f(h)$ とは違うことに注意しよう.")


def _domain():
    st.subheader("定義域と値域")
    st.markdown(
        "$x$ のとりうる値の範囲を**定義域**, それに応じて $y$ がとる値の範囲を**値域**という. "
        "定義域が書かれていないときは, 式が意味をもつ $x$ 全体を定義域とする.\n\n"
        "- 分数関数 $\\dfrac{1}{x}$: 分母が $0$ にならない範囲($x\\neq 0$)\n"
        "- 無理関数 $\\sqrt{x}$: 根号の中が $0$ 以上の範囲($x\\geqq 0$)\n"
        "- 対数関数 $\\log x$: 真数が正の範囲($x>0$)")
    c1, c2 = st.columns([1, 2])
    with c1:
        name = st.radio("関数", list(RANGE_FUNCS), key="fn_range_f")
        f, lo, hi, vx = RANGE_FUNCS[name]
        a, b = st.slider("定義域 $a\\leqq x\\leqq b$", lo, hi, (max(lo, 0.0), min(hi, 3.0)), 0.5, key=f"fn_range_ab_{name}")
        m, M = value_range(f, a, b, vx)
        st.markdown(f"定義域: ${a:g}\\leqq x\\leqq {b:g}$")
        if a == b:
            st.markdown(f"値域: $y={m:.4g}$ だけ")
        else:
            st.markdown(f"値域: ${m:.4g}\\leqq y\\leqq {M:.4g}$")
        st.caption("赤い線が定義域の部分のグラフ, 緑の線が値域(小数は四捨五入した値).")
    with c2:
        x, xs = np.linspace(lo, hi, 300), np.linspace(a, b, 200)
        fig = go.Figure()
        fig.add_trace(go.Scatter(x=x, y=f(x), mode="lines", line=dict(color=GRAY, dash="dot"), name="グラフ全体"))
        fig.add_trace(go.Scatter(x=xs, y=f(xs), mode="lines", line=dict(color=C2, width=4), name="定義域の部分"))
        fig.add_trace(go.Scatter(x=[lo, lo], y=[m, M], mode="lines+markers", line=dict(color=C3, width=5), name="値域"))
        layout(fig, height=400, xlab="x", ylab="y")
        show(fig, key="fn_range_fig")
    st.warning("2次関数の値域は, 両端の値だけでは決まらない. 頂点が定義域に入っているかどうかを必ず確かめよう.")


def _parity():
    st.subheader("偶関数と奇関数")
    st.markdown("定義域のすべての $x$ について")
    st.latex(r"""\begin{aligned}
f(-x)&=f(x)&&\text{のとき 偶関数}\\
f(-x)&=-f(x)&&\text{のとき 奇関数}
\end{aligned}""")
    st.markdown("という. 偶関数のグラフは $y$ 軸に関して対称, 奇関数のグラフは原点に関して対称である.")
    c1, c2 = st.columns([1, 2])
    with c1:
        name = st.radio("関数 $f(x)$", list(PARITY_FUNCS), key="fn_par_f")
        f, calc, kind = PARITY_FUNCS[name]
        t = st.slider("$t$", 0.1, 3.0, 1.5, 0.1, key="fn_par_t")
        st.markdown(f"$f(t)={float(f(t)):.3f}$, $\\ f(-t)={float(f(-t)):.3f}$")
        st.latex(calc)
        st.markdown({"偶関数": "すべての $x$ で $f(-x)=f(x)$ なので, **偶関数**である.",
                     "奇関数": "すべての $x$ で $f(-x)=-f(x)$ なので, **奇関数**である.",
                     "どちらでもない": "$f(x)$ とも $-f(x)$ とも一致しないので, **どちらでもない**関数である."}[kind])
    with c2:
        x = np.linspace(-3, 3, 401)
        fig = go.Figure()
        fig.add_trace(go.Scatter(x=x, y=f(x), mode="lines", line=dict(color=C1, width=3), name="y = f(x)"))
        fig.add_trace(go.Scatter(x=[t], y=[float(f(t))], mode="markers", marker=dict(color=C2, size=12), name="(t, f(t))"))
        fig.add_trace(go.Scatter(x=[-t], y=[float(f(-t))], mode="markers", marker=dict(color=C3, size=12), name="(−t, f(−t))"))
        fig.add_trace(go.Scatter(x=[-t, t], y=[float(f(-t)), float(f(t))], mode="lines",
                                 line=dict(color=GRAY, dash="dot"), showlegend=False, hoverinfo="skip"))
        layout(fig, height=400, xlab="x", ylab="y", xrange=(-3.2, 3.2))
        show(fig, key="fn_par_fig")
    st.caption("1つの t で f(−t) = f(t) となっても偶関数とは限らない. 「すべての x で」成り立つことを式で確かめる.")


def _shift():
    st.subheader("グラフの平行移動")
    st.markdown("$y=f(x)$ のグラフを $x$ 軸方向に $p$, $y$ 軸方向に $q$ だけ平行移動したグラフの式は")
    st.latex(r"y-q=f(x-p)\qquad\text{すなわち}\qquad y=f(x-p)+q")
    c1, c2 = st.columns([1, 2])
    base = {"$y=x^2$": ("x^2", lambda x: x ** 2, -3.0, 3.0), "$y=\\sqrt{x}$": ("sqrt", np.sqrt, 0.0, 6.0),
            "$y=\\sin x$": ("sin", np.sin, -6.0, 6.0)}
    with c1:
        name = st.radio("もとの関数", list(base), key="fn_sh_f")
        p = st.slider("$p$", -3.0, 3.0, 1.0, 0.5, key="fn_sh_p")
        q = st.slider("$q$", -3.0, 3.0, 1.0, 0.5, key="fn_sh_q")
        kind, f, lo, hi = base[name]
        st.latex("y=" + shifted_tex(kind, p, q))
    with c2:
        x = np.linspace(lo, hi, 300)
        fig = go.Figure()
        fig.add_trace(go.Scatter(x=x, y=f(x), mode="lines", line=dict(color=GRAY, dash="dot"), name="もとのグラフ"))
        fig.add_trace(go.Scatter(x=x + p, y=f(x) + q, mode="lines", line=dict(color=C2, width=3), name="平行移動したグラフ"))
        layout(fig, height=400, xlab="x", ylab="y", xrange=(-7, 9), yrange=(-5, 10))
        show(fig, key="fn_sh_fig")
    st.markdown("$x$ 軸の**正**の向きに $p$ 動かすとき, 式は $x+p$ ではなく $x-p$ になる. "
                "移動後の点 $(x,\\ y)$ を, もとの位置 $(x-p,\\ y-q)$ に戻して $y=f(x)$ に代入すると考えるとよい.")


def _practice():
    st.subheader("練習問題")
    st.markdown(
        "**問1** $f(x)=x^2-3x$ のとき, $f(-1)$, $f(a+h)-f(a)$ を求めよ.\n\n"
        "**問2** 関数 $y=\\sqrt{4-2x}$ の定義域と値域を求めよ.\n\n"
        "**問3** 次の関数は, 偶関数, 奇関数, どちらでもない, のどれか. "
        "(1) $x^4-3x^2$　(2) $x^3+x$　(3) $x\\sin x$　(4) $x^2+x+1$\n\n"
        "**問4** $y=\\dfrac{2}{x}$ のグラフを $x$ 軸方向に $3$, $y$ 軸方向に $-1$ だけ平行移動したグラフの式を求め, 定義域と値域を答えよ.")
    if answer("pr_fx"):
        st.markdown(
            "**答1** $f(-1)=1+3=4$. $f(a+h)-f(a)=(a^2+2ah+h^2-3a-3h)-(a^2-3a)=2ah+h^2-3h$.\n\n"
            "**答2** $4-2x\\geqq 0$ より, 定義域は $x\\leqq 2$. 根号の値は $0$ 以上のすべての値をとるので, 値域は $y\\geqq 0$.\n\n"
            "**答3** (1) $(-x)^4-3(-x)^2=x^4-3x^2$ なので偶関数. "
            "(2) $(-x)^3+(-x)=-(x^3+x)$ なので奇関数. "
            "(3) $(-x)\\sin(-x)=x\\sin x$ なので偶関数(奇関数と奇関数の積は偶関数). "
            "(4) $f(1)=3$, $f(-1)=1$ で, $f(-1)$ は $f(1)$ とも $-f(1)$ とも異なるので, どちらでもない.\n\n"
            "**答4** $y=\\dfrac{2}{x-3}-1$. 定義域は $x\\neq 3$, 値域は $y\\neq -1$.")


def tab_extra():
    _definition()
    _domain()
    _parity()
    _shift()
    _practice()
