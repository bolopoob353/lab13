#  This file was automatically generated using Pynguin.

import pytest
import sys
import calc

calc_ = sys.modules["calc"]


def test_0():
    with pytest.raises(ValueError):
        calc_.gpa(scores=(False, -1228, 3.4))


def test_1():
    var_24 = True
    var_34 = calc_.scholarship(gpa_val=var_24, credits=var_24, has_violation=False)
    assert var_34 == 0


def test_2():
    with pytest.raises(ValueError):
        calc_.total_score(att=True, lab=-936, quiz1="7wtLTvc", quiz2=b"\x86", exam=None)


def test_3():
    var_24 = calc_.gpa(scores=[False])
    assert var_24 == pytest.approx(0.0, abs=0.01, rel=0.01)


def test_4():
    var_0 = int
    with pytest.raises(ValueError):
        calc_.total_score(att=1267.23, lab=var_0, quiz1={}, quiz2=None, exam=var_0)


def test_5():
    var_24 = False
    var_34 = calc_.scholarship(
        gpa_val=var_24, credits=var_24, has_violation=complex(596.4143098, -1194.629195)
    )
    assert var_34 == 0
    var_36 = calc_.total_score(
        att=var_34, lab=var_24, quiz1=True, quiz2=var_24, exam=var_34
    )
    assert var_36 == 1
    with pytest.raises(ValueError):
        calc_.gpa(scores={})


def test_6():
    var_24 = True
    var_32 = hash
    var_33 = calc_.scholarship(gpa_val=var_24, credits=var_24, has_violation=False)
    assert var_33 == 0
    var_34 = calc_.scholarship(gpa_val=True, credits=var_24, has_violation=var_32)
    assert var_34 == 0
    with pytest.raises(ValueError):
        calc_.scholarship(gpa_val=-895.78, credits=var_32, has_violation=())


def test_7():
    with pytest.raises(ValueError):
        calc_.gpa(scores=b"\x08z\xc6)n\xf9:")


def test_8():
    var_24 = True
    var_34 = calc_.scholarship(
        gpa_val=var_24, credits=var_24, has_violation=complex(596.4143098, -1194.629195)
    )
    assert var_34 == 0
    var_36 = calc_.total_score(
        att=var_34, lab=var_24, quiz1=True, quiz2=var_24, exam=var_34
    )
    assert var_36 == 3


def test_9():
    with pytest.raises(ValueError):
        calc_.scholarship(gpa_val=1266, credits={}, has_violation=[-1773.44, -1666.99])


def test_10():
    with pytest.raises(ValueError):
        calc_.gpa(scores=b"S\t\xff\xf0\xf4\xb6bCo\xc1\x9a;\xfd")


def test_11():
    with pytest.raises(ValueError):
        calc_.scholarship(gpa_val=False, credits=-1614, has_violation=-5525.33)


def test_12():
    var_18 = hash
    with pytest.raises(ValueError):
        calc_.total_score(
            att=-1400,
            lab=var_18,
            quiz1=var_18,
            quiz2=var_18,
            exam=complex(-323.8, -1864.21),
        )


def test_13():
    with pytest.raises(ValueError):
        calc_.gpa(scores=b'"3bN4QS\xec\x11=1#')


@pytest.mark.xfail(strict=True)
def test_14():
    var_24 = calc_.gpa(scores=b"D")
    assert var_24 == pytest.approx(1.0, abs=0.01, rel=0.01)
    var_34 = tuple
    calc_.gpa(scores=var_34)


def test_15():
    var_24 = True
    with pytest.raises(ValueError):
        calc_.total_score(
            att=3.0, lab=var_24, quiz1=1748.66, quiz2=var_24, exam=["&h3x9bjZ\t\x0bx:"]
        )


def test_16():
    var_24 = True
    var_43 = calc_.scholarship(gpa_val=3.8, credits=var_24, has_violation=None)
    assert var_43 == 50


def test_17():
    var_24 = True
    var_39 = calc_.scholarship(
        gpa_val=var_24, credits=var_24, has_violation=complex(596.4143098, -1194.629195)
    )
    assert var_39 == 0
    with pytest.raises(ValueError):
        calc_.total_score(att=False, lab=var_39, quiz1=var_39, quiz2=136.23, exam=repr)


def test_18():
    var_24 = True
    var_48 = calc_.scholarship(
        gpa_val=var_24, credits=var_24, has_violation=complex(596.4143098, -1194.629195)
    )
    assert var_48 == 0
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_24, lab=var_48, quiz1=-2625.98, quiz2=None, exam=["#", "[l+tL`"]
        )


def test_19():
    var_24 = True
    var_60 = lambda *args, **kwargs: "A-Шалгалт 0-30 хооронд-C"
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_24,
            lab=170,
            quiz1={"r\t+@7lT0T['O:To<NUM", True},
            quiz2=var_60,
            exam=var_60,
        )


def test_20():
    var_24 = False
    var_47 = calc_.scholarship(gpa_val=3.8, credits=var_24, has_violation=None)
    assert var_47 == 50
    var_52 = calc_.scholarship(gpa_val=True, credits=var_24, has_violation=set())
    var_53 = calc_.total_score(
        att=var_52, lab=var_24, quiz1=True, quiz2=var_24, exam=var_52
    )
    assert var_53 == 1
    with pytest.raises(ValueError):
        calc_.total_score(att=var_52, lab=True, quiz1=var_53, quiz2=var_52, exam=139)


def test_21():
    var_24 = True
    var_59 = calc_.scholarship(gpa_val=3.8, credits=var_24, has_violation=None)
    assert var_59 == 50
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_24,
            lab=False,
            quiz1=True,
            quiz2=-1614,
            exam=b"\x19\x83\x8c\x89\xa4\x98\xc6\x0f\xa8\x16\xc6\xd7",
        )


def test_22():
    var_24 = True
    var_69 = calc_.scholarship(gpa_val=3.8, credits=var_24, has_violation=None)
    assert var_69 == 50
    var_70 = calc_.scholarship(gpa_val=True, credits=var_24, has_violation=set())
    assert var_70 == 0
    calc_.scholarship(gpa_val=3.8, credits=var_24, has_violation=None)
    var_75 = calc_.scholarship(gpa_val=3.4, credits=var_69, has_violation=None)
    assert var_75 == 70


def test_23():
    var_24 = 1009.22
    var_47 = calc_.scholarship(gpa_val=3.8, credits=var_24, has_violation=None)
    assert var_47 == 100
    var_52 = calc_.scholarship(gpa_val=True, credits=var_24, has_violation=set())
    assert var_52 == 0
    with pytest.raises(ValueError):
        calc_.total_score(att=var_52, lab=var_24, quiz1=True, quiz2=var_24, exam=var_52)
