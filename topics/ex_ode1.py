"""数学IIIA 4章 1節 の演習(1. 微分方程式の意味, 2. 微分方程式の解, 3. 変数分離形, 4. 1階線形微分方程式, 5. 同次形)

REGISTRY_MN 基本:階数 / 解を選ぶ / 定数を消去して作る　標準:現象を式で表す
REGISTRY_SL 基本:一般解を選ぶ / 初期条件から特殊解　標準:特異解
REGISTRY_SP 基本:dx/dt = f(t)x / いろいろな一般解　標準:初期値問題 / 冷却
REGISTRY_L1 基本:斉次 / 定数変化法の途中 / 一般解　標準:初期値問題 / 回路
REGISTRY_HM 基本:u = x/t とおいた式　標準:一般解 / 初期値問題
Choice.value は検算用の式(t, x, u, C, k の式)。graph は worksheet.py の ode(方向の場と解曲線)。
"""
import cmath
from fractions import Fraction

from topics.courses import IIIA
from topics.ex_core import Problem, ProblemType, Retry, lin_tex, render, tex_fr
from topics.ex_int1 import ch

F = Fraction
DX = r"\dfrac{dx}{dt}"
DU = r"\dfrac{du}{dt}"
ENV = dict(sqrt=cmath.sqrt, sin=cmath.sin, cos=cmath.cos, tan=cmath.tan, atan=cmath.atan, log=cmath.log, exp=cmath.exp, pi=cmath.pi)
PTS = [dict(t=0.73, x=0.41, u=0.57, C=1.37, k=0.83, C1=1.19, C2=0.67, A=0.91, B=1.43, D=0.37, y=0.66, z=1.12, v=0.38, r=1.4, P=0.77, Q=1.9),
       dict(t=1.31, x=1.62, u=1.23, C=0.59, k=0.47, C1=0.43, C2=1.57, A=1.21, B=0.29, D=1.73, y=0.35, z=0.58, v=1.07, r=0.8, P=1.6, Q=0.45)]
ANY = "ただし, $C$ は任意定数とする."


def ev(s):
    return [complex(eval(str(s), dict(ENV, **p))) for p in PTS]


def same(a, b):
    return all(abs(p - q) < 1e-9 * (1 + abs(p)) for p, q in zip(a, b))


def mk(title, level, st, ok, bad, hints, sol, meta, graph=None):
    """ok, bad は (TeX, 値の式) と [((TeX, 値の式), 指摘), ...]。式として等しい誤答は除く"""
    seen, keep = [ev(ok[1])], []
    for z, w in bad:
        v = ev(z[1])
        if all(not same(v, s) for s in seen):
            seen.append(v)
            keep.append((z[0], w, z[1]))
    return Problem(title, level, st, ch(ok, keep), hints=hints, solution=sol, meta=meta, graph=graph)


def field(e, t, x, P):
    return dict(kind="ode", e=e, t=[float(z) for z in t], x=[float(z) for z in x], P=[float(z) for z in P])


# ------------------------------------------------------------
# 式の部品
# ------------------------------------------------------------
def neg(s):
    return s.startswith("-")


def plus(a, b):
    """TeX の和"""
    return b if a in ("", "0") else a if b in ("", "0") else a + ("" if neg(b) else "+") + b


def flip(s):
    """先頭の符号だけを変える(単項式用)"""
    return s[1:] if neg(s) else "-" + s


def mon(c, n, v="t"):
    """c t^n"""
    c = F(c)
    if n == 0 or c == 0:
        return tex_fr(c)
    p = v if abs(n) == 1 else f"{v}^{{{abs(n)}}}"
    if n > 0:
        return lin_tex([(c, p)])
    d = "" if c.denominator == 1 else str(c.denominator)
    return rf"{'-' if c < 0 else ''}\dfrac{{{abs(c.numerator)}}}{{{d}{p}}}"


def monv(c, n, v="t"):
    return f"({F(c)})*{v}**({n})"


def ee(a, body="t"):
    """e^{a・body}"""
    return "1" if a == 0 else f"e^{{{lin_tex([(F(a), body)]).replace('dfrac', 'frac')}}}"


def par(s):
    """負の式にはかっこをつける(積分の中など)"""
    return rf"\left({s}\right)" if neg(s) else s


def cee(c, a, body="t"):
    """c e^{a・body}"""
    return tex_fr(c) if a == 0 else lin_tex([(F(c), ee(a, body))])


# 斉次 dx/dt = f(t)x の型: const(a), mon(a = (m+1)j), inv(a/t), cos, sin
def kernel(rng, kinds=("const", "mon", "inv", "cos", "sin")):
    k = rng.choice(kinds)
    a = rng.choice([1, 2, 3, -1, -2, -3] if k != "inv" else [2, 3, 4, -1, -2, -3])
    return (k, a, rng.choice([1, 1, 2]) if k == "mon" else 0)


def fx(K, s=1, v="x"):
    """s f(t) x の (TeX, 値)"""
    k, a, m = K
    a *= s
    if k == "const":
        return lin_tex([(a, v)]), f"({a})*{v}"
    if k == "mon":
        b = "t" if m == 1 else f"t^{m}"
        return lin_tex([(a * (m + 1), b + v)]), f"({a * (m + 1)})*t**{m}*{v}"
    if k == "inv":
        return rf"{'-' if a < 0 else ''}\dfrac{{{'' if abs(a) == 1 else abs(a)}{v}}}{{t}}", f"({a})*{v}/t"
    b = "\\" + k + " t"
    return lin_tex([(a, v + b)]), f"({a})*{v}*{k}(t)"


def pw(K, s=1):
    """s∫f dt の (指数の TeX の係数, 中身, 値)。inv は別あつかい"""
    k, a, m = K
    a *= s
    body, c = {"const": ("t", a), "mon": (f"t^{m + 1}", a), "cos": (r"\sin t", a), "sin": (r"\cos t", -a), "inv": (r"\log|t|", a)}[k]
    val = {"const": "t", "mon": f"t**{m + 1}", "cos": "sin(t)", "sin": "cos(t)", "inv": "log(t)"}[k]
    return c, body, f"({c})*{val}"


def hh(K, s=1, c="C"):
    """c e^{s∫f dt} の (TeX, 値)。c は "C", "u", "" """
    if K[0] == "inv":
        n = K[1] * s
        p = "t" if abs(n) == 1 else f"t^{{{abs(n)}}}"
        return (c + p if n > 0 else rf"\dfrac{{{c or 1}}}{{{p}}}"), f"{c or 1}*t**({n})"
    q, body, v = pw(K, s)
    return c + ee(q, body), f"{c or 1}*exp({v})"


X = lambda z: ("x=" + z[0], z[1])                                # noqa: E731
GEN = "一般解は, 任意定数を1個ふくむ解である."


def box(K):
    """図の範囲と最初の点"""
    return ((0.02, 4), (-5, 5), (1, 1)) if K[0] == "inv" else ((-3, 3), (-5, 5), (0, 1))


# ------------------------------------------------------------
# 1. 微分方程式の意味
# ------------------------------------------------------------
def dn(n, p=1):
    b = DX if n == 1 else rf"\dfrac{{d^{n}x}}{{dt^{n}}}"
    return b if p == 1 else rf"\left({b}\right)^{p}"


def g_ord(rng):
    n = rng.choice([1, 1, 2, 2, 3])
    p = rng.choice([2, 3]) if n == 1 else rng.choice([1, 1, 2, 3])
    q = rng.choice([2, 3, 4])
    a, b = rng.choice([1, 2, 3, 5]), rng.choice([1, 2, 3, -1, -2])
    mid = rng.choice(["t x", f"x^{q}"]) if n == 1 else rng.choice([dn(n - 1, q), "t" + dn(n - 1), dn(n - 1, q)])
    st = f"{dn(n, p)}{lin_tex([(1, '@'), (b, mid)])[1:]}={rng.choice([f't^{rng.choice([2, 3, 4])}', r'\sin t', '0', str(a)])}"
    why = lambda m: "ふくまれている導関数を, 何回微分したものか確かめよう. 累乗の指数や $t$ の次数は, 階数と関係ない."    # noqa: E731
    bad = [((rf"{m}\text{{階}}", str(m)), why(m)) for m in rng.sample([z for z in (1, 2, 3, 4) if z != n], 3)]
    return mk("微分方程式の階数", "基本", f"微分方程式 $\\displaystyle {st}$ の階数を答えよ.", (rf"{n}\text{{階}}", str(n)), bad, ["階数は, ふくまれる導関数の最高次数である.", "累乗の指数は数えない."],
              [f"ふくまれる導関数のうち, 微分した回数がもっとも多いのは ${dn(n)}$ なので, ${n}$ 階である."], dict(kind="ord", n=n))


