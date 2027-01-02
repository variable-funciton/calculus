"""応用(電気・熱・化学・生活の題材)の演習と, 発展の演習の追加。問題文と数値は自作で, 本の問題は写していない

REGISTRY_Y1 (IIA 2章1節)  取り出せる電力の最大 / 電場が最も強い点 / 保温材の厚さ
REGISTRY_Y2 (IIA 4章2節)  交流の実効値 / 交流の電力の平均 / 帯電した棒
REGISTRY_Y3 (IIIA 4章1節) 刺激と感覚 / 広告と売り上げ / 表面への吸着
REGISTRY_Y4 (IIIA 4章2節) 長いフィンの温度 / 境界条件を満たす温度
REGISTRY_Y5 (IIIB 2章2節) 調和関数 / 管の壁の温度
REGISTRY_Y6 (IV 3章2節)   円管の流量 / 帯電した円板の電位 / 円板の上の平均
EXTRA_INT (IIA 3章 発展) 対称性を使う定積分 / 逆関数の定積分。EXTRA_ODE (IIIA 4章 発展) 関数方程式
Choice.value は検算用の式。graph は worksheet.py。
"""
from fractions import Fraction

from topics.courses import IIA, IIIA, IIIB, IV
from topics.ex_core import ProblemType, Retry, lin_tex, render, tex_fr
from topics.ex_dbl1 import num
from topics.ex_ode1 import co1, field, mk
from topics.ex_phys import area, dn, ode2, pit, trace, unit, units
from topics.ex_series1 import dec

F = Fraction
LO, HI, AD = "基本", "標準", "発展"


def srt(c, n):
    """c√n"""
    c = F(c)
    t = "" if c.numerator == 1 else str(c.numerator)
    s = rf"{t}\sqrt{{{n}}}"
    return (s if c.denominator == 1 else rf"\dfrac{{{s}}}{{{c.denominator}}}"), f"({c})*sqrt({n})"


# ------------------------------------------------------------
# 数学IIA 2章: 最大・最小
# ------------------------------------------------------------
def g_power(rng):
    E, r = rng.choice([6, 12, 10, 20, 24, 9, 1.5]), rng.choice([F(1, 2), 1, 2, 3, 4, 5])
    E = F(E)
    q = rng.choice(["P", "P", "R"])
    k = rng.choice([0, 0, 1, 2])
    s = r + k
    P = E * E / (4 * s)
    if (P * 1000).denominator != 1:
        raise Retry
    st = f"起電力 ${dec(E)}$ V の電池の内部の抵抗は ${dec(r)}$ Ω である. " + (f"この電池に, ${k}$ Ω の抵抗と抵抗 $R$ (Ω)を直列につなぐ. " if k else "この電池に抵抗 $R$ (Ω)をつなぐ. ") + f"$R$ で使われる電力 $P=\\dfrac{{{dec(E * E)}R}}{{(R+{dec(s)})^2}}$ (W)" + ("の最大値を求めよ." if q == "P" else "が最大になる $R$ の値を求めよ.")
    if q == "P":
        ok, u = dn(P), "W"
        bad = [(dn(E * E / s), f"$R={dec(s)}$ を代入すると, 分母は $(2\\cdot {dec(s)})^2$ である."), (dn(s), "これは $P$ が最大になるときの $R$ の値である."), (dn(E * E / (2 * s)), f"$R={dec(s)}$ を代入した値を確かめよう."), (dn(2 * P / 4), "計算を確かめよう."), (dn(E / (2 * s)), "これは, そのときの電流である.")]
    else:
        ok, u = dn(s), r"\Omega"
        bad = [(dn(2 * s), "商の導関数の分子 $(R+a)^2-2R(R+a)$ を因数分解しよう."), (dn(s / 2), "商の導関数の分子 $(R+a)^2-2R(R+a)$ を因数分解しよう."), (dn(P), "これは最大値である."), (dn(E / s), "$\\dfrac{dP}{dR}=0$ を解こう."), (dn(r if k else 4 * s), f"直列の抵抗 ${k}$ Ω も考えよう." if k else "$\\dfrac{dP}{dR}=0$ を解こう.")]
    bad = [z for z in bad if (F(z[0][1]) * 10000).denominator == 1]
    return mk("取り出せる電力の最大", HI, st, unit(ok, u), units(bad, u), ["商の導関数を求め, 分子を因数分解する.", f"$\\dfrac{{d}}{{dR}}\\left\\{{\\dfrac{{R}}{{(R+a)^2}}\\right\\}}=\\dfrac{{a-R}}{{(R+a)^3}}$."],
              [f"$\\dfrac{{dP}}{{dR}}=\\dfrac{{{dec(E * E)}({dec(s)}-R)}}{{(R+{dec(s)})^3}}$ なので, $R={dec(s)}$ のとき最大.", f"最大値は $\\dfrac{{{dec(E * E)}\\cdot {dec(s)}}}{{{dec(2 * s)}^2}}={dec(P)}$ (W)."], dict(E=E, s=s), trace(f"{float(E * E)}*x/(x+{float(s)})**2", (0, 5 * float(s)), float(s) / 2, note="横軸は R, 縦軸は P."))


def g_ringmax(rng):
    a, k = rng.choice([1, 2, 3, 4, 5, 6, 8, 10]), rng.choice(["輪", "2点"])
    u = rng.choice(["cm", "m"])
    st = (f"半径 ${a}$ {u} の輪に電荷が一様に分布している. 輪の中心を通り輪の面に垂直な直線上で, 中心から $x$ {u} の点の電場の強さは" if k == "輪" else f"${2 * a}$ {u} はなれた2点に, 同じ大きさの正の電荷がある. 2点を結ぶ線分の垂直二等分線上で, 線分の中点から $x$ {u} の点の電場の強さは") + f" $\\dfrac{{x}}{{(x^2+{a * a})^{{\\frac32}}}}$ に比例する. $x>0$ の範囲で電場が最も強い点の $x$ の値を求めよ."
    ok = srt(F(a, 2), 2)
    bad = [(num(a), "積の微分法で, $(x^2+c)^{-\\frac32}$ の導関数は $-3x(x^2+c)^{-\\frac52}$ である."), (srt(a, 2), "$x^2$ の値を確かめよう."), (srt(F(a, 3), 3), "分子は $(x^2+c)-3x^2=c-2x^2$ である."), (num(F(a, 2)), "平方根をとるのを忘れていないか, 確かめよう."), (srt(F(a, 4), 2), "計算を確かめよう.")]
    return mk("電場が最も強い点", HI, st, unit(ok, u), units(bad, u), ["積の微分法(または商の微分法)で導関数を求める.", f"導関数の分子は ${a * a}-2x^2$ になる."],
              [f"導関数は $\\dfrac{{(x^2+{a * a})-3x^2}}{{(x^2+{a * a})^{{\\frac52}}}}=\\dfrac{{{a * a}-2x^2}}{{(x^2+{a * a})^{{\\frac52}}}}$.", f"$x^2=\\dfrac{{{a * a}}}2$ より $x={ok[0]}$. その前後で正から負に変わるので最大である."], dict(a=a), trace(f"{a * a}*x/(x**2+{a * a})**1.5", (0, 5 * a), a / 4, note=f"電場の強さ({a * a} 倍してある)."))


