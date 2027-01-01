# 微分積分ラボ

高専の微分積分(1変数・2変数)を, 数式・グラフ・演習で学ぶ Streamlit アプリ.
教科書『新微分積分I 改訂版』『新微分積分II 改訂版』(大日本図書)の目次に沿って作っている.

## 動かし方

```bash
pip install -r requirements.txt
streamlit run app.py
```

Streamlit Community Cloud では, Main file を `app.py` にして, Python 3.14 を選ぶ.
`packages.txt` は, 演習プリントの PDF を作るための LaTeX と日本語フォント(なくても動き, そのときは印刷用の HTML を出す).

## 作る範囲と順番

| 順番 | 科目 | 範囲 | 教科書 | 状態 |
|---|---|---|---|---|
| 1 | 数学IIA(2年 通年) | 前期: 微分法, 微分の応用 / 後期: 積分法, 積分の応用 | I | 作成中 |
| 2 | 数学IIIA(3年 通年) | 前期: 関数の展開 / 後期: 微分方程式 | II | 予定 |
| 2 | 数学IIIB(3年 後期) | 偏微分 | II | 予定 |
| 2 | 数学IV(4年 前期) | 重積分 | II | 予定 |

## 目次と担当ファイル

数学IIA の目次の全体は `app.py` の `CURRICULUM` にある(`None` の項は準備中).

| 章・節 | 項 | ファイル |
|---|---|---|
| 1章 1節 | 1. 関数とその性質 | `topics/diff_function.py` |
| 1章 1節 | 2. 関数の極限 | `topics/diff_limit.py` |
| 1章 1節 | 演習(関数と極限) | `topics/ex_limit.py` |

## 演習の内容

- 関数と極限(9種類)
  - 基本: 式の代入 / 偶関数・奇関数 / 2次関数の値域 / 因数分解して約分する極限 / 分数式の極限
  - 標準: 有理化する極限 / 根号を含む差の極限 / 片側からの極限 / 極限値から係数を決める

## 共通の部品

| ファイル | 内容 |
|---|---|
| `common.py` | 図の体裁, スマートフォンでの表示, 再生つきの図(`animate`) |
| `topics/ex_core.py` | 4択の演習の表示, 類題の生成, LaTeX・PDF の出力 |
| `topics/courses.py` | 科目名・学年・年度(演習プリントの見出し) |

`common.py` と `ex_core.py` は, [応用数学ラボ](https://github.com/variable-funciton/applied-mathematics) の部品から必要な分を移したもの.