def g_chk(rng):
    c = rng.choice([1, 2, 3, 4, 5, -1, -2, -3])
    if rng.random() < 0.5:
        a, j = rng.choice([1, 2, 3, -1, -2, -3]), rng.choice([1, 2, 3, 4, 5, -1, -2, -3])
        rt, rv = lin_tex([(a, "x")], -a * j), f"({a})*x+({-a * j})"
        S = lambda p, q, r: (lin_tex([(F(q), ee(r))], F(p)), f"({F(p)})+({F(q)})*exp(({r})*t)")                          # noqa: E731
        ok = S(j, c, a)
        bad = [(S(-j, c, a), "代入して, 定数の項を比べよう. 符号がちがう."), (S(j, c, -a), "微分すると指数の係数が前に出る. その符号を確かめよう."), (S(0, c, a), "定数の項が合わない."), (S(c, j, a), "定数の項と, $e$ にかかる係数が入れかわっている.")]
        sol = [f"$x={ok[0]}$ のとき ${DX}={cee(c * a, a)}$.", f"右辺は ${a}\\left({ok[0]}\\right){'+' if -a * j > 0 else ''}{-a * j}={cee(c * a, a)}$ となり, 一致する.".replace("$1\\left(", "$\\left(").replace("$-1\\left(", "$-\\left(")]
        g = field(rv, (-2, 2), (j - 6, j + 6), (0, j + c))
    else:
        n, m = rng.choice([2, 3, -1, -2]), rng.choice([1, 2, 3])
        if n == m:
            raise Retry
        j = rng.choice([1, 2, 3, -1, -2])                                                   # x = j t^m + c t^n
        d = j * (m - n)
        rt, rv = plus(fx(("inv", n, 0))[0], mon(d, m - 1)), f"({n})*x/t+{monv(d, m - 1)}"
        S = lambda p, q, r: (plus(mon(p, m), mon(q, r)), f"{monv(p, m)}+{monv(q, r)}")                                    # noqa: E731
        ok = S(j, c, n)
        bad = [(S(-j, c, n), "代入して, 両辺の係数を比べよう."), (S(d, c, n), f"${mon(d, m)}$ を代入して, 両辺の係数を比べよう."), (S(j, c, -n), f"${mon(c, -n)}$ の部分が, 左辺と右辺で一致しない."), (S(j, c, n + 1 if n + 1 else 1), "代入して, 両辺を比べよう."), (S(j + 1, c, n), "代入して, 両辺の係数を比べよう.")]
        bad = [z for z, r in zip(bad, (n, n, -n, n + 1 if n + 1 else 1, n)) if r != m]
        sol = [f"$x={ok[0]}$ のとき ${DX}={plus(mon(j * m, m - 1), mon(c * n, n - 1))}$.", f"右辺に代入すると ${plus(mon(j * n, m - 1), mon(c * n, n - 1))}{'' if d < 0 else '+'}{mon(d, m - 1)}={plus(mon(j * m, m - 1), mon(c * n, n - 1))}$ となり, 一致する."]
        g = field(rv, (0.02, 4), (-6, 6), (1, max(-5, min(5, j + c))))
    return mk("解になっている関数を選ぶ", "基本", f"次の関数のうち, 微分方程式 ${DX}={rt}$ の解であるものを選べ.", X(ok), [(X(z), w) for z, w in bad], ["それぞれの関数を微分して左辺を求める.", "同じ関数を右辺の $x$ に代入し, 左辺と等しくなるか調べる."], sol, dict(kind="ode", F=rv), g)


def g_mkd(rng):
    k = rng.choice(["pow", "exp", "gau", "lin", "sh"])
    R = lambda t, v: (f"{DX}={t}", v)                                                       # noqa: E731
    a = rng.choice([1, 2, 3, -1, -2, -3])
    view, P = ((-3, 3), (-5, 5)), (0, 1)
    if k == "pow":
        n = rng.choice([2, 4, 5, -1, -3, -4])
        cur, val, d, el = mon(1, n).replace("1}{", "C}{") if n < 0 else "C" + mon(1, n), f"C*t**({n})", ("C" if n < 0 else "") and rf"-\dfrac{{{'' if n == -1 else -n}C}}{{t^{{{1 - n}}}}}" or f"{n}C{mon(1, n - 1)}", f"C={mon(1, -n).replace('1}', 'x}') if n > 0 else mon(1, -n) + 'x'}"
        K = ("inv", n, 0)
        ok = fx(K)
        bad = [(fx(K, -1), "符号を確かめよう."), ((lin_tex([(n, "x")]), f"({n})*x"), "$C$ を消去した後に残る $t$ を忘れていないか."), ((lin_tex([(n, "tx")]), f"({n})*t*x"), "$C$ を消去した後の $t$ の次数を確かめよう."), ((r"\dfrac{x}{t}", "x/t"), "微分したとき前に出る係数を忘れていないか.")]
        view, P = ((0.02, 4), (-5, 5)), (1, 1)
    elif k == "exp":
        cur, val, d, el = "C" + ee(a), f"C*exp({a}*t)", f"{lin_tex([(a, 'C' + ee(a))])}", f"C{ee(a)}=x"
        ok = (lin_tex([(a, "x")]), f"({a})*x")
        bad = [((lin_tex([(-a, "x")]), f"({-a})*x"), "符号を確かめよう."), ((lin_tex([(a, "tx")]), f"({a})*t*x"), "$e^{at}$ の導関数は $ae^{at}$. $t$ は前に出ない."), ((lin_tex([(a, ee(a))]), f"({a})*exp({a}*t)"), "$C$ もふくめて $x$ におきかえる."), ((lin_tex([(a + 1, "x")]), f"({a + 1})*x"), "前に出る係数を確かめよう."), ((lin_tex([(1, "x")], a), f"x+({a})"), "係数は $x$ にかける.")]
    elif k == "gau":
        cur, val, d, el = "C" + ee(a, "t^2"), f"C*exp({a}*t**2)", lin_tex([(2 * a, "Ct" + ee(a, "t^2"))]), f"C{ee(a, 't^2')}=x"
        ok = (lin_tex([(2 * a, "tx")]), f"({2 * a})*t*x")
        bad = [((lin_tex([(-2 * a, "tx")]), f"({-2 * a})*t*x"), "符号を確かめよう."), ((lin_tex([(a, "x")]), f"({a})*x"), "合成関数の微分で, 指数の $t^2$ の微分を忘れていないか."), ((lin_tex([(a, "t^2x")]), f"({a})*t**2*x"), "指数を微分したものをかける."), ((lin_tex([(2 * a, "t")]), f"({2 * a})*t"), "$C$ と指数関数の部分は $x$ におきかえる.")]
    elif k == "lin":
        cur, val, d, el = "Ct" + ("" if a < 0 else "+") + mon(a, 2), f"C*t+({a})*t**2", plus("C", mon(2 * a, 1)), rf"C=\dfrac{{x}}{{t}}{'' if a > 0 else '+'}{mon(-a, 1)}"
        T = lambda c: (plus(r"\dfrac{x}{t}", mon(c, 1)) if c else r"\dfrac{x}{t}", f"x/t+({c})*t")                       # noqa: E731
        ok = T(a)
        bad = [(T(2 * a), f"$C$ を消去するとき, ${mon(a, 2)}$ の項も考える."), (T(0), "$t$ の項がちょうど消えるか確かめよう."), (T(-a), "符号を確かめよう."), (T(3 * a), f"$C=\\dfrac xt{'' if a > 0 else '+'}{mon(-a, 1)}$ の符号を確かめよう.")]
        view, P = ((0.02, 4), (-5, 5)), (1, 1)
    else:
        b = rng.choice([1, 2, 3, 4, 5])
        cur, val, d, el = f"{b}+C{ee(a)}", f"{b}+C*exp({a}*t)", lin_tex([(a, "C" + ee(a))]), f"C{ee(a)}=x-{b}"
        T = lambda p, q: (lin_tex([(p, f"(x{'-' if q > 0 else '+'}{abs(q)})" if q else "x")]), f"({p})*(x-({q}))")       # noqa: E731
        ok = T(a, b)
        bad = [(T(a, 0), f"$C{ee(a)}$ は $x$ ではなく $x-{b}$ である."), (T(a, -b), "符号を確かめよう."), (T(-a, b), "指数の係数の符号を確かめよう."), ((lin_tex([(a, "x")], -b), f"({a})*x-({b})"), "かっこの中の定数にも係数をかける.")]
        view = ((-3, 3), (b - 5, b + 5))
        P = (0, b + 1)
    return mk("定数を消去して微分方程式を作る", "基本", f"$C$ を $0$ でない定数とするとき, 曲線 $x={cur}$ が解曲線となる微分方程式を選べ.", R(*ok), [(R(*z), w) for z, w in bad], ["まず $x$ を $t$ で微分する.", f"${el}$ を使って $C$ を消去する."],
              [f"$t$ で微分すると ${DX}={d}$.", f"${el}$ を使って $C$ を消去すると ${DX}={ok[0]}$."], dict(kind="make", x=val), field(ok[1], *view, P))


