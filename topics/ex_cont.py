"""数学IIA 1章 2節 の演習(5. 関数の連続, コラム 二分法とニュートン法)

REGISTRY_CONT 基本:右側極限・左側極限 / x = a での値を決める / つなぎ目の定数 / 解のある区間　標準:連続と微分可能の判定 / 微分可能になる定数
REGISTRY_NUM  基本:二分法を2回 / ニュートン法を1回　標準:くり返しの回数 / ニュートン法の式
meta は検算用。graph はダウンロード用 HTML の動かせるグラフ(worksheet.py)。
"""
from fractions import Fraction

from topics.courses import IIA
from topics.ex_core import INF, Choice, Problem, ProblemType, Retry, fac, lin_tex, nz, pick, poly_tex, render, tex_fr
from topics.ex_trig import four

F = Fraction


def cases(a, ca, b, cb):
    return rf"$$f(x)=\begin{{cases}}{a}&({ca})\\ {b}&({cb})\end{{cases}}$$"


# ------------------------------------------------------------
# 5. 関数の連続:基本
# ------------------------------------------------------------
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
    return Problem("右側極限・左側極限", "基本", rf"極限 $\displaystyle\lim_{{x\to {to}}}\dfrac{{{num}}}{{|{xa}|}}$ を求めよ.", pick(v, cands),
                   hints=[rf"$x\to {to}$ では $x{'>' if s > 0 else '<'}{a}$ なので, $|{xa}|={ab}$.", "絶対値をはずしてから, 因数分解して約分する."],
                   solution=[rf"$x{'>' if s > 0 else '<'}{a}$ のとき $|{xa}|={ab}$ なので, "
                             rf"$$\lim_{{x\to {to}}}\dfrac{{{fac(a)}{fac(b)}}}{{{ab}}}=\lim_{{x\to {to}}}{res}={tex_fr(v)}$$"],
                   meta=dict(kind="limit", at=a, side=s, expr=f"(x-({a}))*(x-({b}))/Abs(x-({a}))"), graph=dict(kind="near", e=f"(x-({a}))*(x-({b}))/Abs(x-({a}))", a=a, side=0, w=4))


def g_hole(rng):
    kind = rng.choice(["fac", "fac", "root", "sin"])
    if kind == "fac":
        a, b = nz(rng, -4, 4), nz(rng, -5, 5)
        if a == b:
            raise Retry
        v = F(a - b)
        num, den = poly_tex([a * b, -(a + b), 1], "x"), lin_tex([(1, "x")], -a)
        e = f"(x-({a}))*(x-({b}))/(x-({a}))"
        how = rf"=\lim_{{x\to {a}}}\dfrac{{{fac(a)}{fac(b)}}}{{{den}}}=\lim_{{x\to {a}}}{fac(b)}"
        cands = [(F(0), "分子の値だけを見ていないか. 分母も $0$ になるので, 約分してから極限をとる."), (F(a), "約分したあとの式に代入しよう."), (-v, "符号を確かめよう."), (F(a + b), "因数分解の符号を確かめよう."), (F(b), "約分したあとの式に代入しよう."), (v + 1, "計算を確かめよう.")]
    elif kind == "root":
        c, a = rng.randint(1, 4), nz(rng, -3, 5)
        b = c * c - a
        if b == 0:
            raise Retry
        v = F(1, 2 * c)
        num, den = rf"\sqrt{{{lin_tex([(1, 'x')], b)}}}-{c}", lin_tex([(1, "x")], -a)
        e = f"(sqrt(x+({b}))-{c})/(x-({a}))"
        how = rf"=\lim_{{x\to {a}}}\dfrac{{1}}{{\sqrt{{{lin_tex([(1, 'x')], b)}}}+{c}}}"
        cands = [(F(1, c), rf"分母は ${c}+{c}={2 * c}$ に近づく."), (F(0), "分母も $0$ になるので, 有理化してから極限をとる."), (F(2 * c), "分母と分子が逆になっていないか."), (-v, "符号を確かめよう.")]
    else:
        k, m, a = rng.randint(2, 6), rng.randint(1, 4), 0
        if k == m:
            raise Retry
        v = F(k, m)
        num, den = rf"\sin {k}x", "x" if m == 1 else f"{m}x"
        e = f"sin({k}*x)/({m}*x)"
        how = rf"=\lim_{{x\to 0}}{tex_fr(v)}\cdot\dfrac{{\sin {k}x}}{{{k}x}}"
        cands = [(F(1), rf"$\dfrac{{\sin\theta}}{{\theta}}\to 1$ の形に係数をそろえよう."), (F(0), "分母も $0$ に近づく."), (1 / v, "分母と分子が逆になっていないか."), (F(k * m), "係数を確かめよう."), (F(k + 1), "計算を確かめよう.")]
    return Problem("連続になるように値を決める", "基本", "関数 " + cases(rf"\dfrac{{{num}}}{{{den}}}", rf"x\neq {a}", "k", f"x={a}") + rf" が $x={a}$ で連続になるように, 定数 $k$ の値を定めよ.", pick(v, cands),
                   hints=[rf"連続の条件は $\displaystyle\lim_{{x\to {a}}}f(x)=f({a})$.", rf"$k=\displaystyle\lim_{{x\to {a}}}\dfrac{{{num}}}{{{den}}}$ を求める."],
                   solution=[rf"$$k=\lim_{{x\to {a}}}\dfrac{{{num}}}{{{den}}}{how}={tex_fr(v)}$$"],
                   meta=dict(kind="limit", expr=e, at=a), graph=dict(kind="near", e=e, a=a, side=0, w=4 if kind != "sin" else 2))


