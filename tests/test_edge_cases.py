"""What test_matrices.py leaves out. Run with: python -m unittest discover tests

A test marked expectedFailure describes a known bug. Remove the mark together with the bug.
"""
import pathlib
import sys
import unittest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))
import matrices

A = [[1, 2, 3], [4, 5, 6]]


class EdgeCases(unittest.TestCase):
    def test_the_input_is_not_changed(self):
        before = [row[:] for row in A]
        matrices.add(A, A), matrices.subtract(A, A), matrices.multiply(A, [[1], [1], [1]]), matrices.tensor_product(A, A)
        self.assertEqual(A, before)

    def test_result_rows_are_independent(self):
        for result in (matrices.multiply([[1], [1]], [[2, 3]]), matrices.tensor_product([[1], [1]], [[2, 3]])):
            result[0][0] = 99
            self.assertEqual(result[1], [2, 3])

    def test_shape_of_the_tensor_product(self):
        result = matrices.tensor_product(A, [[1, 2]])
        self.assertEqual((len(result), len(result[0])), (2, 6))
        self.assertEqual(result[0], [1, 2, 2, 4, 3, 6])

    def test_subtract_undoes_add(self):
        B = [[0.5, -2, 7], [0, 1, -1]]
        self.assertEqual(matrices.subtract(matrices.add(A, B), B), A)

    @unittest.expectedFailure
    def test_known_bug_uneven_rows_are_refused(self):
        # Only the first row is measured, so the 9 disappears without a word
        with self.assertRaises(ValueError):
            matrices.add([[1, 2], [3, 4, 9]], [[1, 2], [3, 4]])

    @unittest.expectedFailure
    def test_known_bug_empty_matrices_are_refused_politely(self):
        with self.assertRaises(ValueError):  # now an IndexError
            matrices.add([], [])


if __name__ == "__main__":
    unittest.main()
