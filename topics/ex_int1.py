"""数学IIA 3章 1節 の演習(1. 不定積分, 2. 定積分の定義, 3. 微分積分学の基本定理, 4. 定積分の計算, 5. いろいろな不定積分の公式)

REGISTRY_IN 基本:整式 / 根号・分数 / 三角・指数・1/x / f(ax+b)　標準:和の形に直す / 積分定数の決定
REGISTRY_DF 基本:長方形の面積の和 / 定積分の性質　標準:定義からの計算 / 図形の面積の利用
REGISTRY_FT 基本:定積分の計算 / 定積分で表された関数の導関数　標準:定積分を含む等式 / 平均値の定理の c
REGISTRY_CA 基本:いろいろな関数 / 偶関数・奇関数 / f(ax+b)　標準:放物線と面積 / 3次関数と面積
REGISTRY_FO 基本:公式の使い分け / 三角関数の逆数　標準:分数式の変形 / 定積分
Choice.value は検算用(不定積分は x の式, 定積分は値の式。Python で読める形)。graph はダウンロード用 HTML の動かせるグラフ(worksheet.py)。
"""
from fractions import Fraction

from topics.courses import IIA
from topics.ex_core import Choice, Problem, ProblemType, Retry, fac, lin_tex, nz, pick, poly_tex, render, tex_fr
from topics.ex_curve import co
from topics.ex_derivative import ex, px, pv
from topics.ex_invtrig import pi_tex

F = Fraction
CN = "$C$ は積分定数とする."
CHK = "答えを微分して, もとの関数にもどるか確かめる."


def INT(f, a=None, b=None):
    return rf"\displaystyle\int{'' if a is None else f'_{{{a}}}^{{{b}}}'} {f}\,dx"


def br(t):
    return rf"\left({t}\right)"


def ch(ok, bad, tail=""):
    """正解 (TeX, 検算用の式) と誤答 [(TeX, 指摘, 検算用の式), ...] から4択を作る"""
    out, seen = [Choice(ok[0] + tail, True, value=ok[1])], {ok[0]}
    for t, w, v in bad:
        if t not in seen and len(out) < 4:
            seen.add(t)
            out.append(Choice(t + tail, why=w, value=v))
    if len(out) < 4:
        raise Retry
    return out


def cm(c, body):
    """係数 c(分数)をかけた TeX"""
    return lin_tex([(F(c), body)])


def prim(c):
    """整式の不定積分(定数項 0)"""
    return [F(0)] + [F(a) / (k + 1) for k, a in enumerate(c)]


def integ(c, a, b):
    """整式の定積分"""
    return pv(prim(c), b) - pv(prim(c), a)


def fgraph(Fe, fe, x, t, **k):
    """不定積分 Fe の接線の傾きと, 被積分関数 fe のグラフを比べる"""
    return dict(kind="deriv", e=Fe, d=fe, x=list(x), t=t, note="青い曲線は不定積分(C = 0), 橙の破線は積分する前の関数のグラフ.", **k)


def agraph(e, a, b, x=None, **k):
    """a から動く点までの定積分"""
    m = (b - a) * 0.15
    return dict(kind="area", e=e, a=float(a), b=float(b), x=[float(v) for v in (x or (a - m, b + m))], **k)


# ------------------------------------------------------------
# 1. 不定積分
# ------------------------------------------------------------
def g_poly(rng):
    c = [nz(rng, -7, 7), rng.choice([-6, -5, -4, -3, 2, 3, 4, 5, 6, 8]), nz(rng, -6, 6)]
    if rng.random() < 0.35:
        c.append(rng.choice([1, 2, 4, -2, -4, 8]))
    n = len(c)
    ok = tuple(prim(c))
    bad = [((F(0), *map(F, c)), "係数を, 新しい指数で割るのを忘れていないか."),
           ((F(0), F(c[0]), *(F(c[k], k) for k in range(1, n))), "係数を割るのは, もとの指数ではなく, 1 を加えた新しい指数."),
           (tuple(F(k * c[k]) for k in range(1, n)), "それは導関数. 積分では指数が 1 増える."),
           ((F(0), F(0), *ok[2:]), "定数項の不定積分を忘れていないか.")]
    return Problem("整式の不定積分", "基本", rf"不定積分 ${INT(br(px(c)))}$ を求めよ. {CN}",
                   [Choice(px(ok) + "+C", True, value=ex(ok))] + [Choice(px(v) + "+C", why=w, value=ex(v)) for v, w in bad[:3]],
                   hints=[r"$\displaystyle\int x^n\,dx=\dfrac{1}{n+1}x^{n+1}+C$.", CHK], solution=[rf"項ごとに積分して ${px(ok)}+C$."],
                   meta=dict(kind="ind", f=ex(c)), graph=fgraph(ex(ok), ex(c), (-3, 3), 1))


def g_pow(rng):
    if rng.random() < 0.35:
        n, k = rng.randint(2, 5), rng.choice([1, 1, 2, 3, -1, 4, 6])
        f, fe = ("-" if k < 0 else "") + rf"\dfrac{{{abs(k)}}}{{x^{n}}}", f"({k})/x**{n}"

        def T(c, p):
            c = F(c)
            d = "" if c.denominator == 1 else c.denominator
            return ("-" if c < 0 else "") + rf"\dfrac{{{abs(c.numerator)}}}{{{d}x{f'^{p}' if p > 1 else ''}}}", f"({c})/x**{p}"
        ok = T(F(-k, n - 1), n - 1)
        bad = [(T(F(k, n - 1), n - 1), rf"$x^{{-{n}}}$ の指数に 1 を加えると $-{n - 1}$. 負の数で割るので符号が変わる."), (T(F(-k, n + 1), n + 1), rf"指数は $-{n}+1=-{n - 1}$ である."), (T(-k * n, n + 1), "それは導関数. 積分では指数が 1 増える."), (T(-k, n - 1), "新しい指数で割るのを忘れていないか.")]
        s1, h = rf"{co(k)}x^{{-{n}}}", rf"$\dfrac{{1}}{{x^{n}}}=x^{{-{n}}}$."
        s2 = rf"$\displaystyle\int {s1}\,dx={cm(F(k, 1 - n), f'x^{{-{n - 1}}}')}+C={ok[0]}+C$."
    else:
        q, p = rng.choice([(2, 1), (2, 3), (2, 5), (2, -1), (2, -3), (3, 1), (3, 2), (3, 4), (3, -1), (3, -2), (4, 1), (4, 3), (4, -1)])
        rt = (r"\sqrt" if q == 2 else rf"\sqrt[{q}]") + "{x" + ("" if abs(p) == 1 else f"^{abs(p)}") + "}"
        f, fe = (rt if p > 0 else rf"\dfrac{{1}}{{{rt}}}"), f"x**(({p})/{q})"

        def T(c, r):
            r = F(r)
            return cm(c, rf"x^{{{'-' if r < 0 else ''}\frac{{{abs(r.numerator)}}}{{{r.denominator}}}}}"), f"({F(c)})*x**({r.numerator}/{r.denominator})"
        e, m = F(p, q), F(p + q, q)
        ok = T(1 / m, m)
        bad = [(T(m, m), rf"${tex_fr(m)}$ をかけるのではなく, 割る."), (T(1, m), "新しい指数で割るのを忘れていないか."), (T(e, e - 1), "それは導関数. 積分では指数が 1 増える.")]
        s1, h = T(1, e)[0], rf"${f}={T(1, e)[0]}$."
        s2 = rf"$\displaystyle\int {s1}\,dx={ok[0]}+C$."
    return Problem("指数の形に直して積分する", "基本", rf"不定積分 ${INT(f)}$ を求めよ. {CN}", ch(ok, [(v[0], w, v[1]) for v, w in bad], "+C"),
                   hints=[h, r"$\displaystyle\int x^\alpha\,dx=\dfrac{1}{\alpha+1}x^{\alpha+1}+C\ (\alpha\neq -1)$."], solution=[rf"${f}={s1}$ と直してから, 公式を使う.", s2],
                   meta=dict(kind="ind", f=fe), graph=fgraph(ok[1], fe, (0.3, 4), 1.5))


def g_func(rng):
    T = {"e": ("e^x", "exp(x)", "e^x", "exp(x)", "-e^x", "-exp(x)", "$(e^x)'=e^x$ なので, $e^x$ の不定積分は $e^x+C$."),
         "s": (r"\sin x", "sin(x)", r"-\cos x", "-cos(x)", r"\cos x", "cos(x)", r"$(\cos x)'=-\sin x$ なので, $\sin x$ の不定積分は $-\cos x+C$."),
         "c": (r"\cos x", "cos(x)", r"\sin x", "sin(x)", r"-\sin x", "-sin(x)", r"$(\sin x)'=\cos x$ なので, $\cos x$ の不定積分は $\sin x+C$."),
         "l": (r"\dfrac{1}{x}", "1/x", r"\log|x|", "log(Abs(x))", r"-\dfrac{1}{x^2}", "-1/x**2", r"$-\dfrac{1}{x^2}$ は $\dfrac1x$ の導関数. $\dfrac1x$ の不定積分は $\log|x|+C$.")}
    u, v = rng.sample("escl", 2)
    a, b = nz(rng, -5, 5), nz(rng, -5, 5)

    def sgn(k, t):
        """k × t の TeX(t の先頭の - を係数に入れる)"""
        k, t = (-k, t[1:]) if t.startswith("-") else (k, t)
        if t.startswith(r"\dfrac{1}"):
            return ("-" if k < 0 else "") + rf"\dfrac{{{abs(k)}}}" + t[len(r"\dfrac{1}"):]
        return co(k) + t

    def two(i, j):
        s, t = sgn(a, T[u][i]), sgn(b, T[v][j])
        return s + ("" if t.startswith("-") else "+") + t, f"({a})*({T[u][i + 1]})+({b})*({T[v][j + 1]})"
    f, ok = two(0, 0), two(2, 2)
    W = [(two(4, 2), T[u][6]), (two(2, 4), T[v][6]), (two(4, 4), T[u][6] + " " + T[v][6])]
    return Problem("三角関数・指数関数・1/x の不定積分", "基本", rf"不定積分 ${INT(br(f[0]))}$ を求めよ. {CN}", ch(ok, [(t[0], w, t[1]) for t, w in W], "+C"), hints=["項ごとに, 微分してその関数になるものを考える.", CHK],
                   solution=[" ".join(T[k][6] for k in (u, v)), rf"よって ${ok[0]}+C$."], meta=dict(kind="ind", f=f[1]), graph=fgraph(ok[1], f[1], (0.3, 6), 2))


