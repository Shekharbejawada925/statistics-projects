"""Run from the project directory with python -m unittest -v."""

import unittest
from dataclasses import replace
from decimal import Decimal as D
from statistics import median
from xml.etree import ElementTree

from figures import correlations, grants
from summarize import HERE, load_grants, load_groups


class SamplingTests(unittest.TestCase):
    def setUp(self):
        self.groups = load_groups()

    def test_precision_and_endpoints(self):
        self.assertEqual([g.width for g in self.groups], [D(".667"), D(".215"), D(".279")])
        first, _, last = self.groups
        self.assertEqual(round(100 * (1 - last.width / first.width), 1), D("58.2"))

    def test_figure_medians(self):
        self.assertEqual([median(g.pearson) for g in self.groups],
                         [D(".98"), D(".95"), D(".93")])
        self.assertEqual([median(g.spearman) for g in self.groups], [D(".88")] * 3)

    def test_omitting_a_sample_changes_the_range(self):
        small, medium, large = self.groups
        self.assertEqual(dict(small.omit_one())[4], D(".23"))
        self.assertEqual({w for _, w in medium.omit_one()}, {D(".21")})
        self.assertEqual(dict(large.omit_one())[10], D(".13"))
        self.assertEqual(len(small.samples), 10)

    def test_duplicate_sample_is_rejected(self):
        group = self.groups[0]
        with self.assertRaises(ValueError):
            replace(group, samples=group.samples[:-1] + group.samples[:1]).validate()

    def test_inconsistent_range_is_rejected(self):
        with self.assertRaises(ValueError):
            replace(self.groups[0], low=D(".55")).validate()

    def test_invalid_coefficient_is_rejected(self):
        group = self.groups[0]
        bad = replace(group.samples[0], spearman=D("1.01"))
        with self.assertRaises(ValueError):
            replace(group, samples=(bad,) + group.samples[1:]).validate()

    def test_grant_denominators(self):
        rows = load_grants()
        self.assertEqual(rows[0].received_pct - rows[-1].received_pct, 57)
        self.assertEqual([g.mean_received for g in rows], [18490, 82433, 632633, 1356835])
        self.assertEqual([g.mean_spent for g in rows], [18000, 74895, 574870, 1292270])

    def test_charts_are_current(self):
        chart = correlations(self.groups)
        tree = ElementTree.fromstring(chart)
        self.assertEqual(len(tree.findall(".//{http://www.w3.org/2000/svg}circle")), 30)
        for path, content in [("correlation-ranges.svg", chart),
                              ("grant-receipt.svg", grants(load_grants()))]:
            ElementTree.fromstring(content)
            self.assertEqual((HERE / path).read_text(encoding="utf-8"), content)


if __name__ == "__main__":
    unittest.main()
