"""数学IIA 1章 1節 の演習(1. 関数とその性質, 1+. 関数の補足)

基本:式の代入 / 偶関数・奇関数 / 2次関数の値域 / 対数の値 / グラフの特徴 / 三角関数の相互関係 / 2倍角
標準:加法定理 / 積を和に直す / 三角関数の合成
meta は検算用。graph はダウンロード用 HTML の動かせるグラフ(worksheet.py)。
"""
from fractions import Fraction

from topics.courses import IIA
from topics.ex_core import Choice, Problem, ProblemType, Retry, fac, lin_tex, nz, pick, poly_tex, render, tex_fr

F = Fraction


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
                   meta=dict(kind="subst", expr=f"{a}*x**2+({b})*x+({c})", p=p),
                   graph=dict(kind="trace", fs=[[f"{a}*x**2+({b})*x+({c})", "f(x)"]], x=[p - 4, p + 4], t=p + 1, var=f"{p}+h の値"))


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
                   meta=dict(kind="parity", want=want),
                   graph=dict(kind="trace", sym=True, choose=True, fs=[[c.value, c.tex] for c in choices], x=[-3, 3], t=1.3))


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
                   meta=dict(kind="range", coef=(a, p, q), dom=(l, r)),
                   graph=dict(kind="trace", fs=[[f"{a}*(x-({p}))**2+({q})", "y"]], x=[l - 2, r + 2], t=l, dom=[l, r]))


def g_log(rng):
    a = rng.choice([2, 2, 3, 5])
    top = {2: 5, 3: 4, 5: 3}[a]
    m, n = rng.randint(1, min(3, top)), nz(rng, -top, top)
    if (m, n) == (1, 1) or m == n:
        raise Retry
    base, arg = a ** m, F(a) ** n
    v = F(n, m)
    cands = [(1 / v, "底と真数を逆にしていないか."),
             (-v, rf"$\dfrac{{1}}{{{a}^k}}={a}^{{-k}}$ の符号を確かめよう."),
             (F(n - m), "割り算になるのは真数ではなく指数. 引き算ではない."),
             (F(n), f"底は ${a}$ ではなく ${base}$." if m > 1 else "指数を確かめよう."),
             (F(n * m), "底の変換公式では, 底の指数は分母にくる."), (v + 1, "指数を数えなおそう.")]
    return Problem("対数の値", "基本", rf"$\log_{{{base}}}{tex_fr(arg)}$ の値を求めよ.", pick(v, cands),
                   hints=[rf"$\log_{{{base}}}{tex_fr(arg)}=y$ とおくと ${base}^y={tex_fr(arg)}$.", f"底と真数を, どちらも ${a}$ の累乗で表す."],
                   solution=[rf"$y=\log_{{{base}}}{tex_fr(arg)}$ とおくと ${base}^y={tex_fr(arg)}$."
                             + (rf" ${base}={a}^{{{m}}}$, " if m > 1 else " ") + rf"${tex_fr(arg)}={a}^{{{n}}}$ より ${a}^{{{'' if m == 1 else m}y}}={a}^{{{n}}}$.",
                             (rf"${m}y={n}$ より " if m > 1 else "よって ") + f"$y={tex_fr(v)}$."],
                   meta=dict(kind="value", expr=f"log({arg})/log({base})"),
                   graph=dict(kind="trace", fs=[[f"log(x)/log({base})", rf"\log_{{{base}}}x"]], x=[0, max(8, float(arg) * 1.2)], t=1))


