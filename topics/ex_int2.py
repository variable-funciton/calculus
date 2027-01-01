"""数学IIA 3章 2節 の演習(1. 置換積分法, 2. 部分積分法, 3. 置換積分法・部分積分法の応用, 4. いろいろな関数の積分)

REGISTRY_SB 基本:累乗の形 / 1次式でない中身 / f'/f / t の範囲　標準:定積分
REGISTRY_PT 基本:指数・三角関数との積 / 対数関数との積　標準:2回の部分積分 / 定積分
REGISTRY_AP 基本:1次式を t とおく　標準:根号 / x = a sin t / e^{ax} sin bx
REGISTRY_VR 基本:割り算 / 部分分数 / 積を和に直す　標準:2乗の因数 / 平方完成 / sin^n x, cos^n x の定積分
積分定数は教科書と同じく省略する。Choice.value は検算用(不定積分は x の式, 定積分は値の式)。graph は worksheet.py。
"""
from fractions import Fraction
from math import e, log, pi, sqrt

from topics.courses import IIA
from topics.ex_core import Problem, ProblemType, Retry, fac, lin_tex, nz, render, tex_fr
from topics.ex_curve import co
from topics.ex_derivative import ex, px
from topics.ex_int1 import INT, agraph, br, ch, cm, fgraph
from topics.ex_invtrig import pi_tex

F = Fraction
CN = "積分定数は省略する."
CHK = "答えを微分して, もとの関数にもどるか確かめる."


def ind(title, level, f, fe, ok, bad, hints, sol, x=(0.3, 2.1), t=1.0, **meta):
    """不定積分の問題(ok, bad は (TeX, x の式) と [((TeX, x の式), 指摘), ...])"""
    return Problem(title, level, rf"不定積分 ${INT(f)}$ を求めよ. {CN}", ch(ok, [(z[0], w, z[1]) for z, w in bad]), hints=hints, solution=sol,
                   meta=dict(kind="ind", f=fe, lo=x[0], hi=x[1]), graph=fgraph(ok[1], fe, x, t))


def defi(title, level, f, fe, lim, ok, bad, hints, sol, st=None, x=None):
    """定積分の問題。lim = (下端の TeX, 上端の TeX, 下端の式, 上端の式)"""
    vals = [float(eval(z[1], dict(PI=pi, E=e, sqrt=sqrt, log=log))) for z in (ok, *(b[0] for b in bad))]
    keep, seen = [], [vals[0]]
    for b, v in zip(bad, vals[1:]):                          # 値が同じ誤答は除く
        if all(abs(v - s) > 1e-9 for s in seen):
            seen.append(v)
            keep.append((b[0][0], b[1], b[0][1]))
    a, b = (float(eval(z, dict(PI=pi, E=e, sqrt=sqrt))) for z in lim[2:])
    return Problem(title, level, st or rf"定積分 ${INT(f, lim[0], lim[1])}$ の値を求めよ.", ch(ok, keep), hints=hints, solution=sol,
                   meta=dict(kind="int", f=fe, a=lim[2], b=lim[3]), graph=agraph(fe, a, b, x))


def sm(c, body, e_):
    """c × body の (TeX, 式)"""
    return cm(c, body), f"({F(c)})*({e_})"


def add(*t):
    """[(係数, TeX, 式), ...] の和の (TeX, 式)"""
    return lin_tex([(F(c), b) for c, b, _ in t]), "+".join(f"({F(c)})*({v})" for c, _, v in t)


def num(v):
    return tex_fr(v), str(F(v))


# ------------------------------------------------------------
# 1. 置換積分法
# ------------------------------------------------------------
def phi(rng):
    """(φ の TeX, 式, φ^n·g の TeX を作る関数, g の式, g = c φ' の c, φ' dx の TeX)"""
    kind, k = rng.choice(["sin", "cos", "exp", "log", "x2", "x2", "x3"]), nz(rng, -3, 5)
    if kind == "sin":
        return kind, r"\sin x", "sin(x)", lambda n: rf"\sin^{n}x\cos x", "cos(x)", F(1), r"\cos x\,dx=dt"
    if kind == "cos":
        return kind, r"\cos x", "cos(x)", lambda n: rf"\cos^{n}x\sin x", "sin(x)", F(-1), r"-\sin x\,dx=dt"
    if kind == "exp":
        k = abs(k)
        return kind, f"e^x+{k}", f"(exp(x)+{k})", lambda n: rf"(e^x+{k})^{n}e^x", "exp(x)", F(1), r"e^x\,dx=dt"
    if kind == "log":
        return kind, r"\log x", "log(x)", lambda n: rf"\dfrac{{(\log x)^{n}}}{{x}}", "1/x", F(1), r"\dfrac1x\,dx=dt"
    p = 2 if kind == "x2" else 3
    u = f"x^{p}{k:+d}"
    return kind, u, f"(x**{p}+({k}))", lambda n: f"{'x' if p == 2 else 'x^2'}({u})^{n}", "x" if p == 2 else "x**2", F(1, p), rf"{p}x{'^2' if p == 3 else ''}\,dx=dt"


def powt(kind, u, n):
    return {"sin": rf"\sin^{n}x", "cos": rf"\cos^{n}x", "log": rf"(\log x)^{n}"}.get(kind, f"({u})^{n}")


def g_spow(rng):
    kind, u, ue, form, ge, c, dt = phi(rng)
    n = rng.randint(2, 6)
    T = lambda k, m: sm(k, powt(kind, u, m), f"{ue}**{m}")   # noqa: E731
    K = c / (n + 1)
    ok = T(K, n + 1)
    bad = [(T(c, n + 1), rf"新しい指数 ${n + 1}$ で割るのを忘れていないか."), (T(-K, n + 1), rf"${dt}$ の符号を確かめよう."), (T(F(1, n + 1), n + 1), rf"${dt}$ から, 係数 ${tex_fr(c)}$ がつく."), (T(K / c / c, n + 1), rf"${dt}$ の係数は, かけるのではなく割る."), (T(c * n, n - 1), "それは $t^n$ を微分したもの. 積分では指数が 1 増える.")]
    if c == -1:
        bad = [bad[1], bad[0], bad[4]]
    x, t = {"x3": ((-1.5, 1.5), 1), "x2": ((-2, 2), 1), "exp": ((-2, 1), 0)}.get(kind, ((0.3, 5), 1))
    return ind("置換積分法(累乗の形)", "基本", form(n), f"{ue}**{n}*({ge})", ok, bad, [f"${u}=t$ とおく.", rf"${dt}$."],
               [rf"${u}=t$ とおくと ${dt}$.", rf"$\displaystyle {lin_tex([(c, INT(f't^{n}').replace(',dx', ',dt'))])}={cm(K, f't^{n + 1}')}={ok[0]}$."], x, t)


