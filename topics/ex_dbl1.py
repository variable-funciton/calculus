"""数学IV 3章 1節 の演習(1. 2重積分の定義, 2. 2重積分の計算, 3. 積分順序の変更, 4. 立体の体積)

REGISTRY_DD 基本:定数関数 / 体積を表す2重積分　標準:性質 / 値の見積もり
REGISTRY_DC 基本:長方形の領域 / 積の形　標準:先に y で積分 / 先に x で積分
REGISTRY_DO 基本:積分順序の変更 / 領域を不等式で表す　標準:順序を変更して値を求める
REGISTRY_DV 基本:四角柱を切り取る / 三角錐　標準:三角形の上の曲面 / 2つの面の間
Choice.value は検算用の式。累次積分を選ぶ問題では ("dydx", a, b, 内側の下端, 上端)。graph は worksheet.py の region, surf。
"""
from fractions import Fraction
from math import gcd

from topics.courses import IV
from topics.ex_core import Problem, ProblemType, Retry, lin_tex, render, tex_fr
from topics.ex_int1 import ch
from topics.ex_ode1 import co1, mk, neg, plus
from topics.ex_part1 import add, at, mul, ptex, pval, sgn, surf

F = Fraction


def num(z):
    return tex_fr(z), str(F(z))


def dbl(f, D="D"):
    return rf"\displaystyle\iint_{D}{f}\,dxdy"


def par_(s):
    """和や差のときはかっこをつける"""
    if not any(c in s[1:] for c in "+-") and not neg(s):
        return s
    return rf"\left({s}\right)" if "frac" in s else f"({s})"


def rect(a, b, c, d):
    return rf"{a}\leqq x\leqq {b},\ {c}\leqq y\leqq {d}"


def it(f, a, b, lo, hi, o="dydx"):
    """累次積分の TeX"""
    u, v = (r"\,dy", "dx") if o == "dydx" else (r"\,dx", "dy")
    return rf"\displaystyle\int_{{{a}}}^{{{b}}}\left\{{\int_{{{lo}}}^{{{hi}}}{f}{u}\right\}}{v}"


# ------------------------------------------------------------
# 整式の2重積分(厳密な計算)
# ------------------------------------------------------------
def inner(P, lo, hi):
    """∫_{lo}^{hi} P dy。lo, hi, 結果は x の整式 {(i, 0): c}"""
    def sub(Q, y):
        R = {}
        for (i, j), c in Q.items():
            T = {(i, 0): c}
            for _ in range(j):
                T = mul(T, y)
            R = add(R, T)
        return R
    Q = {(i, j + 1): F(c, j + 1) for (i, j), c in P.items()}
    return add(sub(Q, hi), sub(Q, lo), -1)


def outer_(Q, a, b):
    return sum(F(c) * (F(b) ** (i + 1) - F(a) ** (i + 1)) / (i + 1) for (i, _), c in Q.items())


def integ2(P, a, b, lo, hi):
    return outer_(inner(P, lo, hi), a, b)


def flip_(P):
    """x と y を入れかえる"""
    return {(j, i): c for (i, j), c in P.items()}


def val1(P, V="x"):
    """x だけの整式の値の式(変数は V)"""
    return "+".join(f"({c})*{V}**{i}" if i else f"({c})" for (i, _), c in P.items()) or "0"


def con(c):
    return {(0, 0): c} if c else {}


def wrongs(P, a, b, lo, hi, v):
    """2重積分の計算でありがちなまちがい"""
    W = [(integ2(P, a, b, {}, hi), "内側の積分で, 下端の値を引くのを忘れていないか.")] if lo else []
    W += [(integ2(P, a, b, lo, hi) * -1, "上端の値から下端の値を引く."), (outer_(inner(P, lo, hi), 0, b) if a else v + 1, "外側の積分で, 下端の値を引くのを忘れていないか." if a else "計算を確かめよう."),
          (integ2({k: c * (k[1] + 1) for k, c in P.items()}, a, b, lo, hi), "$y^n$ を積分すると $\\dfrac{1}{n+1}y^{n+1}$ になる."), (2 * v, "積分したときの係数を確かめよう."), (v / 2, "積分したときの係数を確かめよう."), (v + 2, "計算を確かめよう."), (v - 1, "計算を確かめよう.")]
    return [(num(z), w) for z, w in W]


def region(a, b, lo, hi, swap=False, f=None):
    g = dict(kind="region", a=float(a), b=float(b), lo=lo, hi=hi)
    if swap:
        g["swap"] = True
    if f:
        g["f"] = f
    return g


# ------------------------------------------------------------
# 1. 2重積分の定義
# ------------------------------------------------------------
def g_const(rng):
    k, s = rng.choice([2, 3, 4, 5, -1, -2, -3]), rng.choice(["rect", "tri", "disc", "half"])
    a, b = rng.choice([1, 2, 3, 4]), rng.choice([2, 3, 4, 5])
    if s == "rect":
        c, d = rng.choice([-2, -1, 0, 1]), rng.choice([-1, 0, 2])
        D, S, nm = rect(c, c + a, d, d + b), F(a * b), f"2辺の長さが ${a},\\ {b}$ の長方形"
        bad = [(num(S), f"関数の値 ${k}$ もかける."), (num(k * 2 * (a + b)), "かけるのは, 周の長さではなく面積である."), (num(-k * S), "$k<0$ のとき, 2重積分は負になる." if k < 0 else "符号を確かめよう."), (num(k * (a + b)), "面積を確かめよう."), (num(k * (S + 1)), "面積を確かめよう.")]
        g, pi = region(c, c + a, str(d), str(d + b), f=str(k)), False
    elif s == "tri":
        D, S, nm = rf"x\geqq 0,\ y\geqq 0,\ {lin_tex([(F(1), rf'\dfrac{{x}}{{{a}}}') if a > 1 else (F(1), 'x'), (F(1), rf'\dfrac{{y}}{{{b}}}')])}\leqq 1", F(a * b, 2), f"直角をはさむ2辺の長さが ${a},\\ {b}$ の直角三角形"
        bad = [(num(2 * k * S), "三角形の面積は, 長方形の半分である."), (num(S), f"関数の値 ${k}$ もかける."), (num(-k * S), "$k<0$ のとき, 2重積分は負になる." if k < 0 else "符号を確かめよう."), (num(k * (a + b)), "面積を確かめよう."), (num(k * S + 1), "計算を確かめよう.")]
        g, pi = region(0, a, "0", f"{b}-{F(b, a)}*x", f=str(k)), False
    else:
        h = s == "half"
        D, S, nm = rf"x^2+y^2\leqq {a * a}" + (r",\ y\geqq 0" if h else ""), F(a * a, 2 if h else 1), f"半径 ${a}$ の{'半円' if h else '円'}"
        pi = True
        bad = [(num(S), f"関数の値 ${k}$ もかける."), (num(k * 2 * a), "かけるのは, 円周の長さではなく面積である."), (num(k * S * 2 if h else F(k * S, 2)), "円か半円か, 領域を確かめよう."), (num(-k * S), "$k<0$ のとき, 2重積分は負になる." if k < 0 else "符号を確かめよう."), (num(k * a ** 4), f"半径は ${a}$ である."), (num(k * S + 1), "計算を確かめよう.")]
        g = region(-a, a, "0" if h else f"-sqrt(Abs({a * a}-x**2))", f"sqrt(Abs({a * a}-x**2))", f=str(k))
    Z = (lambda z: (lin_tex([(F(z[1]), r"\pi")]), z[1])) if pi else (lambda z: z)
    return mk("定数関数の2重積分", "基本", f"$D:\\ {D}$ のとき, ${dbl(k if k > 0 else f'({k})')}$ の値を求めよ.", Z(num(k * S)), [(Z(z), w) for z, w in bad], ["定数 $k$ の2重積分は, $k\\times(D\\text{ の面積})$ である.", "$D$ の図をかいてみよう."],
              [f"$D$ は{nm}で, 面積は ${Z(num(S))[0]}$.", f"よって ${k}\\cdot {Z(num(S))[0]}={Z(num(k * S))[0]}$."], dict(kind="const", k=k, pi=pi, D=g), g)


