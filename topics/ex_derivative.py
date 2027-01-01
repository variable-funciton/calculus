"""数学IIA 1章 1節 の演習(3. 微分係数, 4. 導関数 / 5. 導関数の性質)

REGISTRY_DEF(定義)  基本:平均変化率 / 微分係数 / 導関数の定義の式　標準:分数関数・無理関数の微分係数 / 微分係数で表す極限
REGISTRY_RULE(性質) 基本:整式 / 積 / 商 / 負の指数 / 有理数の指数 / f(ax+b)　標準:分母が2次の商 / 値だけから求める / 係数の決定 / 接線の傾き
meta は検算用, graph はダウンロード用 HTML の動かせるグラフ(worksheet.py)。
"""
from fractions import Fraction
from math import gcd

from topics.courses import IIA
from topics.ex_core import Choice, Problem, ProblemType, Retry, fac, lin_tex, nz, pick, poly_tex, render, tex_fr

F = Fraction


def pv(c, x):
    """整式の値(c は定数項から)"""
    return sum(F(a) * F(x) ** k for k, a in enumerate(c))


def pd(c):
    return [k * a for k, a in enumerate(c)][1:] or [0]


def padd(a, b):
    n = max(len(a), len(b))
    return [(a[i] if i < len(a) else 0) + (b[i] if i < len(b) else 0) for i in range(n)]


def pmul(a, b):
    out = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i + j] += x * y
    return out


def trim(c):
    c = list(c)
    while len(c) > 1 and c[-1] == 0:
        c.pop()
    return tuple(c)


def px(c):
    """整式の TeX"""
    return poly_tex(list(trim(c)), "x")


def ex(c):
    """整式の計算式(Python と JavaScript の両方で読める形)"""
    return "+".join(f"({a})*x**{k}" if k else f"({a})" for k, a in enumerate(c))


def par(t):
    """負の数や2項以上の式に括弧を付ける"""
    return f"({t})" if t.startswith("-") or "+" in t or "-" in t else t


def quad_f(rng):
    return [rng.randint(-4, 4), rng.randint(-5, 5), rng.choice([1, 1, 2, 3, -1, -2])]


# ------------------------------------------------------------
# 3, 4:定義
# ------------------------------------------------------------
def g_rate(rng):
    c = quad_f(rng)
    a, n = rng.randint(-3, 2), rng.randint(2, 4)
    b = a + n
    fa, fb = pv(c, a), pv(c, b)
    v = (fb - fa) / n
    if v == 0:
        raise Retry
    cands = [(fb - fa, rf"$y$ の変化量を, $x$ の変化量 ${b}-{par(str(a))}={n}$ で割る."),
             (F(n) / (fb - fa), "分母と分子が逆. ($y$ の変化量)÷($x$ の変化量)である."),
             (pv(pd(c), a), rf"それは $x={a}$ での微分係数. 平均変化率では極限をとらない."),
             (-v, "分母と分子で, 引く順番をそろえよう."), (pv(pd(c), b), rf"それは $x={b}$ での微分係数.")]
    return Problem("平均変化率", "基本", rf"関数 $f(x)={px(c)}$ で, $x$ が ${a}$ から ${b}$ まで変わるときの平均変化率を求めよ.", pick(v, cands),
                   hints=[r"平均変化率は $\dfrac{f(b)-f(a)}{b-a}$.", rf"$f({a})$ と $f({b})$ を計算する."],
                   solution=[rf"$f({a})={fa}$, $f({b})={fb}$ より "
                             rf"$$\dfrac{{f({b})-f({a})}}{{{b}-{par(str(a))}}}=\dfrac{{{fb}-{par(str(fa))}}}{{{n}}}={tex_fr(v)}$$"],
                   meta=dict(kind="rate", f=ex(c), a=a, b=b),
                   graph=dict(kind="secant", e=ex(c), a=a, h=n, slope=float(pv(pd(c), a))))


def g_coef(rng):
    c = quad_f(rng)
    p = nz(rng, -3, 3)
    d = pd(c)
    v, fp = pv(d, p), pv(c, p)
    if v == 0:
        raise Retry
    A, B = c[2], int(v)
    cands = [(fp, rf"それは $f({p})$ の値. 微分係数は接線の傾きである."),
             (F(A * p + c[1]), rf"$(x^2)'=2x$ の $2$ を忘れていないか. $({p}+h)^2$ の展開を確かめよう."),
             (F(0), r"$\dfrac00$ の形になるだけでは答えは決まらない. $h$ で約分してから $h\to 0$ とする."),
             (v + A, r"$h$ で約分したあと, 残った $h$ は $0$ に近づく."), (-v, "符号を確かめよう.")]
    return Problem("微分係数(定義)", "基本", rf"関数 $f(x)={px(c)}$ の $x={p}$ における微分係数 $f'({p})$ を求めよ.", pick(v, cands),
                   hints=[rf"$f'({p})=\displaystyle\lim_{{h\to 0}}\dfrac{{f({p}+h)-f({p})}}{{h}}$.", rf"分子を計算して, $h$ で約分する. 定数項は打ち消し合う."],
                   solution=[rf"$f({p}+h)={px([fp, B, A]).replace('x', 'h')}$, $f({p})={fp}$ より "
                             rf"$$f'({p})=\lim_{{h\to 0}}\dfrac{{{poly_tex([0, B, A], 'h')}}}{{h}}=\lim_{{h\to 0}}({poly_tex([B, A], 'h')})={B}$$"],
                   meta=dict(kind="value", f=ex(c), at=p),
                   graph=dict(kind="secant", e=ex(c), a=p, h=2, slope=float(v)))


