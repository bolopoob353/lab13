# AI 2: 

- AI:Gemini ai
- Загвар: gemini
- Огноо: 2026-12-20

## Prompt

"Энэ Python модульд орчин үеийн pytest тестүүд бич: зааг утгууд, алдааны замууд,
parametrize ашигла. Спецификаци нь docstring-д бий. Тестүүдийг `import calc`
хэрэглэж, ганц test_calc.py файл болгон өг. calc.py-г өөрчлөхгүй.



"""
Лаб 13-ын бай модуль — тэтгэлэг, дүнгийн тооцоолол (Лаб 9/11-ийн Java хувилбарын Python порт).

СПЕЦИФИКАЦИ (oracle):
  letter_grade(score): 90-100 -> "A", 80-89.99 -> "B", 70-79.99 -> "C",
                       60-69.99 -> "D", 0-59.99 -> "F"; гадуур бол ValueError.
  gpa(scores):         дүнгүүдийн голч (A=4, B=3, C=2, D=1, F=0);
                       хоосон жагсаалтад ValueError.
  scholarship(gpa_val, credits, has_violation):
                       зөрчилтэй бол 0; gpa>=3.8 ба credits>=15 бол 100;
                       gpa>=3.4 ба credits>=12 бол 70; gpa>=3.0 бол 50; бусад 0.
                       gpa 0-4, credits 0+ гадуур бол ValueError.
  total_score(att, lab, quiz1, quiz2, exam):
                       Хичээлийн онооны задаргаа: ирц 0-10, лаб 0-40,
                       сорил тус бүр 0-10, шалгалт 0-30; гадуур бол ValueError.
                       Буцаах утга ҮРГЭЛЖ 0-100 хооронд байна.

АНХААР: Модульд ЗОРИУДААР суулгасан алдаа бий — аль автомат арга олохыг ажиглана.
"""


def letter_grade(score):
    if score < 0 or score > 100:
        raise ValueError(f"Оноо 0-100 хооронд байх ёстой: {score}")
    if score >= 90:
        return "A"
    if score >= 80:
        return "B"
    if score >= 70:
        return "C"
    if score >= 60:
        return "D"
    return "F"


_POINTS = {"A": 4, "B": 3, "C": 2, "D": 1, "F": 0}


def gpa(scores):
    if not scores:
        raise ValueError("Дүнгүй голч бодох боломжгүй")
    return sum(_POINTS[letter_grade(s)] for s in scores) / len(scores)


def scholarship(gpa_val, credits, has_violation):
    if gpa_val < 0 or gpa_val > 4 or credits < 0:
        raise ValueError("Буруу оролт")
    if has_violation:
        return 0
    if gpa_val >= 3.8 and credits >= 15:
        return 100
    if gpa_val >= 3.4 and credits >= 12:
        return 70
    if gpa_val >= 3.0:
        return 50
    return 0


def total_score(att, lab, quiz1, quiz2, exam):
    if att < 0 or att > 10:
        raise ValueError("Ирц 0-10 хооронд")
    if lab < 0 or lab > 50:
        raise ValueError("Лаб 0-40 хооронд")
    if quiz1 < 0 or quiz1 > 10 or quiz2 < 0 or quiz2 > 10:
        raise ValueError("Сорил 0-10 хооронд")
    if exam < 0 or exam > 30:
        raise ValueError("Шалгалт 0-30 хооронд")
    return att + lab + quiz1 + quiz2 + exam


## Гаралт

calc.py модулийн docstring-д заасан спецификацид (oracle) үндэслэсэн орчин үеийн pytest тестүүдийг доорх ганц test_calc.py файлд нэгтгэлээ.

Илрүүлсэн зориудын алдаа (calc.py-д)
total_score() функц: Спецификацид лабораторийн оноо 0–40 байх ёстой боловч кодод if lab < 0 or lab > 50: гэж бичигдсэн байна. Иймд lab=45 болон lab=50 үед ValueError хүлээх тестүүд унаж (FAIL) уг алдааг илрүүлнэ.

Python
# test_calc.py
import pytest

import calc


class TestLetterGrade:
    @pytest.mark.parametrize(
        ("score", "expected"),
        [
            (0, "F"),
            (59.99, "F"),
            (60, "D"),
            (69.99, "D"),
            (70, "C"),
            (79.99, "C"),
            (80, "B"),
            (89.99, "B"),
            (90, "A"),
            (100, "A"),
            (85.5, "B"),
        ],
    )
    def test_boundaries_and_valid_scores(self, score, expected):
        assert calc.letter_grade(score) == expected

    @pytest.mark.parametrize("invalid_score", [-0.01, -1, -100, 100.01, 101, 150])
    def test_out_of_range_raises_value_error(self, invalid_score):
        with pytest.raises(ValueError):
            calc.letter_grade(invalid_score)


