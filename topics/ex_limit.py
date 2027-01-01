"""数学IIA 1章 1節 の演習(1. 関数とその性質, 2. 関数の極限)

基本:式の代入 / 偶関数・奇関数 / 2次関数の値域 / 因数分解による極限 / 分数式の x→±∞
標準:有理化による極限 / √ を含む差の x→∞ / 片側からの極限 / 極限値から係数を決める
meta は検算用(式を Python の書き方で入れてある)。
"""
from fractions import Fraction

from topics.courses import IIA
from topics.ex_core import Choice, Problem, ProblemType, Retry, lin_tex, poly_tex, render, tex_fr

F = Fraction
INF = r"\infty"


def pick(correct, cands, tex=None):
    """正解と誤答の候補 [(値, 指摘)] から4択を作る。値が同じ候補は除く(値は Fraction か INF などの文字列)"""
    tex = tex or (lambda v: v if isinstance(v, str) else tex_fr(v))
    choices, seen = [Choice(tex(correct), True, value=correct)], [correct]
    for v, why in cands:
        if v in seen:
            continue
        seen.append(v)
        choices.append(Choice(tex(v), why=why, value=v))
        if len(choices) == 4:
            return choices
    raise Retry


def nz(rng, lo, hi, avoid=(0,)):
    return rng.choice([n for n in range(lo, hi + 1) if n not in avoid])


def fac(a):
    """因数 (x - a)"""
    return "x" if a == 0 else f"({lin_tex([(1, 'x')], -a)})"


# ------------------------------------------------------------
# 基本
# ------------------------------------------------------------
def g_subst(rng):
    a, b, c, p = rng.choice([1, 1, 2, 3, -1]), nz(rng, -5, 5), rng.randint(-4, 4), nz(rng, -3, 3)
    fp = a * p * p + b * p + c
    cands = [((fp, 1), "$f(p+h)$ は $f(p)+h$ ではない. $x$ のところすべてに $p+h$ を代入する."),
             ((fp, b, a), "$(p+h)^2=p^2+2ph+h^2$ の $2ph$ を忘れていないか."),
             ((fp, a * p + b, a), "$(p+h)^2$ の展開の真ん中の項は $ph$ ではなく $2ph$."),
             ((fp, 2 * a * p + b), "$h^2$ の項を忘れていないか.")]
    cands = [(v, w.replace("2ph", f"2\\cdot({p})h" if p < 0 else f"2\\cdot {p}h").replace("$ph$", f"${lin_tex([(p, 'h')])}$")
              .replace("p^2", f"({p})^2" if p < 0 else f"{p}^2").replace("p+h", f"{p}+h").replace("f(p)", f"f({p})")) for v, w in cands]
    f = poly_tex([c, b, a], "x")
    sub = lin_tex([(a, f"({p}+h)^2"), (b, f"({p}+h)")], c)
    return Problem("式の代入", "基本", rf"関数 $f(x)={f}$ について, $f({p}+h)$ を計算せよ.",
                   pick((fp, 2 * a * p + b, a), cands, lambda v: poly_tex(v, "h")),
                   hints=[rf"$f(x)$ の $x$ をすべて $({p}+h)$ におきかえる.", r"$(p+h)^2=p^2+2ph+h^2$ を使って展開する."],
                   solution=[rf"$$f({p}+h)={sub}={poly_tex([fp, 2 * a * p + b, a], 'h')}$$",
                             rf"(確かめ: $h=0$ とすると $f({p})={fp}$ になる.)"],
                   meta=dict(kind="subst", expr=f"{a}*x**2+({b})*x+({c})", p=p))


def _parity_pool(rng):
    k = rng.randint(1, 5)
    k2 = rng.randint(2, 4)
    odd = [(f"x^3+{k2}x", f"-x^3-{k2}x", f"x**3+{k2}*x"), (r"x\cos x", r"-x\cos x", "x*cos(x)"),
           (r"\dfrac{" + str(k) + "}{x}", r"-\dfrac{" + str(k) + "}{x}", f"{k}/x"), (r"\sin 2x", r"-\sin 2x", "sin(2*x)"),
           (r"x^2\sin x", r"-x^2\sin x", "x**2*sin(x)")]
    even = [(f"x^2-{k}", f"x^2-{k}", f"x**2-{k}"), (r"x\sin x", r"x\sin x", "x*sin(x)"), (f"|x|+{k}", f"|x|+{k}", f"Abs(x)+{k}"),
            (f"x^4-{k2}x^2", f"x^4-{k2}x^2", f"x**4-{k2}*x**2"), (r"\cos 3x", r"\cos 3x", "cos(3*x)")]
    neither = [(f"x^2+{k2}x", f"x^2-{k2}x", f"x**2+{k2}*x"), (f"x^3+{k}", f"-x^3+{k}", f"x**3+{k}"),
               (r"\sin x+\cos x", r"-\sin x+\cos x", "sin(x)+cos(x)"), ("2^x", "2^{-x}", "2**x"),
               (f"(x+{k})^2", f"(-x+{k})^2", f"(x+{k})**2")]
    return odd, even, neither