def g_sfun(rng):
    k = rng.choice([2, 3, 4, -1, -2, -3])
    kind = rng.choice(["ex2", "ex3", "sx2", "cx2", "rt", "irt", "es", "ec", "sl", "inv"])
    a = rng.randint(1, 6)
    bk = nz(rng, -4, 4)
    ss = f"{bk:+d}"
    R, t = (-2, 2), 0.5
    if kind == "ex2":
        u, f, fe = f"{co(k)}x^2", f"xe^{{{co(k)}x^2}}", f"x*exp({k}*x**2)"
        B, c, dt, R = (f"e^{{{u}}}", f"exp({k}*x**2)"), F(1, 2 * k), rf"{2 * k}x\,dx=dt", (-1.2, 1.2) if k > 0 else (-2, 2)
        W = [(F(1, 2), rf"${dt}$ の係数を確かめよう."), (F(1), rf"${dt}$ から, 係数がつく."), (F(2 * k), "係数は, かけるのではなく割る."), (-c, "符号を確かめよう.")]
    elif kind == "ex3":
        k = rng.choice([1, 2, -1, -2])
        u, f, fe = f"{co(k)}x^3", f"x^2e^{{{co(k)}x^3}}", f"x**2*exp({k}*x**3)"
        B, c, dt, R = (f"e^{{{u}}}", f"exp({k}*x**3)"), F(1, 3 * k), rf"{3 * k}x^2\,dx=dt", (-1.2, 1.2)
        W = [(F(3 * k), "係数は, かけるのではなく割る."), (F(1), rf"${dt}$ から, 係数がつく."), (-c, "符号を確かめよう.")]
    elif kind in ("sx2", "cx2"):
        fn, gn, s = ("sin", "cos", -1) if kind == "sx2" else ("cos", "sin", 1)
        u, f, fe = f"x^2{ss}", rf"x\{fn}(x^2{ss})", f"x*{fn}(x**2+({bk}))"
        B, c, dt = (rf"\{gn}(x^2{ss})", f"{gn}(x**2+({bk}))"), F(s, 2), r"2x\,dx=dt"
        W = [(-c, rf"$\{fn} t$ の不定積分を確かめよう. 符号が違う."), (F(s), rf"${dt}$ から, 係数 $\dfrac12$ がつく."), (F(2 * s), "係数は, かけるのではなく割る.")]
    elif kind == "rt":
        u, f, fe = f"x^2+{a}", rf"x\sqrt{{x^2+{a}}}", f"x*sqrt(x**2+{a})"
        B, c, dt = (rf"\sqrt{{(x^2+{a})^3}}", f"(x**2+{a})**1.5"), F(1, 3), r"2x\,dx=dt"
        W = [(F(2, 3), rf"${dt}$ から, 係数 $\dfrac12$ がつく."), (F(3, 4), r"$\dfrac32$ をかけるのではなく, 割る."), (F(1, 2), r"新しい指数 $\dfrac32$ で割るのを忘れていないか.")]
    elif kind == "irt":
        u, f, fe = f"x^2+{a}", rf"\dfrac{{x}}{{\sqrt{{x^2+{a}}}}}", f"x/sqrt(x**2+{a})"
        B, c, dt = (rf"\sqrt{{x^2+{a}}}", f"sqrt(x**2+{a})"), F(1), r"2x\,dx=dt"
        W = [(F(2), rf"${dt}$ から, 係数 $\dfrac12$ がつく."), (F(1, 2), r"$t^{-\frac12}$ の不定積分は $2t^{\frac12}$."), (F(1, 4), r"$\dfrac12$ をかけるのではなく, 割る.")]
    elif kind in ("es", "ec"):
        h, g, s = ("sin", "cos", 1) if kind == "es" else ("cos", "sin", -1)
        m = rng.choice([1, 2, 3])
        u, f, fe = rf"{co(m)}\{h} x", rf"e^{{{co(m)}\{h} x}}\{g} x", f"exp({m}*{h}(x))*{g}(x)"
        B, c, dt, R = (f"e^{{{u}}}", f"exp({m}*{h}(x))"), F(s, m), rf"{co(s * m)}\{g} x\,dx=dt", (-4, 4)
        W = [(-c, "符号を確かめよう."), (c * m * m if m > 1 else F(2), "係数は, かけるのではなく割る." if m > 1 else "係数を確かめよう."), (F(s) if m > 1 else -F(2), rf"${dt}$ の係数を確かめよう."), (c / 2, "係数を確かめよう.")]
    elif kind == "sl":
        h, g, s = rng.choice([("sin", "cos", -1), ("cos", "sin", 1)])
        u, f, fe, B, c, dt = r"\log x", rf"\dfrac{{\{h}(\log x)}}{{x}}", f"{h}(log(x))/x", (rf"\{g}(\log x)", f"{g}(log(x))"), F(s), r"\dfrac1x\,dx=dt"
        W, R, t = [(-c, rf"$\{h} t$ の不定積分を確かめよう. 符号が違う.")], (0.2, 8), 2
        bad = [(sm(-c, *B), W[0][1]), (sm(F(1), rf"\{h}(\log x)", f"{h}(log(x))"), rf"$\{h} t$ を積分するのを忘れていないか."), (sm(c, rf"\log x\{g}(\log x)", f"log(x)*{g}(log(x))"), r"$\dfrac1x\,dx$ が $dt$ になるので, $\log x$ をかける必要はない.")]
    else:
        m = rng.randint(2, 4)
        u, f, fe = f"x^2+{a}", rf"\dfrac{{x}}{{(x^2+{a})^{m}}}", f"x/(x**2+{a})**{m}"
        dt, c = r"2x\,dx=dt", F(-1, 2 * (m - 1))

        def Q(k_, p):
            k_ = F(k_)
            d = "" if k_.denominator == 1 else str(k_.denominator)
            P = f"(x^2+{a})^{p}" if p > 1 else f"(x^2+{a})" if d else f"x^2+{a}"
            return ("-" if k_ < 0 else "") + rf"\dfrac{{{abs(k_.numerator)}}}{{{d}{P}}}", f"({k_})/(x**2+{a})**{p}"
        ok = Q(c, m - 1)
        bad = [(Q(-c, m - 1), rf"$t^{{-{m}}}$ の不定積分では, 負の数 $-{m - 1}$ で割る."), (Q(2 * c, m - 1), rf"${dt}$ から, 係数 $\dfrac12$ がつく."), (Q(F(-1, 2 * (m + 1)), m + 1), rf"$-{m}$ に 1 を加えると $-{m - 1}$.")]
    if kind != "inv":
        ok = sm(c, *B)
        if kind != "sl":
            bad = [(sm(z, *B), w) for z, w in W]
    return ind("置換積分法(いろいろな形)", "基本", f, fe, ok, bad, [f"${u}=t$ とおく.", rf"${dt}$."], [rf"${u}=t$ とおくと ${dt}$.", rf"$t$ の式に直して積分し, $x$ の式にもどすと ${ok[0]}$."], R, t)


def g_slog(rng):
    kind, k, a = rng.choice(["x2", "quad", "x3", "exp", "sin", "cos", "log"]), rng.choice([1, 2, 3, 4, 5]), rng.randint(1, 6)
    R, t = (-3, 3), 1
    if kind == "x2":
        d, de, nu, ne, c = f"x^2+{a}", f"x**2+{a}", co(k) + "x", f"{k}*x", F(k, 2)
        dd = "2x"
    elif kind == "quad":
        p = rng.choice([2, 4, -2, -4])
        q = p * p // 4 + a
        d, de, c = px([q, p, 1]), f"x**2+({p})*x+{q}", F(k, 2)
        nu, ne, dd = px([F(p * k, 2), k]), f"{k}*(x+({p // 2}))", px([p, 2])
    elif kind == "x3":
        d, de, nu, ne, c, dd, R = f"x^3+{a}", f"x**3+{a}", co(k) + "x^2", f"{k}*x**2", F(k, 3), "3x^2", (-1 + 0.1, 3)
    elif kind == "exp":
        m = rng.choice([2, 3])
        d, de, nu, ne, c, dd = f"e^{{{m}x}}+{a}", f"exp({m}*x)+{a}", f"{co(k)}e^{{{m}x}}", f"{k}*exp({m}*x)", F(k, m), f"{m}e^{{{m}x}}"
    elif kind == "sin":
        a += 1
        d, de, nu, ne, c, dd = rf"\sin x+{a}", f"sin(x)+{a}", rf"{co(k)}\cos x", f"{k}*cos(x)", F(k), r"\cos x"
    elif kind == "cos":
        a += 1
        d, de, nu, ne, c, dd = rf"\cos x+{a}", f"cos(x)+{a}", rf"{co(k)}\sin x", f"{k}*sin(x)", F(-k), r"-\sin x"
    else:
        d, de, c, dd, R, t = rf"\log x+{a}", f"log(x)+{a}", F(k), r"\dfrac1x", (0.5, 6), 2
    if kind == "log":
        f, fe = rf"\dfrac{{{k}}}{{x(\log x+{a})}}", f"{k}/(x*(log(x)+{a}))"
    else:
        f, fe = rf"\dfrac{{{nu}}}{{{d}}}", f"({ne})/({de})"
    L = lambda z: sm(z, rf"\log|{d}|" if kind in ("x3", "log") else rf"\log({d})", f"log(Abs({de}))")              # noqa: E731
    ok = L(c)
    sq = (("-" if c > 0 else "") + rf"\dfrac{{{k}}}{{({d})^2}}", f"{-k if c > 0 else k}/({de})**2")
    bad = [(L(-c), rf"$({d})'={dd}$. 符号を確かめよう."), (L(F(k) if abs(c) != k else 2 * c), rf"$({d})'={dd}$ と分子を比べて, 係数を決めよう."), (sq, "分母を $t$ とおくと $\\dfrac1t$ の積分になる. 微分していないか."), (L(c * 3), "係数を確かめよう.")]
    if kind in ("sin", "log"):
        bad[1] = (L(2 * c), "係数を確かめよう.")
    return ind("f'(x)/f(x) の形の不定積分", "基本", f, fe, ok, bad, ["分子が, 分母の導関数の定数倍になっていないか." if kind != "log" else rf"$\log x+{a}=t$ とおく.", rf"$({d})'={dd}$."],
               [rf"$({d})'={dd}$ なので, $\displaystyle\int\dfrac{{f'(x)}}{{f(x)}}\,dx=\log|f(x)|$ の形.", rf"係数を合わせて ${ok[0]}$." + ("" if kind in ("x3", "log") else " $\\log$ の中はつねに正なので, 絶対値の記号はいらない.")], R, t)


