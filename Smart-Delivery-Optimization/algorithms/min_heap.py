class MinHeap:
    """A binary min heap storing (priority, item) tuples."""

    def __init__(self):
        self._data = []

    def __len__(self):
        return len(self._data)

    def is_empty(self):
        return not self._data

    def push(self, item):
        self._data.append(item)
        self._sift_up(len(self._data) - 1)

    def peek(self):
        if self.is_empty():
            raise IndexError("Heap is empty.")
        return self._data[0]

    def pop(self):
        if self.is_empty():
            raise IndexError("Heap is empty.")
        if len(self._data) == 1:
            return self._data.pop()
        minimum = self._data[0]
        self._data[0] = self._data.pop()
        self._sift_down(0)
        return minimum

    def _sift_up(self, index):
        while index > 0:
            parent = (index - 1) // 2
            if self._data[parent] <= self._data[index]:
                break
            self._data[parent], self._data[index] = self._data[index], self._data[parent]
            index = parent

    def _sift_down(self, index):
        size = len(self._data)
        while True:
            left, right = 2 * index + 1, 2 * index + 2
            smallest = index
            if left < size and self._data[left] < self._data[smallest]:
                smallest = left
            if right < size and self._data[right] < self._data[smallest]:
                smallest = right
            if smallest == index:
                break
            self._data[index], self._data[smallest] = self._data[smallest], self._data[index]
            index = smallest