def g_insul(rng):
    k, h = rng.choice([F(1, 10), F(3, 20), F(1, 5), F(1, 4), F(3, 10), F(2, 5)]), rng.choice([5, 8, 10, 20, 25, 40])
    r = 100 * k / h
    if (r * 100).denominator != 1:
        raise Retry
    bad = [(dn(r / 2), "計算を確かめよう."), (dn(r * 10), "$1$ m $=100$ cm である."), (dn(r / 10), "$1$ m $=100$ cm である."), (dn(2 * r), "導関数 $\\dfrac{1}{kx}-\\dfrac{1}{hx^2}$ を $0$ とおこう."), (dn(k * h), "$\\dfrac{1}{kx}=\\dfrac{1}{hx^2}$ を $x$ について解こう.")]
    return mk("保温材の厚さ", HI, f"細い電線に, 熱伝導率 $k={dec(k)}$ の被覆を巻く. 被覆の外側の半径が $x$ (m), 表面の熱伝達率が $h={h}$ のとき, 熱の逃げにくさは $f(x)=\\dfrac{{\\log x}}{{{dec(k)}}}+\\dfrac{{1}}{{{h}x}}$ に定数を加えたもので表される. 熱が最も逃げやすくなる(すなわち $f(x)$ が最小になる)外側の半径は何 cm か.", unit(dn(r), "cm"), units(bad, "cm"), ["$f'(x)=\\dfrac{1}{kx}-\\dfrac{1}{hx^2}$.", "$f'(x)=0$ となる $x$ は $\\dfrac kh$."],
              [f"$f'(x)=\\dfrac{{1}}{{{dec(k)}x}}-\\dfrac{{1}}{{{h}x^2}}=0$ より $x=\\dfrac{{{dec(k)}}}{{{h}}}={dec(k / h)}$ (m).", f"その前後で負から正に変わるので最小. ${dec(r)}$ cm."], dict(k=k, h=h), trace(f"log(x/{float(r)})+{float(r)}/x", (float(r) / 4, 5 * float(r)), 2 * float(r), note="横軸は外側の半径(cm), 縦軸は熱の逃げにくさ(定数のちがいを除く)."))


# ------------------------------------------------------------
# 数学IIA 4章: 平均と和
# ------------------------------------------------------------
def g_rms(rng):
    k = rng.choice(["sin", "saw", "off", "par", "half"])
    T = rng.choice([1, 2, 3, 4])
    V = rng.choice([1, 2, 3, 4, 5, 6, 10])
    bd = []
    if k == "sin":
        st, e, w = f"V={co1(V)}\\sin \\pi t", f"{V}*sin(pi*x)", 2
        m2, avg = F(V * V, 2), F(0)
        bd = [(num(F(V, 2)), "2乗の平均の平方根を求める."), (num(F(V)), "これは最大値である.")]
    elif k == "half":
        st, e, w = f"V={co1(V)}\\sin \\pi t\\ (0\\leqq t\\leqq 1),\\ V=0\\ (1\\leqq t\\leqq 2)", None, 2
        m2, avg = F(V * V, 4), F(0)
        bd = [(srt(F(V, 2), 2), "$1\\leqq t\\leqq 2$ では $V=0$ である. 1周期の長さ $2$ で割ろう."), (num(F(V, 4)), "平方根をとった値を確かめよう."), (num(F(V)), "これは最大値である.")]
    elif k == "saw":
        st, e, w = f"V={co1(V)}t", f"{V}*x", T
        m2, avg = F(V * V * T * T, 3), F(V * T, 2)
    elif k == "par":
        st, e, w = f"V={co1(V)}t^2", f"{V}*x**2", T
        m2, avg = F(V * V * T ** 4, 5), F(V * T * T, 3)
    else:
        b = rng.choice([1, 2, 3, 4])
        st, e, w = f"V={b}+{co1(V)}\\sin \\pi t", f"{b}+{V}*sin(pi*x)", 2
        m2, avg = b * b + F(V * V, 2), F(b)
        bd = [(num(F(b + V)), "これは最大値である."), (srt(F(V, 2), 2), "一定の部分も忘れずに, 全体を2乗してから積分する.")]
    def rt(x):
        """√x を c√n の形に"""
        x = F(x)
        N, c = x.numerator * x.denominator, F(1, x.denominator)
        for p in (2, 3, 5, 7, 11, 13):
            while N % (p * p) == 0:
                N //= p * p
                c *= p
        return num(c) if N == 1 else srt(c, N)
    ok = rt(m2)
    bad = bd + [(num(m2), "平方根をとるのを忘れている."), (rt(m2 * w), f"1周期の長さ ${w}$ で割るのを忘れている." if w > 1 else "計算を確かめよう."), (rt(m2 * 4), "計算を確かめよう."), (rt(m2 / 4), "計算を確かめよう.")] + ([(num(avg), "これは平均である. 実効値は, 2乗の平均の平方根である.")] if avg else [])
    g = dict(kind="trace", fs=[[e, "V"], [f"({e})**2", "V^2"]], x=[0.0, float(w)], t=0.3, choose=True, note="1周期分のグラフ. V² のグラフの高さの平均の平方根が, 実効値である.") if e else trace(f"{V}*(sin(3.141592653589793*x)+Abs(sin(3.141592653589793*x)))/2", (0, 2), 0.3, note="1周期分のグラフ.")
    if e:
        g["fs"] = [[a.replace("pi", "PI"), b] for a, b in g["fs"]]
    rng.shuffle(bad)
    return mk("交流の実効値", HI, f"周期 ${w}$ の電圧が, 1周期 $0\\leqq t\\leqq {w}$ で ${st}$ と表される. 実効値 $\\displaystyle\\sqrt{{\\dfrac{{1}}{{{w}}}\\int_0^{{{w}}}V^2\\,dt}}$ を求めよ." if w > 1 else f"周期 $1$ の電圧が, 1周期 $0\\leqq t\\leqq 1$ で ${st}$ と表される. 実効値 $\\displaystyle\\sqrt{{\\int_0^1V^2\\,dt}}$ を求めよ.", ok, bad, ["まず $V^2$ の平均を求め, 最後に平方根をとる."] + (["$\\sin^2\\pi t=\\dfrac{1-\\cos 2\\pi t}{2}$."] if k in ("sin", "off", "half") else []),
              [f"$V^2$ の平均は ${tex_fr(m2)}$.", f"実効値は $\\sqrt{{{tex_fr(m2)}}}" + ("$." if ok[0] == rf"\sqrt{{{tex_fr(m2)}}}" else f"={ok[0]}$.")], dict(m2=m2), g)


