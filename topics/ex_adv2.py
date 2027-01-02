"""数学IIIA, IIIB, IV の発展の演習(問題集の発展問題や大学編入試験でよく扱われる考え方)。問題は自作で, 資料の問題は写していない

REGISTRY_AV5 (IIIA 1章) 展開を利用する極限 / 高次の微分係数 / (ex_mono から)1次の漸化式の極限, 漸化式の極限値, 数列の近づき方
REGISTRY_AV6 (IIIA 4章) ベルヌーイの微分方程式 / u = x + kt のおきかえ / 積分を含む等式 / (ex_applied から)関数方程式
REGISTRY_AV7 (IIIB 2章) 陰関数の最大・最小 / 積の形の条件つき最大値 / 同次式と偏導関数
REGISTRY_AV8 (IV 3章)   u = x + y, v = y/(x + y) の変数変換 / 2次式の指数関数の広義積分 / 平面と放物面で囲まれた立体
Choice.value は検算用の式。meta は検算用。graph は worksheet.py。
"""
from fractions import Fraction
from math import factorial, isqrt

from topics.courses import IIIA, IIIB, IV
from topics.ex_applied import EXTRA_ODE
from topics.ex_mono import EXTRA_REC
from topics.ex_core import ProblemType, Retry, lin_tex, render, tex_fr
from topics.ex_dbl1 import num
from topics.ex_invtrig import pi_tex
from topics.ex_ode1 import ANY, DX, co1, field, mk, mon
from topics.ex_part1 import sgn, surf

F = Fraction
LV = "発展"
X = lambda z: ("x=" + z[0], z[1])                                                          # noqa: E731


# ------------------------------------------------------------
# 関数の展開
# ------------------------------------------------------------
def g_lims(rng):
    a = rng.choice([1, 2, 3])
    ax = f"{co1(a)}x"
    f2 = F(a * a, 2)
    L = [  # 分子の TeX, 式, 分母の次数, 極限値, 展開
        (rf"e^{{{ax}}}-1-{ax}", f"exp({a}*x)-1-{a}*x", 2, f2, rf"e^{{{ax}}}=1+{ax}+{mon(f2, 2, 'x')}+\cdots"),
        (rf"{ax}-\sin {ax}", f"{a}*x-sin({a}*x)", 3, F(a ** 3, 6), rf"\sin {ax}={ax}-{mon(F(a ** 3, 6), 3, 'x')}+\cdots"),
        (rf"\cos {ax}-1+{mon(f2, 2, 'x')}", f"cos({a}*x)-1+{f2}*x**2", 4, F(a ** 4, 24), rf"\cos {ax}=1-{mon(f2, 2, 'x')}+{mon(F(a ** 4, 24), 4, 'x')}-\cdots"),
        (rf"{ax}-\log(1+{ax})", f"{a}*x-log(1+{a}*x)", 2, f2, rf"\log(1+{ax})={ax}-{mon(f2, 2, 'x')}+\cdots"),
        (rf"{ax}-\tan^{{-1}}{ax}", f"{a}*x-atan({a}*x)", 3, F(a ** 3, 3), rf"\tan^{{-1}}{ax}={ax}-{mon(F(a ** 3, 3), 3, 'x')}+\cdots"),
        (rf"\sin {ax}-{ax}\cos {ax}", f"sin({a}*x)-{a}*x*cos({a}*x)", 3, F(a ** 3, 3), rf"\sin {ax}={ax}-{mon(F(a ** 3, 6), 3, 'x')}+\cdots,\ {ax}\cos {ax}={ax}-{mon(F(a ** 3, 2), 3, 'x')}+\cdots"),
    ]
    t, e, n, v, s = rng.choice(L)
    bad = [(num(0), "分子と分母の, $0$ に近づく速さを比べよう."), (num(-v), "符号を確かめよう."), (num(v * factorial(n)), f"展開の係数の分母 ${n}!$ などを確かめよう."), (num(v / a ** n) if a > 1 else num(v / 2), f"$x$ を ${ax}$ におきかえたとき, 係数も変わる." if a > 1 else "展開の係数を確かめよう."), (num(2 * v), "展開の係数を確かめよう."), (num(F(1, n)), "展開の係数を確かめよう.")]
    rng.shuffle(bad)
    return mk("展開を利用する極限", LV, f"マクローリン展開を利用して, 極限値 $\\displaystyle\\lim_{{x\\to 0}}\\dfrac{{{t}}}{{x^{n}}}$ を求めよ.", num(v), bad, [f"分子を, $x^{n}$ の項まで展開する.", "$x^n$ で割った後, 高次の項は $0$ に近づく."],
              [f"${s}$.", f"分子は ${mon(v, n, 'x')}+\\cdots$ となるので, 極限値は ${tex_fr(v)}$."], dict(kind="lim", f=f"({e})/x**{n}"), dict(kind="near", e=f"({e})/x**{n}", a=0, w=round(1.5 / a, 2) if "log" not in t else round(0.8 / a, 2), **({} if n == 2 else dict(eps=0.01))))


