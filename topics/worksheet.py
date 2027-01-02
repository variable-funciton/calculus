"""ダウンロード用の演習ページ(HTML 1ファイル)。答え合わせ・ヒント・動かせるグラフつき。印刷するとプリントになる。

グラフの種類(Problem.graph の kind)。note: 図の説明(trace, concave, area, between, impr, taylor, ode, ode2, surf, region などで使える)。式は Python と JavaScript の両方で読める書き方(x**2, sqrt(x), Abs(x) など)にする。
  near   : x → a の極限。a からの距離 h を動かす(e, a, side, w: 図の半分の幅, eps: これより近くは桁落ちするので計算しない)
  far    : x → ±∞ の極限。図の端を動かす(e, sign, M: 端の最大。e^x など大きくなりすぎる式で小さくする, inf: 発散するとき True)
  trace  : グラフの上の点を動かす(fs=[[式, TeX], ...], x=[左, 右], t=最初の値。choose: 関数を切りかえる, sym: −x の点も出す,
           overlay: 全部重ねる(names: 2つの線の名前), dom: 定義域, y: 縦の範囲)
  params : 曲線の定数を動かす(curve, params, view。base: 目標の曲線, target: 目標の点, curve2 と at: x = at から右は curve2)
  secant : 2点を通る直線を接線に近づける(e, a, h, slope: 微分係数。m, n, r: {f(a+mh)-f(a-nh)}/(rh) を調べるとき)
  deriv  : 接点を動かし, 接線の傾きと導関数のグラフを比べる(e, d, x, t, y: 縦の範囲, var: 横軸の文字)
  concave: 接点を動かし, 曲線の凹凸(緑: 下に凸, 青: 上に凸)と接線を見る(e, x, t。導関数は数値微分)
  pcurve : 媒介変数表示の曲線の上の点と接線を動かす(fx, fy: t の式, t=[左, 右], t0, vec: 速度ベクトルをかく)
  area   : a から動く点 t までの定積分(e, a, b, x, area: 面積の値も出す, note: 説明)。曲線の上側は緑, 下側は赤
  riemann: 長方形の面積の和。分ける数を動かす(e, a, b, n: 最初の数, r: 高さをとる点。1 は右端, 0 は左端)
  between: 2曲線の間の面積を左からためる(e, e2, a, b, x)
  polyline: 曲線を折れ線で近づけて長さを調べる(e, a, b, n: 最初の線分の数)
  revolve: x 軸のまわりの回転体を横から見た図。切る位置を動かす(e, a, b, e2: 内側の曲線)
  polar  : 極方程式 r = f(t) の曲線。角を動かして面積と長さをためる(e: t の式, a, b)
  ppoint : 極座標の点。r と θ を動かして目標の点に合わせる(r, th)
  impr   : 広義積分。端を ∞ や定義されない点に近づける(e, F: 不定積分, side: inf / a / b, a, b, view, sym: 左右対称に広げる, note: 説明)
  taylor : 関数と, n 次までの近似式(e, c: 係数の列, a, x, R: 収束する範囲)
  seq    : 数列の点と, 級数の部分和(e: n の式, sum: 部分和もかく, L: 極限値, N: 項の数の最大)
  cobweb : 漸化式 a_(n+1) = f(a_n) の数列を, y = f(x) と y = x の間の線で表す(e: f の式, a: 初項, x: 図の範囲(縦も同じ), r: 初項のスライダーの範囲, n: 最初の項の数)
  cpow   : 複素数の累乗を複素数平面にかく(r: 絶対値, th: 角, n: 何乗まで)
  ode    : 方向の場と, 点を通る解曲線(e: dx/dt を表す t, x の式, t, x: 図の範囲, P: 最初の点)
  ode2   : 2階微分方程式の解(fx = "y", fy: d²x/dt² を表す t, x, y の式。y は dx/dt), 連立微分方程式の解(sys: True)
           (t, x: 図の範囲, P=[t0, x0, y0], goal: 境界条件の点)
  surf   : 回転できる曲面と, 点での2方向の傾き(e: x, y の式, x, y, z: 範囲, P: 最初の点, plane: 接平面をかく, names: 変数の名前, rot: 最初に見る向き)
  ray    : 原点への近づき方と値(e: x, y の式)
  level2 : 方程式 e(x, y, k) = 0 の曲線(k: 動かす定数(name, min, max, init), base: 条件の曲線, family: うすくかく k の値, P: 接線をかく点, view, note, free: 縦と横の目盛りを別にする)
  region : 積分領域 a ≦ x ≦ b, lo ≦ y ≦ hi と, 縦・横に切る線(lo, hi: x の式。swap: x と y を入れかえた領域で, lo, hi は y の式。f: 積分する関数, G: 重心)
  map    : (u, v) の長方形の網目を (x, y) 平面にうつした図と面積の比(fx, fy: u, v の式, u, v: 範囲, names: 変数の名前)
  mean   : 定積分に関する平均値の定理の c をさがす(e, a, b)
  mvt    : 接点を動かして, 直線 AB に平行な接線をさがす(e, a, b, x)
  inverse: もとの関数と逆関数の接線を並べて動かす(e, d, t: もとのグラフの点の x 座標, r: 図の半分の幅, dom: もとの関数の定義域)
  tangent: 接線を動かす(e, d, t, x。normal: 法線もかく, P: 通ってほしい点, goal: めざす傾き)
  level  : 直線 y = k を動かして共有点を数える(e, x, lo, hi)
  bisect : 二分法(e, a, b)
  newton : ニュートン法(e, d, x0, x)
  circle : 単位円の角を動かす(angles=[[名前, 最初の値], ...], combos=[[名前, 係数], ...])
"""
import html
import json
import re
from pathlib import Path

