import unittest
from core.graph import Graph
from core.delivery import Delivery
from algorithms.dijkstra import shortest_path
from algorithms.scheduler import create_schedule


class IntegratedSystemTests(unittest.TestCase):
    def test_graph_to_route_to_schedule(self):
        graph = Graph()
        graph.add_location("W", "Warehouse")
        graph.add_location("A", "Area A")
        graph.add_location("B", "Area B")
        graph.add_road("W", "A", 3)
        graph.add_road("A", "B", 2)
        graph.add_road("W", "B", 9)

        path, distance = shortest_path(graph, "W", "B")
        self.assertEqual(path, ["W", "A", "B"])
        self.assertEqual(distance, 5.0)

        orders = [Delivery("ORD1", "B", "High")]
        schedule, unreachable = create_schedule(graph, "W", orders)
        self.assertEqual(len(schedule), 1)
        self.assertEqual(schedule[0]["distance"], 5.0)
        self.assertEqual(unreachable, [])


if __name__ == "__main__":
    unittest.main()