def g_defexpr(rng):
    a, b, c = rng.choice([1, 2, 3, -1, -2]), nz(rng, -5, 5), nz(rng, -5, 5)
    d = lin_tex([(2 * a, "x")], b)

    def q(u, w, k):
        """u x + w h + k"""
        return lin_tex([(u, "x"), (w, "h")], k)
    ok = q(2 * a, a, b)
    cands = [(q(2 * a, 0, b), r"それは $h\to 0$ としたあとの導関数. まだ極限はとっていない."),
             (q(a, a, b), r"$(x+h)^2-x^2=2xh+h^2$ の $2$ を忘れていないか."),
             (q(2 * a, a, b + c), "定数項は引き算で打ち消し合う."),
             (q(2 * a, 1, b) if a != 1 else q(2 * a, 2, b), rf"$h^2$ の係数 ${a}$ を確かめよう.")]
    f = px([c, b, a])
    return Problem("導関数の定義の式", "基本", rf"$f(x)={f}$ のとき, $\dfrac{{f(x+h)-f(x)}}{{h}}$ $(h\neq 0)$ を計算して簡単にせよ.", pick(ok, cands),
                   hints=[r"$f(x+h)$ は, $x$ のところすべてに $x+h$ を代入する.", r"$(x+h)^2-x^2=2xh+h^2$."],
                   solution=[rf"$$f(x+h)-f(x)={'' if a == 1 else '-' if a == -1 else a}(2xh+h^2){'+' if b > 0 else '-'}{'' if abs(b) == 1 else abs(b)}h$$",
                             rf"$h$ で割ると ${ok}$. ここで $h\to 0$ とすると, 導関数 $f'(x)={d}$ が得られる."],
                   meta=dict(kind="defexpr", abc=(a, b, c)),
                   graph=dict(kind="deriv", e=ex([c, b, a]), d=ex([b, 2 * a]), x=[-4, 4], t=1))


def g_frac_root(rng):
    if rng.random() < 0.5:
        k, p, m = rng.choice([1, 2, 3, 4, -1, -2, 6]), rng.randint(-2, 3), nz(rng, -3, 3)
        b = m - p                                   # f(x) = k/(x+b), p + b = m
        v = F(-k, m * m)
        xb = lin_tex([(1, "x")], b)
        cands = [(-v, rf"$\dfrac{{1}}{{m+h}}-\dfrac1m=\dfrac{{-h}}{{m(m+h)}}$ の符号に注意しよう."),
                 (F(k, m), rf"それは $f({p})$ の値."), (F(-k, m), rf"分母は $({m}+h)\cdot({m})$ なので, 極限では ${m * m}$ になる."),
                 (F(0), r"$h$ で約分してから $h\to 0$ とする."), (F(-k, 2 * m), rf"$({m})^2$ と $2\cdot({m})$ を取りちがえていないか."), (F(k), "分母が何に近づくかを確かめよう.")]
        w = par(str(m))
        return Problem("分数関数の微分係数", "標準", rf"関数 $f(x)=\dfrac{{{k}}}{{{xb}}}$ について, 定義にしたがって $f'({p})$ を求めよ.", pick(v, cands),
                       hints=[rf"$f({p}+h)=\dfrac{{{k}}}{{{m}+h}}$, $f({p})={tex_fr(F(k, m))}$.", "通分して, 分子の $h$ を約分する."],
                       solution=[rf"$$\dfrac{{f({p}+h)-f({p})}}{{h}}=\dfrac{{{k}}}{{h}}\left(\dfrac{{1}}{{{m}+h}}-{tex_fr(F(1, m)) if m > 0 else par(tex_fr(F(1, m)))}\right)"
                                 rf"=\dfrac{{{k}}}{{h}}\cdot\dfrac{{-h}}{{{w}({m}+h)}}=\dfrac{{{-k}}}{{{w}({m}+h)}}$$",
                                 rf"$h\to 0$ とすると $f'({p})={tex_fr(v)}$."],
                       meta=dict(kind="value", f=f"({k})/(x+({b}))", at=p),
                       graph=dict(kind="secant", e=f"({k})/(x+({b}))", a=p, h=0.5 if m > 0 else -0.5, slope=float(v)))
    c, p = rng.randint(1, 4), rng.randint(-2, 5)
    b = c * c - p                                   # f(x) = √(x+b), p + b = c²
    if b == 0 and c == 1:
        raise Retry
    v = F(1, 2 * c)
    inner = lin_tex([(1, "x")], b)
    cands = [(F(1, c), rf"分母は $\sqrt{{{c * c}+h}}+{c}$ で, ${c}+{c}={2 * c}$ に近づく."), (F(c), rf"それは $f({p})$ の値."), (F(2 * c), "分母と分子が逆になっていないか."),
             (F(0), "分子を有理化して, $h$ で約分してから $h\\to 0$ とする."), (-v, "符号を確かめよう."), (F(1, 2), "分母が何に近づくかを確かめよう.")]
    return Problem("無理関数の微分係数", "標準", rf"関数 $f(x)=\sqrt{{{inner}}}$ について, 定義にしたがって $f'({p})$ を求めよ.", pick(v, cands),
                   hints=[rf"$f({p}+h)=\sqrt{{{c * c}+h}}$, $f({p})={c}$.", "分子を有理化する."],
                   solution=[rf"$$\dfrac{{\sqrt{{{c * c}+h}}-{c}}}{{h}}=\dfrac{{({c * c}+h)-{c * c}}}{{h\left(\sqrt{{{c * c}+h}}+{c}\right)}}=\dfrac{{1}}{{\sqrt{{{c * c}+h}}+{c}}}$$",
                             rf"$h\to 0$ とすると $f'({p})=\dfrac{{1}}{{{c}+{c}}}={tex_fr(v)}$."],
                   meta=dict(kind="value", f=f"sqrt(x+({b}))", at=p),
                   graph=dict(kind="secant", e=f"sqrt(x+({b}))", a=p, h=2, slope=float(v)))