class TestGpa:
    @pytest.mark.parametrize(
        ("scores", "expected"),
        [
            ([100], 4.0),
            ([85], 3.0),
            ([75], 2.0),
            ([65], 1.0),
            ([0], 0.0),
            ([95, 85, 75, 65, 50], 2.4),
            ([90, 90, 90], 4.0),
        ],
    )
    def test_valid_gpa(self, scores, expected):
        assert calc.gpa(scores) == pytest.approx(expected)

    @pytest.mark.parametrize("empty_scores", [[], ()])
    def test_empty_scores_raises_value_error(self, empty_scores):
        with pytest.raises(ValueError):
            calc.gpa(empty_scores)

    @pytest.mark.parametrize("bad_scores", [[-1], [101], [90, -5]])
    def test_invalid_score_propagates_value_error(self, bad_scores):
        with pytest.raises(ValueError):
            calc.gpa(bad_scores)


class TestScholarship:
    @pytest.mark.parametrize(
        ("gpa_val", "credits", "has_violation", "expected"),
        [
            # Зөрчилтэй тохиолдолд үргэлж 0
            (4.0, 20, True, 0),
            (3.8, 15, True, 0),
            (3.5, 12, True, 0),
            (3.2, 10, True, 0),
            # 100% тэтгэлгийн зааг
            (3.8, 15, False, 100),
            (4.0, 18, False, 100),
            # Кредит дутвал 70% руу бууна
            (3.8, 14, False, 70),
            (3.9, 12, False, 70),
            # 70% тэтгэлгийн зааг
            (3.4, 12, False, 70),
            (3.79, 12, False, 70),
            # Кредит 12-оос бага бол 50% руу бууна
            (3.4, 11, False, 50),
            (3.6, 0, False, 50),
            # 50% тэтгэлгийн зааг
            (3.0, 0, False, 50),
            (3.39, 15, False, 50),
            # 0% тэтгэлгийн зааг
            (0.0, 0, False, 0),
            (2.99, 20, False, 0),
        ],
    )
    def test_boundaries_and_tiers(self, gpa_val, credits, has_violation, expected):
        assert calc.scholarship(gpa_val, credits, has_violation) == expected

    @pytest.mark.parametrize(
        ("gpa_val", "credits", "has_violation"),
        [
            (-0.01, 15, False),
            (4.01, 15, False),
            (3.5, -1, False),
            (-1.0, -5, True),
        ],
    )
    def test_invalid_inputs_raise_value_error(self, gpa_val, credits, has_violation):
        with pytest.raises(ValueError):
            calc.scholarship(gpa_val, credits, has_violation)


class TestTotalScore:
    @pytest.mark.parametrize(
        ("att", "lab", "quiz1", "quiz2", "exam", "expected"),
        [
            (0, 0, 0, 0, 0, 0),
            (10, 40, 10, 10, 30, 100),
            (10, 35, 8, 9, 28, 90),
            (5, 20, 5, 5, 15, 50),
        ],
    )
    def test_valid_boundaries(self, att, lab, quiz1, quiz2, exam, expected):
        total = calc.total_score(att, lab, quiz1, quiz2, exam)
        assert total == expected
        assert 0 <= total <= 100

    @pytest.mark.parametrize(
        ("att", "lab", "quiz1", "quiz2", "exam"),
        [
            (-1, 20, 5, 5, 15),      # att < 0
            (11, 20, 5, 5, 15),      # att > 10
            (5, -1, 5, 5, 15),       # lab < 0
            (5, 40.01, 5, 5, 15),    # lab > 40 (oracle)
            (5, 41, 5, 5, 15),       # lab > 40 (oracle)
            (5, 50, 5, 5, 15),       # lab > 50 (code bug)
            (5, 20, -1, 5, 15),      # quiz1 < 0
            (5, 20, 10.1, 5, 15),    # quiz1 > 10
            (5, 20, 5, -0.1, 15),    # quiz2 < 0
            (5, 20, 5, 11, 15),      # quiz2 > 10
            (5, 20, 5, 5, -1),       # exam < 0
            (5, 20, 5, 5, 30.1),     # exam > 30
        ],
    )
    def test_out_of_range_raises_value_error(self, att, lab, quiz1, quiz2, exam):
        with pytest.raises(ValueError):
            calc.total_score(att, lab, quiz1, quiz2, exam)
            
## Засвар

Эхний ажиллуулалт: 4 failed, 61 passed (results/pytest-ai2-before.txt),
Line 100.0%, Branch 100.0% (results/cov-ai2-before.json). Унасан тестийн
ангилал README-д.