def g_glue(rng):
    p = nz(rng, -2, 3)
    m, n, b = nz(rng, -4, 4), rng.randint(-5, 5), rng.randint(-3, 3)
    L = m * p + n                                            # 左:mx + n
    c = L - (p * p + b * p)                                  # 右:x^2 + bx + c
    lt, rt = lin_tex([(m, "x")], n), lin_tex([(1, "x^2"), (b, "x")]) + "+c"
    swap = rng.random() < 0.5
    # swap なら, 左右を入れかえる
    parts = ((rt, f"x<{p}"), (lt, rf"x\geqq {p}")) if swap else ((lt, f"x<{p}"), (rt, rf"x\geqq {p}"))
    cands = [(F(L), "$x$ を代入した値どうしを等しくしよう. 2次式のほうの値も計算する."), (F(-c), "移項するときの符号を確かめよう."), (F(n), rf"$x=0$ ではなく $x={p}$ での値を比べる."), (F(L + p * p + b * p), "移項するときの符号を確かめよう."), (F(c + 1), "計算を確かめよう."), (F(c - 2), "計算を確かめよう.")]
    right = p * p + b * p
    e1, e2 = f"({m})*x+({n})", f"x**2+({b})*x+c"
    return Problem("つなぎ目が連続になる定数", "基本", "関数 " + cases(parts[0][0], parts[0][1], parts[1][0], parts[1][1]) + rf" が $x={p}$ で連続になるように, 定数 $c$ の値を定めよ.", pick(F(c), cands),
                   hints=[rf"$x\to {p}-0$ と $x\to {p}+0$ の極限値が一致すればよい.", rf"2つの式に $x={p}$ を代入した値を等しくする."],
                   solution=[rf"1次式のほうの値は ${L}$, 2次式のほうの値は ${right}+c$.".replace("$0+c$", "$c$"), rf"これらが等しいので $c={c}$."],
                   meta=dict(kind="glue", p=p, lin=(m, n), quad=(1, b)),
                   graph=dict(kind="params", curve=e2 if swap else e1, curve2=e1 if swap else e2, at=p, view=[p - 4, p + 4, min(L, right) - 6, max(L, right) + 6], note="c を動かして, つなぎ目をぴったり合わせよう.",
                              params=[dict(name="c", min=-20, max=20, step=1, init=0)]))


def fcub(b, c, x):
    return F(x) ** 3 + b * F(x) + c


def g_ivt(rng):
    b, c = rng.randint(1, 6), nz(rng, -25, 25)
    m = next(k for k in range(-5, 5) if fcub(b, c, k) < 0 <= fcub(b, c, k + 1)) if fcub(b, c, -5) < 0 < fcub(b, c, 5) else None
    if m is None or fcub(b, c, m + 1) == 0 or not -3 <= m <= 2:
        raise Retry
    f = poly_tex([c, b, 0, 1], "x")

    def iv(k):
        return f"{k}<x<{k + 1}"

    def why(k):
        u, v = fcub(b, c, k), fcub(b, c, k + 1)
        return rf"$f({k})={u}$, $f({k + 1})={v}$ で, 符号が同じ. この方程式の解はここにはない."
    others = [k for k in (m - 1, m + 1, m + 2, m - 2) if -4 <= k <= 4][:3]
    return Problem("中間値の定理と解のある区間", "基本", rf"方程式 ${f}=0$ は, ただ1つの実数解をもつ. 解のある区間を選べ.",
                   [Choice(iv(m), True, value=m)] + [Choice(iv(k), why=why(k), value=k) for k in others],
                   hints=[rf"$f(x)={f}$ は連続なので, 両端の符号が異なる区間に解がある.", "整数を代入して, 符号が変わるところをさがす."],
                   solution=[rf"$f(x)={f}$ とおくと, $f(x)$ は連続で, $f({m})={fcub(b, c, m)}<0$, $f({m + 1})={fcub(b, c, m + 1)}>0$.", rf"中間値の定理より, 解は ${iv(m)}$ にある."],
                   meta=dict(kind="ivt", b=b, c=c), graph=dict(kind="trace", fs=[[f"x**3+{b}*x+({c})", "f(x)"]], x=[-4, 4], t=0))