def g_mod(rng):
    k = rng.choice(["warm", "tank", "drag", "pop", "dec"])
    a = rng.choice([1, 2, 3, 4, 5])
    if k == "warm":
        r, s = rng.choice([22, 24, 25, 26, 28]), rng.choice([3, 4, 5, 6, 8])
        st = f"冷蔵庫から出した ${s}$℃の飲み物を, 室温 ${r}$℃の部屋に置く. $t$ 分後の温度を $x$ ℃とすると, 温度が上がる割合は, 室温との差に比例する. 比例定数を $k$ $(k>0)$ とするとき, $x$ の満たす微分方程式を選べ."
        ok, e = (f"-k(x-{r})", f"-k*(x-{r})"), f"-0.5*(x-{r})"
        bad = [((f"k(x-{r})", f"k*(x-{r})"), f"$x<{r}$ なので, これでは右辺が負になり, 温度が下がってしまう."), (("-kx", "-k*x"), "比例するのは温度ではなく, 室温との差である."), ((f"-k(x-{s})", f"-k*(x-{s})"), "最初の温度との差ではなく, 室温との差を考える."), ((f"k(x+{r})", f"k*(x+{r})"), "差をとる.")]
        sol = [f"室温との差は ${r}-x$ で, 温度は上がるので ${DX}=k({r}-x)=-k(x-{r})$."]
        g, hints = field(e, (0, 10), (0, 40), (0, s)), ["室温との差を $x$ の式で表す.", "$x$ が室温より低いとき, 右辺が正になるか確かめる."]
    elif k == "tank":
        V, c, r = rng.choice([50, 100, 200]), rng.choice([2, 3, 4]), rng.choice([2, 4, 5])
        q = F(r, V)
        qx = rf"\dfrac{{x}}{{{V // r}}}" if V % r == 0 else rf"{tex_fr(q)}x"
        st = f"水 ${V}$ L の入ったタンクに, $1$ L あたり ${c}$ g の塩をふくむ食塩水を毎分 ${r}$ L の割合で入れ, よくかき混ぜながら, 毎分 ${r}$ L の割合で流し出す. $t$ 分後にふくまれる塩の量を $x$ g とするとき, $x$ の満たす微分方程式を選べ."
        ok = (f"{r * c}-{qx}", f"{r * c}-({q})*x")
        bad = [((f"{r * c}-{r}x", f"{r * c}-{r}*x"), f"流し出す液 $1$ L にふくまれる塩は $\\dfrac{{x}}{{{V}}}$ g である."), ((f"{c}-{qx}", f"{c}-({q})*x"), f"入る塩は, 毎分 ${r}$ L 分で考える."), ((f"{r * c}+{qx}", f"{r * c}+({q})*x"), "流れ出る塩は引く."), ((f"{qx}-{r * c}", f"({q})*x-{r * c}"), "入る塩は増加, 流れ出る塩は減少である.")]
        sol = [f"入る塩は毎分 ${r}\\cdot{c}={r * c}$ g, 流れ出る塩は毎分 ${r}\\cdot\\dfrac{{x}}{{{V}}}={qx}$ g.", f"変化率は (入る量) − (出る量) なので ${DX}={ok[0]}$."]
        g, hints = field(ok[1], (0, 4 * V / r), (0, 1.3 * c * V), (0, 0)), ["変化率は (1分間に入る塩の量) − (1分間に出る塩の量).", f"流し出す液 $1$ L にふくまれる塩は $\\dfrac{{x}}{{{V}}}$ g."]
    elif k == "drag":
        m = rng.choice([2, 3, 4, 5])
        st = f"質量 ${m}$ の物体が, 速度 $x$ に比例する空気抵抗 $kx$ $(k>0)$ を受けながら落下する. 下向きを正とし, 重力加速度を $9.8$ とするとき, 速度 $x$ の満たす微分方程式を選べ."
        ok = (rf"9.8-\dfrac{{k}}{{{m}}}x", f"9.8-k/{m}*x")
        bad = [(("9.8-kx", "9.8-k*x"), "運動方程式の両辺を質量で割るとき, 抵抗の項も割る."), ((rf"9.8+\dfrac{{k}}{{{m}}}x", f"9.8+k/{m}*x"), "空気抵抗は, 速度と反対の向きにはたらく."), ((rf"{9.8 * m:.1f}-kx".replace(".0-", "-"), f"{9.8 * m:.1f}-k*x"), f"左辺は力ではなく加速度である. 質量 ${m}$ で割ろう."), ((rf"\dfrac{{k}}{{{m}}}x-9.8", f"k/{m}*x-9.8"), "下向きが正なので, 重力の項は正である.")]
        sol = [f"運動方程式は ${m}{DX}={m}\\cdot 9.8-kx$.", f"両辺を ${m}$ で割って ${DX}={ok[0]}$."]
        g, hints = field(f"9.8-2/{m}*x", (0, 3 * m / 2), (0, 8 * m), (0, 0)), ["(質量)×(加速度)=(力の和). 加速度は速度の導関数である.", "重力は正の向き, 空気抵抗は負の向きにはたらく."]
    elif k == "pop":
        N = rng.choice([100, 200, 300, 500])
        st = f"ある生物の時刻 $t$ における個体数を $x$ とする. $x$ が増える割合は, 個体数 $x$ と, 上限 ${N}$ までの残り ${N}-x$ の積に比例する. 比例定数を $k$ $(k>0)$ とするとき, $x$ の満たす微分方程式を選べ."
        ok = (f"kx({N}-x)", f"k*x*({N}-x)")
        bad = [((f"k({N}-x)", f"k*({N}-x)"), "個体数 $x$ にも比例する."), ((f"kx(x-{N})", f"k*x*(x-{N})"), f"$0<x<{N}$ で負になり, 個体数が減ってしまう."), (("kx", "k*x"), "上限までの残りも考える."), ((rf"\dfrac{{kx}}{{{N}-x}}", f"k*x/({N}-x)"), "積に比例する.")]
        sol = [f"$x$ と ${N}-x$ の積に比例するので ${DX}={ok[0]}$."]
        g, hints = field(f"{1 / N}*x*({N}-x)", (0, 10), (0, 1.2 * N), (0, 0.1 * N)), ["「~の積に比例する」を式にする.", f"$0<x<{N}$ のとき, 右辺が正になるか確かめる."]
    else:
        st = f"ある薬は, 体内の量 $x$ (mg)に比例する割合(比例定数 $k>0$)で減っていく. これに, 点滴で毎時 ${a}$ mg ずつ薬を加え続ける. 時刻 $t$ (時間)における $x$ の満たす微分方程式を選べ."
        ok = (f"{a}-kx", f"{a}-k*x")
        bad = [((f"{a}+kx", f"{a}+k*x"), "減っていく分は引く."), ((f"kx-{a}", f"k*x-{a}"), "点滴で加わる分は正, 減っていく分は負である."), ((f"-{a}kx".replace("-1k", "-k"), f"-{a}*k*x"), "加わる分と減っていく分は, 積ではなく和(差)で考える."), ((f"{a}t-kx".replace("1t", "t"), f"{a}*t-k*x"), "左辺は変化の割合なので, 加わる分も1時間あたりの量で考える."), (("-kx", "-k*x"), "点滴で加わる分を忘れていないか.")]
        sol = [f"1時間あたり, ${a}$ mg 加わり, $kx$ mg 減るので ${DX}={ok[0]}$."]
        g, hints = field(f"{a}-0.5*x", (0, 10), (0, 3 * a), (0, 0)), ["変化率は (加わる割合) − (減る割合)."]
    R = lambda z: (f"{DX}={z[0]}", z[1])                                                    # noqa: E731
    return mk("現象を微分方程式で表す", "標準", st, R(ok), [(R(z), w) for z, w in bad], hints, sol, dict(kind="expr", v=ok[1], what=k), g)


# ------------------------------------------------------------
# 1階線形 dx/dt - f x = q のデータ
# ------------------------------------------------------------
def linear(rng, kinds=("exp", "one", "res", "inv"), at=False):
    """q, 定数変化法の du/dt と u, 解 x(c)。at: 初期条件を t = 0(inv は 1)で与えやすい型だけ"""
    s = rng.choice(kinds)
    if s in ("exp", "one"):
        K = kernel(rng, ("const",))
        a, b = K[1], 0 if s == "one" else rng.choice([1, 2, 3, 4, -1, -2, -3])
        j = rng.choice([1, 2, 3, -1, -2])
        if a == b:
            raise Retry
        c = j * (b - a)
        q, w, W = (cee(c, b), f"({c})*exp({b}*t)"), (cee(c, b - a), f"({c})*exp({b - a}*t)"), (cee(j, b - a), f"({j})*exp({b - a}*t)")
        part = (cee(j, b), f"({j})*exp({b}*t)")
    elif s == "inv":
        K = kernel(rng, ("inv",))
        a, m = K[1], rng.choice([0, 1, 2, 3])
        j = rng.choice([1, 2, 3, -1, -2])
        if m + 1 == a:
            raise Retry
        c = j * (m + 1 - a)
        q, w, W = (mon(c, m), monv(c, m)), (mon(c, m - a), monv(c, m - a)), (mon(j, m + 1 - a), monv(j, m + 1 - a))
        part = (mon(j, m + 1), monv(j, m + 1))
    else:
        K = kernel(rng, ("const", "mon", "cos") if at else ("const", "mon", "cos", "sin"))
        m, j = rng.choice([0, 1, 1, 2]), rng.choice([1, 2, 3, -1, -2])
        c, H = j * (m + 1), hh(K, 1, "")
        qt = (co1(c) + ("" if m == 0 else "t" if m == 1 else f"t^{m}") + H[0])
        q, w, W = (qt, f"({c})*t**{m}*{H[1]}"), (mon(c, m), monv(c, m)), (mon(j, m + 1), monv(j, m + 1))
        part = (co1(j) + mon(1, m + 1) + H[0], f"{W[1]}*{H[1]}")
    return s, K, q, w, W, part


def co1(c):
    return "" if c == 1 else "-" if c == -1 else str(c)


def full(s, K, W, part, c="C"):
    """一般解, または c を数にした解の (TeX, 値)"""
    H = hh(K, 1, "")
    val = f"{part[1]}+({c})*{H[1]}"
    if s == "res":
        u = plus(W[0], str(c))
        return ((H[0] if W[0] == "0" else rf"\left({u}\right){H[0]}".replace(r"\left(", "(").replace(r"\right)", ")")) if c != 0 else part[0]), val
    if c == "C":
        return plus(part[0], hh(K)[0]), val
    h = mon(c, K[1]) if K[0] == "inv" else cee(c, K[1])
    return (plus(part[0], h) if c else part[0]), val


def eqn(K, q):
    """dx/dt + p x = q の TeX と, 右辺の形 F(t, x)"""
    return f"{plus(DX, fx(K, -1)[0])}={q[0]}", f"{fx(K)[1]}+{q[1]}"


# ------------------------------------------------------------
# 2. 微分方程式の解
# ------------------------------------------------------------
def g_gen(rng):
    s, K, q, w, W, P = linear(rng, ("exp", "one", "inv"))
    ok = full(s, K, W, P)
    H, G = hh(K), hh(K, -1)
    bad = [((plus(P[0], "C"), f"{P[1]}+C"), "代入して確かめよう. 任意定数をただたしても, 解にはならない."), ((plus(P[0], G[0]), f"{P[1]}+{G[1]}"), f"${G[0]}$ の部分が, 左辺と右辺で一致しない."), ((plus(flip(P[0]), H[0]), f"-({P[1]})+{H[1]}"), f"${flip(P[0])}$ の部分が, 左辺と右辺で一致しない."), (H, "$C$ の項だけでは, 左辺と右辺が一致しない.")]
    D = f"{fx(K)[1]}+{q[1]}"
    rt = plus(fx(K)[0], q[0])
    return mk("一般解を選ぶ", "基本", f"次のうち, 微分方程式 ${DX}={rt}$ の一般解であるものを選べ. {ANY}", X(ok), [(X(z), y) for z, y in bad], [GEN, "微分して左辺を求め, 右辺に代入したものと比べる."],
              [f"$x={ok[0]}$ を微分して左辺を, 右辺に代入して右辺を求めると, $C$ の値によらず一致する.", f"任意定数を1個ふくむので, $x={ok[0]}$ は一般解である."], dict(kind="ode", F=D), field(D, *box(K)))


def g_part(rng):
    s, K, q, w, W, P = linear(rng, ("exp", "one", "inv"))
    gen = full(s, K, W, P)
    t0 = 1 if K[0] == "inv" else 0
    j, C = int(round(complex(eval(P[1], dict(ENV, t=t0))).real)), rng.choice([1, 2, 3, 4, 5, -1, -2, -3])
    x0 = j + C
    D = f"{fx(K)[1]}+{q[1]}"
    f = lambda c: full(s, K, W, P, c)                                                       # noqa: E731
    bad = [(f(x0), "初期条件を代入するとき, $C$ をふくまない項の値も考える."), (f(-C), "$C$ の符号を確かめよう."), (f(x0 + j), "移項の符号を確かめよう."), (f(C + 1), "計算を確かめよう."), (f(C - 1), "計算を確かめよう.")]
    return mk("初期条件を満たす特殊解", "基本", f"微分方程式 ${DX}={plus(fx(K)[0], q[0])}$ の一般解は $x={gen[0]}$ ($C$ は任意定数)である. 初期条件「$t={t0}$ のとき $x={x0}$」を満たす特殊解を求めよ.", X(f(C)), [(X(z), y) for z, y in bad if "0" != z[0]],
              [f"一般解に $t={t0}$, $x={x0}$ を代入する.", "$C$ の値を求めて, 一般解に代入する."], [f"$t={t0}$, $x={x0}$ を代入すると ${x0}={j}+C$ より $C={C}$.", f"よって $x={f(C)[0]}$."],
              dict(kind="ivp", F=D, p=t0, q=str(x0)), field(D, box(K)[0], (min(-5, x0 - 3), max(5, x0 + 3)), (t0, x0)))


