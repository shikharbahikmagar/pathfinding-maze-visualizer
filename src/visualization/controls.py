class Controls:
    def __init__(self, grid, cell_size):
        self.grid = grid
        self.cell_size = cell_size

    def handle_mouse(self, position, button):
        x, y = position

        col = x // self.cell_size
        row = y // self.cell_size

        if not (
            0 <= row < self.grid.rows
            and 0 <= col < self.grid.cols
        ):
            return

        if button == 1:
            self.grid.set_wall(row, col)

        elif button == 3:
            self.grid.remove_wall(row, col)