# φ ごとの区間: (下端 TeX, 上端 TeX, 下端の式, 上端の式, α, β)
LIM = {"sin": [("0", r"\frac{\pi}{2}", "0", "PI/2", F(0), F(1)), ("0", r"\frac{\pi}{6}", "0", "PI/6", F(0), F(1, 2)), (r"\frac{\pi}{6}", r"\frac{\pi}{2}", "PI/6", "PI/2", F(1, 2), F(1))],
       "cos": [("0", r"\frac{\pi}{2}", "0", "PI/2", F(1), F(0)), ("0", r"\frac{\pi}{3}", "0", "PI/3", F(1), F(1, 2)), (r"\frac{\pi}{3}", r"\frac{\pi}{2}", "PI/3", "PI/2", F(1, 2), F(0)), ("0", r"\pi", "0", "PI", F(1), F(-1))],
       "log": [("1", "e", "1", "E", F(0), F(1)), ("1", "e^2", "1", "E**2", F(0), F(2)), ("e", "e^2", "E", "E**2", F(1), F(2)), ("e", "e^3", "E", "E**3", F(1), F(3))]}


def sub_def(rng):
    while True:
        kind, u, ue, form, ge, c, dt = phi(rng)
        if kind != "exp":
            break
    if kind in LIM:
        L = rng.choice(LIM[kind])
    else:
        p = 2 if kind == "x2" else 3
        k = int(u[3:])
        a = rng.choice([0, 0, 1, -1])
        b = a + rng.choice([1, 2])
        if abs(a) == abs(b):
            raise Retry
        L = (str(a), str(b), str(a), str(b), F(a ** p + k), F(b ** p + k))
        if max(abs(L[4]), abs(L[5])) > 7:
            raise Retry
    return kind, u, ue, form, ge, c, dt, L


def g_slim(rng):
    kind, u, ue, form, ge, c, dt, L = sub_def(rng)
    n = rng.randint(2, 5)
    al, be = L[4], L[5]
    fx = lambda z: tex_fr(z).replace("dfrac", "frac")        # noqa: E731

    def T(k, p, q, m=n, tx=None):
        """k ∫_p^q t^m dt の (TeX, 値の式)"""
        v = F(k) * (F(q) ** (m + 1) - F(p) ** (m + 1)) / (m + 1)
        return cm(k, rf"\displaystyle\int_{{{fx(p)}}}^{{{fx(q)}}}t^{m}\,dt"), str(v)
    ok = T(c, al, be)
    old = cm(c, rf"\displaystyle\int_{{{L[0]}}}^{{{L[1]}}}t^{n}\,dt")
    P, Q = (f"({z})" for z in L[2:4])
    bad = [((old, f"({c})*(({Q})**{n + 1}-({P})**{n + 1})/{n + 1}"), "積分の範囲も, $t$ の範囲に直す."), (T(1 / c if abs(c) != 1 else -c, al, be), rf"${dt}$ の係数と符号を確かめよう."), (T(1 if abs(c) != 1 else c, al, be, n if abs(c) != 1 else n + 1), rf"${dt}$ から, 係数がつく." if abs(c) != 1 else rf"$t$ の指数は ${n}$ である."), (T(-c, al, be), "符号を確かめよう.")]
    st = rf"${u}=t$ とおくとき, 定積分 ${INT(form(n), L[0], L[1])}$ と等しいものを選べ."
    return defi("定積分の範囲のおきかえ", "基本", form(n), f"{ue}**{n}*({ge})", L[:4], ok, bad, [rf"${dt}$.", rf"$x={L[0].replace('frac', 'dfrac')}$ のときと $x={L[1].replace('frac', 'dfrac')}$ のときの $t$ の値を求める."],
                [rf"${dt}$. $x$ が ${L[0].replace('frac', 'dfrac')}$ から ${L[1].replace('frac', 'dfrac')}$ まで変わるとき, $t$ は ${tex_fr(al)}$ から ${tex_fr(be)}$ まで変わる.", rf"よって ${ok[0]}$."], st)


def g_sdef(rng):
    kind, u, ue, form, ge, c, dt, L = sub_def(rng)
    n = rng.randint(2, 4)
    al, be = L[4], L[5]
    D = be ** (n + 1) - al ** (n + 1)
    v = c * D / (n + 1)
    if v == 0 or v.numerator > 9999:
        raise Retry
    bad = [(-v, "符号を確かめよう. 下端と上端の対応も見直そう."), (D / (n + 1), rf"${dt}$ から, 係数がつく."), (c * D, rf"新しい指数 ${n + 1}$ で割るのを忘れていないか."), (c * be ** (n + 1) / (n + 1), "下端の値を引くのを忘れていないか."), (v * 2, "計算を確かめよう."), (v / 2, "計算を確かめよう.")]
    return defi("定積分の置換積分法", "標準", form(n), f"{ue}**{n}*({ge})", L[:4], num(v), [(num(z), w) for z, w in bad], [rf"${u}=t$ とおくと ${dt}$.", rf"$t$ は ${tex_fr(al)}$ から ${tex_fr(be)}$ まで変わる."],
                [rf"${u}=t$ とおくと ${dt}$, $t$ は ${tex_fr(al)}$ から ${tex_fr(be)}$ まで変わる.", rf"$\displaystyle {cm(c / (n + 1), rf'\Bigl[t^{n + 1}\Bigr]')}_{{{tex_fr(al).replace('dfrac', 'frac')}}}^{{{tex_fr(be).replace('dfrac', 'frac')}}}={tex_fr(v)}$."])


# ------------------------------------------------------------
# 2. 部分積分法
# ------------------------------------------------------------
def step(f, G, df):
    """部分積分法の1行目 f G - ∫ f' G dx"""
    g = br(G) if G.startswith("-") else G
    f = br(f) if "+" in f[1:] or "-" in f else f
    return rf"\displaystyle {f}\cdot {g}-\int {df}\cdot {g}\,dx"