def g_nder(rng):
    """展開の係数から f^(n)(0) を求める"""
    a = rng.choice([1, 2, 3, -1, -2])
    k = rng.choice(["inv2", "xe", "xsin", "atan", "exp2"])
    if k == "inv2":
        n = rng.choice([4, 6])
        f, e, c, s = rf"\dfrac{{1}}{{1{'-' if a > 0 else '+'}{co1(abs(a))}x^2}}", f"1/(1-({a})*x**2)", F(a) ** (n // 2), f"x^{n}"
    elif k == "xe":
        m, n = rng.choice([1, 2]), rng.choice([4, 5])
        f, e, c, s = f"{'x' if m == 1 else 'x^2'}e^{{{co1(a)}x}}", f"x**{m}*exp({a}*x)", F(a) ** (n - m) / factorial(n - m), f"x^{n}"
    elif k == "xsin":
        n = rng.choice([4, 6])
        a = abs(a)
        f, e, c, s = rf"x\sin {co1(a)}x", f"x*sin({a}*x)", F((-1) ** ((n - 2) // 2) * a ** (n - 1), factorial(n - 1)), f"x^{n}"
    elif k == "atan":
        n = rng.choice([3, 5])
        a = abs(a)
        f, e, c, s = rf"\tan^{{-1}}{co1(a)}x", f"atan({a}*x)", F((-1) ** ((n - 1) // 2) * a ** n, n), f"x^{n}"
    else:
        n = rng.choice([4, 6])
        f, e, c, s = f"e^{{{co1(a)}x^2}}", f"exp({a}*x**2)", F(a) ** (n // 2) / factorial(n // 2), f"x^{n}"
    v = c * factorial(n)
    bad = [(num(c), f"これは $x^{n}$ の係数である. $\\dfrac{{f^{{({n})}}(0)}}{{{n}!}}$ が係数に等しい."), (num(-v), "符号を確かめよう."), (num(c * factorial(n - 1)), f"係数に ${n}!$ をかける."), (num(0), f"$x^{n}$ の項があるか, 展開して確かめよう."), (num(factorial(n) if v != factorial(n) else 2 * v), f"$x^{n}$ の係数を確かめよう."), (num(c * factorial(n + 1)), f"係数に ${n}!$ をかける.")]
    w = round(0.9 / abs(a) ** 0.5, 2) if k == "inv2" and a > 0 else 1.2
    return mk("高次の微分係数", LV, f"$f(x)={f}$ のとき, マクローリン展開を利用して $f^{{({n})}}(0)$ の値を求めよ.", num(v), bad, [f"$f(x)$ のマクローリン展開の $x^{n}$ の係数は $\\dfrac{{f^{{({n})}}(0)}}{{{n}!}}$ である.", "$e^x,\\ \\sin x,\\ \\dfrac{1}{1-x},\\ \\tan^{-1}x$ の展開を利用する. 直接 " + f"${n}$ 回微分する必要はない."],
              [f"展開式の $x^{n}$ の係数は ${tex_fr(c)}$.", f"$f^{{({n})}}(0)={tex_fr(c)}\\cdot {n}!={tex_fr(v)}$."], dict(kind="nder", f=e, n=n), dict(kind="trace", fs=[[e, ""]], x=[-w, w], t=0.5))


# ------------------------------------------------------------
# 微分方程式
# ------------------------------------------------------------
def g_bern(rng):
    """x' + p x = q x²  (x = 1/(q/p + C e^{pt}))、 x' + p x = q x³ の u の式"""
    p, r = rng.choice([1, 2, 3, -1, -2]), rng.choice([1, 2, 3, -1, -2])
    q = p * r
    E = f"e^{{{co1(p)}t}}"
    W = lambda c, e, ce: (rf"\dfrac{{1}}{{{'C' + e}{'+' if c > 0 else '-'}{abs(c)}}}", f"1/({ce}+({c}))")                              # noqa: E731
    ok = W(r, E, f"C*exp({p}*t)")
    Em = f"e^{{{co1(-p)}t}}"
    bad = [(W(r, Em, f"C*exp({-p}*t)"), "$u$ についての微分方程式で, 符号が変わることに注意しよう."), (W(-r, E, f"C*exp({p}*t)"), "$u$ についての微分方程式の右辺の符号を確かめよう."), ((rf"C{E}{'+' if r > 0 else '-'}{abs(r)}", f"C*exp({p}*t)+({r})"), "これは $u=\\dfrac1x$ である."), ((f"C{Em}{'+' if r > 0 else '-'}{abs(r)}", f"C*exp({-p}*t)+({r})"), "$x^2$ の項があるので, 1階線形微分方程式ではない.")]
    l = lin_tex([(1, DX), (p, "x")])                                                        # noqa: E741
    Fv = f"({q})*x**2-({p})*x"
    return mk("ベルヌーイの微分方程式", LV, f"$u=\\dfrac1x$ とおいて, 微分方程式 ${l}={co1(q)}x^2$ の, $x=0$ 以外の一般解を求めよ. {ANY}", X(ok), [(X(z), w) for z, w in bad], ["$x=\\dfrac1u$ より $\\dfrac{dx}{dt}=-\\dfrac{1}{u^2}\\dfrac{du}{dt}$.", "$u$ についての1階線形微分方程式になる."],
              [f"代入して $-u^2$ をかけると $\\dfrac{{du}}{{dt}}{'-' if p > 0 else '+'}{co1(abs(p))}u={-q}$.", f"これを解いて $u=C{E}{'+' if r > 0 else '-'}{abs(r)}$. よって $x={ok[0]}$."], dict(kind="ode", F=Fv), field(Fv, (-2, 2), (-3, 3), (0, 0.5 if r > 0 else -0.5)))


def g_lsub(rng):
    """x' = (x + kt)² + c  → u = x + kt: u' = u² + k + c。k + c = m² > 0"""
    m, k = rng.choice([1, 2, 3]), rng.choice([1, 2, 3, 4, -1, -2])
    c = m * m - k
    at = "t+C" if m == 1 else f"{m}t+C"
    av = f"{m}*t+C"
    kt = f"{'-' if k > 0 else '+'}{co1(abs(k))}t"
    T = lambda q, s, sv: (rf"{co1(q)}\tan({at}){s}", f"{q}*tan({av}){sv}")                     # noqa: E731
    ok = T(m, kt, f"-({k})*t")
    bad = [(T(m, "", ""), f"これは $u=x{'+' if k > 0 else '-'}{co1(abs(k))}t$ である. $x$ にもどす."), (T(m, kt.replace('-', '@').replace('+', '-').replace('@', '+'), f"+({k})*t"), "$u$ から $x$ にもどすときの符号を確かめよう."), ((rf"\dfrac{{1}}{{{co1(m)}}}\tan({at}){kt}" if m > 1 else rf"\tan t+C{kt}", f"1/{m}*tan({av})-({k})*t" if m > 1 else f"tan(t)+C-({k})*t"), "積分と, $u$ について解くところを確かめよう."), ((rf"{co1(m)}\tan^{{-1}}({at}){kt}", f"{m}*atan({av})-({k})*t"), "$\\displaystyle\\int\\dfrac{du}{u^2+a^2}=\\dfrac1a\\tan^{-1}\\dfrac ua$ から $u$ を求める.")]
    inn = f"x{'+' if k > 0 else '-'}{co1(abs(k))}t"
    ct = "" if c == 0 else f"{'+' if c > 0 else '-'}{abs(c)}"
    Fv = f"(x+({k})*t)**2+({c})"
    return mk("x + kt を1つの文字でおく", LV, f"$u={inn}$ とおいて, 微分方程式 ${DX}=({inn})^2{ct}$ の一般解を求めよ. {ANY}", X(ok), [(X(z), w) for z, w in bad], [f"$\\dfrac{{du}}{{dt}}={DX}{'+' if k > 0 else '-'}{abs(k)}$ である.", "$u$ についての変数分離形になる."],
              [f"$\\dfrac{{du}}{{dt}}=u^2{'+' if m * m > 0 else ''}{m * m}$ より {f'$' + chr(92) + 'tan^{-1}u=t+C$' if m == 1 else f'${chr(92)}dfrac1{m}{chr(92)}tan^{{-1}}{chr(92)}dfrac u{m}=t+c$'}.", f"$u={co1(m)}\\tan({at})$ なので $x={ok[0]}$."], dict(kind="ode", F=Fv), field(Fv, (-2, 2), (-4, 4), (0, 0)))


def g_inteq(rng):
    """f(x) = a x + b + c ∫_0^x f(t) dt"""
    c, a, b = rng.choice([1, 2, 3, -1, -2]), rng.choice([0, 1, 2, 3, 4, -2]), rng.choice([0, 1, 2, 3, -1])
    if a == 0 and b == 0 or a == 0 and c == 1 and b == 1:
        raise Retry
    d = F(a, c)
    A = b + d
    if A == 0:
        raise Retry

    def Z(p, r, k):
        return lin_tex([(F(p), f"e^{{{co1(k)}x}}")], F(r)) if r else lin_tex([(F(p), f"e^{{{co1(k)}x}}")]), f"({F(p)})*exp({k}*x)+({F(r)})"
    ok = Z(A, -d, c)
    bad = [(Z(b or 1, 0, c), "$f(0)$ の値だけでなく, $x$ の項の分も考える." if a else "$f(0)$ の値と, 指数の係数を確かめよう."), (Z(A, d, c), "特殊解の符号を確かめよう."), (Z(A, -d, -c), "指数の符号を確かめよう."), (Z(1, -d, c), "$x=0$ を代入すると, 積分は $0$ になる. $f(0)$ の値を使う."), (Z(A + 1, -d, c), "$f(0)$ の値を確かめよう."), (Z(2 * A, -d, c), "$f(0)$ の値を確かめよう.")]
    r = lin_tex([(a, "x")], b) if a else str(b)
    dr = "" if a == 0 else f"{'+' if a > 0 else '-'}{abs(a)}"
    I = r"\int_0^xf(t)\,dt"                                                                 # noqa: E741
    return mk("積分を含む等式", LV, f"等式 $f(x)={r}{'+' if c > 0 else '-'}{co1(abs(c))}\\displaystyle{I}$ を満たす連続な関数 $f(x)$ を求めよ.", ("f(x)=" + ok[0], ok[1]), [(("f(x)=" + z[0], z[1]), w) for z, w in bad], ["両辺を $x$ で微分すると, 微分方程式になる.", "$x=0$ を代入すると, 初期条件が得られる."],
              [f"両辺を微分して $f'(x)={co1(c)}f(x){dr}$. また $f(0)={b}$.", f"一般解は $f(x)=Ce^{{{co1(c)}x}}{'' if d == 0 else ('-' if d > 0 else '+') + tex_fr(abs(d))}$ で, $f(0)={b}$ より $C={tex_fr(A)}$."], dict(kind="inteq", a=a, b=b, c=c), dict(kind="trace", fs=[[ok[1], ""]], x=[-1.5, 1.5], t=0.0))


# ------------------------------------------------------------
# 偏微分
# ------------------------------------------------------------
def g_impex(rng):
    """ax² + 2bxy + cy² = k で定まる曲線上の y の最大値"""
    a, b, c = rng.choice([1, 1, 2, 3]), sgn(rng, 1, 2), rng.choice([1, 2, 3, 5])
    D = F(a * c - b * b, a)
    if D <= 0:
        raise Retry
    m = rng.choice([1, 2, 3])
    k = D * m * m
    if k.denominator > 1:
        raise Retry
    x0 = F(-b * m, a)
    Z = lambda y, x: (rf"y={tex_fr(y)}\ \left(x={tex_fr(x)}\right)", f"({F(y)})*x+({F(x)})")       # noqa: E731
    q = lin_tex([(a, "x^2"), (2 * b, "xy"), (c, "y^2")])
    sq = F(k, c)
    r = isqrt(int(sq)) if sq.denominator == 1 and isqrt(int(sq)) ** 2 == sq else None
    bad = [(Z(m, -x0), "$\\dfrac{dy}{dx}=0$ となる条件の符号を確かめよう."), (Z(m * m, x0 * m), "$y^2$ の値ではなく $y$ の値を求める."), (Z(2 * m, 2 * x0), "計算を確かめよう."), (Z(m + 1, x0), "曲線の方程式に代入して確かめよう.")] + ([(Z(r, 0), "$x=0$ のときに最大になるとは限らない.")] if r else []) + [(Z(F(m), F(0)), "この点が曲線の上にあるか確かめよう.")]
    rng.shuffle(bad)
    e = f"{a}*x**2+({2 * b})*x*y+{c}*y**2"
    fx = lin_tex([(2 * a, "x"), (2 * b, "y")])
    fy = lin_tex([(2 * b, "x"), (2 * c, "y")])
    R = round(2.2 * m * max(1, abs(float(x0)) / m + 0.3), 1)
    return mk("陰関数で表された曲線の最も高い点", LV, f"方程式 ${q}={k}$ の表す曲線(楕円)の上で, $y$ の値が最大になる点の座標を求めよ.", Z(F(m), x0), bad, ["$\\dfrac{dy}{dx}=-\\dfrac{F_x}{F_y}$ を用いる. 最も高い点では $\\dfrac{dy}{dx}=0$.", "$F_x=0$ から得られる $x$ と $y$ の関係を, 曲線の方程式に代入する."],
              [f"$F={q}-{k}$ とおくと $F_x={fx},\\ F_y={fy}$. $F_x=0$ より $x={lin_tex([(F(-b, a), 'y')])}$.", f"曲線の方程式に代入して ${co1(D)}y^2={k}$, $y=\\pm {m}$. 最大になるのは $y={m},\\ x={tex_fr(x0)}$ のとき." if D != 1 else f"曲線の方程式に代入して $y^2={k}$, $y=\\pm {m}$. 最大になるのは $y={m},\\ x={tex_fr(x0)}$ のとき."],
              dict(kind="impex", f=e, k=int(k)), dict(kind="level2", e="y-k+0*x", base=f"{e}-{int(k)}", k=dict(name="k", min=float(-1.5 * m), max=float(1.5 * m), init=0.0), view=[-R, R, -1.8 * m, 1.8 * m], note="直線 y = k を動かして, 楕円と接するところをさがそう."))


def g_cobb(rng):
    """px + qy = s (x, y > 0) のもとで x^m y^n の最大値"""
    m, n = rng.choice([(1, 1), (1, 2), (2, 1), (2, 2), (1, 3), (3, 1), (2, 3), (3, 2)])
    p, q, u = rng.choice([1, 2, 3]), rng.choice([1, 2, 3]), rng.choice([1, 2])
    s = (m + n) * u * (p if p == q else p * q)
    x0, y0 = F(m * s, p * (m + n)), F(n * s, q * (m + n))
    if max(x0, y0) > 9 or x0.denominator > 1 or y0.denominator > 1:
        raise Retry
    G = lambda a, b: F(a) ** m * F(b) ** n                                                  # noqa: E731
    v = G(x0, y0)
    V = lambda a, b: (rf"{tex_fr(G(a, b))}\ \left(x={tex_fr(a)},\ y={tex_fr(b)}\right)", f"({G(a, b)})*x+({F(a)})*y")         # noqa: E731
    h = F(s, p + q)
    bad = [(V(h, h), "$x=y$ のとき最大になるとは限らない."), (V(F(n * s, p * (m + n)), F(m * s, q * (m + n))), "$x,\\ y$ の指数の比を確かめよう."), (V(F(s, 2 * p), F(s, 2 * q)), "$px$ と $qy$ が等しいとき最大になるとは限らない."), (V(x0 + 1, (s - p * (x0 + 1)) / F(q)), "$\\lambda$ を消去した式を確かめよう."), (V(x0 - 1, (s - p * (x0 - 1)) / F(q)) if x0 > 1 else V(x0 + 2, (s - p * (x0 + 2)) / F(q)), "$\\lambda$ を消去した式を確かめよう.")]
    bad = [z for z in bad if "-" not in z[0][0] and not z[0][0].startswith("0") and len(z[0][0].split(r"\ ")[0]) < 16]
    f = lambda a, k: a if k == 1 else f"{a}^{k}"                                            # noqa: E731
    o = f"{f('x', m)}{f('y', n)}"
    c = lin_tex([(p, "x"), (q, "y")])
    return mk("積の形の条件つき最大値", LV, f"$x>0,\\ y>0$ で, 条件 ${c}={s}$ のもとで ${o}$ の最大値を求めよ. ただし, 最大値は存在するとしてよい.", V(x0, y0), bad, ["$f=" + o + "$, $\\varphi=" + c + f"-{s}$ とおき, $f_x\\varphi_y=f_y\\varphi_x$ を用いる.", "$x,\\ y$ の比がわかる."],
              [f"$\\dfrac{{f_x}}{{\\varphi_x}}=\\dfrac{{f_y}}{{\\varphi_y}}$ を ${o}$ で割ると $\\dfrac{{{m}}}{{{co1(p)}x}}=\\dfrac{{{n}}}{{{co1(q)}y}}$.", f"条件と合わせて $x={tex_fr(x0)},\\ y={tex_fr(y0)}$. 最大値は ${tex_fr(v)}$."], dict(kind="cobb", m=m, n=n, p=p, q=q, s=s),
              dict(kind="level2", e=f"x**{m}*y**{n}-k", base=f"{p}*x+{q}*y-{s}", k=dict(name="k", min=0.0, max=float(v * F(3, 2)), init=float(v / 2)), view=[-0.05 * s / p, 1.15 * s / p, -0.05 * s / q, 1.15 * s / q], note="k を動かして, 曲線 xᵐyⁿ = k が条件の直線と接するところをさがそう."))


HOM = [  # z の TeX, 式, 次数
    (r"\dfrac{x^3+y^3}{x-y}", "(x**3+y**3)/(x-y)", 2), (r"\dfrac{xy}{x+y}", "x*y/(x+y)", 1), (r"\sqrt{x^4+y^4}", "sqrt(x**4+y**4)", 2), (r"x^2\tan^{-1}\dfrac yx", "x**2*atan(y/x)", 2), (r"\dfrac{x-y}{x+y}", "(x-y)/(x+y)", 0),
    (r"\dfrac{1}{x^2+y^2}", "1/(x**2+y**2)", -2), (r"x^3\log\dfrac yx", "x**3*log(y/x)", 3), (r"\dfrac{1}{\sqrt{x^2+y^2}}", "1/sqrt(x**2+y**2)", -1), (r"xe^{\frac yx}", "x*exp(y/x)", 1), (r"\dfrac{x^2y}{x^2+y^2}", "x**2*y/(x**2+y**2)", 1), (r"x^3y+xy^3", "x**3*y+x*y**3", 4), (r"\sqrt[3]{x^2y}", "(x**2*y)**(1/3)", 1),
]


def g_homo(rng):
    z, e, n = rng.choice(HOM)
    a = rng.choice([1, 2, 3, 4])
    zt = z if a == 1 else f"{a}{z}" if not z.startswith(r"\dfrac{1}") else z.replace("{1}", f"{{{a}}}", 1)
    if z == "x^3y+xy^3" and a > 1:
        zt = f"{a}(x^3y+xy^3)"
    ev = lambda k: ("0", "0") if k == 0 else (lin_tex([(F(k), "z")]), f"({F(k)})*{a}*({e})")      # noqa: E731
    bad = [(ev(k), "$x$ を $tx$, $y$ を $ty$ におきかえると, $z$ は何倍になるか調べよう.") for k in (n + 1, n - 1, -n, 2 * n, n + 2, 0, 1) if k != n]
    tn = "1" if n == 0 else "t" if n == 1 else f"t^{{{n}}}"
    return mk("同次式と偏導関数", LV, f"$z={zt}$ のとき, $x\\dfrac{{\\partial z}}{{\\partial x}}+y\\dfrac{{\\partial z}}{{\\partial y}}$ を $z$ で表せ. ただし $x>y>0$ とする.", ev(n), bad, ["$z=f(x,\\ y)$ が $f(tx,\\ ty)=t^nf(x,\\ y)$ を満たすとき, 両辺を $t$ で微分して $t=1$ とする.", "直接偏微分して計算してもよい."],
              [f"$f(tx,\\ ty)={'' if n == 0 else tn}f(x,\\ y)$ である. 両辺を $t$ で微分すると, 左辺は $xf_x(tx,\\ ty)+yf_y(tx,\\ ty)$.", f"$t=1$ とおいて $x\\dfrac{{\\partial z}}{{\\partial x}}+y\\dfrac{{\\partial z}}{{\\partial y}}={ev(n)[0]}$."], dict(kind="homo", f=f"{a}*({e})"), None)


# ------------------------------------------------------------
# 重積分
# ------------------------------------------------------------
GV = [  # g(v) の TeX(v = y/(x+y)), 式, 積分 ∫_0^1 g(v)dv
    (r"e^{\frac{y}{x+y}}", "exp(y/(x+y))", ("e-1", "(exp(1)-1)"), "e^v"), (r"\sin\dfrac{\pi y}{x+y}", "sin(pi*y/(x+y))", (r"\dfrac{2}{\pi}", "(2/pi)"), r"\sin\pi v"), (r"\left(\dfrac{y}{x+y}\right)^2", "(y/(x+y))**2", (r"\dfrac13", "(1/3)"), "v^2"),
    (r"\dfrac{(x+y)^2}{(x+y)^2+y^2}", "(x+y)**2/((x+y)**2+y**2)", (r"\dfrac{\pi}{4}", "(pi/4)"), r"\dfrac{1}{1+v^2}"), (r"\dfrac{x+y}{x+2y}", "(x+y)/(x+2*y)", (r"\log 2", "log(2)"), r"\dfrac{1}{1+v}"),
]


def g_cone(rng):
    f, e, (G, Gv), g = rng.choice(GV)
    a = rng.choice([1, 2, 3, 4])

    def Z(c):
        c = F(c)
        n, d = c.numerator, c.denominator
        if G == "e-1":
            t = (G if n == 1 else f"{n}(e-1)") if d == 1 else rf"\dfrac{{{G if n == 1 else f'{n}(e-1)'}}}{{{d}}}"
        elif G == r"\log 2":
            t = (co1(n) + r"\log 2") if d == 1 else rf"\dfrac{{{co1(n)}\log 2}}{{{d}}}"
        elif "pi" in G:
            k = F(2) * c if G == r"\dfrac{2}{\pi}" else c / 4
            t = rf"\dfrac{{{k.numerator}}}{{{co1(k.denominator)}\pi}}" if G == r"\dfrac{2}{\pi}" else pi_tex(k)
        else:
            t = tex_fr(c / 3)
        return t, f"({c})*{Gv}"
    v = F(a * a, 2)
    bad = [(Z(a), "ヤコビアンの絶対値 $u$ をかけるのを忘れていないか."), (Z(a * a), "$\\displaystyle\\int_0^au\\,du$ を確かめよう."), (Z(F(a ** 3, 3)), "ヤコビアンを確かめよう. $J=u$ である."), (Z(2 * v + v), "計算を確かめよう."), (Z(v / 2), "計算を確かめよう."), (Z(v + 1), "計算を確かめよう.")]
    return mk("x + y と比による変数変換", LV, f"$D:\\ x\\geqq 0,\\ y\\geqq 0,\\ x+y\\leqq {a}$ (原点をのぞく)とする. $x+y=u,\\ y=uv$ とおいて, $\\displaystyle\\iint_D{f}\\,dxdy$ の値を求めよ.", Z(v), bad, ["$x=u(1-v),\\ y=uv$ である. ヤコビアンを計算する.", f"$D$ は $0\\leqq u\\leqq {a},\\ 0\\leqq v\\leqq 1$ にうつる."],
              ["$J=\\begin{vmatrix}1-v&-u\\\\v&u\\end{vmatrix}=u(1-v)+uv=u$.", f"$\\displaystyle\\int_0^{{{a}}}u\\,du\\int_0^1{g}\\,dv={tex_fr(v)}\\cdot {G if G != 'e-1' else '(e-1)'}={Z(v)[0]}$."], dict(kind="tri", f=e, a=a), dict(kind="map", fx="u*(1-v)", fy="u*v", u=[0.0, float(a)], v=[0.0, 1.0], names=["u", "v"]))


def g_gqf(rng):
    """∬_{R²} e^{-(ax² + 2bxy + cy²)} = π/√(ac - b²)"""
    a, b, c = rng.choice([1, 2, 3, 4, 5]), sgn(rng, 1, 2, 3), rng.choice([1, 2, 3, 4, 5])
    D = a * c - b * b
    if D <= 0:
        raise Retry

    def R(n):
        k = isqrt(n)
        if k * k == n:
            return pi_tex(F(1, k)), f"pi/{k}"
        for j in range(6, 1, -1):
            if n % (j * j) == 0:
                return rf"\dfrac{{\pi}}{{{j}\sqrt{{{n // (j * j)}}}}}", f"pi/sqrt({n})"
        return rf"\dfrac{{\pi}}{{\sqrt{{{n}}}}}", f"pi/sqrt({n})"
    ok = R(D)
    bad = [(R(a * c), "$xy$ の項の影響を忘れていないか. 平方完成して考える."), (R(a * c + b * b), "平方完成したときの符号を確かめよう."), ((pi_tex(F(1, D)), f"pi/{D}"), "$\\displaystyle\\int_{-\\infty}^\\infty e^{-pu^2}\\,du=\\sqrt{\\dfrac{\\pi}{p}}$ の2つの積である."), ((r"\pi", "pi"), "係数による拡大・縮小の分を忘れていないか."), (R(4 * D), "$\\displaystyle\\int_{-\\infty}^\\infty e^{-u^2}\\,du=\\sqrt\\pi$ である.")]
    q = lin_tex([(a, "x^2"), (2 * b, "xy"), (c, "y^2")])
    s = F(b, a)
    sq = f"x{'+' if s > 0 else '-'}{'' if abs(s) == 1 else tex_fr(abs(s))}y"
    sq2 = rf"\left({sq}\right)^2" if "dfrac" in sq else f"({sq})^2"
    dd = F(D, a)
    e = f"exp(-({a}*x**2+({2 * b})*x*y+{c}*y**2))"
    return mk("2次式の指数関数の広義積分", LV, f"平面全体を $D$ とするとき, 広義積分 $\\displaystyle\\iint_De^{{-({q})}}\\,dxdy$ の値を求めよ. ただし, $\\displaystyle\\int_{{-\\infty}}^\\infty e^{{-t^2}}\\,dt=\\sqrt\\pi$ を用いてよい.", ok, bad, ["$x$ について平方完成する.", "$y$ を固定して $x$ で積分すると, 平行移動しても積分の値は変わらない."],
              [f"${q}={co1(a)}{sq2}+{'' if dd == 1 else tex_fr(dd)}y^2$.", f"$u={sq}$ とおくと, ヤコビアンは $1$ で, $\\displaystyle\\sqrt{{\\dfrac{{\\pi}}{{{a}}}}}\\cdot\\sqrt{{{pi_tex(1 / dd)}}}={ok[0]}$."], dict(kind="gqf", a=a, b=b, c=c), surf(e, 1.5, (0, 0), (0, 1.05)))


def g_cap(rng):
    """z = x² + y² と平面 z = 2px + 2qy + r(円の半径 R)の間: πR⁴/2"""
    p, q = rng.choice([(1, 0), (2, 0), (0, 1), (1, 1), (1, 2), (0, 2), (-1, 1)])
    R2 = rng.choice([1, 2, 3, 4, 5, 6, 9])
    r = R2 - p * p - q * q
    if abs(r) > 6:
        raise Retry
    Z = lambda c: (pi_tex(c), f"({F(c)})*pi")                                                # noqa: E731
    v = F(R2 * R2, 2)
    pl = lin_tex([(2 * p, "x"), (2 * q, "y")], r)
    bad = [(Z(R2), "これは底面の円の面積である."), (Z(R2 * R2), "$\\displaystyle\\int_0^R(R^2-\\rho^2)\\rho\\,d\\rho=\\dfrac{R^4}{4}$ である."), (Z(F(R2 * R2, 4)), "$\\theta$ について $0$ から $2\\pi$ まで積分する."), (Z(F(3 * R2 * R2, 2)), "平面から放物面を引いた高さを積分する."), (Z(F((R2 + 1) ** 2, 2)), "底面の円の半径を確かめよう."), (Z(v + 1), "計算を確かめよう.")]
    X2 = lambda a, t: f"{t}^2" if a == 0 else f"({t}{'-' if a > 0 else '+'}{abs(a)})^2"        # noqa: E731
    w = float(R2) ** 0.5
    return mk("平面と放物面で囲まれた立体", LV, f"曲面 $z=x^2+y^2$ と平面 $z={pl}$ で囲まれた立体の体積を求めよ.", Z(v), bad, ["2つの面の交わりを $xy$ 平面に投影すると円になる. 平方完成して中心と半径を求める.", "円の中心を原点にうつしてから, 極座標を使う."],
              [f"$x^2+y^2\\leqq {pl}$ より $D:\\ {X2(p, 'x')}+{X2(q, 'y')}\\leqq {R2}$.", f"$x={f'{p}+' if p else ''}\\rho\\cos\\theta,\\ y={f'{q}+' if q else ''}\\rho\\sin\\theta$ とおくと, 高さは ${R2}-\\rho^2$. $V=\\displaystyle\\int_0^{{2\\pi}}\\left\\{{\\int_0^{{{isqrt(R2) if isqrt(R2) ** 2 == R2 else rf'{chr(92)}sqrt{{{R2}}}'}}}({R2}-\\rho^2)\\rho\\,d\\rho\\right\\}}d\\theta={pi_tex(v)}$."], dict(kind="cap", p=p, q=q, r=r),
              dict(kind="region", a=p - w, b=p + w, lo=f"{q}-sqrt(Abs({R2}-(x-({p}))**2))", hi=f"{q}+sqrt(Abs({R2}-(x-({p}))**2))", f=f"{R2}-(x-({p}))**2-(y-({q}))**2"))


REGISTRY_AV5 = [ProblemType("av_lims", "展開を利用する極限", LV, g_lims), ProblemType("av_nder", "高次の微分係数", LV, g_nder)] + EXTRA_REC
REGISTRY_AV6 = [ProblemType("av_bern", "ベルヌーイの微分方程式", LV, g_bern), ProblemType("av_lsub", "x + kt を1つの文字でおく", LV, g_lsub), ProblemType("av_inteq", "積分を含む等式", LV, g_inteq)] + EXTRA_ODE
REGISTRY_AV7 = [ProblemType("av_impex", "陰関数で表された曲線の最も高い点", LV, g_impex), ProblemType("av_cobb", "積の形の条件つき最大値", LV, g_cobb), ProblemType("av_homo", "同次式と偏導関数", LV, g_homo)]
REGISTRY_AV8 = [ProblemType("av_cone", "x + y と比による変数変換", LV, g_cone), ProblemType("av_gqf", "2次式の指数関数の広義積分", LV, g_gqf), ProblemType("av_cap", "平面と放物面で囲まれた立体", LV, g_cap)]


def tab_series():
    render("adv5", REGISTRY_AV5, "演習 — 関数の展開(発展)", IIIA)


def tab_ode():
    render("adv6", REGISTRY_AV6, "演習 — 微分方程式(発展)", IIIA)


def tab_part():
    render("adv7", REGISTRY_AV7, "演習 — 偏微分(発展)", IIIB)


def tab_dbl():
    render("adv8", REGISTRY_AV8, "演習 — 重積分(発展)", IV)
