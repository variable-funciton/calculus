"""数学IIA 2章 1節 の演習(1. 接線と法線, 2. 関数の増減, 3. 極大と極小)

REGISTRY_TAN 基本:接線 / 法線 / 傾きが与えられた接線　標準:曲線の外の点から / 原点から
REGISTRY_INC 基本:3次関数の増減 / いろいろな関数の増減　標準:つねに増加する条件
REGISTRY_EXT 基本:3次関数の極値 / 4次関数の極値　標準:いろいろな関数の極値 / 係数の決定 / 実数解の個数
meta は検算用。graph はダウンロード用 HTML の動かせるグラフ(worksheet.py)。
"""
from fractions import Fraction

from topics.appl_extrema import sign_table
from topics.courses import IIA
from topics.ex_core import Problem, ProblemType, Retry, fac, lin_tex, nz, pick, poly_tex, render, tex_fr
from topics.ex_derivative import ex, par, pd, pv
from topics.ex_trig import four

F = Fraction


def line(m, k):
    """直線 y = mx + k"""
    return "y=" + lin_tex([(F(m), "x")], F(k))


def through(m, x0, y0):
    """傾き m で点 (x0, y0) を通る直線の (m, k)"""
    return (F(m), F(y0) - F(m) * F(x0))


def pt(x, y):
    return rf"\left({x},\ {y}\right)" if "frac" in f"{x}{y}" else rf"({x},\ {y})"


def tgraph(e, d, t, x, **k):
    return dict(kind="tangent", e=e, d=d, t=t, x=list(x), **k)


# ------------------------------------------------------------
# 1. 接線と法線
# ------------------------------------------------------------
def _curve(rng):
    """(式の TeX, 導関数の TeX, x の値(TeX), 接点の x, y, 傾き, 式, 導関数の式, 図の範囲)。接点と傾きは分数"""
    k = rng.randint(2, 5)
    kind = rng.choice(["poly", "poly", "poly", "exp", "log", "sin", "root", "inv"])
    if kind == "poly":
        c = [rng.randint(-4, 4), rng.randint(-4, 4), rng.randint(-3, 3), rng.choice([0, 1, 1])]
        if c[3] == 0 and c[2] == 0:
            raise Retry
        a = nz(rng, -2, 3)
        d = pd(c)
        return poly_tex(c, "x"), poly_tex(d, "x"), a, a, pv(c, a), pv(d, a), ex(c), ex(d), (a - 3, a + 3)
    if kind == "exp":
        return rf"e^{{{k}x}}", rf"{k}e^{{{k}x}}", 0, 0, 1, k, f"exp({k}*x)", f"{k}*exp({k}*x)", (-1.5, 1)
    if kind == "log":
        return rf"{k}\log x", rf"\dfrac{{{k}}}{{x}}", 1, 1, 0, k, f"{k}*log(x)", f"{k}/x", (0.05, 4)
    if kind == "sin":
        return rf"\sin {k}x", rf"{k}\cos {k}x", 0, 0, 0, k, f"sin({k}*x)", f"{k}*cos({k}*x)", (-2, 2)
    if kind == "root":
        return r"\sqrt{x}", r"\dfrac{1}{2\sqrt{x}}", k * k, k * k, k, F(1, 2 * k), "sqrt(x)", "1/(2*sqrt(x))", (0.05, 2 * k * k)
    a = rng.choice([1, 2, -1, -2])
    return rf"\dfrac{{{k}}}{{x}}", rf"-\dfrac{{{k}}}{{x^2}}", a, a, F(k, a), F(-k, a * a), f"{k}/x", f"-{k}/x**2", (0.2, 5) if a > 0 else (-5, -0.2)


def g_tangent(rng):
    f, d, at, a, b, m, e, de, rg = _curve(rng)
    if m == 0:
        raise Retry
    ok = through(m, a, b)
    cands = [((F(m), F(b)), rf"$y=f({at})+f'({at})x$ ではない. 点 ${pt(at, tex_fr(b))}$ を通る直線にする.") if a else ((F(m), F(b) + 1), "接点の $y$ 座標を確かめよう."),
             (through(-m, a, b), "傾きの符号を確かめよう."), (through(F(-1) / m, a, b), "それは法線の方程式."), ((F(m), F(b) + F(m) * a), rf"$y-f({at})=f'({at})(x-{par(str(at))})$ を展開するときの符号を確かめよう."), ((F(m) + 1, ok[1]), "傾きを確かめよう."), ((F(m), ok[1] - 1), "計算を確かめよう.")]
    return Problem("接線の方程式", "基本", rf"曲線 $y={f}$ 上の, $x={at}$ の点における接線の方程式を求めよ.", pick(ok, cands, lambda v: line(*v)),
                   hints=[r"接線は $y-f(a)=f'(a)(x-a)$.", rf"$y'={d}$. 接点は ${pt(at, tex_fr(b))}$."],
                   solution=[rf"接点は ${pt(at, tex_fr(b))}$. $y'={d}$ より, 傾きは ${tex_fr(m)}$.", rf"接線は $y{'-' if F(b) >= 0 else '+'}{tex_fr(abs(F(b)))}={tex_fr(m)}{par(lin_tex([(1, 'x')], -F(a))) if a else 'x'}$, すなわち ${line(*ok)}$.".replace("$y-0=", "$y=")],
                   meta=dict(kind="line", f=e, a=str(a)), graph=tgraph(e, de, float(a), rg))


