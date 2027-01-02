# pandas は図(Plotly)と表(Streamlit)が裏で使う。読み込みの途中で図を描くと
# 「partially initialized module 'pandas'」のエラーになるので, 最初に読み終えておく。
import sys

import pandas  # noqa: F401
import streamlit as st

st.set_page_config(page_title="微分積分ラボ", page_icon="∫", layout="wide")

# 表示の調整(スマートフォンは幅 640px 以下)
st.html("""<style>
/* 選択肢に分数があるとき, 上下の選択肢と重ならないようにする */
[data-testid="stRadio"] label:has(.mfrac) { padding-top: .45rem; padding-bottom: .45rem; }
/* 箇条書きの分数が上下の行と重ならないようにする */
[data-testid="stMarkdownContainer"] li:has(.mfrac) { margin-top: .5rem; margin-bottom: .5rem; }
/* 増減表の曲がった矢印(lb: 減少・下に凸, lt: 増加・上に凸, rb: 増加・下に凸, rt: 減少・上に凸) */
.cv { display: inline-block; width: 1.5em; height: 1.5em; vertical-align: middle; background: currentColor; -webkit-mask: var(--a) center / contain no-repeat; mask: var(--a) center / contain no-repeat; }
.cv.lb { --a: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 22 22' fill='none' stroke='%23000' stroke-width='1.6' stroke-linecap='round' stroke-linejoin='round'%3E%3Cpath d='M2 2A16 16 0 0 0 18 18'/%3E%3Cpath d='M14.2 14.6L19 18L14.2 21.4'/%3E%3C/svg%3E"); }
.cv.lt { --a: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 22 22' fill='none' stroke='%23000' stroke-width='1.6' stroke-linecap='round' stroke-linejoin='round'%3E%3Cpath d='M2 20A16 16 0 0 1 18 4'/%3E%3Cpath d='M14.2 .6L19 4L14.2 7.4'/%3E%3C/svg%3E"); }
.cv.rb { --a: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 22 22' fill='none' stroke='%23000' stroke-width='1.6' stroke-linecap='round' stroke-linejoin='round'%3E%3Cpath d='M2 20A16 16 0 0 0 18 4'/%3E%3Cpath d='M14.6 7.8L18 3L21.4 7.8'/%3E%3C/svg%3E"); }
.cv.rt { --a: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 22 22' fill='none' stroke='%23000' stroke-width='1.6' stroke-linecap='round' stroke-linejoin='round'%3E%3Cpath d='M2 2A16 16 0 0 1 18 18'/%3E%3Cpath d='M14.6 14.2L18 19L21.4 14.2'/%3E%3C/svg%3E"); }
/* 幅が狭い画面では, 独立した行の数式を = や + の位置で折り返す */
@media (max-width: 1100px) {
  .katex-display > .katex { white-space: normal; }
}
@media (max-width: 640px) {
  /* 表は表の中だけ横に動かす(ページ全体が横に動くのを防ぐ) */
  [data-testid="stMarkdownContainer"] table { display: block; max-width: 100%; overflow-x: auto; }
  /* 独立した行の数式は = や + の位置で折り返す。折り返せない分は, 数式の中だけ横に動かせる */
  .katex-display > .katex { white-space: normal; font-size: 1.05em; }
  .katex-display > .katex > .katex-html > .base { margin-top: .18em; margin-bottom: .18em; }
  /* 見出しの大きさと, 上の余白 */
  [data-testid="stMain"] h1 { font-size: 1.75rem; padding: .4rem 0; }
  [data-testid="stMain"] h2 { font-size: 1.45rem; }
  [data-testid="stMain"] h3 { font-size: 1.2rem; }
  [data-testid="stMainBlockContainer"] { padding-top: 3.5rem; }
  /* key が row3_ で始まる container の中の列は, 縦に積まずに横に並べる(成分のスライダー用) */
  [class*="st-key-row3_"] [data-testid="stHorizontalBlock"] { flex-wrap: nowrap; gap: .8rem; }
  [class*="st-key-row3_"] [data-testid="stColumn"] { min-width: 0; flex: 1 1 0; }
}
</style>""")

