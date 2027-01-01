"""演習(自習用の類題)の共通部品:問題の型、4択の表示、ヒント、解答、LaTeX 出力

問題を増やすときは、各章のファイル(ex_limit.py など)に「生成関数」を書き、REGISTRY に登録する。
生成関数は random.Random を受け取り、Problem を返す。条件に合わない数値が出たら Retry を投げる。
"""
import random
import re
from dataclasses import dataclass, field
from fractions import Fraction

import streamlit as st

from topics.courses import nendo

LABELS = ["(1)", "(2)", "(3)", "(4)"]


class Retry(Exception):
    """数値がよくない(答えが自明・選択肢が重なる等)ので作り直す"""


@dataclass
class Choice:
    tex: str                 # 選択肢(LaTeX、$ なし)
    correct: bool = False
    why: str = ""            # 誤答を選んだときの指摘
    value: object = None     # 自動テスト用の数値


@dataclass
class Problem:
    title: str
    level: str               # "基本" / "標準"
    statement: str           # 問題文(Markdown。数式は $..$ / $$..$$。** は使わない)
    choices: list
    hints: list = field(default_factory=list)
    solution: list = field(default_factory=list)   # 解答の途中式(段落ごと)
    meta: dict = field(default_factory=dict)       # 自動テスト用の元データ


@dataclass
class ProblemType:
    key: str
    name: str
    level: str
    gen: object              # gen(rng) -> Problem


def build(ptype, rng, tries=200):
    """生成関数を、条件を満たすまで繰り返し呼ぶ。選択肢を並べかえて返す"""
    for _ in range(tries):
        try:
            p = ptype.gen(rng)
        except Retry:
            continue
        texs = [c.tex for c in p.choices]
        if len(p.choices) != 4 or len(set(texs)) != 4 or sum(c.correct for c in p.choices) != 1:
            continue
        rng.shuffle(p.choices)
        return p
    raise RuntimeError(f"{ptype.name}: 問題を生成できませんでした")


def rng_for(*parts):
    return random.Random("-".join(str(x) for x in parts))


# ------------------------------------------------------------
# 数式の文字列を作る道具
# ------------------------------------------------------------
def tex_fr(x):
    """分数(Fraction / int)"""
    x = Fraction(x)
    if x.denominator == 1:
        return str(x.numerator)
    s = "-" if x < 0 else ""
    return rf"{s}\dfrac{{{abs(x.numerator)}}}{{{x.denominator}}}"


def lin_tex(terms, const=0):
    """[(係数, 'x'), ...] + 定数 → 3x - 2y + 5"""
    out = ""
    for c, v in terms:
        if c == 0:
            continue
        s = "-" if c < 0 else ("+" if out else "")
        m = abs(c)
        out += s + ("" if m == 1 else tex_fr(m)) + v
    if const != 0 or not out:
        out += ("-" if const < 0 else ("+" if out else "")) + tex_fr(abs(const))
    return out


def poly_tex(coefs, var="t"):
    """[c0, c1, c2, c3] → 2t^3 - t + 1"""
    terms = []
    for k in range(len(coefs) - 1, 0, -1):
        terms.append((coefs[k], var if k == 1 else f"{var}^{{{k}}}"))
    return lin_tex(terms, coefs[0])


# ------------------------------------------------------------
# 画面表示
# ------------------------------------------------------------
def _inc(key, reset=None):
    st.session_state[key] = st.session_state.get(key, 0) + 1
    for r in reset or []:
        st.session_state.pop(r, None)


def _new_seed(key):
    st.session_state[key] = random.randint(1, 9999)


def make_set(registry, names, n, seed):
    """出題セット:型を順にくり返して n 問。各問の数値はセット番号と問番号から決まる"""
    types = [t for t in registry if t.name in names]
    out = []
    for i in range(n):
        t = types[i % len(types)]
        out.append((i, t))
    return out