def g_normal(rng):
    f, d, at, a, b, m, e, de, rg = _curve(rng)
    if m == 0:
        raise Retry
    n = F(-1) / F(m)
    ok = through(n, a, b)
    if ok[1].denominator > 6 or F(m).denominator > 1 and abs(ok[1]) > 30:
        raise Retry
    cands = [(through(m, a, b), "それは接線の方程式. 法線の傾きは $-\\dfrac{1}{f'(a)}$."), (through(-n, a, b), "垂直な2直線の傾きの積は $-1$. 負の符号を確かめよう."), (through(-F(m), a, b), "傾きの符号を変えるだけでなく, 逆数にもする."),
             ((n, F(b)) if a else (n, F(b) + 1), "接点を通る直線にする."), ((n, ok[1] + 1), "計算を確かめよう."), ((n, ok[1] - 2), "計算を確かめよう.")]
    return Problem("法線の方程式", "基本", rf"曲線 $y={f}$ 上の, $x={at}$ の点における法線の方程式を求めよ.", pick(ok, cands, lambda v: line(*v)),
                   hints=[r"法線は接点を通り, 傾きは $-\dfrac{1}{f'(a)}$.", rf"$y'={d}$. 接点は ${pt(at, tex_fr(b))}$."],
                   solution=[rf"接点は ${pt(at, tex_fr(b))}$. $y'={d}$ より接線の傾きは ${tex_fr(m)}$ なので, 法線の傾きは ${tex_fr(n)}$.", rf"点 ${pt(at, tex_fr(b))}$ を通るので, 法線は ${line(*ok)}$."],
                   meta=dict(kind="normal", f=e, a=str(a)), graph=tgraph(e, de, float(a), rg, normal=True))


def g_parallel(rng):
    a, b, c = rng.choice([1, 1, 2, -1]), rng.randint(-4, 4), rng.randint(-4, 4)
    t = nz(rng, -3, 3)
    m = 2 * a * t + b
    if m == 0:
        raise Retry
    f, d = [c, b, a], [b, 2 * a]
    k = c - a * t * t
    other = k + nz(rng, -4, 4)
    cands = [((F(m), F(pv(f, t))), "接点の $y$ 座標を, そのまま $y$ 切片にしていないか."), ((F(m), F(-k) if k else F(t)), "$y$ 切片の符号を確かめよう."), ((F(m), F(c)), "接点を求めてから, その点を通る直線にする."), ((F(m), F(k + 2)), "計算を確かめよう."), ((F(-m), F(k)), "平行な直線の傾きは等しい.")]
    return Problem("傾きが与えられた接線", "基本", rf"曲線 $y={poly_tex(f, 'x')}$ の接線で, 直線 ${line(m, other)}$ に平行なものの方程式を求めよ.", pick((F(m), F(k)), cands, lambda v: line(*v)),
                   hints=[rf"平行なので, 傾きは ${m}$. $y'={m}$ となる $x$ を求める.", "接点の座標を求めて, 直線の方程式をつくる."],
                   solution=[rf"$y'={poly_tex(d, 'x')}={m}$ より $x={t}$. 接点は ${pt(t, pv(f, t))}$.", rf"接線は ${line(m, k)}$."],
                   meta=dict(kind="touch", f=ex(f), t=t), graph=tgraph(ex(f), ex(d), 0, (t - 4, t + 4), goal=m))


def g_outside(rng):
    t1, t2 = sorted(rng.sample(range(-3, 5), 2))
    if (t1 + t2) % 2:
        raise Retry
    c = rng.randint(-3, 3)                                   # y = x^2 + c, 接点 t1, t2。交点 P = ((t1+t2)/2, t1 t2 + c)
    p, q = (t1 + t2) // 2, t1 * t2 + c
    f = [c, 0, 1]
    if p == 0 and rng.random() < 0.5 or 0 in (t1, t2):
        raise Retry

    def L(t):
        return (F(2 * t), F(c - t * t))

    def tex(v):
        return ",\\ ".join(line(*z) for z in v)
    wrong = [((L(-t2), L(-t1)), "$t$ についての2次方程式の因数分解の符号を確かめよう."), ((through(2 * p, p, q), through(-2 * p, p, q)) if p else ((F(1), F(q)), (F(-1), F(q))), rf"点 ${pt(p, q)}$ は曲線の上にない. $y'$ に $x={p}$ を代入しても傾きは求められない."),
             (tuple((F(2 * t), F(c + t * t)) for t in (t1, t2)), "接線の方程式を展開するときの符号を確かめよう."), (tuple((F(t), F(q - t * p)) for t in (t1, t2)), "$t$ は接点の $x$ 座標で, 傾きは $2t$.")]
    ok = (L(t1), L(t2))
    wrong = [w for w in wrong if set(w[0]) != set(ok)]
    return Problem("曲線の外の点から引いた接線", "標準", rf"点 ${pt(p, q)}$ から曲線 $y={poly_tex(f, 'x')}$ に引いた接線の方程式をすべて求めよ.", pick(ok, wrong, tex),
                   hints=[rf"接点を ${pt('t', poly_tex(f, 't'))}$ とおく.", rf"接線が点 ${pt(p, q)}$ を通る条件から, $t$ の方程式をつくる."],
                   solution=[rf"接点を ${pt('t', poly_tex(f, 't'))}$ とおくと, 接線は $y-{par(poly_tex(f, 't'))}=2t(x-t)$, すなわち $y=2tx-t^2{'' if c == 0 else '+' if c > 0 else '-'}{'' if c == 0 else abs(c)}$.",
                             rf"点 ${pt(p, q)}$ を通るので ${poly_tex([t1 * t2, -(t1 + t2), 1], 't')}=0$. よって $t={t1},\ {t2}$.", rf"接線は ${tex(ok)}$."],
                   meta=dict(kind="outside", f=ex(f), p=p, q=q), graph=tgraph(ex(f), "2*x", 0, (min(t1, p) - 2, max(t2, p) + 2), P=[p, q]))