from common import is_phone  # noqa: E402
# 更新の直後は, 前の版のモジュールが残っていて ImportError になることがある. そのときは読み直して, 1回だけやり直す
try:
    from topics import (  # noqa: E402
        app_basic, app_various, appl_curve, appl_extrema, appl_ineq, appl_maxmin, appl_motion, appl_mvt, appl_tangent, diff_chain, diff_coef, diff_cont, diff_derivative, diff_exp,
        applied, diff_function, diff_function_extra, diff_invtrig, diff_limit, diff_trig, double_basic, double_change, ex_adv1, ex_adv2, ex_appl1, ex_appl2, ex_applied, ex_chain,
        ex_cont, ex_curve, ex_dbl1, ex_dbl2, ex_derivative, ex_exp, ex_function, ex_int1, ex_int2, ex_intapp1, ex_intapp2, ex_invtrig, ex_limit, ex_motion, ex_ode1, ex_ode2, ex_part1, ex_part2, ex_phys, ex_series1, ex_sup_ode, ex_sup_series, ex_sup_two, ex_trig, fields, links,
        int_basic, int_tech, ode_first, ode_second, ode_second_various, partial_basic, partial_extrema, partial_implicit, partial_total, phys_iia, phys_iiia, phys_iiib, phys_iv, references, seq_rec, series_basic, series_power,
        sup_double, sup_ode, sup_partial, sup_series)
except ImportError:
    for name in [n for n in sys.modules if n.split(".")[0] in ("topics", "common")]:
        del sys.modules[name]
    if st.session_state.get("reloaded"):
        raise
    st.session_state["reloaded"] = True
    st.rerun()
st.session_state.pop("reloaded", None)