def g_lin(rng):
    a, b = rng.choice([2, 3, 4, 5, -2, -3]), nz(rng, -5, 5)
    kind = rng.choice(["pow", "pow", "exp", "sin", "cos", "inv", "sqrt"])
    u, U = lin_tex([(a, "x")], b), f"({a}*x+({b}))"
    A = F(1, a)
    x0 = -F(b, a)                                            # 中身が 0 になる点
    R, t0 = (-2, 2), 0.5
    no, mul = rf"合成関数の微分法を思い出そう. 微分すると ${a}$ が出るので, 積分では ${a}$ で割る.", rf"${a}$ をかけるのではなく, ${a}$ で割る."
    if kind == "pow":
        n = rng.randint(2, 6)
        f, fe, body, be, K = f"({u})^{n}", f"{U}**{n}", f"({u})^{n + 1}", f"{U}**{n + 1}", F(1, n + 1)
        W = [(K, no), (K * a, mul), (A, rf"新しい指数 ${n + 1}$ で割るのも忘れないこと.")]
        R, t0 = (float(x0 - 1), float(x0 + 1)), float(x0 + F(1, 2))
    elif kind == "exp":
        f, fe, body, be, K = f"e^{{{u}}}", f"exp({U})", f"e^{{{u}}}", f"exp({U})", F(1)
        W = [(1, no), (a, mul), (-A, "符号を確かめよう. $e^x$ の不定積分では符号は変わらない.")]
        R, t0 = (float(x0 - 1), float(x0 + 1)), float(x0)
    elif kind == "sin":
        f, fe, body, be, K = rf"\sin({u})", f"sin{U}", rf"\cos({u})", f"cos{U}", F(-1)
        W = [(A, r"$\sin x$ の不定積分は $-\cos x+C$. 符号を確かめよう."), (-1, no), (-a, mul)]
    elif kind == "cos":
        f, fe, body, be, K = rf"\cos({u})", f"cos{U}", rf"\sin({u})", f"sin{U}", F(1)
        W = [(-A, r"$\cos x$ の不定積分は $\sin x+C$. 符号を確かめよう."), (1, no), (a, mul)]
    elif kind == "inv":
        f, fe, body, be, K = rf"\dfrac{{1}}{{{u}}}", f"1/{U}", rf"\log|{u}|", f"log(Abs{U})", F(1)
        W = [(1, no), (a, mul), (-A, r"$\dfrac1x$ の不定積分は $\log|x|+C$. 符号は変わらない.")]
        R = sorted((float(x0 + F(1, 2) / a), float(x0 + F(8) / a)))
        t0 = float(x0 + F(3) / a)
    else:
        f, fe, body, be, K = rf"\sqrt{{{u}}}", f"sqrt{U}", rf"\sqrt{{({u})^3}}", f"sqrt({U}**3)", F(2, 3)
        W = [(K, no), (K * a, mul), (A * F(3, 2), r"$\dfrac32$ をかけるのではなく, 割る.")]
        R = sorted((float(x0 + F(1, 100) / a), float(x0 + F(6) / a)))
        t0 = float(x0 + F(3) / a)
    T = lambda c: (cm(c, body), f"({F(c)})*{be}")            # noqa: E731
    ok = T(K * A)
    return Problem("f(ax+b) の不定積分", "基本", rf"不定積分 ${INT(f)}$ を求めよ. {CN}", ch(ok, [(T(c)[0], w, T(c)[1]) for c, w in W], "+C"),
                   hints=[r"$\displaystyle\int f(ax+b)\,dx=\dfrac1aF(ax+b)+C$.", CHK], solution=[rf"中身 ${u}$ を1つのものとみて積分し, $x$ の係数 ${a}$ で割る.", rf"${ok[0]}+C$."],
                   meta=dict(kind="ind", f=fe, x0=float(x0), a=a), graph=fgraph(ok[1], fe, R, t0))


def g_div(rng):
    kind = rng.choice(["one", "two", "root", "sq"])
    a, b, c = rng.choice([2, 4, 6, 3, 1]), nz(rng, -6, 6), nz(rng, -6, 6)
    L = lambda k: lin_tex([(1, "@"), (F(k), r"\log|x|")])[1:]                        # noqa: E731 符号つきの対数の項
    fx = lambda k: ("-" if k < 0 else "+") + rf"\dfrac{{{abs(k)}}}{{x}}"             # noqa: E731
    if kind == "one":
        f, fe = rf"\dfrac{{{px([c, b, a])}}}{{x}}", f"({ex([c, b, a])})/x"
        h = px([0, F(b), F(a, 2)])
        H = ex([0, F(b), F(a, 2)])
        ok = (h + L(c), f"{H}+({c})*log(Abs(x))")
        bad = [(px([0, b, a]) + L(c), rf"${co(a)}x$ の不定積分は ${cm(F(a, 2), 'x^2')}$.", f"{ex([0, b, a])}+({c})*log(Abs(x))"), (h + ("+" if c < 0 else "-") + rf"\dfrac{{{abs(c)}}}{{x^2}}", r"$\dfrac1x$ の不定積分は $\log|x|+C$. 微分していないか.", f"{H}-({c})/x**2"), (h, rf"$\dfrac{{{c}}}{{x}}$ の項の不定積分を忘れていないか.", H)]
        mid = lin_tex([(a, "x")], b) + fx(c)
    elif kind == "two":
        f, fe = rf"\dfrac{{{px([c, b, 0, a])}}}{{x^2}}", f"({ex([c, b, 0, a])})/x**2"
        h, H = cm(F(a, 2), "x^2"), f"({F(a, 2)})*x**2"
        ok = (h + L(b) + fx(-c), f"{H}+({b})*log(Abs(x))-({c})/x")
        bad = [(h + L(b) + fx(c), r"$\dfrac{1}{x^2}$ の不定積分は $-\dfrac1x+C$. 符号を確かめよう.", f"{H}+({b})*log(Abs(x))+({c})/x"), (h + L(b + c), r"$\dfrac{1}{x^2}=x^{-2}$ の不定積分は対数ではない.", f"{H}+({b + c})*log(Abs(x))"), (px([0, 0, a]) + L(b) + fx(-c), rf"${co(a)}x$ の不定積分は ${h}$.", f"{a}*x**2+({b})*log(Abs(x))-({c})/x")]
        if b + c == 0:
            raise Retry
        mid = co(a) + "x" + fx(b) + ("-" if c < 0 else "+") + rf"\dfrac{{{abs(c)}}}{{x^2}}"
    elif kind == "root":
        b = rng.choice([1, 2, 3, -1, -2, -3])
        s, r = ("-" if b < 0 else "+"), abs(b)
        f, fe = rf"\left(\sqrt x{s}{r}\right)^2", f"(sqrt(x)+({b}))**2"
        mk = lambda k: rf"\dfrac12x^2" + lin_tex([(1, "@"), (F(k), r"x\sqrt x"), (b * b, "x")])[1:]   # noqa: E731,F541
        V = lambda k: f"x**2/2+({F(k)})*x*sqrt(x)+{b * b}*x"  # noqa: E731
        ok = (mk(F(4 * b, 3)), V(F(4 * b, 3)))
        bad = [(rf"\dfrac13\left(\sqrt x{s}{r}\right)^3", "中身が1次式ではないので, この形の公式は使えない. 展開してから積分する.", f"(sqrt(x)+({b}))**3/3"), (mk(0), rf"展開すると ${co(2 * b)}\sqrt x$ の項が出る.", V(0)), (mk(3 * b), r"$x^{\frac12}$ の不定積分は $\dfrac23x^{\frac32}+C$. $\dfrac32$ をかけるのではなく, 割る.", V(3 * b))]
        mid = "x" + lin_tex([(1, "@"), (2 * b, r"\sqrt x")], b * b)[1:]
    else:
        b = nz(rng, -5, 5)
        f, fe = rf"\dfrac{{{fac(-b)}^2}}{{x^2}}", f"(x+({b}))**2/x**2"
        ok = ("x" + L(2 * b) + fx(-b * b), f"x+({2 * b})*log(Abs(x))-{b * b}/x")
        bad = [("x" + L(2 * b) + fx(b * b), r"$\dfrac{1}{x^2}$ の不定積分は $-\dfrac1x+C$. 符号を確かめよう.", f"x+({2 * b})*log(Abs(x))+{b * b}/x"), ("x" + fx(-b * b), rf"展開すると ${co(2 * b)}x$ の項が出る.", f"x-{b * b}/x"), (rf"\dfrac{{{fac(-b)}^3}}{{x^3}}", "商の不定積分は, 分母と分子を別々に積分したものではない.", f"(x+({b}))**3/x**3")]
        mid = "1" + ("-" if b < 0 else "+") + rf"\dfrac{{{2 * abs(b)}}}{{x}}+\dfrac{{{b * b}}}{{x^2}}"
    return Problem("和の形に直して積分する", "標準", rf"不定積分 ${INT(f)}$ を求めよ. {CN}", ch(ok, bad, "+C"), hints=["展開や割り算をして, 和の形に直す.", rf"${f}={mid}$."],
                   solution=[rf"${f}={mid}$.", rf"項ごとに積分して ${ok[0]}+C$."], meta=dict(kind="ind", f=fe), graph=fgraph(ok[1], fe, (0.4, 5), 2))


