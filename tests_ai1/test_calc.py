"""AI 1 (Claude) бичсэн pytest тестүүд: calc.py-гийн спецификацаас."""
import pytest

import calc


# ---------------------------------------------------------------- letter_grade
@pytest.mark.parametrize(
    "score, expected",
    [
        (100, "A"),
        (90, "A"),
        (89.99, "B"),
        (80, "B"),
        (79.99, "C"),
        (70, "C"),
        (69.99, "D"),
        (60, "D"),
        (59.99, "F"),
        (0, "F"),
    ],
)
def test_letter_grade_boundaries(score, expected):
    assert calc.letter_grade(score) == expected


@pytest.mark.parametrize("score", [-0.01, -1, 100.01, 101, 1000])
def test_letter_grade_out_of_range_raises(score):
    with pytest.raises(ValueError):
        calc.letter_grade(score)


# ------------------------------------------------------------------------- gpa
@pytest.mark.parametrize(
    "scores, expected",
    [
        ([100], 4.0),
        ([0], 0.0),
        ([90, 90], 4.0),
        ([95, 85, 75, 65, 55], 2.0),
        ([95, 55], 2.0),
        ([85, 75], 2.5),
    ],
)
def test_gpa_values(scores, expected):
    assert calc.gpa(scores) == pytest.approx(expected)


def test_gpa_empty_raises():
    with pytest.raises(ValueError):
        calc.gpa([])


def test_gpa_invalid_score_raises():
    with pytest.raises(ValueError):
        calc.gpa([95, 101])


# ----------------------------------------------------------------- scholarship
@pytest.mark.parametrize(
    "gpa_val, credits, violation, expected",
    [
        (3.8, 15, False, 100),
        (4.0, 30, False, 100),
        (3.8, 14, False, 70),
        (3.79, 15, False, 70),
        (3.4, 12, False, 70),
        (3.4, 11, False, 50),
        (3.39, 12, False, 50),
        (3.0, 0, False, 50),
        (2.99, 20, False, 0),
        (0, 0, False, 0),
        (4.0, 30, True, 0),
        (3.8, 15, True, 0),
    ],
)
def test_scholarship_amounts(gpa_val, credits, violation, expected):
    assert calc.scholarship(gpa_val, credits, violation) == expected


@pytest.mark.parametrize(
    "gpa_val, credits",
    [(-0.1, 10), (4.1, 10), (3.0, -1)],
)
def test_scholarship_invalid_input_raises(gpa_val, credits):
    with pytest.raises(ValueError):
        calc.scholarship(gpa_val, credits, False)


def test_scholarship_accepts_gpa_and_credit_limits():
    assert calc.scholarship(0, 0, False) == 0
    assert calc.scholarship(4, 0, False) == 50


# ----------------------------------------------------------------- total_score
@pytest.mark.parametrize(
    "args, expected",
    [
        ((0, 0, 0, 0, 0), 0),
        ((10, 40, 10, 10, 30), 100),
        ((5, 20, 5, 5, 15), 50),
        ((10, 0, 0, 0, 0), 10),
        ((0, 40, 0, 0, 0), 40),
        ((0, 0, 0, 0, 30), 30),
    ],
)
def test_total_score_valid(args, expected):
    assert calc.total_score(*args) == expected


# Нуугдсан алдаа: calc.py лабын дээд хязгаарыг 40 биш 50 гэж шалгадаг.
# Эдгээр тест спекийг зөв баримталсан (код буруу) тул УСТГАХГҮЙ, xfail тавина.
LAB_BUG = pytest.mark.xfail(
    strict=True,
    reason="calc.py: lab > 50 гэж шалгадаг, спек lab 0-40 (lab 41..50 ValueError өгөх ёстой)",
)


@pytest.mark.parametrize(
    "args",
    [
        (-1, 0, 0, 0, 0),
        (0, -1, 0, 0, 0),
        (0, 0, -1, 0, 0),
        (0, 0, 0, -1, 0),
        (0, 0, 0, 0, -1),
        (11, 0, 0, 0, 0),
        pytest.param((0, 41, 0, 0, 0), marks=LAB_BUG),
        pytest.param((0, 50, 0, 0, 0), marks=LAB_BUG),
        (0, 0, 11, 0, 0),
        (0, 0, 0, 11, 0),
        (0, 0, 0, 0, 31),
    ],
    ids=[
        "att<0", "lab<0", "quiz1<0", "quiz2<0", "exam<0",
        "att=11", "lab=41", "lab=50", "quiz1=11", "quiz2=11", "exam=31",
    ],
)
def test_total_score_out_of_range_raises(args):
    with pytest.raises(ValueError):
        calc.total_score(*args)


def test_total_score_never_exceeds_100():
    assert calc.total_score(10, 40, 10, 10, 30) <= 100


# ---------------------------------------------- Давталт 1 (хэмжүүрээр, нэмэлт)
# Хамралт 100% тул дутуу мөр байхгүй. Үүний оронд баталгааг чангатгав:
# заагийн ойролцоох бутархай утга, гинжин тооцоо, лабын нэмэлт утгууд.
@pytest.mark.parametrize(
    "score, expected",
    [(89.999, "B"), (79.999, "C"), (69.999, "D"), (59.999, "F"), (99.99, "A")],
)
def test_letter_grade_just_below_thresholds(score, expected):
    assert calc.letter_grade(score) == expected


def test_gpa_mixed_boundary_scores():
    assert calc.gpa([89.99, 90]) == pytest.approx(3.5)


@pytest.mark.parametrize(
    "args, expected",
    [
        ((1, 2, 3, 4, 5), 15),
        ((10, 10, 10, 10, 10), 50),
        ((7, 33, 9, 2, 28), 79),
        ((10, 40, 10, 10, 29), 99),
    ],
)
def test_total_score_is_sum_of_parts(args, expected):
    assert calc.total_score(*args) == expected


@LAB_BUG
@pytest.mark.parametrize("lab", [45, 49])
def test_total_score_lab_above_40_raises(lab):
    with pytest.raises(ValueError):
        calc.total_score(0, lab, 0, 0, 0)
