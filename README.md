# Escape the Cat — AI Project Report

Ammar Hussein ElGendy · Nov 2026

## Overview

Escape the Cat is a 2D maze game in which a cat chases the player's mouse using three informed search algorithms: A\*, Greedy Best-First Search and Hill Climbing. The player switches between them during play, so the differences between the algorithms show up as different cat behaviour on screen.

The mouse must collect 5 pieces of cheese without being caught. Over 300 automated tests, A\* always found the shortest path, Greedy found it 68% of the time, and Hill Climbing reached the goal only 19% of the time.

The project was built for the Artificial Intelligence course taught by Dr. Haidi Emad Eldean.

## Course topics covered

The game puts the course's problem-solving and search lectures into practice.

| Lecture topic | Where it appears in the game |
| --- | --- |
| State-space representation (Lecture 2) | The maze grid: each floor square is a state, each move is an action |
| Search problem: initial state, goal, actions | Cat's square = initial state, mouse's square = goal, up/down/left/right = actions |
| Heuristic functions (Lecture 3) | Manhattan distance from the cat to the mouse |
| Admissible heuristics | Manhattan distance never overestimates in a 4-direction grid |
| A\* search | Smart Cat |
| Greedy Best-First search | Greedy Cat |
| Hill Climbing and local minima | Stuck Cat |
| Open list, closed list, path reconstruction | `open_list`, `visited` and `came_from` in `algorithms.py` |

## Problem formulation

The maze is a 15 × 15 grid with 103 floor squares, written as text where `#` is a wall and `.` is floor.

- **State:** the cat's position as (row, column).
- **Initial state:** the cat's current square.
- **Goal state:** the mouse's current square.
- **Actions:** move up, down, left or right into a square that is not a wall.
- **Path cost:** 1 per step, so the best path is the one with the fewest steps.

The mouse keeps moving, so the goal changes during play. The cat therefore searches again before every step it takes (replanning) and follows only the first step of the new path.

## The three algorithms

All three cats use the same heuristic, so the only difference between them is the search strategy.

```
h(n) = |r_n - r_{goal}| + |c_n - c_{goal}|
```

Manhattan distance counts the squares across plus the squares down. Moves are only up, down, left or right, so it never overestimates the real distance. That makes it admissible.

| Cat | Algorithm | Picks the next node by | Memory | Guarantees |
| --- | --- | --- | --- | --- |
| Smart Cat | A\* | f(n) = g(n) + h(n) | Open and closed lists | Shortest path, if one exists |
| Greedy Cat | Greedy Best-First | h(n) only | Open and closed lists | Finds a path, not always the shortest |
| Stuck Cat | Hill Climbing | Best neighbour, only if it is closer than the current square | None | None: stops at a local minimum |

In A\*, g(n) is the number of steps already taken from the start. Adding it stops A\* from rushing down paths that only look close. Greedy drops g(n), so it explores less but can be pulled along a longer route. Hill Climbing looks only at the 4 neighbours and never backtracks, so a wall between the cat and the mouse leaves it with no better move.

## Implementation

The game is written in Python 3.15 with the pygame-ce library and is split into three files.

| File | What it does |
| --- | --- |
| `algorithms.py` | `a_star`, `greedy` and `hill_climbing`, plus the shared `get_neighbors`, `manhattan` and `build_path` helpers. Each returns the path and the number of nodes expanded. |
| `game.py` | The maze, drawing, keyboard controls, the cat's AI loop, cheese, win/lose screens and the live info bar. |
| `experiment.py` | Runs all three algorithms on 300 random start/goal pairs and prints the comparison table. |

The game loop runs at 60 frames per second. The cat searches and takes one step every 20 frames, which is 3 moves per second.

**Controls**

- Arrow keys: move the mouse
- 1 / 2 / 3: switch to the Smart, Greedy or Stuck Cat
- P: show or hide the cat's planned path
- R: restart

The info bar shows the nodes expanded in the last search, the total for the game, the cat's steps, and how many times it was stuck. A summary is printed in the terminal at the end of each game.

## Experiment and results

A\* was the only algorithm that always reached the goal by the shortest path, but it expanded the most nodes.

Each algorithm was run on the same 300 random start/goal pairs in the game's maze (random seed 42). The goal stayed still in these tests, so the results compare the algorithms themselves rather than the player's skill.

| Algorithm | Reached goal | Found shortest path | Avg path length (steps) | Avg nodes expanded |
| --- | --- | --- | --- | --- |
| A\* | 100% | 100% | 14.9 | 31.5 |
| Greedy Best-First | 100% | 68% | 17.6 | 23.1 |
| Hill Climbing | 19% | 19% | 5.9 | 5.1 |

Hill Climbing's average length is low because it only succeeded on short, open routes. In a test from the cat's start square to the mouse's start square, A\* caught the mouse in 28 steps, Greedy in 32, and Hill Climbing got stuck near the top-right of the maze.

## Discussion and conclusion

The results match the theory from the lectures: more information about the cost so far buys better paths at the price of more search.

- **A\*** is optimal because its heuristic is admissible. Including g(n) makes it check about 36% more nodes than Greedy.
- **Greedy** is cheaper but was fooled by walls in 32% of the tests, taking on average 2.7 extra steps.
- **Hill Climbing** is the cheapest per step, but with no memory and no backtracking it failed in 81% of the tests. Mazes are full of local minima, where every neighbour is farther from the goal than the current square.

For a chasing enemy that must always find the player, A\* is the right choice. Greedy suits cases where speed matters more than the best route. Hill Climbing needs extra techniques, such as random restarts, before it is usable in a maze.

Possible extensions: add uninformed search (BFS, UCS) as more cats, or use Minimax so the mouse can also be controlled by an AI.

## How to run and team

1. Install Python 3.15 and run `py -V:3.15 -m pip install pygame-ce`.
2. Download the project from GitHub: [github.com/ammarelgendy/EscapeTheCat](https://github.com/ammarelgendy/EscapeTheCat).
3. Run `game.py` to play, or `experiment.py` to reproduce the results table.

**Team**

| Member | Contribution |
| --- | --- |
| Ammar Hussein ElGendy | \[fill in\] |
| \[Teammate name\] | \[fill in\] |