def g_set(rng):
    a, b, p, q, r = rng.choice([1, 2, 3]), rng.choice([1, 2, 3]), rng.choice([1, 2, 3]), rng.choice([1, 2, 3]), rng.choice([1, 1, 2, 3, 4])
    s = p * a + q * b + rng.choice([1, 2, 3, 4])
    if a == b or r > 1 and gcd(gcd(p, q), gcd(r, s)) > 1:
        raise Retry
    n = f"{s}{lin_tex([(-p, 'x'), (-q, 'y')])}"
    T = lambda t, v: (dbl(t), v)                                                              # noqa: E731
    Q = lambda t, v: T(f"({t})", f"({v})") if r == 1 else T(rf"\dfrac{{{t}}}{{{r}}}", f"({v})/{r}")                          # noqa: E731
    bad = [(Q(f"{s}{lin_tex([(-p, 'x'), (q, 'y')])}", f"{s}-{p}*x+{q}*y"), "平面の方程式を $z$ について解くとき, 移項の符号を確かめよう."), (Q(f"{lin_tex([(p, 'x'), (q, 'y')])}-{s}", f"{p}*x+{q}*y-{s}"), "$z\\geqq 0$ の側の立体である. 符号を確かめよう."), (Q(f"{s}{lin_tex([(-q, 'x'), (-p, 'y')])}", f"{s}-{q}*x-{p}*y") if p != q else Q(f"{lin_tex([(p, 'x'), (q, 'y')])}", f"{p}*x+{q}*y"), "平面の方程式を $z$ について解こう.")]
    if r > 1:
        bad.insert(0, (T(f"({n})", f"({s}-{p}*x-{q}*y)"), f"$z$ の係数 ${r}$ で割るのを忘れていないか."))
    ok, frac_ = Q(n, f"{s}-{p}*x-{q}*y"), rf"\dfrac{{{n}}}{{{r}}}"
    return mk("体積を表す2重積分", "基本", f"四角柱 $0\\leqq x\\leqq {a},\\ 0\\leqq y\\leqq {b},\\ z\\geqq 0$ を, 平面 ${lin_tex([(p, 'x'), (q, 'y'), (r, 'z')])}={s}$ で切り取った立体の体積を表す2重積分を選べ. ただし, $D:\\ {rect(0, a, 0, b)}$ とする.", ok, bad, ["立体の上の面を $z=f(x,\\ y)$ の形で表す."],
              [f"平面の方程式を $z$ について解くと $z={n if r == 1 else frac_}$. $D$ では正である.", f"よって, 体積は ${ok[0]}$."], dict(kind="set", p=p, q=q, r=r, s=s), surf(f"({s}-{p}*x-{q}*y)/{r}", (0.0, 3.0), (a / 2, b / 2), (0, s / r * 1.1)) | dict(x=[0.0, float(a)], y=[0.0, float(b)], rot=3.7))


def g_lin(rng):
    A, B = rng.choice([2, 3, 4, 5, -1, -2]), rng.choice([1, 2, 3, 6, -1, -3])
    a, b = rng.choice([2, 3, 4, 5]), sgn(rng, 2, 3, 4)
    c, S = rng.choice([0, 0, 1, 2]), rng.choice([2, 3, 4, 5])
    v = a * A + b * B + c * S
    f = f"\\{{{lin_tex([(a, 'f(x,\\ y)'), (b, 'g(x,\\ y)')], c)}\\}}"
    bad = [(num(a * A - b * B + c * S), "$g$ の係数の符号を確かめよう."), (num(a * B + b * A + c * S), "$f$ と $g$ の値が入れかわっている."), (num((a + b) * (A + B) + c * S), "係数は, それぞれの2重積分にかける."), (num(a * A + b * B + c) if c else num(a * A + b * B + 1), f"定数 ${c}$ の2重積分は ${c}\\times(D\\text{{ の面積}})$ である." if c else "計算を確かめよう."), (num(A + B), "係数をかけるのを忘れていないか."), (num(v + 2), "計算を確かめよう."), (num(v - 3), "計算を確かめよう.")]
    m = lambda u, z: f"{u}\\cdot{'(' + str(z) + ')' if z < 0 else ' ' + str(z)}"              # noqa: E731
    w = plus(m(a, A), m(b, B)) + (f"+{c}\\cdot {S}" if c else "")
    return mk("2重積分の性質", "標準", f"領域 $D$ の面積は ${S}$ で, ${dbl('f(x,\\ y)')}={A}$, ${dbl('g(x,\\ y)')}={B}$ である. ${dbl(f)}$ の値を求めよ.", num(v), bad, ["和と定数倍は, 2重積分の外に出せる.", "定数の2重積分は, (定数)×($D$ の面積) である."], [f"性質より ${w}={v}$."], dict(kind="lin", A=A, B=B, a=a, b=b, c=c, S=S))


