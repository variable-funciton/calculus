"""数学IIA 1章 2節 の演習(4. 逆三角関数とその導関数)

基本:値 / sin⁻¹(ax) などの微分 / sin⁻¹(x/a) などの微分　標準:三角関数との合成の値 / 積の微分 / いろいろな合成関数
meta の f は検算用の式。graph はダウンロード用 HTML の動かせるグラフ(worksheet.py)。
"""
from fractions import Fraction

from topics.courses import IIA
from topics.ex_chain import Y, co
from topics.ex_core import Problem, ProblemType, pick, render, tex_fr
from topics.ex_trig import dgraph as _dgraph
from topics.ex_trig import four, kx

F = Fraction
INV = {"sin": r"\sin^{-1}", "cos": r"\cos^{-1}", "tan": r"\tan^{-1}"}
PY = {"sin": "asin", "cos": "acos", "tan": "atan"}
RANGE = {"sin": r"-\dfrac{\pi}{2}\leqq y\leqq\dfrac{\pi}{2}", "cos": r"0\leqq y\leqq\pi", "tan": r"-\dfrac{\pi}{2}<y<\dfrac{\pi}{2}"}
# |値| → 鋭角(π の何倍か)
VALUES = {
    "sin": [(r"\dfrac12", F(1, 6)), (r"\dfrac{1}{\sqrt2}", F(1, 4)), (r"\dfrac{\sqrt3}{2}", F(1, 3)), ("1", F(1, 2))],
    "cos": [(r"\dfrac12", F(1, 3)), (r"\dfrac{1}{\sqrt2}", F(1, 4)), (r"\dfrac{\sqrt3}{2}", F(1, 6)), ("1", F(0))],
    "tan": [(r"\dfrac{1}{\sqrt3}", F(1, 6)), ("1", F(1, 4)), (r"\sqrt3", F(1, 3))],
}


def dgraph(f, d, x, t=0.3):
    return _dgraph(f, d, x, t, pi=False)


def pi_tex(v):
    v = F(v)
    if v == 0:
        return "0"
    n = "" if abs(v.numerator) == 1 else str(abs(v.numerator))
    s = "-" if v < 0 else ""
    return s + (rf"{n}\pi" if v.denominator == 1 else rf"\dfrac{{{n}\pi}}{{{v.denominator}}}")


# ------------------------------------------------------------
# 基本
# ------------------------------------------------------------
def g_value(rng):
    fn = rng.choice(["sin", "cos", "tan"])
    val, al = rng.choice(VALUES[fn])
    neg = rng.random() < 0.6
    arg = (r"\left(-" + val + r"\right)") if neg else (f" {val}" if val.startswith("\\") else val)
    v = (1 - al if fn == "cos" else -al) if neg else al
    cands = []
    if fn == "cos" and neg:
        cands.append((-al, r"$\cos^{-1}x$ の値域は $0$ 以上 $\pi$ 以下. 負の角にはならない."))
        cands.append((al, "負の値であることを忘れていないか."))
        cands.append((1 + al, r"$\cos^{-1}x$ の値域は $0$ 以上 $\pi$ 以下."))
    elif neg:
        cands.append((al, "負の値であることを忘れていないか."))
        cands.append((1 + al, rf"$\{fn}^{{-1}}x$ の値域に入っていない."))
        cands.append((1 - al, rf"$\{fn}^{{-1}}x$ の値域に入っていない."))
    else:
        cands.append((-al, "符号を確かめよう."))
        cands.append((1 - al, "その角では" + (rf" $\{fn}$ の値は同じだが, $\{fn}^{{-1}}x$ の値域に入っていない." if fn == "sin" else rf" $\{fn}$ の値の符号が逆になる.")))
    for z in (F(1, 2) - abs(v), F(1, 3), F(1, 6), F(1, 4), F(1, 2), F(2, 3)):
        cands.append((z, rf"$\{fn}$ の値を, 三角形か単位円で確かめよう."))
    # 値が本当に違うものだけを使う
    return Problem("逆三角関数の値", "基本", rf"${INV[fn]}{arg}$ の値を求めよ.", pick(v, cands, pi_tex),
                   hints=[rf"$y={INV[fn]}{arg}$ とおくと $\{fn} y={'-' if neg else ''}{val}$.", rf"値域 ${RANGE[fn]}$ の中で $y$ をさがす."],
                   solution=[rf"$y={INV[fn]}{arg}$ とおくと, $\{fn} y={'-' if neg else ''}{val}$, ${RANGE[fn]}$. よって $y={pi_tex(v)}$."],
                   meta=dict(kind="ival", fn=fn, v=v, tex=("-" if neg else "") + val),
                   graph=dict(kind="inverse", e=f"{fn}(x)", d={"sin": "cos(x)", "cos": "-sin(x)", "tan": "1/cos(x)**2"}[fn], t=round(float(v) * 3.14159265, 2), r=3.3,
                              dom=[0, 3.1416] if fn == "cos" else [-1.5708, 1.5708]))