def g_init(rng):
    c = [nz(rng, -5, 5), 2 * rng.randint(-3, 3), 3 * rng.choice([1, 1, 2, -1])]
    p, q = nz(rng, -2, 2), rng.randint(-6, 8)
    P = prim(c)
    K = q - pv(P, p)
    if K == 0 or abs(K) > 20 or K.denominator > 2:
        raise Retry
    ok = (K, *P[1:])
    cands = [((F(q), *P[1:]), rf"$C$ は ${q}$ ではない. $x={p}$ を代入して, $F({p})={q}$ となるように決める."), ((-K, *P[1:]), "積分定数の符号を確かめよう."), ((F(0), *P[1:]), rf"$F({p})={q}$ を使って, 積分定数を決めよう."), ((K + 1, *P[1:]), "計算を確かめよう.")]
    ch4 = [c_ for c_ in pick(ok, cands, px)]
    for z in ch4:
        z.value = ex(z.value)
    return Problem("積分定数の決定", "標準", rf"$F'(x)={px(c)}$, $F({p})={q}$ を満たす関数 $F(x)$ を求めよ.", ch4, hints=["$F'(x)$ の不定積分を求め, 積分定数を $C$ とおく.", rf"$F({p})={q}$ から $C$ を決める."],
                   solution=[rf"$F(x)={px(P)}+C$.", rf"$F({p})={tex_fr(pv(P, p))}+C={q}$ より $C={tex_fr(K)}$. よって $F(x)={px(ok)}$."],
                   meta=dict(kind="init", f=ex(c), p=p, q=q), graph=dict(kind="params", curve=ex(P) + "+C", params=[dict(name="C", min=-20, max=20, step=0.5, init=0)], view=[-3.5, 3.5, min(-12, q - 4), max(12, q + 4)], target=[p, q], note="C を動かして, 赤い点を通る曲線をさがそう."))


# ------------------------------------------------------------
# 2. 定積分の定義
# ------------------------------------------------------------
def g_sum(rng):
    n, d = rng.choice([2, 3, 4]), rng.choice([F(1), F(1), F(1, 2), F(2)])
    a = rng.randint(0, 2)
    b = a + n * d
    if F(b).denominator != 1:
        raise Retry
    b = int(b)
    c = [rng.randint(0, 5), rng.randint(0, 3), rng.choice([1, 1, 2])]
    right = rng.random() < 0.6
    P = [a + k * d for k in range(n + 1)]
    S = lambda q: sum(pv(c, x) for x in q) * d               # noqa: E731
    R, L = S(P[1:]), S(P[:-1])
    ok, ot = (R, L) if right else (L, R)
    w = "右端" if right else "左端"
    cands = [(ot, rf"高さは, 各小区間の{w}での値をとる."), (ok / d, "幅 $\\Delta x_k$ をかけるのを忘れていないか."), (integ(c, a, b), "それは定積分の値. ここでは長方形の面積の和を求める."), (S(P), rf"分点は {n + 1} 個あるが, 長方形は {n} 個."), (ok + d, "計算を確かめよう.")]
    use = P[1:] if right else P[:-1]
    return Problem("長方形の面積の和", "基本", rf"区間 ${a}\leqq x\leqq {b}$ を ${n}$ 等分し, 各小区間の{w}における関数 $f(x)={px(c)}$ の値を高さとする長方形を作る. これらの長方形の面積の和を求めよ.", pick(ok, cands),
                   hints=[rf"1つの長方形の幅は ${tex_fr(d)}$.", rf"高さを調べる点は $x={r',\ '.join(tex_fr(x) for x in use)}$."],
                   solution=[rf"高さは順に ${r',\ '.join(tex_fr(pv(c, x)) for x in use)}$, 幅は ${tex_fr(d)}$.", rf"面積の和は ${tex_fr(ok)}$."], meta=dict(kind="sum", f=ex(c), a=a, b=b, n=n, r=int(right)),
                   graph=dict(kind="riemann", e=ex(c), a=a, b=b, n=n, r=int(right)))


def g_prop(rng):
    a = rng.randint(-2, 2)
    if rng.random() < 0.5:
        b, c = a + rng.randint(1, 3), a + rng.randint(4, 6)
        p, q = nz(rng, -9, 9), nz(rng, -9, 9)
        rev = rng.random() < 0.5
        v = F(q - p if rev else p - q)
        I = lambda s, t: rf"\displaystyle\int_{{{s}}}^{{{t}}}f(x)\,dx"                # noqa: E731,E741
        st = rf"${I(a, c)}={p}$, ${I(b, c)}={q}$ のとき, ${I(b, a) if rev else I(a, b)}$ の値を求めよ."
        cands = [(-v, "引く順番と, 上端・下端の向きを確かめよう."), (F(p + q), rf"${I(a, c)}={I(a, b)}+{I(b, c)}$ である."), (-F(p + q), "区間の分け方を確かめよう."), (F(p), "区間が違う."), (F(q), "区間が違う.")]
        sol = [rf"${I(a, c)}={I(a, b)}+{I(b, c)}$ より ${I(a, b)}={p}-{f'({q})' if q < 0 else q}={p - q}$."] + ([rf"上端と下端を入れかえると符号が変わるので ${I(b, a)}={v}$."] if rev else [])
        # 条件を満たす1次関数 f(x) = m(x - c) + k
        u, w = F(c - a), F(c - b)
        m = (F(p) / u - F(q) / w) / ((w - u) / 2)
        k = F(p) / u + m * u / 2
        g = agraph(f"({float(m)})*(x-({c}))+({float(k)})", a, c, note="条件を満たす関数の一例. 点を動かして, 区間ごとの定積分を読みとろう.")
        return Problem("定積分の性質", "基本", st, pick(v, cands), hints=["区間をつなぐ性質を使う.", r"上端と下端を入れかえると, 符号が変わる."], solution=sol, meta=dict(kind="add", v=p - q if not rev else q - p), graph=g)
    b = a + rng.randint(2, 4)
    p, q, m, n, k = nz(rng, -5, 6), nz(rng, -5, 6), rng.randint(2, 4), nz(rng, -3, 3), nz(rng, -3, 3)
    v = F(m * p + n * q + k * (b - a))
    ex_ = f"{m}f(x)" + ("-" if n < 0 else "+") + ("" if abs(n) == 1 else str(abs(n))) + "g(x)" + f"{k:+d}"
    cands = [(F(m * p + n * q + k), rf"定数 ${k}$ の定積分は ${k}\times({b}-{a if a >= 0 else f'({a})'})$."), (F(m * p + n * q), "定数の項の定積分を忘れていないか."), (F(m * p - n * q + k * (b - a)), "$g(x)$ の係数の符号を確かめよう."), (F(p + q + k * (b - a)), "定数倍を忘れていないか."), (v + 1, "計算を確かめよう."), (v - 2, "計算を確かめよう.")]
    return Problem("定積分の性質", "基本", rf"$\displaystyle\int_{{{a}}}^{{{b}}}f(x)\,dx={p}$, $\displaystyle\int_{{{a}}}^{{{b}}}g(x)\,dx={q}$ のとき, $\displaystyle\int_{{{a}}}^{{{b}}}\{{{ex_}\}}\,dx$ の値を求めよ.", pick(v, cands),
                   hints=["項ごとに分け, 定数倍は外に出す.", rf"$\displaystyle\int_{{{a}}}^{{{b}}}k\,dx=k\times(\text{{区間の幅}})$."],
                   solution=[rf"${m}\times{f'({p})' if p < 0 else p}{'+' if n > 0 else '-'}{abs(n)}\times{f'({q})' if q < 0 else q}{'+' if k > 0 else '-'}{abs(k)}\times{b - a}={tex_fr(v)}$."], meta=dict(kind="lin", p=p, q=q, m=m, n=n, k=k, a=a, b=b),
                   graph=agraph(f"({float(v / (b - a))})+0.8*(x-({(a + b) / 2}))", a, b, note="条件に合う関数 f(x), g(x) の一例でかいた, 求める定積分の図."))