def g_sing(rng):
    a = rng.choice([1, 2, 3, 4, -1, -2, -3, -4])                                            # x = Ct + aC^2, a p^2 + t p - x = 0
    r = rng.choice([1, -1])                                                                 # p → 符号を変えた型: x = -Ct + aC^2 を避け, t の係数を r に
    eq = f"{lin_tex([(a, rf'\left({DX}\right)^2')])}{'+' if r > 0 else '-'}t{DX}{'-' if r > 0 else '+'}x=0"
    # r = 1: x = Ct + aC^2, r = -1: x = Ct - aC^2
    A = a * r
    gen = plus("Ct", lin_tex([(A, "C^2")]))
    S = lambda c: (mon(c, 2), monv(c, 2))                                                   # noqa: E731
    c0 = rng.choice([1, 2, -1])
    line = (lin_tex([(c0, "t")], A * c0 * c0), f"({c0})*t+({A * c0 * c0})")
    v = F(-1, 4 * A)
    ok = S(v)
    bad = [(line, f"解ではあるが, 一般解で $C={c0}$ とした特殊解である."), (S(-v), "代入して, 符号を確かめよう."), (S(2 * v), f"代入して確かめよう. ${DX}$ は $2$ 倍の係数になる."), (S(v * 2 * abs(A) if abs(A) > 1 else v / 2), "代入して確かめよう.")]
    h = ok[0]
    return mk("特異解", "標準", f"微分方程式 $\\displaystyle {eq}$ の一般解は $x={gen}$ ($C$ は任意定数)である. この微分方程式の特異解を選べ.", X(ok), [(X(z), y) for z, y in bad],
              ["特異解は, 一般解の $C$ にどんな値を代入しても得られない解である.", "候補の関数を微分して, 方程式に代入する."],
              [f"$x={h}$ のとき ${DX}={mon(2 * v, 1)}$.", f"代入すると左辺は $\\left({mon(a * 4 * v * v, 2)}\\right)+\\left({mon(r * 2 * v, 2)}\\right)+\\left({mon(-r * v, 2)}\\right)=0$ となるので解である.", "この放物線は, 一般解の $C$ にどんな値を代入しても得られないので, 特異解である."],
              dict(kind="sing", a=a, r=r, line=line[1]), dict(kind="params", curve=f"C*x+({A})*C*C", params=[dict(name="C", min=-2, max=2, step=0.1, init=1)], view=[-6, 6, -5, 5], base=monv(v, 2, "x"), note="C を動かして, 一般解の直線(橙)が特異解の放物線(青)に接することを見よう. 横軸は t, 縦軸は x."))


# ------------------------------------------------------------
# 3. 変数分離形
# ------------------------------------------------------------
def g_slin(rng):
    K = kernel(rng)
    f, ok = fx(K), hh(K)
    c, body, v = pw(K)
    Ft = lin_tex([(c, body)])
    if K[0] == "inv":
        n = K[1]
        bad = [(hh(K, -1), "$\\log|x|$ と $\\log|t|$ の関係の符号を確かめよう."), ((plus(mon(1, n), "C"), f"t**({n})+C"), "積分定数は, $\\log|x|$ の式につく. $x$ の式では, かける定数に変わる."), (("C" + ee(n), f"C*exp({n}*t)"), "$\\displaystyle\\int\\dfrac1t\\,dt=\\log|t|$ である."), ((rf"{lin_tex([(n, 'Ct')])}", f"C*({n})*t"), f"${n}\\log|t|=\\log|t|^{{{n}}}$ である.")]
    else:
        g = K[1] * (K[2] + 1) if K[0] == "mon" else None
        bad = [(hh(K, -1), "積分の符号を確かめよう."), ((plus(ee(c, body), "C"), f"exp({v})+C"), "積分定数は, $\\log|x|$ の式につく. $x$ の式では, かける定数に変わる."), ((plus(Ft, "C"), f"{v}+C"), "左辺は $\\log|x|$ である. $x$ に直そう.")]
        if g:
            p = "t" if K[2] == 1 else "t^2"
            bad.append((("C" + ee(g, p), f"C*exp({g}*t**{K[2]})"), "右辺も積分する."))
        bad.append((("C" + ee(2 * c, body), f"C*exp(2*({v}))"), "積分の係数を確かめよう."))
    g = f[0].replace("x", "", 1) if K[0] not in ("inv", "const") else mon(K[1], -1) if K[0] == "inv" else str(K[1])
    return mk("dx/dt = f(t)x の一般解", "基本", f"微分方程式 ${DX}={f[0]}$ の一般解を求めよ. {ANY}", X(ok), [(X(z), y) for z, y in bad], ["両辺を $x$ で割って, $t$ で積分する.", "$\\log|x|=\\cdots+c$ から $x$ を求める. $C=\\pm e^c$ とおく."],
              [f"$\\displaystyle\\int\\dfrac1x\\,dx=\\int {par(g)}\\,dt$ より $\\log|x|={Ft}+c$.", f"$C=\\pm e^c$ とおくと $x={ok[0]}$. $x=0$ ($C=0$ のとき)も解である."], dict(kind="ode", F=f[1]), field(f[1], *box(K)))


def sepa(rng):
    """(型, f の TeX, 値, ∫f の TeX, 値, ∫f(0))"""
    k = rng.choice(["A", "B", "C", "D"])
    i = rng.choice(["pow", "pow", "exp", "cos"]) if k in "CD" else rng.choice(["pow", "pow", "cos"])
    if i == "pow":
        m, j = rng.choice([0, 1, 2]), rng.choice([1, 2, 3, -1, -2])
        if k == "D":
            j = abs(j)
        if m == 0 and k == "B" and j == 1:
            raise Retry
        return k, mon(j * (m + 1), m), monv(j * (m + 1), m), mon(j, m + 1), monv(j, m + 1), 0
    if i == "exp":
        a, j = rng.choice([1, 2, 3]), rng.choice([1, 2])
        return k, cee(a * j, a), f"{a * j}*exp({a}*t)", cee(j, a), f"{j}*exp({a}*t)", j
    a = rng.choice([1, 2, 3])
    return k, lin_tex([(a, r"\cos t")]), f"{a}*cos(t)", lin_tex([(a, r"\sin t")]), f"{a}*sin(t)", 0


def srhs(k, f, fv):
    """右辺 f(t)g(x) の (TeX, 値)"""
    if k == "A":
        return (rf"{'-' if neg(f) else ''}\dfrac{{{f.lstrip('-')}}}{{x}}", f"({fv})/x")
    one = f in ("1", "-1")
    g = {"B": "(1+x^2)", "C": "x^2", "D": "e^{-x}"}[k]
    s = (f.replace("1", "") if one else f)
    if "\\" in s or "e^" in s:                                   # x^2cos t のようにならべる
        h = s.lstrip("-0123456789")
        n = s[:len(s) - len(h)]
        s = n + ("e^{" + h[3:-1] + "-x}" if k == "D" and h.startswith("e^{") else h + "\\cdot e^{-x}" if k == "D" else g + h)
        return s, f"({fv})*" + {"B": "(1+x**2)", "C": "x**2", "D": "exp(-x)"}[k]
    return s + g, f"({fv})*" + {"B": "(1+x**2)", "C": "x**2", "D": "exp(-x)"}[k]


def dbl(I, n=2):
    """整式・三角関数の係数を n 倍した TeX"""
    h = I.lstrip("-0123456789")
    s = I[:len(I) - len(h)]
    c = int(s + "1") if s in ("", "-") else int(s)
    return lin_tex([(c * n, h)]) if h else str(c * n)


def g_sgen(rng):
    k, f, fv, I, Iv, _ = sepa(rng)
    R = srhs(k, f, fv)
    IC, V = plus(I, "C"), f"({Iv}+C)"
    if k == "A":
        ok = (f"x^2={plus(dbl(I), 'C')}", f"sqrt(2*({Iv})+C)")
        bad = [((f"x^2={IC}", f"sqrt({V})"), "$\\displaystyle\\int x\\,dx=\\dfrac12x^2$ である."), ((f"x={IC}", V), "左辺は $x$ を積分する."), ((f"x^2=C{ee(1, '@').replace('@', dbl(I))}", f"sqrt(C*exp(2*({Iv})))"), "左辺の積分は $\\log|x|$ ではない."), ((f"x^2={plus(flip(dbl(I)), 'C')}", f"sqrt(-2*({Iv})+C)"), "右辺の符号を確かめよう.")]
        st = f"両辺に $x$ をかけて積分すると $\\dfrac12x^2={I}+c$."
        end = f"$C=2c$ とおくと ${ok[0]}$."
    elif k == "B":
        ok = (rf"x=\tan\left({IC}\right)", f"tan{V}")
        bad = [((rf"x=\tan\left({I}\right)+C", f"tan({Iv})+C"), "積分定数は, $\\tan^{-1}x$ の式につく."), ((rf"x=\tan^{{-1}}\left({IC}\right)", f"atan{V}"), "$\\tan^{-1}x=\\cdots$ を $x$ について解く."), ((rf"x=C{ee(1, '@').replace('@', I)}", f"C*exp({Iv})"), "$\\displaystyle\\int\\dfrac{dx}{1+x^2}=\\tan^{-1}x$ である. $\\log$ にはならない."), ((rf"x={IC}", V), "左辺の積分を確かめよう.")]
        st = f"両辺を $1+x^2$ で割って積分すると $\\tan^{{-1}}x={IC}$."
        end = f"$x$ について解くと ${ok[0]}$."
    elif k == "C":
        nI = flip(I)
        ok = (rf"x=-\dfrac{{1}}{{{IC}}}", f"-1/{V}")
        bad = [((rf"x=\dfrac{{1}}{{{IC}}}", f"1/{V}"), "$\\displaystyle\\int\\dfrac{dx}{x^2}=-\\dfrac1x$ である."), ((rf"x=-\dfrac{{1}}{{{I}}}+C", f"-1/({Iv})+C"), "積分定数は, $-\\dfrac1x$ の式につく."), ((rf"x=C{ee(1, '@').replace('@', I)}", f"C*exp({Iv})"), "$\\displaystyle\\int\\dfrac{dx}{x^2}$ は $\\log$ にはならない."), ((rf"x={plus(nI, 'C')}", f"-({Iv})+C"), "$x$ について解くとき, 逆数をとる.")]
        st = f"両辺を $x^2$ で割って積分すると $-\\dfrac1x={IC}$."
        end = f"$x$ について解くと ${ok[0]}$."
    else:
        ok = (rf"x=\log\left({IC}\right)", f"log{V}")
        bad = [((rf"x=\log\left({I}\right)+C", f"log({Iv})+C"), "積分定数は, $e^x$ の式につく."), ((rf"x=-\log\left({IC}\right)", f"-log{V}"), "$e^{-x}$ で割ると, 左辺は $e^x$ になる."), ((rf"x=C{ee(1, '@').replace('@', I)}", f"C*exp({Iv})"), "$e^x=\\cdots$ を $x$ について解く."), ((rf"x={IC}", V), "左辺の積分は $e^x$ である.")]
        st = f"両辺に $e^x$ をかけて積分すると $e^x={IC}$."
        end = f"$x$ について解くと ${ok[0]}$."
    if "cdot" in ok[0]:
        raise Retry
    nz0 = " $x\\neq 0$ とする." if k == "C" else ""
    D = R[1]
    gr = field(D, (-3, 3), (-4, 4), (0, 1)) if k != "A" else field(D, (-3, 3), (-4, 4), (0, 2))
    return mk("いろいろな変数分離形", "基本", f"微分方程式 ${DX}={R[0]}$ の一般解を求めよ. {ANY}{nz0}", ok, bad, ["$x$ の式を左辺に, $t$ の式を右辺に集めて積分する.", "積分定数をつけてから, $x$ について整理する."], [st, end], dict(kind="ode", F=D), gr)


