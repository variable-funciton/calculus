"""数学IIA 4章 1節 の演習(1. 図形の面積, 2. 曲線の長さ, 3. 立体の体積)

REGISTRY_AR 基本:放物線と直線 / 2つの放物線 / 2曲線と2直線　標準:大小が入れかわる / 3次曲線と直線 / 接線
REGISTRY_LN 基本:長さを表す定積分 / 1次式の根号　標準:カテナリー / 2乗の形になる曲線 / 円弧
REGISTRY_VL 基本:切り口の面積 / 回転体　標準:三角関数などの回転体 / 底面が円の立体 / 2曲線の間の回転体
Choice.value は検算用の値の式(Python で読める形)。graph は worksheet.py。
"""
from fractions import Fraction
from math import cos, e, exp, log, pi, sin, sqrt

from topics.courses import IIA
from topics.ex_core import Problem, ProblemType, Retry, lin_tex, nz, render, tex_fr
from topics.ex_curve import co
from topics.ex_derivative import ex, pv, px
from topics.ex_int1 import INT, agraph, br, ch, integ, prim
from topics.ex_int2 import num
from topics.ex_invtrig import pi_tex

F = Fraction
ENV = dict(sqrt=sqrt, sin=sin, cos=cos, log=log, exp=exp, PI=pi, E=e)


def fl(s):
    return float(eval(str(s), dict(ENV)))


def prob(title, level, st, ok, bad, hints, sol, meta, graph):
    """ok, bad は (TeX, 値の式) と [((TeX, 値の式), 指摘), ...]。値が同じ誤答は除く"""
    keep, seen = [], [fl(ok[1])]
    for z, w in bad:
        v = fl(z[1])
        if all(abs(v - s) > 1e-9 for s in seen):
            seen.append(v)
            keep.append((z[0], w, z[1]))
    return Problem(title, level, st, ch(ok, keep), hints=hints, solution=sol, meta=meta, graph=graph)


def de(t):
    """「~ で」(数式で終わるときだけ空白を入れる)"""
    return t + (" で" if t.endswith("$") else "で")


def pin(v):
    """有理数 × π"""
    return pi_tex(v), f"PI*({F(v)})"


def sub(f, g):
    n = max(len(f), len(g))
    return [(f[i] if i < len(f) else 0) - (g[i] if i < len(g) else 0) for i in range(n)]


def between(f, g, a, b, **k):
    m = (b - a) * 0.25
    return dict(kind="between", e=f, e2=g, a=float(a), b=float(b), x=[float(a - m), float(b + m)], **k)


# ------------------------------------------------------------
# 1. 図形の面積
# ------------------------------------------------------------
def enclosed(rng, k):
    """2曲線の差 k(x-p)(x-q) の (p, q, 係数)"""
    p, q = sorted(rng.sample(range(-3, 5), 2))
    if q - p > 5:
        raise Retry
    D = [k * p * q, -k * (p + q), k]                         # f - g
    return p, q, D


def g_apl(rng):
    s = rng.choice([1, 1, -1, 2, -2])
    p, q, D = enclosed(rng, s)
    m, n = rng.randint(-3, 3), rng.randint(-4, 4)
    f, g = [D[0] + n, D[1] + m, D[2]], [n, m]
    if g == [0, 0]:
        raise Retry
    v = F(abs(s) * (q - p) ** 3, 6)
    up, lo = (g, f) if s > 0 else (f, g)
    T = sub(up, lo)
    bad = [(num(-v), "面積は正の値. 上の曲線から下の曲線を引く."), (num(abs(integ(f, p, q))), "放物線と $x$ 軸の間ではなく, 放物線と直線の間の面積を求める."), (num(2 * v), "計算を確かめよう."), (num(F((q - p) ** 3, 6)), rf"$x^2$ の係数 ${s}$ を忘れていないか."), (num(v / 2), "計算を確かめよう."), (num(v + 1), "計算を確かめよう.")]
    return prob("放物線と直線で囲まれた図形の面積", "基本", rf"放物線 $y={px(f)}$ と直線 $y={px(g)}$ で囲まれた図形の面積を求めよ.", num(v), bad, [rf"共有点の $x$ 座標は $x={p},\ {q}$.", f"この間では{'直線' if s > 0 else '放物線'}が上にある."],
                [rf"共有点の $x$ 座標は $x={p},\ {q}$. この間では{'直線' if s > 0 else '放物線'}が上にあるので, 面積は ${INT(br(px(T)), p, q)}$.", rf"$\left[{px(prim(T))}\right]_{{{p}}}^{{{q}}}={tex_fr(v)}$."], dict(kind="area2", f=ex(f), g=ex(g), r=[p, q]), between(ex(f), ex(g), p, q))


def g_app(rng):
    a, b = rng.choice([(1, -1), (2, 1), (1, -2), (3, 1), (-1, 1), (1, 2), (2, -1)])
    s = a - b
    p, q, D = enclosed(rng, s)
    h = [rng.randint(-3, 3), rng.randint(-3, 3), b]
    f = [D[0] + h[0], D[1] + h[1], a]
    v = F(abs(s) * (q - p) ** 3, 6)
    up, lo = (h, f) if s > 0 else (f, h)
    T = sub(up, lo)
    bad = [(num(-v), "面積は正の値. 上の曲線から下の曲線を引く."), (num(F(abs(a) * (q - p) ** 3, 6)), "2つの曲線の差を積分する. $x^2$ の係数も引き算する."), (num(2 * v), "計算を確かめよう."), (num(v / 2), "計算を確かめよう."), (num(abs(integ(f, p, q) + integ(h, p, q))), "2つの式をたすのではなく, 差をとる."), (num(v + 1), "計算を確かめよう.")]
    w = px(up)
    return prob("2つの放物線で囲まれた図形の面積", "基本", rf"2つの放物線 $y={px(f)}$, $y={px(h)}$ で囲まれた図形の面積を求めよ.", num(v), bad, [rf"共有点の $x$ 座標は $x={p},\ {q}$.", rf"この間では $y={w}$ が上にある."],
                [rf"共有点の $x$ 座標は $x={p},\ {q}$. この間では $y={w}$ が上にあるので, 面積は ${INT(br(px(T)), p, q)}$.", rf"$\left[{px(prim(T))}\right]_{{{p}}}^{{{q}}}={tex_fr(v)}$."], dict(kind="area2", f=ex(f), g=ex(h), r=[p, q]), between(ex(f), ex(h), p, q))


