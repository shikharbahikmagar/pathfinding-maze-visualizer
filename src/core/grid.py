from src.core.node import Node


class Grid:
    def __init__(self, rows: int, cols: int):
        self.rows = rows
        self.cols = cols

        self.nodes = [
            [Node(row, col) for col in range(cols)]
            for row in range(rows)
        ]

        self.start = self.nodes[0][0]
        self.end = self.nodes[rows - 1][cols - 1]

        self.start.is_start = True
        self.end.is_end = True

        self.update_neighbours()

    def get_node(self, row: int, col: int) -> Node:
        return self.nodes[row][col]

    def update_neighbours(self) -> None:
        for row in range(self.rows):
            for col in range(self.cols):
                node = self.nodes[row][col]
                node.neighbours = []

                if node.is_wall:
                    continue

                directions = [
                    (-1, 0),
                    (1, 0),
                    (0, -1),
                    (0, 1),
                ]

                for dr, dc in directions:
                    new_row = row + dr
                    new_col = col + dc

                    if (
                        0 <= new_row < self.rows
                        and 0 <= new_col < self.cols
                    ):
                        neighbour = self.nodes[new_row][new_col]

                        if not neighbour.is_wall:
                            node.neighbours.append(neighbour)

    def set_wall(self, row: int, col: int) -> None:
        node = self.get_node(row, col)

        if node.is_start or node.is_end:
            return

        node.is_wall = True
        self.update_neighbours()

    def remove_wall(self, row: int, col: int) -> None:
        node = self.get_node(row, col)

        node.is_wall = False
        self.update_neighbours()

    def reset(self) -> None:
        for row in self.nodes:
            for node in row:
                node.reset()