# ------------------------------------------------------------
# 5. 関数の連続:標準
# ------------------------------------------------------------
KIND = [r"\text{連続で, 微分可能}", r"\text{連続だが, 微分可能でない}", r"\text{極限値はあるが, 連続でない}", r"\text{極限値がなく, 連続でない}"]


def g_kind(rng):
    a, b = rng.randint(-3, 3), nz(rng, -3, 3)
    u = lin_tex([(1, "x")], -a)
    ab = f"|{u}|"
    B = f"{'+' if b > 0 else '-'}{abs(b)}"
    ua = f"(x-({a}))"
    st, k, why, e = rng.choice([
        (rf"$f(x)={fac(a)}{ab}$", 0, rf"$\dfrac{{f({a}+h)-f({a})}}{{h}}=\dfrac{{h|h|}}{{h}}=|h|\to 0$ なので微分可能である. 微分可能なので連続でもある.", f"{ua}*Abs{ua}"),
        (rf"$f(x)={ab}{B}$", 1, rf"$x\to {a}$ で $f(x)\to f({a})={b}$ なので連続. しかし $\dfrac{{|h|}}{{h}}$ は右から $1$, 左から $-1$ に近づくので, 微分可能でない.", f"Abs{ua}+({b})"),
        (rf"$f(x)=\sqrt[3]{{{u}}}$", 1, rf"$x\to {a}$ で $f(x)\to 0=f({a})$ なので連続. しかし $\dfrac{{\sqrt[3]{{h}}}}{{h}}=\dfrac{{1}}{{\sqrt[3]{{h^2}}}}\to\infty$ なので, 微分可能でない.", f"(Abs{ua}+1e-12)**(1/3)*{ua}/(Abs{ua}+1e-12)"),
        ("関数 " + cases(rf"\dfrac{{{poly_tex([a * (a - b), b - 2 * a, 1], 'x')}}}{{{u}}}", rf"x\neq {a}", str(b + rng.choice([1, 2, -1])), f"x={a}"), 2,
         rf"$x\neq {a}$ では $f(x)={lin_tex([(1, 'x')], b - a)}$ なので, 極限値は ${b}$. しかし $f({a})$ の値と異なるので, 連続でない.", f"{ua}*(x+({b - a}))/{ua}"),
        ("関数 " + cases(rf"\dfrac{{{ab}}}{{{u}}}", rf"x\neq {a}", "0", f"x={a}"), 3, "右からの極限値は $1$, 左からの極限値は $-1$ で一致しないので, 極限値がない.", f"Abs{ua}/{ua}"),
    ])
    whys = ["微分可能かどうかは, 右からと左からの平均変化率の極限を比べて確かめる.", r"連続の条件 $\displaystyle\lim_{x\to a}f(x)=f(a)$ と, 微分可能の条件を順に確かめよう.",
            "極限値と $f(a)$ の値を, それぞれ求めて比べよう.", "右からの極限値と左からの極限値を, それぞれ求めて比べよう."]
    return Problem("連続と微分可能の判定", "標準", ("" if st.startswith("関数") else "関数 ") + st + rf" は, $x={a}$ でどのようになるか.",
                   [Choice(t, i == k, why="" if i == k else whys[i], value=i) for i, t in enumerate(KIND)],
                   hints=[rf"まず $\displaystyle\lim_{{x\to {a}}}f(x)$ と $f({a})$ を比べる.", rf"連続なら, 次に $\displaystyle\lim_{{h\to 0}}\dfrac{{f({a}+h)-f({a})}}{{h}}$ があるかを調べる."],
                   solution=[why], meta=dict(kind="cont", k=k, e=e, a=a, b=b), graph=dict(kind="trace", fs=[[e, "f(x)"]], x=[a - 3, a + 3], t=a + 1))