def g_origin(rng):
    k = rng.randint(2, 6)
    c = rng.randint(1, 4)
    K = "" if c == 1 else str(c)
    f, d, cond, t, ok, wrong, e, de, rg, t0 = rng.choice([
        (rf"e^{{{k}x}}", rf"{k}e^{{{k}x}}", rf"-e^{{{k}t}}=-{k}te^{{{k}t}}", rf"\dfrac{{1}}{{{k}}}", f"{k}ex", [(f"{k}x", "$t$ の値を傾きの式に代入しよう."), ("ex", rf"$(e^{{{k}x}})'={k}e^{{{k}x}}$ の ${k}$ を忘れていないか."), (rf"\dfrac{{e}}{{{k}}}x", "接点の $x$ 座標と傾きを取りちがえていないか.")],
         f"exp({k}*x)", f"{k}*exp({k}*x)", (-0.6, 0.8), 0),
        (rf"{K}\log x", rf"\dfrac{{{c}}}{{x}}", rf"-{K}\log t=-{c}", "e", rf"\dfrac{{{c}}}{{e}}x", [(f"{K}ex", r"傾きは $\dfrac{1}{t}$ に比例する. 逆数にしていないか."), (f"{K}x", "$t$ の値を傾きの式に代入しよう."), (rf"-\dfrac{{{c}}}{{e}}x", "傾きの符号を確かめよう.")],
         f"{c}*log(x)", f"{c}/x", (0.05, 6), 1),
        (rf"x^2+{k * k}", "2x", rf"-(t^2+{k * k})=-2t^2", rf"\pm {k}", rf"\pm {2 * k}x", [(rf"\pm {k}x", "$t$ は接点の $x$ 座標で, 傾きは $2t$."), (f"{2 * k}x", "$t$ の2次方程式の解はもう1つある."), (rf"\pm {2 * k * k}x", "$t^2$ と $t$ を取りちがえていないか.")],
         f"x**2+{k * k}", "2*x", (-k - 3, k + 3), 0),
        (rf"\sqrt{{x-{c}}}", rf"\dfrac{{1}}{{2\sqrt{{x-{c}}}}}", rf"-\sqrt{{t-{c}}}=-\dfrac{{t}}{{2\sqrt{{t-{c}}}}}", str(2 * c), (rf"\dfrac{{1}}{{2\sqrt{{{c}}}}}x" if c not in (1, 4) else rf"\dfrac{{1}}{{{2 if c == 1 else 4}}}x"),
         [(rf"\dfrac{{1}}{{{2 * c + 1}}}x", "$t$ の値を傾きの式に代入しよう."), (rf"\dfrac{{1}}{{{2 * c + 3}}}x", "$t$ の方程式を確かめよう."), (f"{2 * c}x", "$t$ は接点の $x$ 座標で, 傾きではない.")],
         f"sqrt(x-{c})", f"1/(2*sqrt(x-{c}))", (c + 0.01, 4 * c + 2), c + 0.5),
    ])
    return Problem("原点から引いた接線", "標準", rf"原点から曲線 $y={f}$ に引いた接線の方程式を求めよ.", four("y=" + ok, [("y=" + w, y) for w, y in wrong]),
                   hints=[r"接点を $(t,\ f(t))$ とおくと, 接線は $y-f(t)=f'(t)(x-t)$.", r"原点を通るので, $x=0$, $y=0$ を代入する: $-f(t)=-tf'(t)$."],
                   solution=[rf"$y'={d}$. 接点の $x$ 座標を $t$ とすると, 原点を通る条件は ${cond}$. よって $t={t}$.", rf"傾き $f'(t)$ を求めて, 接線は $y={ok}$."],
                   meta=dict(kind="origin", f=e), graph=tgraph(e, de, t0, rg, P=[0, 0]))