def _prop_pool():
    """(関数の TeX, 性質, 計算式)"""
    r, pos = "実数全体", "$y>0$"
    return [("2^x", (r, pos, "増加する", "$(0,\\ 1)$"), "2**x"),
            (r"\left(\dfrac12\right)^x", (r, pos, "減少する", "$(0,\\ 1)$"), "0.5**x"),
            (r"\log_2 x", ("$x>0$", r, "増加する", "$(1,\\ 0)$"), "log(x)/log(2)"),
            (r"\log_{\frac12}x", ("$x>0$", r, "減少する", "$(1,\\ 0)$"), "log(x)/log(0.5)"),
            (r"\sqrt{x}", ("$x\\geqq 0$", "$y\\geqq 0$", "増加する", "$(0,\\ 0)$"), "sqrt(x)"),
            ("x^2", (r, "$y\\geqq 0$", "$y$ 軸に関して対称である", "$(0,\\ 0)$"), "x**2"),
            ("x^3", (r, r, "原点に関して対称で, 周期をもたない", "$(0,\\ 0)$"), "x**3"),
            (r"\sin x", (r, "$-1\\leqq y\\leqq 1$", "周期 $2\\pi$ をもつ", "$(0,\\ 0)$"), "sin(x)"),
            (r"\cos x", (r, "$-1\\leqq y\\leqq 1$", "周期 $2\\pi$ をもつ", "$(0,\\ 1)$"), "cos(x)"),
            (r"\tan x", ("$x\\neq\\dfrac{\\pi}{2}+m\\pi$ ($m$ は整数)", r, "周期 $\\pi$ をもつ", "$(0,\\ 0)$"), "tan(x)")]


def g_prop(rng):
    four = rng.sample(_prop_pool(), 4)
    tex, pr, _ = four[0]

    def desc(q):
        return f"定義域は{'' if q[0][0] != '$' else ' '}{q[0]}, 値域は{'' if q[1][0] != '$' else ' '}{q[1]}, グラフは点 {q[3]} を通り, {q[2]}"
    choices = [Choice(rf"y={t}", i == 0, why="" if i == 0 else f"この関数は, {desc(q)}.", value=e) for i, (t, q, e) in enumerate(four)]
    return Problem("グラフの特徴から関数を選ぶ", "基本",
                   f"次の性質をすべてもつ関数を選べ.\n\n定義域: {pr[0]}\n\n値域: {pr[1]}\n\nグラフは点 {pr[3]} を通る.\n\n"
                   + ("グラフは" if "対称" in pr[2] else "関数は" if "周期" in pr[2] else "関数はつねに") + f"{pr[2]}.",
                   choices, hints=["まず定義域と値域で候補をしぼる.", "次に, 通る点や増加・減少, 周期を比べる."],
                   solution=[f"$y={tex}$ は, {desc(pr)}."],
                   meta=dict(kind="prop", props=pr),
                   graph=dict(kind="trace", choose=True, fs=[[c.value, c.tex] for c in choices], x=[-7, 7], y=[-4, 4], t=1))


TRIPLES = [(3, 4, 5), (4, 3, 5), (5, 12, 13), (12, 5, 13), (8, 15, 17), (15, 8, 17)]
RANGES = {1: r"0<{t}<\dfrac{\pi}{2}", 2: r"\dfrac{\pi}{2}<{t}<\pi", 3: r"\pi<{t}<\dfrac{3\pi}{2}", 4: r"\dfrac{3\pi}{2}<{t}<2\pi"}


def angle(rng, quads=(1, 2, 3, 4)):
    """(象限, sin, cos) の値(分数)"""
    s, c, h = rng.choice(TRIPLES)
    q = rng.choice(quads)
    return q, F(s if q in (1, 2) else -s, h), F(c if q in (1, 4) else -c, h)


def quad(q, t):
    return RANGES[q].replace("{t}", t)


def _rad(s, c):
    from math import atan2, pi
    return atan2(s, c) % (2 * pi)


