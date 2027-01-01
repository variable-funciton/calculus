"""数学IIA 2章 1節 の演習(4. 関数の最大・最小, 5. 不定形の極限)

REGISTRY_MAX 基本:3次関数 / x + c²/x　標準:閉区間でない場合 / 根号を含む関数 / 図形への応用 / 不等式が成り立つ条件
REGISTRY_LIM 基本:0/0 / ∞/∞　標準:くり返し使う / 積の形 / 定理が使えるか　補足:差の形 / 累乗の形
meta は検算用。graph はダウンロード用 HTML の動かせるグラフ(worksheet.py)。
"""
from fractions import Fraction

from topics.appl_extrema import sign_table
from topics.courses import IIA
from topics.ex_appl1 import _trans, _ttab, cubic, prod_tex
from topics.ex_core import INF, Choice, Problem, ProblemType, Retry, pick, poly_tex, render, tex_fr
from topics.ex_derivative import ex, pd, pv
from topics.ex_exp import etex
from topics.ex_trig import four, kx

F = Fraction


def mm(M, m):
    return rf"\text{{最大値}}\ {M},\ \text{{最小値}}\ {m}"


def tr(e, x, t, dom=None):
    g = dict(kind="trace", fs=[[e, "f(x)"]], x=list(x), t=t)
    return dict(g, dom=list(dom)) if dom else g


# ------------------------------------------------------------
# 4. 最大・最小:基本
# ------------------------------------------------------------
def g_max_cubic(rng):
    c, p, q, s = cubic(rng)
    a, b = rng.randint(p - 2, p), rng.randint(p + 1, q + 2)
    pts = sorted({a, b} | {z for z in (p, q) if a < z < b})
    if len(pts) < 3 or b - a > 6:
        raise Retry
    vals = [pv(c, z) for z in pts]
    M, m = max(vals), min(vals)
    if abs(M) > 60 or abs(m) > 60:
        raise Retry
    fa, fb = pv(c, a), pv(c, b)
    ins = [pv(c, z) for z in (p, q) if a < z < b]
    wrong = [(mm(max(fa, fb), min(fa, fb)), "区間の両端だけで決めていないか. 区間の中の極値とも比べる."), (mm(max(pv(c, p), pv(c, q)), min(pv(c, p), pv(c, q))), "極値だけで決めていないか. 区間の両端の値とも比べ, 区間に入らない極値は除く."),
             (mm(m, M), "最大と最小が逆になっている."), (mm(M, max(ins)) if max(ins) != M else mm(min(ins), m), "極値と両端の値を, すべて計算して比べよう."), (mm(M + 1, m), "代入した値を確かめよう."), (mm(M, m - 1), "代入した値を確かめよう.")]
    f = poly_tex(c, "x")
    sg = []
    for u, v in zip(pts, pts[1:]):
        x = F(u + v, 2)
        sg.append(1 if pv(pd(c), x) > 0 else -1)
    tb = sign_table([str(z) for z in pts], sg, [("0" if z in (p, q) else "", str(pv(c, z))) for z in pts], left=False, right=False)
    at = {v: ",\\ ".join(str(z) for z in pts if pv(c, z) == v) for v in (M, m)}
    return Problem("閉区間での最大・最小(3次関数)", "基本", rf"関数 $f(x)={f}$ $({a}\leqq x\leqq {b})$ の最大値と最小値を求めよ.", four(mm(M, m), wrong),
                   hints=[rf"$f'(x)={poly_tex(pd(c), 'x')}=0$ を解き, 区間に入るものを選ぶ.", "極値と, 区間の両端の値を比べる."],
                   solution=[rf"$f'(x)={prod_tex(s, p, q)}$.", "$$" + tb + "$$", rf"よって, $x={at[M]}$ で最大値 ${M}$, $x={at[m]}$ で最小値 ${m}$ をとる."],
                   meta=dict(kind="maxmin", f=ex(c), a=a, b=b), graph=tr(ex(c), (a - 1, b + 1), a, (a, b)))


def g_max_rat(rng):
    c = rng.randint(1, 4)
    r = rng.choice([2, 3, 4])
    lo, hi = rng.choice([(F(1), F(c * r)), (F(c, 2), F(2 * c)), (F(c, 2), F(3 * c)), (F(1, 2), F(2 * c))])
    if not lo < c < hi:
        raise Retry

    def f(x):
        return F(x) + F(c * c) / F(x)
    M, m = max(f(lo), f(hi)), F(2 * c)
    o = min(f(lo), f(hi))
    wrong = [(mm(tex_fr(M), tex_fr(o)) if o != M else mm(tex_fr(M), tex_fr(F(c))), "区間の中の極小値とも比べる." if o != M else "最小値は $x$ の値ではなく $f(x)$ の値."), (mm(tex_fr(m), tex_fr(o if o != M else M)), "極値が最大か最小かを, 増減表で確かめよう."),
             (mm(tex_fr(o), tex_fr(m)) if o != M else mm(tex_fr(M + 1), tex_fr(m)), "両端の値を両方とも計算して比べよう."), (mm(tex_fr(M), tex_fr(m / 2)), "$f(x)$ に代入した値を確かめよう."), (mm(tex_fr(hi), tex_fr(lo)), "最大値・最小値は, $x$ の値ではなく $f(x)$ の値.")]
    C = c * c
    return Problem("閉区間での最大・最小(分数関数)", "基本", rf"関数 $f(x)=x+\dfrac{{{C}}}{{x}}$ $\left({tex_fr(lo)}\leqq x\leqq {tex_fr(hi)}\right)$ の最大値と最小値を求めよ.", four(mm(tex_fr(M), tex_fr(m)), wrong),
                   hints=[rf"$f'(x)=1-\dfrac{{{C}}}{{x^2}}$.", "極値と, 区間の両端の値を比べる."],
                   solution=[rf"$f'(x)=\dfrac{{(x+{c})(x-{c})}}{{x^2}}$.", "$$" + sign_table([tex_fr(lo), str(c), tex_fr(hi)], [-1, 1], [("", tex_fr(f(lo))), ("0", tex_fr(m)), ("", tex_fr(f(hi)))], left=False, right=False) + "$$",
                             rf"よって, 最大値は ${tex_fr(M)}$, 最小値は ${tex_fr(m)}$."],
                   meta=dict(kind="maxmin", f=f"x+{C}/x", a=str(lo), b=str(hi)), graph=tr(f"x+{C}/x", (float(lo) * 0.6, float(hi) + 0.5), float(lo), (float(lo), float(hi))))