def g_limform(rng):
    m, n = rng.randint(1, 5), rng.choice([0, 1, 2, 3])
    r = rng.choice([1, 1, 2, 3])
    if (m, n, r) == (1, 0, 1) or n and m == 1 == n and r == 1 and rng.random() < 0.5:
        raise Retry
    v = F(m + n, r)

    def t(q):
        q = F(q)
        s = "-" if q < 0 else ""
        q = abs(q)
        return s + ("" if q == 1 else tex_fr(q)) + "f'(a)" if q else "0"

    def cf(q):
        return "" if q == 1 else tex_fr(q) + r"\cdot"

    def sh(k, s):
        return rf"a{s}{'' if k == 1 else k}h"
    minus = sh(n, "-") if n else "a"
    den = ("" if r == 1 else str(r)) + "h"
    st = rf"$\displaystyle\lim_{{h\to 0}}\dfrac{{f({sh(m, '+')})-f({minus})}}{{{den}}}$"
    cands = [(F(1), "$h$ の前の係数を考えに入れていない. $f'(a)$ の定義の形と比べよう."),
             (F(m - n, r), rf"$-\{{f({minus})-f(a)\}}$ の符号に注意しよう.") if n else (F(1, m), "かけるのか割るのかを, $k=" + f"{m}h$ とおいて確かめよう."),
             (F(r, m + n), "分母と分子が逆になっていないか."),
             (F(m + n), rf"分母の ${r}$ を忘れていないか."), (F(0), "$f'(a)$ を使って表せる."), (F(m + n + 1, r), "係数を数えなおそう."), (-v, "符号を確かめよう.")]
    sol = []
    if n:
        sol.append(rf"分子に $f(a)$ を引いて足すと $$\dfrac{{f({sh(m, '+')})-f(a)}}{{{den}}}-\dfrac{{f({minus})-f(a)}}{{{den}}}$$")
        sol.append(rf"$$={cf(F(m, r))}\dfrac{{f({sh(m, '+')})-f(a)}}{{{'' if m == 1 else m}h}}+{cf(F(n, r))}\dfrac{{f({minus})-f(a)}}{{-{'' if n == 1 else n}h}}"
                   rf"\ \to\ {t(F(m, r))}+{t(F(n, r))}={t(v)}$$")
    else:
        sol.append(rf"$k={'' if m == 1 else m}h$ とおくと, $h\to 0$ のとき $k\to 0$ で $$\lim_{{k\to 0}}{cf(v)}\dfrac{{f(a+k)-f(a)}}{{k}}={t(v)}$$")
    return Problem("微分係数で表す極限", "標準", rf"関数 $f(x)$ が $x=a$ で微分可能なとき, 極限値 {st} を $f'(a)$ を用いて表せ.", pick(v, cands, t),
                   hints=[r"$\displaystyle\lim_{k\to 0}\dfrac{f(a+k)-f(a)}{k}=f'(a)$ の形をつくる."] + (["分子に $f(a)$ を引いて足し, 2つの分数に分ける."] if n else [rf"${m}h$ をひとまとまりにみる."]),
                   solution=sol, meta=dict(kind="limform", m=m, n=n, r=r),
                   graph=dict(kind="secant", e="x**2", a=1, h=0.5, slope=2, m=m, n=n, r=r,
                              note=f"例として f(x) = x², a = 1 のときを調べる. このとき f′(a) = 2 なので, 式の値は正解の f′(a) の係数 × 2 に近づく."))


# ------------------------------------------------------------
# 5:性質
# ------------------------------------------------------------
def deriv_graph(f, d, x=(-4, 4), t=1, **k):
    return dict(kind="deriv", e=f, d=d, x=list(x), t=t, **k)


def g_poly(rng):
    n = rng.choice([3, 3, 4])
    c = [nz(rng, -5, 5)] + [rng.randint(-5, 5) for _ in range(n - 1)] + [rng.choice([1, 2, 3, -1, -2])]
    if sum(a != 0 for a in c) < 3:
        raise Retry
    d = pd(c)
    cands = [(trim(padd(d, [c[0]])), f"定数項 ${c[0]}$ の導関数は $0$."),
             (trim([0] + [k * a for k, a in enumerate(c)][1:]), "次数を1つ下げるのを忘れていないか. $(x^n)'=nx^{n-1}$."),
             (trim(c[1:]), "指数 $n$ を前にかけるのを忘れていないか. $(x^n)'=nx^{n-1}$."),
             (trim([(k + 1) * a * (1 if k < n - 1 else -1) for k, a in enumerate(c[1:])]), "係数の符号を確かめよう.")]
    return Problem("整式の微分", "基本", rf"関数 $y={px(c)}$ を微分せよ.", pick(trim(d), cands, lambda v: "y'=" + px(v)),
                   hints=["項ごとに微分する.", "$(x^n)'=nx^{n-1}$, 定数の導関数は $0$."],
                   solution=["項ごとに微分すると, " + ", ".join(rf"$\left({poly_tex([0] * k + [a], 'x')}\right)'={poly_tex([0] * (k - 1) + [k * a], 'x')}$" if k else rf"$({a})'=0$"
                                                 for k, a in reversed(list(enumerate(c))) if a), rf"よって $y'={px(d)}$."],
                   meta=dict(kind="poly", f=ex(c)), graph=deriv_graph(ex(c), ex(d), (-2.5, 2.5)))