def g_ast(rng):
    kind = rng.choice(["ee", "el", "xl", "sq", "poly", "poly"])
    if kind == "ee":
        n = rng.randint(2, 5)
        f, g, fe, ge, a, b, A, B, Be = "e^x", "e^{-x}", "exp(x)", "exp(-(x))", 0, log(n), "0", rf"\log {n}", f"log({n})"
        v, an = F(n) + F(1, n) - 2, "e^x+e^{-x}"
        bad = [(num(F(n) - F(1, n)), "$e^{-x}$ の不定積分は $-e^{-x}$. 符号を確かめよう."), (num(F(n) + F(1, n)), "下端の値を引くのを忘れていないか."), (num(F(n) - 1), "$e^{-x}$ の部分を引くのを忘れていないか."), (num(v + 1), "計算を確かめよう.")]
        ok = num(v)
    elif kind == "el":
        b, c = rng.randint(1, 2), rng.choice([0, 1, -1])     # e^x ≧ x + 1 ≧ x + c
        f, g, fe, ge, a, A, B, Be = "e^x", px([c, 1]), "exp(x)", f"x+({c})", 0, "0", str(b), str(b)
        r = F(b * b, 2) + c * b
        an, E_ = lin_tex([(1, "e^x"), (F(-1, 2), "x^2"), (-c, "x")]), "e" if b == 1 else f"e^{b}"
        T = lambda z: (lin_tex([(1, E_)], F(z)), f"E**{b}+({F(z)})")                                                # noqa: E731
        ok = T(-1 - r)
        bad = [(T(-r), "$e^0=1$ である. 下端の値を忘れていないか."), (T(-1 + r), "直線の部分は引く."), (T(-1), "直線の部分を引くのを忘れていないか."), (T(1 - r), "下端の値の符号を確かめよう."), (T(-2 - r), "計算を確かめよう.")]
    elif kind == "xl":
        k, n = rng.randint(1, 3), rng.choice([2, 3, 4])
        f, g, fe, ge, a, b, A, B, Be = px([k, k]), rf"\dfrac{{{k}}}{{x}}", f"{k}*x+{k}", f"{k}/x", 1, n, "1", str(n), str(n)
        r = F(k * (n * n - 1), 2) + k * (n - 1)
        an = lin_tex([(F(k, 2), "x^2"), (k, "x"), (-k, r"\log x")])
        T = lambda z, c: (tex_fr(z) + lin_tex([(1, "@"), (c, rf"\log {n}")])[1:], f"({F(z)})+({c})*log({n})")      # noqa: E731
        ok = T(r, -k)
        bad = [(T(r, k), "下にある曲線の部分は引く."), (T(r + k, -k), "下端の値を確かめよう."), (T(F(k * n * n, 2) + k * n, -k), "下端の値を引くのを忘れていないか."), (T(r - k * n, -k), "計算を確かめよう.")]
    elif kind == "sq":
        n = rng.choice([4, 9])
        r = int(sqrt(n))
        f, g, fe, ge, a, b, A, B, Be = r"\sqrt x", "-x", "sqrt(x)", "-(x)", 0, n, "0", str(n), str(n)
        v, an = F(2 * r ** 3, 3) + F(n * n, 2), r"\dfrac23x\sqrt x+\dfrac12x^2"
        ok = num(v)
        bad = [(num(abs(F(2 * r ** 3, 3) - F(n * n, 2))), "$\\sqrt x-(-x)=\\sqrt x+x$ である."), (num(F(3 * r ** 3, 2) + F(n * n, 2)), r"$\sqrt x$ の不定積分は $\dfrac23x\sqrt x$."), (num(F(2 * r ** 3, 3)), "$x$ 軸より下の部分も含まれる."), (num(v + 1), "計算を確かめよう.")]
    else:
        fc, gc = [rng.randint(1, 5), rng.randint(-2, 2), 1], [rng.randint(-5, 0), rng.randint(-2, 2)]
        a, b = rng.randint(-2, 0), rng.randint(1, 3)
        D = sub(fc, gc)
        if D[1] ** 2 - 4 * D[0] * D[2] >= 0 or gc == [0, 0]:
            raise Retry
        f, g, fe, ge, A, B, Be = px(fc), px(gc), ex(fc), ex(gc), str(a), str(b), str(b)
        v, an = integ(D, a, b), px(prim(D))
        ok = num(v)
        bad = [(num(-v), "上の曲線から下の曲線を引く. 面積は正の値である."), (num(abs(integ(fc, a, b) + integ(gc, a, b))), "2つの式をたすのではなく, 差をとる."), (num(abs(integ(fc, a, b))), "$x$ 軸との間ではなく, 2つの曲線の間の面積を求める."), (num(v + 1), "計算を確かめよう."), (num(v + 2), "計算を確かめよう.")]
    edge = {"ee": rf"直線 $x={B}$", "el": rf"$y$ 軸, 直線 $x={B}$", "sq": rf"直線 $x={B}$"}.get(kind, rf"2直線 $x={A}$, $x={B}$")
    cv = lambda t, lin: ("直線" if lin else "曲線") + f" $y={t}$"                                                     # noqa: E731
    st = cv(f, kind == "xl") + ", " + cv(g, kind in ("el", "sq", "poly")) + f", {de(edge)}囲まれた図形の面積を求めよ."
    return prob("2曲線の間の面積", "基本", st, ok, bad, [rf"この範囲では $y={f}$ が上にある.", rf"(上)−(下) の不定積分の1つは ${an}$."], [rf"この範囲では $y={f}$ が上にある. (上)−(下) を積分する.", rf"$\left[{an}\right]_{{{A}}}^{{{B}}}={ok[0]}$."],
                dict(kind="area2", f=fe, g=ge, r=[A, Be]), between(fe, ge, a, b) if kind not in ("xl", "sq") else {**between(fe, ge, a, b), "x": [0.3 if kind == "xl" else 0, b * 1.15]})


def g_acr(rng):
    """a ≦ x ≦ b の途中の1点 c で大小が入れかわる"""
    s, p, c = rng.choice([1, -1]), rng.randint(-3, 0), rng.randint(1, 3)
    a = rng.randint(max(p, c - 3), c - 1)
    b = c + rng.randint(1, 2)
    D = [s * p * c, -s * (p + c), s]
    gc = [rng.randint(-3, 3), rng.randint(-2, 2)]
    fc = [D[0] + gc[0], D[1] + gc[1], s]
    if gc == [0, 0]:
        raise Retry
    u, w = abs(integ(D, a, c)), abs(integ(D, c, b))
    v = u + w
    bad = [(num(abs(u - w)), rf"$x={c}$ で上下が入れかわるので, 区間を分けて計算する."), (num(u), rf"$x={c}$ より右の部分も含まれる."), (num(w), rf"$x={c}$ より左の部分も含まれる."), (num(2 * v), "計算を確かめよう."), (num(v + 1), "計算を確かめよう.")]
    n1, n2 = ("直線", "放物線") if s > 0 else ("放物線", "直線")
    return prob("大小が入れかわる2曲線の間の面積", "標準", rf"放物線 $y={px(fc)}$, 直線 $y={px(gc)}$ と2直線 $x={a}$, $x={b}$ で囲まれた図形の面積(2つの部分の面積の和)を求めよ.", num(v), bad, [rf"放物線と直線は, この範囲では $x={c}$ で交わる.", rf"$x={c}$ で区間を分けて, それぞれ (上)−(下) を積分する."],
                [rf"区間 ${a}\leqq x\leqq {c}$ では{n1}, ${c}\leqq x\leqq {b}$ では{n2}が上にある.", rf"それぞれの面積は ${tex_fr(u)}$, ${tex_fr(w)}$. 合わせて ${tex_fr(v)}$."], dict(kind="area2", f=ex(fc), g=ex(gc), r=[a, c, b]), between(ex(fc), ex(gc), a, b))


