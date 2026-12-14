import unittest
from main import find_max

class TestFindMax(unittest.TestCase):

    # 要素が1つの場合
    def test_single(self):
        self.assertEqual(find_max([3]), 3)

    # 要素が複数ある場合
    def test_multiple(self):
        self.assertEqual(find_max([1, 5, 3]), 5)

    # 空のリストの場合
    def test_empty(self):
        with self.assertRaises(ValueError):
            find_max([])

if __name__ == "__main__":
    unittest.main()
