"""数学IIA 1章 1節 の演習(6. 三角関数の導関数)

基本:sin x/x の極限 / 和の微分 / x^n との積　標準:1 − cos の極限 / 商の微分 / 微分係数の値
meta の f・choices は検算用の式。graph はダウンロード用 HTML の動かせるグラフ(worksheet.py)。
"""
from fractions import Fraction

from topics.courses import IIA
from topics.ex_core import INF, Choice, Problem, ProblemType, Retry, lin_tex, nz, pick, render, tex_fr
from topics.ex_derivative import linear

F = Fraction


def kx(k):
    return "x" if k == 1 else f"{k}x"


def ratio(a, b):
    """a/b を約分しないで書く(分母が 1 なら a)"""
    return str(a) if b == 1 else rf"\dfrac{{{a}}}{{{b}}}"


def dgraph(f, d, x=(-6.3, 6.3), t=1, pi=True):
    return dict(kind="deriv", e=f, d=d, x=list(x), t=t, pi=pi)


def four(ok, wrong):
    """TeX の文字列だけから4択を作る(同じ式は除く)"""
    out, seen = [Choice(ok, True)], {ok}
    for t, why in wrong:
        if t not in seen and len(out) < 4:
            seen.add(t)
            out.append(Choice(t, why=why))
    if len(out) < 4:
        raise Retry
    return out


# ------------------------------------------------------------
# 基本
# ------------------------------------------------------------
def g_lim(rng):
    a, b = rng.randint(1, 7), rng.randint(1, 7)
    if a == b:
        raise Retry
    kind = rng.choice(["s/x", "t/x", "s/s", "t/s", "x/s"])
    top = {"s": rf"\sin {kx(a)}", "t": rf"\tan {kx(a)}", "x": kx(a)}[kind[0]]
    bot = {"s": rf"\sin {kx(b)}", "x": kx(b)}[kind[2]]
    et = {"s": f"sin({a}*x)", "t": f"tan({a}*x)", "x": f"({a}*x)"}[kind[0]]
    eb = {"s": f"sin({b}*x)", "x": f"({b}*x)"}[kind[2]]
    v = F(a, b)
    cands = [(F(1), r"$\dfrac{\sin\theta}{\theta}\to 1$ が使えるのは, $\theta$ の部分が同じときだけ. 係数をそろえよう."),
             (F(0), "分母も $0$ に近づくので, 分子だけを見て $0$ とはできない."), (1 / v, "分母と分子が逆になっていないか."),
             (F(a * b), "係数をそろえるとき, かけるのか割るのかを確かめよう."), (INF, "分子も $0$ に近づく.")]
    parts = []
    if kind[0] != "x":
        parts.append(rf"\dfrac{{{top}}}{{{kx(a)}}}")
    if kind[2] == "s":
        parts.append(rf"\dfrac{{{kx(b)}}}{{{bot}}}")
    hint = r"$\displaystyle\lim_{\theta\to 0}\dfrac{\sin\theta}{\theta}=1$ の形をつくる." + (r" $\tan\theta=\dfrac{\sin\theta}{\cos\theta}$, $\cos\theta\to 1$ にも注意." if kind[0] == "t" else "")
    return Problem("三角関数の極限", "基本", rf"極限 $\displaystyle\lim_{{x\to 0}}\dfrac{{{top}}}{{{bot}}}$ を求めよ.", pick(v, cands),
                   hints=[hint, rf"${ratio(a, b)}$ をくくり出す."],
                   solution=[rf"$$\lim_{{x\to 0}}\dfrac{{{top}}}{{{bot}}}=\lim_{{x\to 0}}{ratio(a, b)}\cdot" + r"\cdot".join(parts) + f"={tex_fr(v)}$$"]
                   + ([r"ここで $\dfrac{\tan\theta}{\theta}=\dfrac{\sin\theta}{\theta}\cdot\dfrac{1}{\cos\theta}\to 1$ を使った."] if kind[0] == "t" else []),
                   meta=dict(kind="limit", expr=f"{et}/{eb}", at=0), graph=dict(kind="near", e=f"{et}/{eb}", a=0, side=0, w=1.5 / max(a, b) * 2))