# ------------------------------------------------------------
# 4. 最大・最小:標準
# ------------------------------------------------------------
def g_max_open(rng):
    r = _trans(rng)
    v = r["val"]

    def t(M, m):
        u = [rf"\text{{最大値}}\ {M}" if M else r"\text{最大値はない}", rf"\text{{最小値}}\ {m}" if m else r"\text{最小値はない}"]
        return ",\\ ".join(u)
    ok = t(v, None) if r["mx"] else t(None, v)
    wrong = [(t(None, v) if r["mx"] else t(v, None), "極大か極小かを, 増減表で確かめよう."), (t(r["vals"][0], None) if r["mx"] else t(None, r["vals"][0]), "$f(x)$ に代入した値を確かめよう."), (t(r["vals"][1], None) if r["mx"] else t(None, r["vals"][1]), "$f(x)$ に代入した値を確かめよう."),
             (t(None, None), "増減表では, 増加と減少の境目が1つある. そこでの値を調べよう.")]
    end = {"x*exp": r"$x\to-\infty$ のとき $f(x)\to-\infty$", "x-": r"$x\to\infty$ のとき $f(x)\to\infty$", "log(x)/": r"$x\to +0$ のとき $f(x)\to-\infty$", "x**": r"$x\to\infty$ のとき $f(x)\to\infty$", "exp(x)-": r"$x\to-\infty$ のとき $f(x)\to\infty$"}
    why = next(z for k, z in end.items() if r["e"].startswith(k))
    return Problem("閉区間でないときの最大・最小", "標準", rf"関数 $f(x)={r['f']}${r['dom']} の最大値と最小値を調べよ.", four(ok, wrong),
                   hints=["増減表をつくる.", "定義域の端や $x\\to\\pm\\infty$ で, $f(x)$ がどうなるかも調べる."],
                   solution=[rf"$f'(x)={r['d']}$.", _ttab(r), rf"$x={r['at']}$ で{'最大値' if r['mx'] else '最小値'} ${v}$ をとる. {why} となるので, {'最小値' if r['mx'] else '最大値'}はない."],
                   meta=dict(kind="open", f=r["e"], pos="x>0" in r["dom"]), graph=tr(r["e"], r["rg"], sum(r["rg"]) / 2))


def g_max_sqrt(rng):
    a = rng.choice([1, 2, 3, 4])
    A = a * a
    rt = rf"\sqrt{{{A}-x^2}}"
    r2 = "" if a == 1 else str(a)
    if rng.random() < 0.5:
        M = tex_fr(F(A, 2))
        m = "-" + M
        f, e, d = f"x{rt}", f"x*sqrt({A}-x**2)", rf"\dfrac{{{A}-2x^2}}{{{rt}}}"
        ok = mm(M, "-" + M)
        at = {1: r"\dfrac{1}{\sqrt2}", 2: r"\sqrt2", 3: r"\dfrac{3}{\sqrt2}", 4: r"2\sqrt2"}[a]
        wrong = [(mm(M, "0"), "$x<0$ の範囲も調べよう."), (mm(A, -A), rf"$f'(x)=0$ となる $x$ を代入した値を確かめよう."), (mm(rf"{r2}\sqrt2", rf"-{r2}\sqrt2"), rf"$f'(x)=0$ となる $x$ を代入した値を確かめよう.")]
        sol = rf"$f\left(\pm {at}\right)=\pm {M}$, $f(\pm {a})=0$."
    else:
        M, m = rf"{r2}\sqrt2", str(-a)
        f, e, d = f"x+{rt}", f"x+sqrt({A}-x**2)", rf"\dfrac{{{rt}-x}}{{{rt}}}"
        ok = mm(rf"{r2}\sqrt2", str(-a))
        wrong = [(mm(str(a), str(-a)), "区間の中の極大値とも比べる."), (mm(rf"{r2}\sqrt2", str(a)), rf"$x=-{a}$ での値も計算しよう."), (mm(rf"{r2}\sqrt2", rf"-{r2}\sqrt2"), rf"$f'(x)=0$ の両辺を2乗すると, $x<0$ のにせの解が混ざる. もとの式で確かめよう.")]
        at = {1: r"\dfrac{1}{\sqrt2}", 2: r"\sqrt2", 3: r"\dfrac{3}{\sqrt2}", 4: r"2\sqrt2"}[a]
        sol = rf"$f'(x)=0$ は ${rt}=x$ で, $x>0$ より $x={at}$. $f\left({at}\right)={r2}\sqrt2$, $f({a})={a}$, $f(-{a})=-{a}$."
    return Problem("根号を含む関数の最大・最小", "標準", rf"関数 $f(x)={f}$ $(-{a}\leqq x\leqq {a})$ の最大値と最小値を求めよ.", four(ok, wrong), hints=[rf"$f'(x)={d}$.", "$f'(x)=0$ となる $x$ での値と, 両端の値を比べる."],
                   solution=[rf"$f'(x)={d}$.", sol, rf"よって, 最大値は ${M}$, 最小値は ${m}$."], meta=dict(kind="maxmin", f=e, a=-a, b=a), graph=tr(e, (-a, a), 0, (-a, a)))