LABELS = ["(1)", "(2)", "(3)", "(4)"]
KATEX = "https://cdn.jsdelivr.net/npm/katex@0.16.11/dist"


def para(s):
    """Markdown の文(数式は $..$, $$..$$)→ HTML の段落"""
    s = re.sub(r"\s*(\$\$.+?\$\$)[ \t]*\n?", r"\n\n\1\n\n", s, flags=re.S).replace("**", "")
    return "".join(f"<p>{html.escape(x.strip())}</p>" for x in re.split(r"\n{2,}", s) if x.strip())


def _question(i, p):
    ok = [c.correct for c in p.choices].index(True)
    buttons = "".join(f'<button type="button" class="ch" data-k="{k}" aria-pressed="false">{LABELS[k]}&ensp;${html.escape(c.tex)}$</button>'
                      for k, c in enumerate(p.choices))
    whys = "".join(f'<div class="why" data-k="{k}" hidden>{para("不正解. " + c.why)}</div>' for k, c in enumerate(p.choices) if not c.correct)
    hints = "".join(f'<div class="hint" hidden>{para(f"ヒント{j}: {h}")}</div>' for j, h in enumerate(p.hints, 1))
    graph = (f'<details class="graph"><summary>グラフを動かして確かめる</summary><div class="g" data-i="{i - 1}"></div></details>'
             if p.graph else "")
    return f"""<section class="q" data-ok="{ok}">
<h2><span class="n">{i}</span>{html.escape(p.title)}<small>{p.level}</small></h2>
{para(p.statement)}
<div class="chs">{buttons}</div>
<div class="right" hidden><p>正解!</p></div>{whys}{hints}
<div class="tools">{'<button type="button" class="hb">ヒントを見る</button>' if p.hints else ''}<button type="button" class="sb">解答を見る</button></div>
<div class="sol" hidden><p>答: {LABELS[ok]} ${html.escape(p.choices[ok].tex)}$</p>{''.join(para(s) for s in p.solution)}</div>
{graph}<div class="space"></div>
</section>"""


def _answer(i, p):
    ok = [c.correct for c in p.choices].index(True)
    return (f'<div class="a"><p><span class="n">{i}</span>答: {LABELS[ok]} ${html.escape(p.choices[ok].tex)}$</p>'
            + "".join(para(s) for s in p.solution) + "</div>")


def worksheet_html(problems, title, seed, course):
    here = Path(__file__).with_name("worksheet_assets")
    data = json.dumps([p.graph for p in problems], ensure_ascii=False).replace("<", "\\u003c")
    return f"""<!doctype html>
<html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(f'{course.name} {title} 演習 {seed}')}</title>
<link rel="stylesheet" href="{KATEX}/katex.min.css">
<style>
{(here / 'worksheet.css').read_text(encoding='utf-8')}</style></head><body>
<header><h1>{html.escape(f'{course.name} {title} 演習')}</h1>
<p class="meta">セット番号 {seed}<span class="name">{course.grade}年　　　科　　　番　氏名　　　　　　　　　　　</span></p>
<div class="bar"><span id="score">答えを選ぶと, すぐに正誤がわかります.</span><button type="button" id="print">印刷する</button></div>
<p class="net">このページの数式を正しく表示するには, インターネット接続が必要です. グラフと答え合わせは, 接続がなくても使えます.</p>
<p id="offline" hidden>数式を表示できませんでした. インターネットにつないで, 開きなおしてください.</p></header>
<main>{''.join(_question(i, p) for i, p in enumerate(problems, 1))}</main>
<section class="answers"><h1>解答・解説</h1>{''.join(_answer(i, p) for i, p in enumerate(problems, 1))}</section>
<script>const GRAPHS = {data};
{(here / 'worksheet.js').read_text(encoding='utf-8')}</script>
<script src="{KATEX}/katex.min.js"></script>
<script src="{KATEX}/contrib/auto-render.min.js"></script>
<script>startMath();</script>
</body></html>"""