def g_acu(rng):
    s, c = rng.choice([1, 1, -1]), rng.randint(-1, 1)
    r = [c - rng.randint(1, 3), c, c + rng.randint(1, 3)]
    D = [-s * r[0] * r[1] * r[2], s * (r[0] * r[1] + r[1] * r[2] + r[0] * r[2]), -s * sum(r), s]
    g = [rng.randint(-2, 2), nz(rng, -3, 3)]
    f = [D[0] + g[0], D[1] + g[1], D[2], D[3]]
    A, B = abs(integ(D, r[0], r[1])), abs(integ(D, r[1], r[2]))
    v = A + B
    bad = [(num(abs(A - B)), "上下が入れかわるところで区間を分けよう."), (num(A), "囲まれた図形は2つある."), (num(B), "囲まれた図形は2つある."), (num(2 * v), "計算を確かめよう."), (num(v + 1), "計算を確かめよう.")]
    return prob("3次曲線と直線で囲まれた図形の面積", "標準", rf"曲線 $y={px(f)}$ と直線 $y={px(g)}$ で囲まれた2つの図形の面積の和を求めよ.", num(v), bad, [rf"共有点の $x$ 座標は $x={r[0]},\ {r[1]},\ {r[2]}$.", rf"差は ${px(D)}$. 符号は $x={r[1]}$ で変わる."],
                [rf"共有点の $x$ 座標は $x={r[0]},\ {r[1]},\ {r[2]}$. 差 ${px(D)}$ の不定積分の1つは ${px(prim(D))}$.", rf"2つの図形の面積は ${tex_fr(A)}$, ${tex_fr(B)}$. 合わせて ${tex_fr(v)}$."], dict(kind="area2", f=ex(f), g=ex(g), r=r), between(ex(f), ex(g), r[0], r[2]))


def g_atn(rng):
    k, p, h = rng.choice([1, 1, 2, -1]), nz(rng, -3, 3), [rng.randint(-3, 3), rng.randint(-3, 3)]
    f = [*h, k]
    m = 2 * k * p + h[1]
    g = [pv(f, p) - m * p, m]
    q = 0 if rng.random() < 0.6 else p + rng.choice([-3, -2, 2, 3])
    v = F(abs(k) * abs(p - q) ** 3, 3)
    a, b = sorted((p, q))
    wall = "$y$ 軸" if q == 0 else f"直線 $x={q}$"
    D = sub(f, g) if k > 0 else sub(g, f)
    bad = [(num(v / 2), "放物線と直線で囲まれた図形の公式とは違う. (上)−(下) を積分しよう."), (num(3 * v), r"$\left\{\dfrac13(x-p)^3\right\}'=(x-p)^2$ である."), (num(-v), "面積は正の値である."), (num(v * 2), "計算を確かめよう."), (num(v + 1), "計算を確かめよう.")]
    sq = f"(x{-p:+d})^2"
    dd = (co(abs(k)) + sq)
    return prob("曲線と接線で囲まれた図形の面積", "標準", rf"放物線 $y={px(f)}$ と, この放物線上の $x={p}$ の点における接線, および {de(wall)}囲まれた図形の面積を求めよ.", num(v), bad, [rf"接線は $y={px(g)}$.", rf"(上)−(下) は ${px(D)}={dd}$."],
                [rf"接線は $y={px(g)}$. (上)−(下) は ${dd}$.", rf"${INT(dd, a, b)}={tex_fr(v)}$."], dict(kind="area2", f=ex(f), g=ex(g), r=[a, b]), between(ex(f), ex(g), a, b))


# ------------------------------------------------------------
# 2. 曲線の長さ
# ------------------------------------------------------------
def poly_graph(f, a, b, n=3):
    return dict(kind="polyline", e=f, a=float(a), b=float(b), n=n)


def g_lfm(rng):
    kind = rng.choice(["p", "s", "c", "e", "l", "q"])
    k = rng.randint(2, 4)
    a, b, A, B = 0, 1, "0", "1"
    if kind == "p":
        n = rng.choice([2, 3])
        f, fe, d, s = f"{co(k)}x^{n}", f"{k}*x**{n}", f"{k * n}x{'^2' if n == 3 else ''}", f"{(k * n) ** 2}x^{2 * (n - 1)}"
        de = f"{k * n}*x**{n - 1}"
        b = rng.randint(1, 3)
        B = str(b)
    elif kind in ("s", "c"):
        h, g, sg = ("sin", "cos", "") if kind == "s" else ("cos", "sin", "-")
        f, fe, d, s, de = rf"\{h} {k}x", f"{h}({k}*x)", rf"{sg}{k}\{g} {k}x", rf"{k * k}\{g}^2{k}x", f"{sg}{k}*{g}({k}*x)"
        b, B = pi, r"\pi"
    elif kind == "e":
        f, fe, d, s, de = f"e^{{{k}x}}", f"exp({k}*x)", f"{k}e^{{{k}x}}", f"{k * k}e^{{{2 * k}x}}", f"{k}*exp({k}*x)"
    elif kind == "l":
        f, fe, d, s, de = rf"{k}\log x", f"{k}*log(x)", rf"\dfrac{{{k}}}{{x}}", rf"\dfrac{{{k * k}}}{{x^2}}", f"{k}/x"
        a, b, A = 1, k + 1, "1"
        B = str(b)
    else:
        m = nz(rng, -5, 5)
        f, fe, d, de = px([0, m, 1]), f"x**2+({m})*x", px([m, 2]), f"(2*x+({m}))"
        s, b = f"({d})^2", rng.randint(1, 3)
        B = str(b)
    T = lambda t, v: (INT(t, A, B), f"Q(lambda x: {v}, {a}, {b})")                                                  # noqa: E731
    sq = T(rf"\sqrt{{1+{s}}}", f"sqrt(1+({de})**2)")
    dd = br(d) if d.startswith("-") else d
    bad = [(T(rf"\sqrt{{1+{dd}}}", f"abs(1+({de}))**0.5"), "$y'$ を2乗するのを忘れていないか."), (T(br(f"1+{s}"), f"1+({de})**2"), "根号を忘れていないか."), (T(rf"\sqrt{{1+\left({f}\right)^2}}", f"sqrt(1+({fe})**2)"), "$y$ ではなく $y'$ を2乗する."), (T(rf"\sqrt{{{s}}}", f"abs({de})"), "根号の中の $1$ を忘れていないか.")]
    if kind in ("s", "c", "q"):
        bad = bad[1:]                                        # 根号の中が負になる式は使わない
    pr = prob("曲線の長さを表す定積分", "基本", rf"曲線 $y={f}$ $({A}\leqq x\leqq {B})$ の長さを表す定積分を選べ.", (sq[0], qval(sq[1])), [((z[0], qval(z[1])), w) for z, w in bad], [r"$\displaystyle l=\int_a^b\sqrt{1+(y')^2}\,dx$.", f"$y'={d}$."],
              [f"$y'={d}$, $(y')^2={s}$.", f"よって ${sq[0]}$."], dict(kind="len", f=fe, a=str(a), b=str(b), tol=1e-5), poly_graph(fe, a, b))
    return pr