def g_ax(rng):
    fn, a, c = rng.choice(["sin", "cos", "tan"]), rng.randint(2, 6), rng.choice([1, 1, 1, 2, 3])
    q = f"{a * a}x^2"
    root = rf"\sqrt{{1-{q}}}"
    s = -1 if fn == "cos" else 1

    def fr(n, d):
        return ("-" if n < 0 else "") + rf"\dfrac{{{abs(n)}}}{{{d}}}"
    if fn == "tan":
        ok = fr(c * a, f"1+{q}")
        wrong = [(fr(c, f"1+{q}"), f"内側 ${a}x$ の微分 ${a}$ をかけ忘れていないか."), (fr(c * a, f"1+{a}x^2"), rf"$({a}x)^2={q}$. 係数も2乗する."), (fr(c * a, root), r"それは $\sin^{-1}$ の導関数の形."), (fr(-c * a, f"1+{q}"), "符号を確かめよう.")]
        d = f"{c * a}/(1+{a * a}*x**2)"
    else:
        ok = fr(s * c * a, root)
        wrong = [(fr(s * c, root), f"内側 ${a}x$ の微分 ${a}$ をかけ忘れていないか."), (fr(s * c * a, rf"\sqrt{{1-{a}x^2}}"), rf"$({a}x)^2={q}$. 係数も2乗する."),
                 (fr(-s * c * a, root), rf"$(\{fn}^{{-1}}x)'$ の符号を確かめよう."), (fr(s * c * a, f"1+{q}"), r"それは $\tan^{-1}$ の導関数の形.")]
        d = f"{s * c * a}/sqrt(1-{a * a}*x**2)"
    f = f"{c}*{PY[fn]}({a}*x)"
    return Problem("逆三角関数 (ax) の微分", "基本", rf"関数 $y={co(c)}{INV[fn]}{a}x$ を微分せよ.", four("y'=" + ok, Y(wrong)),
                   hints=[{"sin": r"$(\sin^{-1}u)'=\dfrac{u'}{\sqrt{1-u^2}}$.", "cos": r"$(\cos^{-1}u)'=-\dfrac{u'}{\sqrt{1-u^2}}$.", "tan": r"$(\tan^{-1}u)'=\dfrac{u'}{1+u^2}$."}[fn], rf"$u={a}x$ とおくと $u'={a}$, $u^2={q}$."],
                   solution=[rf"$u={a}x$ として $y'={ok}$."], meta=dict(kind="deriv", f=f), graph=dgraph(f, d, (-3 / a, 3 / a) if fn == "tan" else (-1 / a, 1 / a), 0))