def g_def(rng):
    b, c = rng.randint(1, 5), rng.choice([1, 1, 2, 3, 6])
    sq = rng.random() < 0.6
    if sq:
        v, one = F(c * b ** 3, 3), br(r"1+\dfrac1n")
        T = lambda k, s: cm(k, one + s)                      # noqa: E731
        ok = (T(F(c * b ** 3, 6), br(r"2+\dfrac1n")), f"({F(c * b ** 3, 6)})*(1+1/n)*(2+1/n)")
        bad = [(cm(F(c * b * b, 6), br("n+1") + br(r"2+\dfrac1n")), r"幅 $\Delta x_k$ をかけるのを忘れていないか.", f"({F(c * b * b, 6)})*(n+1)*(2+1/n)"),
               (cm(F(c * b ** 3, 4), one + "^2"), r"$\displaystyle\sum_{k=1}^nk^2=\dfrac16n(n+1)(2n+1)$ である.", f"({F(c * b ** 3, 4)})*(1+1/n)**2"),
               (T(F(c * b ** 3, 3), br(r"2+\dfrac1n")), r"$\displaystyle\sum_{k=1}^nk^2$ の公式の係数は $\dfrac16$.", f"({F(c * b ** 3, 3)})*(1+1/n)*(2+1/n)"),
               ]
        f, fe, su = co(c) + "x^2", f"{c}*x**2", r"$\displaystyle\sum_{k=1}^nk^2=\dfrac16n(n+1)(2n+1)$"
        st = rf"\dfrac{{{c * b ** 3}}}{{n^3}}\sum_{{k=1}}^nk^2"
    else:
        c = rng.choice([1, 2, 3, 4, 5, 6])
        v, one = F(c * b * b, 2), br(r"1+\dfrac1n")
        ok = (cm(F(c * b * b, 2), one), f"({F(c * b * b, 2)})*(1+1/n)")
        bad = [(cm(F(c * b, 2), br("n+1")), r"幅 $\Delta x_k$ をかけるのを忘れていないか.", f"({F(c * b, 2)})*(n+1)"), (cm(F(c * b * b, 2), br(r"1-\dfrac1n")), "それは左端の値を高さとしたときの和.", f"({F(c * b * b, 2)})*(1-1/n)"), (cm(c * b * b, one), r"$\displaystyle\sum_{k=1}^nk=\dfrac{n(n+1)}{2}$ である.", f"({c * b * b})*(1+1/n)")]
        f, fe, su = co(c) + "x", f"{c}*x", r"$\displaystyle\sum_{k=1}^nk=\dfrac{n(n+1)}{2}$"
        st = rf"\dfrac{{{c * b * b}}}{{n^2}}\sum_{{k=1}}^nk"
    xk = r"\dfrac{k}{n}" if b == 1 else rf"\dfrac{{{b}k}}{{n}}"
    return Problem("定義にしたがった計算", "標準", rf"定積分 ${INT(f, 0, b)}$ を定義にしたがって求める. 区間を $n$ 等分し, 各小区間の右端の値を高さとするとき, 長方形の面積の和 $S_\Delta$ を $n$ の式で表せ.", ch(ok, bad),
                   hints=[rf"$x_k={xk}$, $\Delta x_k=\dfrac{{{b}}}{{n}}$.", su + "."], solution=[rf"$\displaystyle S_\Delta={st}$. {su} を代入して $S_\Delta={ok[0]}$.", rf"$n\to\infty$ とすると, 定積分の値 ${tex_fr(v)}$ が得られる."],
                   meta=dict(kind="def", f=fe, b=b, lim=str(v)), graph=dict(kind="riemann", e=fe, a=0, b=b, n=4, r=1))


def g_tri(rng):
    m, r = rng.choice([1, 2, -1, -2, 3]), rng.randint(-1, 4)
    a, b = r - rng.randint(1, 4), r + rng.randint(1, 5)
    A, B = F(abs(m) * (r - a) ** 2, 2), F(abs(m) * (b - r) ** 2, 2)   # 左, 右の三角形の面積
    v = (B - A) if m > 0 else (A - B)
    if v == 0:
        raise Retry
    cands = [(A + B, "$x$ 軸の下側の部分は, 定積分では負になる."), (-v, "上側と下側を逆にしていないか."), (2 * v, r"三角形の面積は $\dfrac12\times\text{底辺}\times\text{高さ}$."), (max(A, B), "2つの三角形の両方を考えよう."), (v + 1, "計算を確かめよう.")]
    f = px([-m * r, m])
    return Problem("図形の面積を利用した定積分", "標準", rf"直線 $y={f}$ と $x$ 軸, 直線 $x={a}$, $x={b}$ で作られる2つの三角形の面積を利用して, 定積分 ${INT(br(f), a, b)}$ の値を求めよ.", pick(v, cands),
                   hints=[rf"直線は $x={r}$ で $x$ 軸と交わる.", "$x$ 軸の上側の面積から, 下側の面積を引く."],
                   solution=[rf"三角形の面積は, $x\leqq {r}$ の側が ${tex_fr(A)}$({'下' if m > 0 else '上'}側), $x\geqq {r}$ の側が ${tex_fr(B)}$({'上' if m > 0 else '下'}側).", rf"上側から下側を引いて ${tex_fr(v)}$."],
                   meta=dict(kind="int", f=ex([-m * r, m]), a=str(a), b=str(b)), graph=agraph(ex([-m * r, m]), a, b))


# ------------------------------------------------------------
# 3. 微分積分学の基本定理
# ------------------------------------------------------------
def ev_tex(P, a, b):
    """[F(x)]_a^b = F(b) - F(a) の計算"""
    lo = pv(P, a)
    return rf"\left[{px(P)}\right]_{{{a}}}^{{{b}}}={tex_fr(pv(P, b))}-{tex_fr(lo) if lo >= 0 else br(tex_fr(lo))}"


def g_calc(rng):
    c = [rng.randint(-5, 5), rng.choice([-4, -2, 2, 4, 1, 3, 6]), rng.choice([3, 6, -3, 1, 2, 3])]
    a, b = rng.randint(-2, 1), rng.randint(2, 4)
    P = prim(c)
    A, B = pv(P, a), pv(P, b)
    v = B - A
    if A == 0 or v == 0 or v.denominator > 3:
        raise Retry
    cands = [(B + A, "$F(b)-F(a)$ である. 引き算の符号, 括弧のはずし方を確かめよう."), (B, rf"下端 $x={a}$ の値を引くのを忘れていないか."), (-v, "上端の値から下端の値を引く."), (pv(c, b) - pv(c, a), "不定積分を求めてから代入する."), (v + 1, "計算を確かめよう.")]
    return Problem("定積分の計算", "基本", rf"定積分 ${INT(br(px(c)), a, b)}$ の値を求めよ.", pick(v, cands), hints=[r"$\displaystyle\int_a^bf(x)\,dx=\Bigl[F(x)\Bigr]_a^b=F(b)-F(a)$.", rf"不定積分の1つは ${px(P)}$."],
                   solution=[rf"${ev_tex(P, a, b)}={tex_fr(v)}$."], meta=dict(kind="int", f=ex(c), a=str(a), b=str(b)), graph=agraph(ex(c), a, b))


def g_dint(rng):
    k, a, s = rng.randint(1, 6), rng.randint(1, 3), rng.choice("pqrstu")
    T = {"p": (lambda v: rf"\sqrt{{{v}^2+{k}}}", f"sqrt(x**2+{k})", rf"\dfrac{{x}}{{\sqrt{{x^2+{k}}}}}", f"x/sqrt(x**2+{k})"),
         "q": (lambda v: rf"\dfrac{{1}}{{{v}^4+{k}}}", f"1/(x**4+{k})", rf"-\dfrac{{4x^3}}{{(x^4+{k})^2}}", f"-4*x**3/(x**4+{k})**2"),
         "r": (lambda v: f"e^{{-{v}^2}}", "exp(-(x**2))", "-2xe^{-x^2}", "-2*x*exp(-(x**2))"),
         "s": (lambda v: rf"\sin({v}^2)", "sin(x**2)", r"2x\cos(x^2)", "2*x*cos(x**2)"),
         "t": (lambda v: rf"{v}^2\cos {v}", "x**2*cos(x)", r"2x\cos x-x^2\sin x", "2*x*cos(x)-x**2*sin(x)"),
         "u": (lambda v: rf"\log({v}^2+{k})", f"log(x**2+{k})", rf"\dfrac{{2x}}{{x^2+{k}}}", f"2*x/(x**2+{k})")}[s]
    t, fe, dt, de = T
    num = {"p": rf"\sqrt{{{a * a + k}}}", "q": rf"\dfrac{{1}}{{{a ** 4 + k}}}", "r": f"e^{{-{a * a}}}", "s": rf"\sin {a * a}", "t": rf"{co(a * a)}\cos {a}", "u": rf"\log {a * a + k}"}[s]
    r = int((a * a + k) ** 0.5 + 0.5)
    if s == "p" and r * r == a * a + k:
        num = str(r)
    sw = rng.random() < 0.35                                 # x が下端
    ok, neg = (t("x"), fe), ("-" + t("x"), f"-({fe})")
    if sw:
        ok, neg = neg, ok
    at = fe.replace("x", f"({a}.0)").replace(f"e({a}.0)p", "exp")
    bad = [(neg[0], "$x$ が下端にあるときは, 上端と下端を入れかえて考えるので符号が変わる." if sw else "$x$ が上端にあるときは, 符号は変わらない.", neg[1]),
           (t("x") + "-" + num, "上端と下端の値を引くのは定積分の計算. ここでは $x$ で微分する.", f"{fe}-({at})"), (dt, "積分してから微分すると, $f(x)$ にもどる. $f(x)$ をさらに微分する必要はない.", de)]
    lim = f"_x^{{{a}}}" if sw else f"_{{{a}}}^x"
    return Problem("定積分で表された関数の導関数", "基本", rf"関数 $\displaystyle\int{lim}{t('t')}\,dt$ を $x$ で微分せよ.", ch(ok, bad), hints=[r"$\displaystyle\dfrac{d}{dx}\int_a^xf(t)\,dt=f(x)$."] + ([r"$\displaystyle\int_x^af(t)\,dt=-\int_a^xf(t)\,dt$."] if sw else ["下端の値は, 導関数に関係しない."]),
                   solution=[rf"$f(t)={t('t')}$ は連続なので, 微分積分学の基本定理から, 導関数は ${ok[0]}$."], meta=dict(kind="dint", f=fe, s=-1 if sw else 1), graph=agraph(fe, a, a + 2, (0, a + 2.3)))