def g_factor(rng):
    V, I = rng.choice([2, 4, 6, 8, 10, 20, 100]), rng.choice([1, 2, 3, 4, 5])
    p, c = rng.choice([(r"\dfrac\pi3", F(1, 2)), (r"\dfrac{2\pi}3", F(-1, 2)), (r"\dfrac\pi2", F(0)), (r"\pi", F(-1)), ("0", F(1)), (r"\dfrac\pi4", None), (r"\dfrac\pi6", None)])
    A = F(V * I, 2)
    if p == r"\dfrac\pi4":
        ok, al = srt(A / 2, 2), srt(A, 2)
        bad = [(al, "$\\dfrac{V_0I_0}{2}$ の $\\dfrac12$ を忘れている."), (num(A), "位相のずれ $\\cos\\varphi$ をかけよう."), (srt(A / 2, 3), "$\\cos\\dfrac\\pi4$ の値を確かめよう."), (num(0), "積を和に直すと, $t$ を含まない項が残る.")]
    elif p == r"\dfrac\pi6":
        ok = srt(A / 2, 3)
        bad = [(srt(A, 3), "$\\dfrac{V_0I_0}{2}$ の $\\dfrac12$ を忘れている."), (num(A / 2), "$\\cos\\dfrac\\pi6$ の値を確かめよう."), (num(A), "位相のずれ $\\cos\\varphi$ をかけよう."), (num(0), "積を和に直すと, $t$ を含まない項が残る.")]
    else:
        ok = num(A * c)
        bad = [(num(2 * A * c), "$\\dfrac{V_0I_0}{2}$ の $\\dfrac12$ を忘れている."), (num(A if c != 1 else 0), "位相のずれ $\\cos\\varphi$ をかけよう." if c != 1 else "積を和に直すと, $t$ を含まない項が残る."), (num(0), "積を和に直すと, $t$ を含まない項が残る."), (srt(A / 2, 3), "$\\cos\\varphi$ の値を確かめよう."), (num(-A * c), "$\\cos\\varphi$ の符号を確かめよう."), (num(2 * A), "$\\dfrac{V_0I_0}{2}\\cos\\varphi$ である.")]
    it = rf"\sin t" if p == "0" else rf"\sin\left(t-{p}\right)" if "frac" in p else rf"\sin(t-{p})"
    ph = {"0": "0", r"\pi": "PI", r"\dfrac\pi3": "PI/3", r"\dfrac{2\pi}3": "2*PI/3", r"\dfrac\pi2": "PI/2", r"\dfrac\pi4": "PI/4", r"\dfrac\pi6": "PI/6"}[p]
    return mk("交流の電力の平均", HI, f"電圧 $V={V}\\sin t$, 電流 $I={co1(I)}{it}$ のとき, 1周期での電力の平均 $\\displaystyle\\dfrac{{1}}{{2\\pi}}\\int_0^{{2\\pi}}VI\\,dt$ を求めよ.", ok, bad, ["$\\sin\\alpha\\sin\\beta=\\dfrac12\\{\\cos(\\alpha-\\beta)-\\cos(\\alpha+\\beta)\\}$.", "$\\cos(2t-\\varphi)$ の1周期での積分は $0$ である."],
              [f"$VI={tex_fr(A)}\\left\\{{\\cos {p}-\\cos\\left(2t{'' if p == '0' else '-' + p}\\right)\\right\\}}$.", f"第2項の積分は $0$ なので, 平均は ${ok[0]}$."], dict(V=V, I=I), dict(kind="trace", fs=[[f"{V * I}*sin(x)*sin(x-{ph})", ""]], x=[0.0, 6.283185307179586], t=1.0, pi=True, note="1周期での電力 VI の変化."))


def g_rod(rng):
    d, L = rng.choice([1, 2, 3, 4, 5]), rng.choice([1, 2, 3, 4, 5, 6, 8, 9, 10])
    K, q = rng.choice([2, 3, 4, 6, 12, 20]), rng.choice(["E", "V"])
    b = d + L
    if q == "E":
        ok = num(F(K * L, d * b))
        bad = [(num(F(K, d * d) - F(K, b * b)), "$\\dfrac{1}{s^2}$ の不定積分は $-\\dfrac1s$ である."), (num(F(K, L * L)), "棒の各部分で距離がちがうので, 積分する."), (num(F(K, d) + F(K, b)), "$-\\dfrac1s$ の符号に注意しよう."), (num(F(K, d)), f"上端 $s={b}$ での値も考えよう."), (num(F(K * L, d * L) if L != b else F(K, 2)), f"積分の範囲は ${d}$ から ${b}$ である.")]
        f, F_, nm = f"{K}/x**2", f"\\dfrac{{{K}}}{{s^2}}", "電場の強さ"
        sol = f"{K}\\left({tex_fr(F(1, d)) if d > 1 else '1'}-\\dfrac{{1}}{{{b}}}\\right)={ok[0]}"
    else:
        r = F(b, d)
        Lg = lambda c, x: (rf"{co1(c)}\log {tex_fr(x)}" if F(x).denominator == 1 else rf"{co1(c)}\log\dfrac{{{F(x).numerator}}}{{{F(x).denominator}}}", f"{c}*log({F(x)})")     # noqa: E731
        ok = Lg(K, r)
        bad = [(Lg(K, L) if L > 1 else Lg(K, b + 1), f"$\\log {b}-\\log {d}$ は $\\log({b}-{d})$ ではない."), (Lg(K, b) if d > 1 else Lg(2 * K, r), "下端での値も考えよう." if d > 1 else "係数を確かめよう."), (num(F(K * L, d * b)), "$\\dfrac1s$ の不定積分は $\\log s$ である."), (Lg(K, F(L, d)) if L != d else Lg(3 * K, r), f"積分の範囲は ${d}$ から ${b}$ である."), (Lg(2 * K, r), "係数を確かめよう.")]
        f, F_, nm = f"{K}/x", f"\\dfrac{{{K}}}{{s}}", "電位"
        sol = f"{K}(\\log {b}-\\log {d})={ok[0]}" if d > 1 else ok[0]
    return mk("帯電した棒", LO, f"長さ ${L}$ の細い棒に, 電荷が一様に分布している. 棒の延長線上で, 端から距離 ${d}$ の点 P の{nm}は, P から距離 $s$ にある長さ $\\Delta s$ の部分による ${F_}\\Delta s$ を合計したものである(単位は省略する). P の{nm}を求めよ.", ok, bad, [f"P から棒までの距離 $s$ は, ${d}$ から ${b}$ まで変わる."],
              [f"$\\displaystyle\\int_{{{d}}}^{{{b}}}{F_}\\,ds={sol}$."], dict(f=f, a=d, b=b), area(f, d, b))


# ------------------------------------------------------------
# 数学IIIA 4章1節: モデル
# ------------------------------------------------------------
def g_sense(rng):
    b, n, a = rng.choice([2, 3, 10]), rng.choice([2, 3, 4, 5]), rng.choice([2, 3, 4, 5, 6, 10])
    s0 = rng.choice([1, 2, 5, 10])
    m = rng.choice([1, 2]) if n > 2 else 1
    if b ** n * s0 > 50000 or n % m:
        raise Retry
    v = F(a * n, m)
    bad = [(num(F(a * b ** n, b ** m)), "感覚は刺激に比例するのではない. $\\log$ に比例する."), (num(a * n * b), "$\\log b^n=n\\log b$ である."), (num(v + a), "刺激が同じ倍率になるごとに, 感覚は同じ量ずつ増える."), (num(v - a) if v > a else (num(v + 2 * a)), "刺激が同じ倍率になるごとに, 感覚は同じ量ずつ増える."), (num(a * n * m) if m > 1 else num(F(a * n, 2)), "計算を確かめよう."), (num(a + n), "計算を確かめよう.")]
    return mk("刺激と感覚", LO, f"刺激の強さ $s$ と感覚の大きさ $r$ の間に $\\dfrac{{dr}}{{ds}}=\\dfrac ks$ ($k$ は定数)が成り立つ. $s={s0}$ のとき $r=0$, $s={s0 * b ** m}$ のとき $r={a}$ である. $s={s0 * b ** n}$ のときの $r$ の値を求めよ.", num(v), bad, [f"変数分離形である. 解は $r=k\\log\\dfrac{{s}}{{{s0}}}$." if s0 > 1 else "変数分離形である. 解は $r=k\\log s$.", "$k$ の値そのものを求める必要はない."],
              [f"$k\\log {b ** m}={a}$" + (f" より $k\\log {b}={tex_fr(F(a, m))}$." if m > 1 else "."), f"$r=k\\log {b ** n}={n}k\\log {b}={tex_fr(v)}$."], dict(s0=s0, s1=s0 * b ** m, a=a, s2=s0 * b ** n), trace(f"{a}*log(x)/log({b ** m})", (1, b ** n), b ** m, note="横軸は s ÷ (r = 0 のときの s), 縦軸は r."))


