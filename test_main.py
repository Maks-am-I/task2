import unittest

from main import task_1, task_2, task_3


class ArrayTests(unittest.TestCase):
    def test_tasks(self):
        a = [1, 2, 2, 3, 4, 5, 5]
        b = [1, 1, 2, 3, 6]
        self.assertEqual(task_1(a, b), [1])
        self.assertEqual(task_2(a, b), [4, 5, 5])
        self.assertEqual(task_3(a, b), [3])

    def test_empty(self):
        for task in (task_1, task_2, task_3):
            self.assertEqual(task([], [1]), [])


if __name__ == '__main__':
    unittest.main()
