from algorithms.min_heap import MinHeap


def shortest_path(graph, source, destination):
    """Return (path, distance); path is [] and distance is infinity if unreachable."""
    source, destination = source.strip().upper(), destination.strip().upper()
    if not graph.has_location(source):
        raise ValueError(f"Unknown source location: {source}")
    if not graph.has_location(destination):
        raise ValueError(f"Unknown destination location: {destination}")

    distances = {node: float("inf") for node in graph.adjacency}
    parents = {node: None for node in graph.adjacency}
    distances[source] = 0.0

    heap = MinHeap()
    heap.push((0.0, source))

    while not heap.is_empty():
        current_distance, current = heap.pop()
        if current_distance > distances[current]:
            continue
        if current == destination:
            break

        for neighbor, weight in graph.adjacency[current]:
            candidate = current_distance + weight
            if candidate < distances[neighbor]:
                distances[neighbor] = candidate
                parents[neighbor] = current
                heap.push((candidate, neighbor))

    if distances[destination] == float("inf"):
        return [], float("inf")

    path = []
    current = destination
    while current is not None:
        path.append(current)
        current = parents[current]
    path.reverse()
    return path, distances[destination]