def g_sum(rng):
    a, b = nz(rng, -5, 5), nz(rng, -5, 5)
    third = rng.choice(["x", "tan", "x2"])
    c = nz(rng, -4, 4)
    y3, d3, e3, de3 = {"x": ("x", None, "x", "1"), "tan": (r"\tan x", r"\dfrac{1}{\cos^2x}", "tan(x)", "1/cos(x)**2"), "x2": ("x^2", "x", "x**2", "2*x")}[third]

    def tail(k):
        """第3項の導関数(係数 k)"""
        if third == "x":
            return [], k
        if third == "x2":
            return [(2 * k, "x")], 0
        return [(k, d3)], 0

    def tex(p, q, k):
        t, c0 = tail(k)
        out = lin_tex([(p, r"\cos x"), (q, r"\sin x")] + (t if third != "tan" else []), c0)
        if third == "tan":
            out += ("-" if k < 0 else "+") + rf"\dfrac{{{abs(k)}}}{{\cos^2x}}"
        return "y'=" + out
    y = lin_tex([(a, r"\sin x"), (b, r"\cos x"), (c, y3)])
    ok = tex(a, -b, c)
    return Problem("三角関数の和の微分", "基本", rf"関数 $y={y}$ を微分せよ.",
                   four(ok, [(tex(a, b, c), r"$(\cos x)'=-\sin x$ の符号に注意."), (tex(-a, b, c), r"$(\sin x)'=\cos x$, $(\cos x)'=-\sin x$. 符号が逆になっていないか."),
                             (tex(-a, -b, c), r"$(\sin x)'=\cos x$ に負の符号は付かない."), (tex(a, -b, -c), "最後の項の符号を確かめよう.")]),
                   hints=[r"$(\sin x)'=\cos x$, $(\cos x)'=-\sin x$, $(\tan x)'=\dfrac{1}{\cos^2x}$.", "項ごとに微分する."],
                   solution=[rf"$${ok}$$"], meta=dict(kind="deriv", f=f"({a})*sin(x)+({b})*cos(x)+({c})*{e3}"),
                   graph=dgraph(f"({a})*sin(x)+({b})*cos(x)+({c})*{e3}", f"({a})*cos(x)-({b})*sin(x)+({c})*({de3})", (-1.3, 1.3) if third == "tan" else (-6.3, 6.3), pi=third != "tan"))


def xn(n, c=1):
    s = "" if c == 1 else "-" if c == -1 else str(c)
    return s if n == 0 and s not in ("", "-") else s + ("1" if n == 0 else "x" if n == 1 else f"x^{n}")


def g_prod(rng):
    n, c = rng.randint(1, 3), rng.choice([1, 1, 2, 3, -1])
    fn = rng.choice(["sin", "cos"])
    other, s = ("cos", 1) if fn == "sin" else ("sin", -1)

    def term(k, m, g):
        """k x^m g(x)"""
        head = "" if abs(k) == 1 and m >= 0 else str(abs(k))
        return ("-" if k < 0 else "+") + head + ("" if m == 0 else "x" if m == 1 else f"x^{m}") + rf"\{g} x"

    def two(k1, k2):
        return "y'=" + (term(k1, n - 1, fn) + term(k2, n, other)).lstrip("+")
    ok = two(c * n, s * c)
    return Problem("三角関数を含む積の微分", "基本", rf"関数 $y={term(c, n, fn).lstrip('+')}$ を微分せよ.",
                   four(ok, [("y'=" + term(s * c * n, n - 1, other).lstrip("+"), "$(fg)'=f'g'$ ではない. $(fg)'=f'g+fg'$."),
                             (two(c * n, -s * c), rf"$(\{fn} x)'={'-' if s < 0 else ''}\{other} x$ の符号を確かめよう."),
                             ("y'=" + term(c * n, n - 1, fn).lstrip("+"), "$fg'$ の項を忘れていないか."), (two(c, s * c) if n > 1 else two(-c * n, s * c), rf"$x^{n}$ の微分を確かめよう.")]),
                   hints=["$\\{f(x)g(x)\\}'=f'(x)g(x)+f(x)g'(x)$.", rf"$(\{fn} x)'={'-' if s < 0 else ''}\{other} x$."],
                   solution=[rf"$$y'=\left({xn(n, c)}\right)'\{fn} x+{xn(n, c) if c > 0 else '(' + xn(n, c) + ')'}(\{fn} x)'={ok[3:]}$$"],
                   meta=dict(kind="deriv", f=f"({c})*x**{n}*{fn}(x)"), graph=dgraph(f"({c})*x**{n}*{fn}(x)", f"({c * n})*x**{n - 1}*{fn}(x)+({s * c})*x**{n}*{other}(x)"))


