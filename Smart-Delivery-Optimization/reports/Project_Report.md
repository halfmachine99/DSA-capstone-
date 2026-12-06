# Smart Delivery Route Optimization System
## DSA Capstone Project Report

**Student:** Navrang Sharma  
**Course / Semester:** MCA CORE SEM 1 
**Faculty:** Ruchi Sharma   
 

## 1. Abstract
The Smart Delivery Route Optimization System is a Python-based application designed to organize delivery locations and calculate efficient routes through a weighted road network. It represents locations as vertices and roads as weighted edges in an undirected adjacency-list graph. Dijkstra's algorithm, supported by a custom binary Min Heap, calculates shortest paths. A greedy nearest-neighbour strategy schedules pending deliveries using distance, priority and deadline as tie-breakers. The application also provides route visualization, automated tests and runtime benchmarking.

## 2. Problem Definition
Delivery operations require a way to determine efficient paths between locations and plan a sequence of deliveries. The project models the road network as a graph and uses graph and optimization algorithms to calculate routes and schedule delivery orders.

## 3. Objectives
1. Represent delivery locations and roads using a weighted graph.
2. Implement a custom Min Heap.
3. Find shortest paths using Dijkstra's algorithm.
4. Schedule deliveries using a greedy strategy.
5. Handle invalid input and unreachable destinations.
6. Visualize routes and benchmark performance.

## 4. Data Structures Used
- **Adjacency list:** Stores each location and its neighbouring locations with road distances.
- **Dictionary / hash map:** Provides average O(1) location and distance-table lookup.
- **Custom binary Min Heap:** Selects the next minimum-distance vertex.
- **List:** Stores delivery records and route sequences.
- **Set:** Used in test/graph-related workflows where membership tracking is required.
- **Parent dictionary:** Reconstructs the final shortest path.

## 5. Algorithms
### 5.1 Dijkstra's Shortest Path
The source distance is initialized to zero and all other distances to infinity. The Min Heap repeatedly extracts the vertex with the smallest tentative distance. Each outgoing edge is relaxed if it offers a shorter route. A parent dictionary records the predecessor of each improved vertex. If the destination remains at infinity, it is unreachable.

### 5.2 Greedy Delivery Scheduling
Starting from the warehouse, the scheduler calculates shortest paths to all pending delivery destinations. It chooses the nearest reachable delivery. Equal-distance choices are resolved by higher priority, earlier deadline and delivery ID. The process repeats from the selected destination until no reachable pending deliveries remain.

This is a heuristic, not an exact solution to the general multi-stop route optimization problem.

## 6. Complexity Analysis
Let V be the number of vertices, E the number of edges and k the number of pending deliveries.

| Operation | Time complexity |
|---|---|
| Graph storage | O(V + E) |
| Location lookup | O(1) average |
| Min Heap insertion | O(log V) |
| Min Heap extraction | O(log V) |
| Dijkstra with binary heap | O((V + E) log V) |
| Path reconstruction | O(V) |
| Greedy scheduler | O(k * (V + E) log V + k² log k) upper bound |

The adjacency-list representation is suitable for sparse road networks because it stores only existing edges.

## 7. Testing
The project includes automated tests for:
- Adding an undirected road.
- Rejecting duplicate locations.
- Rejecting zero or negative road distances.
- Finding a known shortest path.
- Source equal to destination.
- Unknown source or destination.
- Disconnected destinations.
- Greedy scheduling.
- Unreachable delivery handling.
- Integrated graph-to-route-to-schedule workflow.

Run the tests with:

`python -m unittest discover -s tests -v`

## 8. Sample Result
Using the included sample dataset, the shortest route from `W` (Central Warehouse) to `C` (City Hospital) is:

`W -> A -> C`

Total distance: **7 km**.

The application generates route images and a benchmark CSV when the corresponding menu options are selected.

## 9. Benchmark Observation
A reference run using the included generated graph benchmark (three runs averaged per graph size) produced the following observations in the packaging environment. Actual timings vary by computer, Python version and system load; students should rerun the benchmark on the submission machine.

| Vertices | Edges | Average Dijkstra runtime (seconds) |
|---:|---:|---:|
| 10 | 29 | 0.00001840 |
| 100 | 299 | 0.00006708 |
| 500 | 1,499 | 0.00133960 |
| 1,000 | 2,999 | 0.00203818 |

## 10. Real-World Applications
- Last-mile courier and parcel delivery.
- Pharmacy and medical supply distribution.
- Food delivery planning.
- Warehouse-to-store replenishment.
- Local service and maintenance dispatch.

## 11. Limitations
The current implementation uses static road distances and a single delivery vehicle. It does not model traffic, vehicle capacity, service duration or strict time-window feasibility. Greedy scheduling is efficient and explainable but may not produce a globally optimal route.

## 12. Conclusion
The project demonstrates practical use of graphs, hashing, heaps, shortest-path computation, greedy optimization, visualization and performance measurement in one connected application. It provides a working foundation for delivery route planning and can be extended with more advanced routing constraints.