def g_max_apply(rng):
    k = rng.randint(1, 4)
    kind = rng.choice(["box", "para", "fence", "cyl"])
    if kind == "box":
        L = 6 * k
        V = 16 * k ** 3
        st = rf"1辺 ${L}\ \mathrm{{cm}}$ の正方形の厚紙の四隅から同じ大きさの正方形を切り取り, 折り曲げてふたのない箱をつくる. 容積の最大値($\mathrm{{cm^3}}$)を求めよ."
        cands = [(F(k), "それは切り取る正方形の1辺の長さ. 容積を求めよう."), (F(L ** 3, 8), "切り取る正方形の1辺を $x$ として, 容積を $x$ の式で表そう."), (F(8 * k ** 3), rf"底面の1辺は ${L}-2x$. 両側から切り取ることに注意."), (F(25 * k ** 3), rf"底面の1辺は ${L}-2x$. 両側から切り取ることに注意.")]
        v, e, x, t = F(V), f"x*({L}-2*x)**2", (0, L / 2), L / 4
        sol = [rf"切り取る正方形の1辺を $x\ \left(0<x<{L // 2}\right)$ とすると, $V=x({L}-2x)^2$.", rf"$V'=({L}-2x)^2-4x({L}-2x)=({L}-2x)({L}-6x)$ なので, $x={k}$ のとき最大で $V={k}\cdot {4 * k}^2={V}$."]
        h = ["切り取る正方形の1辺を $x$ とおく.", rf"$V=x({L}-2x)^2$."]
    elif kind == "para":
        A = 3 * k * k
        v = F(4 * k ** 3)
        st = rf"放物線 $y={A}-x^2$ と $x$ 軸で囲まれた部分に, 1辺が $x$ 軸上にある長方形を内接させる. 長方形の面積の最大値を求めよ."
        cands = [(F(2 * k ** 3), "長方形の横の長さは $x$ ではなく $2x$."), (F(k), "それは頂点の $x$ 座標. 面積を求めよう."), (F(2 * k * k), "それは長方形の縦の長さ."), (F(6 * k ** 3), "計算を確かめよう."), (F(4 * k ** 3 + 1), "計算を確かめよう.")]
        e, x, t = f"2*x*({A}-x**2)", (0, (3 ** 0.5) * k), k / 2
        r3 = rf"{k}\sqrt3" if k > 1 else r"\sqrt3"
        sol = [rf"右上の頂点を $(x,\ {A}-x^2)$ $(0<x<{r3})$ とすると, $S=2x({A}-x^2)$.", rf"$S'={2 * A}-6x^2=-6(x+{k})(x-{k})$ なので, $x={k}$ のとき最大で $S={2 * k}\cdot {2 * k * k}={4 * k ** 3}$."]
        h = ["長方形の右上の頂点の $x$ 座標を $x$ とおく.", "横の長さは $2x$, 縦の長さは放物線の高さ."]
    elif kind == "fence":
        L = 4 * k * rng.randint(2, 5)
        v = F(L * L, 8)
        st = rf"長い壁に沿って, 長さ ${L}\ \mathrm{{m}}$ のさくで長方形の土地を囲む. 壁に沿う辺にはさくを使わない. 囲める面積の最大値($\mathrm{{m^2}}$)を求めよ."
        cands = [(F(L * L, 16), "それは4辺すべてにさくを使うときの値."), (F(L * L, 9), "3辺を等しくしても最大にはならない."), (F(L, 4), "それは壁に垂直な辺の長さ. 面積を求めよう."), (F(L * L, 4), "壁に垂直な辺は2本ある.")]
        e, x, t = f"x*({L}-2*x)", (0, L / 2), L / 8
        sol = [rf"壁に垂直な辺を $x$ $(0<x<{L // 2})$ とすると, 壁に平行な辺は ${L}-2x$ で $S=x({L}-2x)$.", rf"$S'={L}-4x$ なので, $x={L // 4}$ のとき最大で $S={L // 4}\cdot {L // 2}={v}$."]
        h = ["壁に垂直な辺の長さを $x$ とおく.", rf"壁に平行な辺の長さは ${L}-2x$."]
    else:
        R = 3 * k
        v = F(4 * k ** 3)
        st = rf"底面の半径 ${R}$, 高さ ${R}$ の円錐に, 底面を共有する円柱を内接させる. 円柱の体積の最大値は $\pi$ の何倍か."
        cands = [(F(R ** 3, 8), "円柱の半径を円錐の半分としていないか. 微分して確かめよう."), (F(2 * k), "それは円柱の底面の半径. 体積を求めよう."), (F(R ** 3, 3), "それは円錐の体積."), (F(2 * k ** 3), "底面の半径と高さを取りちがえていないか.")]
        e, x, t = f"x**2*({R}-x)", (0, R), k
        sol = [rf"円柱の底面の半径を $r$ $(0<r<{R})$ とすると, 高さは ${R}-r$ で $V=\pi r^2({R}-r)$.", rf"$V'=\pi({2 * R}r-3r^2)=\pi r({2 * R}-3r)$ なので, $r={2 * k}$ のとき最大で $V=\pi\cdot {4 * k * k}\cdot {k}={4 * k ** 3}\pi$."]
        h = ["円柱の底面の半径を $r$ とおく.", rf"断面の直角二等辺三角形から, 高さは ${R}-r$."]
    return Problem("最大・最小の図形への応用", "標準", st, pick(v, cands), hints=h, solution=sol, meta=dict(kind="apply", f=e, a=x[0], b=str(x[1]), v=v), graph=tr(e, x, t, x))