# ------------------------------------------------------------
# 標準
# ------------------------------------------------------------
def g_lim2(rng):
    a, b = rng.randint(1, 6), rng.randint(1, 4)
    sin = rng.random() < 0.5
    den = (kx(b) if b > 1 else "x") + (rf"\sin x" if sin else "")
    if not sin:
        den = ("" if b == 1 else str(b)) + "x^2"
    v = F(a * a, 2 * b)
    cands = [(F(a * a, b), r"$1+\cos\theta\to 2$ の $2$ を忘れていないか."), (F(a, 2 * b), rf"$\left(\dfrac{{\sin {kx(a)}}}{{x}}\right)^2\to {a}^2$. 係数も2乗される."),
             (F(0), "分子も分母も $0$ に近づく. 代入だけでは決まらない."), (F(1, 2 * b), rf"$\cos {kx(a)}$ の係数 ${a}$ を考えに入れよう."), (F(a, b), "係数は2乗され, 分母に $2$ が出る."),
             (1 / v, "分母と分子が逆になっていないか."), (INF, "分子も $0$ に近づく.")]
    ed = f"({b}*x*sin(x))" if sin else f"({b}*x**2)"
    last = (r"\cdot\dfrac{x}{\sin x}" if sin else "")
    return Problem("1 − cos を含む極限", "標準", rf"極限 $\displaystyle\lim_{{x\to 0}}\dfrac{{1-\cos {kx(a)}}}{{{den}}}$ を求めよ.", pick(v, cands),
                   hints=[rf"分母と分子に $1+\cos {kx(a)}$ をかける.", rf"$1-\cos^2{kx(a)}=\sin^2{kx(a)}$."],
                   solution=[rf"$$\dfrac{{1-\cos {kx(a)}}}{{{den}}}=\dfrac{{\sin^2{kx(a)}}}{{{den}(1+\cos {kx(a)})}}$$",
                             rf"$$={ratio(a * a, b)}\left(\dfrac{{\sin {kx(a)}}}{{{kx(a)}}}\right)^2{last}\cdot\dfrac{{1}}{{1+\cos {kx(a)}}}\ \to\ {ratio(a * a, b)}\cdot\dfrac12={tex_fr(v)}$$"],
                   meta=dict(kind="limit", expr=f"(1-cos({a}*x))/{ed}", at=0), graph=dict(kind="near", e=f"(1-cos({a}*x))/{ed}", a=0, side=0, w=2))