# ------------------------------------------------------------
# 2. 関数の増減
# ------------------------------------------------------------
def cubic(rng):
    """極値の点が整数 p < q の3次関数 (係数 [c0, c1, c2, c3], p, q)"""
    p, q = sorted(rng.sample(range(-3, 5), 2))
    s = rng.choice([1, 1, -1])
    k = rng.randint(-5, 5)
    if (p + q) % 2:                                          # f' = 6s(x-p)(x-q)
        return [k, 6 * s * p * q, -3 * s * (p + q), 2 * s], p, q, 6 * s
    return [k, 3 * s * p * q, -3 * s * (p + q) // 2, s], p, q, 3 * s


def prod_tex(s, p, q):
    """s(x-p)(x-q)。0 を含むときは x を前に出す"""
    a, b = (p, q) if p == 0 or q != 0 else (q, p)
    return f"{s}{fac(a)}{fac(b)}"


def dgraph(f, d, x, t, pi=False, **k):
    return dict(kind="deriv", e=f, d=d, x=list(x), t=t, pi=pi, **k)


def g_inc_cubic(rng):
    c, p, q, s = cubic(rng)
    up = rng.random() < 0.5
    outer = (s > 0) == up                                    # 求める区間が外側の2つか
    o, i = rf"x\leqq {p},\ {q}\leqq x", rf"{p}\leqq x\leqq {q}"
    no, ni = rf"x\leqq {-q},\ {-p}\leqq x", rf"{-q}\leqq x\leqq {-p}"
    word, anti = ("増加", "減少") if up else ("減少", "増加")
    ok, sw = (o, i) if outer else (i, o)
    wrong = [(sw, rf"そこでは{anti}する. $f'(x)$ の符号を確かめよう.")]
    if -p != q:
        wrong += [(no if outer else ni, "因数分解の符号を確かめよう."), (ni if outer else no, "因数分解と, $f'(x)$ の符号を確かめよう.")]
    wrong += [(rf"x\leqq {p}" if outer else rf"x\leqq {q}", "区間の両側をそれぞれ調べよう."), (rf"{q}\leqq x" if outer else rf"{p}\leqq x", "区間の両側をそれぞれ調べよう.")]
    d = pd(c)
    sg = [1, -1, 1] if s > 0 else [-1, 1, -1]
    return Problem("3次関数の増減", "基本", rf"関数 $f(x)={poly_tex(c, 'x')}$ が{word}する区間を求めよ.", four(ok, wrong),
                   hints=[rf"$f'(x)={poly_tex(d, 'x')}$ を因数分解する.", f"$f'(x){'>' if up else '<'}0$ となる範囲を求める."],
                   solution=[rf"$f'(x)={poly_tex(d, 'x')}={prod_tex(s, p, q)}$.", "$$" + sign_table([str(p), str(q)], sg, [("0", str(pv(c, p))), ("0", str(pv(c, q)))]) + "$$", rf"よって, {word}する区間は ${ok}$."],
                   meta=dict(kind="interval", f=ex(c), up=up), graph=dgraph(ex(c), ex(d), (p - 2, q + 2), p))


def _trans(rng):
    """増加する区間が1つの関数:(f, f', 定義域, 増加する区間, 減少する区間など誤答, 表の引数, 式, 導関数の式, 図の範囲, 極値の種類, 極値の x, 値)"""
    k = rng.randint(2, 5)
    return rng.choice([
        dict(f=rf"xe^{{-{k}x}}", d=rf"(1-{k}x)e^{{-{k}x}}", dom="", inc=rf"x\leqq\dfrac{{1}}{{{k}}}", dec=rf"\dfrac{{1}}{{{k}}}\leqq x", bad=[rf"x\leqq {k}", rf"{k}\leqq x"], at=rf"\dfrac{{1}}{{{k}}}", val=rf"\dfrac{{1}}{{{k}e}}", mx=True,
             vals=[rf"\dfrac{{1}}{{{k}}}", rf"\dfrac{{e}}{{{k}}}"], e=f"x*exp(-{k}*x)", de=f"(1-{k}*x)*exp(-{k}*x)", rg=(-0.3, 2)),
        dict(f=rf"x-{k}\log x", d=rf"1-\dfrac{{{k}}}{{x}}=\dfrac{{x-{k}}}{{x}}", dom=" $(x>0)$", inc=rf"{k}\leqq x", dec=rf"0<x\leqq {k}", bad=[rf"\dfrac{{1}}{{{k}}}\leqq x", rf"0<x\leqq\dfrac{{1}}{{{k}}}"], at=str(k), val=rf"{k}-{k}\log {k}", mx=False,
             vals=[str(k), rf"{k}+{k}\log {k}"], e=f"x-{k}*log(x)", de=f"1-{k}/x", rg=(0.05, 3 * k)),
        dict(f=rf"\dfrac{{\log x}}{{x^{k}}}", d=rf"\dfrac{{1-{k}\log x}}{{x^{k + 1}}}", dom=" $(x>0)$", inc=rf"0<x\leqq e^{{\frac{{1}}{{{k}}}}}", dec=rf"e^{{\frac{{1}}{{{k}}}}}\leqq x", bad=[rf"0<x\leqq e^{{{k}}}", rf"e^{{{k}}}\leqq x"],
             at=rf"e^{{\frac{{1}}{{{k}}}}}", val=rf"\dfrac{{1}}{{{k}e}}", mx=True, vals=[rf"\dfrac{{1}}{{{k}}}", rf"\dfrac{{1}}{{e}}"], e=f"log(x)/x**{k}", de=f"(1-{k}*log(x))/x**{k + 1}", rg=(0.6, 4)),
        dict(f=rf"x^{k}\log x", d=rf"x^{{{k - 1}}}({k}\log x+1)".replace("^{1}", ""), dom=" $(x>0)$", inc=rf"e^{{-\frac{{1}}{{{k}}}}}\leqq x", dec=rf"0<x\leqq e^{{-\frac{{1}}{{{k}}}}}", bad=[rf"1\leqq x", rf"e^{{-{k}}}\leqq x"],
             at=rf"e^{{-\frac{{1}}{{{k}}}}}", val=rf"-\dfrac{{1}}{{{k}e}}", mx=False, vals=[rf"\dfrac{{1}}{{{k}e}}", rf"-\dfrac{{1}}{{{k}}}"], e=f"x**{k}*log(x)", de=f"x**{k - 1}*({k}*log(x)+1)", rg=(0.02, 1.5)),
        dict(f=rf"e^x-{k}x", d=rf"e^x-{k}", dom="", inc=rf"\log {k}\leqq x", dec=rf"x\leqq\log {k}", bad=[rf"{k}\leqq x", rf"0\leqq x"], at=rf"\log {k}", val=rf"{k}-{k}\log {k}", mx=False,
             vals=[str(k), rf"{k}\log {k}"], e=f"exp(x)-{k}*x", de=f"exp(x)-{k}", rg=(-2, 3)),
    ])


def _ttab(r):
    dom0 = "x>0" in r["dom"]
    sg = [1, -1] if r["mx"] else [-1, 1]
    return "$$" + sign_table((["(0)"] if dom0 else []) + [r["at"]], sg, ([("", "")] if dom0 else []) + [("0", r["val"])], left=not dom0) + "$$"


def g_inc_trans(rng):
    r = _trans(rng)
    up = rng.random() < 0.6
    word, ok, sw = ("増加", r["inc"], r["dec"]) if up else ("減少", r["dec"], r["inc"])
    return Problem("いろいろな関数の増減", "基本", rf"関数 $f(x)={r['f']}${r['dom']} が{word}する区間を求めよ.",
                   four(ok, [(sw, "$f'(x)$ の符号を確かめよう. 増加と減少が逆になっている."), (r["bad"][0], rf"$f'(x)=0$ となる $x$ を確かめよう."), (r["bad"][1], rf"$f'(x)=0$ となる $x$ を確かめよう.")]),
                   hints=["$f'(x)$ を求めて, $f'(x)=0$ となる $x$ をさがす.", "つねに正の部分($e^x$ や $x^2$ など)は, 符号に関係しない."],
                   solution=[rf"$f'(x)={r['d']}$.", _ttab(r), rf"よって, {word}する区間は ${ok}$."], meta=dict(kind="interval", f=r["e"], up=up), graph=dgraph(r["e"], r["de"], r["rg"], sum(r["rg"]) / 2))


def g_mono(rng):
    k = rng.randint(1, 4)
    sw = rng.random() < 0.5                                  # 係数の置きかた
    if sw:                                                   # x^3 + ax^2 + 3k^2 x:D/4 = a^2 - 9k^2
        f, d, D, ok, e = rf"x^3+ax^2+{3 * k * k}x", rf"3x^2+2ax+{3 * k * k}", rf"a^2-{9 * k * k}", 3 * k, f"x**3+a*x**2+{3 * k * k}*x"
        bad = k
    else:                                                    # x^3 + 3ax^2 + 3k^2 x:D/4 = 9a^2 - 9k^2
        f, d, D, ok, e = rf"x^3+3ax^2+{3 * k * k}x", rf"3x^2+6ax+{3 * k * k}", rf"9a^2-{9 * k * k}", k, f"x**3+3*a*x**2+{3 * k * k}*x"
        bad = 3 * k
    return Problem("つねに増加する条件", "標準", rf"関数 $f(x)={f}$ がつねに増加するような, 定数 $a$ の値の範囲を求めよ.",
                   four(rf"-{ok}\leqq a\leqq {ok}", [(rf"a\leqq -{ok},\ {ok}\leqq a", "判別式の不等号の向きを確かめよう. $f'(x)$ の符号が変わらない条件は, 判別式が $0$ 以下."), (rf"-{bad}\leqq a\leqq {bad}", "判別式の計算を確かめよう."),
                                                        (rf"-{ok}<a<{ok}", rf"$a=\pm {ok}$ のとき, $f'(x)=0$ となるのは1点だけで, $f(x)$ はつねに増加する.")]),
                   hints=[rf"$f'(x)={d}$ がつねに $0$ 以上になればよい.", "2次方程式 $f'(x)=0$ の判別式を使う."],
                   solution=[rf"$f'(x)={d}$. $x^2$ の係数が正なので, つねに $f'(x)\geqq 0$ となる条件は $\dfrac D4={D}\leqq 0$.", rf"よって $-{ok}\leqq a\leqq {ok}$. ($a=\pm {ok}$ のとき $f'(x)=0$ となるのは1点だけなので, つねに増加する.)"],
                   meta=dict(kind="mono", e=e, ok=ok), graph=dict(kind="params", curve=e, view=[-4 * k, 4 * k, -8 * k ** 3, 8 * k ** 3], params=[dict(name="a", min=-2 * ok, max=2 * ok, step=ok / 4, init=1.5 * ok)],
                                                                          note="a を動かして, 山と谷がなくなる範囲をさがそう."))


# ------------------------------------------------------------
# 3. 極大と極小
# ------------------------------------------------------------
def mm(M, p, m, q):
    """極大値 M (x = p), 極小値 m (x = q)"""
    return rf"\text{{極大値}}\ {M}\ (x={p}),\ \text{{極小値}}\ {m}\ (x={q})"


def g_ext_cubic(rng):
    c, p, q, s = cubic(rng)
    a, b = (p, q) if s > 0 else (q, p)                       # a で極大, b で極小
    M, m = pv(c, a), pv(c, b)
    d = pd(c)
    sg = [1, -1, 1] if s > 0 else [-1, 1, -1]
    cands = [(mm(m, b, M, a), "極大と極小が逆になっていないか. $f'(x)$ の符号の変化を確かめよう."), (mm(a, M, b, m), "極値は $x$ の値ではなく, $f(x)$ の値."),
             (mm(pv(c, -a), -a, pv(c, -b), -b), "因数分解の符号を確かめよう."), (mm(-M, a, -m, b), "$f(x)$ に代入した値の符号を確かめよう."), (mm(M + 1, a, m + 1, b), "$f(x)$ に代入した値を確かめよう.")]
    return Problem("3次関数の極値", "基本", rf"関数 $f(x)={poly_tex(c, 'x')}$ の極値を求めよ.", four(mm(M, a, m, b), cands),
                   hints=[rf"$f'(x)={poly_tex(d, 'x')}=0$ を解く.", "増減表をつくり, $f'(x)$ の符号の変化を調べる."],
                   solution=[rf"$f'(x)={poly_tex(d, 'x')}={prod_tex(s, p, q)}$.", "$$" + sign_table([str(p), str(q)], sg, [("0", str(pv(c, p))), ("0", str(pv(c, q)))]) + "$$", rf"よって, $x={a}$ で極大値 ${M}$, $x={b}$ で極小値 ${m}$ をとる."],
                   meta=dict(kind="ext2", f=ex(c), a=a, b=b, M=M, m=m), graph=dgraph(ex(c), ex(d), (p - 2, q + 2), p))


def g_ext_quartic(rng):
    k, a, s = rng.randint(-5, 5), rng.randint(1, 3), rng.choice([1, -1])
    if a == 3 or rng.random() < 0.5:                                   # s(x^4 - 2a^2 x^2) + k
        c = [k, 0, -2 * s * a * a, 0, s]
        E, O = pv(c, a), k                                   # x = ±a での値, x = 0 での値
        w1, w2 = ("極小値", "極大値") if s > 0 else ("極大値", "極小値")

        def t(u, x1, v, x2):
            return rf"\text{{{w2}}}\ {v}\ (x={x2}),\ \text{{{w1}}}\ {u}\ (x={x1})"
        ok = t(E, rf"\pm {a}", O, 0)
        wrong = [(rf"\text{{{w1}}}\ {O}\ (x=0),\ \text{{{w2}}}\ {E}\ (x=\pm {a})", "極大と極小が逆になっていないか. 符号の変化を確かめよう."), (t(E, a, O, 0), rf"$x={-a}$ でも極値をとる."), (rf"\text{{{w1}}}\ {E}\ (x=\pm {a})", "$x=0$ の前後でも $f'(x)$ の符号が変わる.")]
        d = pd(c)
        sg = [-1, 1, -1, 1] if s > 0 else [1, -1, 1, -1]
        sol = [rf"$f'(x)={poly_tex(d, 'x')}={4 * s}x(x+{a})(x-{a})$.", "$$" + sign_table([str(-a), "0", str(a)], sg, [("0", str(E)), ("0", str(O)), ("0", str(E))]) + "$$", rf"よって, $x=0$ で{w2} ${O}$, $x=\pm {a}$ で{w1} ${E}$ をとる."]
        meta = dict(kind="extset", f=ex(c), pts={-a: E, 0: O, a: E}, low=[-a, a] if s > 0 else [0], n=3)
        r = a + 1
    else:                                                    # s(x^4 - 4a x^3) + k
        c = [k, 0, 0, -4 * s * a, s]
        b = 3 * a
        E = pv(c, b)
        w1, w2 = ("極小値", "極大値") if s > 0 else ("極大値", "極小値")
        ok = rf"\text{{{w1}}}\ {E}\ (x={b})"
        wrong = [(rf"\text{{{w1}}}\ {E}\ (x={b}),\ \text{{{w2}}}\ {k}\ (x=0)", "$f'(0)=0$ だが, $x=0$ の前後で $f'(x)$ の符号は変わらない."), (rf"\text{{{w2}}}\ {E}\ (x={b})", "極大と極小が逆になっていないか."), (rf"\text{{{w2}}}\ {k}\ (x=0)", "$x=0$ の前後で $f'(x)$ の符号は変わらない.")]
        d = pd(c)
        sg = [-1, -1, 1] if s > 0 else [1, 1, -1]
        sol = [rf"$f'(x)={poly_tex(d, 'x')}={4 * s}x^2(x-{b})$.", "$$" + sign_table(["0", str(b)], sg, [("0", str(k)), ("0", str(E))]) + "$$", rf"$x=0$ の前後では符号が変わらない. よって, $x={b}$ で{w1} ${E}$ だけをとる."]
        meta = dict(kind="extset", f=ex(c), pts={b: E}, low=[b] if s > 0 else [], n=1)
        r = b + 1
    return Problem("4次関数の極値", "基本", rf"関数 $f(x)={poly_tex(c, 'x')}$ の極値をすべて求めよ.", four(ok, wrong), hints=["$f'(x)=0$ となる $x$ をすべて求める.", "$f'(x)=0$ でも, 前後で符号が変わらなければ極値ではない."],
                   solution=sol, meta=meta, graph=dgraph(ex(c), ex(d), (-r if meta["n"] == 3 else -2, r), 0))


def g_ext_trans(rng):
    k = rng.randint(1, 4)
    if rng.random() < 0.3:                                   # x + k^2/x
        f = rf"x+\dfrac{{{k * k}}}{{x}}"
        return Problem("いろいろな関数の極値", "標準", rf"関数 $f(x)={f}$ の極値を求めよ.",
                       four(mm(-2 * k, -k, 2 * k, k), [(mm(2 * k, k, -2 * k, -k), "極値の大小だけで判断していないか. $f'(x)$ の符号の変化を確かめよう."), (rf"\text{{極小値}}\ {2 * k}\ (x={k})", rf"$x<0$ の範囲も調べよう."), (rf"\text{{極大値}}\ {-2 * k}\ (x={-k})", "$x>0$ の範囲も調べよう.")]),
                       hints=[rf"$f'(x)=1-\dfrac{{{k * k}}}{{x^2}}$.", "$x=0$ は定義域に入らない. 増減表では $x=0$ でも区切る."],
                       solution=[rf"$f'(x)=1-\dfrac{{{k * k}}}{{x^2}}=\dfrac{{(x+{k})(x-{k})}}{{x^2}}$.", "$$" + sign_table([str(-k), "0", str(k)], [1, -1, -1, 1], [("0", str(-2 * k)), ("", ""), ("0", str(2 * k))]) + "$$",
                                 rf"$x={-k}$ で極大値 ${-2 * k}$, $x={k}$ で極小値 ${2 * k}$ をとる. (極大値のほうが極小値より小さい.)"],
                       meta=dict(kind="ext2", f=f"x+{k * k}/x", a=-k, b=k, M=-2 * k, m=2 * k), graph=dgraph(f"x+{k * k}/x", f"1-{k * k}/x**2", (-3 * k, 3 * k), k, y=[-6 * k, 6 * k]))
    r = _trans(rng)
    w, o = ("極大値", "極小値") if r["mx"] else ("極小値", "極大値")

    def t(word, v):
        return rf"\text{{{word}}}\ {v}"
    return Problem("いろいろな関数の極値", "標準", rf"関数 $f(x)={r['f']}${r['dom']} の極値を求めよ.",
                   four(t(w, r["val"]), [(t(o, r["val"]), "$f'(x)$ の符号の変化を確かめよう. 極大と極小が逆になっている."), (t(w, r["vals"][0]), rf"$x={r['at']}$ を $f(x)$ に代入した値を確かめよう."), (t(w, r["vals"][1]), rf"$x={r['at']}$ を $f(x)$ に代入した値を確かめよう."), (t(o, r["vals"][0]), "符号の変化と, 代入した値を確かめよう.")]),
                   hints=["$f'(x)=0$ となる $x$ を求める.", "増減表をつくり, $f'(x)$ の符号の変化を調べる."],
                   solution=[rf"$f'(x)={r['d']}$. $f'(x)=0$ となるのは $x={r['at']}$.", _ttab(r), rf"よって, $x={r['at']}$ で{w} ${r['val']}$ をとる."],
                   meta=dict(kind="ext1", f=r["e"], mx=r["mx"], at=r["at"]), graph=dgraph(r["e"], r["de"], r["rg"], sum(r["rg"]) / 2))


def g_ext_coef(rng):
    c, p, q, s = cubic(rng)
    if s != 3:
        raise Retry
    a, b = c[2], c[1]
    k = c[0]
    if a == 0 or b == 0:
        raise Retry
    cands = [((-a, b), "解と係数の関係の符号を確かめよう."), ((2 * a, b), "$f'(x)=3x^2+2ax+b$ の $2a$ から $a$ を求めるとき, $2$ で割る."), ((a, -b), "$f'(x)$ に代入して確かめよう."), ((-a, -b), "$f'(x)$ に代入して確かめよう."), ((-(p + q), p * q), "$f'(x)$ の $x^2$ の係数は $3$.")]
    f = rf"x^3+ax^2+bx" + ("" if k == 0 else f"{'+' if k > 0 else '-'}{abs(k)}")
    return Problem("極値をとる点から係数を決める", "標準", rf"関数 $f(x)={f}$ が $x={p}$ で極大, $x={q}$ で極小になるように, 定数 $a$, $b$ の値を定めよ.", pick((a, b), cands, lambda v: rf"a={v[0]},\ b={v[1]}"),
                   hints=[rf"$f'(x)=3x^2+2ax+b$ で, $f'({p})=0$, $f'({q})=0$.", rf"$f'(x)=3{prod_tex('', p, q)}$ と書ける."],
                   solution=[rf"$f'(x)=3x^2+2ax+b$ が $x={p},\ {q}$ で $0$ になるので, $3x^2+2ax+b=3{prod_tex('', p, q)}={poly_tex([3 * p * q, -3 * (p + q), 3], 'x')}$.",
                             rf"係数を比べて $a={a}$, $b={b}$. このとき $f'(x)$ の符号は $x={p}$ で $+$ から $-$, $x={q}$ で $-$ から $+$ に変わるので, 条件をみたす."],
                   meta=dict(kind="coef", p=p, q=q), graph=dict(kind="params", base=ex(c), curve=f"x**3+a*x**2+b*x+({k})", view=[p - 3, q + 3, float(min(pv(c, p), pv(c, q))) - 15, float(max(pv(c, p), pv(c, q))) + 15],
                                                              params=[dict(name="a", min=-12, max=12, step=0.5, init=0), dict(name="b", min=-40, max=40, step=1, init=0)], note="a, b を動かして, 条件をみたす曲線(太い線)に重ねよう."))


def g_roots(rng):
    c, p, q, s = cubic(rng)
    c[0] = 0
    lo, hi = sorted((pv(c, p), pv(c, q)))
    f = poly_tex(c, "x")
    return Problem("方程式の実数解の個数", "標準", rf"方程式 ${f}=k$ が異なる3つの実数解をもつような, 定数 $k$ の値の範囲を求めよ.",
                   four(f"{lo}<k<{hi}", [(rf"{lo}\leqq k\leqq {hi}", "端の値では, 直線が極値の点で接するので, 異なる実数解は2個になる."), (rf"k<{lo},\ {hi}<k", "その範囲では, 共有点は1個."), (f"{p}<k<{q}" if (p, q) != (lo, hi) else f"{p - 1}<k<{q + 1}", "$k$ は $x$ の値ではなく, 極値($y$ の値)と比べる."),
                                         (f"{-hi}<k<{-lo}", "極値の符号を確かめよう.")]),
                   hints=[rf"曲線 $y={f}$ と直線 $y=k$ の共有点の個数を考える.", "極大値と極小値を求める."],
                   solution=[rf"$f(x)={f}$ とおくと $f'(x)={prod_tex(s, p, q)}$.", "$$" + sign_table([str(p), str(q)], [1, -1, 1] if s > 0 else [-1, 1, -1], [("0", str(pv(c, p))), ("0", str(pv(c, q)))]) + "$$",
                             rf"直線 $y=k$ と3点で交わるのは, $k$ が極小値 ${lo}$ と極大値 ${hi}$ の間にあるとき. よって ${lo}<k<{hi}$."],
                   meta=dict(kind="roots", c=[int(z) for z in c], lo=int(lo), hi=int(hi)), graph=dict(kind="level", e=ex(c), x=[p - 2.5, q + 2.5], lo=float(lo), hi=float(hi)))


REGISTRY_TAN = [
    ProblemType("tn_tan", "接線の方程式", "基本", g_tangent),
    ProblemType("tn_norm", "法線の方程式", "基本", g_normal),
    ProblemType("tn_par", "傾きが与えられた接線", "基本", g_parallel),
    ProblemType("tn_out", "曲線の外の点から引いた接線", "標準", g_outside),
    ProblemType("tn_org", "原点から引いた接線", "標準", g_origin),
]
REGISTRY_INC = [
    ProblemType("in_cub", "3次関数の増減", "基本", g_inc_cubic),
    ProblemType("in_tr", "いろいろな関数の増減", "基本", g_inc_trans),
    ProblemType("in_mono", "つねに増加する条件", "標準", g_mono),
]
REGISTRY_EXT = [
    ProblemType("ex_cub", "3次関数の極値", "基本", g_ext_cubic),
    ProblemType("ex_qua", "4次関数の極値", "基本", g_ext_quartic),
    ProblemType("ex_tr", "いろいろな関数の極値", "標準", g_ext_trans),
    ProblemType("ex_coef", "極値をとる点から係数を決める", "標準", g_ext_coef),
    ProblemType("ex_root", "方程式の実数解の個数", "標準", g_roots),
]


def tab_tan():
    render("tangent", REGISTRY_TAN, "接線と法線", IIA)


def tab_inc():
    render("increase", REGISTRY_INC, "関数の増減", IIA)


def tab_ext():
    render("extrema", REGISTRY_EXT, "極大と極小", IIA)