def qval(s):
    """"Q(lambda x: 式, a, b)" をシンプソンの公式で計算した値の文字列"""
    def Q(f, a, b, n=2000):
        h = (b - a) / n
        return h / 3 * sum((1 if i in (0, n) else 4 if i % 2 else 2) * f(a + i * h) for i in range(n + 1))
    return repr(eval(s, dict(ENV, Q=Q, abs=abs)))


def g_lpw(rng):
    c = rng.choice([1, 1, 2, 3])                             # y = (2/3)c √(x^3) → y' = c√x
    if c == 1:
        r, s = sorted(rng.sample(range(1, 5), 2))
        a, b = r * r - 1, s * s - 1                          # 1 + x = 1 … r², s²
    else:
        r, s, a = 1, None, 0
        for t in range(2, 12):
            if (t * t - 1) % (c * c) == 0:
                s, b = t, (t * t - 1) // (c * c)
                break
    v = F(2, 3 * c * c) * (s ** 3 - r ** 3)
    f = lin_tex([(F(2 * c, 3), r"\sqrt{x^3}")])
    d, q = co(c) + r"\sqrt x", px([1, c * c])
    bad = [(num(F(3, 2 * c * c) * (s ** 3 - r ** 3)), r"$\sqrt t$ の不定積分は $\dfrac23t\sqrt t$."), (num(F(2, 3) * (s ** 3 - r ** 3) if c > 1 else F(s ** 3 - r ** 3)), f"$x$ の係数 ${c * c}$ で割るのを忘れていないか." if c > 1 else r"$\dfrac23$ を忘れていないか."), (num(F(2 * s ** 3, 3 * c * c)), "下端の値を引くのを忘れていないか."), (num(F(2, 3 * c * c) * (s - r)), r"$\sqrt{t^3}$ に代入する."), (num(v + 1), "計算を確かめよう.")]
    return prob("曲線の長さ(根号の中が1次式)", "基本", rf"曲線 $y={f}$ $({a}\leqq x\leqq {b})$ の長さを求めよ.", num(v), bad, [f"$y'={d}$.", rf"長さは ${INT(rf'\sqrt{{{q}}}', a, b)}$."], [rf"$y'={d}$ なので, 長さは ${INT(rf'\sqrt{{{q}}}', a, b)}$.", rf"$\left[{lin_tex([(F(2, 3 * c * c), rf'\sqrt{{({q})^3}}')])}\right]_{{{a}}}^{{{b}}}={tex_fr(v)}$."],
                dict(kind="len", f=f"({F(2 * c, 3)})*x**1.5", a=str(a), b=str(b)), poly_graph(f"({F(2 * c, 3)})*x**1.5", a, b, 2))


def g_lca(rng):
    k = rng.choice([1, 1, 2, 3])
    u = f"{co(k)}x"
    f = rf"\dfrac{{e^{{{u}}}+e^{{-{u}}}}}{{{2 * k}}}"
    fe = f"(exp({k}*x)+exp(-({k}*x)))/{2 * k}"
    yp = rf"y'=\dfrac{{e^{{{u}}}-e^{{-{u}}}}}{{2}}"
    F_ = rf"\dfrac{{e^{{{u}}}-e^{{-{u}}}}}{{{2 * k}}}"
    if rng.random() < 0.5:
        n = rng.randint(2, 6)
        B = rf"\log {n}" if k == 1 else rf"\dfrac{{1}}{{{k}}}\log {n}"
        A, a, be = "0", "0", f"log({n})/{k}"
        v = (F(n) - F(1, n)) / (2 * k)
        ok = num(v)
        bad = [(num((F(n) + F(1, n)) / (2 * k)), "$e^{-x}$ の不定積分は $-e^{-x}$. 符号を確かめよう."), (num((F(n) + F(1, n)) / (2 * k) - F(1, k)), "根号をはずした式を確かめよう. $y'$ を積分していないか."), (num(2 * v), "分母の $2$ を忘れていないか."), (num(v * k) if k > 1 else num(v + 1), rf"${k}$ で割るのを忘れていないか." if k > 1 else "計算を確かめよう."), (num(v / 2), "計算を確かめよう.")]
    else:
        c = rng.randint(1, 2)
        A, B, a, be, m = f"-{c}", str(c), f"-{c}", str(c), k * c

        def T(p, q, d):
            """(p e^m + q e^{-m})/d"""
            g = 2 if p % 2 == 0 and q % 2 == 0 and d % 2 == 0 else 1
            p, q, d = p // g, q // g, d // g
            E_ = "e" if m == 1 else f"e^{m}"
            t = lin_tex([(p, E_), (q, f"e^{{-{m}}}")])
            return (t if d == 1 else rf"\dfrac{{1}}{{{d}}}\left({t}\right)"), f"(({p})*E**{m}+({q})*E**(-{m}))/{d}"
        ok = T(2, -2, 2 * k)
        bad = [(T(2, 2, 2 * k), "$e^{-x}$ の不定積分は $-e^{-x}$. 符号を確かめよう."), (T(1, -1, 2 * k), "$0$ から上端までの長さの 2 倍である."), (T(4, -4, 2 * k), "分母の $2$ を忘れていないか."), (T(2, -2, 2) if k > 1 else T(3, -3, 2), "計算を確かめよう.")]
    return prob("カテナリーの長さ", "標準", rf"曲線 $y={f}$ $\left({A}\leqq x\leqq {B}\right)$ の長さを求めよ.", ok, bad, [rf"${yp}$.", rf"$1+(y')^2=\left(\dfrac{{e^{{{u}}}+e^{{-{u}}}}}{{2}}\right)^2$."],
                [rf"${yp}$ なので $1+(y')^2=\left(\dfrac{{e^{{{u}}}+e^{{-{u}}}}}{{2}}\right)^2$.", rf"$\left[{F_}\right]_{{{A.replace('dfrac', 'frac')}}}^{{{B.replace('dfrac', 'frac')}}}={ok[0]}$."], dict(kind="len", f=fe, a=a, b=be), poly_graph(fe, fl(a), fl(be)))