def g_sivp(rng):
    if rng.random() < 0.4:
        K = kernel(rng, ("const", "mon", "cos", "inv"))
        t0, x0 = (1 if K[0] == "inv" else 0), rng.choice([2, 3, 4, 5, -1, -2, -3])
        f, H = fx(K), hh(K, 1, "")
        c, body, v = pw(K)
        N = lambda z, s=1: (mon(z, s * K[1]) if K[0] == "inv" else cee(z, s * c, body), f"({z})*{hh(K, s, '')[1]}")     # noqa: E731
        ok = N(x0)
        bad = [(N(1), f"$t={t0}$ のとき $x={x0}$ になるか確かめよう."), ((plus(H[0], str(x0 - 1)), f"{H[1]}+({x0 - 1})"), "積分定数は, 指数関数や累乗にかける定数になる."), (N(x0, -1), "積分の符号を確かめよう."), (N(-x0), "符号を確かめよう."), (N(x0 + 1), "計算を確かめよう.")]
        st, sol = f"{DX}={f[0]}", [f"変数を分離して積分すると, 一般解は $x={hh(K)[0]}$.", f"$t={t0}$, $x={x0}$ を代入して $C={x0}$. よって $x={ok[0]}$."]
        D, gr = f[1], field(f[1], box(K)[0], (-6, 6), (t0, x0))
        ok, bad = X(ok), [(X(z), y) for z, y in bad]
    else:
        k, fT, fv, I, Iv, I0 = sepa(rng)
        if k == "B":
            raise Retry
        R = srhs(k, fT, fv)
        t0, D = 0, R[1]
        if k == "A":
            x0 = rng.choice([1, 2, 3])
            S = lambda c, n=2: (rf"x=\sqrt{{{plus(dbl(I, n), str(c))}}}" if c else rf"x=\sqrt{{{dbl(I, n)}}}", f"sqrt({n}*({Iv})+({c}))")      # noqa: E731
            ok = S(x0 * x0)
            bad = [(S(x0 * x0, 1), "$\\displaystyle\\int x\\,dx=\\dfrac12x^2$ である."), ((f"x={plus(I, str(x0))}", f"{Iv}+{x0}"), "左辺は $x$ を積分する."), (S(x0), f"$x={x0}$ のとき $x^2={x0 * x0}$ である."), (S(2 * x0 * x0), "積分定数の値を確かめよう."), (S(x0 * x0, -2), "右辺の符号を確かめよう.")]
            sol = [f"$\\displaystyle\\int x\\,dx=\\int {par(fT)}\\,dt$ より $x^2={plus(dbl(I), 'C')}$.", f"$t=0$, $x={x0}$ より $C={x0 * x0}$. $x>0$ なので ${ok[0]}$."]
            x0t = str(x0)
        elif k == "C":
            n = rng.choice([2, 3, 4, 5])                                                    # x(0) = 1/n: 1/x = n + I0 - I
            c = n + I0
            T = lambda z, s=1: (rf"x=\dfrac{{1}}{{{plus(str(z), flip(I) if s > 0 else I)}}}", f"1/(({z})-({s})*({Iv}))")                     # noqa: E731
            ok, x0, x0t = T(c), F(1, n), rf"\dfrac{{1}}{{{n}}}"
            bad = [(T(c, -1), "$\\displaystyle\\int\\dfrac{dx}{x^2}=-\\dfrac1x$ である."), ((rf"x={tex_fr(F(1, n))}{ee(1, '@').replace('@', I)}", f"exp({Iv})/{n}"), "$\\dfrac{1}{x^2}$ の積分は $\\log$ にはならない."), (T(n if I0 else n + 1), "$t=0$ を代入したときの値を確かめよう."), ((rf"x={plus(flip(I), tex_fr(F(1, n)))}", f"-({Iv})+1/{n}"), "$x$ について解くとき, 逆数をとる."), (T(c + 1), "計算を確かめよう.")]
            sol = [f"$\\displaystyle\\int\\dfrac{{dx}}{{x^2}}=\\int {par(fT)}\\,dt$ より $-\\dfrac1x={plus(I, 'C')}$.", f"$t=0$, $x={x0t}$ より $C={-c}$. よって ${ok[0]}$."]
        else:
            n = rng.choice([1, 2, 3, 4, 5])                                                 # e^x = I + n - I0
            c = n - I0
            T = lambda z: (rf"x=\log\left({plus(I, str(z))}\right)" if z else rf"x=\log\left({I}\right)", f"log({Iv}+({z}))")                # noqa: E731
            ok, x0, x0t = T(c), f"log({n})", "0" if n == 1 else rf"\log {n}"
            bad = [((rf"{T(0)[0]}+{x0t}", f"log({Iv})+log({n})"), "積分定数は, $e^x$ の式につく."), (T(n if I0 else n + 1), "$t=0$ を代入したときの値を確かめよう."), ((rf"x={plus(I, x0t)}", f"{Iv}+log({n})"), "左辺の積分は $e^x$ である."), ((rf"x=-\log\left({plus(I, str(c))}\right)" if c else rf"x=-\log\left({I}\right)", f"-log({Iv}+({c}))"), "$e^{-x}$ で割ると, 左辺は $e^x$ になる."), (T(c + 2), "計算を確かめよう.")]
            bad = [b for b in bad if not b[0][0].endswith("+0")]
            sol = [f"$\\displaystyle\\int e^x\\,dx=\\int {par(fT)}\\,dt$ より $e^x={plus(I, 'C')}$.", f"$t=0$, $x={x0t}$ より $C={c}$. よって ${ok[0]}$."]
        x0v = complex(eval(str(x0), dict(ENV))).real
        st, gr = f"{DX}={R[0]}", field(D, (-3, 3), (-4, 4), (0, round(x0v, 2)))
        x0, t0 = x0, 0
        return mk("変数分離形の初期値問題", "標準", f"微分方程式 ${st}$ の解のうち, 初期条件「$t=0$ のとき $x={x0t}$」を満たすものを求めよ.", ok, bad, ["まず, 変数を分離して積分する.", "積分定数は, 初期条件を代入して決める."], sol, dict(kind="ivp", F=D, p=0, q=str(x0)), gr)
    return mk("変数分離形の初期値問題", "標準", f"微分方程式 ${st}$ の解のうち, 初期条件「$t={t0}$ のとき $x={x0}$」を満たすものを求めよ.", ok, bad, ["まず, 変数を分離して積分する.", "積分定数は, 初期条件を代入して決める."], sol, dict(kind="ivp", F=D, p=t0, q=str(x0)), gr)


def g_cool(rng):
    a, r, n = rng.choice([10, 15, 20, 25]), rng.choice([F(1, 2), F(1, 2), F(2, 3), F(1, 4), F(3, 4)]), rng.choice([2, 2, 3])
    D = rng.choice([32, 48, 54, 64, 72, 80])
    T = rng.choice([5, 10, 15, 20])
    w = D * r ** n
    if (D * r).denominator > 1 or w.denominator > 2 or a + D > 100:
        raise Retry
    x1 = a + D * r
    N = lambda v: (rf"{float(v):g}\,\text{{℃}}", str(F(v)))                                 # noqa: E731
    lin = a + D - n * D * (1 - r)
    bad = [(N(lin), "温度は, 一定の割合(1次関数)では下がらない. 室温との差が, 指数関数にしたがって減る."), (N(w), "求めたのは室温との差である. 室温をたそう.")]
    for v, y in [((a + D) * (F(x1) / (a + D)) ** n, "一定の比で減るのは, 温度ではなく室温との差である."), (a + D * r ** (n + 1), f"${T}$ 分が何回分かを確かめよう."), (a + w + 4, "計算を確かめよう."), (a + w + 1, "計算を確かめよう.")]:
        if F(v).denominator <= 2:
            bad.append((N(v), y))
    st = f"室温 ${a}$℃の部屋に, ${a + D}$℃の物体を置いたところ, ${T}$ 分後に ${int(x1)}$℃になった. $t$ 分後の温度 $x$ ℃が ${DX}=-k(x-{a})$ ($k$ は正の定数)を満たすとき, 最初から ${n * T}$ 分後の温度を求めよ."
    return mk("冷めていく物体の温度", "標準", st, N(a + w), bad, [f"一般解は $x={a}+Ce^{{-kt}}$. 最初の温度から $C$ を求める.", f"$e^{{-{T}k}}$ の値を求め, $e^{{-{n * T}k}}=\\left(e^{{-{T}k}}\\right)^{n}$ を使う."],
              [f"変数を分離して解くと $x={a}+Ce^{{-kt}}$. $t=0$ のとき $x={a + D}$ より $C={D}$.", f"$t={T}$ のとき ${int(x1)}={a}+{D}e^{{-{T}k}}$ より $e^{{-{T}k}}={tex_fr(r)}$.", f"$t={n * T}$ のとき $x={a}+{D}\\left({tex_fr(r)}\\right)^{n}={float(a + w):g}$."],
              dict(kind="cool", a=a, x0=a + D, x1=int(x1), T=T, n=n), field(f"{cmath.log(float(r)).real / T:.5f}*(x-{a})", (0, 1.3 * n * T), (0, 105), (0, a + D)))