def g_eq(rng):
    if rng.random() < 0.55:
        k, r = rng.choice([1, 1, 2, 3]), sorted(rng.sample(range(-5, 6), 2))
        G = [k * r[0] * r[1], -k * (r[0] + r[1]), k]
        f = [G[1], G[2] * 2]
        if 0 in r or sum(r) == 0:
            raise Retry
        T = lambda c, q: f"f(x)={px(c)},\\ \\ a=" + ",\\ ".join(tex_fr(z) for z in q)   # noqa: E731
        m = F(sum(r), 2)
        W = [((tuple(f), (-r[1], -r[0])), "$a$ の値の符号を確かめよう. $x=a$ とおくと左辺は $0$ になる."), ((tuple(f), (m,)), "$f(a)=0$ ではない. もとの等式で $x=a$ とおく."), ((tuple(G), tuple(r)), "両辺を $x$ で微分すると, 左辺が $f(x)$ になる.")]
        ok = (tuple(f), tuple(r))
        return Problem("定積分を含む等式", "標準", rf"すべての $x$ について $\displaystyle\int_a^xf(t)\,dt={px(G)}$ が成り立つとき, 関数 $f(x)$ と定数 $a$ の値を求めよ.",
                       [Choice(T(*ok), True, value=ok)] + [Choice(T(*v), why=w, value=v) for v, w in W], hints=["両辺を $x$ で微分する.", "$x=a$ とおくと, 左辺は $0$ になる."],
                       solution=[rf"両辺を $x$ で微分して $f(x)={px(f)}$.", rf"$x=a$ とおくと ${px(G).replace('x', 'a')}=0$. これを解いて $a={r',\ '.join(map(str, r))}$."], meta=dict(kind="eqa", G=G), graph=agraph(ex(f), r[0], max(r[1], r[0] + 2) + 1))
    u, w, b = nz(rng, -4, 4), rng.randint(-5, 5), rng.choice([2, 3, 2, 4])
    K0 = F(u * b * b + w * b)                                # 2ux + w の 0 から b までの定積分
    K = K0 / (1 - b)
    if K0 == 0 or K.denominator != 1:
        raise Retry
    Y = lambda k: (F(w) + k, F(2 * u))                       # noqa: E731
    cands = [(Y(K0), rf"$k=\displaystyle\int_0^{b}f(t)\,dt$ を計算するとき, $f(t)$ の中の定数 $k$ も積分する."), (Y(-K), "$k$ についての方程式の符号を確かめよう."), (Y(K0 / b), "$k$ についての方程式を確かめよう."), (Y(F(0)), "定積分の部分は $0$ とは限らない."), (Y(K + 1), "計算を確かめよう.")]
    q = lin_tex([(2 * u, "x")], w)
    return Problem("定積分を含む等式", "標準", rf"$f(x)={q}+\displaystyle\int_0^{{{b}}}f(t)\,dt$ を満たす関数 $f(x)$ を求めよ.", pick(Y(K), cands, px), hints=[rf"上端も下端も定数なので, $\displaystyle\int_0^{{{b}}}f(t)\,dt$ は定数である. これを $k$ とおく.", rf"$f(t)={lin_tex([(2 * u, 't')], w)}+k$ を代入して, $k$ の方程式を作る."],
                   solution=[rf"$k=\displaystyle\int_0^{{{b}}}f(t)\,dt$ とおくと $f(x)={q}+k$.", rf"$k=\displaystyle\int_0^{{{b}}}({lin_tex([(2 * u, 't')], w)}+k)\,dt={tex_fr(K0)}+{b}k$ より $k={tex_fr(K)}$.", rf"よって $f(x)={px(Y(K))}$."],
                   meta=dict(kind="eqk", u=u, w=w, b=b), graph=agraph(ex([float(z) for z in Y(K)]), 0, b))


def g_mean(rng):
    m = rng.randint(1, 5)
    if rng.random() < 0.5:
        b, k = 3 * m, rng.randint(0, 4)
        f, fe = px([k, 0, 1]), ex([k, 0, 1])
        M = 3 * m * m + k
        ok = (co(m) + r"\sqrt3", f"{m}*sqrt(3)")
        bad = [(tex_fr(F(b, 2)), "区間の中点とは限らない. $f(c)$ が平均の高さと等しくなる $c$ を求める.", f"{b}/2"), (str(M), "それは $f(c)$ の値. 求めるのは $c$.", str(M)), (co(m) + r"\sqrt6", r"$x^2$ の不定積分は $\dfrac13x^3$.", f"{m}*sqrt(6)"), (str(m), "計算を確かめよう.", str(m))]
        s2 = rf"$f(c)={f.replace('x', 'c')}={M}$, $0<c<{b}$ より $c={ok[0]}$."
    else:
        b, M = 9 * m * m, 2 * m                              # f = √x, 区間 [0, 9m²], 平均 2m
        f, fe = r"\sqrt x", "sqrt(x)"
        ok = (str(4 * m * m), str(4 * m * m))
        bad = [(tex_fr(F(b, 2)), "区間の中点とは限らない. $f(c)$ が平均の高さと等しくなる $c$ を求める.", f"{b}/2"), (str(M), "それは $f(c)$ の値. 求めるのは $c$.", str(M)), (tex_fr(F(81 * m * m, 4)), r"$\sqrt x$ の不定積分は $\dfrac23x\sqrt x$.", f"{81 * m * m}/4"), (str(m * m), "計算を確かめよう.", str(m * m))]
        bad[2] = (tex_fr(F(9 * m * m, 4)), "計算を確かめよう.", f"{9 * m * m}/4")
        s2 = rf"$\sqrt c={M}$ より $c={ok[0]}$."
    return Problem("定積分に関する平均値の定理", "標準", rf"関数 $f(x)={f}$ について, $\displaystyle\dfrac{{1}}{{{b}}}\int_0^{{{b}}}f(x)\,dx=f(c)$, $0<c<{b}$ を満たす $c$ の値を求めよ.", ch(ok, bad), hints=["まず左辺(平均の高さ)を計算する.", rf"左辺は ${M}$."],
                   solution=[rf"$\displaystyle\dfrac{{1}}{{{b}}}\int_0^{{{b}}}{br(f) if '+' in f else f}\,dx={M}$.", s2], meta=dict(kind="mean", f=fe, b=b), graph=dict(kind="mean", e=fe, a=0, b=b))


# ------------------------------------------------------------
# 4. 定積分の計算
# ------------------------------------------------------------
def g_cfun(rng):
    kind, k = rng.choice(["sin", "cos", "exp", "log", "root", "iroot"]), rng.randint(1, 4)
    if kind in ("sin", "cos"):
        m = rng.choice([2, 3, 4, 1] if kind == "sin" else [2, 3, 4])
        ph, c0 = rng.choice([(F(1, 3), F(1, 2)), (F(1, 2), F(0)), (F(1), F(-1)), (F(2, 3), F(-1, 2))] if kind == "sin" else [(F(1, 6), F(1, 2)), (F(1, 2), F(1)), (F(5, 6), F(1, 2)), (F(3, 2), F(-1))])
        b, u = ph / m, co(m) + "x"
        if kind == "sin":
            v, W = k * (1 - c0) / m, [(-k * c0 / m, r"$\cos 0=1$ なので, 下端の値は $0$ ではない."), (-k * (1 - c0) / m, r"$\sin x$ の不定積分は $-\cos x$. 符号を確かめよう."), (k * (1 - c0) * m, rf"$x$ の係数 ${m}$ をかけるのではなく, 割る."), (k * (1 - c0), rf"$x$ の係数 ${m}$ で割るのを忘れていないか."), (k * (1 + c0) / m, "計算を確かめよう.")]
        else:
            v, W = k * c0 / m, [(k * c0, rf"$x$ の係数 ${m}$ で割るのを忘れていないか."), (k * c0 * m, rf"$x$ の係数 ${m}$ をかけるのではなく, 割る."), (-k * c0 / m, r"$\cos x$ の不定積分は $\sin x$. 符号を確かめよう.")]
        f = rf"{co(k)}\{kind} {u}"
        anti = cm(F(-k if kind == "sin" else k, m), rf"\{'cos' if kind == 'sin' else 'sin'} {u}")
        return Problem("いろいろな関数の定積分", "基本", rf"定積分 ${INT(f, 0, pi_tex(b).replace('dfrac', 'frac'))}$ の値を求めよ.", pick(F(v), [(F(z), w) for z, w in W]), hints=[rf"不定積分の1つは ${anti}$."],
                       solution=[rf"$\left[{anti}\right]_0^{{{pi_tex(b).replace('dfrac', 'frac')}}}={tex_fr(v)}$."], meta=dict(kind="int", f=f"{k}*{kind}({m}*x)", a="0", b=f"PI*{b}"), graph=agraph(f"{k}*{kind}({m}*x)", 0, float(b) * 3.141592653589793))
    if kind == "exp":
        m, n = rng.randint(1, 3), rng.choice([2, 3, 4, 5])
        v = F(k * (n ** m - 1), m)
        u = co(m) + "x"
        W = [(F(k * n ** m, m), "$e^0=1$ なので, 下端の値は $0$ ではない."), (F(k * (n ** m - 1)), rf"$x$ の係数 ${m}$ で割るのを忘れていないか."), (F(k * (n * m - 1), m), rf"$e^{{{u}}}$ に $x=\log {n}$ を代入すると ${n}^{m}$."), (v + 1, "計算を確かめよう."), (v * m * m + 1, "計算を確かめよう."), (v - F(1, m), "計算を確かめよう.")]
        an = cm(F(k, m), f"e^{{{u}}}")
        return Problem("いろいろな関数の定積分", "基本", rf"定積分 ${INT(f'{co(k)}e^{{{u}}}', 0, rf'\log {n}')}$ の値を求めよ.", pick(v, W), hints=[rf"不定積分の1つは ${an}$.", rf"$e^{{\log {n}}}={n}$."], solution=[rf"$\left[{an}\right]_0^{{\log {n}}}={tex_fr(F(k * n ** m, m))}-{tex_fr(F(k, m))}={tex_fr(v)}$."],
                       meta=dict(kind="int", f=f"{k}*exp({m}*x)", a="0", b=f"log({n})"), graph=agraph(f"{k}*exp({m}*x)", 0, {2: 0.6931, 3: 1.0986, 4: 1.3863, 5: 1.6094}[n]))
    if kind == "log":
        a, r = rng.randint(1, 4), rng.choice([2, 3, 5])
        b = a * r
        lg = co(k) + rf"\log {r}"
        W = [(co(k) + rf"\log {a * b}" if a > 1 else co(k) + rf"\log {r + 1}", "対数の差は, 商の対数になる." if a > 1 else "計算を確かめよう.", f"{k}*log({a * b if a > 1 else r + 1})"), ("-" + lg, "上端の値から下端の値を引く.", f"-{k}*log({r})"), (tex_fr(F(k, a) - F(k, b)), r"それは $\dfrac{1}{x^2}$ の定積分. $\dfrac1x$ の不定積分は $\log|x|$.", f"{k}/{a}-{k}/{b}"), (co(2 * k) + rf"\log {r}", "計算を確かめよう.", f"{2 * k}*log({r})")]
        return Problem("いろいろな関数の定積分", "基本", rf"定積分 ${INT(rf'\dfrac{{{k}}}{{x}}', a, b)}$ の値を求めよ.", ch((lg, f"{k}*log({r})"), W), hints=[r"$\displaystyle\int\dfrac1x\,dx=\log|x|+C$.", r"$\log b-\log a=\log\dfrac ba$."],
                       solution=[rf"$\Bigl[{co(k)}\log|x|\Bigr]_{{{a}}}^{{{b}}}={co(k)}(\log {b}-\log {a})={lg}$."], meta=dict(kind="int", f=f"{k}/x", a=str(a), b=str(b)), graph=agraph(f"{k}/x", a, b))
    a, b = sorted(rng.sample(range(0 if kind == "root" else 1, 5), 2))
    if kind == "root":
        v, f, fe, an = F(2 * k, 3) * (b ** 3 - a ** 3), co(k) + r"\sqrt x", f"{k}*sqrt(x)", cm(F(2 * k, 3), r"x\sqrt x")
        W = [(F(3 * k, 2) * (b ** 3 - a ** 3), r"$\dfrac32$ をかけるのではなく, 割る."), (F(k) * (b ** 3 - a ** 3), r"新しい指数 $\dfrac32$ で割るのを忘れていないか."), (F(2 * k, 3) * (b - a), r"$x\sqrt x$ に代入する. $x$ をかけるのを忘れていないか."), (F(k) * (b - a), "不定積分を求めてから代入する.")]
    else:
        v, f, fe, an = F(2 * k * (b - a)), rf"\dfrac{{{k}}}{{\sqrt x}}", f"{k}/sqrt(x)", co(2 * k) + r"\sqrt x"
        W = [(F(k * (b - a), 2), r"$\dfrac12$ をかけるのではなく, 割る."), (F(k * (b - a)), r"$(\sqrt x)'=\dfrac{1}{2\sqrt x}$ である."), (F(2 * k * (b * b - a * a)), rf"$\sqrt{{{b * b}}}={b}$ である."), (F(k, a) - F(k, b), "不定積分を求めてから代入する.")]
    return Problem("いろいろな関数の定積分", "基本", rf"定積分 ${INT(f, a * a, b * b)}$ の値を求めよ.", pick(v, W), hints=["根号を指数の形に直して積分する.", rf"不定積分の1つは ${an}$."], solution=[rf"$\left[{an}\right]_{{{a * a}}}^{{{b * b}}}={tex_fr(v)}$."],
                   meta=dict(kind="int", f=fe, a=str(a * a), b=str(b * b)), graph=agraph(fe, a * a, b * b, (0, b * b * 1.1)))