@st.fragment
def problem_block(i, v, vkey, p):
    """1問分の表示。答え・ヒント・解答の操作では, この問題だけが再実行される(st.fragment)。
    「同じ型でもう一問」は問題が入れかわり, ページ下の LaTeX 一式も変わるので, ページ全体を再実行する。"""
    base = f"{vkey}{v}"
    st.markdown(f"#### 問{i + 1}　{p.title}　〔{p.level}〕" + (f"(類題 {v})" if v else ""))
    st.markdown(md(p.statement))
    for lab, c in zip(LABELS, p.choices):
        st.markdown(f"{lab}　${c.tex}$")
    ans = st.radio("答え", LABELS, index=None, horizontal=True, key=f"{base}_ans")
    if ans is not None:
        c = p.choices[LABELS.index(ans)]
        if c.correct:
            st.success("正解! ")
        else:
            st.error(punct("不正解." + (c.why or "もう一度計算を確かめよう.")))
    hkey = f"{base}_h"
    k = st.session_state.get(hkey, 0)
    for j, h in enumerate(p.hints[:k], 1):
        st.markdown(md(f"ヒント{j}:{h}"))
    b1, b2, b3 = st.columns(3)
    if k < len(p.hints):
        b1.button(f"ヒントを見る({k + 1}/{len(p.hints)})", on_click=_inc, args=(hkey,), key=f"{base}_hb")
    opened = b2.checkbox("解答を表示", key=f"{base}_sol")
    if b3.button("同じ型でもう一問", key=f"{base}_more"):
        _inc(vkey)
        st.rerun(scope="app")
    if opened:
        correct = LABELS[[c.correct for c in p.choices].index(True)]
        with st.container(border=True):
            st.markdown(f"正解:{correct}")
            for s_ in p.solution:
                st.markdown(md(s_))
    st.divider()


def render(chapter, registry, title, course):
    """節の演習ページ(course は topics/courses.py の Course)"""
    ck = f"ex_{chapter}"
    st.info("自習用の演習です. 数値を変えた類題が何度でも作れます."
            "答えを選ぶと正誤と, 誤答なら間違えやすい点が表示されます. ヒントは1段ずつ開けられます.")
    c1, c2 = st.columns([1, 2])
    level = c1.radio("難易度", ["基本", "標準", "基本+標準"], key=f"{ck}_lv")
    avail = [t for t in registry if level == "基本+標準" or t.level == level]
    names = c2.multiselect("問題の型(複数選べる)", [t.name for t in avail], default=[t.name for t in avail],
                           key=f"{ck}_types_{level}")
    if not names:
        st.warning("問題の型を1つ以上選んでください.")
        return
    d1, d2, d3 = st.columns([1, 1, 1])
    n = d1.slider("問題数", 1, 12, min(len(names), 6), key=f"{ck}_n")
    seed_key = f"{ck}_seed"
    if seed_key not in st.session_state:
        st.session_state[seed_key] = 1
    seed = int(d2.number_input("セット番号", 1, 9999, step=1, key=seed_key))
    d3.button("新しいセットを作る", on_click=_new_seed, args=(seed_key,), key=f"{ck}_new")
    d3.caption("同じセット番号なら同じ問題が出る(質問するときに番号を伝えよう).")

    probs = []
    for i, t in make_set(registry, names, n, seed):
        vkey = f"{ck}_{seed}_{i}_{t.key}_v"       # 型も入れる(難易度や型を変えたとき, 前の答えやヒントを残さない)
        v = st.session_state.get(vkey, 0)
        p = build(t, rng_for(seed, i, v, t.key))
        probs.append((i, t, v, vkey, p))

    st.divider()
    for i, t, v, vkey, p in probs:
        problem_block(i, v, vkey, p)

    st.subheader("紙で解く(LaTeX でダウンロード)")
    st.caption("いま表示している問題(類題に切りかえた問題を含む)を, LaTeX 一式"
               "(本体2つ + problems.tex + answers.tex)にして zip でダウンロードする. uplatex + dvipdfmx でコンパイルする.")
    plist = [p for *_, p in probs]
    e1, e2 = st.columns(2)
    with e1:
        st.markdown("**LaTeX ファイル**(先生・自分で編集したい人)")
        st.download_button("LaTeX 一式をダウンロード(.zip)", latex_zip(plist, title, seed, course),
                           file_name=f"{course.name}_{title.replace(' ', '_')}_演習_{seed}.zip", mime="application/zip",
                           key=f"{ck}_dl")
    with e2:
        st.markdown("**すぐに取り組みたい学生はこちらでダウンロード**")
        student_pdf_ui(plist, title, seed, ck, course)