# ------------------------------------------------------------
# 4. 1階線形微分方程式
# ------------------------------------------------------------
def g_lhom(rng):
    K = kernel(rng)
    ok, c = hh(K), pw(K)
    E0, D = eqn(K, ("0", "0"))
    bad = [(hh(K, -1), "$x$ の項を右辺に移項すると, 符号が変わる.")]
    if K[0] == "inv":
        n = K[1]
        bad += [((plus(mon(1, n), "C"), f"t**({n})+C"), "積分定数は, $x$ の式では, かける定数になる."), (("C" + ee(n), f"C*exp({n}*t)"), "$\\displaystyle\\int\\dfrac1t\\,dt=\\log|t|$ である."), (("C" + ee(n, r"\log t").replace(r"\log t", "t^2"), f"C*exp({n}*t**2)"), "$\\displaystyle\\int\\dfrac1t\\,dt=\\log|t|$ である.")]
    else:
        q, body, v = c
        bad += [((plus(ee(q, body), "C"), f"exp({v})+C"), "積分定数は, $x$ の式では, 指数関数にかける定数になる."), (("C" + ee(2 * q, body), f"C*exp(2*({v}))"), "積分の係数を確かめよう."), ((plus(lin_tex([(q, body)]), "C"), f"{v}+C"), "左辺の積分は $\\log|x|$ である.")]
    return mk("斉次の1階線形微分方程式", "基本", f"斉次1階線形微分方程式 ${E0}$ の一般解を求めよ. {ANY}", X(ok), [(X(z), y) for z, y in bad], [f"移項して ${DX}={fx(K)[0]}$ とすると, 変数分離形である.", "両辺を $x$ で割って積分する."],
              [f"${DX}={fx(K)[0]}$ の両辺を $x$ で割って積分すると $\\log|x|={lin_tex([(c[0], c[1])])}+c$.", f"よって $x={ok[0]}$."], dict(kind="ode", F=D), field(D, *box(K)))




def g_lu(rng):
    s, K, q, w, W, P = linear(rng, ("exp", "res", "inv"))
    E0, _ = eqn(K, q)
    H, G = hh(K, 1, ""), hh(K, -1, "")
    R = lambda z: (f"{DU}={z[0]}", z[1])                                                    # noqa: E731
    if s == "inv":
        a, m, c = K[1], *(_mon(q[1]))
        alt = [(mon(c, m + a), monv(c, m + a)), (mon(-c, m - a), monv(-c, m - a)), (mon(c, m - a - 1), monv(c, m - a - 1))]
    elif s == "exp":
        a = K[1]
        c, b = _ex(q[1])
        alt = [(cee(c, b + a), f"({c})*exp({b + a}*t)"), (cee(-c, b - a), f"({-c})*exp({b - a}*t)"), (cee(2 * c, b - a), f"({2 * c})*exp({b - a}*t)")]
    else:
        alt = [(co1(1) + H[0], H[1]), (flip(w[0]), f"-({w[1]})"), (plus(w[0], lin_tex([(1, "u")])), f"{w[1]}+u")]
    bad = [(R(q), f"${DU}$ に ${H[0]}$ がかかっている. 両辺をそれで割ろう.")] + [(R(z), "代入した式をもう一度整理しよう. $u$ の項は打ち消し合う.") for z in alt] + [(R(W), "これは $u$ である. 求めるのは $u$ の導関数である.")]
    return mk("定数変化法の途中の式", "基本", f"微分方程式 ${E0}$ を定数変化法で解く. 斉次の一般解 $x={hh(K)[0]}$ の $C$ を $t$ の関数 $u$ におきかえ, $x={hh(K, 1, 'u')[0]}$ をもとの式に代入すると, ${DU}$ はどうなるか.", R(w), bad,
              ["積の微分を使って, $x$ を $t$ で微分する.", "$u$ をふくむ項は打ち消し合い, " + f"${DU}$ の項だけが残る."],
              [f"$x={hh(K, 1, 'u')[0]}$ を代入すると, $u$ の項は打ち消し合って ${prodt(DU, K)}={q[0]}$.", f"よって ${DU}={w[0]}$."], dict(kind="du", p=f"-({fx(K, 1, '1')[1]})", q=q[1], h=H[1]), field(_, *box(K)))


def prodt(a, K):
    """a × h の TeX"""
    if K[0] == "inv" and K[1] < 0:
        return hh(K, 1, "")[0] + a
    return (hh(K, 1, "")[0] + a) if K[0] == "inv" else a + hh(K, 1, "")[0]


def _mon(v):
    """monv の文字列 → (次数, 係数)"""
    c, n = v.split("*t**")
    return int(n.strip("()")), F(c.strip("()"))


def _ex(v):
    c, b = v.split("*exp(")
    return F(c.strip("()")), int(b.split("*")[0])


def g_lgen(rng):
    s, K, q, w, W, P = linear(rng)
    E0, D = eqn(K, q)
    ok, H, G = full(s, K, W, P), hh(K, 1, ""), hh(K, -1)
    bad = [((plus(P[0], "C"), f"{P[1]}+C"), f"$u={plus(W[0], 'C')}$ の $C$ にも ${H[0]}$ をかける."), ((plus(W[0], "C"), f"{W[1]}+C"), "これは $u$ である. $x$ にもどそう."), ((plus(P[0], G[0]), f"{P[1]}+{G[1]}"), "斉次の一般解の符号を確かめよう."), ((plus(flip(P[0]), hh(K)[0]), f"-({P[1]})+{hh(K)[1]}"), "$u$ を求める積分の符号を確かめよう.")]
    return mk("1階線形微分方程式の一般解", "基本", f"微分方程式 ${E0}$ の一般解を求めよ. {ANY}", X(ok), [(X(z), y) for z, y in bad], ["右辺を $0$ とした斉次の微分方程式を, 先に解く.", f"斉次の一般解 $x={hh(K)[0]}$ の $C$ を $u$ におきかえて代入する."],
              [f"斉次の一般解は $x={hh(K)[0]}$.", f"$x={hh(K, 1, 'u')[0]}$ とおいて代入すると ${DU}={w[0]}$. よって $u={plus(W[0], 'C')}$.", f"一般解は $x={ok[0]}$."], dict(kind="ode", F=D), field(D, *box(K)))


def g_livp(rng):
    s, K, q, w, W, P = linear(rng, at=True)
    E0, D = eqn(K, q)
    t0 = 1 if K[0] == "inv" else 0
    j, C = int(round(complex(eval(P[1], dict(ENV, t=t0))).real)), rng.choice([1, 2, 3, 4, -1, -2, 0])
    x0 = j + C
    f = lambda c: full(s, K, W, P, c)                                                       # noqa: E731
    ok, G = f(C), hh(K, -1, "")
    g2 = (plus(P[0], mon(C, -K[1]) if K[0] == "inv" else cee(C, -pw(K)[0], pw(K)[1])), f"{P[1]}+({C})*{G[1]}")
    bad = [(f(x0), "初期条件を代入するとき, $C$ をふくまない項の値も考える."), (f(-C), "$C$ の符号を確かめよう."), (g2, "斉次の一般解の符号を確かめよう."), ((plus(P[0], str(C)), f"{P[1]}+({C})"), "$C$ にも, 斉次の解の関数をかける."), (f(C + 1), "計算を確かめよう."), (f(C - 1), "計算を確かめよう."), (f(C + 2), "計算を確かめよう.")]
    gen = full(s, K, W, P)
    return mk("1階線形微分方程式の初期値問題", "標準", f"微分方程式 ${E0}$ の解のうち, 初期条件「$t={t0}$ のとき $x={x0}$」を満たすものを求めよ.", X(ok), [(X(z), y) for z, y in bad if z[0] != "0"], ["まず一般解を求める(定数変化法).", f"一般解に $t={t0}$, $x={x0}$ を代入して $C$ を決める."],
              [f"斉次の一般解 $x={hh(K)[0]}$ から, 定数変化法で ${DU}={w[0]}$, 一般解 $x={gen[0]}$ を得る.", f"$t={t0}$, $x={x0}$ を代入すると $C={C}$. よって $x={ok[0]}$."], dict(kind="ivp", F=D, p=t0, q=str(x0)), field(D, box(K)[0], (min(-5, x0 - 3), max(5, x0 + 3)), (t0, x0)))