def g_pone(rng):
    kind, k = rng.choice(["e", "s", "c"]), rng.choice([1, 2, 3, 4, -1, -2])
    if kind == "e":
        p, q = rng.choice([1, 1, 2, 3]), rng.choice([0, 0, 1, 2, -1, -3])
        u, E_ = px([q, p]), (f"e^{{{co(k)}x}}", f"exp({k}*x)")
        f, fe = (f"({u})" if q else u) + E_[0], f"({p}*x+({q}))*{E_[1]}"

        def T(a, b):
            return br(px([b, a])) + E_[0] if b else cm(a, "x" + E_[0]), f"(({F(a)})*x+({F(b)}))*{E_[1]}"
        A, B = F(p, k), F(q, k) - F(p, k * k)
        ok = T(A, B)
        bad = [(T(A, F(q, k) + F(p, k * k)), "部分積分法の公式の, 2つ目の項の符号を確かめよう."), (T(A, F(q, k)), r"$\displaystyle\int f'(x)G(x)\,dx$ の項を忘れていないか."), (T(F(p * k), q * k - p * k * k), rf"$e^{{{co(k)}x}}$ の不定積分では ${k}$ で割る."), (T(A, B + 1), "計算を確かめよう."), (T(2 * A, B), "計算を確かめよう.")]
        x, t, G = (-2, 1.2) if k > 0 else (-1, 3), 0.5, cm(F(1, k), E_[0])
        w, st = "整式を微分する方, 指数関数を積分する方に選ぶ.", step(u, G, str(p))
    else:
        k = abs(k)
        h, g, s = ("sin", "cos", -1) if kind == "s" else ("cos", "sin", 1)
        p = rng.choice([1, 1, 2, 3, 4])
        u = f"{co(k)}x"
        f, fe = rf"{co(p)}x\{h} {u}", f"{p}*x*{h}({k}*x)"
        T = lambda a, b: add((a, rf"x\{g} {u}", f"x*{g}({k}*x)"), (b, rf"\{h} {u}", f"{h}({k}*x)"))                  # noqa: E731
        A, B = F(s * p, k), F(p, k * k)
        ok = T(A, B)
        bad = [(T(A, -B), "2つ目の項の符号を確かめよう. もう一度積分するときの符号にも注意."), (T(-A, B), rf"$\{h} {u}$ の不定積分の符号を確かめよう."), (T(-A, -B), rf"$\{h} {u}$ の不定積分の符号を確かめよう.")]
        x, t, G = (-4, 4), 1, cm(F(s, k), rf"\{g} {u}")
        w, st = "整式を微分する方, 三角関数を積分する方に選ぶ.", step(f"{co(p)}x", G, str(p))
    return ind("部分積分法(指数関数・三角関数との積)", "基本", f, fe, ok, bad, [w, rf"積分する方の不定積分は ${G}$."], [w, f"${st}$ を計算して ${ok[0]}$."], x, t)


def xp(n):
    """x^n の TeX(n = -1 は 1/x)"""
    return "x" if n == 1 else f"x^{n}" if n > 0 else r"\dfrac1x" if n == -1 else rf"\dfrac{{1}}{{x^{-n}}}"


def g_plog(rng):
    n, p = rng.choice([-4, -3, -2, 1, 2, 3, 4, 5]), rng.choice([1, 1, 2, 3])
    m = n + 1

    def T(a, b):
        """a x^m log x + b x^m"""
        if m > 0:
            return add((a, xp(m) + r"\log x", f"x**{m}*log(x)"), (b, xp(m), f"x**{m}"))
        q = "" if m == -1 else f"^{-m}"

        def one(c, nu):
            c = F(c)
            d = "" if c.denominator == 1 else str(c.denominator)
            c_ = abs(c.numerator)
            return ("-" if c < 0 else "+") + rf"\dfrac{{{(co(c_) + nu) if nu else c_}}}{{{d}x{q}}}"
        return (one(a, r"\log x") + one(b, "")).lstrip("+"), f"({F(a)})*x**({m})*log(x)+({F(b)})*x**({m})"
    A, B = F(p, m), -F(p, m * m)
    ok = T(A, B)
    bad = [(T(A, -B), "2つ目の項の符号を確かめよう."), (T(A, -A), rf"もう一度積分するときも, ${m}$ で割る." if abs(m) > 1 else "2つ目の項を確かめよう."), (T(p * m, -p), rf"${xp(n)}$ の不定積分では, 新しい指数 ${m}$ で割る." if abs(m) > 1 else "計算を確かめよう."), (T(-A, B), "1つ目の項の符号を確かめよう."), (T(-A, -B), "符号を確かめよう."), (T(A, 2 * B), "計算を確かめよう.")]
    f = (rf"{co(p)}{xp(n)}\log x" if n > 0 else rf"\dfrac{{{co(p)}\log x}}{{x^{-n}}}")
    G = cm(F(p, m), xp(m)) if m > 0 else ("-" + rf"\dfrac{{{F(p, -m).numerator}}}{{{'' if F(p, -m).denominator == 1 else F(p, -m).denominator}x{'' if m == -1 else f'^{-m}'}}}")
    return ind("部分積分法(対数関数との積)", "基本", f, f"{p}*x**({n})*log(x)", ok, bad, [r"$\log x$ を微分する方に選ぶ. $(\log x)'=\dfrac1x$.", rf"積分する方の不定積分は ${G}$."],
               [rf"$\log x$ を微分する方, 残りを積分する方に選ぶ. 積分する方の不定積分は ${G}$.", f"${step(r'\log x', G, r'\dfrac1x')}$ を計算して ${ok[0]}$."], (0.3, 3), 1.5)


def g_ptwo(rng):
    kind, k, p = rng.choice(["e", "e", "s", "c"]), rng.choice([1, 2, 3]), rng.choice([1, 1, 2, 3, -1])
    if kind == "e":
        k = rng.choice([1, 2, -1, -2, 3])
        E_ = (f"e^{{{co(k)}x}}", f"exp({k}*x)")
        f, fe = f"{co(p)}x^2{E_[0]}", f"{p}*x**2*{E_[1]}"

        def T(b, c):
            """(p/k)(x² + b x + c) e^{kx}"""
            q, P = F(p, k), px([F(c), F(b), 1])
            return cm(q, br(P)) + E_[0], f"({q})*(x**2+({F(b)})*x+({F(c)}))*{E_[1]}"
        b, c = F(-2, k), F(2, k * k)
        ok = T(b, c)
        bad = [(T(-b, c), "$x$ の項の符号を確かめよう."), (T(b, -c), "定数項の符号を確かめよう. 部分積分法を2回使う."), (T(b, 0), "2回目の部分積分の最後の項を忘れていないか."), (T(b, c / 2), "$(x^2)'=2x$ の係数を確かめよう.")]
        x, t, G = ((-2.5, 1) if k > 0 else (-1, 4)), 0.5, cm(F(1, k), E_[0])
    else:
        h, g, s = ("sin", "cos", -1) if kind == "s" else ("cos", "sin", 1)
        u = f"{co(k)}x"
        f, fe = rf"{co(p)}x^2\{h} {u}", f"{p}*x**2*{h}({k}*x)"

        def T(a, b, c):
            return add((a, rf"x^2\{g} {u}", f"x**2*{g}({k}*x)"), (b, rf"x\{h} {u}", f"x*{h}({k}*x)"), (c, rf"\{g} {u}", f"{g}({k}*x)"))
        A, B, C = F(s * p, k), F(2 * p, k * k), F(-2 * s * p, k ** 3)
        ok = T(A, B, C)
        bad = [(T(A, B, -C), "最後の項の符号を確かめよう. 部分積分法を2回使う."), (T(A, -B, C), "2つ目の項の符号を確かめよう."), (T(-A, B, C), rf"$\{h} {u}$ の不定積分の符号を確かめよう.")]
        x, t, G = (-4, 4), 1, cm(F(s, k), rf"\{g} {u}")
    return ind("部分積分法を2回使う不定積分", "標準", f, fe, ok, bad, ["$x^2$ を微分する方に選び, 部分積分法を2回使う.", "1回目の計算で $x$ の1次の積分が残る. 符号と係数に注意して, もう一度使う."], [f"1回目: ${step(f'{co(p)}x^2', G, f'{2 * p}x')}$.", f"残った積分にもう一度部分積分法を使うと, 全体は ${ok[0]}$."], x, t)


