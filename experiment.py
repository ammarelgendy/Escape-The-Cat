import random
from algorithms import a_star, greedy, hill_climbing

# same maze as game.py
MAZE = [
    "###############",
    "#.....#.......#",
    "#.###.#.#####.#",
    "#.#.......#...#",
    "#.#.#####.#.###",
    "#...#...#.#...#",
    "###.#.#.#.###.#",
    "#...#.#...#...#",
    "#.###.#####.#.#",
    "#.....#.....#.#",
    "#.###.#.###.#.#",
    "#.#...#...#.#.#",
    "#.#.#####.#.#.#",
    "#.............#",
    "###############",
]
TESTS = 300                       # how many random start/goal pairs to try


def run_hill_climbing(start, goal):
    """Keep taking Hill Climbing steps until it reaches the goal or gets stuck."""
    pos = start
    steps = 0
    nodes = 0
    while pos != goal:
        path, expanded = hill_climbing(MAZE, pos, goal)
        nodes += expanded
        if len(path) == 1:        # no better neighbor -> stuck
            return False, steps, nodes
        pos = path[1]
        steps += 1
    return True, steps, nodes


# all floor squares
floor = [(r, c) for r in range(len(MAZE)) for c in range(len(MAZE[0])) if MAZE[r][c] == "."]

random.seed(42)                   # same random pairs every time you run it
results = {
    "A*":            {"solved": 0, "length": 0, "nodes": 0, "optimal": 0},
    "Greedy":        {"solved": 0, "length": 0, "nodes": 0, "optimal": 0},
    "Hill Climbing": {"solved": 0, "length": 0, "nodes": 0, "optimal": 0},
}

for _ in range(TESTS):
    start, goal = random.sample(floor, 2)

    a_path, a_nodes = a_star(MAZE, start, goal)
    best = len(a_path) - 1        # A* gives the shortest possible length

    g_path, g_nodes = greedy(MAZE, start, goal)
    h_ok, h_len, h_nodes = run_hill_climbing(start, goal)

    for name, ok, length, nodes in [
        ("A*", True, best, a_nodes),
        ("Greedy", True, len(g_path) - 1, g_nodes),
        ("Hill Climbing", h_ok, h_len, h_nodes),
    ]:
        r = results[name]
        r["nodes"] += nodes
        if ok:
            r["solved"] += 1
            r["length"] += length
            if length == best:
                r["optimal"] += 1

# print the table
print(f"Results over {TESTS} random start/goal pairs\n")
print(f"{'Algorithm':<15}{'Reached goal':>14}{'Shortest path':>15}{'Avg length':>12}{'Avg nodes':>11}")
print("-" * 67)
for name, r in results.items():
    solved = r["solved"]
    reached = 100 * solved / TESTS
    optimal = 100 * r["optimal"] / TESTS
    avg_len = r["length"] / solved if solved else 0
    avg_nodes = r["nodes"] / TESTS
    print(f"{name:<15}{reached:>13.0f}%{optimal:>14.0f}%{avg_len:>12.1f}{avg_nodes:>11.1f}")
