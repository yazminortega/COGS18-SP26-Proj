"""Unit tests to test functionality of project.
"""

import unittest
from module import CoffeeLog

class TestCoffeeLog(unittest.TestCase):

    def setUp(self):
        # runs before every test - creates a fresh CoffeeLog
        self.log = CoffeeLog()
        self.log.add_coffee("Ethiopian", "light", 5)
        self.log.add_coffee("Colombian", "medium", 3)

    def test_add_coffee(self):
        # tests that add_coffee adds an entry to the log
        self.assertEqual(len(self.log.log), 2)

    def test_get_top_rated(self):
        # tests that get_top_rated returns highest rated coffee
        result = self.log.get_top_rated()
        self.assertEqual(result[0]['name'], "Ethiopian")

    def test_recommend(self):
        # tests that recommend returns coffees matching roast
        result = self.log.recommend("light")
        self.assertEqual(result[0]['name'], "Ethiopian")

if __name__ == '__main__':
    unittest.main()



                 
    