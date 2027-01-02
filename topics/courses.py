"""科目の名前・学年(演習プリントの見出しに使う)"""
from dataclasses import dataclass
from datetime import datetime, timedelta, timezone


@dataclass(frozen=True)
class Course:
    name: str
    grade: int
    textbook: str

    @property
    def class_line(self):
        """LaTeX の本体の \\author に入れる行"""
        return rf"{self.grade}年M, E, C, T工学科 \hspace{{10truemm}}番\ 氏名\hspace{{50truemm}}"


IIA = Course("数学IIA", 2, "新微分積分I 改訂版")
IIIA = Course("数学IIIA", 3, "新微分積分II 改訂版")
IIIB = Course("数学IIIB", 3, "新微分積分II 改訂版")
IV = Course("数学IV", 4, "新微分積分II 改訂版")


def nendo(now=None):
    """今の年度(日本時間で, 4月始まり)"""
    now = now or datetime.now(timezone(timedelta(hours=9)))
    return f"令和{now.year - (now.month < 4) - 2018}年度"