def g_prod(rng):
    u = [nz(rng, -4, 4), rng.choice([1, 2, 3, -1])]
    w = [nz(rng, -4, 4), rng.randint(-3, 3), rng.choice([1, 1, 2, -1])]
    du, dw = pd(u), pd(w)
    a, b = pmul(du, w), pmul(u, dw)
    d = trim(padd(a, b))
    cands = [(trim(pmul(du, dw)), "$(fg)'=f'g'$ **ではない**. $(fg)'=f'g+fg'$.".replace("**", "")),
             (trim(a), "$fg'$ の項を忘れていないか. $(fg)'=f'g+fg'$."), (trim(b), "$f'g$ の項を忘れていないか. $(fg)'=f'g+fg'$."),
             (trim(padd(a, [-z for z in b])), "積の導関数は, 引き算ではなく足し算. 引き算になるのは商のとき.")]
    U, W = f"({px(u)})", f"({px(w)})"
    return Problem("積の導関数", "基本", rf"関数 $y={U}{W}$ を微分し, 展開して整理せよ.", pick(d, cands, lambda v: "y'=" + px(v)),
                   hints=["$\\{f(x)g(x)\\}'=f'(x)g(x)+f(x)g'(x)$.", rf"$f(x)={px(u)}$, $g(x)={px(w)}$ とすると $f'(x)={px(du)}$, $g'(x)={px(dw)}$."],
                   solution=[rf"$$y'={par(px(du))}\cdot{W}+{U}\cdot{par(px(dw))}$$", rf"$$={px(a)}{'' if px(b).startswith('-') else '+'}{px(b)}={px(d)}$$"],
                   meta=dict(kind="poly", f=f"({ex(u)})*({ex(w)})"), graph=deriv_graph(f"({ex(u)})*({ex(w)})", ex(d), (-3, 3)))


def sq(t):
    return f"{t if t == 'x' else '(' + t + ')'}^2"


def frac(num, den):
    """num/den の TeX(符号は前に出す)"""
    n = str(num)
    return rf"-\dfrac{{{n[1:]}}}{{{den}}}" if n.startswith("-") and "+" not in n and "-" not in n[1:] else rf"\dfrac{{{n}}}{{{den}}}"


def g_quot(rng):
    a, b, c, d = nz(rng, -4, 5), nz(rng, -5, 5), rng.choice([1, 1, 2, 3]), nz(rng, -5, 5)
    D = a * d - b * c
    if D == 0 or a * d + b * c in (0, D, -D) or a % c == 0 and c > 1 and b % c == 0:
        raise Retry
    f, g = px([b, a]), px([d, c])
    cands = [((-D, 2), "商の分子は $f'g-fg'$. 引く順番を確かめよう."),
             ((a * d + b * c, 2), rf"$-({f})\cdot({c})$ を展開するとき, 後ろの項の符号も変わる."),
             ((D, 1), "分母を2乗するのを忘れていないか."),
             ((F(a, c), 0), "商の導関数は, 分母と分子を別々に微分したものではない.")]

    def tex(v):
        return "y'=" + (tex_fr(v[0]) if v[1] == 0 else frac(v[0], sq(g) if v[1] == 2 else g))
    return Problem("商の導関数", "基本", rf"関数 $y=\dfrac{{{f}}}{{{g}}}$ を微分せよ.", pick((D, 2), cands, tex),
                   hints=[r"$\left\{\dfrac{f(x)}{g(x)}\right\}'=\dfrac{f'(x)g(x)-f(x)g'(x)}{\{g(x)\}^2}$.", "分子を展開すると, $x$ の項が打ち消し合う."],
                   solution=[rf"$$y'=\dfrac{{{a}\cdot({g})-({f})\cdot{c}}}{{{sq(g)}}}={frac(D, sq(g))}$$"],
                   meta=dict(kind="quot", f=f"({ex([b, a])})/({ex([d, c])})", num=[D], den=[d, c]),
                   graph=deriv_graph(f"({ex([b, a])})/({ex([d, c])})", f"({D})/({ex([d, c])})**2", (-d / c - 5, -d / c + 5), float(-d / c + 1.5)))