# 科目 → 章 → 節 → [(項の名前, 描画する関数)](教科書の目次の順。None は準備中)
CURRICULUM = {
    "数学IIA": {
        "1章 微分法": {
            "1 関数の極限と導関数": [
                ("1. 関数とその性質", diff_function.tab_function),
                ("1+. 関数の補足(代入・値域・偶奇・平行移動)", diff_function_extra.tab_extra),
                ("演習(関数とその性質)", ex_function.tab),
                ("物理への応用 波の重ね合わせ", phys_iia.tab_wave),
                ("演習(物理への応用: 波の重ね合わせ)", ex_phys.tab_wave),
                ("2. 関数の極限", diff_limit.tab_limit),
                ("演習(関数の極限)", ex_limit.tab),
                ("3. 微分係数", diff_coef.tab_coef),
                ("4. 導関数", diff_derivative.tab_derivative),
                ("演習(微分係数と導関数)", ex_derivative.tab_def),
                ("5. 導関数の性質", diff_derivative.tab_rules),
                ("演習(導関数の性質)", ex_derivative.tab_rule),
                ("6. 三角関数の導関数", diff_trig.tab_trig),
                ("演習(三角関数の導関数)", ex_trig.tab),
                ("7. 指数関数と対数関数の導関数", diff_exp.tab_exp),
                ("8. ネピアの数 e の性質", diff_exp.tab_napier),
                ("演習(指数関数・対数関数と e)", ex_exp.tab),
            ],
            "2 いろいろな関数の導関数": [
                ("1. 合成関数の導関数", diff_chain.tab_chain),
                ("演習(合成関数の導関数)", ex_chain.tab_chain),
                ("2. 対数関数の性質を用いた微分法", diff_chain.tab_log),
                ("演習(対数関数の性質を用いた微分法)", ex_chain.tab_log),
                ("3. 逆関数の導関数", diff_chain.tab_inverse),
                ("演習(逆関数の導関数)", ex_chain.tab_inv),
                ("4. 逆三角関数とその導関数", diff_invtrig.tab_invtrig),
                ("演習(逆三角関数とその導関数)", ex_invtrig.tab),
                ("5. 関数の連続", diff_cont.tab_continuity),
                ("演習(関数の連続)", ex_cont.tab_cont),
                ("演習(発展: 微分法)", ex_adv1.tab_diff),
                ("学科での応用", fields.tab_iia1),
                ("コラム 二分法とニュートン法", diff_cont.tab_solve),
                ("演習(二分法とニュートン法)", ex_cont.tab_num),
            ],
        },
        "2章 微分の応用": {
            "1 関数の変動": [
                ("1. 接線と法線", appl_tangent.tab_tangent),
                ("演習(接線と法線)", ex_appl1.tab_tan),
                ("2. 関数の増減", appl_extrema.tab_increase),
                ("演習(関数の増減)", ex_appl1.tab_inc),
                ("3. 極大と極小", appl_extrema.tab_extrema),
                ("演習(極大と極小)", ex_appl1.tab_ext),
                ("4. 関数の最大・最小", appl_maxmin.tab_maxmin),
                ("演習(関数の最大・最小)", ex_appl2.tab_max),
                ("5. 不定形の極限", appl_maxmin.tab_lhopital),
                ("5+. 不定形の極限の補足(0の0乗など)", appl_maxmin.tab_lhopital_extra),
                ("演習(不定形の極限)", ex_appl2.tab_lim),
                ("応用 電気と熱の最大・最小", applied.tab_maxmin),
                ("演習(応用: 電気と熱の最大・最小)", ex_applied.tab_maxmin),
            ],
            "2 いろいろな応用": [
                ("1. 高次導関数", appl_curve.tab_higher),
                ("演習(高次導関数)", ex_curve.tab_hi),
                ("2. 曲線の凹凸", appl_curve.tab_concave),
                ("2+. 曲線の凹凸の補足(極値の判定)", appl_curve.tab_concave_extra),
                ("演習(曲線の凹凸)", ex_curve.tab_cc),
                ("3. いろいろな関数のグラフ", appl_curve.tab_graph),
                ("3+. いろいろな関数のグラフの補足(斜めの漸近線)", appl_curve.tab_graph_extra),
                ("3+. グラフの補足(方程式の解の個数と凸性)", appl_ineq.tab_ineq),
                ("演習(いろいろな関数のグラフ)", ex_curve.tab_gr),
                ("4. 媒介変数表示と微分法", appl_motion.tab_param),
                ("演習(媒介変数表示と微分法)", ex_motion.tab_par),
                ("5. 速度と加速度", appl_motion.tab_velocity),
                ("5+. 速度と加速度の補足(平面上の運動)", appl_motion.tab_velocity_extra),
                ("演習(速度と加速度)", ex_motion.tab_vel),
                ("6. 平均値の定理", appl_mvt.tab_mvt),
                ("演習(平均値の定理)", ex_motion.tab_mvt),
                ("物理への応用 位置エネルギーと力", phys_iia.tab_force),
                ("演習(物理への応用: 位置エネルギーと力)", ex_phys.tab_force),
                ("演習(発展: 微分の応用)", ex_adv1.tab_appl),
                ("学科での応用", fields.tab_iia2),
                ("コラム リサジュー(リサージュ)曲線", appl_motion.tab_lissajous),
            ],
        },
        "3章 積分法": {
            "1 不定積分と定積分": [
                ("1. 不定積分", int_basic.tab_indefinite),
                ("演習(不定積分)", ex_int1.tab_indefinite),
                ("2. 定積分の定義", int_basic.tab_definite),
                ("演習(定積分の定義)", ex_int1.tab_definite),
                ("3. 微分積分学の基本定理", int_basic.tab_ftc),
                ("演習(微分積分学の基本定理)", ex_int1.tab_ftc),
                ("4. 定積分の計算", int_basic.tab_calc),
                ("演習(定積分の計算)", ex_int1.tab_calc),
                ("5. いろいろな不定積分の公式", int_basic.tab_formulas),
                ("演習(いろいろな不定積分の公式)", ex_int1.tab_formulas),
            ],
            "2 積分の計算": [
                ("1. 置換積分法", int_tech.tab_subst),
                ("演習(置換積分法)", ex_int2.tab_subst),
                ("2. 部分積分法", int_tech.tab_parts),
                ("演習(部分積分法)", ex_int2.tab_parts),
                ("3. 置換積分法・部分積分法の応用", int_tech.tab_applied),
                ("演習(置換積分法・部分積分法の応用)", ex_int2.tab_applied),
                ("4. いろいろな関数の積分", int_tech.tab_various),
                ("演習(いろいろな関数の積分)", ex_int2.tab_various),
                ("演習(発展: 積分法)", ex_adv1.tab_int),
                ("学科での応用", fields.tab_iia3),
                ("コラム 区分求積法と微分積分学の基本定理", int_tech.tab_column),
            ],
        },
        "4章 積分の応用": {
            "1 面積・曲線の長さ・体積": [
                ("1. 図形の面積", app_basic.tab_area),
                ("演習(図形の面積)", ex_intapp1.tab_area),
                ("2. 曲線の長さ", app_basic.tab_length),
                ("演習(曲線の長さ)", ex_intapp1.tab_length),
                ("3. 立体の体積", app_basic.tab_volume),
                ("演習(立体の体積)", ex_intapp1.tab_volume),
            ],
            "2 いろいろな応用": [
                ("1. 媒介変数表示による図形", app_various.tab_param),
                ("演習(媒介変数表示による図形)", ex_intapp2.tab_param),
                ("2. 極座標による図形", app_various.tab_polar),
                ("演習(極座標による図形)", ex_intapp2.tab_polar),
                ("3. 広義積分", app_various.tab_improper),
                ("演習(広義積分)", ex_intapp2.tab_improper),
                ("4. 変化率と積分", app_various.tab_rate),
                ("演習(変化率と積分)", ex_intapp2.tab_rate),
                ("物理への応用 力のする仕事と宇宙速度", phys_iia.tab_work),
                ("物理への応用 気体のする仕事", phys_iia.tab_gas),
                ("演習(物理への応用: 仕事)", ex_phys.tab_work),
                ("応用 交流の実効値と帯電した棒", applied.tab_mean),
                ("演習(応用: 交流の実効値と帯電した棒)", ex_applied.tab_mean),
                ("演習(発展: 積分の応用)", ex_adv1.tab_area),
                ("学科での応用", fields.tab_iia4),
                ("コラム ニュートンによるケプラーの3法則の証明", app_various.tab_column),
            ],
        },
    },
    "数学IIIA": {
        "1章 関数の展開": {
            "1 関数の展開": [
                ("1. 多項式による近似(1)", series_basic.tab_approx1),
                ("演習(多項式による近似(1))", ex_series1.tab_approx1),
                ("2. 多項式による近似(2)", series_basic.tab_approx2),
                ("演習(多項式による近似(2))", ex_series1.tab_approx2),
                ("補章 マクローリンの定理と誤差の限界", sup_series.tab_remainder),
                ("3. 数列の極限", series_basic.tab_sequence),
                ("演習(数列の極限)", ex_series1.tab_sequence),
                ("補章 いろいろな数列の極限", sup_series.tab_seqlim),
                ("3+. 数列の極限の補足(漸化式とグラフ)", seq_rec.tab_recurrence),
                ("4. 級数", series_basic.tab_series),
                ("演習(級数)", ex_series1.tab_series),
                ("補章 いろいろな級数", sup_series.tab_series2),
                ("5. べき級数とマクローリン展開", series_power.tab_power),
                ("演習(べき級数とマクローリン展開)", ex_series1.tab_power),
                ("補章 べき級数の収束半径", sup_series.tab_radius),
                ("補章 マクローリン展開", sup_series.tab_maclaurin),
                ("演習(補章: 関数の展開)", ex_sup_series.tab_sup),
                ("6. オイラーの公式", series_power.tab_euler),
                ("演習(オイラーの公式)", ex_series1.tab_euler),
                ("物理への応用 振り子と近似", phys_iiia.tab_approx),
                ("演習(物理への応用: 近似)", ex_phys.tab_approx),
                ("演習(発展: 関数の展開)", ex_adv2.tab_series),
                ("学科での応用", fields.tab_iiia1),
                ("コラム べき級数", series_power.tab_column),
            ],
        },
        "4章 微分方程式": {
            "1 1階微分方程式": [
                ("1. 微分方程式の意味", ode_first.tab_meaning),
                ("演習(微分方程式の意味)", ex_ode1.tab_meaning),
                ("2. 微分方程式の解", ode_first.tab_solution),
                ("演習(微分方程式の解)", ex_ode1.tab_solution),
                ("3. 変数分離形", ode_first.tab_separable),
                ("演習(変数分離形)", ex_ode1.tab_separable),
                ("4. 1階線形微分方程式", ode_first.tab_linear),
                ("演習(1階線形微分方程式)", ex_ode1.tab_linear),
                ("補章 1階線形微分方程式の一般解", sup_ode.tab_formula),
                ("5. 同次形", ode_first.tab_homogeneous),
                ("演習(同次形)", ex_ode1.tab_homogeneous),
                ("補章 1階微分方程式の図形への応用", sup_ode.tab_geometry),
                ("演習(補章: 1階微分方程式)", ex_sup_ode.tab_first),
                ("物理への応用 空気抵抗と気圧", phys_iiia.tab_drag),
                ("演習(物理への応用: 空気抵抗と気圧)", ex_phys.tab_drag),
                ("応用 いろいろな現象のモデル", applied.tab_models),
                ("演習(応用: いろいろな現象のモデル)", ex_applied.tab_models),
            ],
            "2 2階微分方程式": [
                ("1. 微分方程式の解", ode_second.tab_solution),
                ("演習(2階微分方程式の解)", ex_ode2.tab_solution),
                ("2. 線形微分方程式", ode_second.tab_linear2),
                ("演習(線形微分方程式)", ex_ode2.tab_linear2),
                ("補章 解の線形独立性", sup_ode.tab_independence),
                ("3. 定数係数斉次線形微分方程式", ode_second.tab_const),
                ("演習(定数係数斉次線形微分方程式)", ex_ode2.tab_const),
                ("4. 定数係数非斉次線形微分方程式", ode_second_various.tab_nonhom),
                ("演習(定数係数非斉次線形微分方程式)", ex_ode2.tab_nonhom),
                ("補章 定数係数非斉次線形2階微分方程式", sup_ode.tab_resonance),
                ("5. いろいろな線形微分方程式", ode_second_various.tab_various),
                ("演習(いろいろな線形微分方程式)", ex_ode2.tab_various),
                ("補章 定数係数でない線形2階微分方程式", sup_ode.tab_euler),
                ("補章 線形でない2階微分方程式", sup_ode.tab_reduce),
                ("演習(補章: 2階微分方程式)", ex_sup_ode.tab_second),
                ("物理への応用 ばねの振動", phys_iiia.tab_spring),
                ("演習(物理への応用: ばねの振動)", ex_phys.tab_spring),
                ("応用 冷却用のフィンの温度", applied.tab_fin),
                ("演習(応用: 冷却用のフィンの温度)", ex_applied.tab_fin),
                ("演習(発展: 微分方程式)", ex_adv2.tab_ode),
                ("学科での応用", fields.tab_iiia4),
                ("コラム 微分方程式による現象の解析", ode_second_various.tab_column),
            ],
        },
    },
    "数学IIIB": {
        "2章 偏微分": {
            "1 偏微分法": [
                ("1. 2変数関数", partial_basic.tab_twovar),
                ("演習(2変数関数)", ex_part1.tab_twovar),
                ("補章 関数の連続性", sup_partial.tab_continuity),
                ("演習(補章: 関数の連続性)", ex_sup_two.tab_cont),
                ("2. 偏導関数", partial_basic.tab_partial),
                ("演習(偏導関数)", ex_part1.tab_partial),
                ("3. 全微分", partial_total.tab_total),
                ("演習(全微分)", ex_part1.tab_total),
                ("4. 合成関数の微分法", partial_total.tab_chain),
                ("演習(合成関数の微分法)", ex_part1.tab_chain),
                ("物理への応用 状態方程式と保存力", phys_iiib.tab_state),
                ("演習(物理への応用: 状態方程式と保存力)", ex_phys.tab_state),
            ],
            "2 偏微分の応用": [
                ("1. 高次偏導関数", partial_extrema.tab_high),
                ("演習(高次偏導関数)", ex_part2.tab_high),
                ("補章 合成関数の微分法(極座標)", sup_partial.tab_polar),
                ("補章 テイラーの定理(2変数関数)", sup_partial.tab_taylor),
                ("2. 極大・極小", partial_extrema.tab_extrema),
                ("演習(極大・極小)", ex_part2.tab_extrema),
                ("補章 極値の判定条件", sup_partial.tab_extrema),
                ("演習(補章: 偏微分の応用)", ex_sup_two.tab_part),
                ("3. 陰関数の微分法", partial_implicit.tab_implicit),
                ("演習(陰関数の微分法)", ex_part2.tab_implicit),
                ("4. 条件つき極値問題", partial_implicit.tab_cond),
                ("演習(条件つき極値問題)", ex_part2.tab_cond),
                ("5. 包絡線", partial_implicit.tab_envelope),
                ("演習(包絡線)", ex_part2.tab_envelope),
                ("物理への応用 波動方程式と熱伝導方程式", phys_iiib.tab_pde),
                ("物理への応用 実在の気体の状態方程式", phys_iiib.tab_vdw),
                ("演習(物理への応用: 波・熱・気体)", ex_phys.tab_pde),
                ("応用 温度・電位とラプラスの方程式", applied.tab_laplace),
                ("演習(応用: 温度・電位とラプラスの方程式)", ex_applied.tab_laplace),
                ("演習(発展: 偏微分)", ex_adv2.tab_part),
                ("学科での応用", fields.tab_iiib2),
                ("コラム 関数の不連続性", partial_implicit.tab_column),
            ],
        },
    },
    "数学IV": {
        "3章 重積分": {
            "1 2重積分": [
                ("1. 2重積分の定義", double_basic.tab_def),
                ("演習(2重積分の定義)", ex_dbl1.tab_def),
                ("2. 2重積分の計算", double_basic.tab_calc),
                ("演習(2重積分の計算)", ex_dbl1.tab_calc),
                ("3. 積分順序の変更", double_basic.tab_order),
                ("演習(積分順序の変更)", ex_dbl1.tab_order),
                ("4. 立体の体積", double_basic.tab_volume),
                ("演習(立体の体積)", ex_dbl1.tab_volume),
            ],
            "2 変数の変換と重積分": [
                ("1. 極座標による2重積分", double_change.tab_polar),
                ("演習(極座標による2重積分)", ex_dbl2.tab_polar),
                ("補章 極座標変換(原点を通る円)", sup_double.tab_polar),
                ("演習(補章: 極座標変換)", ex_sup_two.tab_dbl),
                ("2. 変数変換", double_change.tab_change),
                ("演習(変数変換)", ex_dbl2.tab_change),
                ("3. 広義積分", double_change.tab_improper),
                ("演習(広義積分)", ex_dbl2.tab_improper),
                ("4. 2重積分のいろいろな応用", double_change.tab_apply),
                ("演習(2重積分のいろいろな応用)", ex_dbl2.tab_apply),
                ("物理への応用 慣性モーメント", phys_iv.tab_inertia),
                ("物理への応用 気体分子の速さの分布", phys_iv.tab_maxwell),
                ("演習(物理への応用: 慣性モーメントと気体分子)", ex_phys.tab_inertia),
                ("応用 円管の流量と帯電した円板", applied.tab_pipe),
                ("演習(応用: 円管の流量と帯電した円板)", ex_applied.tab_pipe),
                ("演習(発展: 重積分)", ex_adv2.tab_dbl),
                ("学科での応用", fields.tab_iv3),
                ("コラム 3重積分とその応用", double_change.tab_column),
            ],
        },
    },
}


