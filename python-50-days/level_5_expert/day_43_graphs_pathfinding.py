"""
Day 43 - Graphs and pathfinding
You will learn: breadth-first search and Dijkstra's algorithm.
Maps, social networks and game AI all use these.
"""

import heapq
from collections import deque

MAZE = """
#########
#S..#...#
#.#.#.#.#
#.#...#.#
#.#####.#
#......E#
#########
""".strip().splitlines()


def find(symbol):
    for r, row in enumerate(MAZE):
        if symbol in row:
            return r, row.index(symbol)
    raise ValueError(f"{symbol} is not in the maze")


def solve_maze():
    """BFS explores in rings, so the first path it finds is the shortest."""
    start, end = find("S"), find("E")
    came_from = {start: None}            # also records where we have been
    queue = deque([start])
    while queue:
        current = queue.popleft()
        if current == end:
            break
        r, c = current
        for step in [(r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)]:
            if MAZE[step[0]][step[1]] != "#" and step not in came_from:
                came_from[step] = current
                queue.append(step)
    else:
        return []                        # queue ran empty: no way out

    path, place = [], end                # walk back from the end
    while place is not None:
        path.append(place)
        place = came_from[place]
    return path[::-1]


path = solve_maze()
print("Shortest path:", len(path) - 1, "steps")
for r, row in enumerate(MAZE):
    print("".join("*" if (r, c) in path and cell == "." else cell
                  for c, cell in enumerate(row)))

ROADS = {
    "Home": {"Shop": 4, "Park": 1},
    "Park": {"Shop": 2, "Office": 7},
    "Shop": {"Office": 3},
    "Office": {},
}


def dijkstra(graph, start, goal):
    """Cheapest route when roads have different lengths."""
    queue, visited = [(0, start, [start])], set()
    while queue:
        cost, place, route = heapq.heappop(queue)    # cheapest so far
        if place == goal:
            return cost, route
        if place in visited:
            continue
        visited.add(place)
        for neighbour, distance in graph[place].items():
            if neighbour not in visited:
                heapq.heappush(queue, (cost + distance, neighbour,
                                       route + [neighbour]))
    return None


print(dijkstra(ROADS, "Home", "Office"))

# YOUR TURN
# 1. Draw your own maze. What happens if there is no way out?
# 2. Replace popleft() with pop(). That is depth-first search: is the
#    path still the shortest?
# 3. Store friendships as a graph and find how two people are connected.