def g_rel(rng):
    q, s, c = angle(rng)
    given = rng.choice(["sin", "cos"])
    want = rng.choice(["tan", "cos" if given == "sin" else "sin"])
    val = dict(sin=s, cos=c, tan=s / c)
    g, v = val[given], val[want]
    other = "cos" if given == "sin" else "sin"
    cands = [(-v, rf"$\{other}\theta$ の符号を, $\theta$ の範囲から確かめよう."),
             ((1 / v, "分母と分子が逆になっていないか.") if want == "tan" else (1 - abs(g), rf"$\sin\theta+\cos\theta=1$ ではない. 2乗の和が $1$.")),
             ((g * val[other], rf"$\tan\theta$ は積ではなく $\dfrac{{\sin\theta}}{{\cos\theta}}$.") if want == "tan" else (v * v, "2乗のままになっていないか. 平方根をとろう.")),
             (val[other] if want == "tan" else s / c, "求める三角関数を確かめよう.")]
    sq = 1 - g * g
    sol = [rf"$\{other}^2\theta=1-\{given}^2\theta=1-\left({tex_fr(g)}\right)^2={tex_fr(sq)}$.",
           rf"${quad(q, chr(92) + 'theta')}$ では $\{other}\theta{'>' if val[other] > 0 else '<'}0$ なので, $\{other}\theta={tex_fr(val[other])}$."]
    if want == "tan":
        sol.append(rf"$\tan\theta=\dfrac{{\sin\theta}}{{\cos\theta}}={tex_fr(v)}$.")
    return Problem("三角関数の相互関係", "基本", rf"${quad(q, chr(92) + 'theta')}$, $\{given}\theta={tex_fr(g)}$ のとき, $\{want}\theta$ の値を求めよ.",
                   pick(v, cands), hints=[r"$\sin^2\theta+\cos^2\theta=1$ を使う.", rf"$\theta$ の範囲から $\{other}\theta$ の符号を決める."],
                   solution=sol, meta=dict(kind="trig", q=[q], given=[(given, g)], want=f"{want}(x)", v=v),
                   graph=dict(kind="circle", angles=[["θ", _rad(s, c)]], combos=[["θ", [1]]]))


def g_double(rng):
    q, s, c = angle(rng, (1, 2, 3, 4))
    given = rng.choice(["sin", "cos"])
    g, other, ov = (s, "cos", c) if given == "sin" else (c, "sin", s)
    want = rng.choice(["sin", "cos"])
    if want == "sin":
        v = 2 * s * c
        cands = [(-v, rf"$\{other}\alpha$ の符号を, $\alpha$ の範囲から確かめよう."), (s * c, "$\\sin 2\\alpha=2\\sin\\alpha\\cos\\alpha$ の $2$ を忘れていないか."),
                 (2 * s, "$\\sin 2\\alpha$ は $2\\sin\\alpha$ ではない."), (c * c - s * s, "それは $\\cos 2\\alpha$ の値.")]
        sol = [rf"$\{other}^2\alpha=1-\left({tex_fr(g)}\right)^2={tex_fr(ov * ov)}$ で, ${quad(q, chr(92) + 'alpha')}$ より $\{other}\alpha={tex_fr(ov)}$.",
               rf"$$\sin 2\alpha=2\sin\alpha\cos\alpha=2\cdot\left({tex_fr(s)}\right)\cdot\left({tex_fr(c)}\right)={tex_fr(v)}$$"]
    else:
        v = c * c - s * s
        f = r"1-2\sin^2\alpha" if given == "sin" else r"2\cos^2\alpha-1"
        num = rf"1-2\cdot\left({tex_fr(g)}\right)^2" if given == "sin" else rf"2\cdot\left({tex_fr(g)}\right)^2-1"
        cands = [(-v, rf"$\cos 2\alpha={f}$ の符号を確かめよう."), (2 * c, "$\\cos 2\\alpha$ は $2\\cos\\alpha$ ではない."),
                 (ov * ov if given == "sin" else c * c, rf"$\cos 2\alpha={f}$. もう一度公式を確かめよう."), (2 * s * c, "それは $\\sin 2\\alpha$ の値.")]
        sol = [rf"$$\cos 2\alpha={f}={num}={tex_fr(v)}$$"]
    return Problem("2倍角の公式", "基本", rf"${quad(q, chr(92) + 'alpha')}$, $\{given}\alpha={tex_fr(g)}$ のとき, $\{want} 2\alpha$ の値を求めよ.",
                   pick(v, cands), hints=[r"$\sin 2\alpha=2\sin\alpha\cos\alpha$" if want == "sin" else rf"$\cos 2\alpha={f}$",
                                          rf"$\alpha$ の範囲から $\{other}\alpha$ の符号を決める." if want == "sin" else rf"$\{given}\alpha$ だけで表した公式を選ぶと, 符号を考えなくてよい."],
                   solution=sol, meta=dict(kind="trig", q=[q], given=[(given, g)], want=f"{want}(2*x)", v=v),
                   graph=dict(kind="circle", angles=[["α", _rad(s, c)]], combos=[["α", [1]], ["2α", [2]]]))