def g_lsq(rng):
    k = rng.choice([1, 2, 1, 3])
    a = rng.randint(1, 2)
    b = a + rng.randint(1, 2)
    if rng.random() < 0.55:                                  # y' = kx - 1/(4kx)
        f, fe = lin_tex([(F(k, 2), "x^2"), (F(-1, 4 * k), r"\log x")]), f"{F(k, 2)}*x**2-log(x)/{4 * k}"
        d1, d2 = f"{co(k)}x", rf"\dfrac{{1}}{{{4 * k}x}}"
        P, q, r = F(k * (b * b - a * a), 2), F(1, 4 * k), F(b, a)
        lg = rf"\log {r}" if r.denominator == 1 else rf"\log\dfrac{{{r.numerator}}}{{{r.denominator}}}"
        T = lambda p, c: (tex_fr(p) + lin_tex([(1, "@"), (F(c), lg)])[1:], f"({F(p)})+({F(c)})*log({r.numerator}/{r.denominator})")   # noqa: E731
        ok = T(P, q)
        bad = [(T(P, -q), "根号をはずすと $+$ になる. $y'$ をそのまま積分していないか."), (T(2 * P, q), rf"${co(k)}x$ の不定積分を確かめよう."), (T(P, 4 * q), rf"$\dfrac{{1}}{{{4 * k}x}}$ の不定積分を確かめよう."), (T(P + 1, q), "計算を確かめよう.")]
        an = lin_tex([(F(k, 2), "x^2"), (q, r"\log x")])
    else:                                                    # y' = kx² - 1/(4kx²)
        f, fe = lin_tex([(F(k, 3), "x^3")]) + rf"+\dfrac{{1}}{{{4 * k}x}}", f"{F(k, 3)}*x**3+1/({4 * k}*x)"
        d1, d2 = f"{co(k)}x^2", rf"\dfrac{{1}}{{{4 * k}x^2}}"
        P, q = F(k * (b ** 3 - a ** 3), 3), (F(1, a) - F(1, b)) / (4 * k)
        ok = num(P + q)
        bad = [(num(P - q), "根号をはずすと $+$ になる. $y'$ をそのまま積分していないか."), (num(P), "2つ目の項を忘れていないか."), (num(3 * P + q), rf"${co(k)}x^2$ の不定積分を確かめよう."), (num(P + 4 * k * q), "2つ目の項の係数を確かめよう."), (num(P + q + 1), "計算を確かめよう.")]
        an = lin_tex([(F(k, 3), "x^3")]) + rf"-\dfrac{{1}}{{{4 * k}x}}"
    return prob("2乗の形になおせる曲線の長さ", "標準", rf"曲線 $y={f}$ $({a}\leqq x\leqq {b})$ の長さを求めよ.", ok, bad, [f"$y'={d1}-{d2}$.", rf"$1+(y')^2=\left({d1}+{d2}\right)^2$ となる."], [rf"$y'={d1}-{d2}$ なので $1+(y')^2=\left({d1}+{d2}\right)^2$.", rf"$\left[{an}\right]_{{{a}}}^{{{b}}}={ok[0]}$."],
                dict(kind="len", f=fe, a=str(a), b=str(b)), poly_graph(fe, a, b, 2))


def g_lci(rng):
    h = rng.randint(1, 5)
    r = 2 * h
    P = {F(-1, 3): (rf"-{co(h)}\sqrt3", f"-{h}*sqrt(3)"), F(-1, 4): (rf"-{co(h)}\sqrt2", f"-{h}*sqrt(2)"), F(-1, 6): (f"-{h}", f"-{h}"), F(0): ("0", "0"), F(1, 6): (str(h), str(h)), F(1, 4): (co(h) + r"\sqrt2", f"{h}*sqrt(2)"), F(1, 3): (co(h) + r"\sqrt3", f"{h}*sqrt(3)")}
    s, t = sorted(rng.sample(list(P), 2))
    th = t - s
    bad = [(pin(th), rf"$\sqrt{{1+(y')^2}}=\dfrac{{{r}}}{{\sqrt{{{r * r}-x^2}}}}$ の分子 ${r}$ を忘れていないか."), (pin(r * r * th), "計算を確かめよう. 弧の長さは (半径)×(中心角)."), (pin(r * (abs(s) + abs(t)) if s * t > 0 else r * (t if s == 0 else max(t, -s))), r"$\sin^{-1}$ の値と, 引き算を確かめよう."), (pin(2 * r * th), "計算を確かめよう."), (pin(r * th / 2), "計算を確かめよう."), (pin(h * th * 3), r"$\sin^{-1}$ の値を確かめよう.")]
    return prob("円弧の長さ", "標準", rf"曲線 $y=\sqrt{{{r * r}-x^2}}$ $({P[s][0]}\leqq x\leqq {P[t][0]})$ の長さを求めよ.", pin(r * th), bad, [rf"$y'=-\dfrac{{x}}{{\sqrt{{{r * r}-x^2}}}}$.", rf"$1+(y')^2=\dfrac{{{r * r}}}{{{r * r}-x^2}}$."],
                [rf"$1+(y')^2=\dfrac{{{r * r}}}{{{r * r}-x^2}}$ なので, 長さは ${INT(rf'\dfrac{{{r}}}{{\sqrt{{{r * r}-x^2}}}}', P[s][0], P[t][0])}$.", rf"${r}\left[\sin^{{-1}}\dfrac{{x}}{{{r}}}\right]_{{{P[s][0]}}}^{{{P[t][0]}}}={pi_tex(r * th)}$. 半径 ${r}$, 中心角 ${pi_tex(th)}$ の弧である."],
                dict(kind="len", f=f"sqrt({r * r}-x**2)", a=P[s][1], b=P[t][1]), poly_graph(f"sqrt({r * r}-x**2)", fl(P[s][1]), fl(P[t][1]), 2))


# ------------------------------------------------------------
# 3. 立体の体積
# ------------------------------------------------------------
SN = "縦軸は切り口の面積 S(x). 面積 S(x) を積分した値が体積になる."