def g_est(rng):
    a, b = rng.choice([1, 2, 3]), rng.choice([1, 2, 3])
    S = a * b
    k = rng.choice(["sq", "lin", "inv"])
    c, p, q = rng.choice([1, 2, 3]), rng.choice([1, 2]), rng.choice([1, 2, 3])
    if k == "sq":
        P = {(2, 0): p, (0, 2): q, (0, 0): c}
    else:
        P = {(1, 0): p, (0, 1): q, (0, 0): c}
    m, M = F(c), F(at(P, a, b))
    t, e = f"({ptex(P)})", pval(P)
    if k == "inv":
        t, e, m, M = rf"\dfrac{{1}}{{{ptex(P)}}}", f"1/({e})", 1 / M, 1 / m
    I = dbl(t)                                                                               # noqa: E741
    T = lambda u, v: (rf"{tex_fr(u)}\leqq {I}\leqq {tex_fr(v)}", f"({F(u)})+1000*({F(v)})")   # noqa: E731
    bad = [(T(m, M) if S > 1 else T(m, 2 * M), "関数の値の範囲に, $D$ の面積をかける."), (T(0, M * S), "$m\\leqq f\\leqq M$ の $m$ は, $D$ における最小値である."), (T(m * S, M * S * 2), "$D$ における最大値を確かめよう."), (T(m * (a + b), M * (a + b)), "かけるのは $D$ の面積である."), (T(m * S / 2, M * S / 2), "$D$ の面積を確かめよう.")]
    bad = [z for z in bad if z[0][1] != T(m * S, M * S)[1]]
    return mk("2重積分の値の見積もり", "標準", f"$D:\\ {rect(0, a, 0, b)}$ とする. ${I}$ について, $D$ における関数の最大値, 最小値と $D$ の面積を用いて得られる不等式を選べ.", T(m * S, M * S), bad, ["$D$ で $m\\leqq f(x,\\ y)\\leqq M$ ならば $mS\\leqq\\displaystyle\\iint_Df\\,dxdy\\leqq MS$ ($S$ は $D$ の面積)."],
              [f"$D$ における最小値は ${tex_fr(m)}$, 最大値は ${tex_fr(M)}$, $D$ の面積は ${S}$.", f"よって ${T(m * S, M * S)[0]}$."], dict(kind="est", f=e, a=a, b=b), surf(e, (0.0, 3.0), (a / 2, b / 2), (0, float(M) * 1.1)) | dict(x=[0.0, float(a)], y=[0.0, float(b)], rot=3.7 if k == "inv" else 0.55))


# ------------------------------------------------------------
# 2. 2重積分の計算
# ------------------------------------------------------------
def meta2(f, a, b, lo, hi, o="dydx"):
    return dict(kind="int2", f=f, a=str(a), b=str(b), lo=str(lo), hi=str(hi), o=o)


def show1(P, V="x"):
    """整式の TeX。V が y のときは x と y を入れかえた整式。先頭が負のときは定数を先に書く"""
    P = P if V == "x" else flip_(P)
    s = ptex(P) if P else "0"
    c = P.get((0, 0), 0)
    return f"{tex_fr(c)}{ptex({k: v for k, v in P.items() if k != (0, 0)})}" if neg(s) and c > 0 and len(P) > 1 else s


def steps(P, a, b, lo, hi, v, V="x"):
    """途中の式。V: 外側の変数"""
    I = inner(P, lo, hi)                                                                     # noqa: E741
    o = "y" if V == "x" else "x"
    Q = {(i, j + 1): F(c, j + 1) for (i, j), c in P.items()}
    X = lambda p: show1(p, V)                                                                 # noqa: E731
    return [f"内側の積分は $\\left[{X(Q)}\\right]_{{{X(lo) if lo else 0}}}^{{{X(hi)}}}={X(I) if I else 0}$ (${o}$ で積分).", f"よって $\\displaystyle\\int_{{{a}}}^{{{b}}}{par_(X(I) if I else '0')}\\,d{V}={tex_fr(v)}$."]


def g_rect(rng):
    a, c = rng.choice([0, 0, 1, -1]), rng.choice([0, 0, 1, -1])
    b, d = a + rng.choice([1, 2, 3]), c + rng.choice([1, 2, 3])
    P = rng.choice([lambda: {(1, 0): sgn(rng, 1, 2, 4), (0, 1): sgn(rng, 1, 2, 3)}, lambda: {(2, 0): rng.choice([1, 3, 6]), (1, 1): sgn(rng, 1, 2, 4)}, lambda: {(1, 1): sgn(rng, 1, 2, 4), (0, 0): sgn(rng, 1, 2, 3)}, lambda: {(1, 2): rng.choice([1, 3, 6]), (1, 0): sgn(rng, 1, 2)}, lambda: {(2, 1): rng.choice([1, 2, 6])}])()
    v = integ2(P, a, b, con(c), con(d))
    if v == 0 or v.denominator > 12 or abs(v) > 150:
        raise Retry
    return mk("長方形の領域", "基本", f"$D:\\ {rect(a, b, c, d)}$ のとき, ${dbl(par_(ptex(P)))}$ の値を求めよ.", num(v), wrongs(P, a, b, con(c), con(d), v), [f"${it(par_(ptex(P)), a, b, c, d)}$ を計算する.", "内側の積分では, $x$ を定数とみなす."], steps(P, a, b, con(c), con(d), v), meta2(pval(P), a, b, c, d), region(a, b, str(c), str(d), f=pval(P)))


ONE = [  # 1変数の関数 (TeX, 値, a, b の TeX と値, 定積分の TeX と値, 誤答)
    lambda r, u: (lambda n, b: (mono1(u, n), f"{u}**{n}", "0", str(b), "0", str(b), F(b ** (n + 1), n + 1), None))(r.choice([1, 2, 3]), r.choice([1, 2])),
    lambda r, u: (rf"\cos {u}", f"cos({u})", "0", r"\frac{\pi}{2}", "0", "pi/2", F(1), None),
    lambda r, u: (rf"\sin {u}", f"sin({u})", "0", r"\pi", "0", "pi", F(2), None),
    lambda r, u: (rf"\sin {u}", f"sin({u})", "0", r"\frac{\pi}{2}", "0", "pi/2", F(1), None),
    lambda r, u: (lambda k: (rf"\dfrac{{1}}{{{u}}}", f"1/{u}", "1", "e" if k == 1 else f"e^{k}", "1", f"exp({k})", F(k), None))(r.choice([1, 2])),
    lambda r, u: (lambda k: (f"e^{{{co1(k)}{u}}}", f"exp({k}*{u})", "0", "1", "0", "1", None, k))(r.choice([1, 2, 3])),
]


def mono1(u, n):
    return u if n == 1 else f"{u}^{n}"