def g_neg(rng):
    a, n, b, m = nz(rng, -5, 5), rng.randint(1, 4), nz(rng, -4, 4), rng.randint(1, 3)

    def tex(v, head="y'="):
        """v = (負の指数の項 [係数, 分母の次数], 正の指数の項 [係数, 次数])"""
        (p, i), (q, j) = v
        pos = poly_tex([0] * j + [q], "x") if j else str(q)
        x = "x" if i == 1 else f"x^{{{i}}}"
        return head + pos + (("-" if p < 0 else "+") + rf"\dfrac{{{abs(p)}}}{{{x}}}")
    ok = ((-n * a, n + 1), (m * b, m - 1))
    cands = [(((n * a, n + 1), ok[1]), rf"$\dfrac{{1}}{{x^n}}=x^{{-n}}$ を微分すると, 前に $-n$ がかかる."),
             (((-n * a, n), ok[1]), rf"指数は $-{n}$ から1つ減って $-{n + 1}$ になる."),
             (((-n * a, n - 1), ok[1]), rf"$-{n}-1=-{n + 1}$. 指数を1つ増やしていないか.") if n > 1 else (((a, 2), ok[1]), "$\\left(\\dfrac1x\\right)'=-\\dfrac{1}{x^2}$."),
             (((-a, n + 1), ok[1]), rf"指数 $-{n}$ を前にかける."), (((-n * a, n + 1), (b, m - 1)), "$(x^n)'=nx^{n-1}$ の $n$ を忘れていないか."),
             (((-(n + 1) * a, n + 1), ok[1]), "前にかけるのは, もとの指数.")]
    y = tex(((a, n), (b, m)), "y=")
    return Problem("負の指数の微分", "基本", rf"関数 ${y}$ を微分せよ.", pick(ok, cands, tex),
                   hints=[rf"$\dfrac{{1}}{{x^{{{n}}}}}=x^{{-{n}}}$ と書きかえる.", "整数 $n$ で $(x^n)'=nx^{n-1}$."],
                   solution=[rf"$y={poly_tex([0] * m + [b], 'x')}{'+' if a > 0 else '-'}{'' if abs(a) == 1 else abs(a)}x^{{-{n}}}$ より "
                             rf"$$y'={poly_tex([0] * (m - 1) + [m * b], 'x') if m > 1 else b}{'-' if a > 0 else '+'}{'' if n * abs(a) == 1 else n * abs(a)}x^{{-{n + 1}}}={tex(ok, '')}$$"],
                   meta=dict(kind="neg", f=f"({b})*x**{m}+({a})/x**{n}"),
                   graph=deriv_graph(f"({b})*x**{m}+({a})/x**{n}", f"({m * b})*x**{m - 1}-({n * a})/x**{n + 1}", (-3, 3), 1))


def g_rational(rng):
    """x^(p/q) の微分"""
    p, q = rng.choice([(1, 2), (3, 2), (5, 2), (1, 3), (2, 3), (4, 3), (-1, 2), (-3, 2), (-1, 3), (-2, 3), (3, 4)])
    a = rng.choice([1, 1, 2, 3, 4, 6])
    r = F(p, q)

    def ep(e):
        return "" if e == 1 else rf"^{{{'-' if e < 0 else ''}{abs(e) if e.denominator == 1 else rf'\frac{{{abs(e.numerator)}}}{{{e.denominator}}}'}}}"

    def tex(v):
        c, e = v
        return "y'=" + ("" if c == 1 else "-" if c == -1 else tex_fr(c)) + "x" + ep(e)
    root = (r"\sqrt" + (f"[{q}]" if q > 2 else "") + "{x" + (f"^{abs(p)}" if abs(p) > 1 else "") + "}")
    f = (("" if a == 1 else str(a)) + root) if p > 0 else rf"\dfrac{{{a}}}{{{root}}}"
    cands = [((a * r, r), "指数を1つ減らすのを忘れていないか. $(x^r)'=rx^{r-1}$."), ((F(a), r - 1), "指数 $r$ を前にかけるのを忘れていないか. $(x^r)'=rx^{r-1}$."),
             ((a * r, r + 1), "指数は1つ増えるのではなく, 1つ減る."), ((a / r, F(q, p) - 1), rf"${root}=x{ep(abs(r))}$. 指数の分母と分子を確かめよう."), ((-a * r, r - 1), "符号を確かめよう.")]
    return Problem("有理数の指数の微分", "基本", rf"関数 $y={f}$ $(x>0)$ を微分せよ.", pick((a * r, r - 1), cands, tex),
                   hints=[rf"$y={'' if a == 1 else a}x{ep(r)}$ と書きかえる.", "$(x^r)'=rx^{r-1}$ ($r$ は有理数)."],
                   solution=[rf"$y={'' if a == 1 else a}x{ep(r)}$ より, "
                             rf"$$y'={'' if a == 1 else str(a) + chr(92) + 'cdot'}{chr(92) + 'left(' if p < 0 and a > 1 else ''}{tex_fr(r)}{chr(92) + 'right)' if p < 0 and a > 1 else ''}x^{{{tex_fr(r).replace('dfrac', 'frac')}-1}}={tex((a * r, r - 1))[3:]}$$"],
                   meta=dict(kind="root", f=f"{a}*x**({p}/{q})"),
                   graph=deriv_graph(f"{a}*x**({p}/{q})", f"({(a * r).numerator}/{(a * r).denominator})*x**({(r - 1).numerator}/{(r - 1).denominator})", (0, 5), 1))


