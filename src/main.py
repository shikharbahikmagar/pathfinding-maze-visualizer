import pygame

from src.algorithms.bfs import bfs
from src.core.grid import Grid
from src.visualization.renderer import Renderer
from src.visualization.controls import Controls


WINDOW_WIDTH = 900
WINDOW_HEIGHT = 700

ROWS = 25
COLS = 25

CELL_SIZE = min(
    WINDOW_WIDTH // COLS,
    WINDOW_HEIGHT // ROWS,
)


def main():
    pygame.init()

    screen = pygame.display.set_mode(
        (WINDOW_WIDTH, WINDOW_HEIGHT)
    )

    pygame.display.set_caption(
        "Pathfinding Maze Visualizer"
    )

    clock = pygame.time.Clock()

    grid = Grid(ROWS, COLS)

    renderer = Renderer(screen, grid, CELL_SIZE)
    controls = Controls(grid, CELL_SIZE)

    explored = []
    path = []

    search = None
    searching = False

    running = True

    while running:
        clock.tick(60)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

            elif event.type == pygame.MOUSEBUTTONDOWN:
                if not searching:
                    controls.handle_mouse(
                        event.pos,
                        event.button,
                    )

            elif event.type == pygame.MOUSEMOTION:
                if not searching:
                    if pygame.mouse.get_pressed()[0]:
                        controls.handle_mouse(event.pos, 1)

                    elif pygame.mouse.get_pressed()[2]:
                        controls.handle_mouse(event.pos, 3)

            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE and not searching:
                    grid.update_neighbours()
                    grid.reset()

                    explored = []
                    path = []

                    search = bfs(grid.start, grid.end)
                    searching = True

        # Animate BFS
        if searching:
            try:
                current, result = next(search)

                if current is not None:
                    explored.append(current)

                if result is not None:
                    path = result

                if current is None:
                    searching = False

            except StopIteration:
                searching = False

        # Draw every frame
        renderer.draw(explored, path)

    pygame.quit()


if __name__ == "__main__":
    main()