def g_parity(rng):
    odd, even, neither = _parity_pool(rng)
    want = rng.choice(["奇関数", "偶関数"])
    good, other = (odd, even) if want == "奇関数" else (even, odd)
    opp = "偶関数" if want == "奇関数" else "奇関数"
    tex, neg, expr = rng.choice(good)
    sgn = "-f(x)" if want == "奇関数" else "f(x)"
    n_other = rng.choice([1, 2])
    choices = [Choice(tex, True, value=expr)]
    choices += [Choice(t, why=rf"$f(-x)={m}$ で, {opp}である.", value=e) for t, m, e in rng.sample(other, n_other)]
    choices += [Choice(t, why=rf"$f(-x)={m}$ は, $f(x)$ とも $-f(x)$ とも一致しない.", value=e)
                for t, m, e in rng.sample(neither, 3 - n_other)]
    return Problem(f"{want}を選ぶ", "基本", f"次の関数 $f(x)$ のうち, {want}であるものを選べ.", choices,
                   hints=["$x$ を $-x$ におきかえて, $f(-x)$ を計算する.",
                          "$f(-x)=f(x)$ なら偶関数, $f(-x)=-f(x)$ なら奇関数. 奇関数どうしの積は偶関数, 偶関数と奇関数の積は奇関数."],
                   solution=[rf"$f(x)={tex}$ について $f(-x)={neg}={sgn}$ なので, {want}である."],
                   meta=dict(kind="parity", want=want))


def g_range(rng):
    a, p, q = rng.choice([1, 1, -1, -1, 2, -2]), rng.randint(-2, 3), rng.randint(-4, 4)
    l, r = p - rng.randint(1, 3), p + rng.randint(1, 3)
    fl, fr = a * (l - p) ** 2 + q, a * (r - p) ** 2 + q
    if fl == fr:
        raise Retry
    f = poly_tex([a * p * p + q, -2 * a * p, a], "x")
    far, near = (max(fl, fr), min(fl, fr)) if a > 0 else (min(fl, fr), max(fl, fr))

    def rg(u, v):
        return rf"{min(u, v)}\leqq y\leqq {max(u, v)}"
    ext = "最小値" if a > 0 else "最大値"
    choices = [Choice(rg(q, far), True, value=(min(q, far), max(q, far))),
               Choice(rg(near, far), why=rf"両端の値だけで決めていないか. 頂点 $x={p}$ は定義域に入っている."),
               Choice(rg(q, near), why="頂点から遠いほうの端の値を確かめよう."),
               Choice(rf"y\geqq {q}" if a > 0 else rf"y\leqq {q}", why="それは定義域が実数全体のときの値域. 定義域の両端も考える.")]
    sq = lin_tex([(a, f"{fac(p)}^2")], q)
    return Problem("2次関数の値域", "基本", rf"関数 $y={f}$ の定義域が ${l}\leqq x\leqq {r}$ のとき, 値域を求めよ.", choices,
                   hints=["平方完成して, 頂点を求める.", "頂点が定義域に入っているか確かめ, 頂点と両端の値を比べる."],
                   solution=[(rf"$y={f}={sq}$ より, " if sq != f else "") + rf"頂点は $({p},\ {q})$ で, 定義域に入っている.",
                             rf"$x={l}$ のとき $y={fl}$, $x={r}$ のとき $y={fr}$. よって $x={p}$ で{ext} ${q}$ をとり, 値域は ${rg(q, far)}$."],
                   meta=dict(kind="range", coef=(a, p, q), dom=(l, r)))


