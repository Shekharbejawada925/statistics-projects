import unittest

import numpy as np
import pandas as pd

from analysis import COLUMNS, correlations, prepare, simulate


class SchoolTests(unittest.TestCase):
    def test_validity_and_outlier(self):
        rows = [(2, 0), (3, 2), (4, 3), (5, 4)] * 4
        rows += [(0, 0), (2, 3), (3, -1), (None, 1), (99, 50), (2.5, 1)]
        staffed, trimmed, _ = prepare(pd.DataFrame(rows, columns=COLUMNS))
        self.assertEqual((len(staffed), len(trimmed)), (17, 16))
        self.assertEqual((trimmed.trained_comp == 0).sum(), 4)

    def test_undefined_and_negative(self):
        x = np.array([[2, 2], [2, 3], [2, 3]])
        y = np.array([[0, 1], [1, 1], [1, 0]])
        np.testing.assert_allclose(correlations(x, y), [np.nan, np.nan, -1])

    def test_paired_sampling_across_batches(self):
        frame = pd.DataFrame([(1, 0), (2, 1), (3, 2)], columns=COLUMNS)
        table = simulate(frame, 513)
        np.testing.assert_allclose(table.mean_r, 1)
        np.testing.assert_allclose(table.theoretical_se, np.sqrt(2/3/table.n))
        self.assertTrue(table.undefined_pct.iloc[0] > 0)
