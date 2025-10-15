import unittest

class Calc(unittest.TestCase):
    def setUp(self):
        print("Setup is called")
        self.a = 10
    
    def tearDown(self):
        print("teardown is called")

class Calc_1():
    def test_multi(self):
        print(f"The Value of Calc_1 is {self.a * 2}")

class Calc_2():
    def test_add(self):
        print(f"The value of Calc_2 is {self.a + 5}")

print(__name__)
if __name__ == "__main__":
    unittest.main(verbosity=2)