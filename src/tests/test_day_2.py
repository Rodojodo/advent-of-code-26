import unittest

from day_2 import part_1, part_2
class TestDay2(unittest.TestCase):
    def test_part_1(self):
        program_1 = ['o','b','b','v','b']
        program_2 = ['r','o','y','g','b','v']
        program_3 = ['v','b','g','y','o','r']
        program_4 = ['v','v','v','v','v','v']
        expected_answer_1 = 16
        expected_answer_2 = 11
        expected_answer_3 = 30
        expected_answer_4 = 35
        self.assertEqual(part_1.find_distance(program_1), expected_answer_1)
        self.assertEqual(part_1.find_distance(program_2), expected_answer_2)
        self.assertEqual(part_1.find_distance(program_3), expected_answer_3)
        self.assertEqual(part_1.find_distance(program_4), expected_answer_4)

    def test_part_2(self):
        program_1 = ['r','y','b','r','y','b']
        program_2 = ['v','r','v','b','v','g']
        program_3 = ['g','r','o','o','v','y','y','o','y','o']
        program_4 = ['r','o','y','g','b','v','r','o','y','g','b','v','r','o','y','g','b','v']
        expected_dist_1 = 32
        expected_order_1 = ['r','r','b','b','y','y']
        expected_dist_2 = 33
        expected_order_2 = ['r','v','v','v','b','g']
        expected_dist_3 = 55
        expected_dist_4 = 103

        actual_order_1 = part_2.find_order(program_1)
        actual_order_2 = part_2.find_order(program_2)
        self.assertEqual(actual_order_1, expected_order_1)
        self.assertEqual(actual_order_2, expected_order_2)
        self.assertEqual(part_2.find_result(program_1), expected_dist_1)
        self.assertEqual(part_2.find_result(program_2), expected_dist_2)
        self.assertEqual(part_2.find_result(program_3), expected_dist_3)
        self.assertEqual(part_2.find_result(program_4), expected_dist_4)






if __name__ == '__main__':
    unittest.main()
