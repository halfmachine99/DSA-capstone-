import json
from pathlib import Path

from core.graph import Graph
from core.delivery import Delivery
from algorithms.dijkstra import shortest_path
from algorithms.scheduler import create_schedule
from visualization.visualization import draw_network
from performance.benchmark import run_benchmarks

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "data"
OUTPUTS = ROOT / "outputs"


def load_graph():
    return Graph.from_json(DATA / "locations.json")


def save_graph(graph):
    with open(DATA / "locations.json", "w", encoding="utf-8") as file:
        json.dump(graph.to_json_data(), file, indent=2)


def load_deliveries():
    with open(DATA / "deliveries.json", "r", encoding="utf-8") as file:
        data = json.load(file)
    return data["warehouse"], [Delivery(**item) for item in data["deliveries"]]


def save_deliveries(warehouse, deliveries):
    with open(DATA / "deliveries.json", "w", encoding="utf-8") as file:
        json.dump({
            "warehouse": warehouse,
            "deliveries": [delivery.to_dict() for delivery in deliveries]
        }, file, indent=2)


def show_locations(graph):
    print("\nLOCATIONS")
    for location_id, name in sorted(graph.locations.items()):
        print(f"  {location_id}: {name}")


def add_location(graph):
    location_id = input("New location ID: ")
    name = input("Location name: ")
    graph.add_location(location_id, name)
    save_graph(graph)
    print("Location added and saved.")


def add_road(graph):
    source = input("From location ID: ")
    destination = input("To location ID: ")
    distance = float(input("Distance in km: "))
    graph.add_road(source, destination, distance)
    save_graph(graph)
    print("Road added in both directions and saved.")


def find_route(graph):
    show_locations(graph)
    source = input("Starting location: ")
    destination = input("Destination: ")
    path, distance = shortest_path(graph, source, destination)
    if not path:
        print("No route exists between these locations.")
        return
    print(f"\nShortest route: {' -> '.join(path)}")
    print(f"Total distance: {distance:.2f} km")
    draw_network(graph, path, OUTPUTS / "shortest_route.png", show=True)
    print("Route image saved to outputs/shortest_route.png")


def list_deliveries(deliveries):
    print("\nDELIVERY ORDERS")
    if not deliveries:
        print("No deliveries available.")
        return
    for item in deliveries:
        deadline = item.deadline or "Not specified"
        print(f"{item.delivery_id} | {item.destination} | {item.priority} | "
              f"{deadline} | {item.status}")


def add_delivery(graph, deliveries):
    delivery_id = input("Delivery ID: ").strip().upper()
    destination = input("Destination location ID: ").strip().upper()
    if not graph.has_location(destination):
        raise ValueError("Destination does not exist.")
    if any(item.delivery_id == delivery_id for item in deliveries):
        raise ValueError("Delivery ID already exists.")
    priority = input("Priority (High/Medium/Low): ")
    deadline = input("Deadline (YYYY-MM-DD HH:MM, or blank): ")
    deliveries.append(Delivery(delivery_id, destination, priority, deadline))
    print("Delivery added.")


def schedule_deliveries(graph, warehouse, deliveries):
    schedule, unreachable = create_schedule(graph, warehouse, deliveries)
    print("\nOPTIMIZED DELIVERY SCHEDULE")
    if not schedule:
        print("No reachable pending deliveries.")
    total = 0.0
    for index, item in enumerate(schedule, 1):
        total += item["distance"]
        print(f"{index}. {item['delivery_id']} -> {item['destination']} "
              f"({item['priority']}) | {' -> '.join(item['path'])} | "
              f"{item['distance']:.2f} km")
    print(f"Total planned travel distance: {total:.2f} km")
    if unreachable:
        print("Unreachable pending deliveries: " +
              ", ".join(item.delivery_id for item in unreachable))
    save_deliveries(warehouse, deliveries)
    if schedule:
        full_route = [warehouse]
        for item in schedule:
            full_route.extend(item["path"][1:])
        draw_network(graph, full_route, OUTPUTS / "delivery_schedule.png", show=True)
        print("Schedule image saved to outputs/delivery_schedule.png")


def run_benchmark():
    print("\nRunning benchmarks. Please wait...")
    results = run_benchmarks()
    OUTPUTS.mkdir(exist_ok=True)
    csv_path = OUTPUTS / "benchmark_results.csv"
    with open(csv_path, "w", encoding="utf-8") as file:
        file.write("vertices,edges,average_seconds\n")
        for result in results:
            file.write(f"{result['vertices']},{result['edges']},"
                       f"{result['average_seconds']:.8f}\n")
            print(f"{result['vertices']:>4} vertices | {result['edges']:>4} edges | "
                  f"{result['average_seconds']:.6f} seconds")
    print(f"Results saved to {csv_path.relative_to(ROOT)}")


def menu():
    OUTPUTS.mkdir(exist_ok=True)
    graph = load_graph()
    warehouse, deliveries = load_deliveries()

    while True:
        print("\n" + "=" * 54)
        print("       SMART DELIVERY ROUTE OPTIMIZATION SYSTEM")
        print("=" * 54)
        print("1. Display locations and road network")
        print("2. Add delivery location")
        print("3. Add road connection")
        print("4. Find shortest route")
        print("5. Add delivery order")
        print("6. View delivery orders")
        print("7. Generate greedy delivery schedule")
        print("8. Visualize complete road network")
        print("9. Run performance benchmarks")
        print("0. Exit")
        choice = input("\nEnter choice: ").strip()

        try:
            if choice == "1":
                show_locations(graph)
                print("\n" + graph.display())
            elif choice == "2":
                add_location(graph)
            elif choice == "3":
                add_road(graph)
            elif choice == "4":
                find_route(graph)
            elif choice == "5":
                add_delivery(graph, deliveries)
                save_deliveries(warehouse, deliveries)
            elif choice == "6":
                list_deliveries(deliveries)
            elif choice == "7":
                schedule_deliveries(graph, warehouse, deliveries)
            elif choice == "8":
                draw_network(graph, output_path=OUTPUTS / "road_network.png", show=True)
                print("Network image saved to outputs/road_network.png")
            elif choice == "9":
                run_benchmark()
            elif choice == "0":
                print("Thank you for using the system.")
                break
            else:
                print("Invalid menu choice. Enter a number from 0 to 9.")
        except (ValueError, TypeError) as error:
            print(f"Input error: {error}")
        except Exception as error:
            print(f"Operation could not be completed: {error}")


if __name__ == "__main__":
    menu()
