import unittest
from sorter import sort

class TestSortFunction(unittest.TestCase):

  def test_standard_package(self):
    self.assertEqual(sort(50, 40, 30, 10), "STANDARD")
  
  def test_heavy_package(self):
    self.assertEqual(sort(50, 40, 30, 25), "SPECIAL")
  
  def test_bulky_package(self):
    self.assertEqual(sort(160, 100, 100, 10), "SPECIAL")
  
  def test_rejected_package(self):
    self.assertEqual(sort(200, 200, 200, 25), "REJECTED")
  
  def test_zero_dimension(self):
    with self.assertRaises(ValueError):
      sort(0, 40, 30, 10)
  
  def test_negative_mass(self):
    with self.assertRaises(ValueError):
      sort(50, 40, 30, -1)

if __name__ == '__main__':
  unittest.main()