def esc(name):
    """箇条書きの中で「1. 」が番号つきリストとみなされて字下げされるのを防ぐ"""
    return name.replace(". ", "\\. ", 1)


def ready(items):
    """公開している項だけを返す"""
    return [(name, fn) for name, fn in items if fn is not None]


def open_sections(course):
    """{章: {節: [公開している項]}}。公開している項がない章・節は除く"""
    out = {}
    for ch, secs in CURRICULUM[course].items():
        found = {sec: ready(items) for sec, items in secs.items() if ready(items)}
        if found:
            out[ch] = found
    return out


def forget_exercise_state(page):
    """別のページに移ったら, 演習の「類題の番号・開いたヒント・作った PDF」を消す。
    Streamlit はウィジェットの値を自動で消すが, これらは残るので, 戻ったときに
    「セット番号は 1 なのに類題 3 が出る」のような食い違いが起きるのを防ぐ。"""
    if st.session_state.get("nav_page") != page:
        st.session_state["nav_page"] = page
        for k in [k for k in st.session_state if isinstance(k, str) and k.startswith("ex_")]:
            del st.session_state[k]


with st.sidebar:
    st.title("微分積分ラボ")
    course = st.radio("科目", ["ホーム"] + list(CURRICULUM) + ["学科での応用", "参考文献", "関連アプリ"], key="nav_course")
    if course in CURRICULUM:
        opened = open_sections(course)
        chapter = st.radio("章", list(opened), key=f"nav_ch_{course}")
        section = st.radio("節", list(opened[chapter]), key=f"nav_sec_{course}_{chapter}")
    st.divider()
    st.caption("スライダーを動かして, 式とグラフの変化を観察しよう. 各ページの最後に練習問題があります. 「+」のついた項は補足です.")
    if is_phone():
        st.caption("画面に入りきらない数式や表は, 指で横に動かすと続きが見えます.")

