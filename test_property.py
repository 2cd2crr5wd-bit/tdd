import unittest
from hypothesis import given
from hypothesis import strategies as st
from main import find_max


class TestFindMaxProperty(unittest.TestCase):

    # 空でない整数のリストを生成する
    @given(st.lists(st.integers(), min_size=1))
    def test_property(self, xs):
        original = xs.copy()
        result = find_max(xs)

        # 戻り値が元のリストに含まれること
        self.assertIn(result, original)

        # 戻り値がすべての要素以上であること
        self.assertTrue(all(result >= x for x in original))

        # 入力リストが変更されていないこと
        self.assertEqual(xs, original)


if __name__ == "__main__":
    unittest.main()