# ------------------------------------------------------------
# 標準
# ------------------------------------------------------------
def g_add(rng):
    q1, s1, c1 = angle(rng, (1, 2))
    q2, s2, c2 = angle(rng, (1, 2))
    if abs(s1) == abs(s2) or abs(s1) == abs(c2):
        raise Retry
    fn, sg = rng.choice(["sin", "cos"]), rng.choice([1, -1])
    g1, g2 = rng.choice(["sin", "cos"]), rng.choice(["sin", "cos"])
    pm, mp = ("+", "-") if sg > 0 else ("-", "+")
    if fn == "sin":
        v, flip, mix = s1 * c2 + sg * c1 * s2, s1 * c2 - sg * c1 * s2, c1 * c2 - sg * s1 * s2
        f = rf"\sin\alpha\cos\beta{pm}\cos\alpha\sin\beta"
        num = [(s1, c2), (c1, s2)]
        mid = pm
    else:
        v, flip, mix = c1 * c2 - sg * s1 * s2, c1 * c2 + sg * s1 * s2, s1 * c2 + sg * c1 * s2
        f = rf"\cos\alpha\cos\beta{mp}\sin\alpha\sin\beta"
        num = [(c1, c2), (s1, s2)]
        mid = mp
    x = dict(sin=(s1, s2), cos=(c1, c2))[fn]
    cands = [(flip, "加法定理の真ん中の符号を確かめよう."), (mix, rf"それは $\{'cos' if fn == 'sin' else 'sin'}(\alpha{pm}\beta)$ の値."),
             (x[0] + sg * x[1], rf"$\{fn}(\alpha{pm}\beta)$ は $\{fn}\alpha{pm}\{fn}\beta$ ではない."), (-v, "$\\alpha$, $\\beta$ の範囲から, 符号を確かめよう.")]
    o = dict(sin="cos", cos="sin")
    V = dict(sin=(s1, s2), cos=(c1, c2))

    def par(t):
        return rf"\left({tex_fr(t)}\right)" if t < 0 else tex_fr(t)
    st = rf"${quad(q1, chr(92) + 'alpha')}$, ${quad(q2, chr(92) + 'beta')}$ で, $\{g1}\alpha={tex_fr(V[g1][0])}$, $\{g2}\beta={tex_fr(V[g2][1])}$ のとき, $\{fn}(\alpha{pm}\beta)$ の値を求めよ."
    return Problem("加法定理", "標準", st, pick(v, cands),
                   hints=[rf"$\{o[g1]}\alpha$ と $\{o[g2]}\beta$ を, 範囲に注意して求める.", rf"$\{fn}(\alpha{pm}\beta)={f}$"],
                   solution=[rf"$\sin^2\theta+\cos^2\theta=1$ と角の範囲から, $\{o[g1]}\alpha={tex_fr(V[o[g1]][0])}$, $\{o[g2]}\beta={tex_fr(V[o[g2]][1])}$.",
                             rf"$$\{fn}(\alpha{pm}\beta)={f}={par(num[0][0])}\cdot{par(num[0][1])}{mid}{par(num[1][0])}\cdot{par(num[1][1])}={tex_fr(v)}$$"],
                   meta=dict(kind="trig", q=[q1, q2], given=[(g1, V[g1][0]), (g2, V[g2][1])], want=f"{fn}(x{pm}y)", v=v),
                   graph=dict(kind="circle", angles=[["α", _rad(s1, c1)], ["β", _rad(s2, c2)]], combos=[["α", [1, 0]], ["β", [0, 1]], [f"α{'+' if sg > 0 else '−'}β", [1, sg]]]))