def g_smooth(rng):
    p, q, r = nz(rng, -2, 3), rng.randint(-4, 4), rng.randint(-3, 3)
    a = 2 * p + q                                            # 左:x^2 + qx + r, 右:ax + b
    b = p * p + q * p + r - a * p
    if a == 0 or b == 0:
        raise Retry
    lt = poly_tex([r, q, 1], "x")
    cands = [((a, -b), "連続の条件の式で, 移項の符号を確かめよう."), ((a, r), rf"$x=0$ ではなく $x={p}$ での値を比べる."), ((p, p * p + q * p + r - p * p), "傾きの条件には, 左側の式の導関数の値を使う."),
             ((q, p * p + r), rf"導関数 ${poly_tex([q, 2], 'x')}$ に $x={p}$ を代入する."), ((-a, b + 2 * a * p), "傾きの符号を確かめよう."), ((a, b + 1), "連続の条件を確かめよう.")]
    return Problem("微分可能になる定数", "標準", "関数 " + cases(lt, rf"x\leqq {p}", "ax+b", f"x>{p}") + rf" が $x={p}$ で微分可能になるように, 定数 $a$, $b$ の値を定めよ.",
                   pick((a, b), cands, lambda v: rf"a={v[0]},\ b={v[1]}"),
                   hints=["微分可能ならば連続なので, まず連続の条件を使う.", "次に, 左側と右側の接線の傾きを等しくする."],
                   solution=[rf"連続の条件: ${lin_tex([(p, 'a'), (1, 'b')])}={p * p + q * p + r}$.", rf"傾きの条件: 左側は $({lt})'={poly_tex([q, 2], 'x')}$ で $x={p}$ のとき ${a}$, 右側は $a$. よって $a={a}$, $b={b}$."],
                   meta=dict(kind="smooth", p=p, q=q, r=r),
                   graph=dict(kind="params", curve=f"x**2+({q})*x+({r})", curve2="a*x+b", at=p, view=[p - 4, p + 4, min(0, p * p + q * p + r) - 6, max(0, p * p + q * p + r) + 6], note="a, b を動かして, つなぎ目をなめらかにつなげよう.",
                              params=[dict(name="a", min=-12, max=12, step=1, init=0), dict(name="b", min=-20, max=20, step=1, init=0)]))


# ------------------------------------------------------------
# コラム 二分法とニュートン法
# ------------------------------------------------------------
def g_bisect(rng):
    b, c = rng.randint(1, 6), nz(rng, -25, 25)
    ks = [k for k in range(-3, 3) if fcub(b, c, k) < 0 < fcub(b, c, k + 1)]
    if not ks:
        raise Retry
    m = ks[0]
    f = poly_tex([c, b, 0, 1], "x")
    lo, hi, log = F(m), F(m + 1), []
    for _ in range(2):
        mid = (lo + hi) / 2
        v = fcub(b, c, mid)
        if v == 0:
            raise Retry
        keep = (lo, mid) if v > 0 else (mid, hi)
        log.append((mid, v, keep))
        lo, hi = keep
    i0 = int((lo - m) * 4)

    def iv(i):
        return rf"{tex_fr(m + F(i, 4))}<x<{tex_fr(m + F(i + 1, 4))}"
    first = log[0]
    whys = {i: (rf"1回目の中点で $f\left({tex_fr(first[0])}\right)={tex_fr(first[1])}$. 符号の変わるほうの半分を残そう." if (i < 2) != (i0 < 2) else rf"2回目の中点で $f\left({tex_fr(log[1][0])}\right)={tex_fr(log[1][1])}$. 符号の変わるほうの半分を残そう.") for i in range(4)}
    return Problem("二分法", "基本", rf"$f(x)={f}$ とする. 方程式 $f(x)=0$ の解がある区間 ${m}<x<{m + 1}$ から始めて, 二分法を2回行ったときに残る区間を選べ.",
                   [Choice(iv(i), i == i0, why="" if i == i0 else whys[i], value=i) for i in range(4)],
                   hints=[rf"中点 $\dfrac{{a+b}}{{2}}$ での値の符号を調べる. $f({m})<0$, $f({m + 1})>0$ である.", "値が正なら左半分, 負なら右半分を残す($f(x)$ が増加する場合)."],
                   solution=[rf"{j + 1}回目: $f\left({tex_fr(mid)}\right)={tex_fr(v)}{'>' if v > 0 else '<'}0$ なので ${tex_fr(k[0])}<x<{tex_fr(k[1])}$." for j, (mid, v, k) in enumerate(log)],
                   meta=dict(kind="bisect", b=b, c=c, m=m), graph=dict(kind="bisect", e=f"x**3+{b}*x+({c})", a=m, b=m + 1))


