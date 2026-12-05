
import unittest
from app import add_numbers, greet


class TestApp(unittest.TestCase):

    def test_add_numbers(self):
        self.assertEqual(add_numbers(2, 3), 6)

    def test_greet(self):
        self.assertEqual(greet("Sam"), "Hello, Sam!")


if __name__ == "__main__":
    unittest.main()
