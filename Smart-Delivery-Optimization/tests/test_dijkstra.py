import unittest
from core.graph import Graph
from algorithms.dijkstra import shortest_path


class DijkstraTests(unittest.TestCase):
    def setUp(self):
        self.graph = Graph()
        for node in "ABCD":
            self.graph.add_location(node, node)
        self.graph.add_road("A", "B", 4)
        self.graph.add_road("A", "C", 2)
        self.graph.add_road("C", "B", 1)
        self.graph.add_road("B", "D", 5)
        self.graph.add_road("C", "D", 8)

    def test_shortest_path(self):
        path, distance = shortest_path(self.graph, "A", "D")
        self.assertEqual(path, ["A", "C", "B", "D"])
        self.assertEqual(distance, 8.0)

    def test_same_source_and_destination(self):
        path, distance = shortest_path(self.graph, "A", "A")
        self.assertEqual(path, ["A"])
        self.assertEqual(distance, 0.0)

    def test_unknown_node(self):
        with self.assertRaises(ValueError):
            shortest_path(self.graph, "A", "Z")

    def test_unreachable_node(self):
        self.graph.add_location("Z", "Isolated")
        path, distance = shortest_path(self.graph, "A", "Z")
        self.assertEqual(path, [])
        self.assertEqual(distance, float("inf"))


if __name__ == "__main__":
    unittest.main()