def g_factor(rng):
    k, a = rng.choice([1, 1, 2, 3]), rng.randint(-3, 3)
    b = nz(rng, -5, 5, (a,))
    c = nz(rng, -5, 5, (a, b))
    num, den = poly_tex([k * a * b, -k * (a + b), k], "x"), poly_tex([a * c, -(a + c), 1], "x")
    v = F(k * (a - b), a - c)
    lim = rf"\displaystyle\lim_{{x\to {a}}}"
    cands = [(F(k), "それは $x\\to\\infty$ のときの極限値(最高次の係数の比)."),
             (F(0), "分子が $0$ になるだけで答えを $0$ としていないか. 分母も $0$ になるので, 約分してから代入する."),
             (-v, "約分したあとの代入で, 符号を確かめよう."),
             (1 / v, "分母と分子が逆になっていないか."),
             (F(k * (a + b), a + c), "因数分解の符号を確かめよう: $x^2-(p+q)x+pq=(x-p)(x-q)$.") if a + c else (INF, "分母が $0$ になっても $\\infty$ とは限らない.")]
    top = (str(k) if k != 1 else "")
    return Problem("因数分解して約分する極限", "基本", rf"極限 ${lim}\dfrac{{{num}}}{{{den}}}$ を求めよ.", pick(v, cands),
                   hints=[rf"$x={a}$ を代入すると分母も分子も $0$ になる. どちらも ${fac(a)}$ を因数にもつ.", "因数分解して約分してから代入する."],
                   solution=[rf"$${lim}\dfrac{{{num}}}{{{den}}}=\lim_{{x\to {a}}}\dfrac{{{top}{fac(a)}{fac(b)}}}{{{fac(a)}{fac(c)}}}"
                             rf"=\lim_{{x\to {a}}}\dfrac{{{top}{fac(b)}}}{{{lin_tex([(1, 'x')], -c)}}}={tex_fr(v)}$$"],
                   meta=dict(kind="limit", at=a, side=0, expr=f"{k}*(x-({a}))*(x-({b}))/((x-({a}))*(x-({c})))"))


def over_x(top, b, c):
    """top + b/x + c/x^2"""
    s = "" if top is None else str(top)
    for n, d in ((b, "x"), (c, "x^2")):
        if n:
            s += ("-" if n < 0 else ("+" if s else "")) + rf"\dfrac{{{abs(n)}}}{{{d}}}"
    return s


def g_rational_inf(rng):
    sg = rng.choice([1, -1])
    p = rng.choice([0, 1, 2, 3, 4, 5, -1, -2, -3])
    q, b, c, d, e = nz(rng, 1, 4), nz(rng, -5, 5), nz(rng, -5, 5), nz(rng, -5, 5), nz(rng, -5, 5)
    num, den = poly_tex([c, b, p], "x"), poly_tex([e, d, q], "x")
    v = F(p, q)
    to = (r"\infty" if sg > 0 else r"-\infty")
    cands = [(F(0), "分母と分子の次数が同じときは $0$ にならない. 最高次の係数の比になる."),
             (F(c, e), "定数項の比は $x\\to 0$ のときの値. $x$ が大きいときは最高次の項が効く."),
             (F(b, d), "次数の最も高い項は $x^2$. $x$ の係数の比ではない."),
             (INF, "分子だけでなく分母も限りなく大きくなる. 分母と分子を $x^2$ で割ろう."),
             (-v, "$x\\to-\\infty$ でも $x^2$ は正. 符号は変わらない.")]
    return Problem("分数式の極限", "基本", rf"極限 $\displaystyle\lim_{{x\to {to}}}\dfrac{{{num}}}{{{den}}}$ を求めよ.", pick(v, cands),
                   hints=["分母の最高次 $x^2$ で, 分母と分子を割る.", r"$\dfrac1x\to 0$, $\dfrac{1}{x^2}\to 0$ を使う."],
                   solution=["分母と分子を $x^2$ で割ると, "
                             rf"$$\lim_{{x\to {to}}}\dfrac{{{over_x(p or None, b, c)}}}{{{over_x(q, d, e)}}}=\dfrac{{{p}}}{{{q}}}"
                             + ("" if q > 1 and v.denominator == q else f"={tex_fr(v)}") + "$$"],
                   meta=dict(kind="limit", at="oo" if sg > 0 else "-oo", side=0, expr=f"(({p})*x**2+({b})*x+({c}))/({q}*x**2+({d})*x+({e}))"))