if course == "ホーム":
    st.title("微分積分ラボ")
    st.caption("微分積分を, 数式・グラフ・演習で学ぶ")
    st.info("左のメニューで科目・章・節を選び, 上に並ぶ項目を選んでください. スマートフォンでは左上の「>」でメニューが開きます.")
    for cname, chapters in CURRICULUM.items():
        st.header(cname)
        st.caption("灰色の項目は準備中です.")
        cols = st.columns(2)
        for i, (ch, secs) in enumerate(chapters.items()):
            with cols[i % 2]:
                st.subheader(ch)
                for sec, items in secs.items():
                    st.markdown(f"**{sec}**")
                    st.markdown("\n".join(f"- {esc(name)}" if fn else f"- :gray[{esc(name)}]" for name, fn in items))
    st.header("学科での応用")
    st.caption("機械, 電気電子, 化学・バイオ, 都市, ビジネス・コミュニケーションの5学科で, 各章の内容がどのように使われるかのまとめ. 各章の最後の節の「学科での応用」と, 左のメニューの「学科での応用」で見られる.")
    st.header("参考文献")
    st.caption("教科書と, コラムで取り上げた話題の文献. 左のメニューの「参考文献」で見られる.")
    st.header("関連アプリ")
    st.caption("三角関数(1年), 数列(1年), 応用数学(4年)のアプリへのリンクと, 内容のつながり. 左のメニューの「関連アプリ」で見られる.")
elif course == "学科での応用":
    forget_exercise_state((course,))
    fields.page()
elif course == "参考文献":
    forget_exercise_state((course,))
    references.page()
elif course == "関連アプリ":
    forget_exercise_state((course,))
    st.header("関連アプリ")
    links.render("calc")
else:
    items = opened[chapter][section]
    st.title(chapter)
    st.caption(f"{course}　{section}")
    names = [name for name, _ in items]
    page = st.radio("項目", names, horizontal=True, key=f"nav_page_{course}_{chapter}_{section}", label_visibility="collapsed")
    forget_exercise_state((course, chapter, section, page))
    st.header(page)
    dict(items)[page]()