def g_sym(rng):
    a = rng.randint(1, 3)
    c = [nz(rng, -5, 5), nz(rng, -7, 7), rng.choice([3, 6, -3, 9, -6]), nz(rng, -7, 7)]
    if rng.random() < 0.5:
        c += [0, nz(rng, -6, 6)]
    e = [z if k % 2 == 0 else 0 for k, z in enumerate(c)]
    h = integ(e, 0, a)
    v = 2 * h
    if v == 0:
        raise Retry
    cands = [(h, "$0$ から $a$ までの定積分の 2 倍である."), (2 * integ(c, 0, a), "奇数次の項は奇関数なので, 定積分は $0$ になる."), (v - 2 * c[0] * a, "定数項は偶関数. 忘れずに積分する."), (F(0), "偶数次の項と定数項が残る."), (v + 2, "計算を確かめよう.")]
    return Problem("偶関数・奇関数の定積分", "基本", rf"定積分 ${INT(br(px(c)), -a, a)}$ の値を求めよ.", pick(v, cands), hints=["偶数次の項と奇数次の項に分ける.", "奇関数の項の定積分は $0$, 偶関数の項は $0$ からの定積分の 2 倍."],
                   solution=[rf"$\displaystyle 2\int_0^{a}({px(e)})\,dx=2\Bigl[{px(prim(e))}\Bigr]_0^{a}={tex_fr(v)}$."], meta=dict(kind="int", f=ex(c), a=str(-a), b=str(a)), graph=agraph(ex(c), -a, a))


def g_clin(rng):
    p, n = rng.choice([2, 3, -1, -2, 2, 4]), rng.randint(2, 4)
    a = rng.randint(-1, 1)
    b = a + 1
    q = rng.randint(-4, 5)
    s, t = p * a + q, p * b + q
    if q == 0 or max(abs(s), abs(t)) > 3:
        raise Retry
    d = F(t ** (n + 1) - s ** (n + 1))
    v = d / (p * (n + 1))
    if v == 0:
        raise Retry
    u = lin_tex([(p, "x")], q)
    cands = [(d / (n + 1), rf"$x$ の係数 ${p}$ で割るのを忘れていないか."), (d * p / (n + 1), rf"$x$ の係数 ${p}$ をかけるのではなく, 割る."), (F(t ** (n + 1) + s ** (n + 1), p * (n + 1)), "上端の値から下端の値を引く. 符号を確かめよう."), (d / p, rf"新しい指数 ${n + 1}$ でも割る."), (F(t ** n - s ** n), "不定積分を求めてから代入する."), (-v, "符号を確かめよう.")]
    an = cm(F(1, p * (n + 1)), f"({u})^{n + 1}")
    fe = f"({p}*x+({q}))**{n}"
    return Problem("f(ax+b) の定積分", "基本", rf"定積分 ${INT(f'({u})^{n}', a, b)}$ の値を求めよ.", pick(v, cands), hints=["展開しないで, $f(ax+b)$ の不定積分の公式を使う.", rf"不定積分の1つは ${an}$."],
                   solution=[rf"$\left[{an}\right]_{{{a}}}^{{{b}}}={tex_fr(v)}$."], meta=dict(kind="int", f=fe, a=str(a), b=str(b)), graph=agraph(fe, a, b))


def g_para(rng):
    s, (p, q) = rng.choice([1, 1, -1, 2, -2, 3, -3]), sorted(rng.sample(range(-4, 6), 2))
    if q - p > 5:
        raise Retry
    c = [s * p * q, -s * (p + q), s]
    v = F(abs(s) * (q - p) ** 3, 6)
    cands = [(-v, rf"面積は正の値. 区間 ${p}\leqq x\leqq {q}$ で $y\leqq 0$ なので, 定積分に $-$ をつける." if s > 0 else "面積は正の値である."), (2 * v, "計算を確かめよう."), (F((q - p) ** 3, 6), rf"$x^2$ の係数 ${s}$ を忘れていないか."), (F(abs(s) * (q - p) ** 2, 2), "計算を確かめよう. 不定積分に代入する値は, $x$ 軸との交点の $x$ 座標."), (v / 2, "計算を確かめよう."), (v + 1, "計算を確かめよう.")]
    I = INT(br(px(c)), p, q)                                 # noqa: E741
    return Problem("放物線と x 軸で囲まれた図形の面積", "標準", rf"放物線 $y={px(c)}$ と $x$ 軸で囲まれた図形の面積を求めよ.", pick(v, cands), hints=[rf"$x$ 軸との交点は $x={p},\ {q}$.", rf"区間 ${p}\leqq x\leqq {q}$ で, $y$ の符号は{'負または 0' if s > 0 else '正または 0'}."],
                   solution=[rf"交点は $x={p},\ {q}$. この区間で $y{r'\leqq' if s > 0 else r'\geqq'} 0$ なので, 面積は ${'-' if s > 0 else ''}{I}$.", rf"不定積分の1つは ${px(prim(c))}$. 計算して ${tex_fr(v)}$."],
                   meta=dict(kind="area", f=ex(c), r=[p, q]), graph=agraph(ex(c), p, q, (p - 1, q + 1), area=1))


def g_cub(rng):
    s, m = rng.choice([1, 1, -1]), rng.randint(-1, 2)
    d, e = rng.randint(1, 3), rng.randint(1, 3)
    r = [m - d, m, m + e]
    c = [-s * r[0] * r[1] * r[2], s * (r[0] * r[1] + r[1] * r[2] + r[0] * r[2]), -s * sum(r), s]
    A, B = abs(integ(c, r[0], r[1])), abs(integ(c, r[1], r[2]))
    v = A + B
    if v.denominator > 12:
        raise Retry
    cands = [(abs(A - B), "上側と下側の面積が打ち消し合っている. 符号の変わるところで区間を分けよう."), (A, "囲まれた図形は2つある."), (B, "囲まれた図形は2つある."), (2 * v, "計算を確かめよう."), (v + 1, "計算を確かめよう.")]
    up, dn = (r[0], r[1]), (r[1], r[2])
    if s < 0:
        up, dn = dn, up
    f = br(px(c))
    return Problem("3次関数のグラフと x 軸で囲まれた図形の面積", "標準", rf"曲線 $y={px(c)}$ と $x$ 軸で囲まれた2つの図形の面積の和を求めよ.", pick(v, cands), hints=[rf"$x$ 軸との交点は $x={r[0]},\ {r[1]},\ {r[2]}$.", "$y$ の符号が変わるところで区間を分ける."],
                   solution=[rf"$y\geqq 0$ となるのは区間 ${up[0]}\leqq x\leqq {up[1]}$, $y\leqq 0$ となるのは区間 ${dn[0]}\leqq x\leqq {dn[1]}$.", rf"$${INT(f, *up)}-{INT(f, *dn)}$$ を計算して ${tex_fr(v)}$."], meta=dict(kind="area", f=ex(c), r=r),
                   graph=agraph(ex(c), r[0], r[2], (r[0] - 0.6, r[2] + 0.6), area=1))