def g_circ(rng):
    a = rng.choice([2, 3, 4, 5, 10])
    if rng.random() < 0.5:                                                                   # RL
        R, L = rng.choice([(a, 1), (2 * a, 2), (a, F(1, 2))])
        r = F(R) / L
        I = rng.choice([1, 2, 3, 4])
        E0 = I * R
        st = f"抵抗 ${R}$ Ω とコイル ${float(L):g}$ H の直列回路に, $t=0$ に電圧 ${E0}$ V の直流電源をつなぐ. 電流 $x$ (A)は ${'' if L == 1 else f'{float(L):g}'}{DX}+{R}x={E0}$ を満たす. $t=0$ のとき $x=0$ として, $x$ を求めよ."
        top, D = I, f"({E0}-{R}*x)/({F(L)})"
        why = f"十分に時間がたつと, ${DX}=0$ となり $x=\\dfrac{{{E0}}}{{{R}}}$ すなわち $x={top}$ に近づくはずである."
    else:                                                                                    # RC: RC = 1/r
        r, V = F(a), rng.choice([5, 6, 10, 12])
        RC = F(1, a)
        st = f"抵抗とコンデンサーの直列回路に, $t=0$ に電圧 ${V}$ V の直流電源をつなぐ. 抵抗と静電容量の積が $RC={float(RC):.4g}$ のとき, コンデンサーの電圧 $x$ (V)は ${float(RC):.4g}{DX}+x={V}$ を満たす. $t=0$ のとき $x=0$ として, $x$ を求めよ." if a in (2, 4, 5, 10) else None
        if st is None:
            raise Retry
        top, D = V, f"({V}-x)*{a}"
        R, E0 = 1, V
        why = f"十分に時間がたつと, 電圧は ${V}$ V に近づくはずである."
    S = lambda p, k: (f"1-{ee(-k)}" if p == 1 else rf"{p}\left(1-{ee(-k)}\right)", f"({p})*(1-exp(-({k})*t))")                     # noqa: E731
    ok = S(top, r)
    alt = F(R) if R != r and R != 1 else 1 / r
    bad = [((cee(top, -r), f"{top}*exp(-({r})*t)"), "$t=0$ のとき $x=0$ にならない."), (S(top, alt), "指数の係数を確かめよう. 微分の項の係数で, 両辺を割る."), (S(top * 2, r), why), ((f"1+{ee(-r)}" if top == 1 else rf"{top}\left(1+{ee(-r)}\right)", f"{top}*(1+exp(-({r})*t))"), "$t=0$ のとき $x=0$ にならない."), ((f"{ee(r)}-1" if top == 1 else rf"{top}\left({ee(r)}-1\right)", f"{top}*(exp(({r})*t)-1)"), "このままでは, 時間がたつと限りなく大きくなる.")]
    return mk("電気回路", "標準", st, X(ok), [(X(z), y) for z, y in bad], ["両辺を微分の項の係数で割って, 1階線形微分方程式の形にする.", "一般解を求め, 初期条件で $C$ を決める."],
              [f"${DX}+{co1(int(r)) if r.denominator == 1 else tex_fr(r)}x={tex_fr(top * r)}$ と変形できる. 一般解は $x={top}+C{ee(-r)}$.", f"$t=0$, $x=0$ より $C=-{top}$. よって $x={ok[0]}$."], dict(kind="ivp", F=D, p=0, q="0"), field(D, (0, float(5 / r)), (-0.2 * top, 1.4 * top), (0, 0)))


# ------------------------------------------------------------
# 5. 同次形
# ------------------------------------------------------------
def homog(rng, kinds):
    """(型, 右辺の TeX, 値, f(u) の TeX, 値, t du/dt の TeX, 値, データ)"""
    k = rng.choice(kinds)
    a = rng.choice([1, 2, 3, -1, -2, -3])
    if k == "L":                                                                             # x = C t^q + j t
        q, j = rng.choice([2, 3, 4, -1, -2]), rng.choice([1, 2, 3, -1, -2])
        p = j * (1 - q)
        return k, rf"\dfrac{{{lin_tex([(q, 'x'), (p, 't')])}}}{{t}}", f"(({q})*x+({p})*t)/t", lin_tex([(q, "u")], p), f"({q})*u+({p})", lin_tex([(q - 1, "u")], p), f"({q - 1})*u+({p})", (q, j, p)
    if k == "G":
        return k, rf"\dfrac{{{lin_tex([(1, 'x'), (a, 't')])}}}{{t}}", f"(x+({a})*t)/t", lin_tex([(1, "u")], a), f"u+({a})", str(a), str(a), (a,)
    if k == "S":
        return k, rf"\dfrac{{{lin_tex([(1, 'x^2'), (a, 't^2')])}}}{{tx}}", f"(x**2+({a})*t**2)/(t*x)", rf"u{'+' if a > 0 else '-'}\dfrac{{{abs(a)}}}{{u}}", f"u+({a})/u", rf"{'-' if a < 0 else ''}\dfrac{{{abs(a)}}}{{u}}", f"({a})/u", (a,)
    if k == "X":
        return k, rf"\dfrac xt{'+' if a > 0 else '-'}{'' if abs(a) == 1 else abs(a)}e^{{-\frac xt}}", f"x/t+({a})*exp(-x/t)", lin_tex([(1, "u"), (a, "e^{-u}")]), f"u+({a})*exp(-u)", lin_tex([(a, "e^{-u}")]), f"({a})*exp(-u)", (a,)
    if k == "Q":
        a = abs(a)
        return k, rf"\dfrac xt{'+' if a > 0 else '-'}{'' if abs(a) == 1 else abs(a)}\left(\dfrac xt\right)^2", f"x/t+({a})*(x/t)**2", lin_tex([(1, "u"), (a, "u^2")]), f"u+({a})*u**2", lin_tex([(a, "u^2")]), f"({a})*u**2", (a,)
    m, n = rng.choice([(3, 1), (1, 1), (3, -1), (1, -1), (1, 3), (3, 4)])                    # P: (m x^2 + n t^2)/(2tx)
    return k, rf"\dfrac{{{lin_tex([(m, 'x^2'), (n, 't^2')])}}}{{2tx}}", f"(({m})*x**2+({n})*t**2)/(2*t*x)", rf"\dfrac{{{lin_tex([(m, 'u^2')], n)}}}{{2u}}", f"(({m})*u**2+({n}))/(2*u)", rf"\dfrac{{{lin_tex([(m - 2, 'u^2')], n)}}}{{2u}}", f"(({m - 2})*u**2+({n}))/(2*u)", (m, n)


UX = r"u=\dfrac xt"


def g_hu(rng):
    k, r, rv, f, fv, g, gv, d = homog(rng, ("L", "G", "S", "Q", "P"))
    R = lambda z: (f"t{DU}={z[0]}", z[1])                                                    # noqa: E731
    if k == "L":
        q, j, p = d
        alt = [(lin_tex([(q + 1, "u")], p), f"({q + 1})*u+({p})"), (lin_tex([(1 - q, "u")], -p), f"({1 - q})*u-({p})"), (lin_tex([(q - 1, "u")], -p), f"({q - 1})*u-({p})")]
    elif k == "P":
        m, n = d
        alt = [(rf"\dfrac{{{lin_tex([(m + 2, 'u^2')], n)}}}{{2u}}", f"(({m + 2})*u**2+({n}))/(2*u)"), (rf"\dfrac{{{lin_tex([(m - 1, 'u^2')], n)}}}{{2u}}", f"(({m - 1})*u**2+({n}))/(2*u)"), (rf"\dfrac{{{lin_tex([(2 - m, 'u^2')], -n)}}}{{2u}}", f"(({2 - m})*u**2-({n}))/(2*u)")]
    else:
        a = d[0]
        T = {"G": lambda c, b: (lin_tex([(b, "u")], c), f"({b})*u+({c})"), "S": lambda c, b: (lin_tex([(b, "u")]) * (b != 0) + ("+" if c > 0 and b else "-" if c < 0 else "") + rf"\dfrac{{{abs(c)}}}{{u}}", f"({b})*u+({c})/u"), "Q": lambda c, b: (lin_tex([(b, "u"), (c, "u^2")]), f"({b})*u+({c})*u**2")}[k]
        alt = [T(a, 2), T(-a, 0), T(a, -1)]
    bad = [(R((f, fv)), f"${DX}=u+t{DU}$ なので, 左辺の $u$ を右辺に移項する.")] + [(R(z), y) for z, y in zip(alt, ["左辺の $u$ を右辺に移項するとき, 符号が変わる.", "代入した式を整理しなおそう.", "代入した式を整理しなおそう."])]
    return mk("同次形のおきかえ", "基本", f"同次形の微分方程式 ${DX}={r}$ で ${UX}$ とおくとき, $u$ の満たす微分方程式を選べ.", R((g, gv)), bad, ["右辺を $\\dfrac xt$ だけの式に直して, $u$ で表す.", f"$x=tu$ より ${DX}=u+t{DU}$."],
              [f"右辺は ${f}$. $x=tu$ より左辺は $u+t{DU}$.", f"$u+t{DU}={f}$ より $t{DU}={g}$ (変数分離形)."], dict(kind="hu", F=rv), field(rv, (0.02, 4), (-4, 4), (1, 1)))


def lg(a, s="C", ab=True):
    """a log|t| + s の (TeX, 値)"""
    L = r"\log|t|" if ab else r"\log t"
    return plus(lin_tex([(a, L)]), str(s)) if str(s) != "0" else lin_tex([(a, L)]), f"(({a})*log(t)+({s}))"


