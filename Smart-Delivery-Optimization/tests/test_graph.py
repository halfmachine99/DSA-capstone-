import unittest
from core.graph import Graph


class GraphTests(unittest.TestCase):
    def setUp(self):
        self.graph = Graph()
        self.graph.add_location("A", "Alpha")
        self.graph.add_location("B", "Beta")

    def test_add_road_is_undirected(self):
        self.graph.add_road("A", "B", 5)
        self.assertIn(("B", 5.0), self.graph.adjacency["A"])
        self.assertIn(("A", 5.0), self.graph.adjacency["B"])

    def test_duplicate_location_rejected(self):
        with self.assertRaises(ValueError):
            self.graph.add_location("A", "Duplicate")

    def test_non_positive_distance_rejected(self):
        with self.assertRaises(ValueError):
            self.graph.add_road("A", "B", 0)

    def test_disconnected_graph_allowed(self):
        self.assertEqual(self.graph.edge_count(), 0)


if __name__ == "__main__":
    unittest.main()