def g_xa(rng):
    fn, a = rng.choice(["sin", "tan", "tan1"]), rng.randint(2, 7)
    q = a * a
    if fn == "sin":
        y, f = rf"\sin^{{-1}}\dfrac{{x}}{{{a}}}", f"asin(x/{a})"
        rt = rf"\sqrt{{{q}-x^2}}"
        ok, d = rf"\dfrac{{1}}{{{rt}}}", f"1/sqrt({q}-x**2)"
        wrong = [(rf"\dfrac{{1}}{{{a}{rt}}}", rf"分母の根号を通分すると $\sqrt{{1-\frac{{x^2}}{{{q}}}}}=\frac{{1}}{{{a}}}{rt}$. ${a}$ が約分される."), (rf"\dfrac{{{a}}}{{{rt}}}", rf"内側 $\dfrac{{x}}{{{a}}}$ の微分 $\dfrac{{1}}{{{a}}}$ をかけ忘れていないか."),
                 (rf"\dfrac{{1}}{{x^2+{q}}}", r"それは $\tan^{-1}$ のときの形.")]
        mid, rg = rf"\dfrac{{1}}{{\sqrt{{1-\frac{{x^2}}{{{q}}}}}}}\cdot\dfrac{{1}}{{{a}}}", (-a, a)
    else:
        one = fn == "tan1"
        y, f = (rf"\dfrac{{1}}{{{a}}}" if one else "") + rf"\tan^{{-1}}\dfrac{{x}}{{{a}}}", (f"1/{a}*" if one else "") + f"atan(x/{a})"
        num = 1 if one else a
        ok, d = rf"\dfrac{{{num}}}{{x^2+{q}}}", f"{num}/(x**2+{q})"
        wrong = [(rf"\dfrac{{{a if one else 1}}}{{x^2+{q}}}", rf"分母と分子に ${q}$ をかけて整理するとき, 係数を確かめよう."), (rf"\dfrac{{{q}}}{{x^2+{q}}}", rf"内側 $\dfrac{{x}}{{{a}}}$ の微分 $\dfrac{{1}}{{{a}}}$ をかけ忘れていないか."),
                 (rf"\dfrac{{{num}}}{{x^2+{a}}}", rf"$\left(\dfrac{{x}}{{{a}}}\right)^2=\dfrac{{x^2}}{{{q}}}$. 分母も2乗する.")]
        mid, rg = (rf"\dfrac{{1}}{{{a}}}\cdot" if one else "") + rf"\dfrac{{1}}{{1+\frac{{x^2}}{{{q}}}}}\cdot\dfrac{{1}}{{{a}}}", (-3 * a, 3 * a)
    return Problem("逆三角関数 (x/a) の微分", "基本", rf"関数 $y={y}$ を微分せよ.", four("y'=" + ok, Y(wrong)),
                   hints=[rf"$u=\dfrac{{x}}{{{a}}}$ とおくと $u'=\dfrac{{1}}{{{a}}}$.", "最後に分母を整理する."], solution=[rf"$$y'={mid}={ok}$$"],
                   meta=dict(kind="deriv", f=f), graph=dgraph(f, d, rg, 0))


# ------------------------------------------------------------
# 標準
# ------------------------------------------------------------
TRIPLES = [(3, 4, 5), (4, 3, 5), (5, 12, 13), (12, 5, 13), (8, 15, 17), (15, 8, 17)]


def g_compval(rng):
    p, q, h = rng.choice(TRIPLES)
    inner, outer = rng.choice([("sin", "cos"), ("sin", "tan"), ("cos", "sin"), ("cos", "tan"), ("tan", "sin"), ("tan", "cos")])
    sg = rng.choice([1, -1])
    # 角 y:sin y, cos y, tan y のうち inner の値が与えられる
    if inner == "sin":
        s, c = F(sg * p, h), F(q, h)
    elif inner == "cos":
        s, c = F(q, h), F(sg * p, h)
    else:
        s, c = F(sg * p, h), F(q, h)
    val = dict(sin=s, cos=c, tan=s / c)
    g, v = val[inner], val[outer]
    third = ({"sin", "cos", "tan"} - {inner, outer}).pop()
    cands = [(-v, rf"$\{inner}^{{-1}}$ の値域から, 符号を確かめよう."), (val[third], rf"それは $\{third} y$ の値."), (1 / v, "分母と分子が逆になっていないか."), (g, rf"それは $\{inner} y$ の値."), (-val[third], "求める三角関数と符号を確かめよう.")]
    arg = (rf"\left({tex_fr(g)}\right)" if g < 0 else tex_fr(g))
    sol = {"sin": rf"$\cos y\geqq 0$ なので $\cos y=\sqrt{{1-\sin^2y}}={tex_fr(c)}$", "cos": rf"$\sin y\geqq 0$ なので $\sin y=\sqrt{{1-\cos^2y}}={tex_fr(s)}$",
           "tan": rf"$\cos y>0$ なので $\cos y=\dfrac{{1}}{{\sqrt{{1+\tan^2y}}}}={tex_fr(c)}$" + (rf", $\sin y=\tan y\cos y={tex_fr(s)}$" if outer == "sin" else "")}[inner]
    if outer == "tan":
        sol += rf", $\tan y=\dfrac{{\sin y}}{{\cos y}}={tex_fr(v)}$"
    from math import atan2, pi
    return Problem("逆三角関数と三角関数の合成の値", "標準", rf"$\{outer}\left({INV[inner]}{arg}\right)$ の値を求めよ.", pick(v, cands),
                   hints=[rf"$y={INV[inner]}{arg}$ とおくと $\{inner} y={tex_fr(g)}$.", rf"値域 ${RANGE[inner]}$ から, 符号を決める."],
                   solution=[rf"$y={INV[inner]}{arg}$ とおくと, $\{inner} y={tex_fr(g)}$, ${RANGE[inner]}$.", sol + rf". よって ${tex_fr(v)}$."],
                   meta=dict(kind="value2", expr=f"{outer}({PY[inner]}({g}))"), graph=dict(kind="circle", angles=[["y", atan2(s, c) % (2 * pi)]], combos=[["y", [1]]]))