# ------------------------------------------------------------
# 5. いろいろな不定積分の公式
# ------------------------------------------------------------
def rad(rng):
    """(a² , a の TeX, a の式)"""
    s = rng.choice([4, 9, 16, 25, 36, 49, 2, 3, 5, 6, 7])
    r = int(s ** 0.5 + 0.5)
    return (s, str(r), str(r)) if r * r == s else (s, rf"\sqrt{{{s}}}", f"sqrt({s})")


def g_find(rng):
    s, a, ae = rad(rng)
    kind = rng.choice(["asin", "atan", "alog", "alog"])
    xa = rf"\dfrac{{x}}{{{a}}}"
    ia = rf"\dfrac{{1}}{{{a}}}"
    AS, AT = (rf"\sin^{{-1}}{xa}", f"asin(x/{ae})"), (rf"\tan^{{-1}}{xa}", f"atan(x/{ae})")
    one = lambda t: (ia + t[0], f"1/{ae}*{t[1]}")            # noqa: E731
    x, t0 = (0, 5), 1
    if kind == "asin":
        f, fe, ok = rf"\dfrac{{dx}}{{\sqrt{{{s}-x^2}}}}", f"1/sqrt({s}-x**2)", AS
        bad = [(one(AS), rf"$\dfrac{{1}}{{{a}}}$ がつくのは $\tan^{{-1}}$ の公式. 微分して確かめよう."), (one(AT), "分母に根号があるかどうかを確かめよう."), ((rf"\log\left|x+\sqrt{{{s}-x^2}}\right|", f"log(Abs(x+sqrt({s}-x**2)))"), r"対数になるのは, $\sqrt{x^2+A}$ の形(根号の中の $x^2$ の符号が正)のとき.")]
        R = s ** 0.5
        x, t0 = (-R * 0.99, R * 0.99), R / 3
    elif kind == "atan":
        f, fe, ok = rf"\dfrac{{dx}}{{x^2+{s}}}", f"1/(x**2+{s})", one(AT)
        bad = [(AT, rf"係数 $\dfrac{{1}}{{{a}}}$ を忘れていないか. 微分して確かめよう."), ((rf"\log(x^2+{s})", f"log(x**2+{s})"), r"$\log(x^2+" + str(s) + r")$ を微分すると, 分子に $2x$ が出る."), (one(AS), r"$\sin^{-1}$ になるのは, 分母が $\sqrt{a^2-x^2}$ の形のとき."), ]
        x = (-6, 6)
    else:
        A = s if rng.random() < 0.55 else -s
        q = f"x^2{A:+d}"
        f, fe, ok = rf"\dfrac{{dx}}{{\sqrt{{{q}}}}}", f"1/sqrt(x**2+({A}))", (rf"\log\left|x+\sqrt{{{q}}}\right|", f"log(Abs(x+sqrt(x**2+({A}))))")
        bad = [(AS if A > 0 else (rf"\sin^{{-1}}{xa}", f"asin(x/{ae})"), r"$\sin^{-1}$ になるのは, 分母が $\sqrt{a^2-x^2}$ の形(根号の中の $x^2$ の符号が負)のとき."), (one(AT), r"$\tan^{-1}$ になるのは, 分母が $x^2+a^2$ の形(根号なし)のとき."), ((rf"\log\sqrt{{{q}}}", f"log(sqrt(x**2+({A})))"), "対数の中は $x$ と根号の和である. 微分して確かめよう.")]
        x = (-6, 6) if A > 0 else (s ** 0.5 + 0.02, s ** 0.5 + 6)
        t0 = 1 if A > 0 else s ** 0.5 + 1
    return Problem("公式の使い分け", "基本", rf"不定積分 $\displaystyle\int{f}$ を求めよ. {CN}", ch(ok, [(t[0], w, t[1]) for t, w in bad], "+C"), hints=["分母に根号があるか, $x^2$ の符号は正か負かを見る.", CHK],
                   solution=[r"公式 $" + {"asin": r"\displaystyle\int\dfrac{dx}{\sqrt{a^2-x^2}}=\sin^{-1}\dfrac xa+C", "atan": r"\displaystyle\int\dfrac{dx}{x^2+a^2}=\dfrac1a\tan^{-1}\dfrac xa+C", "alog": r"\displaystyle\int\dfrac{dx}{\sqrt{x^2+A}}=\log\left|x+\sqrt{x^2+A}\right|+C"}[kind] + "$ を使う.",
                             (rf"$a={a}$" if kind != "alog" else rf"$A={A}$") + rf" なので ${ok[0]}+C$."], meta=dict(kind="ind", f=fe, lo=x[0], hi=x[1]), graph=fgraph(ok[1], fe, x, t0))


def g_sec(rng):
    a, b = nz(rng, -5, 5), nz(rng, -5, 5)
    c2, s2 = r"\cos^2x", r"\sin^2x"
    kind = rng.choice(["c", "s", "t", "ct"])
    TT, CC = "tan(x)", "(cos(x)/sin(x))"
    if kind == "t":
        if a == b:
            raise Retry
        f, fe = lin_tex([(b, r"\tan^2x")], a), f"({a})+({b})*tan(x)**2"
        mk = lambda p, q: (lin_tex([(p, "x"), (q, r"\tan x")]), f"({p})*x+({q})*{TT}")                 # noqa: E731
        ok, bad = mk(a - b, b), [(mk(a, b), r"$\tan^2x=\dfrac{1}{\cos^2x}-1$. $-1$ の部分も積分する."), (mk(a + b, b), r"$1+\tan^2x=\dfrac{1}{\cos^2x}$ なので $\tan^2x=\dfrac{1}{\cos^2x}-1$."), ((lin_tex([(a, "x"), (F(b, 3), r"\tan^3x")]), f"({a})*x+({b})/3*tan(x)**3"), r"$\tan^2x$ の不定積分は $\dfrac13\tan^3x$ ではない. 微分して確かめよう.")]
        mid, x, t0 = lin_tex([(1, "@")], a - b)[1:].lstrip("+") + ("-" if b < 0 else "+") + rf"\dfrac{{{abs(b)}}}{{{c2}}}", (-1.3, 1.3), 0.5
    elif kind == "ct":
        f, fe = (rf"\dfrac{{{abs(a)}}}{{{c2}}}" if a > 0 else rf"-\dfrac{{{abs(a)}}}{{{c2}}}") + ("-" if b < 0 else "+") + rf"\dfrac{{{abs(b)}}}{{{s2}}}", f"({a})/cos(x)**2+({b})/sin(x)**2"
        mk = lambda p, q: (lin_tex([(p, r"\tan x"), (q, r"\cot x")]), f"({p})*{TT}+({q})*{CC}")        # noqa: E731
        ok, bad = mk(a, -b), [(mk(a, b), r"$(\cot x)'=-\dfrac{1}{\sin^2x}$. 符号を確かめよう."), (mk(-a, -b), r"$(\tan x)'=\dfrac{1}{\cos^2x}$. 符号を確かめよう."), (mk(-b, a), r"$\tan x$ と $\cot x$ が逆になっていないか.")]
        mid, x, t0 = f, (0.2, 1.37), 0.7
    else:
        nm, g, ge, ot = (r"\cos", r"\tan x", TT, r"\sin x") if kind == "c" else (r"\sin", r"\cot x", CC, r"\cos x")
        fn, oe = nm[1:], ot[1:4] + "(x)"
        f, fe = rf"\dfrac{{{lin_tex([(b, nm + '^3x')], a)}}}{{{nm}^2x}}", f"(({a})+({b})*{fn}(x)**3)/{fn}(x)**2"
        g1, g2 = (1, 1) if kind == "c" else (-1, -1)         # 1/cos² → tan, cos → sin / 1/sin² → -cot, sin → -cos
        mk = lambda p, q: (lin_tex([(p, g), (q, ot)]), f"({p})*{ge}+({q})*{oe}")                       # noqa: E731
        w1 = r"$(\tan x)'=\dfrac{1}{\cos^2x}$. 符号を確かめよう." if kind == "c" else r"$(\cot x)'=-\dfrac{1}{\sin^2x}$. 符号を確かめよう."
        w2 = r"$\cos x$ の不定積分は $\sin x$. 符号を確かめよう." if kind == "c" else r"$\sin x$ の不定積分は $-\cos x$. 符号を確かめよう."
        ok, bad = mk(g1 * a, g2 * b), [(mk(-g1 * a, g2 * b), w1), (mk(g1 * a, -g2 * b), w2), (mk(-g1 * a, -g2 * b), w1 + " " + w2)]
        mid, x, t0 = (f"-\\dfrac{{{-a}}}" if a < 0 else f"\\dfrac{{{a}}}") + f"{{{nm}^2x}}" + lin_tex([(1, "@"), (b, nm + " x")])[1:], ((-1.2, 1.2) if kind == "c" else (0.3, 2.8)), 0.6
    return Problem("三角関数の逆数を含む不定積分", "基本", rf"不定積分 ${INT(br(f) if kind in ('t', 'ct') else f)}$ を求めよ. {CN}", ch(ok, [(t[0], w, t[1]) for t, w in bad], "+C"),
                   hints=[r"$\displaystyle\int\dfrac{dx}{\cos^2x}=\tan x+C$, $\displaystyle\int\dfrac{dx}{\sin^2x}=-\cot x+C$."] + ([rf"${f}={mid}$ と直す."] if mid != f else [CHK]), solution=([rf"${f}={mid}$."] if mid != f else []) + [rf"項ごとに積分して ${ok[0]}+C$."],
                   meta=dict(kind="ind", f=fe, lo=x[0], hi=x[1]), graph=fgraph(ok[1], fe, x, t0))


