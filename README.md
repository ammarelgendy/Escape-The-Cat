# Escape the Cat — AI Project Report

## Overview

Escape the Cat is a 2D maze game in which a cat chases the player's mouse using three informed search algorithms: A*, Greedy Best-First Search and Hill Climbing. The player switches between them during play, so the differences between the algorithms show up as different cat behaviour on screen.

The mouse must collect 5 pieces of cheese without being caught. Over 300 automated tests, A* always found the shortest path, Greedy found it 68% of the time, and Hill Climbing reached the goal only 19% of the time.

The project was built for the Artificial Intelligence course taught by Dr. Haidi Emad Eldean.

## Problem formulation

The maze is a 15 × 15 grid with 103 floor squares, written as text where `#` is a wall and `.` is floor.

- **State:** the cat's position as (row, column).
- **Initial state:** the cat's current square.
- **Goal state:** the mouse's current square.
- **Actions:** move up, down, left or right into a square that is not a wall.
- **Path cost:** 1 per step, so the best path is the one with the fewest steps.

The mouse keeps moving, so the goal changes during play. The cat therefore searches again before every step it takes (replanning) and follows only the first step of the new path.

## Experiment and results

A* was the only algorithm that always reached the goal by the shortest path, but it expanded the most nodes.

Each algorithm was run on the same 300 random start/goal pairs in the game's maze (random seed 42). The goal stayed still in these tests, so the results compare the algorithms themselves rather than the player's skill.

| Algorithm | Reached goal | Found shortest path | Avg path length (steps) | Avg nodes expanded |
| A* | 100% | 100% | 14.9 | 31.5 |
| Greedy Best-First | 100% | 68% | 17.6 | 23.1 |
| Hill Climbing | 19% | 19% | 5.9 | 5.1 |

Hill Climbing's average length is low because it only succeeded on short, open routes. In a test from the cat's start square to the mouse's start square, A* caught the mouse in 28 steps, Greedy in 32, and Hill Climbing got stuck near the top-right of the maze.

## Discussion and conclusion

The results match the theory from the lectures: more information about the cost so far buys better paths at the price of more search.

- **A*** is optimal because its heuristic is admissible. Including g(n) makes it check about 36% more nodes than Greedy.
- **Greedy** is cheaper but was fooled by walls in 32% of the tests, taking on average 2.7 extra steps.
- **Hill Climbing** is the cheapest per step, but with no memory and no backtracking it failed in 81% of the tests. Mazes are full of local minimum, where every neighbour is farther from the goal than the current square.

For a chasing enemy that must always find the player, A* is the right choice. Greedy suits cases where speed matters more than the best route. Hill Climbing needs extra techniques, such as random restarts, before it is usable in a maze.

Possible extensions: add uninformed search (BFS, UCS) as more cats, or use Minimax so the mouse can also be controlled by an AI.

## How to run and team

1. Install Python 3.15 and run `py -V:3.15 -m pip install pygame-ce`.
2. Download the project from GitHub: [github.com/ammarelgendy/EscapeTheCat](https://github.com/ammarelgendy/EscapeTheCat).
3. Run `game.py` to play, or `experiment.py` to reproduce the results table.

**Team**

| Member | ID |
| Ammar Hussein ElGendy | 231004583 |
| Ahmed Moataz | 231004385 |
