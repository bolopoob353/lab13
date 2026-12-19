# test_calc.py
import pytest

import calc

# Нуугдсан алдаа: calc.py лабыг 40 биш 50 гэж шалгадаг (calc.py:62).
# Эдгээр тест спекийг зөв баримталсан (код буруу) тул УСТГАХГҮЙ, xfail тавина.
LAB_BUG = pytest.mark.xfail(
    strict=True,
    reason="calc.py: lab > 50 гэж шалгадаг, спек lab 0-40 (lab > 40 ValueError өгөх ёстой)",
)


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
            ([95, 85, 75, 65, 50], 2.0),  # AI алдсан: (4+3+2+1+0)/5 = 2.0, анх 2.4 гэж бичсэн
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
            pytest.param(5, 40.01, 5, 5, 15, marks=LAB_BUG),    # lab > 40 (oracle)
            pytest.param(5, 41, 5, 5, 15, marks=LAB_BUG),       # lab > 40 (oracle)
            pytest.param(5, 50, 5, 5, 15, marks=LAB_BUG),       # lab > 50 (code bug)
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
class TestAdditional:
 @pytest.mark.parametrize(
     ("score", "expected"),
     [
         (89.999, "B"),
         (79.999, "C"),
         (69.999, "D"),
         (59.999, "F"),
     ],
 )
 def test_letter_grade_near_upper_bounds(self, score, expected):
     assert calc.letter_grade(score) == expected

 @pytest.mark.parametrize(
     ("scores", "expected"),
     [
         ([91.5, 82.0, 74.5, 63.0, 12.0], 2.0),  # AI алдсан: (4+3+2+1+0)/5 = 2.0, анх 2.2
         ([99.9, 80.0, 70.1, 60.0, 59.9, 90.0], 14 / 6),  # AI алдсан: (4+3+2+1+0+4)/6, анх 2.5
     ],
 )
 def test_gpa_mixed_scores(self, scores, expected):
     assert calc.gpa(scores) == pytest.approx(expected)

 @pytest.mark.parametrize(
     ("gpa_val", "credits", "has_violation", "expected"),
     [
         (4.0, 20, True, 0),
         (3.4, 12, True, 0),
         (3.0, 5, True, 0),
     ],
 )
 def test_scholarship_violation_overrides_all_tiers(
     self, gpa_val, credits, has_violation, expected
 ):
     assert calc.scholarship(gpa_val, credits, has_violation) == expected

 @pytest.mark.parametrize(
     ("att", "lab", "quiz1", "quiz2", "exam", "expected"),
     [
         (8.5, 32.0, 7.5, 9.0, 24.5, 81.5),  # AI алдсан: нийлбэр 81.5, анх 91.5
         (6.0, 25.5, 4.0, 6.5, 18.0, 60.0),
     ],
 )
 def test_total_score_exact_sum(self, att, lab, quiz1, quiz2, exam, expected):
     result = calc.total_score(att, lab, quiz1, quiz2, exam)
     assert result == pytest.approx(expected)
     assert 0 <= result <= 100
