import unittest
from calcul import addition

class TestCalcul(unittest.TestCase):
    def test_addition_correcte(self):
        self.assertEqual(addition(2, 3), 5)
        
    def test_addition_negatifs(self):
        self.assertEqual(addition(-1, -1), -2)

if __name__ == '__main__':
    unittest.main()
