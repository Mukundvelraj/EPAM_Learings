import pytest

@pytest.fixture(scope='module')
def setup():
    print(f"\nhello - 1 from Module")
    yield 
    print(f"hello after from Module")

def test_module(setup):
    print("function 1")
def test_module1(setup):
    print("function 2")

@pytest.fixture(scope='function')
def setup1():
    print("from function before")
    yield
    print("from function after")

def test_function(setup1):
    print("Function")
def test_function1(setup1):
    print("Function")