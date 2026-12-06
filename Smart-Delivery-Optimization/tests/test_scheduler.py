import unittest
from core.graph import Graph
from core.delivery import Delivery
from algorithms.scheduler import create_schedule


class SchedulerTests(unittest.TestCase):
    def setUp(self):
        self.graph = Graph()
        for node in "WABC":
            self.graph.add_location(node, node)
        self.graph.add_road("W", "A", 2)
        self.graph.add_road("W", "B", 5)
        self.graph.add_road("A", "B", 1)

    def test_greedy_schedule(self):
        deliveries = [
            Delivery("D1", "B", "Low"),
            Delivery("D2", "A", "High")
        ]
        schedule, unreachable = create_schedule(self.graph, "W", deliveries)
        self.assertEqual(schedule[0]["delivery_id"], "D2")
        self.assertEqual(unreachable, [])

    def test_unreachable_delivery_reported(self):
        deliveries = [Delivery("D1", "C", "High")]
        schedule, unreachable = create_schedule(self.graph, "W", deliveries)
        self.assertEqual(schedule, [])
        self.assertEqual(len(unreachable), 1)


if __name__ == "__main__":
    unittest.main()