def g_hgen(rng):
    k, r, rv, f, fv, g, gv, d = homog(rng, ("L", "G", "S", "X", "Q"))
    a = d[0]
    st2 = f"${UX}$ とおくと $t{DU}={g}$."
    if k == "L":
        q, j, p = d
        ct = lambda n: mon(1, n).replace(r"\dfrac{1}", r"\dfrac{C}") if n < 0 else "C" + mon(1, n)                       # noqa: E731
        S = lambda n, z: (f"x={plus(ct(n), mon(z, 1))}", f"C*t**({n})+({z})*t")              # noqa: E731
        ok = S(q, j)
        bad = [(S(q, -j), "$u$ の式を積分するときの符号を確かめよう."), (S(q - 1, j), f"$u$ の式を $x$ にもどすとき, すべての項に $t$ をかける."), ((f"x={plus(ct(q), str(j))}", f"C*t**({q})+({j})"), "$x=tu$ にもどすとき, 定数の項にも $t$ をかける."), (S(q + 1, j), f"$t{DU}=f(u)-u$ である. $u$ を引いたか確かめよう.")]
        mid = f"$\\displaystyle\\int\\dfrac{{du}}{{{lin_tex([(1, 'u')], -j)}}}=\\int {par(mon(q - 1, -1))}\\,dt$ より $u={plus(ct(q - 1) if q != 1 else 'C', str(j))}$."
    elif k == "G":
        z, zv = lg(a)
        ok = (rf"x=t\left({z}\right)", f"t*{zv}")
        bad = [((f"x={z}", zv), "これは $u$ である. $x=tu$ にもどそう."), ((f"x={plus(lin_tex([(a, 't' + chr(92) + 'log|t|')]), 'C')}", f"({a})*t*log(t)+C"), "積分定数 $C$ にも $t$ をかける."), ((rf"x=t\left({lg(-a)[0]}\right)", f"t*{lg(-a)[1]}"), "符号を確かめよう."), ((f"x=C{mon(1, 2)}{mon(a, 1) if a < 0 else '+' + mon(a, 1)}", f"C*t**2+({a})*t"), f"$t{DU}=f(u)-u$ である. $u$ を引いたか確かめよう.")]
        mid = f"$\\displaystyle\\int du=\\int {par(mon(a, -1))}\\,dt$ より $u={z}$."
    elif k == "S":
        z, zv = lg(2 * a)
        ok = (rf"x^2=t^2\left({z}\right)", f"t*sqrt({zv})")
        bad = [((rf"x^2=t^2\left({lg(a)[0]}\right)", f"t*sqrt({lg(a)[1]})"), "$\\displaystyle\\int u\\,du=\\dfrac12u^2$ である."), ((rf"x^2={z}", f"sqrt({zv})"), "これは $u^2$ である. $x=tu$ にもどそう."), ((rf"x=t\left({z}\right)", f"t*{zv}"), "左辺は $u^2$ である."), ((rf"x^2=t^2\left({lg(-2 * a)[0]}\right)", f"t*sqrt({lg(-2 * a)[1]})"), "符号を確かめよう.")]
        mid = f"$\\displaystyle\\int u\\,du=\\int {par(mon(a, -1))}\\,dt$ より $u^2={z}$."
    elif k == "X":
        z, zv = lg(a)
        ok = (rf"x=t\log\left({z}\right)", f"t*log{zv}")
        bad = [((rf"x=\log\left({z}\right)", f"log{zv}"), "これは $u$ である. $x=tu$ にもどそう."), ((rf"x=t\left({z}\right)", f"t*{zv}"), "左辺の積分は $e^u$ である. $u$ について解こう."), ((rf"x=t\log\left({lin_tex([(a, chr(92) + 'log|t|')])}\right)+C", f"t*log(({a})*log(t))+C"), "積分定数は, $e^u$ の式につく."), ((rf"x=-t\log\left({z}\right)", f"-t*log{zv}"), "$e^{-u}$ で割ると, 左辺は $e^u$ になる.")]
        mid = f"$\\displaystyle\\int e^u\\,du=\\int {par(mon(a, -1))}\\,dt$ より $e^u={z}$."
    else:
        z, zv = lg(a)
        ok = (rf"x=-\dfrac{{t}}{{{z}}}", f"-t/{zv}")
        bad = [((rf"x=\dfrac{{t}}{{{z}}}", f"t/{zv}"), "$\\displaystyle\\int\\dfrac{du}{u^2}=-\\dfrac1u$ である."), ((rf"x=-\dfrac{{1}}{{{z}}}", f"-1/{zv}"), "これは $u$ である. $x=tu$ にもどそう."), ((rf"x=t\left({z}\right)", f"t*{zv}"), "左辺の積分は $-\\dfrac1u$ である."), ((rf"x=-t\left({z}\right)", f"-t*{zv}"), "$u$ について解くとき, 逆数をとる.")]
        mid = f"$\\displaystyle\\int\\dfrac{{du}}{{u^2}}=\\int {par(mon(a, -1))}\\,dt$ より $-\\dfrac1u={z}$."
    nz0 = " $x\\neq 0$ とする." if k == "Q" else ""
    return mk("同次形の一般解", "標準", f"微分方程式 ${DX}={r}$ の一般解を求めよ. {ANY}{nz0}", ok, bad, [f"${UX}$ とおくと ${DX}=u+t{DU}$.", "$u$ についての変数分離形を解いて, 最後に $x$ にもどす."], [st2, mid, f"$u=\\dfrac xt$ にもどして ${ok[0]}$."], dict(kind="ode", F=rv), field(rv, (0.02, 4), (-5, 5), (1, 1)))


def g_hivp(rng):
    k, r, rv, f, fv, g, gv, d = homog(rng, ("L", "G", "S", "Q"))
    a = d[0]
    if k == "L":
        q, j, p = d
        C = rng.choice([1, 2, 3, -1, -2])
        x0 = str(j + C)
        S = lambda c, z, n=q: (f"x={plus(mon(c, n), mon(z, 1))}", f"({c})*t**({n})+({z})*t")     # noqa: E731
        ok = S(C, j)
        bad = [(S(j + C, j), "$t=1$ を代入したとき, もう1つの項の値も考える."), (S(C, j, q - 1), "$x=tu$ にもどすとき, すべての項に $t$ をかける."), (S(-C, j), "$C$ の符号を確かめよう."), (S(C + 1, j), "計算を確かめよう."), (S(C + 2 * j, -j), "$u$ の式の符号を確かめよう.")]
        bad = [b for b in bad if b[0][1][:4] != "(0)*"]
        gen = f"x={plus((lambda n: mon(1, n).replace(chr(92) + 'dfrac{1}', chr(92) + 'dfrac{C}') if n < 0 else 'C' + mon(1, n))(q), mon(j, 1))}"
        cv = C
    elif k == "G":
        c = rng.choice([1, 2, 3, -1, -2])
        x0, cv = str(c), c
        S = lambda b, z: (rf"x=t\left({lg(b, z, False)[0]}\right)", f"t*{lg(b, z)[1]}")      # noqa: E731
        ok = S(a, c)
        bad = [((f"x={lg(a, c, False)[0]}", lg(a, c)[1]), "これは $u$ である. $x=tu$ にもどそう."), ((f"x={plus(lin_tex([(a, 't' + chr(92) + 'log t')]), str(c))}", f"({a})*t*log(t)+({c})"), "積分定数にも $t$ をかける."), (S(-a, c), "符号を確かめよう."), (S(a, c + 1), "$\\log 1=0$ である.")]
        gen = rf"x=t\left({lg(a)[0]}\right)"
    elif k == "S":
        c = rng.choice([1, 2, 3])
        x0, cv = str(c), c * c
        S = lambda b, z: (rf"x=t\sqrt{{{lg(b, z, False)[0]}}}", f"t*sqrt({lg(b, z)[1]})")    # noqa: E731
        ok = S(2 * a, c * c)
        bad = [(S(a, c * c), "$\\displaystyle\\int u\\,du=\\dfrac12u^2$ である."), ((rf"x=\sqrt{{{lg(2 * a, c * c, False)[0]}}}", f"sqrt({lg(2 * a, c * c)[1]})"), "これは $u$ である. $x=tu$ にもどそう."), (S(2 * a, c), f"$u={c}$ のとき $u^2={c * c}$ である."), (S(-2 * a, c * c), "符号を確かめよう."), (S(2 * a, c * c + 1), "$\\log 1=0$ である.")]
        gen = rf"x^2=t^2\left({lg(2 * a)[0]}\right)"
    else:
        n = rng.choice([1, 2, 3, 4])
        x0, cv = f"1/{n}", -n
        S = lambda b, z: (rf"x=\dfrac{{t}}{{{plus(str(z), lin_tex([(-b, chr(92) + 'log t')]))}}}", f"t/(({z})-({b})*log(t))")   # noqa: E731
        ok = S(a, n)
        bad = [(S(-a, n), "$\\displaystyle\\int\\dfrac{du}{u^2}=-\\dfrac1u$ である."), ((ok[0].replace(r"\dfrac{t}", r"\dfrac{1}"), f"1/(({n})-({a})*log(t))"), "これは $u$ である. $x=tu$ にもどそう."), ((rf"x=t\left({plus(tex_fr(F(1, n)), lin_tex([(a, chr(92) + 'log t')]))}\right)", f"t*(1/{n}+({a})*log(t))"), "左辺の積分は $-\\dfrac1u$ である."), (S(a, n + 1), "$\\log 1=0$ である.")]
        gen = rf"x=-\dfrac{{t}}{{{lg(a)[0]}}}"
    x0t = tex_fr(F(x0))
    return mk("同次形の初期値問題", "標準", f"$t>0$ とする. 微分方程式 ${DX}={r}$ の解のうち, 初期条件「$t=1$ のとき $x={x0t}$」を満たすものを求めよ.", ok, bad, [f"${UX}$ とおいて, $u$ の変数分離形に直す.", f"$t=1$ のとき $u={x0t}$ である."],
              [f"${UX}$ とおくと $t{DU}={g}$. これを解いて $x$ にもどすと, 一般解は ${gen}$.", f"$t=1$, $x={x0t}$ を代入すると $C={cv}$. よって ${ok[0]}$."], dict(kind="ivp", F=rv, p=1, q=x0), field(rv, (0.02, 4), (-5, 5), (1, float(F(x0)))))


REGISTRY_MN = [
    ProblemType("om_ord", "微分方程式の階数", "基本", g_ord),
    ProblemType("om_chk", "解になっている関数を選ぶ", "基本", g_chk),
    ProblemType("om_make", "定数を消去して微分方程式を作る", "基本", g_mkd),
    ProblemType("om_mod", "現象を微分方程式で表す", "標準", g_mod),
]
REGISTRY_SL = [
    ProblemType("os_gen", "一般解を選ぶ", "基本", g_gen),
    ProblemType("os_part", "初期条件を満たす特殊解", "基本", g_part),
    ProblemType("os_sing", "特異解", "標準", g_sing),
]
REGISTRY_SP = [
    ProblemType("ov_lin", "dx/dt = f(t)x の一般解", "基本", g_slin),
    ProblemType("ov_gen", "いろいろな変数分離形", "基本", g_sgen),
    ProblemType("ov_ivp", "変数分離形の初期値問題", "標準", g_sivp),
    ProblemType("ov_cool", "冷めていく物体の温度", "標準", g_cool),
]
REGISTRY_L1 = [
    ProblemType("ol_hom", "斉次の1階線形微分方程式", "基本", g_lhom),
    ProblemType("ol_u", "定数変化法の途中の式", "基本", g_lu),
    ProblemType("ol_gen", "1階線形微分方程式の一般解", "基本", g_lgen),
    ProblemType("ol_ivp", "1階線形微分方程式の初期値問題", "標準", g_livp),
    ProblemType("ol_circ", "電気回路", "標準", g_circ),
]
REGISTRY_HM = [
    ProblemType("oh_u", "同次形のおきかえ", "基本", g_hu),
    ProblemType("oh_gen", "同次形の一般解", "標準", g_hgen),
    ProblemType("oh_ivp", "同次形の初期値問題", "標準", g_hivp),
]


def tab_meaning():
    render("odemean", REGISTRY_MN, "演習 — 微分方程式の意味", IIIA)


def tab_solution():
    render("odesol", REGISTRY_SL, "演習 — 微分方程式の解", IIIA)


def tab_separable():
    render("odesep", REGISTRY_SP, "演習 — 変数分離形", IIIA)


def tab_linear():
    render("odelin", REGISTRY_L1, "演習 — 1階線形微分方程式", IIIA)


def tab_homogeneous():
    render("odehom", REGISTRY_HM, "演習 — 同次形", IIIA)
