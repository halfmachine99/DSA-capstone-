import unittest
from algorithms.min_heap import MinHeap


class MinHeapTests(unittest.TestCase):
    def test_pop_returns_values_in_priority_order(self):
        heap = MinHeap()
        for item in [(5, 'E'), (2, 'B'), (8, 'H'), (1, 'A')]:
            heap.push(item)
        self.assertEqual([heap.pop() for _ in range(4)], [
            (1, 'A'), (2, 'B'), (5, 'E'), (8, 'H')
        ])

    def test_peek_does_not_remove_item(self):
        heap = MinHeap()
        heap.push((3, 'C'))
        self.assertEqual(heap.peek(), (3, 'C'))
        self.assertEqual(len(heap), 1)

    def test_empty_pop_raises_error(self):
        with self.assertRaises(IndexError):
            MinHeap().pop()


if __name__ == '__main__':
    unittest.main()
