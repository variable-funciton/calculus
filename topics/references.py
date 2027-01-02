"""参考文献: 教科書と, コラムの話題ごとの文献リスト(要点のまとめと BibTeX つき)

書誌は 2027年1月に, 国立国会図書館サーチ, 論文の本文とその文献表, 本の奥付, 公式サイトで確認した. 確認できない項目(ISBN など)は書かない.
文献を足すときは REFS に dict を足す. 要点(summary)は, 本文を読んだ文献だけに, 自分の言葉で書く.
"""
import streamlit as st

REFS = {
    "教科書": [
        dict(key="takato2021", kind="book", authors="高遠節夫 ほか", title="新微分積分I 改訂版", publisher="大日本図書", year=2021, isbn="978-4-477-03343-3",
             note="数学IIA の教科書. 微分法, 微分の応用, 積分法, 積分の応用."),
        dict(key="takato2022", kind="book", authors="高遠節夫 ほか", title="新微分積分II 改訂版", publisher="大日本図書", year=2022,
             note="数学IIIA, IIIB, IV の教科書. 関数の展開, 偏微分, 重積分, 微分方程式."),
    ],
    "演習書(もっと練習したい人へ)": [
        dict(key="takato2021ex", kind="book", authors="高遠節夫 ほか", title="新微分積分I問題集 改訂版", publisher="大日本図書", year=2021, isbn="978-4-477-03344-0",
             note="教科書Iに対応する問題集."),
        dict(key="okamoto2020", kind="book", authors="岡本和夫 監修", title="新版数学シリーズ 新版微分積分II 演習 改訂版", publisher="実教出版", year=2020, isbn="978-4-407-34945-0",
             note="1変数・2変数の微分積分と微分方程式の演習書."),
        dict(key="tashiro2001a", kind="book", authors="田代嘉宏 編", title="新編 高専の数学2 問題集(第2版)", publisher="森北出版", year=2001, isbn="978-4-627-04852-2",
             note="数列, 微分法, 積分法など. 各節の後半に大学編入試験の問題を含む."),
        dict(key="tashiro2001b", kind="book", authors="田代嘉宏 編", title="新編 高専の数学3 問題集(第2版)", publisher="森北出版", year=2001, isbn="4-627-04862-9",
             note="いろいろな関数の微分積分, 偏微分と重積分, 微分方程式など. 各節の後半に大学編入試験の問題を含む."),
        dict(key="usui2015", kind="book", authors="碓氷久, 齋藤純一, 篠原知子, 西浦孝治, 野澤武司, 前田善文", title="大学編入のための数学問題集", publisher="大日本図書", year=2015, isbn="978-4-477-02717-3",
             note="大学編入試験の問題を分野別に集めた問題集."),
        dict(key="egawa2005", kind="book", authors="江川博康", title="弱点克服 大学生の微積分", publisher="東京図書", year=2005, isbn="978-4-489-00719-4",
             note="大学で学ぶ微分積分の100題を, 見開き2ページずつで解説する."),
        dict(key="yano1957", kind="book", authors="矢野健太郎", title="大学演習 微分方程式", publisher="裳華房", year=1957,
             note="常微分方程式と偏微分方程式の演習書."),
        dict(key="shinkai2013", kind="book", authors="真貝寿明", title="徹底攻略 微分積分 改訂版", publisher="共立出版", year=2013, isbn="978-4-320-11060-1",
             note="1変数・2変数の微分積分の教科書・演習書. 応用の話題も多い."),
        dict(key="yamamoto1996", kind="book", authors="山本茂年, 小川徹夫, 阿部雄二, 荒木重蔵", title="大学入試 数学コメンタール", publisher="駿台文庫", year=1996, isbn="4-7961-1236-7",
             note="高校数学全体を扱う大学受験の参考書. 当時の教育課程の本である."),
    ],
    "モノグラフシリーズ(テーマ別にくわしく学びたい人へ)": [
        dict(key="ishihara1988", kind="book", authors="石原繁(矢野健太郎 監修)", title="モノグラフ 微分方程式 改訂版", publisher="科学新興新社", year=1988, isbn="978-4-89428-184-4",
             note="いろいろな解き方と, 曲線の決定, 積分方程式, 現象への応用(数学IIIA 4章)."),
        dict(key="takahashi1988", kind="book", authors="高橋正明(矢野健太郎 監修)", title="モノグラフ 微分 改訂版", publisher="科学新興新社", year=1988, isbn="4-89428-169-4",
             note="極限, 連続, 平均値の定理, 方程式・不等式への応用(数学IIA 1章, 2章)."),
        dict(key="takahashi1990", kind="book", authors="高橋正明(矢野健太郎 監修)", title="モノグラフ 積分", publisher="科学新興新社", year=1990, isbn="4-89428-170-8",
             note="積分の計算, 級数の和や不等式との関係, 面積, 体積, 曲線の長さ(数学IIA 3章, 4章)."),
        dict(key="miyagi1990", kind="book", authors="味八木徹(矢野健太郎 監修)", title="モノグラフ 微積分 整関数", publisher="科学新興新社", year=1990, isbn="4-89428-182-1",
             note="多項式で表された関数の微分積分(数学IIA の復習)."),
        dict(key="yamashita1989", kind="book", authors="山下正昭(矢野健太郎 監修)", title="モノグラフ 関数", publisher="科学新興新社", year=1989, isbn="4-89428-175-9",
             note="いろいろな関数, 周期関数, 凸関数, 関数方程式(数学IIA 1章)."),
        dict(key="kubo1989", kind="book", authors="久保季夫(矢野健太郎 監修)", title="モノグラフ 数列 3訂版", publisher="科学新興新社", year=1989, isbn="4-89428-167-8",
             note="数列の和, 漸化式, 無限数列と級数(数学IIIA 1章)."),
        dict(key="miyahara1988", kind="book", authors="宮原繁(矢野健太郎 監修)", title="モノグラフ 漸化式 4訂版", publisher="科学新興新社", year=1988, isbn="4-89428-168-6",
             note="漸化式の型ごとの解き方, グラフと極限(数学IIIA 1章)."),
    ],
    "物理の教科書(物理への応用)": [
        dict(key="shibata2010a", kind="book", authors="柴田洋一, 勝山智男 ほか", title="初歩から学ぶ基礎物理学 力学I", publisher="大日本図書", year=2010, isbn="978-4-477-02049-5",
             note="物体の運動, 力, 運動量, 力学的エネルギー, 円運動と単振動, 万有引力."),
        dict(key="shibata2010b", kind="book", authors="柴田洋一, 勝山智男 ほか", title="初歩から学ぶ基礎物理学 力学II", publisher="大日本図書", year=2010, isbn="978-4-477-02050-1",
             note="微分積分を使う力学. 運動方程式を微分方程式として解く例, 仕事と保存力, 剛体の慣性モーメント."),
        dict(key="shibata2010c", kind="book", authors="柴田洋一, 勝山智男 ほか", title="初歩から学ぶ基礎物理学 熱・波動", publisher="大日本図書", year=2010, isbn="978-4-477-02051-8",
             note="気体の状態変化, マクスウェル分布, ファンデルワールスの状態方程式, 熱伝導方程式, 波動方程式."),
    ],
    "応用の文献(もっと知りたい人へ)": [
        dict(key="burghes1990", kind="book", authors="D. バージェス, M. ボリー(垣田高夫, 大町比佐栄 訳)", title="微分方程式で数学モデルを作ろう", publisher="日本評論社", year=1990, isbn="4-535-78173-7",
             note="現象を微分方程式で表す方法の入門書. 成長と減衰, 変数分離形, 線形の1階・2階微分方程式, 微分方程式系(数学IIIA 4章)."),
        dict(key="ishikawa2015", kind="book", authors="石川裕", title="弱点克服 大学生の初等力学", publisher="東京図書", year=2015, isbn="978-4-489-02207-4",
             note="力学の問題集(数学IIA, IIIA, IV の「物理への応用」). 2022年に改訂版が出ている."),
        dict(key="hikihara2016", kind="book", authors="引原俊哉(鈴木久男 監修)", title="演習しよう 物理数学", publisher="数理工学社", year=2016, isbn="978-4-86481-037-1",
             note="微分方程式, ベクトル解析, ガンマ関数・ベータ関数などの演習書. 大学院入試の問題も含む(数学IIIA 4章, 数学IV 3章の発展)."),
        dict(key="mafune2017", kind="book", authors="真船文隆, 廣川淳", title="反応速度論(物理化学入門シリーズ)", publisher="裳華房", year=2017, isbn="978-4-7853-3420-8",
             note="化学反応の速さを微分方程式で扱う教科書(数学IIIA 4章1節)."),
        dict(key="oiwa1979", kind="book", authors="大岩正芳", title="化学者のための数学十講", publisher="化学同人", year=1979,
             note="化学で使う数学の本."),
        dict(key="hyodo1999", kind="book", authors="兵頭俊夫", title="電磁気学(裳華房テキストシリーズ-物理学)", publisher="裳華房", year=1999, isbn="4-7853-2089-3",
             note="電場と電位, 回路, 交流などを微分積分を使って学ぶ教科書(数学IIA, IIIB, IV の「応用」)."),
        dict(key="shoji1995", kind="book", authors="庄司正弘", title="伝熱工学(東京大学機械工学6)", publisher="東京大学出版会", year=1995, isbn="4-13-062826-7",
             note="熱の伝わり方の教科書. 保温材の厚さ, フィン, 円管の中の流れ(数学IIA 2章, IIIA 4章2節, IIIB, IV の「応用」)."),
        dict(key="shinkai2010", kind="book", authors="真貝寿明", title="徹底攻略 常微分方程式", publisher="共立出版", year=2010, isbn="978-4-320-01934-8",
             note="微分方程式の解き方と, 物理・社会・生物などの現象への応用(数学IIIA 4章)."),
    ],
    "学科での応用の文献": [
        dict(key="sogabe2021", kind="book", authors="曽我部雄次, 呉志強, 玉男木隆之", title="基礎を学ぶ機械力学", publisher="講談社", year=2021, isbn="978-4-06-524554-5",
             note="機械の振動の教科書. ばねとダンパーの振動, 回転機械, クランクを使う往復機械(機械)."),
        dict(key="jsmevib2012", kind="book", authors="日本機械学会", title="演習 振動学(JSMEテキストシリーズ)", publisher="日本機械学会", year=2012, isbn="978-4-88898-218-4",
             note="振動学の演習書. 1自由度の自由振動から連続体の振動まで(機械)."),
        dict(key="jsme2010", kind="book", authors="日本機械学会", title="演習 材料力学(JSMEテキストシリーズ)", publisher="日本機械学会", year=2010, isbn="978-4-88898-198-9",
             note="材料力学の演習書. 軸のねじり, はりの曲げ, 柱の座屈(機械)."),
        dict(key="ohashi1987", kind="book", authors="大橋秀雄", title="流体機械 改訂・SI版", publisher="森北出版", year=1987, isbn="4-627-62181-7",
             note="水車やポンプなどの流体機械の教科書(機械)."),
        dict(key="shirai2017", kind="book", authors="白井康之 編著", title="電気機器学(OHM大学テキスト)", publisher="オーム社", year=2017,
             note="変圧器など, 電気機器の教科書(電気電子)."),
        dict(key="tanji2011", kind="book", authors="丹治保典 ほか(海野肇, 中西一弘 監修)", title="生物化学工学 第3版", publisher="講談社", year=2011, isbn="978-4-06-139831-3",
             note="酵素や微生物の反応の速さ, 反応器, 分離の教科書(化学・バイオ)."),
        dict(key="sakimoto2025", kind="book", authors="﨑元達郎", title="構造力学 上(第2版 新装補訂版)", publisher="森北出版", year=2025, isbn="978-4-627-42514-9",
             note="はりの曲げモーメントとたわみ, 柱の座屈など, 静定構造の教科書(都市)."),
        dict(key="mita2020", kind="book", authors="三田地利之", title="土質力学入門 第2版", publisher="森北出版", year=2020, isbn="978-4-627-46402-5",
             note="土の中の水の流れ, 地盤の中の力, 圧密などの入門書(都市)."),
        dict(key="nihei2017", kind="book", authors="二瓶泰雄, 宮本仁志, 横山勝英, 仲吉信人", title="土木の基礎固め 水理学", publisher="講談社", year=2017, isbn="978-4-06-156572-2",
             note="静水圧, 管や水路の流れの教科書(都市)."),
        dict(key="roadlaw", kind="web", authors="国土交通省", title="道路構造令(昭和45年政令第320号)", url="https://www.mlit.go.jp/road/sign/kouzourei/0.pdf",
             note="道路の幅, 勾配, 曲線などの基準を定めた政令. 改正されることがあるので, 使うときは e-Gov 法令検索で最新のものを確かめること(都市)."),
        dict(key="oyama2013", kind="book", authors="尾山大輔, 安田洋祐 編著", title="改訂版 経済学で出る数学 高校数学からきちんと攻める", publisher="日本評論社", year=2013, isbn="978-4-535-55659-1",
             note="金利, 貯蓄, 利潤の最大化, 確率とリスクなど, 経済学で使う数学の教科書(ビジネス)."),
        dict(key="orsj1987", kind="web", authors="日本オペレーションズ・リサーチ学会", title="機関誌「オペレーションズ・リサーチ」32巻6号(1987年)353ページからの, 在庫管理の解説", url="https://orsj.org/wp-content/or-archives50/pdf/bul/Vol.32_06_353.pdf",
             note="最適な発注量の公式(ウィルソンのロット公式)の仮定と導き方(ビジネス)."),
        dict(key="jilpt2026", kind="web", authors="労働政策研究・研修機構", title="ユースフル労働統計2026(ローレンツ曲線とジニ係数の部分)", url="https://www.jil.go.jp/kokunai/statistics/kako/2026/documents/useful2026_18_p278_288.pdf",
             note="ローレンツ曲線とジニ係数の求め方と, 家計調査から求めた実際の値(ビジネス)."),
        dict(key="kurita", kind="web", authors="栗田治", title="都市・建築空間の分析における距離モデル(日本オペレーションズ・リサーチ学会)", url="https://orsj.org/wp-content/or-archives50/pdf/sym/S53_003.pdf",
             note="都市の中の平均の距離を求める数学の解説(ビジネス, 都市)."),
    ],
    "タコマ橋の落下(数学IIIA 4章 コラム)": [
        dict(key="song2022", kind="article", authors="D. Song, W. Kim, O.-K. Kwon, H. Choi",
             title="Vertical and torsional vibrations before the collapse of the Tacoma Narrows Bridge in 1940",
             journal="Journal of Fluid Mechanics", volume="949", pages="A11", year=2022, doi="10.1017/jfm.2022.748",
             note="風の流れと橋の動きを同時に計算し, 落下の前に起きた2種類のゆれを再現した論文(英語, 無料で読める). 下に要点をまとめた."),
        dict(key="billah1991", kind="article", authors="K. Y. Billah, R. H. Scanlan", title="Resonance, Tacoma Narrows bridge failure, and undergraduate physics textbooks",
             journal="American Journal of Physics", volume="59", number="2", pages="118–124", year=1991,
             note="橋を落としたねじれのゆれは, 周期的な外力による共振ではなく, 自励振動であると指摘した論文(英語)."),
        dict(key="arioli2017", kind="article", authors="G. Arioli, F. Gazzola", title="Torsional instability in suspension bridges: the Tacoma Narrows Bridge case",
             journal="Communications in Nonlinear Science and Numerical Simulation", volume="42", pages="342–357", year=2017,
             note="風の力を入れない, つり橋の非線形な微分方程式のモデルで, 大きな上下のゆれがねじれに変わることを示した論文(英語)."),
        dict(key="olson2015", kind="article", authors="D. W. Olson, S. F. Wolf, J. M. Hook", title="The Tacoma Narrows Bridge collapse",
             journal="Physics Today", volume="68", number="11", pages="64–65", year=2015, url="https://physicstoday.aip.org/article/68/11/64/414979",
             note="事故の経過と, 残された映像についての短い解説(英語)."),
        dict(key="wsdot", kind="web", authors="Washington State Department of Transportation", title="Tacoma Narrows Bridge history",
             url="https://wsdot.wa.gov/tnbhistory/bridges-failure.htm", note="ワシントン州交通局による, 橋の歴史と事故の解説(英語, 写真つき)."),
    ],
}


