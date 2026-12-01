import unittest

from day_1 import part_1, part_2
class TestDay1(unittest.TestCase):
    def test_part_1(self):
        numbers = [57,57,55,57,76,78,57,45,43,78,43,76,43,78,57,45,57,76,43,43,76]
        most_popular = part_1.find_most(numbers)
        expected_most_popular = [76,57,43]
        answer = part_1.find_result(numbers)
        expected_answer = 186276
        self.assertCountEqual(most_popular, expected_most_popular)
        self.assertEqual(answer, expected_answer)

    def test_part_2(self):
        numbers = [57,57,55,57,76,78,57,45,43,78,43,76,43,78,57,45,57,76,43,43,76]
        least_popular = part_2.find_least(numbers)
        expected_least_popular = [45,78,55]
        answer = part_2.find_result(numbers)
        expected_answer = 193050
        self.assertCountEqual(least_popular, expected_least_popular)
        self.assertEqual(answer, expected_answer)






if __name__ == '__main__':
    unittest.main()