def g_quot2(rng):
    a, b, c = rng.choice([1, 2, 3, -1, -2]), rng.choice([0, 0, 1, 2, -1, 3]), rng.choice([1, 2, 3, 4, 5])
    num = (a * c, -2 * b, -a)                         # a(x²+c) - (ax+b)2x
    f, g = px([b, a]), px([c, 0, 1])
    cands = [(((-num[0], -num[1], -num[2]), 2), "商の分子は $f'g-fg'$. 引く順番を確かめよう."),
             (((a * c, 2 * b, 3 * a), 2), "商の分子は足し算ではなく引き算 $f'g-fg'$."),
             ((num, 1), "分母を2乗するのを忘れていないか."),
             (((a * c, -b, 0), 2), rf"$({g})'=2x$ の $2$ を忘れていないか.")]

    def tex(v):
        n = px(v[0])
        return "y'=" + frac(n, sq(g) if v[1] == 2 else g)
    return Problem("分母が2次の商の導関数", "標準", rf"関数 $y=\dfrac{{{f}}}{{{g}}}$ を微分せよ.", pick((num, 2), cands, tex),
                   hints=[r"$\left\{\dfrac{f(x)}{g(x)}\right\}'=\dfrac{f'(x)g(x)-f(x)g'(x)}{\{g(x)\}^2}$.", rf"$({f})'={a}$, $({g})'=2x$."],
                   solution=[rf"$$y'=\dfrac{{{a}\cdot({g})-{'(' + f + ')' if b else par(f)}\cdot 2x}}{{{sq(g)}}}={tex((num, 2))[3:]}$$"],
                   meta=dict(kind="quot", f=f"({ex([b, a])})/({ex([c, 0, 1])})", num=list(num), den=[c, 0, 1]),
                   graph=deriv_graph(f"({ex([b, a])})/({ex([c, 0, 1])})", f"({ex(num)})/({ex([c, 0, 1])})**2", (-6, 6), 1))


def g_values(rng):
    a = rng.randint(1, 3)
    f, df, g, dg = nz(rng, -4, 5), nz(rng, -4, 4), nz(rng, -3, 4), nz(rng, -4, 4)
    prod = rng.random() < 0.5
    if prod:
        v = F(df * g + f * dg)
        cands = [(F(df * dg), "$(fg)'=f'g'$ ではない. $(fg)'=f'g+fg'$."), (F(df * g - f * dg), "積の導関数は足し算."), (F(f * g), "それは $f(x)g(x)$ の値."),
                 (F(df * g), "$fg'$ の項を忘れていないか."), (F(f * df + g * dg), "$f'$ には $g$, $g'$ には $f$ をかける.")]
        what, ho = "f(x)g(x)", "$\\{f(x)g(x)\\}'=f'(x)g(x)+f(x)g'(x)$."
        cal = rf"{par(str(df))}\cdot{par(str(g))}+{par(str(f))}\cdot{par(str(dg))}={v}"
    else:
        v = F(df * g - f * dg, g * g)
        cands = [(-v, "商の分子は $f'g-fg'$. 引く順番を確かめよう."), (F(df, dg), "商の導関数は, 導関数どうしの商ではない."),
                 (F(df * g + f * dg, g * g), "商の分子は引き算."), (F(df * g - f * dg), "分母の $\\{g(a)\\}^2$ を忘れていないか."), (F(df * g - f * dg, g), "分母は2乗する.")]
        what, ho = r"\dfrac{f(x)}{g(x)}", r"$\left\{\dfrac{f(x)}{g(x)}\right\}'=\dfrac{f'(x)g(x)-f(x)g'(x)}{\{g(x)\}^2}$."
        cal = rf"\dfrac{{{par(str(df))}\cdot{par(str(g))}-{par(str(f))}\cdot{par(str(dg))}}}{{{par(str(g))}^2}}={tex_fr(v)}"
    fe, ge = f"(({f})+({df})*(x-{a}))", f"(({g})+({dg})*(x-{a}))"
    e = fe + ("*" if prod else "/") + ge
    d = f"({df})*{ge}+({dg})*{fe}" if prod else f"(({df})*{ge}-({dg})*{fe})/{ge}**2"
    return Problem("値だけから求める微分係数", "標準",
                   rf"$f(x)$, $g(x)$ は $x={a}$ で微分可能で, $f({a})={f}$, $f'({a})={df}$, $g({a})={g}$, $g'({a})={dg}$ である. "
                   rf"関数 $y={what}$ の $x={a}$ における微分係数を求めよ.", pick(v, cands),
                   hints=["$f(x)$, $g(x)$ の式がわからなくても, 公式に値を代入すれば求められる.", ho], solution=[rf"{ho} $x={a}$ を代入して $${cal}$$"],
                   meta=dict(kind="value", f=e, at=a),
                   graph=deriv_graph(e, d, (a - 3, a + 3), a, note=f"例として, 条件を満たす1次関数 f, g の場合をかいている. 点を x = {a} に合わせよう."))