def g_newton1(rng):
    kind = rng.choice(["sq", "cub"])
    if kind == "sq":
        N, x0 = rng.choice([2, 3, 5, 6, 7, 10, 11, 13]), rng.randint(1, 4)
        fx, dx = F(x0 * x0 - N), F(2 * x0)
        f, d, e, de = f"x^2-{N}", "2x", f"x**2-{N}", "2*x"
    else:
        b, c, x0 = rng.randint(1, 4), nz(rng, -9, 9), rng.choice([-2, -1, 1, 2])
        fx, dx = fcub(b, c, x0), F(3 * x0 * x0 + b)
        f, d, e, de = poly_tex([c, b, 0, 1], "x"), f"3x^2+{b}", f"x**3+{b}*x+({c})", f"3*x**2+{b}"
    if fx == 0 or abs(fx / dx) > 3:
        raise Retry
    v = x0 - fx / dx
    cands = [(x0 + fx / dx, r"符号を確かめよう. $x_1=x_0-\dfrac{f(x_0)}{f'(x_0)}$."), (fx / dx, "$x_0$ から引くのを忘れていないか."), (x0 - dx / fx, "分母と分子が逆になっていないか."), (x0 - fx, "$f'(x_0)$ で割るのを忘れていないか."), (-fx / dx, "$x_0$ から引くのを忘れていないか.")]
    return Problem("ニュートン法を1回", "基本", rf"方程式 ${f}=0$ に, 初期値 $x_0={x0}$ としてニュートン法を1回使ったときの $x_1$ を求めよ.", pick(v, cands),
                   hints=[r"$x_1=x_0-\dfrac{f(x_0)}{f'(x_0)}$.", rf"$f(x)={f}$, $f'(x)={d}$."],
                   solution=[rf"$f({x0})={fx}$, $f'({x0})={dx}$ より $$x_1={x0}-\dfrac{{{fx}}}{{{dx}}}={tex_fr(v)}$$"],
                   meta=dict(kind="newton", f=e, x0=x0), graph=dict(kind="newton", e=e, d=de, x0=x0, x=[-4, 5]))


def g_steps(rng):
    w, k, c = rng.choice([1, 1, 2, 4, 8]), rng.choice([1, 2, 3, 4]), rng.choice([1, 2, 5])
    R = 10 ** k * (1 if c == 1 else c)                         # 幅を 1/R 以下にする
    n = next(i for i in range(60) if 2 ** i >= w * R)
    if n < 4 or 2 ** n == w * R:
        raise Retry
    a = rng.randint(-3, 3)
    cands = [(n - 1, rf"${n - 1}$ 回では, 幅はまだ $\dfrac{{{w}}}{{{2 ** (n - 1)}}}$ で, 条件を満たさない."), (n + 1, rf"${n + 1}$ 回でも条件を満たすが, 最小ではない."), (w * R, "1回で幅は半分になる. $1$ ずつ減るのではない."), (n + 3, "最小の回数を求める.")]
    return Problem("二分法のくり返しの回数", "標準", rf"区間 ${a}<x<{a + w}$ から始めて二分法をくり返す. 区間の幅を $\dfrac{{1}}{{{R}}}$ 以下にするために必要な最小の回数を求めよ.",
                   pick(n, cands, str), hints=[rf"$n$ 回後の区間の幅は $\dfrac{{{w}}}{{2^n}}$.", "$2^{10}=1024$ を使う."],
                   solution=[rf"$\dfrac{{{w}}}{{2^n}}\leqq\dfrac{{1}}{{{R}}}$ より $2^n\geqq {w * R}$.", rf"$2^{{{n - 1}}}={2 ** (n - 1)}$, $2^{{{n}}}={2 ** n}$ なので ${n}$ 回."],
                   meta=dict(kind="steps", w=w, R=R), graph=dict(kind="bisect", e=f"x-({a})-{w}*0.3819", a=a, b=a + w))


