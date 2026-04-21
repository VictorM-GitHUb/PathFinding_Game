# Pathfinding Game – BFS, DFS and A*

## Overview

This project implements a simple grid-based pathfinding game where an agent (`V`) must reach a goal (`O`) while avoiding obstacles (`|`).

In addition to manual gameplay, the project includes three classical graph search algorithms for automatic solving:

- Breadth-First Search (BFS)
- Depth-First Search (DFS)
- A* Search

The main goal is to demonstrate how different search strategies behave when applied to the same pathfinding problem.

---

## Objective of the Game

The player (or algorithm) controls the block `V` in an NxN grid and must reach the goal position `O`.

During the traversal, obstacles (`|`) block the path.

### Rules:
- Movement is allowed in four directions: up, down, left, and right.
- Obstacles cannot be crossed.
- The objective is to reach `O` in the most efficient way possible.

---

## Technologies Used

- Python 3
- heapq (A* priority queue)
- collections.deque (BFS queue)
- random
- time

---

## Board Representation

The board is represented as a matrix:

| Symbol | Meaning |
|--------|--------|
| `V` | Player (start position) |
| `O` | Goal |
| `|` | Obstacle |
| `.` | Empty cell |

---

## Algorithms Implemented

## Breadth-First Search (BFS)

- Explores nodes level by level
- Guarantees the shortest path in unweighted graphs
- High memory consumption on large grids

---

## Depth-First Search (DFS)

- Explores a path as deep as possible before backtracking
- Does not guarantee the shortest path
- Lower memory usage compared to BFS

---

## A* Search

- Uses a heuristic to guide the search
- Combines actual cost + estimated cost to the goal
- More efficient than BFS in most grid scenarios

## Metrics Collected

During execution, each algorithm tracks:

- Number of steps in the final path
- Nodes explored
- Invalid move attempts (blocked or out-of-bounds moves)

These metrics allow comparison between algorithms.

---

## Results Analysis

### General Behavior

| Algorithm | Performance | Optimal Path | Memory Usage |
|----------|-------------|--------------|--------------|
| BFS | High computational cost | Always optimal | High |
| DFS | Low memory usage | Not optimal | Low |
| A* | Balanced performance | Optimal (heuristic-dependent) | Medium |

---

## Game Flow

1. Create an NxN board
2. Place start (`V`) and goal (`O`)
3. Generate random obstacles (`|`)
4. Choose search algorithm:
   - BFS
   - DFS
   - A*
5. Run the algorithm
6. Animate the computed path step by step

---
## Conclusion

This project demonstrates the practical differences between classical graph search algorithms applied to a simple pathfinding problem.

Key takeaways:

- BFS guarantees optimal paths but is memory expensive
- DFS is lightweight but inefficient for shortest path problems
- A* provides a strong balance between performance and optimality

The comparison highlights how algorithm choice strongly affects performance depending on the problem constraints.

---