def _quot_bank(a, k):
    """(y, y', 誤答, 途中式, 式, 導関数の式, 図の範囲)"""
    A = "" if a == 1 else str(a)
    x = (-3, 3)
    return [
        (rf"\dfrac{{{A}\sin x}}{{1+\cos x}}", rf"\dfrac{{{a}}}{{1+\cos x}}",
         [(rf"\dfrac{{{A}\cos x+{a}}}{{1+\cos x}}", "最後の約分を確かめよう. 分子と分母に共通の $1+\\cos x$ がある."), (rf"-\dfrac{{{A}\cos x}}{{\sin x}}", "商の導関数は, 導関数どうしの商ではない."),
          (rf"\dfrac{{{a}}}{{(1+\cos x)^2}}", "分子は $1$ ではなく $1+\\cos x$ になる. 約分を確かめよう.")],
         rf"\dfrac{{{A}\cos x(1+\cos x)-{A}\sin x\cdot(-\sin x)}}{{(1+\cos x)^2}}=\dfrac{{{A}(\cos x+1)}}{{(1+\cos x)^2}}", f"{a}*sin(x)/(1+cos(x))", f"{a}/(1+cos(x))", (-2.5, 2.5)),
        (rf"\dfrac{{{A}\cos x}}{{1+\sin x}}", rf"-\dfrac{{{a}}}{{1+\sin x}}",
         [(rf"\dfrac{{{a}}}{{1+\sin x}}", "分子の符号を確かめよう. $(\\cos x)'=-\\sin x$."), (rf"-\dfrac{{{A}\sin x}}{{\cos x}}", "商の導関数は, 導関数どうしの商ではない."),
          (rf"-\dfrac{{{a}}}{{(1+\sin x)^2}}", "分子は $-1$ ではなく $-(1+\\sin x)$ になる. 約分を確かめよう.")],
         rf"\dfrac{{-{A}\sin x(1+\sin x)-{A}\cos x\cdot\cos x}}{{(1+\sin x)^2}}=\dfrac{{-{A}(\sin x+1)}}{{(1+\sin x)^2}}", f"{a}*cos(x)/(1+sin(x))", f"-{a}/(1+sin(x))", (-1, 4)),
        (rf"\dfrac{{{a}}}{{\cos x}}", rf"\dfrac{{{A}\sin x}}{{\cos^2x}}",
         [(rf"-\dfrac{{{A}\sin x}}{{\cos^2x}}", "$\\left(\\dfrac1g\\right)'=-\\dfrac{g'}{g^2}$ と $(\\cos x)'=-\\sin x$ で, 負の符号が2回かかる."), (rf"-\dfrac{{{a}}}{{\sin x}}", "分母だけを微分してもいけない. $\\left(\\dfrac1g\\right)'=-\\dfrac{g'}{g^2}$."),
          (rf"\dfrac{{{a}}}{{\cos^2x}}", "それは $\\tan x$ の導関数の形. 分子に $g'(x)$ が残る.")],
         rf"-\dfrac{{{A}(\cos x)'}}{{\cos^2x}}", f"{a}/cos(x)", f"{a}*sin(x)/cos(x)**2", (-1.3, 1.3)),
        (rf"\dfrac{{{a}}}{{\tan x}}", rf"-\dfrac{{{a}}}{{\sin^2x}}",
         [(rf"\dfrac{{{a}}}{{\sin^2x}}", "$\\left(\\dfrac1g\\right)'=-\\dfrac{g'}{g^2}$ の負の符号を忘れていないか."), (rf"{A}\cos^2x", "$\\dfrac{1}{\\tan x}$ の導関数は, $(\\tan x)'$ の逆数ではない."),
          (rf"-\dfrac{{{a}}}{{\tan^2x}}", "分子に $(\\tan x)'=\\dfrac{1}{\\cos^2x}$ をかけ忘れていないか.")],
         rf"-\dfrac{{{a}}}{{\tan^2x}}\cdot\dfrac{{1}}{{\cos^2x}}", f"{a}/tan(x)", f"-{a}/sin(x)**2", (0.2, 2.9)),
        (rf"\dfrac{{\sin x}}{{{xn(k)}}}", rf"\dfrac{{x\cos x-{'' if k == 1 else k}\sin x}}{{x^{k + 1}}}",
         [(rf"\dfrac{{{'' if k == 1 else k}\sin x-x\cos x}}{{x^{k + 1}}}", "商の分子は $f'g-fg'$. 引く順番を確かめよう."), (rf"\dfrac{{x\cos x+{'' if k == 1 else k}\sin x}}{{x^{k + 1}}}", "商の分子は引き算."),
          (rf"\dfrac{{\cos x}}{{{xn(k - 1, k)}}}" if k > 1 else r"\cos x", "商の導関数は, 導関数どうしの商ではない.")],
         rf"\dfrac{{\cos x\cdot {xn(k)}-\sin x\cdot {xn(k - 1, k)}}}{{x^{2 * k}}}", f"sin(x)/x**{k}", f"(x*cos(x)-{k}*sin(x))/x**{k + 1}", (0.3, 9)),
    ]


