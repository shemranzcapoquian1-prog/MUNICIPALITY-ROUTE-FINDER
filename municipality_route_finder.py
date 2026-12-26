"""
MUNICIPALITY ROUTE FINDER
Graph Pathfinding Project
Model: Simplified, illustrative network for Catarman, Northern Samar

This is an educational graph model, not a turn-by-turn road map.
An edge means that two locations are treated as directly connected in
this simplified model.
"""

from collections import deque


# Each key is a location (node). Its list contains directly connected
# locations (neighbors). Every connection is treated as two-way.
GRAPH = {
    "Catarman Municipal Hall": [
        "Catarman Public Market",
        "Catarman Cathedral",
        "University of Eastern Philippines",
    ],
    "Catarman Public Market": [
        "Catarman Municipal Hall",
        "Catarman Cathedral",
        "Catarman National High School",
        "Catarman Bus Terminal",
    ],
    "Catarman Cathedral": [
        "Catarman Municipal Hall",
        "Catarman Public Market",
        "Catarman National High School",
    ],
    "University of Eastern Philippines": [
        "Catarman Municipal Hall",
        "UEP Main Gate",
        "Catarman Airport",
    ],
    "UEP Main Gate": [
        "University of Eastern Philippines",
        "Catarman National High School",
        "Catarman Provincial Capitol",
    ],
    "Catarman National High School": [
        "Catarman Public Market",
        "Catarman Cathedral",
        "UEP Main Gate",
        "Catarman Provincial Capitol",
    ],
    "Catarman Bus Terminal": [
        "Catarman Public Market",
        "Catarman Port",
    ],
    "Catarman Provincial Capitol": [
        "UEP Main Gate",
        "Catarman National High School",
        "Northern Samar Provincial Hospital",
    ],
    "Northern Samar Provincial Hospital": [
        "Catarman Provincial Capitol",
        "Catarman Airport",
        "Catarman Port",
    ],
    "Catarman Airport": [
        "University of Eastern Philippines",
        "Northern Samar Provincial Hospital",
    ],
    "Catarman Port": [
        "Catarman Bus Terminal",
        "Northern Samar Provincial Hospital",
        "Barangay Dalakit",
    ],
    "Barangay Dalakit": [
        "Catarman Port",
        "Barangay Cawayan",
    ],
    "Barangay Cawayan": [
        "Barangay Dalakit",
        "Barangay Molave",
    ],
    "Barangay Molave": [
        "Barangay Cawayan",
        "Catarman Municipal Hall",
    ],
    "Catarman Rural Health Unit": [
        "Catarman Municipal Hall",
        "Catarman Public Market",
    ],
}


def normalize_location(user_text):
    """Find a location without being strict about letter case or spaces."""
    cleaned = " ".join(user_text.strip().casefold().split())

    for location in GRAPH:
        if " ".join(location.casefold().split()) == cleaned:
            return location

    return None


def bfs(start, destination):
    """
    Breadth-First Search.
    Finds a route with the fewest edges in this unweighted graph.
    Returns a list of locations, or None if no route exists.
    """
    queue = deque([[start]])
    visited = {start}

    while queue:
        path = queue.popleft()
        current = path[-1]

        if current == destination:
            return path

        for neighbor in GRAPH[current]:
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(path + [neighbor])

    return None


def dfs(start, destination):
    """
    Depth-First Search.
    Finds a valid route if one exists, but does not guarantee
    that the route has the fewest edges.
    Returns a list of locations, or None if no route exists.
    """
    stack = [[start]]
    visited = set()

    while stack:
        path = stack.pop()
        current = path[-1]

        if current == destination:
            return path

        if current in visited:
            continue

        visited.add(current)

        # Reverse keeps the displayed exploration order consistent
        # with the order listed in GRAPH when using a LIFO stack.
        for neighbor in reversed(GRAPH[current]):
            if neighbor not in visited:
                stack.append(path + [neighbor])

    return None


def display_locations():
    print("\nAVAILABLE LOCATIONS")
    print("-" * 55)

    for number, location in enumerate(GRAPH, start=1):
        print(f"{number:2}. {location}")

    print("-" * 55)


def choose_location(prompt):
    """Ask for a location and repeat until the user enters a valid one."""
    while True:
        answer = input(prompt)
        location = normalize_location(answer)

        if location is not None:
            return location

        print("Location not found. Please enter a location exactly as shown.")


def choose_algorithm():
    """Ask the user to choose BFS or DFS."""
    while True:
        print("\nCHOOSE AN ALGORITHM")
        print("1. BFS (Breadth-First Search)")
        print("2. DFS (Depth-First Search)")

        choice = input("Enter your choice (1 or 2): ").strip()

        if choice == "1":
            return "BFS", bfs
        elif choice == "2":
            return "DFS", dfs
        else:
            print("Invalid choice. Please enter 1 or 2.")


def show_route(route):
    """Print the route in order and verify each step uses a graph edge."""
    if route is None:
        print("\nNo route exists between the selected locations.")
        return

    # Safety check: every consecutive pair must be directly connected.
    for first, second in zip(route, route[1:]):
        if second not in GRAPH[first]:
            print("\nError: The generated route contains an invalid connection.")
            return

    print("\nROUTE FOUND")
    print(" -> ".join(route))
    print(f"Number of edges: {len(route) - 1}")


def run_route_search():
    print("\n=== MUNICIPALITY ROUTE FINDER ===")
    display_locations()

    start = choose_location("\nStarting point (Point A): ")
    destination = choose_location("Destination (Point B): ")

    if start == destination:
        print("\nYou are already at your destination.")
        print(f"Route: {start}")
        print("Number of edges: 0")
        return

    algorithm_name, algorithm_function = choose_algorithm()

    print(f"\nSearching using {algorithm_name}...")
    route = algorithm_function(start, destination)
    show_route(route)


def main():
    while True:
        run_route_search()

        print("\nWhat would you like to do next?")
        print("1. Find another route")
        print("2. Exit")

        choice = input("Enter your choice (1 or 2): ").strip()

        if choice == "2":
            print("\nThank you for using Municipality Route Finder!")
            break
        elif choice != "1":
            print("Invalid choice. The program will now exit.")
            break


if __name__ == "__main__":
    main()