# ------------------------------------------------------------
# LaTeX 出力(本体 + problems.tex / answers.tex)
# ------------------------------------------------------------
PREAMBLE = r"""\documentclass[a4paper,12pt,dvipdfmx,fleqn,uplatex]{jsarticle}
\newcommand{\f}[1]{\framebox[1cm]{\textgt{\small #1}}}
\def\labelenumi{\framebox[0.8cm]{\bf\theenumi}}
\def\theenumii{\arabic{enumii}}
\usepackage[margin=0.5cm,dvipdfmx]{geometry}
\usepackage{amsmath, amssymb}
\usepackage{arydshln}
\usepackage{multicol,enumerate,multienum}
\usepackage{setspace}
\usepackage{cancel}
\usepackage{ascmac}
\usepackage{tikz}
\newcommand{\Set}[1]{ \left\{ #1 \right\} }
\pagestyle{empty}
"""


def punct(s):
    """句読点を「, 」「. 」(小文字のコンマ・ピリオドと半角スペース)にそろえる(数式の外だけ)"""
    if not s:
        return s
    parts = re.split(r"(\$\$.+?\$\$|\\\[.+?\\\]|\$[^$]+\$)", s, flags=re.S)
    for k in range(0, len(parts), 2):
        parts[k] = parts[k].replace("、", ", ").replace("。", ". ").replace("，", ", ").replace("．", ". ")
    return "".join(parts).rstrip()


def md(s):
    """画面用:句読点をそろえ, 別行の数式 $$ ... $$ を前後に空行のある段落に直す。
    $$ ... $$$$ ... $$ や $$ ... $$$x$ のようにつながっていると, 数式の終わりがわからず, 赤い文字のまま表示されるため"""
    s = re.sub(r"\s*\$\$(.+?)\$\$[ \t]*\n?", lambda m: f"\n\n$$\n{m[1].strip()}\n$$\n\n", punct(s or ""), flags=re.S)
    return re.sub(r"\n{3,}", "\n\n", s).strip()


def md_to_tex(s):
    """問題文・解答の Markdown を LaTeX に(数式はそのまま、$$..$$ は \\[..\\])"""
    s = re.sub(r"\$\$(.+?)\$\$", lambda m: r"\[" + m.group(1) + r"\]", s, flags=re.S)
    s = s.replace("**", "")
    # 句読点を「, 」「. 」にそろえる(数式の外だけ)
    parts = re.split(r"(\$\$.+?\$\$|\\\[.+?\\\]|\$[^$]+\$)", s, flags=re.S)
    for k in range(0, len(parts), 2):
        parts[k] = parts[k].replace("、", ", ").replace("。", ". ").replace("，", ", ").replace("．", ". ")
    return "".join(parts).rstrip()


def choices_tex(choices):
    """4択の選択肢。短ければ1行に4つ、長ければ1行に2つ"""
    cells = [rf"{lab}\ ${c.tex}$" for lab, c in zip(LABELS, choices)]
    visible = max(len(re.sub(r"\\[a-zA-Z]+|[{}\\ ^_]", "", re.sub(r"\\(cos|sin|tan|log|exp)", "xxx", c.tex)))
                  for c in choices)   # 表示される文字数の目安(\cos などは3文字と数える)
    if max(len(c.tex) for c in choices) <= 28 and visible <= 14:
        return r"\noindent" + r"\hfill ".join(cells) + r"\hfill\null"
    rows = []
    for k in (0, 2):
        rows.append(r"\noindent\makebox[0.48\linewidth][l]{" + cells[k] + r"}\makebox[0.48\linewidth][l]{"
                    + cells[k + 1] + "}")
    return r"\\[2mm]".join(rows)


def main_tex(title, seed, inner, course, answer=False):
    head = rf"{nendo()} {course.name} {title} 演習" + (" 解答" if answer else "")
    return (PREAMBLE + "\\makeatletter\n"
            + rf"\title{{{head}}}" + "\n"
            + rf"\author{{{course.class_line}}}" + "\n"
            + rf"\date{{セット番号 {seed}}}" + "\n"
            + "\\begin{document}\n\\maketitle\n\\begin{enumerate}\n"
            + rf"\input{{{inner}}}" + "\n\\end{enumerate}\n\\end{document}\n")