def g_prod(rng):
    i, j = rng.sample(range(len(ONE)), 2)
    g, h = ONE[i](rng, "x"), ONE[j](rng, "y")
    A, B, k = g[6], h[6], g[7] or h[7]
    c = rng.choice([1, 1, 2, 3, 4, 6])
    C = F(c) * (A if A is not None else 1) * (B if B is not None else 1)
    if k:
        q = C / k
        w = lambda q, s="-1": (f"{co_fr(q)}({'e' if k == 1 else f'e^{k}'}{s})", f"({q})*(exp({k}){s})")                       # noqa: E731
        ok = w(q)
        bad = [(w(q, "+1"), "$e^0=1$ を引く."), ((f"{co_fr(q)}{'e' if k == 1 else f'e^{k}'}", f"({q})*exp({k})"), "下端の値を引くのを忘れていないか."), (w(C) if k != 1 else w(2 * q), f"$e^{{{co1(k)}{'x' if g[7] else 'y'}}}$ の不定積分の係数を確かめよう." if k != 1 else "計算を確かめよう."), (w(q * 2), "計算を確かめよう."), (w(q * k * k) if k != 1 else w(q / 2), "不定積分の係数を確かめよう.")]
    else:
        ok, bad = num(C), [(num(2 * C), "それぞれの定積分の値を確かめよう."), (num(C / 2), "それぞれの定積分の値を確かめよう."), (num(c * (A + B)), "2つの定積分の和ではなく, 積になる."), (num(0), "それぞれの定積分の値を確かめよう."), (num(-C), "符号を確かめよう."), (num(C + 1), "計算を確かめよう.")]
    f, fv = f"{co1(c)}" + two(g[0], h[0]), f"{c}*{g[1]}*{h[1]}"
    lim = lambda s: s.replace(r"\frac{\pi}{2}", r"\dfrac{\pi}{2}")                            # noqa: E731
    vs = lambda z: tex_fr(z[6]) if z[6] is not None else (f"{co_fr(F(1, z[7]))}({'e' if z[7] == 1 else f'e^{z[7]}'}-1)")     # noqa: E731
    return mk("積の形の関数", "基本", f"$D:\\ {rect(lim(g[2]), lim(g[3]), lim(h[2]), lim(h[3]))}$ のとき, ${dbl(f)}$ の値を求めよ.", ok, bad, ["$D$ が長方形で, 関数が $g(x)h(y)$ の形なので, 2つの定積分の積になる."],
              [f"$\\displaystyle\\int_{{{g[2]}}}^{{{g[3]}}}{g[0]}\\,dx={vs(g)}$, $\\displaystyle\\int_{{{h[2]}}}^{{{h[3]}}}{h[0]}\\,dy={vs(h)}$.", f"{'これらの積' if c == 1 else f'これらの積を ${c}$ 倍して'} ${ok[0]}$."], meta2(fv, g[4], g[5], h[4], h[5]),
              region(fnum(g[4]), fnum(g[5]), str(fnum(h[4])), str(round(fnum(h[5]), 6)), f=fv))


def two(g, h):
    """g(x)h(y) の TeX。分数は1つにまとめる"""
    fr = lambda s: s.startswith(r"\dfrac{1}{")                                               # noqa: E731
    if fr(h):
        return rf"\dfrac{{{g}}}{{y}}"
    if fr(g):
        return rf"\dfrac{{{h}}}{{x}}"
    return g + h


def co_fr(c):
    return "" if c == 1 else "-" if c == -1 else tex_fr(c)


def fnum(s):
    from math import exp, pi
    return float(eval(s, dict(pi=pi, exp=exp)))


RG = [  # x だけの端をもつ領域: (b の候補, 下端, 上端)
    lambda b: ({}, {(1, 0): 1}, (1, 2, 3)), lambda b: ({(1, 0): 1}, {(1, 0): 2}, (1, 2)), lambda b: ({(2, 0): 1}, {(1, 0): 1}, (1,)),
    lambda b: ({}, {(0, 0): b, (1, 0): -1}, (1, 2, 3)), lambda b: ({}, {(2, 0): 1}, (1, 2)), lambda b: ({(1, 0): 1}, {(0, 0): b}, (1, 2, 3)), lambda b: ({(2, 0): 1}, {(0, 0): b * b}, (1, 2)), lambda b: ({(2, 0): 1}, {(1, 0): b}, (1, 2)),
]


def reg(rng):
    r = rng.choice(RG)
    b = rng.choice(r(1)[2])
    return b, *r(b)[:2]


FN = [lambda r: {(1, 0): r.choice([1, 2, 3, 6])}, lambda r: {(0, 1): r.choice([1, 2, 4, 6])}, lambda r: {(1, 1): r.choice([1, 2, 4, 12])}, lambda r: {(1, 0): sgn(r, 1, 2, 3), (0, 1): sgn(r, 1, 2, 4)}, lambda r: {(0, 2): r.choice([1, 3, 6])}, lambda r: {(1, 0): 2, (0, 0): sgn(r, 1, 2, 3)}]


def gen2(rng, V):
    b, lo, hi = reg(rng)
    P = rng.choice(FN)(rng)
    v = integ2(P, 0, b, lo, hi)
    if v == 0 or v.denominator > 60 or abs(v) > 100:
        raise Retry
    X = lambda p: show1(p, V)                                                                 # noqa: E731
    o = "y" if V == "x" else "x"
    val = lambda p: pval(p) if V == "x" else pval(p, "y", "x")                                # noqa: E731
    D = rf"0\leqq {V}\leqq {b},\ {X(lo)}\leqq {o}\leqq {X(hi)}"
    f, od = X(P), "dydx" if V == "x" else "dxdy"
    W = wrongs(P, 0, b, lo, hi, v)
    if V == "y":
        W = [(z, w.replace("$y^n$", "$x^n$").replace("y^{n+1}", "x^{n+1}")) for z, w in W]
    sq = integ2(P, 0, b, {}, con(at(hi, b, 0) or b))
    W.insert(1, (num(sq), f"内側の積分の端は, 定数ではなく ${V}$ の関数である."))
    return mk(f"先に {o} で積分する", "標準", f"$D:\\ {D}$ のとき, ${dbl(par_(f))}$ の値を求めよ.", num(v), W, [f"${it(par_(f), 0, b, X(lo), X(hi), od)}$ を計算する.", "$D$ の図をかいてみよう."], steps(P, 0, b, lo, hi, v, V), meta2(val(P), 0, b, val1(lo, V), val1(hi, V), od), region(0, b, val1(lo, V), val1(hi, V), V == "y", val(P)))


def g_dy(rng):
    return gen2(rng, "x")


def g_dx(rng):
    return gen2(rng, "y")