def g_prod(rng):
    S, T, R = r"\sin^{-1}x", r"\tan^{-1}x", r"\sqrt{1-x^2}"
    n, k = rng.randint(1, 3), rng.randint(2, 5)
    X = "x" if n == 1 else f"x^{n}"
    dX = "" if n == 1 else f"{n}x" if n == 2 else f"{n}x^{n - 1}"
    d1 = "1" if n == 1 else dX
    y, ok, wrong, mid, f, d = rng.choice([
        (f"{X}{S}", rf"{dX}{S}+\dfrac{{{X}}}{{{R}}}", [(rf"\dfrac{{{d1}}}{{{R}}}", "$(fg)'=f'g'$ ではない. $(fg)'=f'g+fg'$."), (rf"{dX}{S}-\dfrac{{{X}}}{{{R}}}", "積の導関数は足し算."), (rf"{dX}{S}+\dfrac{{{X}}}{{1+x^2}}", r"それは $\tan^{-1}x$ の導関数.")],
         rf"({X})'{S}+{X}({S})'", f"x**{n}*asin(x)", f"{n}*x**{n - 1}*asin(x)+x**{n}/sqrt(1-x**2)"),
        (f"{X}{T}", rf"{dX}{T}+\dfrac{{{X}}}{{1+x^2}}", [(rf"\dfrac{{{d1}}}{{1+x^2}}", "$(fg)'=f'g'$ ではない. $(fg)'=f'g+fg'$."), (rf"{dX}{T}-\dfrac{{{X}}}{{1+x^2}}", "積の導関数は足し算."), (rf"{dX}{T}+\dfrac{{{X}}}{{{R}}}", r"それは $\sin^{-1}x$ の導関数.")],
         rf"({X})'{T}+{X}({T})'", f"x**{n}*atan(x)", f"{n}*x**{n - 1}*atan(x)+x**{n}/(1+x**2)"),
        (f"{k}(1+x^2){T}", rf"{2 * k}x{T}+{k}", [(rf"\dfrac{{{2 * k}x}}{{1+x^2}}", "$(fg)'=f'g'$ ではない. $(fg)'=f'g+fg'$."), (rf"{2 * k}x{T}", "$fg'$ の項を忘れていないか."), (rf"{2 * k}x{T}-{k}", "積の導関数は足し算.")],
         rf"{2 * k}x{T}+{k}(1+x^2)\cdot\dfrac{{1}}{{1+x^2}}", f"{k}*(1+x**2)*atan(x)", f"{2 * k}*x*atan(x)+{k}"),
        (f"{k}x{S}+{k}{R}", f"{k}{S}", [(rf"{k}{S}+\dfrac{{{2 * k}x}}{{{R}}}", rf"$({R})'=-\dfrac{{x}}{{{R}}}$ の符号を確かめよう."), (rf"\dfrac{{{k}x}}{{{R}}}", "$f'g$ の項を忘れていないか."), (rf"{k}{S}+\dfrac{{{k}x}}{{{R}}}", rf"${k}{R}$ も微分する.")],
         rf"{k}{S}+\dfrac{{{k}x}}{{{R}}}-\dfrac{{{k}x}}{{{R}}}", f"{k}*x*asin(x)+{k}*sqrt(1-x**2)", f"{k}*asin(x)"),
        (rf"{2 * k}x{T}-{co(k)}\log(1+x^2)", f"{2 * k}{T}", [(rf"{2 * k}{T}+\dfrac{{{4 * k}x}}{{1+x^2}}", "対数の項の符号を確かめよう."), (rf"{2 * k}{T}-\dfrac{{{k}}}{{1+x^2}}", r"$\{\log(1+x^2)\}'=\dfrac{2x}{1+x^2}$."), (rf"\dfrac{{{2 * k}-{2 * k}x}}{{1+x^2}}", "積の導関数の公式を使う.")],
         rf"{2 * k}{T}+\dfrac{{{2 * k}x}}{{1+x^2}}-\dfrac{{{2 * k}x}}{{1+x^2}}", f"{2 * k}*x*atan(x)-{k}*log(1+x**2)", f"{2 * k}*atan(x)"),
    ])
    return Problem("逆三角関数を含む積の微分", "標準", rf"関数 $y={y}$ を微分せよ.", four("y'=" + ok, Y(wrong)),
                   hints=["積の導関数 $(fg)'=f'g+fg'$ を使う.", r"$(\sin^{-1}x)'=\dfrac{1}{\sqrt{1-x^2}}$, $(\tan^{-1}x)'=\dfrac{1}{1+x^2}$."],
                   solution=[rf"$$y'={mid}={ok}$$"], meta=dict(kind="deriv", f=f), graph=dgraph(f, d, (-4, 4) if "atan" in f else (-1, 1), 0.5))