def g_max_ineq(rng):
    k = rng.randint(2, 5)
    K = k ** 4
    f, e, cond, d, at, v, rg, bad = rng.choice([
        (f"e^x-{k}x", f"exp(x)-{k}*x", "すべての実数 $x$", f"e^x-{k}", rf"\log {k}", rf"{k}-{k}\log {k}", (-1, 3), ["1", str(k), rf"\log {k}"]),
        (rf"x-{k}\log x", f"x-{k}*log(x)", "$x>0$ であるすべての $x$", rf"\dfrac{{x-{k}}}{{x}}", str(k), rf"{k}-{k}\log {k}", (0.1, 3 * k), ["1", str(k), rf"{k}+{k}\log {k}"]),
        (f"x^4-{4 * k ** 3}x", f"x**4-{4 * k ** 3}*x", "すべての実数 $x$", f"4(x-{k})(x^2+{k}x+{k * k})", str(k), str(-3 * K), (-k, 2 * k), ["0", str(k), str(3 * K)]),
        (rf"x^2-{2 * k * k}\log x", f"x**2-{2 * k * k}*log(x)", "$x>0$ であるすべての $x$", rf"\dfrac{{2(x+{k})(x-{k})}}{{x}}", str(k), rf"{k * k}-{2 * k * k}\log {k}", (0.2, 3 * k), ["1", str(k), str(k * k)]),
    ])
    why = ["端の値や $f(1)$ などではなく, $f(x)$ の最小値を求める.", "それは最小値をとる $x$ の値ではないか. $f(x)$ の値を求める.", "$f(x)$ に代入した値を確かめよう."]
    return Problem("不等式が成り立つ条件", "標準", rf"{cond} について不等式 ${f}\geqq a$ が成り立つような, 定数 $a$ の最大値を求めよ.", four(v, list(zip(bad, why))), hints=[rf"$f(x)={f}$ の最小値を求める.", rf"$f'(x)={d}$."],
                   solution=[rf"$f(x)={f}$ とおくと $f'(x)={d}$.", rf"$f'(x)$ の符号は $x={at}$ の前後で負から正に変わるので, $x={at}$ で最小値 ${v}$ をとる.", rf"$a$ が最小値以下であればよいので, 最大値は ${v}$."],
                   meta=dict(kind="ineq", f=e, pos="log" in e), graph=tr(e, rg, rg[1] * 0.8))


# ------------------------------------------------------------
# 5. 不定形の極限:基本
# ------------------------------------------------------------
def limp(title, level, lim, body, v, cands, sol, hints, e, at, side=0, tex=None, w=None, M=None, pre="極限"):
    """極限の問題。at: 0, 1 などの数か "oo"。side: +1 なら右から"""
    ok = pick(v, cands, tex)
    g = dict(kind="far", e=e, sign=1) if at == "oo" else dict(kind="near", e=e, a=at, side=side)
    if w:
        g["w"] = w
    if M:
        g["M"] = M
    if v == INF:
        g["inf"] = True
    return Problem(title, level, rf"{pre} $\displaystyle\lim_{{x\to {lim}}}{body}$ を求めよ.", ok, hints=hints, solution=sol, meta=dict(kind="lim", f=e, at=at, side=side), graph=g)


def g_lh00(rng):
    a, b = rng.sample(range(1, 7), 2)
    k = rng.choice(["exp", "diff", "log", "pow", "logpow"])
    num = lambda c: "" if c == 1 else str(c)                 # noqa: E731
    base = [(F(1), "分母と分子をそれぞれ微分して, 係数を確かめよう."), (F(0), r"$\dfrac00$ の形では, 分子だけを見て $0$ とはできない."), (INF, r"$\dfrac00$ の形では, 分母だけを見て $\infty$ とはできない.")]
    if k == "exp":
        body, d, v, e, lim, at = rf"\dfrac{{e^{{{kx(a)}}}-1}}{{\sin {kx(b)}}}", rf"\dfrac{{{num(a)}e^{{{kx(a)}}}}}{{{num(b)}\cos {kx(b)}}}", F(a, b), f"(exp({a}*x)-1)/sin({b}*x)", "0", 0
    elif k == "diff":
        body, d, v, e, lim, at = rf"\dfrac{{e^{{{kx(a)}}}-e^{{{kx(b)}}}}}{{x}}", rf"\dfrac{{{num(a)}e^{{{kx(a)}}}-{num(b)}e^{{{kx(b)}}}}}{{1}}", F(a - b), f"(exp({a}*x)-exp({b}*x))/x", "0", 0
    elif k == "log":
        body, d, v, e, lim, at = rf"\dfrac{{\log(1+{kx(a)})}}{{\tan {kx(b)}}}", rf"\dfrac{{\frac{{{a}}}{{1+{kx(a)}}}}}{{\frac{{{b}}}{{\cos^2 {kx(b)}}}}}", F(a, b), f"log(1+{a}*x)/tan({b}*x)", "0", 0
    elif k == "pow":
        a, b = a + 2, b + 2
        body, d, v, e, lim, at = rf"\dfrac{{x^{a}-1}}{{x^{b}-1}}", rf"\dfrac{{{a}x^{{{a - 1}}}}}{{{b}x^{{{b - 1}}}}}", F(a, b), f"(x**{a}-1)/(x**{b}-1)", "1", 1
    else:
        b += 1
        body, d, v, e, lim, at = rf"\dfrac{{{num(a)}\log x}}{{x^{b}-1}}", rf"\dfrac{{\frac{{{a}}}{{x}}}}{{{b}x{'' if b == 2 else '^{' + str(b - 1) + '}'}}}", F(a, b), f"{a}*log(x)/(x**{b}-1)", "1", 1
    cands = [(1 / v, "分母と分子が逆になっていないか."), (-v, "符号を確かめよう.")] + base
    return limp("0/0 の形の極限", "基本", lim, body, v, cands, [rf"$\dfrac00$ の不定形なので, ロピタルの定理より $$\lim_{{x\to {lim}}}{body}=\lim_{{x\to {lim}}}{d}={tex_fr(v)}$$"],
                [rf"$x\to {lim}$ で分母も分子も $0$ に近づくことを確かめる.", "分母と分子を, 別々に微分する."], e, at, w=1.2 / max(a, b) if at == 0 else 0.9)