def g_ad(rng):
    M, a, lam = rng.choice([50, 100, 200]), rng.choice([10, 20, 30, 40, 50]), rng.choice([F(1, 10), F(1, 5), F(3, 10), F(1, 20), F(2, 5)])
    b = F(a, M) + lam
    v = a / b
    if (v * 10).denominator != 1 or v >= M:
        raise Retry
    bad = [(dn(M), "売り上げが減る効果もあるので, 上限までは増えない."), (dn(a / lam), "広告の効果が, 売り上げとともに小さくなることも考えよう."), (dn(a), "右辺を $0$ とおいた方程式を解こう."), (dn(M - v), "右辺を $0$ とおいた方程式を解こう."), (dn(0), "広告を続けているので, $0$ にはならない."), (dn(v / 2), "計算を確かめよう.")]
    bad = [z for z in bad if (F(z[0][1]) * 100).denominator == 1]
    bt, lim = ("", f"{a}") if b == 1 else (dec(b), f"\\dfrac{{{a}}}{{{dec(b)}}}")
    return mk("広告と売り上げ", HI, f"広告を続けているときの商品の売り上げ $S$ が, 微分方程式 $\\dfrac{{dS}}{{dt}}={a}\\left(1-\\dfrac{{S}}{{{M}}}\\right)-{dec(lam)}S$ を満たす. 十分に時間がたつと, $S$ はどのような値に近づくか.", dn(v), bad, [f"右辺を整理すると ${a}-{bt}S$.", "近づいていく値では $\\dfrac{dS}{dt}=0$."],
              [f"$\\dfrac{{dS}}{{dt}}={a}-{bt}S$. 解は $S={lim}+Ce^{{-{bt}t}}$.", f"$t\\to\\infty$ のとき $S\\to{lim}{'' if b == 1 else '=' + dec(v)}$."], dict(a=a, b=b), field(f"{a}-{float(b)}*x", (0, 5 / float(b)), (0, 1.5 * float(v)), (0, float(v) / 5)))


def g_ads(rng):
    p, q = rng.choice([1, 2, 3, 4, 5, 6]), rng.choice([1, 2, 3, 4])
    n = p + q
    E = lambda c, k, s=1: (rf"\theta={tex_fr(c) if c != 1 else '1'}" + (r"\left(1-e^{" if c != 1 else "") + (f"-{co1(k)}t" if c != 1 else f"-e^{{-{co1(k)}t}}") + (r"}\right)" if c != 1 else ""), f"({F(c)})*(1-exp(-{k}*t))")    # noqa: E731
    c = F(p, n)
    bad = [(E(c, p), f"右辺を整理すると ${p}-{n}\\theta$ である."), (E(F(p, q), q), "$\\theta$ の項をまとめよう."), (E(F(1), n), "$t\\to\\infty$ のとき, くっつく速さとはなれる速さがつりあう."), (E(F(q, n), n), "$t\\to\\infty$ のときの値は, 右辺を $0$ とおいて求める."), (E(c, q), f"右辺を整理すると ${p}-{n}\\theta$ である."), ((rf"\theta={tex_fr(c)}\left(1+e^{{-{n}t}}\right)", f"({c})*(1+exp(-{n}*t))"), "$\\theta(0)=0$ を満たすかどうか確かめよう.")]
    return mk("表面への吸着", HI, f"固体の表面のうち, 気体の分子でおおわれた割合 $\\theta$ が $\\dfrac{{d\\theta}}{{dt}}={co1(p)}(1-\\theta)-{co1(q)}\\theta$, $\\theta(0)=0$ を満たす. $\\theta$ を求めよ.", E(c, n), bad, ["右辺を $\\theta$ について整理すると, 1階線形微分方程式になる.", f"$\\dfrac{{d\\theta}}{{dt}}={p}-{n}\\theta$."],
              [f"一般解は $\\theta={tex_fr(c)}+Ce^{{-{n}t}}$.", f"$\\theta(0)=0$ より $C=-{tex_fr(c)}$. ${E(c, n)[0]}$."], dict(p=p, q=q), field(f"{p}-{n}*x", (0, 4 / n), (0, 1.1), (0, 0)))


# ------------------------------------------------------------
# 数学IIIA 4章2節: フィン
# ------------------------------------------------------------
def g_fin(rng):
    m, y0 = rng.choice([1, 2, 3, 4, 5]), rng.choice([20, 30, 40, 50, 60, 80, 100])
    X = lambda s, v: ("y=" + s, v)                                                            # noqa: E731
    e = lambda c, k: f"{c}e^{{{co1(k)}x}}"                                                    # noqa: E731
    bad = [(X(e(y0, m), f"{y0}*exp({m}*x)"), "$x\\to\\infty$ のとき $0$ に近づくのは $e^{-mx}$ のほうである."), (X(rf"{y0}\cos {co1(m)}x", f"{y0}*cos({m}*x)"), "特性方程式は $\\lambda^2=m^2$ で, 解は実数である."), (X(e(y0, -m * m) if m > 1 else e(y0, -2), f"{y0}*exp(-{m * m if m > 1 else 2}*x)"), "特性方程式の解は, 係数の平方根である."), (X(rf"{tex_fr(F(y0, 2))}(e^{{{co1(m)}x}}+e^{{-{co1(m)}x}})", f"{y0}/2*(exp({m}*x)+exp(-{m}*x))"), "$x\\to\\infty$ での条件も確かめよう."), (X(rf"{y0}(1-e^{{-{co1(m)}x}})", f"{y0}*(1-exp(-{m}*x))"), "$y(0)$ の値を確かめよう.")]
    return mk("長いフィンの温度", LO, f"とても長い金属の棒の根元から距離 $x$ の位置での, 外気との温度の差 $y$ が $\\dfrac{{d^2y}}{{dx^2}}={co1(m * m)}y$ を満たす. $y(0)={y0}$ で, $x\\to\\infty$ のとき $y\\to 0$ である. $y$ を求めよ.", X(e(y0, -m), f"{y0}*exp(-{m}*x)"), bad, [f"特性方程式 $\\lambda^2-{m * m}=0$ の解は $\\lambda=\\pm {m}$.", "$x\\to\\infty$ のとき $0$ に近づかない項の係数は $0$ である."],
              [f"一般解は $y=C_1e^{{{co1(m)}x}}+C_2e^{{-{co1(m)}x}}$.", f"$x\\to\\infty$ のとき $y\\to 0$ より $C_1=0$. $y(0)=C_2={y0}$."], dict(m=m, y0=y0), trace(f"{y0}*exp(-{m}*x)", (0, 4 / m), 0.5 / m, note="横軸は根元からの距離, 縦軸は外気との温度の差."))


