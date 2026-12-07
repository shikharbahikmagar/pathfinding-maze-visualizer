from src.core.grid import Grid


def test_grid_creation():
    grid = Grid(5, 5)

    assert grid.rows == 5
    assert grid.cols == 5
    assert grid.start.is_start
    assert grid.end.is_end


def test_node_neighbours():
    grid = Grid(3, 3)

    center = grid.get_node(1, 1)

    assert len(center.neighbours) == 4


def test_wall_creation():
    grid = Grid(3, 3)

    grid.set_wall(1, 1)

    assert grid.get_node(1, 1).is_wall


def test_start_cannot_be_wall():
    grid = Grid(3, 3)

    grid.set_wall(0, 0)

    assert not grid.start.is_wall
