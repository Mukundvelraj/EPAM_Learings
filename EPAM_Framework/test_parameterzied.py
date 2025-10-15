import pytest
def add_num(a,b):
    return a+b

@pytest.mark.parametrize('a,b,expected',[(10,20,30), (30,40,70)])
def test_num(a,b,expected):
    assert add_num(a,b) == expected

# Second test — expected to fail intentionally
@pytest.mark.xfail(reason="Known issue: wrong expected value")
def test_add_should_fail():
    assert add_num(10, 20) == "Expected"

# This passes, so Pytest will FAIL it 
# Strict = True means - “I expect this test to fail. If it passes, treat it as a test failure.”
@pytest.mark.xfail(strict=False, reason="Tracking this bug")
def test_bug():
    assert add_num(10, 20) == 30 