def g_bvp(rng):
    k = rng.choice(["lin", "exp", "ins"])
    if k == "lin":
        L, a, b = rng.choice([2, 4, 5, 10]), rng.choice([100, 90, 80, 60]), rng.choice([0, 10, 20, 30])
        s = F(a - b, L)
        if s.denominator != 1:
            raise Retry
        x0 = rng.choice([z for z in range(1, L)])
        v = a - s * x0
        bad = [(num(s * x0 + b), f"$x=0$ のとき ${a}$, $x={L}$ のとき ${b}$ である."), (num(F(a + b, 2)), "これは中央での温度である."), (num(s * x0), "$y(0)$ の値からの変化を考えよう."), (num(v + s), "1次式の傾きを確かめよう."), (num(v - s), "1次式の傾きを確かめよう.")]
        return mk("境界条件を満たす温度", HI, f"側面から熱が逃げない長さ ${L}$ の棒の, 定常状態での温度 $y(x)$ は $\\dfrac{{d^2y}}{{dx^2}}=0$ を満たす. $y(0)={a},\\ y({L})={b}$ のとき, $x={x0}$ での温度を求めよ.", num(v), bad, ["$\\dfrac{d^2y}{dx^2}=0$ の一般解は $y=C_1x+C_2$."],
                  [f"$y={a}-{co1(int(s))}x$.", f"$x={x0}$ のとき ${tex_fr(v)}$."], dict(q=0, a=a, b=b, L=L, x=x0), trace(f"{a}-{int(s)}*x", (0, L), 0.1 * L, note="横軸は位置, 縦軸は温度."))
    # y'' = y(または 4y), x = log r の点での条件
    r, m = rng.choice([2, 3]), 1
    c1, c2 = rng.choice([1, 2, 3, 4]), rng.choice([1, 2, 3, 4, 6, 9])
    Y = lambda p, q: (lin_tex([(F(p), "e^x"), (F(q), "e^{-x}")]), f"({F(p)})*exp(x)+({F(q)})*exp(-x)")     # noqa: E731
    if k == "exp":
        y0, y1 = c1 + c2, c1 * r + F(c2, r)
        st = f"$y(0)={y0},\\ y(\\log {r})={tex_fr(y1)}$"
        h = f"$e^{{\\log {r}}}={r},\\ e^{{-\\log {r}}}=\\dfrac1{r}$."
        so = f"$C_1+C_2={y0},\\ {r}C_1+\\dfrac{{1}}{{{r}}}C_2={tex_fr(y1)}$"
    else:
        c2 = c1 * r * r
        y0, y1 = c1 + c2, F(0)
        st = f"$y(0)={y0},\\ y'(\\log {r})=0$ (先端から熱が逃げない)"
        h = f"$y'=C_1e^x-C_2e^{{-x}}$ に $x=\\log {r}$ を代入すると ${r}C_1-\\dfrac1{r}C_2=0$."
        so = f"$C_1+C_2={y0},\\ C_2={r * r}C_1$"
    bad = [(Y(c2, c1), "$C_1$ と $C_2$ をとりちがえている."), (Y(0, y0), f"$x=\\log {r}$ での条件も使おう."), (Y(F(y0, 2), F(y0, 2)), f"$x=\\log {r}$ での条件も使おう."), (Y(c1 + 1, c2 - 1), "連立方程式の計算を確かめよう."), (Y(-c1, c2 + 2 * c1), "連立方程式の計算を確かめよう."), (Y(y0, 0), f"$x=\\log {r}$ での条件も使おう.")]
    return mk("境界条件を満たす温度", HI, f"冷却用の棒の, 外気との温度の差 $y(x)$ が $\\dfrac{{d^2y}}{{dx^2}}=y$ を満たす. {st} のとき, $y$ を求めよ.", Y(c1, c2), bad, ["一般解は $y=C_1e^x+C_2e^{-x}$.", h],
              [f"{so}.", f"これを解いて $C_1={c1},\\ C_2={c2}$."], dict(y0=y0, y1=y1, r=r, k=k), ode2("x", (0, 1.5), (0, 1.6 * max(y0, float(c1 * 4.5 + c2 / 4.5))), (0, y0, c1 - c2)))


# ------------------------------------------------------------
# 数学IIIB 2章2節: ラプラスの方程式
# ------------------------------------------------------------
def g_harm(rng):
    a, b = rng.choice([1, 2, 3]), rng.choice([2, 3, 4])
    G = [(f"{co1(a)}x^2-{co1(a)}y^2", f"{a}*x**2-{a}*y**2"), (f"{co1(a)}xy+{b}x", f"{a}*x*y+{b}*x"), ("x^3-3xy^2", "x**3-3*x*y**2"), ("3x^2y-y^3", "3*x**2*y-y**3"), (f"e^{{{co1(a)}x}}\\sin {co1(a)}y", f"exp({a}*x)*sin({a}*y)"), (f"e^{{-{co1(b)}y}}\\cos {b}x", f"exp(-{b}*y)*cos({b}*x)"), ("\\log(x^2+y^2)", "log(x**2+y**2)"), ("\\dfrac{x}{x^2+y^2}", "x/(x**2+y**2)")]
    B = [(f"{co1(a)}x^2+{co1(a)}y^2", f"{a}*x**2+{a}*y**2"), ("x^2-2y^2", "x**2-2*y**2"), ("x^3-xy^2", "x**3-x*y**2"), ("x^2y", "x**2*y"), (f"\\sin x\\cos {b}y", f"sin(x)*cos({b}*y)"), (f"e^{{x}}\\sin {b}y", f"exp(x)*sin({b}*y)"), ("e^{x+y}", "exp(x+y)"), ("\\sqrt{x^2+y^2}", "sqrt(x**2+y**2)"), ("x^2y^2", "x**2*y**2")]
    W = ["2つの第2次偏導関数の和が $0$ にならない.", "$T_{xx}+T_{yy}$ を計算して確かめよう.", "$T_{xx}$ と $T_{yy}$ が打ち消しあわない."]
    ok = rng.choice(G)
    bd = rng.sample(B, 5)
    T = lambda z: ("T=" + z[0], z[1])                                                         # noqa: E731
    rat = any(s in ok[1] for s in ("log", "/"))
    return mk("調和関数", LO, "熱源のない薄い板の定常状態での温度 $T(x,\\ y)$ は, ラプラスの方程式 $\\dfrac{\\partial^2T}{\\partial x^2}+\\dfrac{\\partial^2T}{\\partial y^2}=0$ を満たす. 温度として適するものを選べ.", T(ok), [(T(z), W[i % 3]) for i, z in enumerate(bd)], ["それぞれの関数について $T_{xx}$ と $T_{yy}$ を求める."],
              [f"${ok[0]}$ では $T_{{xx}}=-T_{{yy}}$ となり, 和が $0$ になる."], dict(f=ok[1]), dict(kind="surf", e=ok[1].replace("-y**3", "-(y**3)"), x=[0.4, 2.0] if rat else [-1.2, 1.2], y=[0.4, 2.0] if rat else [-1.2, 1.2], z=[-1.0, 2.2] if rat else [-4.0, 4.0], P=[1.0, 1.0] if rat else [0.5, 0.5], names=["x", "y", "T"]))


def g_pipe(rng):
    b, n = rng.choice([2, 3, 4]), rng.choice([2, 3, 4])
    j = rng.choice(range(1, n))
    r1 = rng.choice([1, 1, 2, 5])
    T1, d = rng.choice([100, 120, 150, 200, 80]), rng.choice([10, 15, 20, 30])
    T2 = T1 - n * d
    if b ** n * r1 > 300 or T2 < 0:
        raise Retry
    v = T1 - j * d
    r, r2 = r1 * b ** j, r1 * b ** n
    bad = [(num(T1 - F(n * d * (r - r1), r2 - r1)), "$r$ の1次式ではない. $\\log r$ の1次式である."), (num(T2 + j * d), "内側の温度と外側の温度をとりちがえている."), (num(F(T1 + T2, 2)), "$\\log r$ の値の比で考えよう."), (num(v + d), "$\\log$ の値を確かめよう."), (num(v - d), "$\\log$ の値を確かめよう."), (num(v + F(d, 2)), "計算を確かめよう.")]
    return mk("管の壁の温度", HI, f"内側の半径 ${r1}$ cm, 外側の半径 ${r2}$ cm の管の壁の温度は, 中心からの距離を $r$ (cm)として $T=A\\log r+B$ ($A,\\ B$ は定数)と表される. 内側の表面が ${T1}$ ℃, 外側の表面が ${T2}$ ℃ のとき, $r={r}$ での温度を求めよ.", (num(v)[0] + r"\ \text{℃}", num(v)[1]), [((z[0] + r"\ \text{℃}", z[1]), w) for z, w in bad], ["2つの条件の差をとると $A\\log\\dfrac{r_2}{r_1}=T_2-T_1$.", f"$\\log {b ** n}={n}\\log {b}$."],
              [f"$A\\log\\dfrac{{{r2}}}{{{r1}}}={T2 - T1}$ より $A\\log {b}={-d}$." if r1 > 1 else f"$A\\log {r2}={T2 - T1}$ より $A\\log {b}={-d}$.", f"$r={r}$ では ${T1}+A\\log {b ** j}={T1}-{'' if j == 1 else str(j) + chr(92) + 'cdot '}{d}={v}$ (℃)."], dict(r1=r1, r2=r2, T1=T1, T2=T2, r=r), trace(f"{T1}-{d}*log(x/{r1})/log({b})", (r1, r2), r1 + 0.1 * (r2 - r1), note="横軸は中心からの距離 r, 縦軸は温度."))