# ------------------------------------------------------------
# 標準
# ------------------------------------------------------------
def g_root(rng):
    k, a, c = rng.choice([1, 2, 3, 4, -1, -2]), rng.randint(-3, 4), rng.randint(1, 5)
    b = c * c - k * a
    if b == 0:
        raise Retry
    inner = lin_tex([(k, "x")], b)
    xa = lin_tex([(1, "x")], -a)
    v = F(k, 2 * c)
    cands = [(F(1, 2 * c), rf"有理化したあとの分子は ${lin_tex([(k, 'x')], b - c * c)}$. $x$ の係数 ${k}$ を忘れていないか."),
             (F(k, c), rf"分母の $\sqrt{{{inner}}}+{c}$ は ${c}+{c}={2 * c}$ に近づく."),
             (F(0), "分母も $0$ になるので, 代入だけでは決まらない. 分子を有理化しよう."),
             (F(2 * c, k), "分母と分子が逆になっていないか."),
             (-v, "符号を確かめよう."), (F(2 * k, c), rf"分母は $2\times {c}$ になる.")]
    lim = rf"\displaystyle\lim_{{x\to {a}}}"
    factored = ("" if k == 1 else "-" if k == -1 else str(k)) + fac(a)
    fr = tex_fr(v)
    raw = rf"\dfrac{{{k}}}{{{c}+{c}}}"
    return Problem("有理化する極限", "標準", rf"極限 ${lim}\dfrac{{\sqrt{{{inner}}}-{c}}}{{{xa}}}$ を求めよ.", pick(v, cands),
                   hints=[rf"分母と分子に $\sqrt{{{inner}}}+{c}$ をかける.", rf"分子は $({inner})-{c * c}={factored}$ となり, ${fac(a)}$ で約分できる."],
                   solution=[rf"$${lim}\dfrac{{\sqrt{{{inner}}}-{c}}}{{{xa}}}=\lim_{{x\to {a}}}\dfrac{{({inner})-{c * c}}}{{{fac(a)}\left(\sqrt{{{inner}}}+{c}\right)}}$$",
                             rf"$$=\lim_{{x\to {a}}}\dfrac{{{factored}}}{{{fac(a)}\left(\sqrt{{{inner}}}+{c}\right)}}"
                             rf"=\lim_{{x\to {a}}}\dfrac{{{k}}}{{\sqrt{{{inner}}}+{c}}}={raw}={fr}$$"],
                   meta=dict(kind="limit", at=a, side=0, expr=f"(sqrt({k}*x+({b}))-{c})/(x-({a}))"))


def g_root_inf(rng):
    m, b, c = rng.choice([1, 1, 2, 3]), nz(rng, -6, 6), rng.randint(-3, 3)
    v = F(b, 2 * m)
    inner = poly_tex([c, b, m * m], "x")
    mx = lin_tex([(m, "x")])
    cands = [(F(0), "$\\infty-\\infty$ は $0$ とは限らない. 有理化してから調べる."),
             (F(b, m), rf"分母の根号の部分も ${m}$ に近づくので, 分母は ${m}+{m}={2 * m}$ になる."),
             (INF, "$\\infty-\\infty$ は $\\infty$ とは限らない. 有理化してから調べる."),
             (F(b), "分母が何に近づくかを確かめよう.")]
    num = lin_tex([(b, "x")], c)
    return Problem("根号を含む差の極限", "標準", rf"極限 $\displaystyle\lim_{{x\to\infty}}\left(\sqrt{{{inner}}}-{mx}\right)$ を求めよ.", pick(v, cands),
                   hints=[rf"分母を $1$ とみて, 分母と分子に $\sqrt{{{inner}}}+{mx}$ をかける.", "分母と分子を $x$ で割る. $x>0$ なので $x=\\sqrt{x^2}$."],
                   solution=[rf"$$\sqrt{{{inner}}}-{mx}=\dfrac{{({inner})-{m * m if m > 1 else ''}x^2}}{{\sqrt{{{inner}}}+{mx}}}=\dfrac{{{num}}}{{\sqrt{{{inner}}}+{mx}}}$$",
                             rf"分母と分子を $x\ (>0)$ で割ると, $$\lim_{{x\to\infty}}\dfrac{{{over_x(b, c, 0)}}}{{\sqrt{{{over_x(m * m, b, c)}}}+{m}}}"
                             rf"=\dfrac{{{b}}}{{{m}+{m}}}" + f"={tex_fr(v)}$$"],
                   meta=dict(kind="limit", at="oo", side=0, expr=f"sqrt({m * m}*x**2+({b})*x+({c}))-{m}*x"))