def g_pdef(rng):
    kind, p = rng.choice(["e", "s", "c", "l", "l"]), rng.randint(1, 4)
    if kind == "e":
        k = rng.choice([1, 2, 3, -1, -2])
        a, b = p * (F(1, k) - F(1, k * k)), F(p, k * k)
        Et = f"e^{{{k}}}" if k != 1 else "e"

        def T(a, b):
            if k < 0:
                a = F(a)
                d = "" if a.denominator == 1 else a.denominator
                q = ("-" if a < 0 else "+") + rf"\dfrac{{{abs(a.numerator)}}}{{{d}e{'' if k == -1 else f'^{-k}'}}}" if a else ""
                return tex_fr(b) + q, f"({a})*E**({k})+({F(b)})"
            return lin_tex([(a, Et)], b), f"({F(a)})*E**({k})+({F(b)})"
        ok = T(a, b)
        bad = [(T(a, -b), r"下端の値は $0$ ではない. $e^0=1$ の符号に注意."), (T(F(p, k) + F(p, k * k), -b), "部分積分法の公式の, 2つ目の項の符号を確かめよう."), (T(a, 0) if a else T(p, 0), "下端の値を忘れていないか. $e^0=1$ である."), (T(F(p, k), b), "計算を確かめよう."), (T(F(p, k), 0), "2つ目の項を忘れていないか.")]
        f, fe, lim = f"{co(p)}xe^{{{co(k)}x}}", f"{p}*x*exp({k}*x)", ("0", "1", "0", "1")
        an = br(px([-F(p, k * k), F(p, k)])) + f"e^{{{co(k)}x}}"
    elif kind in ("s", "c"):
        k = rng.randint(1, 3)
        u = f"{co(k)}x"

        def T(a, b):
            """aπ + b"""
            s = pi_tex(a) if a else ""
            return (s + (("+" if b > 0 and s else "") + tex_fr(b) if b else "")) or "0", f"({F(a)})*PI+({F(b)})"
        if kind == "s" and rng.random() < 0.5:
            f, fe, lim = rf"{co(p)}x\sin {u}", f"{p}*x*sin({k}*x)", ("0", pi_tex(F(1, k)).replace("dfrac", "frac"), "0", f"PI/{k}")
            z = F(p, k * k)
            ok, bad = T(z, 0), [(T(-z, 0), r"$\cos\pi=-1$ である. 符号を確かめよう."), (T(F(p, k), 0) if k > 1 else T(2 * z, 0), "計算を確かめよう. $x$ の係数で割るところは2か所ある."), (T(z, -z), "2つ目の項の値を確かめよう."), (T(z, z), "2つ目の項の値を確かめよう."), (T(0, 2 * z), "$\\Bigl[f(x)G(x)\\Bigr]$ の部分を確かめよう.")]
        elif kind == "s":
            f, fe, lim = rf"{co(p)}x\sin {u}", f"{p}*x*sin({k}*x)", ("0", pi_tex(F(1, 2 * k)).replace("dfrac", "frac"), "0", f"PI/{2 * k}")
            z = F(p, k * k)
            ok, bad = T(0, z), [(T(0, -z), "符号を確かめよう."), (T(z / 2, z), r"$\cos\dfrac{\pi}{2}=0$ である."), (T(z / 2, 0), r"$\cos\dfrac{\pi}{2}=0$ である."), (T(0, F(p, k)), "$x$ の係数で割るところは2か所ある.")]
        else:
            f, fe, lim = rf"{co(p)}x\cos {u}", f"{p}*x*cos({k}*x)", ("0", pi_tex(F(1, 2 * k)).replace("dfrac", "frac"), "0", f"PI/{2 * k}")
            z = F(p, k * k)
            ok, bad = T(z / 2, -z), [(T(z / 2, z), r"2つ目の項の符号を確かめよう. $\cos 0=1$ である."), (T(z / 2, 0), r"下端の値は $0$ ではない. $\cos 0=1$ である."), (T(-z / 2, z), "符号を確かめよう."), (T(0, -z), r"$\sin\dfrac{\pi}{2}=1$ である.")]
        h, g, s = ("sin", "cos", -1) if kind == "s" else ("cos", "sin", 1)
        an = add((F(s * p, k), rf"x\{g} {u}", ""), (F(p, k * k), rf"\{h} {u}", ""))[0]
    else:
        n = rng.randint(1, 4)
        m = n + 1
        a, b = F(p, m) - F(p, m * m), F(p, m * m)
        T = lambda a, b: (lin_tex([(F(a), f"e^{m}")], F(b)), f"({F(a)})*E**{m}+({F(b)})")                           # noqa: E731
        ok = T(a, b)
        bad = [(T(a, -b), r"$-\Bigl[\ \Bigr]$ の下端の値の符号を確かめよう."), (T(F(p, m) + F(p, m * m), -b), "2つ目の項の符号を確かめよう."), (T(a, 0), "下端の値を忘れていないか."), (T(F(p, m), 0), "2つ目の項を忘れていないか.")]
        f, fe, lim = rf"{co(p)}{xp(n)}\log x", f"{p}*x**{n}*log(x)", ("1", "e", "1", "E")
        an = add((F(p, m), xp(m) + r"\log x", ""), (-F(p, m * m), xp(m), ""))[0]
    w = r"$\log x$ を微分する方に選ぶ. $\log 1=0$, $\log e=1$." if kind == "l" else "$x$ を微分する方に選ぶ."
    return defi("定積分の部分積分法", "標準", f, fe, lim, ok, bad, [w, rf"不定積分の1つは ${an}$."], [rf"部分積分法から, 不定積分の1つは ${an}$.", rf"上端と下端の値を代入して ${ok[0]}$."])


# ------------------------------------------------------------
# 3. 置換積分法・部分積分法の応用
# ------------------------------------------------------------
def g_alin(rng):
    a, b, n = rng.choice([1, 1, 2, 3, 1]), nz(rng, -5, 5), rng.randint(3, 7)
    u, U = px([b, a]), f"({a}*x+({b}))"
    f, fe = f"x({u})^{n}", f"x*{U}**{n}"
    T = lambda p, q: add((p, f"({u})^{n + 2}", f"{U}**{n + 2}"), (q, f"({u})^{n + 1}", f"{U}**{n + 1}"))             # noqa: E731
    A, B = F(1, a * a * (n + 2)), F(-b, a * a * (n + 1))
    ok = T(A, B)
    sx = lin_tex([(1, "t")], -b) if a == 1 else rf"\dfrac{{{lin_tex([(1, 't')], -b)}}}{{{a}}}"
    bad = [(T(A, -B), rf"$x={sx}$ である. 符号を確かめよう."), (T(A * (n + 2), B * (n + 1)), "新しい指数で割るのを忘れていないか."), ((cm(F(1, 2 * a * (n + 1)), f"x^2({u})^{n + 1}"), f"x**2*{U}**{n + 1}/{2 * a * (n + 1)}"), "積の不定積分は, 不定積分の積ではない."), (T(A * a, B * a), rf"$dx=\dfrac{{1}}{{{a}}}\,dt$ のほかに, $x={sx}$ の分母にも ${a}$ がある.")]
    x0 = float(-F(b, a))
    R = (x0 - 1.2, x0 + 1.2)
    return ind("1次式を t とおく置換", "基本", f, fe, ok, bad, [f"${u}=t$ とおく.", rf"$x={sx}$, $dx={'dt' if a == 1 else rf'\dfrac{{1}}{{{a}}}\,dt'}$."],
               [rf"${u}=t$ とおくと $x={sx}$.", rf"$t$ の整式に直して積分し, $x$ の式にもどすと ${ok[0]}$."], R, x0 + 0.7)


def g_aroot(rng):
    b, kind = nz(rng, -6, 6), rng.choice(["m", "d", "d", "q"])
    u, U = px([b, 1]), f"(x+({b}))"
    S = {m: (rf"\sqrt{{({u})^{m}}}" if m > 1 else rf"\sqrt{{{u}}}", f"{U}**({m}/2)") for m in (1, 3, 5)}
    if kind == "m":
        f, fe, c = rf"x\sqrt{{{u}}}", f"x*sqrt{U}", {5: F(2, 5), 3: F(-2 * b, 3)}
        mid = lin_tex([(1, r"t^{\frac32}"), (-b, r"t^{\frac12}")])
    elif kind == "d":
        f, fe, c = rf"\dfrac{{x}}{{\sqrt{{{u}}}}}", f"x/sqrt{U}", {3: F(2, 3), 1: F(-2 * b)}
        mid = lin_tex([(1, r"t^{\frac12}"), (-b, r"t^{-\frac12}")])
    else:
        b = rng.choice([1, -1, 2, -2])
        u, U = px([b, 1]), f"(x+({b}))"
        S = {m: (rf"\sqrt{{({u})^{m}}}" if m > 1 else rf"\sqrt{{{u}}}", f"{U}**({m}/2)") for m in (1, 3, 5)}
        f, fe, c = rf"\dfrac{{x^2}}{{\sqrt{{{u}}}}}", f"x**2/sqrt{U}", {5: F(2, 5), 3: F(-4 * b, 3), 1: F(2 * b * b)}
        mid = lin_tex([(1, r"t^{\frac32}"), (-2 * b, r"t^{\frac12}"), (b * b, r"t^{-\frac12}")])
    T = lambda d: add(*[(v, *S[m]) for m, v in d.items()])   # noqa: E731
    ms = list(c)
    ok = T(c)
    bad = [(T({**c, ms[1]: -c[ms[1]]}), rf"$x={lin_tex([(1, 't')], -b)}$ である. 符号を確かめよう."), (T({m: v * F(m * m, 4) for m, v in c.items()}), "新しい指数をかけるのではなく, 割る."), (T({m: v * F(m, 2) for m, v in c.items()}), "新しい指数で割るのを忘れていないか.")]
    return ind("根号をふくむ置換", "標準", f, fe, ok, bad, [f"${u}=t$ とおく. $x={lin_tex([(1, 't')], -b)}$.", f"$t$ の式に直すと ${mid}$."], [rf"${u}=t$ とおくと, $\displaystyle\int\left({mid}\right)dt$.", rf"積分して $x$ の式にもどすと ${ok[0]}$."], (-b + 0.05, -b + 6), -b + 2)


