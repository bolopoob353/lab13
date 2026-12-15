import pytest
from hypothesis import example, given, strategies as st

import calc

scores = st.floats(min_value=0, max_value=100, allow_nan=False)

# total_score-ийн спецификацийн дээд хязгаарууд
LIMITS = {"att": 10, "lab": 40, "quiz1": 10, "quiz2": 10, "exam": 30}
FIELDS = list(LIMITS)

# Бүх талбар хүчинтэй мужид
valid_args = st.fixed_dictionaries(
    {name: st.integers(0, hi) for name, hi in LIMITS.items()}
)


# 1. Гаралтын олонлог: letter_grade зөвхөн A,B,C,D,F буцаана
@given(score=scores)
def test_letter_grade_in_valid_set(score):
    assert calc.letter_grade(score) in {"A", "B", "C", "D", "F"}


# 2. Алдааны гэрээ: 0..100 гадуур бол ValueError
@given(
    score=st.one_of(
        st.floats(max_value=-0.001, allow_nan=False, allow_infinity=False),
        st.floats(min_value=100.001, allow_nan=False, allow_infinity=False),
    )
)
def test_letter_grade_out_of_range_raises(score):
    with pytest.raises(ValueError):
        calc.letter_grade(score)


# 3. Монотон: оноо өсөхөд дүн буурахгүй
@given(a=scores, b=scores)
def test_letter_grade_monotonic(a, b):
    order = "FDCBA"
    if a <= b:
        assert order.index(calc.letter_grade(a)) <= order.index(calc.letter_grade(b))


# 4. Муж/инвариант: голч үргэлж 0..4
@given(st.lists(scores, min_size=1))
def test_gpa_in_range(xs):
    assert 0 <= calc.gpa(xs) <= 4


# 5. Метаморф: жагсаалтын дарааллыг өөрчилбөл голч өөрчлөгдөхгүй
@given(st.lists(scores, min_size=1))
def test_gpa_order_invariant(xs):
    assert calc.gpa(xs) == pytest.approx(calc.gpa(list(reversed(xs))))


# 6. Дүрэм: зөрчилтэй бол тэтгэлэг үргэлж 0
@given(g=st.floats(min_value=0, max_value=4), c=st.integers(min_value=0, max_value=30))
def test_scholarship_violation_is_zero(g, c):
    assert calc.scholarship(g, c, True) == 0


# 7. Гаралтын олонлог: тэтгэлэг зөвхөн 0, 50, 70, 100
@given(
    g=st.floats(min_value=0, max_value=4),
    c=st.integers(min_value=0, max_value=30),
    v=st.booleans(),
)
def test_scholarship_valid_values(g, c, v):
    assert calc.scholarship(g, c, v) in {0, 50, 70, 100}


# 8. Монотон: gpa өндөр байх тусам тэтгэлэг буурахгүй
@given(
    g1=st.floats(min_value=0, max_value=4),
    g2=st.floats(min_value=0, max_value=4),
    c=st.integers(min_value=0, max_value=30),
)
def test_scholarship_monotonic_in_gpa(g1, g2, c):
    lo, hi = min(g1, g2), max(g1, g2)
    assert calc.scholarship(lo, c, False) <= calc.scholarship(hi, c, False)


# 9. Муж/инвариант: хүчинтэй оролтод total_score үргэлж 0..100
@given(args=valid_args)
def test_total_score_valid_range(args):
    assert 0 <= calc.total_score(**args) <= 100


# 10. Алдааны гэрээ (доод заг): НЭГ талбар 0-ээс доош, бусад нь хүчинтэй
@given(
    field=st.sampled_from(FIELDS),
    offset=st.integers(1, 20),
    base=valid_args,
)
def test_total_score_rejects_below_range(field, offset, base):
    args = dict(base)
    args[field] = -offset
    with pytest.raises(ValueError):
        calc.total_score(**args)


# 11. Алдааны гэрээ (дээд заг): НЭГ талбар спекийн дээд хязгаараас дээш, бусад нь хүчинтэй
@pytest.mark.xfail(
    strict=True,
    reason="Нуугдсан алдаа: total_score лаб-ийн дээд хязгаарыг 40 биш 50 гэж "
    "шалгадаг (lab=41 ValueError өгөх ёстой, гэтэл өгөхгүй)",
)
@example(
    field="lab",
    offset=1,
    base={"att": 0, "lab": 0, "quiz1": 0, "quiz2": 0, "exam": 0},
)
@given(
    field=st.sampled_from(FIELDS),
    offset=st.integers(1, 20),
    base=valid_args,
)
def test_total_score_rejects_above_range(field, offset, base):
    args = dict(base)
    args[field] = LIMITS[field] + offset
    with pytest.raises(ValueError):
        calc.total_score(**args)