def g_vcut(rng):
    b = rng.randint(1, 4)
    p, q = rng.choice([1, 1, 2]), rng.randint(0, 2)
    u = px([q, p])
    sq = [q * q, 2 * p * q, p * p]                           # (px + q)²
    w = integ(sq, 0, b)
    kind = rng.choice(["sq", "semi", "circ", "tri", "rect"])
    if kind == "sq":
        sh, k, ok, S = rf"1辺の長さが ${u}$ の正方形", F(1), num, rf"({u})^2"
        bad = [(num(integ([q, p], 0, b)), "切り口の面積は, 1辺の長さの2乗."), (pin(w), "切り口は円ではない.")]
    elif kind == "circ":
        sh, k, ok, S = rf"半径が ${u}$ の円", F(1), pin, rf"\pi({u})^2"
        bad = [(num(w), r"円の面積は $\pi r^2$. $\pi$ を忘れていないか."), (pin(2 * integ([q, p], 0, b)), r"円の面積は $\pi r^2$. 円周の長さではない.")]
    elif kind == "semi":
        sh, k, ok, S = rf"半径が ${u}$ の半円", F(1, 2), pin, rf"\dfrac{{\pi}}{{2}}({u})^2"
        bad = [(pin(w), "切り口は円ではなく半円である."), (num(w / 2), r"$\pi$ を忘れていないか.")]
    elif kind == "tri":
        sh, k, ok, S = rf"1辺の長さが ${u}$ の正三角形", F(1, 4), lambda z: (surd3(z), f"({F(z)})*sqrt(3)"), rf"\dfrac{{\sqrt3}}{{4}}({u})^2"
        bad = [((surd3(w / 2), f"({w / 2})*sqrt(3)"), r"1辺 $a$ の正三角形の面積は $\dfrac{\sqrt3}{4}a^2$."), (num(w / 2), r"1辺 $a$ の正三角形の面積は $\dfrac{\sqrt3}{4}a^2$."), (num(w), "切り口は正方形ではない.")]
    else:
        m = rng.randint(2, 4)
        sh, k, ok, S = rf"縦 ${u}$, 横 ${m}x$ の長方形", F(1), num, rf"{m}x({u})"
        sq = [0, m * q, m * p]
        w = integ(sq, 0, b)
        bad = [(num(integ([q, p + m], 0, b)), "長方形の面積は (縦)×(横)."), (num(integ([q, p], 0, b) * integ([0, m], 0, b)), "積の積分は, 積分の積ではない. かけてから積分する.")]
    v = k * w
    bad += [(ok(2 * v), "計算を確かめよう."), (ok(v / 2), "計算を確かめよう."), (ok(3 * v), "計算を確かめよう.")]
    Se = {"circ": "PI*", "semi": "PI/2*", "tri": "sqrt(3)/4*"}.get(kind, "") + f"({ex(sq)})"
    z = ok(v)
    return prob("切り口の面積と体積", "基本", rf"$x$ 軸上の点 $x$ $(0\leqq x\leqq {b})$ を通り $x$ 軸に垂直な平面で切った切り口が, {sh}である立体の体積を求めよ.", z, bad, [r"$\displaystyle V=\int_a^bS(x)\,dx$.", rf"$S(x)={S}$."], [rf"切り口の面積は $S(x)={S}$.", rf"${INT(S, 0, b)}={z[0]}$."],
                dict(kind="int", f=Se, a="0", b=str(b)), agraph(Se, 0, b, note=SN))


def surd3(z):
    z = F(z)
    n = ("" if abs(z.numerator) == 1 else str(abs(z.numerator))) + r"\sqrt3"
    return ("-" if z < 0 else "") + (n if z.denominator == 1 else rf"\dfrac{{{n}}}{{{z.denominator}}}")


def rot(f, a, b, g=None):
    return dict(kind="revolve", e=f, a=float(a), b=float(b), **({"e2": g} if g else {}))


def g_vrot(rng):
    kind, k = rng.choice(["line", "line", "pow", "root", "para", "half"]), rng.choice([1, 1, 2, 3])
    a, b, c = 0, rng.randint(1, 4), None
    if kind == "line":
        q = rng.randint(0, 3)
        a = rng.randint(0, 2)
        b = a + rng.randint(1, 3)
        c = [q, k]
        f, fe = px(c), ex(c)
        s2 = [q * q, 2 * k * q, k * k]
    elif kind == "pow":
        n = rng.choice([2, 3])
        b = rng.randint(1, 2)
        f, fe, s2 = f"{co(k)}x^{n}", f"{k}*x**{n}", [0] * (2 * n) + [k * k]
    elif kind == "root":
        q = rng.randint(0, 3)
        f, fe, s2 = rf"{co(k)}\sqrt{{{px([q, 1])}}}", f"{k}*sqrt(x+{q})", [k * k * q, k * k]
    elif kind == "para":
        b = rng.randint(1, 3)
        k = rng.choice([1, 1, 2]) if b < 3 else 1
        f, fe, s2 = lin_tex([(k * b, "x"), (-k, "x^2")]), f"{k}*x*({b}-x)", [0, 0, k * k * b * b, -2 * k * k * b, k * k]
    else:
        b = rng.randint(1, 4)
        a = rng.choice([-b, 0]) if b == 1 else rng.choice([-b, 0, b - 1])
        f, fe, s2 = rf"\sqrt{{{b * b}-x^2}}", f"sqrt({b * b}-x**2)", [b * b, 0, -1]
    v = integ(s2, a, b)
    wall = {"para": "$x$ 軸", "half": "$x$ 軸" + ("" if a == -b else ", $y$ 軸" if a == 0 else f", 直線 $x={a}$")}.get(kind)
    if wall is None:
        left = ""
        if kind in ("line", "root") and (a != 0 or q != 0):
            left = ", $y$ 軸" if a == 0 else f", 直線 $x={a}$"
        wall = f"$x$ 軸{left}, 直線 $x={b}$".replace(f"直線 $x={a}$, 直線 $x", f"2直線 $x={a}$, $x")
    bad = [(num(v), r"切り口の円の面積は $\pi\{f(x)\}^2$. $\pi$ を忘れていないか."), (pin(2 * v), "切り口の円の半径は $f(x)$ である."), (pin(v / 2), "計算を確かめよう."), (pin(v + 1), "計算を確かめよう.")]
    if kind != "half" and kind != "root":
        c1 = c if kind == "line" else ([0] * n + [k] if kind == "pow" else [0, k * b, -k])
        bad.insert(0, (pin(integ(c1, a, b)), "$f(x)$ を2乗するのを忘れていないか."))
        bad.insert(1, (pin(integ(c1, a, b) ** 2), "積分してから2乗するのではなく, 2乗してから積分する."))
    nm = "直線" if kind == "line" else "曲線"
    return prob("回転体の体積", "基本", rf"{nm} $y={f}$ と {de(wall)}囲まれた図形を, $x$ 軸のまわりに回転してできる回転体の体積を求めよ.", pin(v), bad, [r"$\displaystyle V=\pi\int_a^by^2\,dx$.", rf"$y^2={px(s2)}$."],
                [rf"$y^2={px(s2)}$ なので, 体積は $\displaystyle\pi\int_{{{a}}}^{{{b}}}({px(s2)})\,dx$.".replace("(x)", "x"), rf"$\pi\left[{px(prim(s2))}\right]_{{{a}}}^{{{b}}}={pi_tex(v)}$."], dict(kind="rot", f=fe, g="0", a=str(a), b=str(b)), rot(fe, a, b))


