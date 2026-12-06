import matplotlib.pyplot as plt
import networkx as nx


def draw_network(graph, route=None, output_path=None, show=True):
    """Draw graph and highlight an optional route."""
    network = nx.Graph()
    for location_id, name in graph.locations.items():
        network.add_node(location_id, label=f"{location_id}\n{name}")
    for source, neighbors in graph.adjacency.items():
        for destination, distance in neighbors:
            if source < destination:
                network.add_edge(source, destination, weight=distance)

    positions = nx.spring_layout(network, seed=17)
    route = route or []
    route_edges = set()
    for index in range(len(route) - 1):
        route_edges.add(tuple(sorted((route[index], route[index + 1]))))

    plt.figure(figsize=(10, 7))
    nx.draw_networkx_nodes(network, positions, node_size=1500, node_color="#dbeafe",
                           edgecolors="#1e3a8a", linewidths=1.5)
    nx.draw_networkx_labels(
        network, positions,
        labels={node: network.nodes[node]["label"] for node in network.nodes},
        font_size=8
    )
    nx.draw_networkx_edges(network, positions, width=1.5, edge_color="#94a3b8")
    if route_edges:
        nx.draw_networkx_edges(network, positions, edgelist=list(route_edges),
                               width=3.5, edge_color="#dc2626")
    edge_labels = {(u, v): f"{data['weight']:g} km" for u, v, data in network.edges(data=True)}
    nx.draw_networkx_edge_labels(network, positions, edge_labels=edge_labels, font_size=8)
    title = "Delivery Road Network"
    if route:
        title += " — Selected Route: " + " → ".join(route)
    plt.title(title)
    plt.axis("off")
    plt.tight_layout()
    if output_path:
        plt.savefig(output_path, dpi=160, bbox_inches="tight")
    if show:
        plt.show()
    plt.close()
