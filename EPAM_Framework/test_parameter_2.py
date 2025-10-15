import pytest

def process(a):
    value = a%2
    return value

@pytest.mark.parametrize('a',(2,4,6,8,10))
def test_one_case(a):
    assert process(a) == 0
    print(f"\nThe given Values : {a}: Even numbers")

@pytest.mark.parametrize('a',(3,6,9,10))
def test_two_case(a):
    assert process(a) != 0
    print(f"\nthe given value : {a}")

@pytest.mark.slow
@pytest.mark.parametrize('a',(3,6,9,10))
def test_slow_case(a):
    assert process(a) != 0
    print(f"\nthe given value : {a}")