def problems_tex(problems, per_page=4):
    out = []
    for k, p in enumerate(problems, 1):
        out.append(rf"\item {md_to_tex(p.statement)}" + "\n\n" + choices_tex(p.choices) + "\n\\vfill")
        if k % per_page == 0 and k < len(problems):
            out.append(r"\clearpage")
    return "% 問題(本体から \\input する)\n" + "\n\n".join(out) + "\n"


def answers_tex(problems, per_page=2):
    out = []
    for k, p in enumerate(problems, 1):
        j = [c.correct for c in p.choices].index(True)
        sol = "\n\n".join("    " + md_to_tex(s) for s in p.solution)
        out.append(rf"\item {md_to_tex(p.statement)}" + "\n\n" + choices_tex(p.choices) + "\n\n"
                   + "  \\begin{itembox}[l]{解答・解説}\n"
                   + rf"    \textbf{{答：{LABELS[j]}\ ${p.choices[j].tex}$}}\\" + "\n\n"
                   + sol + "\n" + "  \\end{itembox}\n\\vfill")
        if k % per_page == 0 and k < len(problems):
            out.append(r"\clearpage")
    return "% 解答・解説(本体から \\input する)\n" + "\n\n".join(out) + "\n"


def latex_files(problems, title, seed, course):
    """{ファイル名: 内容}。本体の2ファイルは problems.tex / answers.tex を \\input する"""
    return {
        f"{course.name}演習.tex": main_tex(title, seed, "problems.tex", course),
        f"{course.name}演習-Ans.tex": main_tex(title, seed, "answers.tex", course, answer=True),
        "problems.tex": problems_tex(problems),
        "answers.tex": answers_tex(problems),
    }


def latex_zip(problems, title, seed, course):
    import io
    import zipfile
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w", zipfile.ZIP_DEFLATED) as z:
        for name, text in latex_files(problems, title, seed, course).items():
            z.writestr(name, text)
    return buf.getvalue()


# ------------------------------------------------------------
# 学生用 PDF(問題 → 解答・解説 の順に1つの PDF)
# サーバーに uplatex と dvipdfmx が必要(Streamlit Community Cloud では packages.txt で入れる)
# ------------------------------------------------------------
STUDENT_PREAMBLE = r"""\documentclass[a4paper,11pt,dvipdfmx,fleqn,uplatex]{jsarticle}
\def\labelenumi{\framebox[0.8cm]{\bf\theenumi}}
\def\theenumii{\arabic{enumii}}
\usepackage[margin=1.5cm]{geometry}
\usepackage{amsmath, amssymb}
\usepackage{ascmac}
\usepackage{tikz}
\pagestyle{empty}
"""


def student_tex(problems, title, seed, course):
    return (STUDENT_PREAMBLE
            + rf"\title{{{course.name}　{title}　演習}}" + "\n"
            + rf"\author{{{course.grade}年\hspace{{1.5cm}}科\hspace{{1.5cm}}番\ 氏名\hspace{{4cm}}}}" + "\n"
            + rf"\date{{セット番号 {seed}(同じ番号で Web の演習と同じ問題が出ます)}}" + "\n"
            + "\\begin{document}\n\\maketitle\n\\begin{enumerate}\n" + problems_tex(problems)
            + "\\end{enumerate}\n\\clearpage\n\\begin{center}{\\Large 解答・解説}\\end{center}\n"
            + "\\begin{enumerate}\n" + answers_tex(problems) + "\\end{enumerate}\n\\end{document}\n")


def latex_available():
    import shutil
    return shutil.which("uplatex") is not None and shutil.which("dvipdfmx") is not None


@st.cache_data(show_spinner=False, max_entries=200)
def compile_pdf(tex):
    """uplatex → dvipdfmx。(PDF のバイト列, エラーの抜粋) を返す"""
    import os
    import subprocess
    import tempfile
    with tempfile.TemporaryDirectory() as d:
        with open(os.path.join(d, "main.tex"), "w", encoding="utf-8") as f:
            f.write(tex)
        try:
            r = subprocess.run(["uplatex", "-interaction=nonstopmode", "-halt-on-error", "-kanji=utf8", "main.tex"],
                               cwd=d, capture_output=True, text=True, timeout=90)
            if r.returncode != 0:
                return None, "\n".join(l for l in r.stdout.splitlines() if l.startswith("!") or "l." in l)[-1500:]
            r = subprocess.run(["dvipdfmx", "-q", "main.dvi"], cwd=d, capture_output=True, text=True, timeout=90)
            path = os.path.join(d, "main.pdf")
            if r.returncode != 0 or not os.path.exists(path):
                return None, (r.stderr or r.stdout)[-1500:]
            with open(path, "rb") as f:
                return f.read(), ""
        except Exception as e:  # タイムアウトなど
            return None, str(e)