def g_determine(rng):
    a, b = nz(rng, -3, 3), nz(rng, -5, 5)
    p, q = nz(rng, -2, 3), nz(rng, -2, 3)
    k = rng.randint(-3, 3)
    det = p * p - 2 * p * q                           # a p² + b p = s, 2 a q + b = t
    if det == 0:
        raise Retry
    s, t = a * p * p + b * p + k, 2 * a * q + b
    f = "ax^2+bx" + ("" if k == 0 else f"{'+' if k > 0 else '-'}{abs(k)}")

    def other(s2, t2):
        """条件を取りちがえたときの解"""
        A = F(s2 - k - p * t2, p * p - 2 * p * q)
        return (A, t2 - 2 * A * q)
    cands = [((F(-a), F(-b)), "代入して, 2つの条件を満たすか確かめよう."), ((F(b), F(a)), "$a$ と $b$ が逆になっていないか."),
             (other(t, s), rf"$f({p})$ と $f'({q})$ の値を取りちがえていないか."), ((F(a), F(-b)), "$b$ の符号を確かめよう."), ((F(-a), F(b)), "$a$ の符号を確かめよう.")]
    cands = [c for c in cands if all(z.denominator == 1 for z in c[0])]

    e1 = lin_tex([(p * p, "a"), (p, "b")])
    e2 = lin_tex([(2 * q, "a"), (1, "b")])
    return Problem("条件から係数を決める", "標準",
                   rf"関数 $f(x)={f}$ が $f({p})={s}$, $f'({q})={t}$ を満たすとき, 定数 $a$, $b$ の値を求めよ.",
                   pick((F(a), F(b)), cands, lambda v: rf"a={v[0]},\ b={v[1]}"),
                   hints=["$f'(x)=2ax+b$.", "2つの条件から, $a$, $b$ の連立方程式をつくる."],
                   solution=[rf"$f'(x)=2ax+b$. $f({p})={s}$ より ${e1}={s - k}$. $f'({q})={t}$ より ${e2}={t}$.", rf"この連立方程式を解いて $a={a}$, $b={b}$."],
                   meta=dict(kind="determine", k=k, p=p, q=q, s=s, t=t),
                   graph=dict(kind="params", curve=f"a*x**2+b*x+({k})", base=f"({a})*x**2+({b})*x+({k})", view=[-5, 5, min(-8, s - 3), max(8, s + 3)], target=[p, s],
                              params=[dict(name="a", min=-5, max=5, step=1, init=0), dict(name="b", min=-8, max=8, step=1, init=0)],
                              note=f"a, b を動かして, 条件を満たす曲線(太い線)に重ねよう. 赤い丸は点 ({p}, {s})."))


def g_slope(rng):
    p, q = rng.sample(range(-3, 4), 2)
    if (p + q) % 2 or p == q:
        raise Retry
    p, q = sorted((p, q))
    m, k = rng.randint(-6, 6), rng.randint(-4, 4)
    c = [k, 3 * p * q + m, F(-3 * (p + q), 2), 1]
    c = [int(z) for z in c]
    if c[1] == 0 and c[2] == 0:
        raise Retry
    d = pd(c)

    def tex(v):
        return ",\\ ".join(f"x={z}" for z in v)
    cands = [(tuple(sorted((-p, -q))), "因数分解の符号を確かめよう."),
             ((p,), rf"2次方程式の解はもう1つある."), ((q,), rf"2次方程式の解はもう1つある."), (tuple(sorted((p - 1, q + 1))), rf"$f'(x)={m}$ に代入して確かめよう.")]
    if -p == q:
        cands = cands[1:]
    return Problem("接線の傾きが与えられた点", "標準", rf"曲線 $y={px(c)}$ 上の点で, 接線の傾きが ${m}$ になる点の $x$ 座標をすべて求めよ.", pick((p, q), cands, tex),
                   hints=["接線の傾きは微分係数 $f'(x)$.", rf"$f'(x)={m}$ という2次方程式を解く."],
                   solution=[rf"$f'(x)={px(d)}$. $f'(x)={m}$ とおくと ${px([d[0] - m, d[1], d[2]])}=0$.",
                             rf"両辺を $3$ で割って ${px([p * q, -(p + q), 1])}=0$, すなわち " + (rf"${fac(p)}{fac(q)}=0$" if p and q else rf"$x{fac(q if p == 0 else p)}=0$") + rf". よって ${tex((p, q))}$."],
                   meta=dict(kind="slope", f=ex(c), m=m),
                   graph=deriv_graph(ex(c), ex(d), (min(p, -2) - 1.5, max(q, 2) + 1.5), 0))