def find(key):
    """キーから文献を探す"""
    return next(r for rs in REFS.values() for r in rs if r["key"] == key)


def line(r):
    """1件の書誌(Markdown)"""
    if r["kind"] == "book":
        s = f"{r['authors']}『{r['title']}』{r['publisher']}, {r['year']}."
        return s + (f" ISBN {r['isbn']}" if r.get("isbn") else "")
    if r["kind"] == "web":
        return f"{r['authors']}, [{r['title']}]({r['url']})"
    num = f"({r['number']})" if r.get("number") else ""
    url = f"https://doi.org/{r['doi']}" if r.get("doi") else r.get("url")
    t = f"[{r['title']}]({url})" if url else r["title"]
    return f"{r['authors']}, {t}, *{r['journal']}* **{r['volume']}**{num} ({r['year']}), {r['pages']}."


def bibtex(refs):
    out = []
    for r in refs:
        name = (lambda a: a.replace(" ほか", " and others") if "ほか" in a else "{" + a + "}" if r["kind"] == "web" else a.replace(", ", " and "))(r["authors"])
        f = {"author": name, "title": "{" + r["title"] + "}"}
        for k in ("journal", "volume", "number", "pages", "publisher", "year", "isbn", "doi", "url"):
            if r.get(k):
                f[k] = str(r[k]).replace("–", "--")
        typ = {"book": "book", "article": "article", "web": "misc"}[r["kind"]]
        out.append(f"@{typ}{{{r['key']},\n" + ",\n".join(f"  {k} = {{{v}}}" for k, v in f.items()) + "\n}")
    return "\n\n".join(out) + "\n"


