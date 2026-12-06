import unittest
from src.utils import add


class TestUtils(unittest.TestCase):

    def test_add(self):
        self.assertEqual(add(5, 3), 8)

    def test_add_negative(self):
        self.assertEqual(add(-5, 5), 0)

    def test_add_zero(self):
        self.assertEqual(add(10, 0), 10)


if __name__ == "__main__":
    unittest.main()