def g_lhinf(rng):
    a, b = rng.sample(range(1, 6), 2)
    n = rng.randint(1, 3)
    X = "x" if n == 1 else f"x^{n}"
    k = rng.choice(["loglin", "xe", "logx", "logexp", "ex"])
    zero = [(INF, "分母と分子の増え方を比べよう."), (F(1), "分母と分子をそれぞれ微分しよう."), (F(a, b), "係数の比にはならない. 微分して確かめよう."), (F(n), "最後まで計算しよう.")]
    M = 1000
    if k == "loglin":
        body, v, e = rf"\dfrac{{{kx(a)}+\log x}}{{{kx(b)}+1}}", F(a, b), f"({a}*x+log(x))/({b}*x+1)"
        sol = rf"$$\lim_{{x\to\infty}}{body}=\lim_{{x\to\infty}}\dfrac{{{a}+\frac1x}}{{{b}}}={tex_fr(v)}$$"
        cands = [(F(0), "分母だけでなく分子も限りなく大きくなる."), (1 / v, "分母と分子が逆になっていないか."), (INF, "分母も限りなく大きくなる."), (F(a + 1, b), r"$(\log x)'=\dfrac1x\to 0$.")]
        M = 10000
    elif k == "xe":
        body, v, e = rf"\dfrac{{{X}}}{{e^{{{kx(a)}}}}}", F(0), f"x**{n}/exp({a}*x)"
        c, fac_ = a ** n, {1: 1, 2: 2, 3: 6}[n]
        sol = rf"ロピタルの定理を ${n}$ 回使うと $$\lim_{{x\to\infty}}{body}=\lim_{{x\to\infty}}\dfrac{{{fac_}}}{{{'' if c == 1 else c}e^{{{kx(a)}}}}}=0$$"
        cands = zero
        M = 20
    elif k == "logx":
        body, v, e = rf"\dfrac{{\log x}}{{{X}}}" if n > 1 else rf"\dfrac{{{'' if a == 1 else a}\log x}}{{{kx(b)}}}", F(0), f"log(x)/x**{n}" if n > 1 else f"{a}*log(x)/({b}*x)"
        sol = rf"$$\lim_{{x\to\infty}}{body}=\lim_{{x\to\infty}}" + (rf"\dfrac{{\frac1x}}{{{n}x{'' if n == 2 else '^2'}}}=\lim_{{x\to\infty}}\dfrac{{1}}{{{n}x^{n}}}" if n > 1 else rf"\dfrac{{\frac{{{a}}}{{x}}}}{{{b}}}=\lim_{{x\to\infty}}\dfrac{{{a}}}{{{kx(b)}}}") + "=0$$"
        cands = zero
        M = 10000
    elif k == "logexp":
        body, v, e = rf"\dfrac{{\log(1+e^{{{kx(a)}}})}}{{{kx(b)}}}", F(a, b), f"log(1+exp({a}*x))/({b}*x)"
        sol = rf"$$\lim_{{x\to\infty}}{body}=\lim_{{x\to\infty}}\dfrac{{1}}{{{b}}}\cdot\dfrac{{{'' if a == 1 else a}e^{{{kx(a)}}}}}{{1+e^{{{kx(a)}}}}}={tex_fr(v)}$$"
        cands = [(F(0), "分子も限りなく大きくなる."), (1 / v, "分母と分子が逆になっていないか."), (INF, "分母も限りなく大きくなる."), (F(1, b), rf"$(e^{{{kx(a)}}})'={'' if a == 1 else a}e^{{{kx(a)}}}$."), (F(a), f"分母の係数 ${b}$ を忘れていないか.")]
        M = 100
    else:
        a = min(a, 2)                                         # グラフの値が大きくなりすぎないように
        body, v, e = rf"\dfrac{{e^{{{kx(a)}}}}}{{{X}}}", INF, f"exp({a}*x)/x**{n}"
        sol = rf"ロピタルの定理を ${n}$ 回使うと, 分母は定数, 分子は $e^{{{kx(a)}}}$ の定数倍になるので, 極限は $\infty$."
        cands = [(F(0), "指数関数のほうが, $x$ の累乗よりずっと速く大きくなる."), (F(1), "分母と分子をそれぞれ微分しよう."), (F(a), "分母と分子をそれぞれ微分しよう."), (F(a, n), "分母と分子をそれぞれ微分しよう."), (F(a + n), "分母と分子をそれぞれ微分しよう.")]
        M = 10
    return limp("∞/∞ の形の極限", "基本", r"\infty", body, v, cands, [sol], [r"分母も分子も限りなく大きくなることを確かめる.", "分母と分子を別々に微分する. まだ不定形なら, くり返す."], e, "oo", M=M)


# ------------------------------------------------------------
# 5. 不定形の極限:標準
# ------------------------------------------------------------
def g_lhtwice(rng):
    a, b = rng.randint(1, 4), rng.randint(1, 4)
    k = rng.choice(["cos", "exp", "log", "sin", "xcos"])
    B = "" if b == 1 else str(b)
    A = "" if a == 1 else str(a)
    if k == "cos":
        body, v, e = rf"\dfrac{{1-\cos {kx(a)}}}{{{B}x^2}}", F(a * a, 2 * b), f"(1-cos({a}*x))/({b}*x**2)"
        st = rf"=\lim_{{x\to 0}}\dfrac{{{A}\sin {kx(a)}}}{{{2 * b}x}}=\lim_{{x\to 0}}\dfrac{{{'' if a == 1 else a * a}\cos {kx(a)}}}{{{2 * b}}}"
    elif k == "exp":
        body, v, e = rf"\dfrac{{e^{{{kx(a)}}}-1-{kx(a)}}}{{{B}x^2}}", F(a * a, 2 * b), f"(exp({a}*x)-1-{a}*x)/({b}*x**2)"
        st = rf"=\lim_{{x\to 0}}\dfrac{{{A}e^{{{kx(a)}}}-{a}}}{{{2 * b}x}}=\lim_{{x\to 0}}\dfrac{{{'' if a == 1 else a * a}e^{{{kx(a)}}}}}{{{2 * b}}}"
    elif k == "log":
        body, v, e = rf"\dfrac{{{kx(a)}-\log(1+{kx(a)})}}{{{B}x^2}}", F(a * a, 2 * b), f"({a}*x-log(1+{a}*x))/({b}*x**2)"
        st = rf"=\lim_{{x\to 0}}\dfrac{{{a}-\frac{{{a}}}{{1+{kx(a)}}}}}{{{2 * b}x}}=\lim_{{x\to 0}}\dfrac{{\frac{{{a * a}}}{{(1+{kx(a)})^2}}}}{{{2 * b}}}"
    elif k == "sin":
        body, v, e = rf"\dfrac{{{kx(a)}-\sin {kx(a)}}}{{{B}x^3}}", F(a ** 3, 6 * b), f"({a}*x-sin({a}*x))/({b}*x**3)"
        st = rf"=\lim_{{x\to 0}}\dfrac{{{a}-{A}\cos {kx(a)}}}{{{3 * b}x^2}}=\lim_{{x\to 0}}\dfrac{{{'' if a == 1 else a * a}\sin {kx(a)}}}{{{6 * b}x}}"
    else:
        body, v, e = rf"\dfrac{{\sin x-x\cos x}}{{{B}x^3}}", F(1, 3 * b), f"(sin(x)-x*cos(x))/({b}*x**3)"
        st = rf"=\lim_{{x\to 0}}\dfrac{{x\sin x}}{{{3 * b}x^2}}=\lim_{{x\to 0}}\dfrac{{\sin x}}{{{3 * b}x}}"
    cands = [(2 * v, "2回目の微分で, 分母の係数を確かめよう."), (F(0), "1回微分してもまだ不定形. もう一度使う."), (v / 2, "分母を微分した係数を確かめよう."), (INF, "分子も $0$ に近づく."), (-v, "符号を確かめよう.")]
    return limp("ロピタルの定理をくり返し使う極限", "標準", "0", body, v, cands, [rf"$$\lim_{{x\to 0}}{body}{st}={tex_fr(v)}$$"], ["1回使っても $\\dfrac00$ のままなら, もう一度使う.", "使うたびに, 不定形かどうかを確かめる."], e, 0, w=2 / max(a, 1) if k != "log" else 1.6 / a)