def _song():
    st.subheader("論文の要点: 落下の前に起きた2種類のゆれ")
    st.caption("Song, Kim, Kwon, Choi (2022) の内容をまとめたもの.")
    st.markdown(
        "**調べ方** 橋のまわりの空気の流れの方程式と, つり橋の運動の方程式を連立し, スーパーコンピューターで解いた. 空間を約 $134$ 億個の点に分け, 事故の日と同じ風速 $18$ m/s の風を, 静止した橋に当てるところから計算を始めている.")
    st.markdown(
        "| | はじめのゆれ | 落下の直前のゆれ |\n|:-:|:-:|:-:|\n"
        "| 動き | 上下 | ねじれ |\n"
        "| 波長(計算) | 橋の長さの $\\dfrac15$ | 橋の長さと同じ |\n"
        "| 振動数(計算) | $0.78$ Hz | $0.19$ Hz |\n"
        "| 振動数(1941年の報告書の値) | $0.60$〜$0.63$ Hz | $0.18$ Hz, $0.23$ Hz |\n"
        "| 原因 | 渦の周期的な放出との同調 | 自励振動(フラッター) |\n"
        "| 大きくなり方 | やがて頭打ちになる | 指数関数的に大きくなる |")
    st.caption("報告書のねじれの振動数は, 論文の中で2通りの値が引用されている.")
    st.markdown(
        "- **上下のゆれ**は, 橋げたの後ろにできる渦が周期的に離れていく振動数と, 橋の固有振動数の1つが近いために起こる. この部分は, コラムの前半の「共振」に近い.\n"
        "- **ねじれのゆれ**の振動数は, 静止した橋から渦が離れる振動数と大きくちがう. 橋がねじれると, その動きに合わせて新しい渦ができ, 渦の力がさらにねじれを大きくする. つまり, 単純な共振ではない.\n"
        "- 上下のゆれが続いているときに風を止めると, ねじれは大きくならなかった(ただし, 上下のゆれのエネルギーがあまり大きくない場合). 逆に, 上下に動けないようにしても, 風があればねじれは起きた.\n"
        "- 風速を変えると, $8$ m/s ではねじれが育たず, $9$ m/s では指数関数的に育った. 境目となる風速がこの間にある.")
    st.info("ねじれの角を $\\theta$ とすると, 小さなゆれのうちは $\\dfrac{d^2\\theta}{dt^2}+2\\gamma\\dfrac{d\\theta}{dt}+\\omega^2\\theta=0$ で $\\gamma<0$ となった場合にあたると考えられる. 解は $e^{-\\gamma t}$ がかかった振動なので, 指数関数的に大きくなる. これが, コラムの後半の最も簡単なモデルである. (この対応づけは, このアプリの説明であり, 論文のモデルはずっと複雑である.)")
    st.markdown(
        "**読むときの注意** この計算では, 空気のねばりの大きさを実際より大きくし, 構造そのものの抵抗を省いている. また, 風の力を使わず, 橋の構造の非線形性だけでねじれを説明する研究(Arioli, Gazzola など)もある. 1940年の事故は, 今も研究されている.")


def page():
    st.title("参考文献")
    st.caption("教科書, 演習書, モノグラフシリーズ, 物理の教科書, 応用の文献, 学科での応用の文献と, コラムで取り上げた話題の文献. 書誌は2027年1月に確認した.")
    for name, refs in REFS.items():
        st.header(name)
        st.markdown("\n".join(f"- {line(r)}  \n  {r['note']}" for r in refs))
        if name.startswith("タコマ"):
            _song()
    st.header("BibTeX")
    allr = [r for rs in REFS.values() for r in rs]
    st.download_button("BibTeX(refs.bib)をダウンロード", bibtex(allr), file_name="refs.bib", mime="text/plain", key="rf_bib")
    st.caption("LaTeX のレポートで文献を引用するときに使う. 日本語の文献があるので, pBibTeX か upBibTeX で処理する.")
