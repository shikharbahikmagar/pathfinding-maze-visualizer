import pygame

from src.visualization import colors


class Renderer:
    def __init__(self, screen, grid, cell_size):
        self.screen = screen
        self.grid = grid
        self.cell_size = cell_size
        self.font = pygame.font.SysFont("Arial", 20, bold=True)
        self.small_font = pygame.font.SysFont("Arial", 16)

    def draw(self, explored=None, path=None, searching=False):
        explored = explored or []
        path = path or []

        self.screen.fill(colors.WHITE)

        for row in range(self.grid.rows):
            for col in range(self.grid.cols):
                node = self.grid.get_node(row, col)

                rect = pygame.Rect(
                    col * self.cell_size,
                    row * self.cell_size,
                    self.cell_size,
                    self.cell_size,
                )

                color = colors.BLUE

                if node in explored:
                    color = colors.YELLOW

                if node in path:
                    color = colors.PURPLE

                if node.is_wall:
                    color = colors.DARK

                if node.is_start:
                    color = colors.GREEN

                if node.is_end:
                    color = colors.RED

                pygame.draw.rect(self.screen, color, rect)
                pygame.draw.rect(
                    self.screen,
                    colors.GREY,
                    rect,
                    1,
                )

        self.draw_statistics(explored, path, searching)

        pygame.display.flip()

    def draw_statistics(self, explored, path, searching):
        panel_x = self.grid.cols * self.cell_size + 15
        panel_y = 30

        if searching:
            status = "Searching..."
        elif path:
            status = "Completed"
        elif explored:
            status = "No path found"
        else:
            status = "Ready"

        path_length = len(path) - 1 if path else 0

        statistics = [
            ("SEARCH STATISTICS", None),
            ("", None),
            ("Visited nodes", len(explored)),
            ("Path length", path_length),
            ("Status", status),
        ]

        for label, value in statistics:
            if value is None:
                text = self.font.render(
                    label, True, colors.BLACK
                )
            else:
                text = self.small_font.render(
                    f"{label}: {value}",
                    True,
                    colors.BLACK,
                )

            self.screen.blit(text, (panel_x, panel_y))
            panel_y += 35