def g_quot(rng):
    y, d, wrong, mid, e, de, rg = rng.choice(_quot_bank(rng.randint(1, 4), rng.randint(1, 3)))
    return Problem("三角関数を含む商の微分", "標準", rf"関数 $y={y}$ を微分せよ.", four("y'=" + d, [("y'=" + t, w) for t, w in wrong]),
                   hints=[r"$\left\{\dfrac{f(x)}{g(x)}\right\}'=\dfrac{f'(x)g(x)-f(x)g'(x)}{\{g(x)\}^2}$.", r"$\sin^2x+\cos^2x=1$ で簡単になることがある."],
                   solution=[rf"$$y'={mid}$$", rf"よって $y'={d}$."], meta=dict(kind="deriv", f=e),
                   graph=dgraph(e, de, rg, 1, pi=False))


POINTS = [(r"0", F(1), F(1), 0.0), (r"\dfrac{\pi}{3}", F(1, 2), F(4), 3.14159265358979 / 3), (r"\dfrac{2\pi}{3}", F(-1, 2), F(4), 2 * 3.14159265358979 / 3), (r"\pi", F(-1), F(1), 3.14159265358979)]


def g_value(rng):
    pt, co, sec2, t = rng.choice(POINTS)
    a, b = nz(rng, -6, 6), nz(rng, -4, 4)
    v = a * co + b * sec2
    f = lin_tex([(a, r"\sin x"), (b, r"\tan x")])
    cands = [(-a * co + b * sec2, rf"$(\sin x)'=\cos x$, $\cos {pt}={tex_fr(co)}$ の符号を確かめよう."), (a * co + b / sec2, r"$(\tan x)'=\dfrac{1}{\cos^2x}$. 逆数になっていないか."),
             (a * co + b * (1 / co if co else 1), r"$(\tan x)'=\dfrac{1}{\cos^2x}$ の2乗を忘れていないか."), (a * co - b * sec2, r"$(\tan x)'=\dfrac{1}{\cos^2x}$ の符号を確かめよう."),
             (F(a + b), "$\\cos$ の値を代入し忘れていないか."), (v + 1, "計算を確かめよう."), (F(0), "$f(x)$ の値ではなく, $f'(x)$ の値を求める.")]
    return Problem("三角関数の微分係数", "標準", rf"関数 $f(x)={f}$ について, $x={pt}$ における微分係数 $f'\left({pt}\right)$ を求めよ.", pick(v, cands),
                   hints=[r"$(\sin x)'=\cos x$, $(\tan x)'=\dfrac{1}{\cos^2x}$.", rf"$\cos {pt}={tex_fr(co)}$."],
                   solution=[rf"$f'(x)={lin_tex([(a, chr(92) + 'cos x')])}{'+' if b > 0 else '-'}\dfrac{{{abs(b)}}}{{\cos^2x}}$.", rf"$\cos {pt}={tex_fr(co)}$ を代入して $f'\left({pt}\right)={tex_fr(a * co)}{'+' if b > 0 else ''}{tex_fr(b * sec2)}={tex_fr(v)}$."],
                   meta=dict(kind="value", f=f"({a})*sin(x)+({b})*tan(x)", at={0: "0", 1: "pi/3", 2: "2*pi/3", 3: "pi"}[[p[0] for p in POINTS].index(pt)]),
                   graph=dgraph(f"({a})*sin(x)+({b})*tan(x)", f"({a})*cos(x)+({b})/cos(x)**2", (t - 1.5, t + 1.5), round(t * 20) / 20, pi=False))


def g_linear(rng):
    return linear(rng, ["sin", "cos", "tan"])


REGISTRY = [
    ProblemType("tr_lim", "三角関数の極限", "基本", g_lim),
    ProblemType("tr_sum", "三角関数の和の微分", "基本", g_sum),
    ProblemType("tr_prod", "三角関数を含む積の微分", "基本", g_prod),
    ProblemType("tr_lin", "f(ax+b) の微分", "基本", g_linear),
    ProblemType("tr_lim2", "1 − cos を含む極限", "標準", g_lim2),
    ProblemType("tr_quot", "三角関数を含む商の微分", "標準", g_quot),
    ProblemType("tr_val", "三角関数の微分係数", "標準", g_value),
]


def tab():
    render("trig", REGISTRY, "三角関数の導関数", IIA)
