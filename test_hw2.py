import unittest
from pathlib import Path
from relations import reflexive, symmetric, step, transitive, counts


class Homework(unittest.TestCase):
    def test_graph(self):
        rows = Path(__file__).with_name("graph.txt").read_text().splitlines()[1:]
        self.assertEqual(len(rows), 8)
        self.assertEqual(rows[0], "500 2 0 1 10000 4 63 382 99990000")
        self.assertEqual(rows[1], "500 2 2 24 500 6 583 947 4983020")

    def test_reflexive(self):
        self.assertEqual(reflexive({(0, 1)}, 2), {(0, 0), (1, 1), (0, 1)})

    def test_symmetric(self):
        self.assertEqual(symmetric({(0, 1)}), {(0, 1), (1, 0)})

    def test_chain(self):
        r = {(0, 1), (1, 2), (2, 3)}
        self.assertNotIn((0, 3), step(r))
        self.assertEqual(transitive(r), step(r) | {(0, 3)})

    def test_cycle(self):
        self.assertEqual(len(transitive({(0, 1), (1, 0)})), 4)

    def test_counts(self):
        self.assertEqual(list(counts(2).values()), [16, 4, 8, 12, 12, 4, 2, 5])
        self.assertEqual(counts(3)["Эквивалентности"], 5)
        self.assertEqual(counts(4)["Эквивалентности"], 15)
        self.assertEqual(counts(4)["Симметричные"], 1024)
