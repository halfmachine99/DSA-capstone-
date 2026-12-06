from algorithms.dijkstra import shortest_path


PRIORITY_ORDER = {"High": 0, "Medium": 1, "Low": 2}


def create_schedule(graph, warehouse, deliveries):
    """
    Greedy nearest-neighbour schedule.
    At each step, choose the nearest reachable pending delivery.
    Ties: higher priority, then earlier deadline, then delivery ID.
    Returns schedule entries and unreachable deliveries.
    """
    current = warehouse.strip().upper()
    if not graph.has_location(current):
        raise ValueError(f"Unknown warehouse location: {current}")

    pending = [d for d in deliveries if d.status == "Pending"]
    schedule = []
    unreachable = []

    while pending:
        candidates = []
        for delivery in pending:
            path, distance = shortest_path(graph, current, delivery.destination)
            if path:
                deadline_key = delivery.deadline or "9999-12-31 23:59"
                candidates.append((
                    distance,
                    PRIORITY_ORDER[delivery.priority],
                    deadline_key,
                    delivery.delivery_id,
                    delivery,
                    path
                ))

        if not candidates:
            unreachable.extend(pending)
            break

        candidates.sort(key=lambda item: item[:4])
        distance, _, _, _, chosen, path = candidates[0]
        schedule.append({
            "delivery_id": chosen.delivery_id,
            "destination": chosen.destination,
            "priority": chosen.priority,
            "path": path,
            "distance": distance
        })
        chosen.status = "Scheduled"
        current = chosen.destination
        pending.remove(chosen)

    return schedule, unreachable
