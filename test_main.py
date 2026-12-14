import unittest
from main import find_max

class TestFindMax(unittest.TestCase):
    def test_single(self):
        self.assertEqual(find_max([3]), 3)

if __name__ == "__main__":
    unittest.main()