# ------------------------------------------------------------
# 数学IV 3章2節: 円管, 円板
# ------------------------------------------------------------
def g_flow(rng):
    a, n, c = rng.choice([1, 2, 3]), rng.choice([2, 2, 4, 1]), rng.choice([1, 2, 3, 4, 6])
    U = c * a ** n
    q = rng.choice(["流量", "平均の速さ"])
    Q = F(2 * U * a * a * n, 2 * (n + 2))
    pw = "r" if n == 1 else f"r^{n}"
    u = f"{U}-{co1(c)}{pw}"
    if q == "流量":
        ok = pit(Q)
        bad = [(pit(F(2 * U * n * a, n + 1)), "極座標では $dxdy$ が $r\\,drd\\theta$ になる."), (pit(Q / 2), "$\\theta$ の範囲は $0\\leqq\\theta\\leqq 2\\pi$ である."), (pit(U * a * a), "速さは一定ではない."), (pit(2 * Q), "$r$ についての積分を確かめよう."), (pit(Q / (a * a) if a > 1 else Q * 3), "これは平均の速さに $\\pi$ をかけた値である." if a > 1 else "$r$ についての積分を確かめよう.")]
        st = "1秒間に管を通る水の体積(流量) $\\displaystyle\\iint_Du\\,dxdy$"
    else:
        ok = num(Q / (a * a))
        bad = [(num(F(U * n, n + 1)), "半径の方向だけの平均ではなく, 断面全体での平均を求める."), (num(F(U, 2) if n != 2 else F(U, 3)), "流量を断面積で割ろう."), (num(Q), "断面積で割るのを忘れている." if a > 1 else "流量を $\\pi a^2$ で割ろう."), (num(U), "これは中心での速さである."), (num(Q / (a * a) / 2), "$\\theta$ の範囲は $0\\leqq\\theta\\leqq 2\\pi$ である."), (pit(Q), "これは流量である.")]
        st = "平均の速さ $\\dfrac{1}{\\pi a^2}\\displaystyle\\iint_Du\\,dxdy$ ($a$ は管の半径)"
    return mk("円管の流量", HI, f"半径 ${a}$ の円管の中を水が流れている. 中心からの距離が $r$ の点での速さが $u={u}$ であるとき, 管の断面 $D$ について, {st} を求めよ(単位は省略する).", ok, bad, [f"極座標で $\\displaystyle\\iint_Du\\,dxdy=\\int_0^{{2\\pi}}\\left\\{{\\int_0^{{{a}}}({u})\\,r\\,dr\\right\\}}d\\theta$."],
              [f"流量は $2\\pi\\displaystyle\\int_0^{{{a}}}({lin_tex([(U, 'r'), (-c, f'r^{n + 1}')])})\\,dr={pit(Q)[0]}$."] + ([] if q == "流量" else [f"断面積 ${pit(a * a)[0]}$ で割って ${ok[0]}$."]), dict(a=a, U=U, c=c, n=n), trace(f"{U}-{c}*Abs(x)**{n}", (-a, a), a / 4, note="横軸は中心からの位置, 縦軸は速さ. 壁では 0 になる."))


def g_disk(rng):
    a, h, c = rng.choice([(3, 4, 5), (4, 3, 5), (6, 8, 10), (8, 6, 10), (5, 12, 13), (12, 5, 13), (8, 15, 17), (15, 8, 17), (1, 0, 0)])
    if c == 0:
        a = rng.choice([1, 2, 3, 4])
        h, K = 1, rng.choice([1, 2, 3, 4])
        ok = (rf"{co1(2 * K)}\pi(\sqrt{{{a * a + 1}}}-1)", f"{2 * K}*pi*(sqrt({a * a + 1})-1)")
        bad = [((rf"{co1(2 * K)}\pi\sqrt{{{a * a + 1}}}", f"{2 * K}*pi*sqrt({a * a + 1})"), "下端 $r=0$ での値を引こう."), ((rf"{co1(K)}\pi(\sqrt{{{a * a + 1}}}-1)", f"{K}*pi*(sqrt({a * a + 1})-1)"), "$\\displaystyle\\int\\dfrac{r}{\\sqrt{r^2+h^2}}\\,dr=\\sqrt{r^2+h^2}$ である."), ((rf"{co1(K)}\pi\log {a * a + 1}", f"{K}*pi*log({a * a + 1})"), "$\\sqrt{\\ }$ があるので, $\\log$ にはならない."), (pit(2 * K * a), "$\\sqrt{r^2+1}$ を $r+1$ のようにしてはいけない.")]
    else:
        K = rng.choice([1, 2, 3, 5])
        ok = pit(2 * K * (c - h))
        bad = [(pit(2 * K * c), "下端 $r=0$ での値を引こう."), (pit(K * (c - h)), "$\\displaystyle\\int\\dfrac{r}{\\sqrt{r^2+h^2}}\\,dr=\\sqrt{r^2+h^2}$ である."), (pit(2 * K * a), "$\\sqrt{a^2+h^2}$ は $a+h$ ではない."), (num(2 * K * (c - h)), "$\\theta$ についての積分で $2\\pi$ が出る."), (pit(4 * K * (c - h)), "係数を確かめよう.")]
    return mk("帯電した円板の電位", HI, f"電荷が一様に分布した半径 ${a}$ の円板 $D:x^2+y^2\\leqq {a * a}$ の中心の真上, 高さ ${h}$ の点の電位 $V=\\displaystyle\\iint_D\\dfrac{{{K}}}{{\\sqrt{{x^2+y^2+{h * h}}}}}\\,dxdy$ を求めよ(単位は省略する).", ok, bad, [f"極座標で $V=2\\pi\\displaystyle\\int_0^{{{a}}}\\dfrac{{{co1(K)}r}}{{\\sqrt{{r^2+{h * h}}}}}\\,dr$."],
              [f"$V={co1(2 * K)}\\pi\\Bigl[\\sqrt{{r^2+{h * h}}}\\Bigr]_0^{{{a}}}={ok[0]}$."], dict(a=a, h=h, K=K), trace(f"{K}*x/sqrt(x**2+{h * h})", (0, a), a / 3, note="横軸は r. この曲線と横軸の間の面積に 2π をかけた値が V である."))