def g_vtri(rng):
    kind, k = rng.choice(["sin", "cos", "exp", "inv", "exp", "sc"]), rng.randint(1, 4)
    fx = lambda t: t.replace("dfrac", "frac")                # noqa: E731
    if kind in ("sin", "cos"):
        m = rng.randint(1, 3)
        u = f"{co(m)}x"
        b = F(1, m) if kind == "sin" else F(1, 2 * m)
        f, fe, B, Be = rf"{co(k)}\{kind} {u}", f"{k}*{kind}({m}*x)", pi_tex(b), f"PI*{b.numerator}/{b.denominator}"
        v = k * k * b / 2                                    # × π²
        T = lambda z, p: ((pi_tex(z) if p == 1 else tex_fr(z) if p == 0 else pi_tex(z).replace(r"\pi", r"\pi^2")), f"PI**{p}*({F(z)})")                            # noqa: E731
        ok = T(v, 2)
        I1 = F(2 * k, m) if kind == "sin" else F(k, m)
        bad = [(T(v, 1), r"切り口の円の面積は $\pi\{f(x)\}^2$. $\pi$ を忘れていないか."), (T(I1, 1), "$y$ を2乗するのを忘れていないか."), (T(2 * v, 2), rf"$\{kind}^2{u}=\dfrac{{1{'-' if kind == 'sin' else '+'}\cos {co(2 * m)}x}}{{2}}$ の $\dfrac12$ を忘れていないか."), (T(v / 2, 2), "計算を確かめよう.")]
        rg, wall = rf"$\left(0\leqq x\leqq {B}\right)$", "$x$ 軸" if kind == "sin" else "$x$ 軸, $y$ 軸"
        h = rf"$y^2={lin_tex([(F(k * k, 2), '(1' + ('-' if kind == 'sin' else '+') + rf'\cos {co(2 * m)}x)')])}$."
        a = 0
        A = "0"
    elif kind == "exp":
        m, b = rng.choice([1, 2, -1]), rng.randint(1, 2)
        k = rng.randint(1, 3)
        f, fe, B, Be, a, A, rg = f"{co(k)}e^{{{co(m)}x}}", f"{k}*exp({m}*x)", str(b), str(b), 0, "0", ""
        c, M = F(k * k, 2 * abs(m)), 2 * abs(m) * b

        def T(c, inner, val, p=True):
            z = F(c)
            return (pi_tex(z) if p else tex_fr(z)) + rf"\left({inner}\right)", ("PI*" if p else "") + f"({z})*({val})"
        I_, vl = (f"e^{M}-1", f"E**{M}-1") if m > 0 else (rf"1-\dfrac{{1}}{{e^{M}}}", f"1-E**(-{M})")
        ok = T(c, I_, vl)
        bad = [(T(c, I_, vl, False), r"切り口の円の面積は $\pi\{f(x)\}^2$. $\pi$ を忘れていないか."), (T(F(k * k), I_, vl), rf"$e^{{{2 * m}x}}$ の不定積分では ${2 * m}$ で割る."), (T(2 * c if 2 * c != k * k else c / 2, I_, vl), "計算を確かめよう."), (T(3 * c, I_, vl), "計算を確かめよう.")]
        h, wall = rf"$y^2={co(k * k)}e^{{{2 * m}x}}$.", f"$x$ 軸, $y$ 軸, 直線 $x={b}$"
    elif kind == "inv":
        a, b = sorted(rng.sample(range(1, 6), 2))
        f, fe, A, B, Be, rg = rf"\dfrac{{{k}}}{{x}}", f"{k}/x", str(a), str(b), str(b), ""
        v = k * k * (F(1, a) - F(1, b))
        ok = pin(v)
        bad = [(num(v), r"切り口の円の面積は $\pi\{f(x)\}^2$. $\pi$ を忘れていないか."), ((rf"{co(k)}\pi\log{tl(F(b, a))}", f"PI*{k}*log({b}/{a})"), "$y$ を2乗するのを忘れていないか."), (pin(-v), r"$\dfrac{1}{x^2}$ の不定積分は $-\dfrac1x$. 体積は正の値である."), (pin(k * k * (F(1, a ** 3) - F(1, b ** 3)) / 3), "$x^{-2}$ の指数に 1 を加えると $-1$."), (pin(2 * v), "計算を確かめよう.")]
        h, wall = rf"$y^2=\dfrac{{{k * k}}}{{x^2}}$.", f"$x$ 軸, 2直線 $x={a}$, $x={b}$"
    else:                                                    # y = k√(sin x)
        f, fe, a, A, B, Be = rf"{co(k)}\sqrt{{\sin x}}", f"{k}*sqrt(Abs(sin(x)))", 0, "0", r"\pi", "PI"
        rg = r"$(0\leqq x\leqq\pi)$"
        ok = pin(2 * k * k)
        bad = [(num(2 * k * k), r"切り口の円の面積は $\pi\{f(x)\}^2$. $\pi$ を忘れていないか."), (pin(k * k), r"$\Bigl[-\cos x\Bigr]_0^{\pi}$ の値を確かめよう."), (pin(2 * k) if k > 1 else pin(3), rf"係数 ${k}$ も2乗する." if k > 1 else "計算を確かめよう."), (pin(4 * k * k), "計算を確かめよう.")]
        h, wall = rf"$y^2={co(k * k)}\sin x$.", "$x$ 軸"
    return prob("いろいろな関数の回転体の体積", "標準", rf"曲線 $y={f}$ {rg}{' ' if rg else ''}と {de(wall)}囲まれた図形を, $x$ 軸のまわりに回転してできる回転体の体積を求めよ.", ok, bad, [r"$\displaystyle V=\pi\int_a^by^2\,dx$.", h], [h[:-1] + " を積分する.", rf"$\displaystyle\pi\int_{{{A}}}^{{{fx(B)}}}y^2\,dx={ok[0]}$."],
                dict(kind="rot", f=fe, g="0", a=A, b=Be), rot(fe, a, fl(Be)))


def tl(r):
    return f" {r}" if r.denominator == 1 else rf"\dfrac{{{r.numerator}}}{{{r.denominator}}}"