TH = {F(1, 6): (F(1, 2), F(1, 4), r"\sqrt3"), F(1, 4): (None, F(1, 2), ""), F(1, 3): (None, F(1, 4), r"\sqrt3"), F(1, 2): (F(1), F(0), "")}   # θ/π → (sinθ, sinθcosθ の係数, 根号)


def circ(a, th, p=F(1, 2), q=F(1, 2)):
    """a²(pθ + q sinθcosθ) の (TeX, 式)"""
    _, c, r = TH[th]
    A, B = a * a * p * th, a * a * q * c
    t = pi_tex(A)
    if B:
        n = abs(B.numerator)
        s = (("" if n == 1 and r else str(n)) + r)
        t += ("+" if B > 0 else "-") + (s if B.denominator == 1 else rf"\dfrac{{{s}}}{{{B.denominator}}}")
    return t, f"({A})*PI+({B})*{'sqrt(3)' if r else '1'}"


def upper(h, th):
    """a = 2h のときの a sinθ の (TeX, 式)"""
    r = {F(1, 6): 1, F(1, 4): 2, F(1, 3): 3, F(1, 2): 4}[th]
    return (str(2 * h), str(2 * h)) if r == 4 else (str(h), str(h)) if r == 1 else (co(h) + rf"\sqrt{r}", f"{h}*sqrt({r})")


def g_circ(rng):
    h, th = rng.randint(1, 4), rng.choice([F(1, 6), F(1, 4), F(1, 3), F(1, 6), F(1, 3), F(1, 2)])
    a = 2 * h
    B, Be = upper(h, th)
    f, fe = rf"\sqrt{{{a * a}-x^2}}", f"sqrt({a * a}-x**2)"
    ok = circ(a, th)
    sw = {F(1, 6): F(1, 3), F(1, 3): F(1, 6), F(1, 4): F(1, 3), F(1, 2): F(1, 4)}[th]
    bad = [(circ(a, th, F(1, 2), 0) if th != F(1, 2) else circ(a, th, 1, 0), r"$\cos 2t$ の項の積分を忘れていないか." if th != F(1, 2) else r"$\cos^2t=\dfrac{1+\cos 2t}{2}$ の $\dfrac12$ を忘れていないか."), (circ(a, th, F(1, 2), F(-1, 2)) if th != F(1, 2) else circ(a, th, F(1, 4)), r"$\cos^2t=\dfrac{1+\cos 2t}{2}$ である. 符号と係数を確かめよう."), (circ(a, sw), rf"$x={B}$ のときの $t$ の値を確かめよう."), (circ(a, th, 1, 1), r"$\cos^2t=\dfrac{1+\cos 2t}{2}$ の $\dfrac12$ を忘れていないか.")]
    return defi("x = a sin t とおく定積分", "標準", f, fe, ("0", B, "0", Be), ok, bad, [rf"$x={a}\sin t$ とおくと $dx={a}\cos t\,dt$.", rf"$x={B}$ のとき $t={pi_tex(th)}$. $\cos^2t=\dfrac{{1+\cos 2t}}{{2}}$ を使う."],
                [rf"$x={a}\sin t$ とおくと, $t$ は $0$ から ${pi_tex(th)}$ まで変わる.", rf"$\displaystyle {a * a}\int_0^{{{pi_tex(th).replace('dfrac', 'frac')}}}\cos^2t\,dt={a * a // 2}\left[t+\dfrac12\sin 2t\right]_0^{{{pi_tex(th).replace('dfrac', 'frac')}}}={ok[0]}$."], x=(-a * 1.05, a * 1.05))


def g_aexp(rng):
    a, b = rng.choice([1, 2, 3, -1, -2, 4]), rng.randint(1, 5)
    if abs(a) == b and rng.random() < 0.5:
        raise Retry
    s = rng.random() < 0.5
    D = a * a + b * b
    Et, Ee = f"e^{{{co(a)}x}}", f"exp({a}*x)"
    S, C_ = (rf"\sin {co(b)}x", f"sin({b}*x)"), (rf"\cos {co(b)}x", f"cos({b}*x)")
    one, two = (S, C_) if s else (C_, S)
    T = lambda p, q, d=D: (rf"\dfrac{{{Et}}}{{{d}}}" + f"({lin_tex([(p, one[0]), (q, two[0])])})", f"{Ee}/{d}*(({p})*{one[1]}+({q})*{two[1]})")   # noqa: E731
    q = -b if s else b
    ok = T(a, q)
    bad = [(T(a, -q), "2つ目の項の符号を確かめよう. 微分して確かめるとよい."), (T(b, -a if s else a), rf"$a={a}$, $b={b}$ の使い方を確かめよう."), (T(-a, q), "1つ目の項の符号を確かめよう."), (T(a, q, D + 1), "分母は $a^2+b^2$ である.")]
    nm = "sin" if s else "cos"
    return ind("指数関数と三角関数の積の不定積分", "標準", rf"{Et}{one[0]}", f"{Ee}*{one[1]}", ok, bad, [rf"部分積分法を2回使うか, $\displaystyle\int e^{{ax}}\{nm} bx\,dx$ の公式を使う.", CHK],
               [rf"公式で $a={a}$, $b={b}$ とすると $a^2+b^2={D}$.", rf"${ok[0]}$."], ((-2, 1.5) if a > 0 else (-1.5, 3)), 0.5)


# ------------------------------------------------------------
# 4. いろいろな関数の積分
# ------------------------------------------------------------
def L_(r):
    """log|x - r|"""
    return (r"\log|x|" if r == 0 else rf"\log|{px([-r, 1])}|"), f"log(Abs(x-({r})))"


def g_vdiv(rng):
    r, p, R = nz(rng, -4, 4), rng.randint(-5, 5), nz(rng, -6, 6)
    c = [R - p * r, p - r, 1]                                # (x - r)(x + p) + R
    if c[1] == 0 and c[0] == 0:
        raise Retry
    d = px([-r, 1])
    f, fe = rf"\dfrac{{{px(c)}}}{{{d}}}", f"({ex(c)})/(x-({r}))"
    l, le = L_(r)
    T = lambda u, v: add((F(1, 2), "x^2", "x**2"), (u, "x", "x"), (v, l, le))                                       # noqa: E731
    ok = T(p, R)
    q = px([p, 1]) + ("-" if R < 0 else "+") + rf"\dfrac{{{abs(R)}}}{{{d}}}"
    bad = [(T(p, -R), "割り算の余りの符号を確かめよう."), (T(p - 2 * r if p != 2 * r else p + 1, R), "割り算の商を確かめよう."), (T(p, c[0] if c[0] not in (R, 0, -R) else R + 1), rf"余りは, 分子に $x={r}$ を代入した値と等しい."), (T(-p if p else 2, R), "割り算の商を確かめよう.")]
    return ind("割り算をして積分する", "基本", f, fe, ok, bad, ["分子の次数が分母の次数以上なので, 割り算をする.", f"${f}={q}$."], [f"${f}={q}$.", f"項ごとに積分して ${ok[0]}$."], (max(r, 0) + 0.3, max(r, 0) + 5), max(r, 0) + 2)


