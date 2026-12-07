# Pathfinding Maze Visualizer

An interactive Python application that visualizes how pathfinding algorithms explore a maze and find the shortest path using Pygame.

## Features

- Interactive 25 × 25 grid
- Create and remove obstacles
- Animated Breadth-First Search (BFS)
- Shortest-path visualization
- Visited nodes and path statistics
- Detection of unreachable destinations

## Preview

![Pathfinding Maze Visualizer](screenshots/visualizer.png)

## Tech Stack

- Python 3
- Pygame
- Pytest

## Installation

```bash
git clone https://github.com/YOUR_USERNAME/pathfinding-maze-visualizer.git
cd pathfinding-maze-visualizer

python3 -m venv .venv
source .venv/bin/activate

pip install -r requirements.txt
```

## Usage

```bash
python -m src.main
```

| Action | Control |
|---|---|
| Draw obstacles | Left click / drag |
| Remove obstacles | Right click / drag |
| Start visualization | Spacebar |

## Algorithm

**Breadth-First Search (BFS)** explores nodes level by level and guarantees the shortest path in an unweighted grid.

- Time Complexity: O(V + E)
- Space Complexity: O(V)

## Tests

```bash
pytest -v
```

## License

MIT License