# ------------------------------------------------------------
# 3. 積分順序の変更
# ------------------------------------------------------------
def fam(rng):
    """同じ領域の2通りの表し方。(TeX, 値) の組で ((a, b, lo, hi)[x が外側], (c, d, lo, hi)[y が外側], [誤答(y が外側)], [誤答(x が外側)])"""
    k, b = rng.choice("ABCDEFGH"), rng.choice([1, 2, 3])
    T = lambda a, b_, lo, hi: (a, b_, lo, hi)                                                 # noqa: E731
    n = lambda z: (str(z), str(z))                                                            # noqa: E731
    O, B, X, Y = n(0), n(b), ("x", "x"), ("y", "y")                                           # noqa: E741
    SX, SY = (r"\sqrt x", "sqrt(x)"), (r"\sqrt y", "sqrt(y)")
    X2, Y2 = ("x^2", "x**2"), ("y^2", "y**2")
    if k == "A":
        return T(O, B, O, X), T(O, B, Y, B), [T(O, B, O, Y), T(O, B, O, B), T(Y, B, O, B)], [T(O, B, X, B), T(O, B, O, B), T(X, B, O, B)]
    if k == "B":
        return T(O, B, X, B), T(O, B, O, Y), [T(O, B, Y, B), T(O, B, O, B), T(Y, B, O, B)], [T(O, B, O, X), T(O, B, O, B), T(O, X, O, B)]
    if k == "C":
        I = n(1)                                                                             # noqa: E741
        return T(O, I, X2, X), T(O, I, Y, SY), [T(O, I, Y2, Y), T(O, I, SY, Y), T(O, I, O, SY)], [T(O, I, X, SX), T(O, I, X, X2), T(O, I, O, X)]
    if k == "D":
        b = rng.choice([1, 3])
        B, C = n(b), n(b * b)
        return T(O, B, O, X2), T(O, C, SY, B), [T(O, C, O, SY), T(O, B, O, Y2) if b > 1 else T(O, C, Y2, B), T(O, C, O, B)], [T(O, B, X2, C), T(O, C, O, X2) if b > 1 else T(O, B, O, SX), T(O, B, O, C)]
    if k == "E":
        c = rng.choice([2, 3, 4, 5])
        if b == c:
            raise Retry
        C = n(c)
        l1 = (plus(str(c), ("-" + co1(c // b) + "x") if c % b == 0 else rf"-\frac{{{c}}}{{{b}}}x"), f"{c}-({F(c, b)})*x")
        l2 = (f"{b}-" + (co1(b // c) + "y" if b % c == 0 else rf"\frac{{{'' if b == 1 else b}y}}{{{c}}}"), f"{b}-({F(b, c)})*y")
        return T(O, B, O, l1), T(O, C, O, l2), [T(O, C, l2, B), T(O, B, O, (l1[0].replace("x", "y"), l1[1].replace("x", "y"))), T(O, C, O, B)], [T(O, B, l1, C), T(O, C, O, (l2[0].replace("y", "x"), l2[1].replace("y", "x"))), T(O, B, O, C)]
    if k == "F":
        b = rng.choice([2, 3])
        B, C = n(b), n(b * b)
        return T(O, B, X2, C), T(O, C, O, SY), [T(O, C, SY, B), T(O, B, Y2, C), T(O, C, O, B)], [T(O, B, O, X2), T(O, C, O, SX), T(O, B, O, C)]
    if k == "G":
        I, E = n(1), ("e", "exp(1)")                                                         # noqa: E741
        ex, ey, lx, ly = ("e^x", "exp(x)"), ("e^y", "exp(y)"), (r"\log x", "log(x)"), (r"\log y", "log(y)")
        return T(O, I, I, ex), T(I, E, ly, I), [T(I, E, O, ly), T(O, I, I, ey), T(I, E, O, I)], [T(O, I, ex, E), T(I, E, O, lx), T(O, I, I, E)]
    b = rng.choice([2, 3])
    B, C = n(b), n(b * b)
    bx, yb = (f"{b}x", f"{b}*x"), (rf"\frac{{y}}{{{b}}}", f"y/{b}")
    return T(O, B, X2, bx), T(O, C, yb, SY), [T(O, C, SY, yb), T(O, B, Y2, (f"{b}y", f"{b}*y")), T(O, C, O, SY)], [T(O, B, bx, X2), T(O, C, (rf"\frac{{x}}{{{b}}}", f"x/{b}"), SX), T(O, B, O, bx)]


def tx(z, o):
    a, b, lo, hi = z
    return it("f(x,\\ y)", a[0], b[0], lo[0], hi[0], o), (o, a[1], b[1], lo[1], hi[1])


def dreg(z, o):
    a, b, lo, hi = z
    return region(fnum(a[1]), fnum(b[1]), lo[1], hi[1], o == "dxdy")


def why3(W, o):
    """誤答の端の形に合わせた指摘"""
    a, b, lo, hi = W
    v = "x" if o == "dydx" else "y"
    if not a[1].lstrip("-").replace("exp(1)", "0").isdigit() or not b[1].replace("exp(1)", "0").isdigit():
        return "外側の積分の端は, いつも定数である."
    if v not in lo[1].replace("exp", "") and v not in hi[1].replace("exp", ""):
        return "これは長方形の領域である. 内側の積分の端は, 外側の変数によって変わる."
    return "領域の図をかいて, この累次積分の表す領域と比べよう."


def g_swap(rng):
    X, Y, bY, bX = fam(rng)
    first = rng.choice(["dydx", "dxdy"])
    o = "dxdy" if first == "dydx" else "dydx"
    P, Q, B = (X, Y, bY) if first == "dydx" else (Y, X, bX)
    u, v = ("x", "y") if first == "dydx" else ("y", "x")
    D = lambda z, s, t: rf"{z[0][0]}\leqq {s}\leqq {z[1][0]},\ {z[2][0]}\leqq {t}\leqq {z[3][0]}".replace(r"\frac", r"\dfrac")    # noqa: E731
    return Problem("積分順序の変更", "基本", f"累次積分 ${tx(P, first)[0]}$ の積分順序を変更したものを選べ.", ch(tx(Q, o), [(tx(z, o)[0], why3(z, o), tx(z, o)[1]) for z in B]), hints=[f"積分領域は ${D(P, u, v)}$. 図をかいてみよう.", f"${v}$ の値を1つ決めて, ${u}$ の範囲を調べる."],
                   solution=[f"積分領域は ${D(P, u, v)}$.", f"これは ${D(Q, v, u)}$ とも表される. よって ${tx(Q, o)[0]}$."], meta=dict(kind="swap", given=tx(P, first)[1]), graph=dreg(P, first))


TRI = [  # 三角形の領域: 言葉, (x が外側の不等式), 誤答
    lambda a, b: (f"3点 $(0,\\ 0),\\ ({a},\\ 0),\\ ({a},\\ {b})$ を頂点とする三角形", ("0", str(a), "0", sl(b, a, "x")), [("0", str(a), sl(b, a, "x"), str(b)), ("0", str(b), "0", sl(a, b, "x")), ("0", str(a), "0", str(b))]),
    lambda a, b: (f"3点 $(0,\\ 0),\\ (0,\\ {b}),\\ ({a},\\ {b})$ を頂点とする三角形", ("0", str(a), sl(b, a, "x"), str(b)), [("0", str(a), "0", sl(b, a, "x")), ("0", str(b), sl(a, b, "x"), str(a)), ("0", str(a), "0", str(b))]),
    lambda a, b: (f"3点 $(0,\\ 0),\\ ({a},\\ 0),\\ (0,\\ {b})$ を頂点とする三角形", ("0", str(a), "0", sl(b, a, "x", b)), [("0", str(a), sl(b, a, "x", b), str(b)), ("0", str(b), "0", sl(a, b, "x", a)), ("0", str(a), "0", str(b))]),
]


def sl(p, q, v, c=None):
    """(p/q)v または c − (p/q)v の (TeX, 値)"""
    r = F(p, q)
    t = co1(r.numerator) + v if r.denominator == 1 else rf"\dfrac{{{r.numerator}}}{{{r.denominator}}}{v}"
    return (t, f"({r})*{v}") if c is None else (f"{c}-{t}", f"{c}-({r})*{v}")


def g_ineq(rng):
    a, b = rng.choice([1, 2, 3, 4]), rng.choice([1, 2, 3, 4])
    if a == b:
        raise Retry
    if rng.random() < 0.25:
        c = rng.choice([1, 2, 3])
        nm, ok = f"放物線 $y=x^2$ と直線 $y={co1(c)}x$ で囲まれた領域", ("0", str(c), ("x^2", "x**2"), (f"{co1(c)}x", f"{c}*x"))
        W = [("0", str(c), ok[3], ok[2]), ("0", str(c * c) if c > 1 else "2", ok[2], ok[3]), ("0", str(c), "0", ok[3])]
    else:
        nm, ok, W = rng.choice(TRI)(a, b)
    t = lambda z: z if isinstance(z, tuple) else (z, z)                                       # noqa: E731
    N = lambda z: tuple(t(q) for q in z)                                                      # noqa: E731
    D = lambda z: (rf"{z[0][0]}\leqq x\leqq {z[1][0]},\ {z[2][0]}\leqq y\leqq {z[3][0]}", ("dydx", z[0][1], z[1][1], z[2][1], z[3][1]))    # noqa: E731
    ok, W = N(ok), [N(z) for z in W]
    return Problem("領域を不等式で表す", "基本", f"{nm}を $D$ とする. $D$ を表す不等式を選べ.", ch(D(ok), [(D(z)[0], "図をかいて, $x$ の値を1つ決めたときの $y$ の範囲を調べよう.", D(z)[1]) for z in W]), hints=["図をかいてみよう.", "$x$ の値を1つ決めて, 縦に見たときの $y$ の範囲を調べる."],
                   solution=[f"図をかくと, $x$ の範囲は ${ok[0][0]}\\leqq x\\leqq {ok[1][0]}$.", f"$x$ を決めたとき, $y$ の範囲は ${ok[2][0]}\\leqq y\\leqq {ok[3][0]}$."], meta=dict(kind="ineq", name=nm), graph=dreg(ok, "dydx"))


SV = [  # 順序を変更すると計算できる累次積分: 問題(o, a, b, lo, hi, f), 変更後, 1変数の積分, 答え, 誤答
    lambda k: (("dydx", "0", "1", "x", "1"), ("dxdy", "0", "1", "0", "y"), (rf"{co1(2 * k)}e^{{y^2}}", f"{2 * k}*exp(y**2)"), rf"{co1(2 * k)}ye^{{y^2}}", "y", (f"{co1(k)}(e-1)", f"{k}*(exp(1)-1)"), [(f"{2 * k}(e-1)", f"{2 * k}*(exp(1)-1)"), (f"{co1(k)}e", f"{k}*exp(1)"), (f"{co1(k)}(e+1)", f"{k}*(exp(1)+1)")]),
    lambda k: (("dxdy", "0", "1", "y", "1"), ("dydx", "0", "1", "0", "x"), (rf"{co1(2 * k)}\cos(x^2)", f"{2 * k}*cos(x**2)"), rf"{co1(2 * k)}x\cos(x^2)", "x", (rf"{co1(k)}\sin 1", f"{k}*sin(1)"), [(rf"{2 * k}\sin 1", f"{2 * k}*sin(1)"), (rf"{co1(k)}(1-\cos 1)", f"{k}*(1-cos(1))"), (rf"{co1(k)}\cos 1", f"{k}*cos(1)")]),
    lambda k: (("dydx", "0", "1", r"\sqrt x", "1"), ("dxdy", "0", "1", "0", "y^2"), (rf"{co1(3 * k)}e^{{y^3}}", f"{3 * k}*exp(y**3)"), rf"{co1(3 * k)}y^2e^{{y^3}}", "y", (f"{co1(k)}(e-1)", f"{k}*(exp(1)-1)"), [(f"{3 * k}(e-1)", f"{3 * k}*(exp(1)-1)"), (f"{co1(k)}e", f"{k}*exp(1)"), (rf"\dfrac{{{3 * k}(e-1)}}{{2}}", f"{3 * k}*(exp(1)-1)/2")]),
    lambda k: (("dydx", "0", r"\pi", "x", r"\pi"), ("dxdy", "0", r"\pi", "0", "y"), (rf"\dfrac{{{co1(k)}\sin y}}{{y}}", f"{k}*sin(y)/y"), rf"{co1(k)}\sin y", "y", (str(2 * k), str(2 * k)), [(str(k), str(k)), ("0", "0"), (rf"{co1(k)}\pi", f"{k}*pi")]),
    lambda k: (("dxdy", "0", "1", r"\sqrt y", "1"), ("dydx", "0", "1", "0", "x^2"), (rf"\dfrac{{{3 * k}}}{{1+x^3}}", f"{3 * k}/(1+x**3)"), rf"\dfrac{{{3 * k}x^2}}{{1+x^3}}", "x", (rf"{co1(k)}\log 2", f"{k}*log(2)"), [(rf"{3 * k}\log 2", f"{3 * k}*log(2)"), (rf"\dfrac{{{k}}}{{3}}\log 2" if k % 3 else rf"{co1(k // 3)}\log 2", f"{k}*log(2)/3"), (str(k), str(k))]),
    lambda k: (("dydx", "0", "1", "x", "1"), ("dxdy", "0", "1", "0", "y"), (rf"\dfrac{{{2 * k}}}{{1+y^2}}", f"{2 * k}/(1+y**2)"), rf"\dfrac{{{2 * k}y}}{{1+y^2}}", "y", (rf"{co1(k)}\log 2", f"{k}*log(2)"), [(rf"{2 * k}\log 2", f"{2 * k}*log(2)"), (rf"\dfrac{{{co1(k)}\pi}}{{2}}", f"{k}*pi/2"), (str(k), str(k))]),
]
PV = {r"\sqrt x": "sqrt(x)", r"\sqrt y": "sqrt(y)", r"\pi": "pi", "x^2": "x**2", "y^2": "y**2"}


def g_sval(rng):
    G, H, (f, fv), one, u, ok, W = rng.choice(SV)(rng.choice([1, 2, 3, 4]))
    p = lambda s: PV.get(s, s)                                                                # noqa: E731
    w = ["順序を変更した後の, 内側の積分の値を確かめよう.", "下端の値を引いたか, 不定積分が正しいか確かめよう.", "順序を変更した後の積分を計算しなおそう."]
    o, a, b, lo, hi = G
    v, s = ("x", "y") if o == "dydx" else ("y", "x")
    gr = region(fnum(p(a)), fnum(p(b)), p(lo) if p(lo) != "pi" else "3.14159265", p(hi) if p(hi) != "pi" else "3.14159265", o == "dxdy")
    return mk("順序を変更して値を求める", "標準", f"累次積分 ${it(f, a, b, lo, hi, o)}$ の値を, 積分順序を変更して求めよ.", ok, list(zip(W, w)), ["このままの順序では, 内側の不定積分を知っている関数で表せないか, 計算が難しい.", f"領域は ${a}\\leqq {v}\\leqq {b},\\ {lo}\\leqq {s}\\leqq {hi}$. 図をかいて, 横と縦を入れかえて見る."],
              [f"順序を変更すると ${it(f, *H[1:], H[0])}$.", f"内側の積分をすると $\\displaystyle\\int_{{{a}}}^{{{b}}}{one}\\,d{u}={ok[0]}$."], meta2(fv, *(p(z) for z in H[1:]), H[0]), gr)


# ------------------------------------------------------------
# 4. 立体の体積
# ------------------------------------------------------------
def g_vbox(rng):
    a, b = rng.choice([1, 2, 3]), rng.choice([1, 2, 3])
    p, q = rng.choice([0, 1, 1, 2]), rng.choice([0, 1, 1, 2])
    s = rng.choice([1, -1])
    if p == q == 0:
        raise Retry
    c = rng.choice([1, 2, 3]) if s > 0 else p * a * a + q * b * b + rng.choice([0, 1, 2])
    P = {k: v for k, v in {(2, 0): s * p, (0, 2): s * q, (0, 0): c}.items() if v}
    v = integ2(P, 0, a, {}, con(b))
    t = ptex(P)
    bad = [(num(c * a * b), "$x^2,\\ y^2$ の項も積分する."), (num(at(P, a, b) * a * b), "高さは一定ではない. 積分して求める."), (num(v + F(2 * p * a ** 3 * b + 2 * q * a * b ** 3, 3)), "$x^2$ の積分は $\\dfrac13x^3$ である."), (num(2 * v), "計算を確かめよう."), (num(v / 2), "計算を確かめよう."), (num(v + 1), "計算を確かめよう.")]
    return mk("四角柱を曲面で切り取った立体", "基本", f"平面 $x=0,\\ x={a},\\ y=0,\\ y={b},\\ z=0$ と曲面 $z={t}$ で囲まれた立体の体積を求めよ.", num(v), bad, [f"底面は $D:\\ {rect(0, a, 0, b)}$.", f"$V={dbl(par_(t))}$ を計算する."], [f"$V={it(par_(t), 0, a, 0, b)}$."] + steps(P, 0, a, {}, con(b), v), meta2(pval(P), 0, a, 0, b), surf(pval(P), (0.0, 3.0), (a / 2, b / 2), (0, float(max(at(P, 0, 0), at(P, a, b))) * 1.08)) | dict(x=[0.0, float(a)], y=[0.0, float(b)], rot=3.7 if s < 0 else 0.55))


def g_vtet(rng):
    a, b, c = rng.choice([1, 2, 3, 4]), rng.choice([1, 2, 3, 4, 6]), rng.choice([2, 3, 4, 6])
    m = a * b // gcd(a, b)
    m = m * c // gcd(m, c)
    if len({a, b, c}) < 2:
        raise Retry
    eq = lin_tex([(m // a, "x"), (m // b, "y"), (m // c, "z")])
    v = F(a * b * c, 6)
    bad = [(num(F(a * b * c, 2)), "三角錐なので, 三角柱の体積の $\\dfrac13$ になる."), (num(F(a * b * c, 3)), "底面は, 長方形ではなく三角形である."), (num(a * b * c), "直方体の体積ではない."), (num(F(m ** 3, 6)) if F(m ** 3, 6) != v else num(v + 1), "それぞれの軸と交わる点を求めよう."), (num(v + 1), "計算を確かめよう."), (num(2 * v), "計算を確かめよう.")]
    P = {(0, 0): c, (1, 0): F(-c, a), (0, 1): F(-c, b)}
    hi = {(0, 0): b, (1, 0): F(-b, a)}
    zt = f"{c}{lin_tex([(F(-c, a), 'x'), (F(-c, b), 'y')])}"
    yt = f"{b}{lin_tex([(F(-b, a), 'x')])}"
    return mk("平面と座標平面で囲まれた三角錐", "基本", f"平面 ${eq}={m}$ と3つの座標平面で囲まれた立体の体積を求めよ.", num(v), bad, [f"$z={zt}$.", f"底面は, $z=0$ とおいた直線と $x$ 軸, $y$ 軸で囲まれた三角形で, $0\\leqq x\\leqq {a},\\ 0\\leqq y\\leqq {yt}$."],
              [f"$V={it(par_(zt), 0, a, 0, yt.replace('dfrac', 'frac'))}$.", f"計算すると $V={tex_fr(v)}$. (底面積 ${tex_fr(F(a * b, 2))}$, 高さ ${c}$ の三角錐の体積と一致する.)"], meta2(pval(P), 0, a, 0, val1(hi)), region(0, a, "0", val1(hi), f=pval(P)))


def g_vcur(rng):
    b = rng.choice([1, 2, 3])
    k = rng.choice(["up", "lo", "lo2"])
    lo, hi = {"up": ({}, {(0, 0): b, (1, 0): -1}), "lo": ({}, {(1, 0): 1}), "lo2": ({(1, 0): 1}, {(0, 0): b})}[k]
    pl = {"up": f"x+y={b}", "lo": f"y=x,\\ x={b}", "lo2": f"y=x,\\ y={b}"}[k]
    P = rng.choice([lambda: {(1, 1): rng.choice([1, 2, 4, 6])}, lambda: {(2, 0): rng.choice([1, 2, 3]), (0, 2): rng.choice([1, 2, 3])}, lambda: {(2, 0): rng.choice([1, 3, 6]), (0, 0): rng.choice([1, 2])}, lambda: {(0, 2): rng.choice([1, 3, 6]), (0, 0): rng.choice([1, 2])}])()
    v = integ2(P, 0, b, lo, hi)
    w = integ2(P, 0, b, {}, con(b))
    W = [(num(w), "底面は, 正方形ではなく三角形である."), (num(w - v) if w != 2 * v else num(w / 4), "底面の三角形がどちら側か, 図で確かめよう."), (num(w / 2) if w != 2 * v else num(w / 3), "正方形の上の体積のちょうど半分になるとは限らない."), (num(2 * v), "計算を確かめよう."), (num(v / 2), "計算を確かめよう."), (num(v + 1), "計算を確かめよう.")]
    t = ptex(P)
    pl = {"up": f"平面 ${pl}$ と3つの座標平面", "lo": f"4つの平面 ${pl},\\ y=0,\\ z=0$ ", "lo2": f"4つの平面 ${pl},\\ x=0,\\ z=0$ "}[k]
    return mk("三角形の上の曲面", "標準", f"曲面 $z={t}$ と{pl}で囲まれた立体の体積を求めよ.", num(v), W, [f"底面は $D:\\ 0\\leqq x\\leqq {b},\\ {ptex(lo) if lo else 0}\\leqq y\\leqq {show1(hi)}$.", f"$V={dbl(par_(t))}$ を計算する."],
              [f"$V={it(par_(t), 0, b, ptex(lo) if lo else 0, show1(hi))}$."] + steps(P, 0, b, lo, hi, v), meta2(pval(P), 0, b, val1(lo), val1(hi)), region(0, b, val1(lo), val1(hi), f=pval(P)))


def g_vbtw(rng):
    a, b = rng.choice([1, 2]), rng.choice([1, 2, 3])
    f = rng.choice([lambda: {(2, 0): -1, (0, 0): a * a + rng.choice([1, 2, 3, 4])}, lambda: {(2, 0): rng.choice([1, 3]), (0, 0): rng.choice([2, 3, 4, 5])}, lambda: {(1, 0): rng.choice([1, 2]), (0, 1): rng.choice([1, 2]), (0, 0): rng.choice([1, 2, 3])}])()
    g = rng.choice([lambda: {(0, 1): 1}, lambda: {(0, 2): -1}, lambda: {(1, 0): -1, (0, 1): -1}, lambda: {(2, 0): -rng.choice([1, 2])}, lambda: {(0, 1): -rng.choice([1, 2])}])()
    d = add(f, g, -1)
    if min(at(d, F(a * i, 4), F(b * j, 4)) for i in range(5) for j in range(5)) < 0 or len(d) < 2:
        raise Retry
    I = lambda P: integ2(P, 0, a, {}, con(b))                                                 # noqa: E731,E741
    v = I(d)
    bad = [(num(I(f)), "下の面までの部分を引く(たす)のを忘れていないか."), (num(I(add(f, g))), "上の面の式から, 下の面の式を引く. 符号に注意しよう."), (num(-v), "体積は正の値である. (上の面)−(下の面) を積分する."), (num(v + 1), "計算を確かめよう."), (num(2 * v), "計算を確かめよう."), (num(v / 2), "計算を確かめよう.")]
    return mk("2つの面にはさまれた立体", "標準", f"$D:\\ {rect(0, a, 0, b)}$ とする. $D$ の上で, 2つの面 $z={ptex(f)}$, $z={ptex(g)}$ にはさまれた立体の体積を求めよ.", num(v), bad, ["$D$ では, どちらの面が上にあるか調べる.", "$V=\\displaystyle\\iint_D\\{(\\text{上の面})-(\\text{下の面})\\}\\,dxdy$."],
              [f"$D$ では $z={ptex(f)}$ が上にある. 差は ${ptex(d)}$."] + steps(d, 0, a, {}, con(b), v), dict(meta2(f"({pval(f)})-({pval(g)})", 0, a, 0, b), pos=True), region(0, a, "0", str(b), f=pval(d)))


REGISTRY_DD = [
    ProblemType("dd_con", "定数関数の2重積分", "基本", g_const),
    ProblemType("dd_set", "体積を表す2重積分", "基本", g_set),
    ProblemType("dd_lin", "2重積分の性質", "標準", g_lin),
    ProblemType("dd_est", "2重積分の値の見積もり", "標準", g_est),
]
REGISTRY_DC = [
    ProblemType("di_rect", "長方形の領域", "基本", g_rect),
    ProblemType("di_prod", "積の形の関数", "基本", g_prod),
    ProblemType("di_dy", "先に y で積分する", "標準", g_dy),
    ProblemType("di_dx", "先に x で積分する", "標準", g_dx),
]
REGISTRY_DO = [
    ProblemType("do_ineq", "領域を不等式で表す", "基本", g_ineq),
    ProblemType("do_swap", "積分順序の変更", "基本", g_swap),
    ProblemType("do_val", "順序を変更して値を求める", "標準", g_sval),
]
REGISTRY_DV = [
    ProblemType("vo_box", "四角柱を曲面で切り取った立体", "基本", g_vbox),
    ProblemType("vo_tet", "平面と座標平面で囲まれた三角錐", "基本", g_vtet),
    ProblemType("vo_cur", "三角形の上の曲面", "標準", g_vcur),
    ProblemType("vo_btw", "2つの面にはさまれた立体", "標準", g_vbtw),
]


def tab_def():
    render("dbldef", REGISTRY_DD, "演習 — 2重積分の定義", IV)


def tab_calc():
    render("dblcalc", REGISTRY_DC, "演習 — 2重積分の計算", IV)


def tab_order():
    render("dblorder", REGISTRY_DO, "演習 — 積分順序の変更", IV)


def tab_volume():
    render("dblvol", REGISTRY_DV, "演習 — 立体の体積", IV)