def g_vpf(rng):
    r, s = rng.sample(range(-4, 6), 2)
    A, B = nz(rng, -4, 4), nz(rng, -4, 4)
    N = [-(A * s + B * r), A + B]
    if N == [0, 0] or A == B:
        raise Retry
    d = (fac(s) + fac(r)) if s == 0 else fac(r) + fac(s)
    f, fe = rf"\dfrac{{{px(N)}}}{{{d}}}", f"({ex(N)})/((x-({r}))*(x-({s})))"
    lr, ls = L_(r), L_(s)
    T = lambda u, v: add((u, *lr), (v, *ls))                 # noqa: E731
    ok = T(A, B)
    fr = lambda k, z: ("-" if k < 0 else "+") + rf"\dfrac{{{abs(k)}}}{{{px([-z, 1])}}}"                              # noqa: E731
    mid = (fr(A, r) + fr(B, s)).lstrip("+")
    bad = [(T(B, A), "2つの分数の分子が逆になっていないか."), (T(A, -B), "分子の値の符号を確かめよう."), (T(-A, B), "分子の値の符号を確かめよう."), (T(A + 1 if A != -1 else 1, B), "分子の値を確かめよう."), (T(-A, -B), "分子の値の符号を確かめよう.")]
    m = max(r, s)
    return ind("部分分数に分解して積分する", "基本", f, fe, ok, bad, [rf"$\dfrac{{a}}{{{px([-r, 1])}}}+\dfrac{{b}}{{{px([-s, 1])}}}$ の形に直す.", rf"分母をはらって, $x={r}$, $x={s}$ を代入する."], [rf"${f}={mid}$.", rf"項ごとに積分して ${ok[0]}$."], (m + 0.3, m + 5), m + 2)


def g_vpf2(rng):
    r, A, B, C = nz(rng, -3, 3), rng.choice([-3, -2, -1, 1, 2, 3, 0]), nz(rng, -4, 4), nz(rng, -3, 3)
    N = [-B * r, B - A * r, A + C]
    d = f"x^2{fac(r)}"
    f, fe = rf"\dfrac{{{px(N)}}}{{{d}}}", f"({ex(N)})/(x**2*(x-({r})))"
    lr, l0 = L_(r), L_(0)
    X = (r"\dfrac1x", "1/x")

    def T(a, b, c):
        s = lin_tex([(a, l0[0])]) if a else ""
        t = ("-" if b < 0 else "+") + rf"\dfrac{{{abs(b)}}}{{x}}"
        w = lin_tex([(1, "@"), (c, lr[0])])[1:]
        return (s + w + t).lstrip("+"), f"({a})*{l0[1]}+({b})*{X[1]}+({c})*{lr[1]}"
    ok = T(A, -B, C)
    fr = lambda k, z: (("-" if k < 0 else "+") + rf"\dfrac{{{abs(k)}}}{{{z}}}") if k else ""                         # noqa: E731
    mid = (fr(A, "x") + fr(B, "x^2") + fr(C, px([-r, 1]))).lstrip("+")
    bad = [(T(A, B, C), r"$\dfrac{1}{x^2}$ の不定積分は $-\dfrac1x$. 符号を確かめよう."), (T(C, -B, A) if A and A != C else T(A, -B, -C), "分子の値を確かめよう."), (T(-A if A else 1, -B, C), "分子の値の符号を確かめよう."), (T(A, -B, 2 * C), "分子の値を確かめよう.")]
    m = max(r, 0)
    return ind("分母に2乗の因数がある分数関数", "標準", f, fe, ok, bad, [rf"$\dfrac{{a}}{{x}}+\dfrac{{b}}{{x^2}}+\dfrac{{c}}{{{px([-r, 1])}}}$ の形に直す.", f"${f}={mid}$."], [f"${f}={mid}$.", f"項ごとに積分して ${ok[0]}$."], (m + 0.4, m + 5), m + 2)


def g_vsq(rng):
    c, h = nz(rng, -3, 3), rng.randint(1, 3)
    u = px([-c, 1])
    if rng.random() < 0.55:
        th = rng.choice([F(1, 6), F(1, 3), F(1, 2)])
        a = 2 * h
        r = {F(1, 6): str(h), F(1, 2): str(a)}.get(th)
        if r is None:
            up, ue = f"{c}+{co(h)}" + r"\sqrt3", f"{c}+{h}*sqrt(3)"
        else:
            up = ue = str(c + int(r))
        q = [a * a - c * c, 2 * c, -1]
        f, fe = rf"\sqrt{{{(str(q[0]) + lin_tex([(1, '@'), (2 * c, 'x'), (-1, 'x^2')])[1:]) if q[0] else lin_tex([(2 * c, 'x'), (-1, 'x^2')])}}}", f"sqrt({q[0]}+({2 * c})*x-x**2)"
        ok = circ(a, th)
        bad = [(circ(a, th, F(1, 2), 0) if th != F(1, 2) else circ(a, th, 1, 0), r"$\sqrt{a^2-t^2}$ の積分の公式を確かめよう."), (circ(a, th, F(1, 2), F(-1, 2)) if th != F(1, 2) else circ(a, th, F(1, 4)), r"$\sqrt{a^2-t^2}$ の積分の公式を確かめよう."), (circ(a, th, 1, 1), r"公式の $\dfrac12$ を忘れていないか."), (circ(a, F(1, 4)), r"$\sin^{-1}$ の値を確かめよう.")]
        sq = rf"{a * a}-({u})^2"
        # 図は半円の全体
        gx = (c - a * 1.05, c + a * 1.05)
        s2 = rf"$t$ は $0$ から ${up.replace(f'{c}+', '') if th == F(1, 3) else r}$ まで変わる. $\dfrac12\left(t\sqrt{{{a * a}-t^2}}+{a * a}\sin^{{-1}}\dfrac{{t}}{{{a}}}\right)$ に代入して ${ok[0]}$."
    else:
        a = h + 1
        th = rng.choice([F(1, 4), F(1, 3)])
        up, ue = (str(c + a), str(c + a)) if th == F(1, 4) else (f"{c}+{a}" + r"\sqrt3", f"{c}+{a}*sqrt(3)")
        q = [c * c + a * a, -2 * c, 1]
        f, fe = rf"\dfrac{{1}}{{{px(q)}}}", f"1/(x**2+({-2 * c})*x+{q[0]})"
        P = lambda z: (pi_tex(z), f"PI*({F(z)})")            # noqa: E731
        ok = P(th / a)
        bad = [(P(th), rf"公式 $\displaystyle\int\dfrac{{dt}}{{t^2+a^2}}=\dfrac1a\tan^{{-1}}\dfrac ta$ の $\dfrac1a$ を忘れていないか."), (P((F(1, 3) if th == F(1, 4) else F(1, 6)) / a), r"$\tan^{-1}$ の値を確かめよう."), (P(th / a ** 2), rf"かける係数は $\dfrac{{1}}{{{a}}}$.")]
        sq, gx = rf"({u})^2+{a * a}", None
        s2 = rf"$t$ は $0$ から ${str(a) if th == F(1, 4) else str(a) + r'\sqrt3'}$ まで変わる. $\dfrac{{1}}{{{a}}}\tan^{{-1}}\dfrac{{t}}{{{a}}}$ に代入して ${ok[0]}$."
    return defi("平方完成を使う定積分", "標準", f, fe, (str(c), up, str(c), ue), ok, bad, ["2次式を平方完成する.", rf"${sq}$ となるので, ${u}=t$ とおく."], [rf"2次式は ${sq}$. ${u}=t$ とおく.", s2], x=gx)