def g_misc(rng):
    k, n = rng.randint(1, 4), rng.randint(2, 4)
    K = "" if k == 1 else str(k)
    T = r"\tan^{-1}"
    E = rf"e^{{{kx(k)}}}"
    pw = "" if n == 2 else f"^{n - 1}"
    y, ok, wrong, mid, f, d, rg, t = rng.choice([
        (rf"{T}\dfrac{{{k}}}{{x}}", rf"-\dfrac{{{k}}}{{x^2+{k * k}}}", [(rf"\dfrac{{{k}}}{{x^2+{k * k}}}", rf"$\left(\dfrac{{{k}}}{{x}}\right)'=-\dfrac{{{k}}}{{x^2}}$ の符号を確かめよう."),
                                                                      (rf"\dfrac{{x^2}}{{x^2+{k * k}}}", rf"内側 $\dfrac{{{k}}}{{x}}$ の微分をかけ忘れていないか."), (rf"-\dfrac{{{k}}}{{x^2(x^2+{k * k})}}", "$x^2$ が約分される. 分母の計算を確かめよう.")],
         rf"\dfrac{{1}}{{1+\frac{{{k * k}}}{{x^2}}}}\cdot\left(-\dfrac{{{k}}}{{x^2}}\right)", f"atan({k}/x)", f"-{k}/(x**2+{k * k})", (0.1, 6), 1),
        (rf"{T}\sqrt{{x}}", r"\dfrac{1}{2\sqrt{x}(1+x)}", [(r"\dfrac{1}{1+x}", r"内側 $\sqrt{x}$ の微分をかけ忘れていないか."), (r"\dfrac{1}{2\sqrt{x}(1+x^2)}", r"$(\sqrt{x})^2=x$."), (r"\dfrac{1}{\sqrt{x}(1+x)}", r"$(\sqrt{x})'=\dfrac{1}{2\sqrt{x}}$ の $2$ を忘れていないか.")],
         r"\dfrac{1}{1+x}\cdot\dfrac{1}{2\sqrt{x}}", "atan(sqrt(x))", "1/(2*sqrt(x)*(1+x))", (0, 6), 1),
        (rf"{T}{E}", rf"\dfrac{{{K}{E}}}{{1+e^{{{2 * k}x}}}}", [(rf"\dfrac{{1}}{{1+e^{{{2 * k}x}}}}", rf"内側 ${E}$ の微分をかけ忘れていないか."), (rf"\dfrac{{{K}{E}}}{{1+{E}}}", rf"$({E})^2=e^{{{2 * k}x}}$."),
                                                       (rf"\dfrac{{{K}{E}}}{{1-e^{{{2 * k}x}}}}", r"$(\tan^{-1}u)'=\dfrac{u'}{1+u^2}$. 分母は足し算.")],
         rf"\dfrac{{1}}{{1+e^{{{2 * k}x}}}}\cdot {K}{E}", f"atan(exp({k}*x))", f"{k}*exp({k}*x)/(1+exp({2 * k}*x))", (-3, 3), 0),
        (r"\sin^{-1}x^2", r"\dfrac{2x}{\sqrt{1-x^4}}", [(r"\dfrac{1}{\sqrt{1-x^4}}", "内側 $x^2$ の微分をかけ忘れていないか."), (r"\dfrac{2x}{\sqrt{1-x^2}}", "$(x^2)^2=x^4$."), (rf"\dfrac{{2x}}{{1+x^4}}", r"それは $\tan^{-1}$ のときの形.")],
         r"\dfrac{1}{\sqrt{1-(x^2)^2}}\cdot 2x", "asin(x**2)", "2*x/sqrt(1-x**4)", (-1, 1), 0.5),
        (rf"({T}x)^{n}", rf"\dfrac{{{n}({T}x){pw}}}{{1+x^2}}", [(rf"{n}({T}x){pw}", rf"内側 ${T}x$ の微分をかけ忘れていないか."), (rf"\dfrac{{({T}x){pw}}}{{1+x^2}}", f"指数 ${n}$ を前にかける."),
                                                              (rf"\dfrac{{{n}}}{{(1+x^2){'^' + str(n - 1) if n > 2 else ''}}}" if n > 2 else r"\dfrac{1}{(1+x^2)^2}", "累乗の微分は, 微分の累乗ではない.")],
         rf"{n}({T}x){pw}\cdot\dfrac{{1}}{{1+x^2}}", f"atan(x)**{n}", f"{n}*atan(x)**{n - 1}/(1+x**2)", (-4, 4), 1),
        (rf"{T}(x+{k})", rf"\dfrac{{1}}{{x^2+{2 * k}x+{k * k + 1}}}", [(rf"\dfrac{{1}}{{x^2+{k * k + 1}}}", rf"$(x+{k})^2=x^2+{2 * k}x+{k * k}$."), (rf"\dfrac{{1}}{{x^2+{2 * k}x+{k * k}}}", "$1+u^2$ の $1$ を忘れていないか."),
                                                              (rf"\dfrac{{1}}{{\sqrt{{1-(x+{k})^2}}}}", r"それは $\sin^{-1}$ の導関数の形.")],
         rf"\dfrac{{1}}{{1+(x+{k})^2}}", f"atan(x+{k})", f"1/((x+{k})**2+1)", (-k - 4, 4 - k), -k + 0.5),
    ])
    return Problem("逆三角関数を含む合成関数の微分", "標準", rf"関数 $y={y}$ を微分せよ.", four("y'=" + ok, Y(wrong)),
                   hints=[r"$(\sin^{-1}u)'=\dfrac{u'}{\sqrt{1-u^2}}$, $(\tan^{-1}u)'=\dfrac{u'}{1+u^2}$.", "内側の関数 $u$ と, その微分 $u'$ を書き出す."], solution=[rf"$$y'={mid}={ok}$$"],
                   meta=dict(kind="deriv", f=f), graph=dgraph(f, d, rg, t))


REGISTRY = [
    ProblemType("it_val", "逆三角関数の値", "基本", g_value),
    ProblemType("it_ax", "逆三角関数 (ax) の微分", "基本", g_ax),
    ProblemType("it_xa", "逆三角関数 (x/a) の微分", "基本", g_xa),
    ProblemType("it_comp", "逆三角関数と三角関数の合成の値", "標準", g_compval),
    ProblemType("it_prod", "逆三角関数を含む積の微分", "標準", g_prod),
    ProblemType("it_misc", "逆三角関数を含む合成関数の微分", "標準", g_misc),
]


def tab():
    render("invtrig", REGISTRY, "逆三角関数とその導関数", IIA)
