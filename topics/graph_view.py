"""アプリの画面の中に, ダウンロード用 HTML と同じ動かせるグラフ(worksheet.js)を表示する部品"""
import json
from functools import lru_cache
from pathlib import Path

import streamlit as st

from common import is_phone
from topics.worksheet import KATEX

HERE = Path(__file__).with_name("worksheet_assets")


@lru_cache(maxsize=1)
def _assets():
    """(CSS, グラフの部分だけの JavaScript)"""
    js = (HERE / "worksheet.js").read_text(encoding="utf-8")
    head, rest = js.split("function startMath", 1)
    return (HERE / "worksheet.css").read_text(encoding="utf-8"), head + rest.split("- グラフ\n", 1)[1]


def graph_html(g):
    css, js = _assets()
    data = json.dumps(g, ensure_ascii=False).replace("<", "\\u003c")
    run = "const G = " + data + "; KINDS[G.kind](document.querySelector('.g'), G);"
    math = ""
    if g.get("choose"):                       # ボタンに数式があるときだけ KaTeX を読む
        math = f'<link rel="stylesheet" href="{KATEX}/katex.min.css"><script src="{KATEX}/katex.min.js"></script><script src="{KATEX}/contrib/auto-render.min.js"></script>'
    return f"""<!doctype html><html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
{math}<style>{css}
body {{ max-width: none; margin: 0; padding: .2rem; line-height: 1.5; font-size: 15px; }}</style></head><body><div class="g"></div>
<script>{js}
{run}</script></body></html>"""


def graph_height(g, phone):
    """枠の高さ(px)。スマートフォンではスライダーが縦に並び, 文が折り返す"""
    return 620 if phone else 500


def show_graph(g):
    h = graph_height(g, is_phone())
    if hasattr(st, "iframe"):                 # Streamlit 1.56 から。components.v1.html は廃止される予定
        st.iframe(graph_html(g), height=h)
    else:
        import streamlit.components.v1 as components
        components.html(graph_html(g), height=h, scrolling=True)
