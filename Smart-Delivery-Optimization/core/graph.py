class Graph:
    """Undirected weighted graph stored as an adjacency list."""

    def __init__(self):
        self.adjacency = {}
        self.locations = {}

    def add_location(self, location_id, name):
        location_id = str(location_id).strip().upper()
        name = str(name).strip()
        if not location_id or not name:
            raise ValueError("Location ID and name cannot be empty.")
        if location_id in self.adjacency:
            raise ValueError(f"Location '{location_id}' already exists.")
        self.adjacency[location_id] = []
        self.locations[location_id] = name

    def add_road(self, source, destination, distance):
        source, destination = source.strip().upper(), destination.strip().upper()
        if source not in self.adjacency or destination not in self.adjacency:
            raise ValueError("Both locations must exist before adding a road.")
        if source == destination:
            raise ValueError("A road cannot connect a location to itself.")
        if not isinstance(distance, (int, float)) or distance <= 0:
            raise ValueError("Road distance must be a positive number.")
        if any(neighbor == destination for neighbor, _ in self.adjacency[source]):
            raise ValueError("This road already exists.")
        self.adjacency[source].append((destination, float(distance)))
        self.adjacency[destination].append((source, float(distance)))

    def remove_road(self, source, destination):
        source, destination = source.strip().upper(), destination.strip().upper()
        if source not in self.adjacency or destination not in self.adjacency:
            raise ValueError("Unknown location.")
        before = len(self.adjacency[source])
        self.adjacency[source] = [(n, w) for n, w in self.adjacency[source] if n != destination]
        self.adjacency[destination] = [(n, w) for n, w in self.adjacency[destination] if n != source]
        if len(self.adjacency[source]) == before:
            raise ValueError("Road does not exist.")

    def remove_location(self, location_id):
        location_id = location_id.strip().upper()
        if location_id not in self.adjacency:
            raise ValueError("Unknown location.")
        for neighbor, _ in list(self.adjacency[location_id]):
            self.adjacency[neighbor] = [
                (n, w) for n, w in self.adjacency[neighbor] if n != location_id
            ]
        del self.adjacency[location_id]
        del self.locations[location_id]

    def vertex_count(self):
        return len(self.adjacency)

    def edge_count(self):
        return sum(len(neighbors) for neighbors in self.adjacency.values()) // 2

    def has_location(self, location_id):
        return location_id.strip().upper() in self.adjacency

    def to_json_data(self):
        roads = []
        for source in sorted(self.adjacency):
            for destination, distance in self.adjacency[source]:
                if source < destination:
                    roads.append({"from": source, "to": destination, "distance": distance})
        return {
            "locations": [
                {"id": location_id, "name": self.locations[location_id]}
                for location_id in sorted(self.locations)
            ],
            "roads": roads
        }

    def display(self):
        lines = []
        for location in sorted(self.adjacency):
            roads = ", ".join(f"{n} ({d:g} km)" for n, d in sorted(self.adjacency[location]))
            lines.append(f"{location} - {self.locations[location]}: {roads or 'No connected roads'}")
        return "\n".join(lines)

    @classmethod
    def from_json(cls, path):
        with open(path, "r", encoding="utf-8") as file:
            data = json_load(file)
        graph = cls()
        for item in data["locations"]:
            graph.add_location(item["id"], item["name"])
        for road in data["roads"]:
            graph.add_road(road["from"], road["to"], road["distance"])
        return graph


def json_load(file):
    import json
    return json.load(file)
