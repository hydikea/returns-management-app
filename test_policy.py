import unittest
from app import eligible

class PolicyTest(unittest.TestCase):
    def test_boundaries(self):
        for limit in (30,45):
            for age, expected in [(-1,False),(0,True),(limit,True),(limit+1,False)]:
                with self.subTest(limit=limit, age=age):
                    self.assertEqual(eligible(age, limit), expected)