def g_vprod(rng):
    m, n = rng.sample(range(1, 7), 2)
    kind = rng.choice(["sc", "cc", "ss"])
    p, d = m + n, m - n
    sn = lambda k, h: (rf"\{h} {co(k)}x", f"{h}({k}*x)")     # noqa: E731
    if kind == "sc":
        f, fe = rf"\sin {co(m)}x\cos {co(n)}x", f"sin({m}*x)*cos({n}*x)"
        mid = rf"\dfrac12(\sin {p}x{'+' if d > 0 else '-'}\sin {co(abs(d))}x)"
        A, B, g = F(-1, 2 * p), F(-1, 2 * d), "cos"
    else:
        f, fe = (rf"\cos {co(m)}x\cos {co(n)}x", f"cos({m}*x)*cos({n}*x)") if kind == "cc" else (rf"\sin {co(m)}x\sin {co(n)}x", f"sin({m}*x)*sin({n}*x)")
        mid = rf"\dfrac12(\cos {p}x+\cos {co(abs(d))}x)" if kind == "cc" else rf"-\dfrac12(\cos {p}x-\cos {co(abs(d))}x)"
        A, B, g = F(1 if kind == "cc" else -1, 2 * p), F(1, 2 * abs(d)), "sin"
    T = lambda a, b: add((a, *sn(p, g)), (b, *sn(abs(d), g)))                                                        # noqa: E731
    ok = T(A, B)
    bad = [(T(A, -B), "積を和に直す公式の符号を確かめよう."), (T(-A, -B), "三角関数の不定積分の符号を確かめよう." if kind != "ss" else "積を和に直す公式の符号を確かめよう."), (T(2 * A, 2 * B), r"積を和に直す公式の $\dfrac12$ を忘れていないか."), (T(A * p * p, B * d * d), "$x$ の係数をかけるのではなく, 割る.")]
    return ind("積を和に直して積分する", "基本", f, fe, ok, bad, ["三角関数の積を和に直す公式を使う.", f"${f}={mid}$."], [f"${f}={mid}$.", f"積分して ${ok[0]}$."], (-3, 3), 1)


def W(n):
    """∫_0^{π/2} sin^n x dx の (有理数, π がつくか)"""
    v, k = (F(1, 2) if n % 2 == 0 else F(1)), n
    while k > 1:
        v, k = v * F(k - 1, k), k - 2
    return v, n % 2 == 0


def g_vwal(rng):
    kind, n = rng.choice(["s", "c", "c2", "s2", "m"]), rng.randint(3, 8)
    Z = lambda v, q: ((pi_tex(v), f"PI*({F(v)})") if q else num(v))                                                  # noqa: E731
    half = ("0", r"\frac{\pi}{2}", "0", "PI/2")
    v, q = W(n)
    mul, h0 = 1, r"$\displaystyle I_n=\int_0^{\frac{\pi}{2}}\sin^nx\,dx$ について $I_n=\dfrac{n-1}{n}I_{n-2}$, $I_0=\dfrac{\pi}{2}$, $I_1=1$."
    if kind == "s":
        f, fe, lim, h = rf"\sin^{n}x", f"sin(x)**{n}", half, f"$n={n}$ は{'偶数' if q else '奇数'}."
    elif kind == "c":
        f, fe, lim, h = rf"\cos^{n}x", f"cos(x)**{n}", half, r"$\cos^nx$ の定積分は, $\sin^nx$ の定積分と同じ値."
    elif kind == "c2":
        f, fe, lim, h, mul = rf"\cos^{n}x", f"cos(x)**{n}", (r"-\frac{\pi}{2}", r"\frac{\pi}{2}", "-PI/2", "PI/2"), rf"$\cos^{n}x$ は偶関数なので, $0$ からの定積分の 2 倍.", 2
    elif kind == "s2":
        f, fe, lim, h, mul = rf"\sin^{n}x", f"sin(x)**{n}", ("0", r"\pi", "0", "PI"), r"$\sin(\pi-x)=\sin x$ なので, グラフは直線 $x=\dfrac{\pi}{2}$ について対称.", 2
    else:
        n = rng.randint(2, 5)
        v, q = W(n)
        v = v - W(n + 2)[0]
        a, b = rng.choice([("sin", "cos"), ("cos", "sin")])
        f, fe, lim, h = rf"\{a}^{n}x\{b}^2x", f"{a}(x)**{n}*{b}(x)**2", half, rf"$\{b}^2x=1-\{a}^2x$ を使って, $I_{n}-I_{n + 2}$ の形に直す."
    v *= mul
    ok = Z(v, q)
    if mul == 2:
        bad = [(Z(v / 2, q), "区間全体の面積は, $0$ から $\\dfrac{\\pi}{2}$ までの 2 倍である.")]
    elif kind == "m":
        bad = [(Z(W(n)[0] + W(n + 2)[0], q), rf"$I_{n}-I_{n + 2}$ である. 符号を確かめよう."), (Z(W(n + 2)[0], q), rf"$I_{n}$ から $I_{n + 2}$ を引く.")]
    else:
        bad = [(Z(v * F(n + 1, n + 2), q), rf"はじめの分数は $\dfrac{{{n - 1}}}{{{n}}}$ である.")]
    bad += [(Z(v if not q else 2 * v, not q), r"$n$ が偶数のときだけ $\dfrac{\pi}{2}$ がつく."), (Z(v * F(n, n - 1), q), rf"はじめの分数 $\dfrac{{{n - 1}}}{{{n}}}$ を忘れていないか."), (Z(2 * v, q), r"$I_0=\dfrac{\pi}{2}$, $I_1=1$ である." if q else "計算を確かめよう.")]
    t = W(n)
    ch_ = r"\cdot".join([rf"\dfrac{{{k - 1}}}{{{k}}}" for k in range(n, 1, -2)] + ([r"\dfrac{\pi}{2}"] if t[1] else []))
    s1 = rf"$I_{n}={ch_}" + ("" if ch_ == Z(*t)[0] else f"={Z(*t)[0]}") + "$."
    s2 = {1: f"よって ${ok[0]}$.", 2: f"2 倍して ${ok[0]}$."}[mul] if kind != "m" else rf"$I_{n + 2}=\dfrac{{{n + 1}}}{{{n + 2}}}I_{n}={Z(*W(n + 2))[0]}$ なので, $I_{n}-I_{n + 2}={ok[0]}$."
    return defi("sin, cos の累乗の定積分", "標準", f, fe, lim, ok, bad, [h0, h], [h, s1, s2])


REGISTRY_SB = [
    ProblemType("sb_pow", "累乗の形", "基本", g_spow),
    ProblemType("sb_fun", "いろいろな形", "基本", g_sfun),
    ProblemType("sb_log", "f'(x)/f(x) の形", "基本", g_slog),
    ProblemType("sb_lim", "定積分の範囲のおきかえ", "基本", g_slim),
    ProblemType("sb_def", "定積分", "標準", g_sdef),
]
REGISTRY_PT = [
    ProblemType("pt_one", "指数関数・三角関数との積", "基本", g_pone),
    ProblemType("pt_log", "対数関数との積", "基本", g_plog),
    ProblemType("pt_two", "2回の部分積分", "標準", g_ptwo),
    ProblemType("pt_def", "定積分", "標準", g_pdef),
]
REGISTRY_AP = [
    ProblemType("ap_lin", "1次式を t とおく", "基本", g_alin),
    ProblemType("ap_root", "根号をふくむ置換", "標準", g_aroot),
    ProblemType("ap_circ", "x = a sin t とおく定積分", "標準", g_circ),
    ProblemType("ap_exp", "指数関数と三角関数の積", "標準", g_aexp),
]
REGISTRY_VR = [
    ProblemType("vr_div", "割り算", "基本", g_vdiv),
    ProblemType("vr_pf", "部分分数分解", "基本", g_vpf),
    ProblemType("vr_prod", "積を和に直す", "基本", g_vprod),
    ProblemType("vr_pf2", "分母に2乗の因数", "標準", g_vpf2),
    ProblemType("vr_sq", "平方完成", "標準", g_vsq),
    ProblemType("vr_wal", "sin, cos の累乗の定積分", "標準", g_vwal),
]


def tab_subst():
    render("subst", REGISTRY_SB, "演習 — 置換積分法", IIA)


def tab_parts():
    render("parts", REGISTRY_PT, "演習 — 部分積分法", IIA)


def tab_applied():
    render("intapplied", REGISTRY_AP, "演習 — 置換積分法・部分積分法の応用", IIA)


def tab_various():
    render("intvarious", REGISTRY_VR, "演習 — いろいろな関数の積分", IIA)