def g_lhprod(rng, kinds=("xlog", "atan", "exp1x", "logprod")):
    a, n = rng.randint(1, 5), rng.randint(1, 3)
    A = "" if a == 1 else str(a)
    X = "x" if n == 1 else f"x^{n}"
    k = rng.choice(kinds)
    if k == "xlog":
        b = F(0)
        return limp("積の形の極限", "標準", "+0", rf"{X}\log x", b, [(r"-\infty", rf"$\log x\to-\infty$ だが, ${X}\to 0$ のほうが効く. 商に直して調べよう."), (F(1), "商に直して, ロピタルの定理を使おう."), (F(-1, n), rf"最後に残る ${X}$ も $0$ に近づく."), (INF, "商に直して, ロピタルの定理を使おう.")],
                    [rf"$$\lim_{{x\to +0}}{X}\log x=\lim_{{x\to +0}}\dfrac{{\log x}}{{x^{{-{n}}}}}=\lim_{{x\to +0}}\dfrac{{x^{{-1}}}}{{-{n if n > 1 else ''}x^{{-{n + 1}}}}}=\lim_{{x\to +0}}\left(-{X if n == 1 else rf'\dfrac{{{X}}}{{{n}}}'}\right)=0$$"],
                    ["$0\\cdot\\infty$ の形. 積を商に直す.", rf"$\dfrac{{\log x}}{{x^{{-{n}}}}}$ とみる."], f"x**{n}*log(x)", 0, side=1, w=2)
    if k == "atan":
        return limp("積の形の極限", "標準", r"\infty", rf"{kx(a)}\left(\dfrac{{\pi}}{{2}}-\tan^{{-1}}x\right)", F(a), [(F(0), r"$\dfrac{\pi}{2}-\tan^{-1}x\to 0$ だが, $x\to\infty$ とのかけ算なので決まらない."), (INF, r"$x\to\infty$ だが, もう一方は $0$ に近づく."), (rf"{a // 2 if a > 2 else ''}\pi" if a % 2 == 0 else rf"\dfrac{{{A}\pi}}{{2}}", r"$\tan^{-1}x\to\dfrac{\pi}{2}$."), (F(-a), "符号を確かめよう.")],
                    [rf"$$\lim_{{x\to\infty}}\dfrac{{{a}\left(\frac{{\pi}}{{2}}-\tan^{{-1}}x\right)}}{{\frac1x}}=\lim_{{x\to\infty}}\dfrac{{-\frac{{{a}}}{{1+x^2}}}}{{-\frac{{1}}{{x^2}}}}=\lim_{{x\to\infty}}\dfrac{{{A}x^2}}{{1+x^2}}={a}$$"],
                    ["$\\infty\\cdot 0$ の形. 積を商に直す.", r"$x=\dfrac{1}{\frac1x}$ と書きかえる."], f"{a}*x*(PI/2-atan(x))", "oo", M=1000)
    if k == "exp1x":
        return limp("積の形の極限", "標準", r"\infty", rf"x\left(e^{{\frac{{{a}}}{{x}}}}-1\right)", F(a), [(F(0), rf"$e^{{\frac{{{a}}}{{x}}}}-1\to 0$ だが, $x\to\infty$ とのかけ算なので決まらない."), (INF, "$x\\to\\infty$ だが, もう一方は $0$ に近づく."), (F(a + 1), r"$t=\dfrac1x$ とおいて確かめよう."), (F(-a), "符号を確かめよう."), (F(1, a), "分母と分子が逆になっていないか.")],
                    [rf"$t=\dfrac1x$ とおくと $t\to +0$ で $$\lim_{{t\to +0}}\dfrac{{e^{{{kx(a).replace('x', 't')}}}-1}}{{t}}=\lim_{{t\to +0}}{A}e^{{{kx(a).replace('x', 't')}}}={a}$$"],
                    ["$\\infty\\cdot 0$ の形. 積を商に直す.", r"$t=\dfrac1x$ とおくとよい."], f"x*(exp({a}/x)-1)", "oo", M=1000)
    if k == "logprod":
        return limp("積の形の極限", "標準", r"\infty", rf"x\{{\log(x+{a})-\log x\}}", F(a), [(F(0), rf"$\log\left(1+\dfrac{{{a}}}{{x}}\right)\to 0$ だが, $x\to\infty$ とのかけ算なので決まらない."), (INF, "$x\\to\\infty$ だが, もう一方は $0$ に近づく."), (rf"\log {a + 1}", r"$t=\dfrac1x$ とおいて確かめよう."), (F(-a), "符号を確かめよう."), (F(a + 1), r"$t=\dfrac1x$ とおいて確かめよう.")],
                    [rf"$t=\dfrac1x$ とおくと $t\to +0$ で $$\lim_{{t\to +0}}\dfrac{{\log(1+{kx(a).replace('x', 't')})}}{{t}}=\lim_{{t\to +0}}\dfrac{{{a}}}{{1+{kx(a).replace('x', 't')}}}={a}$$"],
                    [rf"$\log(x+{a})-\log x=\log\left(1+\dfrac{{{a}}}{{x}}\right)$.", r"$t=\dfrac1x$ とおくとよい."], f"x*(log(x+{a})-log(x))", "oo", M=1000)
    if k == "diff1":
        v = F(a, 2)
        return limp("∞ − ∞ の形の極限", "補足", "0", rf"\left(\dfrac1x-\dfrac{{{a}}}{{e^{{{kx(a)}}}-1}}\right)", v, [(F(0), r"$\infty-\infty$ は $0$ とは限らない. 通分しよう."), (INF, r"$\infty-\infty$ は $\infty$ とは限らない. 通分しよう."), (F(a), "分母を微分した式を確かめよう."), (-v, "符号を確かめよう."), (F(1), "通分してから, ロピタルの定理を2回使う.")],
                    [rf"通分すると $\dfrac{{e^{{{kx(a)}}}-1-{kx(a)}}}{{x(e^{{{kx(a)}}}-1)}}$ で, $\dfrac00$ の形.", rf"$$\lim_{{x\to 0}}\dfrac{{{A}e^{{{kx(a)}}}-{a}}}{{e^{{{kx(a)}}}-1+{A}xe^{{{kx(a)}}}}}=\lim_{{x\to 0}}\dfrac{{{a * a if a > 1 else ''}e^{{{kx(a)}}}}}{{{2 * a}e^{{{kx(a)}}}+{a * a if a > 1 else ''}xe^{{{kx(a)}}}}}={tex_fr(v)}$$"],
                    ["$\\infty-\\infty$ の形. 通分して1つの分数にする.", "ロピタルの定理を2回使う."], f"1/x-{a}/(exp({a}*x)-1)", 0, w=2)
    v = F(a, 2)
    return limp("∞ − ∞ の形の極限", "補足", "1", rf"\left(\dfrac{{{a}x}}{{x-1}}-\dfrac{{{a}}}{{\log x}}\right)".replace("{1x}", "{x}"), v, [(F(0), r"$\infty-\infty$ は $0$ とは限らない. 通分しよう."), (INF, r"$\infty-\infty$ は $\infty$ とは限らない. 通分しよう."), (F(a), "分母を微分した式を確かめよう."), (-v, "符号を確かめよう."), (F(2 * a), "通分してから, ロピタルの定理を2回使う.")],
                [rf"通分すると ${A}\cdot\dfrac{{x\log x-x+1}}{{(x-1)\log x}}$ で, $\dfrac00$ の形.".replace(r"$\cdot", "$"), rf"$$\lim_{{x\to 1}}\dfrac{{x\log x-x+1}}{{(x-1)\log x}}=\lim_{{x\to 1}}\dfrac{{\log x}}{{\log x+\frac{{x-1}}{{x}}}}=\lim_{{x\to 1}}\dfrac{{\frac1x}}{{\frac1x+\frac{{1}}{{x^2}}}}=\dfrac12$$" + (rf"よって ${tex_fr(v)}$." if a > 1 else "")],
                ["$\\infty-\\infty$ の形. 通分して1つの分数にする.", "ロピタルの定理を2回使う."], f"{a}*x/(x-1)-{a}/log(x)", 1, w=0.9)