def g_side(rng):
    a, s = rng.randint(-3, 3), rng.choice([1, -1])
    b = nz(rng, -5, 5, (a,))
    v = F(s * (a - b))
    num = poly_tex([a * b, -(a + b), 1], "x")
    xa = lin_tex([(1, "x")], -a)
    pm = "+" if s > 0 else "-"
    to = f"{pm}0" if a == 0 else f"{a}{pm}0"
    ab = xa if s > 0 else f"-{fac(a)}"
    cands = [(-v, rf"$x{'>' if s > 0 else '<'}{a}$ のとき $|{xa}|={ab}$. 絶対値をはずす符号を確かめよう."),
             (F(0), "分母も $0$ に近づくので, 約分してから調べる."),
             (INF, rf"分子も $0$ に近づく. ${fac(a)}$ で約分できる."),
             (F(s * (a + b)), "因数分解の符号を確かめよう.")]
    res = fac(b) if s > 0 else rf"\{{-{fac(b)}\}}"
    return Problem("片側からの極限", "標準", rf"極限 $\displaystyle\lim_{{x\to {to}}}\dfrac{{{num}}}{{|{xa}|}}$ を求めよ.", pick(v, cands),
                   hints=[rf"$x\to {to}$ では $x{'>' if s > 0 else '<'}{a}$ なので, $|{xa}|={ab}$.", "絶対値をはずしてから, 因数分解して約分する."],
                   solution=[rf"$x{'>' if s > 0 else '<'}{a}$ のとき $|{xa}|={ab}$ なので, "
                             rf"$$\lim_{{x\to {to}}}\dfrac{{{fac(a)}{fac(b)}}}{{{ab}}}=\lim_{{x\to {to}}}{res}={tex_fr(v)}$$"],
                   meta=dict(kind="limit", at=a, side=s, expr=f"(x-({a}))*(x-({b}))/Abs(x-({a}))"))


def g_coef(rng):
    a = nz(rng, -3, 3)
    b = nz(rng, -5, 5, (0, a))
    L = a - b
    p, q = -(a + b), a * b
    if p == 0:
        raise Retry
    xa = lin_tex([(1, "x")], -a)
    cands = [((-p, q), "$(x-a)(x-b)$ を展開したときの $x$ の係数は $-(a+b)$."),
             ((-(a - b), -a * b), "もう1つの因数の符号を確かめよう."),
             ((p, -q), rf"$x={a}$ を代入して, 分子が $0$ になるか確かめよう."),
             ((-p, -q), rf"$x={a}$ を代入して, 分子が $0$ になるか確かめよう.")]

    def tex(v):
        return rf"p={v[0]},\ q={v[1]}"
    return Problem("極限値から係数を決める", "標準",
                   rf"等式 $\displaystyle\lim_{{x\to {a}}}\dfrac{{x^2+px+q}}{{{xa}}}={L}$ が成り立つように, 定数 $p$, $q$ の値を定めよ.",
                   pick((p, q), cands, tex),
                   hints=[rf"分母 $\to 0$ で極限値があるので, 分子 $\to 0$ でなければならない.", rf"分子は ${fac(a)}(x-b)$ と因数分解できる. 約分して極限値を $b$ で表す."],
                   solution=[rf"分母 $\to 0$ なので, 極限値があるためには 分子 $\to 0$ が必要である(分子 $=$ 分数式 $\times$ 分母 $\to {L}\times 0=0$). "
                             rf"よって分子は ${fac(a)}$ を因数にもち, $x^2+px+q={fac(a)}(x-b)$ と書ける.",
                             rf"$$\lim_{{x\to {a}}}\dfrac{{{fac(a)}(x-b)}}{{{xa}}}={a}-b={L}\quad\text{{より}}\quad b={b}$$",
                             rf"${fac(a)}{fac(b)}={poly_tex([q, p, 1], 'x')}$ より $p={p}$, $q={q}$. このとき, たしかに極限値は ${L}$ である."],
                   meta=dict(kind="coef", at=a, L=L))


REGISTRY = [
    ProblemType("lm_subst", "式の代入 f(p+h)", "基本", g_subst),
    ProblemType("lm_parity", "偶関数・奇関数", "基本", g_parity),
    ProblemType("lm_range", "2次関数の値域", "基本", g_range),
    ProblemType("lm_factor", "因数分解して約分する極限", "基本", g_factor),
    ProblemType("lm_ratinf", "分数式の極限(x → ±∞)", "基本", g_rational_inf),
    ProblemType("lm_root", "有理化する極限", "標準", g_root),
    ProblemType("lm_rootinf", "根号を含む差の極限", "標準", g_root_inf),
    ProblemType("lm_side", "片側からの極限", "標準", g_side),
    ProblemType("lm_coef", "極限値から係数を決める", "標準", g_coef),
]


def tab():
    render("limit", REGISTRY, "関数と極限", IIA)
