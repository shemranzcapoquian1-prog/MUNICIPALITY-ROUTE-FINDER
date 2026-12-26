# Municipality Route Finder: Graph Pathfinding Project

## Project overview
This is a Python console application for a simplified, educational graph model of Catarman, Northern Samar. It lets a user select a starting location (Point A), a destination (Point B), and either BFS or DFS. It then displays a route when one exists.

**Important:** The connections in this project are an illustrative graph for demonstrating data structures and algorithms. They are not verified road directions or a geographically accurate map. The model assumes that each listed connection is two-way.

## Locations (nodes)
The graph includes 15 locations:
1. Catarman Municipal Hall
2. Catarman Public Market
3. Catarman Cathedral
4. University of Eastern Philippines
5. UEP Main Gate
6. Catarman National High School
7. Catarman Bus Terminal
8. Catarman Provincial Capitol
9. Northern Samar Provincial Hospital
10. Catarman Airport
11. Catarman Port
12. Barangay Dalakit
13. Barangay Cawayan
14. Barangay Molave
15. Catarman Rural Health Unit

## Graph representation
The graph is stored as a Python dictionary called `GRAPH`.
- Each dictionary key is a location (node).
- Each list contains locations directly connected to that node (neighbors).
- Connections are treated as undirected/two-way, so both locations list each other.

A route is valid only when every pair of consecutive locations is directly connected in `GRAPH`. The program checks this before displaying the route.

## Algorithms
### BFS (Breadth-First Search)
BFS uses a queue. It explores nearby nodes first, then nodes farther away. Since this is an unweighted graph, BFS finds a route with the fewest edges.

### DFS (Depth-First Search)
DFS uses a stack. It follows one path as far as possible before trying another path. It can find a valid route, but it does not guarantee the route with the fewest edges.

Both algorithms are implemented in this source code without using a pathfinding library.

## How to run
1. Install Python 3.
2. Download or clone this repository.
3. Open a terminal in the project folder.
4. Run:

```bash
python municipality_route_finder.py
```

On some systems, use `python3 municipality_route_finder.py`.

## Example test
Try:
- Starting point: `Catarman Municipal Hall`
- Destination: `Catarman Airport`
- Algorithm: `1` for BFS

Then run the same start and destination using option `2` for DFS. Both should display a valid route, although the routes may differ.

## Testing unsuccessful searches
All 15 locations in the current graph are connected to the main network, so there is no naturally disconnected pair to test. The program handles a missing route by displaying `No route exists between the selected locations.`

To test this case, temporarily make a separate disconnected node in `GRAPH` (for example, add `"Isolated Test Location": []`) and select it as Point A or Point B. Remove the temporary test node after testing. This is a test-only change, not one of the 15 modeled locations.

The program also checks unknown location input and invalid algorithm/menu choices.

## Assumptions and limitations
- The model is simplified for a school graph project.
- Every edge is treated as a two-way connection.
- All edges have equal cost; the program does not calculate real distance, travel time, traffic, or road conditions.
- BFS minimizes the number of edges, not actual travel distance.
- The listed connections should be reviewed by the team and updated if the team has a verified local map.

## Team contributions
Complete `CONTRIBUTIONS.md` with the actual names and work completed by each team member. Each member should make meaningful commits to the shared GitHub repository.
