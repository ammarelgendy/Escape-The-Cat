import heapq


# ---------- HELPERS ----------
def get_neighbors(maze, pos):
    """Return the squares next to pos (up, down, left, right) that are not walls."""
    row, col = pos
    neighbors = []
    for dr, dc in [(-1, 0), (1, 0), (0, -1), (0, 1)]:   # up, down, left, right
        r, c = row + dr, col + dc
        if maze[r][c] != "#":
            neighbors.append((r, c))
    return neighbors


def manhattan(a, b):
    """Heuristic h(n): squares across + squares down. Never overestimates -> admissible."""
    return abs(a[0] - b[0]) + abs(a[1] - b[1])


def build_path(came_from, goal):
    """Walk backwards from the goal to the start using the came_from map."""
    path = [goal]
    while path[-1] in came_from:
        path.append(came_from[path[-1]])
    path.reverse()
    return path


# ---------- A* SEARCH ----------
def a_star(maze, start, goal):
    """
    A*: always expand the node with the smallest f(n) = g(n) + h(n)
      g(n) = steps taken from the start so far (real cost)
      h(n) = Manhattan distance to the goal (estimated cost)
    Returns (path, nodes_expanded).
    """
    open_list = [(manhattan(start, goal), 0, start)]   # priority queue of (f, g, node)
    came_from = {}                                     # child -> parent
    g_cost = {start: 0}                                # best known g for each node
    visited = set()                                    # closed list

    while open_list:
        f, g, current = heapq.heappop(open_list)       # node with smallest f
        if current in visited:
            continue
        visited.add(current)

        if current == goal:                            # goal test
            return build_path(came_from, goal), len(visited)

        for nb in get_neighbors(maze, current):
            new_g = g + 1                              # each step costs 1
            if new_g < g_cost.get(nb, float("inf")):   # found a cheaper way to nb
                g_cost[nb] = new_g
                came_from[nb] = current
                new_f = new_g + manhattan(nb, goal)
                heapq.heappush(open_list, (new_f, new_g, nb))

    return [], len(visited)                            # no path found

# ---------- GREEDY BEST-FIRST SEARCH ----------
def greedy(maze, start, goal):
    """
    Greedy Best-First: always expand the node with the smallest h(n) only.
    It ignores g(n) (steps already taken), so it is fast but NOT always shortest.
    Returns (path, nodes_expanded).
    """
    open_list = [(manhattan(start, goal), start)]      # priority queue of (h, node)
    came_from = {}
    visited = set()

    while open_list:
        h, current = heapq.heappop(open_list)          # node that LOOKS closest
        if current in visited:
            continue
        visited.add(current)

        if current == goal:
            return build_path(came_from, goal), len(visited)

        for nb in get_neighbors(maze, current):
            if nb not in visited and nb not in came_from:
                came_from[nb] = current
                heapq.heappush(open_list, (manhattan(nb, goal), nb))

    return [], len(visited)


# ---------- HILL CLIMBING ----------
def hill_climbing(maze, start, goal):
    """
    Hill Climbing: look ONLY at the neighbors of the current square
    and move to the best one, but only if it is better than where we are now.
    No memory, no backtracking -> it can get stuck in a local minimum.
    Returns (path, nodes_expanded). If stuck, path = [start] (no move).
    """
    current_h = manhattan(start, goal)
    best = None
    best_h = current_h

    for nb in get_neighbors(maze, start):
        h = manhattan(nb, goal)
        if h < best_h:                                 # strictly better only
            best = nb
            best_h = h

    if best is None:                                   # no better neighbor = STUCK
        return [start], 1
    return [start, best], 1


# ---------- QUICK TEST (runs only when you run this file directly) ----------
if __name__ == "__main__":
    test_maze = [
        "#######",
        "#.....#",
        "#.###.#",
        "#...#.#",
        "#######",
    ]
    path, expanded = a_star(test_maze, (3, 1), (3, 5))
    print("Path:", path)
    print("Path length:", len(path) - 1, "steps")
    print("Nodes expanded:", expanded)