# ------------------------------------------------------------
# f(ax+b) の微分(5. 導関数の性質, 6. 三角関数, 7. 指数・対数関数で共通)
# ------------------------------------------------------------
def linear(rng, kinds):
    a, b, n = nz(rng, -5, 5, (0, 1, -1)), nz(rng, -5, 5), rng.randint(3, 6)
    if gcd(a, b) > 1:
        raise Retry
    k = rng.choice(kinds)
    if k == "root":
        a = abs(a)
    u, v = lin_tex([(a, "x")], b), f"(({a})*x+({b}))"
    m = -b / a                                               # ax + b = 0 となる x
    rg, t = (m - 2, m + 2), m + 0.5
    forgot = rf"$x$ の係数 ${a}$ をかけ忘れていないか. $\{{f(ax+b)\}}'=a\,f'(ax+b)$."
    sign = "符号を確かめよう."
    g = {}
    if k == "pow":
        f, ok, e, d = f"({u})^{n}", f"{n * a}({u})^{n - 1}", f"{v}**{n}", f"{n * a}*{v}**{n - 1}"
        bad = [(f"{n}({u})^{n - 1}", forgot), (f"{n * a}({u})^{n}", "微分すると, 指数は $1$ 減る."), (f"{-n * a}({u})^{n - 1}", sign)]
        rg, t = (m - 1.6 / abs(a), m + 1.6 / abs(a)), m + 1 / abs(a)
    elif k == "root":
        f, ok, e, d = rf"\sqrt{{{u}}}", rf"\dfrac{{{a}}}{{2\sqrt{{{u}}}}}" if a % 2 else rf"\dfrac{{{a // 2 if a > 2 else 1}}}{{\sqrt{{{u}}}}}", f"sqrt({v})", f"{a}/(2*sqrt({v}))"
        bad = [(rf"\dfrac{{1}}{{2\sqrt{{{u}}}}}", forgot), (rf"\dfrac{{{a}}}{{\sqrt{{{u}}}}}", r"$(\sqrt x)'=\dfrac{1}{2\sqrt x}$ である."), (rf"{a}\sqrt{{{u}}}", "微分すると, 指数は $1$ 減る.")]
        rg, g = (m + 0.02, m + 4), dict(y=[0, 6])
    elif k == "inv":
        f, e, d = rf"\dfrac{{1}}{{({u})^2}}", f"1/{v}**2", f"{-2 * a}/{v}**3"
        q = lambda c, p: f"{'-' if c < 0 else ''}" + rf"\dfrac{{{abs(c)}}}{{({u})^{p}}}"           # noqa: E731
        ok = q(-2 * a, 3)
        bad = [(q(-2, 3), forgot), (q(2 * a, 3), r"$(x^{-2})'=-2x^{-3}$. 符号を確かめよう."), (q(-2 * a, 4), r"$(x^{-2})'=-2x^{-3}$. 指数を確かめよう.")]
        rg, g = (m + 0.2, m + 3), dict(y=[-10, 10])
    elif k in ("sin", "cos"):
        o, s = ("cos", 1) if k == "sin" else ("sin", -1)
        f, ok, e, d = rf"\{k}({u})", rf"{s * a}\{o}({u})", f"{k}{v}", f"{s * a}*{o}{v}"
        bad = [(rf"{'' if s > 0 else '-'}\{o}({u})", forgot), (rf"{-s * a}\{o}({u})", r"$(\sin x)'=\cos x$, $(\cos x)'=-\sin x$. " + sign), (rf"{s * a}\{o} x", "$f'(x)$ の $x$ に, もとと同じ式を代入する.")]
    elif k == "tan":
        f, ok, e, d = rf"\tan({u})", f"{'-' if a < 0 else ''}" + rf"\dfrac{{{abs(a)}}}{{\cos^2({u})}}", f"tan{v}", f"{a}/cos{v}**2"
        bad = [(rf"\dfrac{{1}}{{\cos^2({u})}}", forgot), (f"{'-' if a < 0 else ''}" + rf"\dfrac{{{abs(a)}}}{{\cos^2x}}", "$f'(x)$ の $x$ に, もとと同じ式を代入する."), (f"{'-' if a > 0 else ''}" + rf"\dfrac{{{abs(a)}}}{{\cos^2({u})}}", sign)]
        w = 1.3 / abs(a)
        rg, t, g = (m - w, m + w), m, dict(y=[-4 * abs(a), 4 * abs(a)])
    elif k == "exp":
        f, ok, e, d = f"e^{{{u}}}", f"{a}e^{{{u}}}", f"exp{v}", f"{a}*exp{v}"
        bad = [(f"e^{{{u}}}", forgot), (f"({u})e^{{{lin_tex([(a, 'x')], b - 1)}}}", "指数関数 $e^x$ の導関数は $e^x$. $x^n$ の公式は使えない."), (f"{-a}e^{{{u}}}", sign)]
        rg, t = (m - 2 / abs(a), m + 2 / abs(a)), m
    else:
        f, e, d = rf"\log|{u}|", f"log(Abs{v})", f"{a}/{v}"
        q = lambda c, s="": f"{'-' if c < 0 else ''}" + rf"\dfrac{{{abs(c)}}}{{{s}{u}{s}}}"              # noqa: E731
        ok = q(a)
        bad = [(q(1), forgot), (q(a, "|"), "絶対値は, 微分すると必要なくなる."), (q(-a), sign)]
        g = dict(y=[-8, 8])
    return Problem("f(ax+b) の微分", "基本", rf"関数 $y={f}$ を微分せよ.", [Choice("y'=" + ok, True)] + [Choice("y'=" + s, why=w) for s, w in bad],
                   hints=[r"$\{f(ax+b)\}'=a\,f'(ax+b)$ を使う.", rf"$x$ の係数は ${a}$."], solution=[rf"$y'={ok}$."],
                   meta=dict(kind="dn", f=e, n=1, at=m), graph=dict(kind="deriv", e=e, d=d, x=list(rg), t=t, **g))


def g_linear(rng):
    return linear(rng, ["pow", "pow", "root", "inv"])


REGISTRY_DEF = [
    ProblemType("dv_rate", "平均変化率", "基本", g_rate),
    ProblemType("dv_coef", "微分係数(定義)", "基本", g_coef),
    ProblemType("dv_expr", "導関数の定義の式", "基本", g_defexpr),
    ProblemType("dv_frac", "分数関数・無理関数の微分係数", "標準", g_frac_root),
    ProblemType("dv_lim", "微分係数で表す極限", "標準", g_limform),
]
REGISTRY_RULE = [
    ProblemType("dr_poly", "整式の微分", "基本", g_poly),
    ProblemType("dr_prod", "積の導関数", "基本", g_prod),
    ProblemType("dr_quot", "商の導関数", "基本", g_quot),
    ProblemType("dr_neg", "負の指数の微分", "基本", g_neg),
    ProblemType("dr_rat", "有理数の指数の微分", "基本", g_rational),
    ProblemType("dr_lin", "f(ax+b) の微分", "基本", g_linear),
    ProblemType("dr_quot2", "分母が2次の商の導関数", "標準", g_quot2),
    ProblemType("dr_val", "値だけから求める微分係数", "標準", g_values),
    ProblemType("dr_det", "条件から係数を決める", "標準", g_determine),
    ProblemType("dr_slope", "接線の傾きが与えられた点", "標準", g_slope),
]


def tab_def():
    render("derivdef", REGISTRY_DEF, "微分係数と導関数", IIA)


def tab_rule():
    render("derivrule", REGISTRY_RULE, "導関数の性質", IIA)
