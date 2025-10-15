import pytest
import sys

def even_odd(n):
    if n%2==0:
        return "Even"
    else:
        return "Odd"
@pytest.mark.regression
def test_even():
    assert even_odd(20) == "Even"
    print(f"Entered value is - {20} Even")
def test_odd():
    assert even_odd(17) == "Odd"
    print("Entered VAlue is Odd")

@pytest.mark.skip(reason="NOT VALID")
def test_netural():
    assert even_odd(1) == "not valid"
    print("Not valid")

@pytest.mark.skipif(sys.platform =="win32",reason="Its run on this verison")
def test_fail():
    assert even_odd(0) == "Natural"
