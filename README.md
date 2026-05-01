# 8-Puzzle Solver

An interactive 8-puzzle game with an AI solver built using Python and Pygame. The solver uses the **A\* search algorithm** with a **Manhattan distance heuristic** to find the optimal solution.

![Python](https://img.shields.io/badge/Python-3.8+-blue?logo=python)
![Pygame](https://img.shields.io/badge/Pygame-2.x-green?logo=pygame)
![Algorithm](https://img.shields.io/badge/Algorithm-A*%20Search-orange)

---

## Features

- 🎮 **Interactive gameplay** — click tiles to slide them into the blank space
- 🤖 **AI Solver** — instantly solves the puzzle using A* with Manhattan distance heuristic
- 💡 **Hint system** — get one optimal move at a time
- ↩️ **Undo / Redo** — step back and forward through your moves
- 🔀 **Shuffle** — generates a new random solvable puzzle
- ⏱️ **Timer & step counter** — tracks your performance
- 🏆 **Win screen** — shows your steps vs the optimal solution

---

## How It Works

### Solver (`solver.py`)

The AI uses **A\* search**, which combines:
- `g(n)` — the number of moves taken so far
- `h(n)` — the **Manhattan distance** heuristic: the sum of how far each tile is from its goal position

This guarantees finding the **shortest possible solution**.

### UI (`ui.py`)

Built with **Pygame**. Handles:
- Tile rendering with smooth slide animations
- Button interactions (Shuffle, Solve, Hint, Undo, Redo)
- Win detection and overlay popup

---

## Getting Started

### Prerequisites

- Python 3.8+
- Pygame

### Installation

```bash
git clone https://github.com/your-username/8-puzzle-solver.git
cd 8-puzzle-solver
pip install -r requirements.txt
```

### Run

```bash
python main.py
```

---

## Controls

| Action | How |
|--------|-----|
| Move a tile | Click a tile adjacent to the blank |
| Shuffle | Click **Shuffle** button |
| Auto-solve | Click **Solve** button |
| Get a hint | Click **?** button |
| Undo a move | Click **Undo** button |
| Redo a move | Click **Redo** button |

---

## Project Structure

```
8-puzzle-solver/
├── main.py        # Entry point — wires together UI and solver
├── solver.py      # A* algorithm + Manhattan heuristic + shuffler
├── ui.py          # Pygame UI — rendering, input, animations
├── requirements.txt
└── README.md
```

---

## Configuration

In `main.py`, you can change how scrambled the starting puzzle is:

```python
SHUFFLE_BY = 60  # number of random moves from the goal state
```

Higher values produce harder puzzles.

---

## Algorithm Details

| Property | Value |
|----------|-------|
| Algorithm | A* Search |
| Heuristic | Manhattan Distance |
| Completeness | ✅ Always finds a solution if one exists |
| Optimality | ✅ Always finds the shortest path |
| State space | 9! / 2 = 181,440 reachable states |

---

## License

MIT License — feel free to use, modify, and distribute.
