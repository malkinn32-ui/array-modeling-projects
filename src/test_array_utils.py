import unittest
from array_utils import binary_search, find_min_max, insertion_sort, simulate_galton_board, sum_and_avg


class TestArrayUtils(unittest.TestCase):

  def test_binary_search_found_and_missing(self):
    data = [2, 5, 8, 12, 16, 23, 38]
    self.assertEqual(binary_search(data, 23), 5)
    self.assertEqual(binary_search(data, 99), -1)

  def test_insertion_sort(self):
    self.assertEqual(insertion_sort([5, -1, 4, 2, 0]), [-1, 0, 2, 4, 5])
    self.assertEqual(insertion_sort([]), [])

  def test_find_min_max(self):
    self.assertEqual(find_min_max([10, -5, 42, 7]), (-5, 1, 42, 2))

  def test_sum_and_avg(self):
    total, avg = sum_and_avg([10, 20, 30])
    self.assertEqual(total, 60)
    self.assertAlmostEqual(avg, 20.0)

  def test_galton_board_conservation(self):
    bins = simulate_galton_board(rows=10, balls=500)
    self.assertEqual(len(bins), 11)
    self.assertEqual(sum(bins), 500)


if __name__ == "__main__":
  unittest.main(argv=[""], exit=False)