def g_dmean(rng):
    a, n, c = rng.choice([1, 2, 3, 4, 5, 6]), rng.choice([1, 2, 3, 4]), rng.choice([1, 2, 3, 5, 10])
    b = rng.choice([0, 10, 20, 30])
    v = b + F(2 * c * a ** n, n + 2)
    pw = "r" if n == 1 else f"r^{n}"
    t = (f"{b}+" if b else "") + f"{co1(c)}{pw}"
    bad = [(num(b + F(c * a ** n, n + 1)), "半径の方向だけの平均ではなく, 円板全体での平均を求める."), (num(b + F(c * a ** n, n + 2)), "$\\theta$ についての積分で $2\\pi$ が出る."), (num(b + F(c * a ** n, 2)), "中心と端の値の平均ではない."), (num(b + F(2 * c * a ** (n + 2), n + 2)) if a > 1 else num(b + 2 * c), "面積で割るのを忘れている." if a > 1 else "計算を確かめよう."), (num(b + c * a ** n), "これは端での値である.")]
    return mk("円板の上の平均", LO, f"半径 ${a}$ の円板 $D$ で, 中心からの距離が $r$ の点の温度が $T={t}$ (℃)であるとき, 円板全体の温度の平均 $\\displaystyle\\dfrac{{1}}{{S}}\\iint_DT\\,dxdy$ ($S$ は $D$ の面積)を求めよ.", (num(v)[0] + r"\ \text{℃}", num(v)[1]), [((z[0] + r"\ \text{℃}", z[1]), w) for z, w in bad], ["極座標を用いる. $dxdy$ は $r\\,drd\\theta$ になる.", f"$S={pit(a * a)[0]}$."],
              [f"$\\displaystyle\\iint_DT\\,dxdy=2\\pi\\int_0^{{{a}}}{f"({t})" if b else co1(c) + pw + chr(92) + "cdot "}{"" if not b else chr(92) + ","}r\\,dr={pit(v * a * a)[0]}$.", f"${pit(a * a)[0]}$ で割って ${tex_fr(v)}$ (℃)."], dict(a=a, b=b, c=c, n=n), trace(f"{b}+{c}*Abs(x)**{n}", (-a, a), a / 2, note="横軸は中心からの位置, 縦軸は温度. 外側ほど面積が広いので, 平均は端の値に近い."))


# ------------------------------------------------------------
# 発展の追加
# ------------------------------------------------------------
def g_sym(rng):
    k = rng.choice(["root", "exp", "trig", "log", "pow"])
    if k == "trig":
        n, (s, c) = rng.choice([1, 2, 3, 4, 5]), rng.choice([("sin", "cos"), ("cos", "sin")])
        p = "" if n == 1 else f"^{n}"
        T = lambda f: rf"\{f}{p} x"                                                           # noqa: E731
        a, b, ok = "0", r"\frac\pi2", pit(F(1, 4))
        I = rf"\dfrac{{{T(s)}}}{{{T('sin')}+{T('cos')}}}"                                     # noqa: E741
        e = f"{s}(x)**{n}/(sin(x)**{n}+cos(x)**{n})"
        A, B, u = 0.0, 1.5707963267948966, r"\dfrac\pi2-x"
        bad = [(pit(F(1, 2)), "2つの積分の和が $\\dfrac\\pi2$ である. 求める値はその半分."), (num(1), "2つの積分の和は, $1$ の定積分である."), (num(F(1, 2)), "$1$ の定積分は, 区間の長さ $\\dfrac\\pi2$ である."), (pit(F(1, 8)), "計算を確かめよう."), (pit(1), "区間の長さを確かめよう.")]
        L = pit(F(1, 2))[0]
    else:
        p, q = (0, rng.choice([1, 2, 3, 4, 5, 6])) if k != "log" else rng.choice([(1, 2), (1, 3), (2, 4), (1, 5), (2, 5), (3, 6)])
        s = p + q
        m = rng.choice([2, 3, 4])
        f = {"root": (r"\sqrt x", rf"\sqrt{{{s}-x}}", "sqrt(x)", f"sqrt({s}-x)"), "exp": ("e^x", f"e^{{{s}-x}}", "exp(x)", f"exp({s}-x)"), "log": (rf"\log(x+1)", rf"\log({s + 1}-x)", "log(x+1)", f"log({s + 1}-x)"), "pow": (f"x^{m}", f"({s}-x)^{m}", f"x**{m}", f"({s}-x)**{m}")}[k]
        a, b, ok = str(p), str(q), num(F(q - p, 2))
        I = rf"\dfrac{{{f[0]}}}{{{f[0]}+{f[1]}}}"                                             # noqa: E741
        e = f"{f[2]}/({f[2]}+{f[3]})"
        A, B, u = float(p), float(q), f"{s}-x"
        bad = [(num(q - p), "2つの積分の和が, 区間の長さになる. 求める値はその半分."), (num(F(s, 2)) if p else num(F(q * q, 2)), "$1$ の定積分は, 区間の長さ $b-a$ である."), (num(F(q - p, 4)), "計算を確かめよう."), (num(F(1, 2)), "区間の長さもかかる."), (num(1), "2つの積分の和は, $1$ の定積分である."), (num(0), "被積分関数は正である.")]
        L = str(q - p)
    return mk("対称性を使う定積分", AD, f"定積分 $\\displaystyle I=\\int_{{{a}}}^{{{b}}}{I}\\,dx$ の値を求めよ.", ok, bad, [f"$t={u}$ とおきかえると, 分母は変わらず, 分子がもう一方の項になる.", "もとの積分と, おきかえた積分をたす."],
              [f"$t={u}$ とおくと, $I$ は分子をもう一方の項に変えた積分に等しい.", f"2つをたすと $2I=\\displaystyle\\int_{{{a}}}^{{{b}}}1\\,dx={L}$. よって $I={ok[0]}$."], dict(f=e, a=A, b=B), area(e, A, B))


def g_inv(rng):
    p, q, r = rng.choice([1, 1, 2]), rng.choice([1, 2, 3, 4]), rng.choice([0, 0, 1, 2])
    k = rng.choice([3, 3, 5])
    b = rng.choice([1, 2]) if k == 3 else 1
    f = lambda x: p * x ** k + q * x + r                                                      # noqa: E731
    d, c = f(b), f(0)
    A = F(p * b ** (k + 1), k + 1) + F(q * b * b, 2) + r * b
    v = b * d - A
    tx = lin_tex([(p, f"x^{k}"), (q, "x")], r)
    bad = [(num(A), "これは $\\displaystyle\\int_0^{%d}f(x)\\,dx$ の値である." % b), (num(b * d + A), "長方形の面積から, $f$ の積分を引く."), (num(F(b * (c + d), 2)), "$y=g(x)$ は直線ではない."), (num(v + b), "図をかいて, 面積の関係を確かめよう."), (num(b * d), "$f$ の積分を引くのを忘れている."), (num(F(1, 1) / A if A != 1 else 3), "逆関数は逆数ではない.")]
    return mk("逆関数の定積分", AD, f"関数 $f(x)={tx}$ の逆関数を $g(x)$ とする. $\\displaystyle\\int_{{{c}}}^{{{d}}}g(x)\\,dx$ の値を求めよ.", num(v), bad, [f"$g(x)$ の式は求めなくてよい. $f(0)={c},\\ f({b})={d}$.", "$x=f(t)$ とおく. または, $y=f(x)$ のグラフと $y$ 軸の間の面積と考える."],
              [f"$x=f(t)$ とおくと $\\displaystyle\\int_{{{c}}}^{{{d}}}g(x)\\,dx=\\int_0^{{{b}}}t\\,f'(t)\\,dt=\\Bigl[t\\,f(t)\\Bigr]_0^{{{b}}}-\\int_0^{{{b}}}f(t)\\,dt$.", f"$={b * d}-{tex_fr(A)}={tex_fr(v)}$."], dict(p=p, q=q, r=r, k=k, c=c, d=d, b=b), area(f"{p}*x**{k}+{q}*x+{r}", 0, b) | dict(note=f"y = f(x) のグラフ. 横 {b}, 縦 {d} の長方形から, この面積を引いた部分が求める値である."))


