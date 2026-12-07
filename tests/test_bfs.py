from src.core.grid import Grid
from src.algorithms.bfs import bfs


def run_bfs(grid):
    results = list(bfs(grid.start, grid.end))

    explored = [
        current for current, _ in results
        if current is not None
    ]

    path = next(
        (result for _, result in results if result is not None),
        [],
    )

    return explored, path


def test_bfs_finds_path():
    grid = Grid(5, 5)

    explored, path = run_bfs(grid)

    assert len(explored) > 0
    assert path[0] == grid.start
    assert path[-1] == grid.end


def test_bfs_finds_shortest_path():
    grid = Grid(5, 5)

    _, path = run_bfs(grid)

    assert len(path) == 9


def test_bfs_no_path():
    grid = Grid(3, 3)

    grid.set_wall(0, 1)
    grid.set_wall(1, 0)

    grid.update_neighbours()

    _, path = run_bfs(grid)

    assert path == []