def g_formula(rng):
    N, k = rng.choice([2, 3, 5, 6, 7, 10]), rng.choice(["sq", "cub", "inv"])
    X = "x_n"
    if k == "sq":
        q, name, ok = f"x^2-{N}=0", rf"\sqrt{{{N}}}", rf"\dfrac12\left({X}+\dfrac{{{N}}}{{{X}}}\right)"
        wrong = [(rf"\dfrac12\left({X}-\dfrac{{{N}}}{{{X}}}\right)", "引いて整理するときの符号を確かめよう."), (rf"\dfrac12\left(3{X}-\dfrac{{{N}}}{{{X}}}\right)", r"$\dfrac{f(x_n)}{f'(x_n)}$ を足していないか. 引き算である."), (rf"{X}-\dfrac{{2{X}}}{{{X}^2-{N}}}", "分母と分子が逆になっていないか.")]
        mid, e, d, x0 = rf"\dfrac{{{X}^2-{N}}}{{2{X}}}", f"x**2-{N}", "2*x", N
    elif k == "cub":
        q, name, ok = f"x^3-{N}=0", rf"\sqrt[3]{{{N}}}", rf"\dfrac13\left(2{X}+\dfrac{{{N}}}{{{X}^2}}\right)"
        wrong = [(rf"\dfrac13\left(2{X}-\dfrac{{{N}}}{{{X}^2}}\right)", "引いて整理するときの符号を確かめよう."), (rf"\dfrac13\left(4{X}-\dfrac{{{N}}}{{{X}^2}}\right)", r"$\dfrac{f(x_n)}{f'(x_n)}$ を足していないか. 引き算である."), (rf"\dfrac12\left({X}+\dfrac{{{N}}}{{{X}^2}}\right)", "$(x^3)'=3x^2$ を確かめよう.")]
        mid, e, d, x0 = rf"\dfrac{{{X}^3-{N}}}{{3{X}^2}}", f"x**3-{N}", "3*x**2", 2.5
    else:
        q, name, ok = rf"\dfrac1x-{N}=0", rf"\dfrac{{1}}{{{N}}}", rf"{X}(2-{N}{X})"
        wrong = [(rf"{X}(2+{N}{X})", "整理するときの符号を確かめよう."), (rf"{N}{X}^2", r"$\dfrac{f(x_n)}{f'(x_n)}$ を足していないか. 引き算である."), (rf"{X}(1-{N}{X})", "$x_n$ から引く計算を確かめよう.")]
        mid, e, d, x0 = rf"\dfrac{{\frac{{1}}{{{X}}}-{N}}}{{-\frac{{1}}{{{X}^2}}}}", f"1/x-{N}", "-1/x**2", round(0.4 / N, 2)
    return Problem("ニュートン法の式", "標準", rf"${name}$ の近似値を求めるために, 方程式 ${q}$ にニュートン法を使う. $x_{{n+1}}$ を $x_n$ の式で表せ.", four("x_{n+1}=" + ok, [("x_{n+1}=" + t, w) for t, w in wrong]),
                   hints=[r"$x_{n+1}=x_n-\dfrac{f(x_n)}{f'(x_n)}$.", "代入してから, 1つの式に整理する."], solution=[rf"$$x_{{n+1}}=x_n-{mid}={ok}$$"],
                   meta=dict(kind="nform", f=e), graph=dict(kind="newton", e=e, d=d, x0=x0, x=[-1, max(4, N + 0.5)] if k == "sq" else [-0.5, 3.5] if k == "cub" else [0.02, 1.2]))


REGISTRY_CONT = [
    ProblemType("lm_side", "右側極限・左側極限", "基本", g_side),
    ProblemType("cn_hole", "連続になるように値を決める", "基本", g_hole),
    ProblemType("cn_glue", "つなぎ目が連続になる定数", "基本", g_glue),
    ProblemType("cn_ivt", "中間値の定理と解のある区間", "基本", g_ivt),
    ProblemType("cn_kind", "連続と微分可能の判定", "標準", g_kind),
    ProblemType("cn_smooth", "微分可能になる定数", "標準", g_smooth),
]
REGISTRY_NUM = [
    ProblemType("nb_bisect", "二分法", "基本", g_bisect),
    ProblemType("nb_newton", "ニュートン法を1回", "基本", g_newton1),
    ProblemType("nb_steps", "二分法のくり返しの回数", "標準", g_steps),
    ProblemType("nb_form", "ニュートン法の式", "標準", g_formula),
]


def tab_cont():
    render("cont", REGISTRY_CONT, "関数の連続", IIA)


def tab_num():
    render("num", REGISTRY_NUM, "二分法とニュートン法", IIA)