def g_split(rng):
    a, p = rng.randint(1, 5), rng.choice([1, 1, 2, 3, -1])
    r = rng.choice([a, a, -a, 1, 2 * a, 3, -2])
    q = r + p * a * a
    s = a * a
    if q == 0:
        raise Retry
    at, ae = (r"\tan^{-1}x", "atan(x)") if a == 1 else (rf"\tan^{{-1}}\dfrac{{x}}{{{a}}}", f"atan(x/{a})")
    mk = lambda c: (lin_tex([(p, "x"), (F(c), at)]), f"({p})*x+({F(c)})*{ae}")                         # noqa: E731
    ok = mk(F(r, a))
    bad = [(mk(-F(r, a)), "割り算の余りの符号を確かめよう."), (mk(F(q, a)), rf"分子から ${lin_tex([(p, br(f'x^2+{s}'))])}$ を取り出したとき, 余りは ${r}$."), (mk(r), rf"係数 $\dfrac{{1}}{{{a}}}$ を忘れていないか."), (mk(F(r, s)), rf"かける係数は $\dfrac{{1}}{{{a}}}$."), (mk(F(r + 1, a)), "計算を確かめよう."), (mk(F(2 * r, a)), "計算を確かめよう.")]
    f, fe = rf"\dfrac{{{px([q, 0, p])}}}{{x^2+{s}}}", f"({ex([q, 0, p])})/(x**2+{s})"
    mid = f"{p}{'-' if r < 0 else '+'}" + rf"\dfrac{{{abs(r)}}}{{x^2+{s}}}"
    return Problem("分数式を変形して積分する", "標準", rf"不定積分 ${INT(f)}$ を求めよ. {CN}", ch(ok, [(t[0], w, t[1]) for t, w in bad], "+C"), hints=["分子の次数が分母の次数以上なので, 割り算をする.", rf"${f}={mid}$."],
                   solution=[rf"${px([q, 0, p])}={lin_tex([(p, f'(x^2+{s})')], r)}$ より ${f}={mid}$.", rf"よって ${ok[0]}+C$."], meta=dict(kind="ind", f=fe), graph=fgraph(ok[1], fe, (-5, 5), 1))


def g_fdef(rng):
    kind = rng.choice(["asin", "atan", "alog"])
    if kind == "alog":
        (p, q, r), k = rng.choice([(3, 4, 5), (4, 3, 5), (5, 12, 13), (12, 5, 13), (8, 15, 17), (15, 8, 17)]), rng.randint(1, 2)
        A, b, v = (p * k) ** 2, q * k, F(q + r, p)           # log((b + √(b²+A))/√A)
        L = lambda z: rf"\log {z}" if F(z).denominator == 1 else rf"\log\dfrac{{{F(z).numerator}}}{{{F(z).denominator}}}"   # noqa: E731
        ok = (L(v), f"log({v.numerator}/{v.denominator})")
        u = F((q + r) * k)
        bad = [(L(u), rf"下端 $x=0$ の値 $\log {p * k}$ を引くのを忘れていないか.", f"log({u})"), (L(F(r, p)), rf"対数の中は $x+\sqrt{{x^2+{A}}}$. $x$ を忘れていないか.", f"log({r}/{p})"), (L(v * v), "計算を確かめよう.", f"2*log({v.numerator}/{v.denominator})"), (L(v + 1), "計算を確かめよう.", f"log({(v + 1).numerator}/{(v + 1).denominator})")]
        f, fe, B, Be = rf"\dfrac{{1}}{{\sqrt{{x^2+{A}}}}}", f"1/sqrt(x**2+{A})", str(b), str(b)
        an, s1 = rf"\log\left|x+\sqrt{{x^2+{A}}}\right|", rf"=\log {u}-\log {p * k}={ok[0]}"
    else:
        h = rng.randint(1, 4)
        if kind == "asin":
            a = 2 * h
            th, B, Be = rng.choice([(F(1, 6), str(h), str(h)), (F(1, 4), co(h) + r"\sqrt2", f"{h}*sqrt(2)"), (F(1, 3), co(h) + r"\sqrt3", f"{h}*sqrt(3)")])
            f, fe, an, v = rf"\dfrac{{1}}{{\sqrt{{{a * a}-x^2}}}}", f"1/sqrt({a * a}-x**2)", rf"\sin^{{-1}}\dfrac{{x}}{{{a}}}", th
            sw = {F(1, 6): F(1, 3), F(1, 3): F(1, 6), F(1, 4): F(1, 2)}[th]
            bad = [(sw, r"$\sin\dfrac{\pi}{6}=\dfrac12$, $\sin\dfrac{\pi}{4}=\dfrac{1}{\sqrt2}$, $\sin\dfrac{\pi}{3}=\dfrac{\sqrt3}{2}$ である."), (th / a, rf"$\dfrac{{1}}{{{a}}}$ がつくのは $\tan^{{-1}}$ の公式."), (sw / a, "公式の形と, 三角関数の値を確かめよう.")]
        else:
            a = h + 1
            th, B, Be = rng.choice([(F(1, 4), str(a), str(a)), (F(1, 3), co(a) + r"\sqrt3", f"{a}*sqrt(3)")])
            f, fe, an, v = rf"\dfrac{{1}}{{x^2+{a * a}}}", f"1/(x**2+{a * a})", rf"\dfrac{{1}}{{{a}}}\tan^{{-1}}\dfrac{{x}}{{{a}}}", th / a
            bad = [(th, rf"係数 $\dfrac{{1}}{{{a}}}$ を忘れていないか."), (F(1, 6) / a if th == F(1, 3) else F(1, 2) / a, r"$\tan\dfrac{\pi}{6}=\dfrac{1}{\sqrt3}$, $\tan\dfrac{\pi}{4}=1$, $\tan\dfrac{\pi}{3}=\sqrt3$ である."), (th / a ** 2, rf"かける係数は $\dfrac{{1}}{{{a}}}$.")]
        P = lambda z: (pi_tex(z), f"PI*{F(z).numerator}/{F(z).denominator}")                           # noqa: E731
        ok, bad, s1 = P(v), [(P(z)[0], w, P(z)[1]) for z, w in bad], f"={pi_tex(v)}"
    return Problem("公式を使う定積分", "標準", rf"定積分 ${INT(f, 0, B)}$ の値を求めよ.", ch(ok, bad), hints=["分母の形から, 使う公式を選ぶ.", rf"不定積分の1つは ${an}$."], solution=[rf"$\left[{an}\right]_0^{{{B}}}{s1}$."],
                   meta=dict(kind="int", f=fe, a="0", b=Be), graph=agraph(fe, 0, eval(Be, {"sqrt": lambda z: z ** 0.5})))


REGISTRY_IN = [
    ProblemType("in_poly", "整式", "基本", g_poly),
    ProblemType("in_pow", "根号・分数", "基本", g_pow),
    ProblemType("in_func", "三角関数・指数関数・1/x", "基本", g_func),
    ProblemType("in_lin", "f(ax+b)", "基本", g_lin),
    ProblemType("in_div", "和の形に直す", "標準", g_div),
    ProblemType("in_init", "積分定数の決定", "標準", g_init),
]
REGISTRY_DF = [
    ProblemType("df_sum", "長方形の面積の和", "基本", g_sum),
    ProblemType("df_prop", "定積分の性質", "基本", g_prop),
    ProblemType("df_def", "定義にしたがった計算", "標準", g_def),
    ProblemType("df_tri", "図形の面積の利用", "標準", g_tri),
]
REGISTRY_FT = [
    ProblemType("ft_calc", "定積分の計算", "基本", g_calc),
    ProblemType("ft_diff", "定積分で表された関数の導関数", "基本", g_dint),
    ProblemType("ft_eq", "定積分を含む等式", "標準", g_eq),
    ProblemType("ft_mean", "平均値の定理の c", "標準", g_mean),
]
REGISTRY_CA = [
    ProblemType("ca_func", "いろいろな関数", "基本", g_cfun),
    ProblemType("ca_sym", "偶関数・奇関数", "基本", g_sym),
    ProblemType("ca_lin", "f(ax+b)", "基本", g_clin),
    ProblemType("ca_para", "放物線と面積", "標準", g_para),
    ProblemType("ca_cub", "3次関数と面積", "標準", g_cub),
]
REGISTRY_FO = [
    ProblemType("fo_find", "公式の使い分け", "基本", g_find),
    ProblemType("fo_sec", "三角関数の逆数", "基本", g_sec),
    ProblemType("fo_split", "分数式の変形", "標準", g_split),
    ProblemType("fo_def", "定積分", "標準", g_fdef),
]


def tab_indefinite():
    render("indefinite", REGISTRY_IN, "演習 — 不定積分", IIA)


def tab_definite():
    render("definite", REGISTRY_DF, "演習 — 定積分の定義", IIA)


def tab_ftc():
    render("ftc", REGISTRY_FT, "演習 — 微分積分学の基本定理", IIA)


def tab_calc():
    render("intcalc", REGISTRY_CA, "演習 — 定積分の計算", IIA)


def tab_formulas():
    render("intformula", REGISTRY_FO, "演習 — いろいろな不定積分の公式", IIA)