def student_html(problems, title, seed, course):
    """LaTeX が使えないとき用:ブラウザで開いて印刷(PDF に保存)できるページ(数式は KaTeX)"""
    import html as H

    def para(s):
        return "".join(f"<p>{H.escape(x)}</p>" for x in s.split("\n\n") if x.strip())

    body = []
    for i, p in enumerate(problems, 1):
        ch = "".join(f'<span class="ch">{lab} ${H.escape(c.tex)}$</span>' for lab, c in zip(LABELS, p.choices))
        body.append(f'<div class="q"><b class="n">{i}</b>{para(p.statement)}<div class="chs">{ch}</div>'
                    f'<div class="space"></div></div>')
    ans = []
    for i, p in enumerate(problems, 1):
        j = [c.correct for c in p.choices].index(True)
        ans.append(f'<div class="a"><b class="n">{i}</b><p><b>答:{LABELS[j]} ${H.escape(p.choices[j].tex)}$</b></p>'
                   + "".join(para(s) for s in p.solution) + "</div>")
    return f"""<!doctype html><html lang="ja"><head><meta charset="utf-8"><title>{course.name} {H.escape(title)} 演習 {seed}</title>
<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/katex.min.css">
<script defer src="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/katex.min.js"></script>
<script defer src="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/contrib/auto-render.min.js"
 onload="renderMathInElement(document.body,{{delimiters:[{{left:'$$',right:'$$',display:true}},{{left:'$',right:'$',display:false}}]}})"></script>
<style>body{{font-family:serif;max-width:46em;margin:2em auto;line-height:1.7}} .n{{border:1px solid #000;padding:0 .6em;margin-right:.6em}}
.chs{{display:flex;flex-wrap:wrap;gap:.5em 2.5em;margin:.6em 0}} .space{{height:9em}}
.q,.a{{break-inside:avoid;margin-bottom:1.2em}} .answers{{break-before:page}} @media print{{.noprint{{display:none}}}}</style></head><body>
<p class="noprint">ブラウザの「印刷」から「PDF に保存」を選ぶと PDF になります。</p>
<h2>{course.name} {H.escape(title)} 演習</h2><p>セット番号 {seed}　　{course.grade}年　　科　　番　氏名</p>
{''.join(body)}<div class="answers"><h2>解答・解説</h2>{''.join(ans)}</div></body></html>"""


def student_pdf_ui(problems, title, seed, ck, course):
    if latex_available():
        key = f"{ck}_pdf_{seed}_" + str(abs(hash(tuple(p.statement for p in problems))) % 10 ** 8)
        if st.button("PDF を作る(問題 → 解答・解説)", key=f"{key}_make"):
            with st.spinner("PDF を作成中…"):
                st.session_state[key] = compile_pdf(student_tex(problems, title, seed, course))
        if key in st.session_state:
            pdf, err = st.session_state[key]
            if pdf:
                st.download_button("PDF をダウンロード", pdf, file_name=f"{course.name}_{title.replace(' ', '_')}_演習_{seed}.pdf",
                                   mime="application/pdf", key=f"{key}_dl")
            else:
                st.error("PDF の作成に失敗しました. LaTeX 一式をダウンロードして手元でコンパイルしてください.")
                st.code(err)
        st.caption("印刷して解き, 最後のページの解答・解説で答え合わせができます.")
    else:
        st.download_button("印刷用ページをダウンロード(.html)", student_html(problems, title, seed, course),
                           file_name=f"{course.name}_{title.replace(' ', '_')}_演習_{seed}.html", mime="text/html", key=f"{ck}_html")
        st.caption("このサーバーでは PDF を作れないため, 印刷用ページを出しています."
                   "ブラウザで開いて「印刷」→「PDF に保存」で PDF になります.")