def g_prod(rng):
    a, b = rng.sample(range(1, 7), 2)
    kind = rng.choice(["sc", "cc", "ss"])
    if kind != "sc" and a < b:
        a, b = b, a

    def fn(name, k):
        return rf"\{name} {'' if k == 1 else k}x"

    def sm(h, n1, k1, sg, n2, k2):
        """h · {n1 k1x ± n2 k2x}(k2 < 0 のときは符号を直す)"""
        if k2 < 0:
            k2 = -k2
            sg = -sg if n2 == "sin" else sg
        body = f"{fn(n1, k1)}{'+' if sg > 0 else '-'}{fn(n2, k2)}"
        return rf"{h}\left({body}\right)" if h else body
    H = r"\dfrac12"
    n1, n2, nm, sg, h = {"sc": ("sin", "cos", "sin", 1, H), "cc": ("cos", "cos", "cos", 1, H), "ss": ("sin", "sin", "cos", -1, "-" + H)}[kind]
    u, w = a + b, a - b
    ok = sm(h, nm, u, sg, nm, w)
    no_h = sm("-" if h[0] == "-" else "", nm, u, sg, nm, w)
    wrong = [(sm(h, nm, u, -sg, nm, w), "2つの項の間の符号を, 加法定理から確かめよう."),
             (no_h, r"加法定理の2つの式を足す(引く)と, 積が2つ分になる. $\dfrac12$ を忘れていないか."),
             (sm(h, "cos" if nm == "sin" else "sin", u, sg, "cos" if nm == "sin" else "sin", w), rf"$\{nm}$ の加法定理を使う."),
             ]
    choices = [Choice(ok, True)] + [Choice(t, why=y) for t, y in wrong]
    base = {"sc": r"\sin\alpha\cos\beta=\dfrac12\{\sin(\alpha+\beta)+\sin(\alpha-\beta)\}", "cc": r"\cos\alpha\cos\beta=\dfrac12\{\cos(\alpha+\beta)+\cos(\alpha-\beta)\}",
            "ss": r"\sin\alpha\sin\beta=-\dfrac12\{\cos(\alpha+\beta)-\cos(\alpha-\beta)\}"}[kind]
    raw = rf"{h}\{{\{nm}({a}+{b})x{'+' if sg > 0 else '-'}\{nm}({a}-{b})x\}}"
    expr = f"{n1}({a}*x)*{n2}({b}*x)"
    val = f"{'-' if h[0] == '-' else ''}0.5*({nm}({u}*x){'+' if sg > 0 else '-'}{nm}(({w})*x))"
    return Problem("積を和に直す公式", "標準", rf"${fn(n1, a)}\,{fn(n2, b)}$ を, 和または差の形に直せ.", choices,
                   hints=[rf"${base}$", rf"$\alpha={'' if a == 1 else a}x$, $\beta={'' if b == 1 else b}x$ とする."],
                   solution=[rf"$${fn(n1, a)}\,{fn(n2, b)}={raw}={ok}$$"],
                   meta=dict(kind="identity", expr=expr, tex=[c.tex for c in choices]),
                   graph=dict(kind="trace", overlay=True, pi=True, x=[-6.3, 6.3], t=1, fs=[[expr, rf"{fn(n1, a)}\,{fn(n2, b)}"], [val, ok]]))


SYNTH = {(1, 3): F(1, 3), (3, 1): F(1, 6), (1, 1): F(1, 4), (-1, 3): F(2, 3), (-3, 1): F(5, 6), (-1, 1): F(3, 4),
         (1, -3): F(-1, 3), (3, -1): F(-1, 6), (1, -1): F(-1, 4)}          # 係数の2乗(符号つき) → α/π