def g_lhdiff(rng):
    return g_lhprod(rng, ("diff1", "diff2"))


def g_lhpow(rng):
    a = rng.randint(1, 4)
    k = rng.choice(["xx", "x1x", "cos", "expx", "sin"])
    A = "" if a == 1 else str(a)

    def go(lim, body, v, log, e, at, side=0, **kw):
        cands = [(F(0), "$\\log y$ の極限を求めたあと, もとの極限は $e$ の累乗で表す." if v else "$\\log y\\to 0$ なので $y\\to e^0$."), (F(1), "$\\log y$ の極限を求めたあと, もとの極限は $e$ の累乗で表す."), (-v, "符号を確かめよう."), (2 * v, "$\\log y$ の極限を確かめよう."), (INF, "対数をとって調べよう."), ("0", "対数をとって調べよう.")]
        return limp("累乗の形の極限", "補足", lim, body, v, cands, [rf"$y={body}$ とおいて対数をとると $${log}$$", rf"よって, もとの極限は $e^{{{tex_fr(v).replace('dfrac', 'frac')}}}{'=1' if v == 0 else '=e' if v == 1 else ''}$."],
                    ["対数をとって, $\\log y$ の極限を求める.", "$\\log y\\to\\alpha$ ならば $y\\to e^\\alpha$."], e, at, side=side, tex=etex, **kw)
    if k == "xx":
        return go("+0", rf"x^{{{kx(a)}}}", F(0), rf"\log y={kx(a)}\log x=\dfrac{{{A}\log x}}{{\frac1x}}\ \to\ \lim_{{x\to +0}}\dfrac{{\frac{{{a}}}{{x}}}}{{-\frac{{1}}{{x^2}}}}=\lim_{{x\to +0}}(-{kx(a)})=0", f"x**({a}*x)", 0, 1, w=2)
    if k == "x1x":
        return go(r"\infty", rf"x^{{\frac{{{a}}}{{x}}}}", F(0), rf"\log y=\dfrac{{{A}\log x}}{{x}}\ \to\ \lim_{{x\to\infty}}\dfrac{{\frac{{{a}}}{{x}}}}{{1}}=0", f"x**({a}/x)", "oo", M=10000)
    if k == "cos":
        return go("0", rf"(\cos {kx(a)})^{{\frac{{1}}{{x^2}}}}", F(-a * a, 2), rf"\log y=\dfrac{{\log(\cos {kx(a)})}}{{x^2}}\ \to\ \lim_{{x\to 0}}\dfrac{{-{A}\tan {kx(a)}}}{{2x}}=-{tex_fr(F(a * a, 2))}", f"cos({a}*x)**(1/x**2)", 0, w=1.5 / a)
    if k == "expx":
        return go("0", rf"(e^x+{kx(a)})^{{\frac1x}}", F(a + 1), rf"\log y=\dfrac{{\log(e^x+{kx(a)})}}{{x}}\ \to\ \lim_{{x\to 0}}\dfrac{{e^x+{a}}}{{e^x+{kx(a)}}}={a + 1}", f"(exp(x)+{a}*x)**(1/x)", 0, w=0.6 / a)
    return go("0", rf"(1+\sin {kx(a)})^{{\frac1x}}", F(a), rf"\log y=\dfrac{{\log(1+\sin {kx(a)})}}{{x}}\ \to\ \lim_{{x\to 0}}\dfrac{{{A}\cos {kx(a)}}}{{1+\sin {kx(a)}}}={a}", f"(1+sin({a}*x))**(1/x)", 0, w=1 / a)