def g_feq(rng):
    k, c, m = rng.choice(["add", "mul", "exp", "shift"]), rng.choice([1, 2, 3, 4, -1, -2]), rng.choice([1, 2, 4, 6, 3])
    Y = lambda t, v: ("f(x)=" + t, v)                                                         # noqa: E731
    if k == "add":
        eq = f"f(x+y)=f(x)+f(y)+{co1(m)}xy"
        ok = Y(lin_tex([(F(m, 2), "x^2"), (c, "x")]), f"({F(m, 2)})*x**2+({c})*x")
        bad = [(Y(lin_tex([(m, "x^2"), (c, "x")]), f"{m}*x**2+({c})*x"), f"$f'(x)={lin_tex([(m, 'x')], c)}$ を積分しよう."), (Y(lin_tex([(c, "x")]), f"({c})*x"), "$xy$ の項から, $f'(x)$ に $x$ の項が出る."), (Y(lin_tex([(F(m, 2), "x^2"), (c, "x")], 1), f"({F(m, 2)})*x**2+({c})*x+1"), "$x=y=0$ とおくと $f(0)=0$ である."), (Y(lin_tex([(m, "x")], c), f"{m}*x+({c})"), "これは $f'(x)$ である.")]
        df, f0 = lin_tex([(m, "x")], c), 0
    elif k == "mul":
        eq = "f(x+y)=f(x)f(y)"
        ok = Y(f"e^{{{co1(c)}x}}", f"exp({c}*x)")
        bad = [(Y(f"{co1(c)}e^x" if c != 1 else "e^x+1", f"({c})*exp(x)" if c != 1 else "exp(x)+1"), "$f(0)$ の値を確かめよう."), (Y(lin_tex([(c, "x")], 1), f"({c})*x+1"), "$f(x+y)=f(x)f(y)$ を満たすかどうか確かめよう."), (Y(f"e^{{{co1(c)}x}}-1", f"exp({c}*x)-1"), "$f(0)=1$ である."), (Y(f"e^{{{co1(-c)}x}}", f"exp({-c}*x)"), "$f'(x)=f'(0)f(x)$ となる."), (Y(f"e^{{{co1(2 * c)}x}}", f"exp({2 * c}*x)"), "$f'(0)$ の値を確かめよう.")]
        df, f0 = f"{co1(c)}f(x)", 1
    elif k == "exp":
        eq = "f(x+y)=e^yf(x)+e^xf(y)"
        ok = Y(f"{co1(c)}xe^x", f"({c})*x*exp(x)")
        bad = [(Y(f"{co1(c)}e^x", f"({c})*exp(x)"), "$x=y=0$ とおくと $f(0)=0$ である."), (Y(f"{co1(c)}xe^{{2x}}", f"({c})*x*exp(2*x)"), "1階線形微分方程式を解こう."), (Y(f"{co1(c)}(e^x-1)", f"({c})*(exp(x)-1)"), f"$f'(x)=f(x)+{co1(c)}e^x$ を満たすかどうか確かめよう." if c > 0 else f"$f'(x)=f(x)-{co1(-c)}e^x$ を満たすかどうか確かめよう."), (Y(f"{co1(c)}x", f"({c})*x"), "もとの等式を満たすかどうか確かめよう.")]
        df, f0 = f"f(x){'+' if c > 0 else '-'}{co1(abs(c))}e^x", 0
    else:
        a = rng.choice([1, 2, 3])
        eq = f"f(x+y)=f(x)+f(y)+{a}f(x)f(y)" if a > 1 else "f(x+y)=f(x)+f(y)+f(x)f(y)"
        w = a * c
        fr = lambda z: "" if z == 1 else tex_fr(F(1, a))                                      # noqa: E731
        ok = Y(f"{fr(a)}(e^{{{co1(w)}x}}-1)" if a > 1 else f"e^{{{co1(w)}x}}-1", f"(exp({w}*x)-1)/{a}")
        bad = [(Y(f"e^{{{co1(w)}x}}", f"exp({w}*x)"), "$x=y=0$ とおくと $f(0)=0$ である(%s)." % "$f'(0)\\neq 0$ に注意"), (Y(lin_tex([(c, "x")]), f"({c})*x"), "$f(x)f(y)$ の項も考えよう."), (Y(f"{fr(a)}(e^{{{co1(w)}x}}+1)" if a > 1 else f"e^{{{co1(w)}x}}+1", f"(exp({w}*x)+1)/{a}"), "$f(0)=0$ となるように定数を決めよう."), (Y(f"{co1(c)}(e^x-1)" if c != 1 else "e^{2x}-1", f"({c})*(exp(x)-1)" if c != 1 else "exp(2*x)-1"), "$f'(x)$ を $f(x)$ の式で表して解こう.")]
        df, f0 = f"{c}\\{{1+{co1(a)}f(x)\\}}" if abs(c) != 1 else ("" if c > 0 else "-") + f"\\{{1+{co1(a)}f(x)\\}}", 0
    ex = ok[1]
    return mk("関数方程式", AD, f"すべての実数 $x,\\ y$ について ${eq}$ を満たす微分可能な関数 $f(x)$ があり, $f'(0)={c}$ である. $f(x)$ を求めよ.", ok, bad, [f"まず $x=y=0$ とおいて $f(0)={f0}$." + (" ($f'(0)\\neq 0$ なので, $f(x)$ がつねに $0$ になることはない)" if k in ("mul",) else ""), "$y$ を $h$ にかえて, 導関数の定義 $f'(x)=\\displaystyle\\lim_{h\\to 0}\\dfrac{f(x+h)-f(x)}{h}$ を使う."],
              [f"導関数の定義から $f'(x)={df}$.", f"$f(0)={f0}$ のもとで解いて ${ok[0]}$."], dict(k=k, c=c, eq=eq), trace(ex.replace("**2", "**2"), (-1.5, 1.5), 0.5, note="求めた関数のグラフ. x = 0 での値と接線の傾きを確かめよう."))


def _reg(*a):
    return [ProblemType(*z) for z in a]


REGISTRY_Y1 = _reg(("ay_power", "取り出せる電力の最大", HI, g_power), ("ay_ring", "電場が最も強い点", HI, g_ringmax), ("ay_insul", "保温材の厚さ", HI, g_insul))
REGISTRY_Y2 = _reg(("ay_rod", "帯電した棒", LO, g_rod), ("ay_rms", "交流の実効値", HI, g_rms), ("ay_factor", "交流の電力の平均", HI, g_factor))
REGISTRY_Y3 = _reg(("ay_sense", "刺激と感覚", LO, g_sense), ("ay_ad", "広告と売り上げ", HI, g_ad), ("ay_ads", "表面への吸着", HI, g_ads))
REGISTRY_Y4 = _reg(("ay_fin", "長いフィンの温度", LO, g_fin), ("ay_bvp", "境界条件を満たす温度", HI, g_bvp))
REGISTRY_Y5 = _reg(("ay_harm", "調和関数", LO, g_harm), ("ay_pipe", "管の壁の温度", HI, g_pipe))
REGISTRY_Y6 = _reg(("ay_dmean", "円板の上の平均", LO, g_dmean), ("ay_flow", "円管の流量", HI, g_flow), ("ay_disk", "帯電した円板の電位", HI, g_disk))
EXTRA_INT = _reg(("av_sym", "対称性を使う定積分", AD, g_sym), ("av_inv", "逆関数の定積分", AD, g_inv))
EXTRA_ODE = _reg(("av_feq", "関数方程式", AD, g_feq))


def tab_maxmin():
    render("ay1", REGISTRY_Y1, "演習 — 応用(電気と熱の最大・最小)", IIA)


def tab_mean():
    render("ay2", REGISTRY_Y2, "演習 — 応用(交流と帯電した棒)", IIA)


def tab_models():
    render("ay3", REGISTRY_Y3, "演習 — 応用(いろいろなモデル)", IIIA)


def tab_fin():
    render("ay4", REGISTRY_Y4, "演習 — 応用(フィンの温度)", IIIA)


def tab_laplace():
    render("ay5", REGISTRY_Y5, "演習 — 応用(ラプラスの方程式)", IIIB)


def tab_pipe():
    render("ay6", REGISTRY_Y6, "演習 — 応用(円管の流れと帯電した円板)", IV)
