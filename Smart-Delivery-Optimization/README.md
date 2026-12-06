# Smart Delivery Route Optimization System

**DSA Capstone | Python | Individual Project**

## 1. Overview
A menu-driven delivery routing application that models delivery locations as an undirected weighted graph, finds shortest paths using Dijkstra's algorithm with a custom binary Min Heap, and creates a greedy delivery schedule. It also visualizes routes and benchmarks shortest-path execution across multiple graph sizes.

## 2. Features
- Add locations and road connections; graph changes are saved to the JSON dataset.
- Display an adjacency-list road network.
- Calculate shortest routes and distances.
- Manage delivery orders with priority and optional deadline.
- Generate a nearest-reachable-delivery greedy schedule.
- Detect disconnected/unreachable deliveries.
- Draw the road network and selected route.
- Benchmark Dijkstra on generated connected graphs.
- Automated unit and integration tests.

## 3. Requirements
- Python 3.11 or newer recommended.
- Matplotlib and NetworkX for visualization.

## 4. Setup
Open a terminal in the project folder:

```bash
python -m venv .venv
```

Activate it:

**Windows**
```powershell
.venv\Scripts\activate
```

**Linux/macOS**
```bash
source .venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## 5. Run the application

```bash
python main.py
```

Use the numbered menu. The initial sample dataset is loaded from `data/locations.json` and `data/deliveries.json`.

## 6. Run tests

From the project root:

```bash
python -m unittest discover -s tests -v
```

## 7. Algorithms and data structures

| Component | Implementation | Complexity |
|---|---|---|
| Road network | Adjacency-list graph | O(V + E) storage |
| Location lookup | Python dictionary | O(1) average |
| Priority queue | Custom binary Min Heap | O(log V) insertion/removal |
| Shortest path | Dijkstra + Min Heap | O((V + E) log V) |
| Route reconstruction | Parent dictionary | O(V) worst case |
| Greedy scheduler | Repeated shortest-path selection and sorting | O(k * Dijkstra + k² log k) upper bound, where k is pending deliveries |

The graph uses non-negative positive road distances. The graph is undirected, so each road is stored in both endpoint adjacency lists.

## 8. Scheduling rule
The scheduler repeatedly selects the nearest reachable pending delivery. If distances tie, it prefers higher priority, then earlier deadline, then delivery ID. This is a greedy heuristic; it is not guaranteed to find the globally shortest tour for all deliveries.

The schedule distance is the sum of the shortest route legs between consecutive deliveries. It assumes the delivery vehicle continues from the previous destination and does not automatically return to the warehouse.

## 9. Sample shortest route
For the supplied dataset, the shortest route from warehouse `W` to hospital `C` is:

`W -> A -> C`

Distance: `7 km`.

## 10. Output files
Generated files are saved under `outputs/`:
- `shortest_route.png`
- `delivery_schedule.png`
- `road_network.png`
- `benchmark_results.csv`

## 11. Project structure
```text
Smart-Delivery-Optimization/
├── algorithms/
├── core/
├── data/
├── performance/
├── reports/
├── tests/
├── visualization/
├── outputs/
├── main.py
├── README.md
└── requirements.txt
```

## 12. Limitations and future scope
- Road distances are static sample data, not live traffic estimates.
- Scheduling is a greedy heuristic and does not guarantee a globally optimal multi-stop tour.
- Vehicle capacity, multiple vehicles, service times and live GPS are outside the current scope.
- Future versions could add time-window constraints, vehicle capacity, live traffic and a GUI.

## 13. Academic integrity and demonstration
Be prepared to explain the adjacency list, custom Min Heap, Dijkstra relaxation, parent-map route reconstruction, greedy tie-breaking and benchmark methodology. The benchmark measures runtime on the current machine; results can vary by hardware and software environment.