def g_synth(rng):
    (A, B), al = rng.choice(list(SYNTH.items()))
    k = rng.randint(1, 3)
    r2 = abs(A) + abs(B)

    def co(n):
        """符号つき2乗 n の平方根 × k"""
        sq = abs(n) == 3
        body = (str(k) if k > 1 or not sq else "") + (r"\sqrt3" if sq else "")
        return ("-" if n < 0 else "+"), ("" if body == "1" else body)

    def rt(m2):
        return {4: str(2 * k), 2: (str(k) if k > 1 else "") + r"\sqrt2"}[m2]

    def ph(t):
        t = F(t)
        n = "" if abs(t.numerator) == 1 else abs(t.numerator)
        return rf"{'-' if t < 0 else '+'}\dfrac{{{n}\pi}}{{{t.denominator}}}"

    def full(rr, t):
        return rf"{rr}\sin\left(x{ph(t)}\right)"
    (sa, ca), (sb, cb) = co(A), co(B)
    f = rf"{'-' if sa == '-' else ''}{ca}\sin x{sb}{cb}\cos x"
    swap = F(1, 2) - al
    cands = [(full(rt(r2), swap), r"$\cos\alpha$ が $\sin x$ の係数, $\sin\alpha$ が $\cos x$ の係数に対応する. 逆にしていないか."),
             (full(rt(r2), -al), r"$\alpha$ の符号を確かめよう. 点 $(a,\ b)$ をかいて考える."),
             (full(str(r2 * k * k), al), r"$r=\sqrt{a^2+b^2}$ の平方根を忘れていないか."),
             (full(rt(r2), al - 1 if al > 0 else al + 1), r"点 $(a,\ b)$ がどの象限にあるかを確かめよう.")]
    ok = full(rt(r2), al)
    choices, seen = [Choice(ok, True)], {ok}
    for t, y in cands:
        if t not in seen and len(choices) < 4:
            seen.add(t)
            choices.append(Choice(t, why=y))
    if len(choices) < 4:
        raise Retry
    av = f"{'-' if A < 0 else ''}{k}*sqrt({abs(A)})"
    bv = f"{'-' if B < 0 else ''}{k}*sqrt({abs(B)})"
    at, bt = ("-" if A < 0 else "") + (ca or "1"), ("-" if B < 0 else "") + (cb or "1")

    def unit(n):
        sg = "-" if n < 0 else ""
        return sg + (r"\dfrac{1}{\sqrt2}" if r2 == 2 else r"\dfrac{\sqrt3}{2}" if abs(n) == 3 else r"\dfrac12")
    return Problem("三角関数の合成", "標準", rf"${f}$ を $r\sin(x+\alpha)$ ($r>0$, $-\pi<\alpha\leqq\pi$) の形に直せ.", choices,
                   hints=[r"$r=\sqrt{a^2+b^2}$ を求める.", r"$\cos\alpha=\dfrac{a}{r}$, $\sin\alpha=\dfrac{b}{r}$ となる $\alpha$ を, 点 $(a,\ b)$ の位置から求める."],
                   solution=[rf"$a={at}$, $b={bt}$ より $r=\sqrt{{a^2+b^2}}={rt(r2)}$.",
                             rf"$\cos\alpha={unit(A)}$, $\sin\alpha={unit(B)}$ より $\alpha={ph(al).lstrip('+')}$. よって ${f}={ok}$."],
                   meta=dict(kind="identity", expr=f"{av}*sin(x)+({bv})*cos(x)", tex=[c.tex for c in choices]),
                   graph=dict(kind="params", base=f"{av}*sin(x)+({bv})*cos(x)", curve="r*sin(x+α)", pi=True, view=[-6.3, 6.3, -7, 7],
                              params=[dict(name="r", min=0, max=7, step=0.01, init=1), dict(name="α", min=-3.14, max=3.14, step=0.01, init=0, pi=True)],
                              note="r と α を動かして, 2つのグラフを重ねよう."))


REGISTRY = [
    ProblemType("fn_subst", "式の代入 f(p+h)", "基本", g_subst),
    ProblemType("fn_parity", "偶関数・奇関数", "基本", g_parity),
    ProblemType("fn_range", "2次関数の値域", "基本", g_range),
    ProblemType("fn_log", "対数の値", "基本", g_log),
    ProblemType("fn_prop", "グラフの特徴から関数を選ぶ", "基本", g_prop),
    ProblemType("fn_rel", "三角関数の相互関係", "基本", g_rel),
    ProblemType("fn_double", "2倍角の公式", "基本", g_double),
    ProblemType("fn_add", "加法定理", "標準", g_add),
    ProblemType("fn_prod", "積を和に直す公式", "標準", g_prod),
    ProblemType("fn_synth", "三角関数の合成", "標準", g_synth),
]


def tab():
    render("function", REGISTRY, "関数とその性質", IIA)
