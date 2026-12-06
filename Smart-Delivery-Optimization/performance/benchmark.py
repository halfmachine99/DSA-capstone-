import random
import time
from core.graph import Graph
from algorithms.dijkstra import shortest_path


def generate_connected_graph(vertex_count, seed=42):
    """Generate a connected undirected weighted graph for repeatable benchmarks."""
    rng = random.Random(seed + vertex_count)
    graph = Graph()
    for i in range(vertex_count):
        graph.add_location(f"N{i}", f"Node {i}")
    # A chain guarantees connectivity.
    for i in range(vertex_count - 1):
        graph.add_road(f"N{i}", f"N{i+1}", rng.randint(1, 20))
    # Add sparse extra edges.
    extra_edges = vertex_count * 2
    existing = {tuple(sorted((f"N{i}", f"N{i+1}"))) for i in range(vertex_count - 1)}
    attempts = 0
    while extra_edges and attempts < vertex_count * 20:
        a, b = rng.sample(range(vertex_count), 2)
        edge = tuple(sorted((f"N{a}", f"N{b}")))
        attempts += 1
        if edge not in existing:
            graph.add_road(edge[0], edge[1], rng.randint(1, 30))
            existing.add(edge)
            extra_edges -= 1
    return graph


def run_benchmarks(sizes=(10, 100, 500, 1000), repeats=3):
    results = []
    for size in sizes:
        graph = generate_connected_graph(size)
        elapsed = []
        for _ in range(repeats):
            start = time.perf_counter()
            shortest_path(graph, "N0", f"N{size - 1}")
            elapsed.append(time.perf_counter() - start)
        results.append({
            "vertices": size,
            "edges": graph.edge_count(),
            "average_seconds": sum(elapsed) / len(elapsed)
        })
    return results