def g_lhvalid(rng):
    a = rng.randint(2, 5)
    # (TeX, 理由, 式, 点)
    bad = rng.choice([(rf"\displaystyle\lim_{{x\to 0}}\dfrac{{x+{a}}}{{\cos x}}", rf"分子は ${a}$, 分母は $1$ に近づくので, 不定形ではない. 代入して ${a}$.", f"(x+{a})/cos(x)", 0),
                      (rf"\displaystyle\lim_{{x\to 0}}\dfrac{{\sin x}}{{x+{a}}}", rf"分子は $0$, 分母は ${a}$ に近づくので, 不定形ではない. 代入して $0$.", f"sin(x)/(x+{a})", 0),
                      (rf"\displaystyle\lim_{{x\to 0}}\dfrac{{e^x}}{{x^2+{a}}}", rf"分子は $1$, 分母は ${a}$ に近づくので, 不定形ではない. 代入して $\dfrac{{1}}{{{a}}}$.", f"exp(x)/(x**2+{a})", 0),
                      (rf"\displaystyle\lim_{{x\to 1}}\dfrac{{x^2+{a}}}{{x+1}}", rf"分子は ${a + 1}$, 分母は $2$ に近づくので, 不定形ではない. 代入して ${tex_fr(F(a + 1, 2))}$.", f"(x**2+{a})/(x+1)", 1)])
    good = rng.sample([(rf"\displaystyle\lim_{{x\to 0}}\dfrac{{\sin {a}x}}{{x}}", r"$\dfrac00$", f"sin({a}*x)/x", 0), (rf"\displaystyle\lim_{{x\to 1}}\dfrac{{\log x}}{{x^{a}-1}}", r"$\dfrac00$", f"log(x)/(x**{a}-1)", 1),
                       (rf"\displaystyle\lim_{{x\to\infty}}\dfrac{{x^{a}}}{{e^x}}", r"$\dfrac{\infty}{\infty}$", "", "oo"), (rf"\displaystyle\lim_{{x\to 0}}\dfrac{{e^{{{a}x}}-1}}{{x}}", r"$\dfrac00$", f"(exp({a}*x)-1)/x", 0),
                       (rf"\displaystyle\lim_{{x\to\infty}}\dfrac{{\log x}}{{x+{a}}}", r"$\dfrac{\infty}{\infty}$", "", "oo")], 3)
    return Problem("ロピタルの定理が使える形か", "標準", "次の極限のうち, 不定形ではなく, ロピタルの定理を使ってはいけないものを選べ.",
                   [Choice(bad[0], True, value=(bad[2], bad[3]))] + [Choice(t, why=f"これは {f} の不定形なので, ロピタルの定理を使える.", value=(e, p)) for t, f, e, p in good],
                   hints=["分母と分子の極限を, それぞれ調べる.", r"使えるのは $\dfrac00$ か $\dfrac{\infty}{\infty}$ の形のとき."], solution=[bad[1]], meta=dict(kind="valid", e=bad[2], at=bad[3]),
                   graph=dict(kind="near", e=bad[2], a=bad[3], side=0, w=1.5))


REGISTRY_MAX = [
    ProblemType("mx_cub", "閉区間での最大・最小(3次関数)", "基本", g_max_cubic),
    ProblemType("mx_rat", "閉区間での最大・最小(分数関数)", "基本", g_max_rat),
    ProblemType("mx_open", "閉区間でないときの最大・最小", "標準", g_max_open),
    ProblemType("mx_sqrt", "根号を含む関数の最大・最小", "標準", g_max_sqrt),
    ProblemType("mx_app", "最大・最小の図形への応用", "標準", g_max_apply),
    ProblemType("mx_ineq", "不等式が成り立つ条件", "標準", g_max_ineq),
]
REGISTRY_LIM = [
    ProblemType("lh_00", "0/0 の形の極限", "基本", g_lh00),
    ProblemType("lh_inf", "∞/∞ の形の極限", "基本", g_lhinf),
    ProblemType("lh_two", "ロピタルの定理をくり返し使う極限", "標準", g_lhtwice),
    ProblemType("lh_prod", "積の形の極限", "標準", g_lhprod),
    ProblemType("lh_valid", "ロピタルの定理が使える形か", "標準", g_lhvalid),
    ProblemType("lh_diff", "∞ − ∞ の形の極限", "補足", g_lhdiff),
    ProblemType("lh_pow", "累乗の形の極限", "補足", g_lhpow),
]


def tab_max():
    render("maxmin", REGISTRY_MAX, "関数の最大・最小", IIA)


def tab_lim():
    render("lhopital", REGISTRY_LIM, "不定形の極限", IIA)