def g_vbas(rng):
    r = rng.randint(1, 4)
    w = F(4 * r ** 3, 3)                                     # ∫_{-r}^{r} (r² − x²) dx
    kind = rng.choice(["sq", "tri", "semi", "leg", "hyp"])
    sh, k, mk, kt, ke = {"sq": ("正方形", F(4), num, "4", "4"), "tri": ("正三角形", F(1), lambda z: (surd3(z), f"({F(z)})*sqrt(3)"), r"\sqrt3", "sqrt(3)"), "semi": ("半円(弦はその直径)", F(1, 2), pin, r"\dfrac{\pi}{2}", "PI/2"),
                         "leg": ("直角二等辺三角形(弦は直角をはさむ1辺)", F(2), num, "2", "2"), "hyp": ("直角二等辺三角形(弦は斜辺)", F(1), num, "", "1")}[kind]
    v = k * w
    W = {"sq": (num(w), "弦の長さは $2\\sqrt{r^2-x^2}$. $2$ 倍を忘れていないか."), "tri": ((surd3(w / 4), f"({w / 4})*sqrt(3)"), "弦の長さは $2\\sqrt{r^2-x^2}$. $2$ 倍を忘れていないか."), "semi": (pin(2 * w), "半円の半径は, 弦の長さの半分である."),
         "leg": (num(4 * w), "三角形の面積である. 正方形の面積の半分."), "hyp": (num(2 * w), "弦が斜辺のとき, 高さは弦の長さの半分である.")}[kind]
    bad = [W, (mk(v / 2), rf"積分する範囲は $-{r}\leqq x\leqq {r}$ である."), (mk(k * 2 * r ** 3), "$r^2-x^2$ の積分を確かめよう."), (mk(2 * v), "計算を確かめよう."), (mk(3 * v), "計算を確かめよう.")]
    S = rf"{kt}({r * r}-x^2)" if kt else f"{r * r}-x^2"
    ok = mk(v)
    return prob("底面が円である立体の体積", "標準", rf"底面が, 原点を中心とする半径 ${r}$ の円である立体がある. 底面の直径の上にとった $x$ 軸に垂直な平面で切った切り口は, つねに, 底面の円の弦を1辺とする{sh}である. この立体の体積を求めよ.".replace("弦を1辺とする半円", "弦を直径とする半円").replace("(弦はその直径)", ""),
                ok, bad, [rf"点 $x$ での弦の長さは $2\sqrt{{{r * r}-x^2}}$.", rf"$S(x)={S}$."], [rf"弦の長さは $2\sqrt{{{r * r}-x^2}}$ なので $S(x)={S}$.", rf"$\displaystyle\int_{{-{r}}}^{{{r}}}S(x)\,dx={ok[0]}$."],
                dict(kind="int", f=f"{ke}*({r * r}-x**2)", a=str(-r), b=str(r)), agraph(f"{ke}*({r * r}-x**2)", -r, r, note=SN))


def g_vrng(rng):
    kind, k = rng.choice(["pl", "rl", "pc"]), rng.choice([1, 1, 2, 3])
    if kind == "pl":                                         # y = kx², y = mx
        b = rng.randint(1, 3) if k == 1 else 1
        m = k * b
        o, i, a = [0, m], [0, 0, k], 0
        ot, it, oe, ie = px(o), px(i), ex(o), ex(i)
        o2, i2 = [0, 0, m * m], [0, 0, 0, 0, k * k]
        D1 = [0, m, -k]
    elif kind == "rl":                                       # y = k√x, y = mx (x = c² で交わる)
        c = rng.randint(1, 2)
        if k % c:
            raise Retry
        b, m, a = c * c, k // c, 0
        ot, it, oe, ie = co(k) + r"\sqrt x", px([0, m]), f"{k}*sqrt(x)", ex([0, m])
        o2, i2, D1 = [0, k * k], [0, 0, m * m], None
    else:                                                    # y = c - x², y = c - h²(直線)
        h = rng.randint(1, 2)
        c = h * h + rng.randint(1, 3)
        a, b = -h, h
        o, i = [c, 0, -1], [c - h * h]
        ot, it, oe, ie = lin_tex([(-1, "x^2")], c), str(i[0]), ex(o), ex(i)
        o2, i2, D1 = [c * c, 0, -2 * c, 0, 1], [i[0] ** 2], [h * h, 0, -1]
    V1, V2 = integ(o2, a, b), integ(i2, a, b)
    v = V1 - V2
    bad = [(pin(V1), "内側の空洞の部分を引くのを忘れていないか."), (num(v), r"$\pi$ を忘れていないか."), (pin(V1 + V2), "外側の回転体の体積から, 内側の体積を引く."), (pin(2 * v), "計算を確かめよう."), (pin(v + 1), "計算を確かめよう.")]
    if D1:
        q = [0] * 5
        for s, x in enumerate(D1):
            for t, y in enumerate(D1):
                q[s + t] += x * y
        bad.insert(0, (pin(integ(q, a, b)), "差を2乗するのではなく, 2乗の差を積分する. 切り口は, 大きい円から小さい円をのぞいた形."))
    return prob("2曲線の間の図形の回転体の体積", "標準", rf"曲線 $y={ot if kind != 'pl' else it}$ と直線 $y={it if kind != 'pl' else ot}$ で囲まれた図形を, $x$ 軸のまわりに回転してできる回転体の体積を求めよ.", pin(v), bad, [rf"共有点の $x$ 座標は $x={a},\ {b}$. この間では $y={ot}$ が外側.", r"(外側の回転体の体積)−(内側の回転体の体積) を計算する."],
                [rf"共有点の $x$ 座標は $x={a},\ {b}$. 外側は $y={ot}$, 内側は $y={it}$.", rf"$\displaystyle\pi\int_{{{a}}}^{{{b}}}\left\{{({px(o2)})-{'(' + px(i2) + ')' if '-' in px(i2) else px(i2)}\right\}}dx={pi_tex(V1)}-{pi_tex(V2)}={pi_tex(v)}$.".replace(r"(x)", "x")], dict(kind="rot", f=oe, g=ie, a=str(a), b=str(b)), rot(oe, a, b, ie))


REGISTRY_AR = [
    ProblemType("ar_line", "放物線と直線", "基本", g_apl),
    ProblemType("ar_para", "2つの放物線", "基本", g_app),
    ProblemType("ar_strip", "2曲線の間の面積", "基本", g_ast),
    ProblemType("ar_cross", "大小が入れかわる2曲線", "標準", g_acr),
    ProblemType("ar_cubic", "3次曲線と直線", "標準", g_acu),
    ProblemType("ar_tan", "曲線と接線", "標準", g_atn),
]
REGISTRY_LN = [
    ProblemType("ln_form", "長さを表す定積分", "基本", g_lfm),
    ProblemType("ln_pow", "根号の中が1次式", "基本", g_lpw),
    ProblemType("ln_cat", "カテナリー", "標準", g_lca),
    ProblemType("ln_sq", "2乗の形になおせる曲線", "標準", g_lsq),
    ProblemType("ln_arc", "円弧", "標準", g_lci),
]
REGISTRY_VL = [
    ProblemType("vl_cut", "切り口の面積と体積", "基本", g_vcut),
    ProblemType("vl_rot", "回転体", "基本", g_vrot),
    ProblemType("vl_trig", "いろいろな関数の回転体", "標準", g_vtri),
    ProblemType("vl_base", "底面が円である立体", "標準", g_vbas),
    ProblemType("vl_ring", "2曲線の間の回転体", "標準", g_vrng),
]


def tab_area():
    render("intarea", REGISTRY_AR, "演習 — 図形の面積", IIA)


def tab_length():
    render("intlength", REGISTRY_LN, "演習 — 曲線の長さ", IIA)


def tab_volume():
    render("intvolume", REGISTRY_VL, "演習 — 立体の体積", IIA)
