from collections import deque

from src.core.node import Node


def bfs(start: Node, end: Node):
    queue = deque([start])
    visited = {start}

    explored = []

    while queue:
        current = queue.popleft()
        explored.append(current)

        yield current, None

        if current == end:
            path = []

            while current is not None:
                path.append(current)
                current = current.previous

            path.reverse()

            yield None, path
            return

        for neighbour in current.neighbours:
            if neighbour not in visited:
                visited.add(neighbour)
                neighbour.previous = current
                queue.append(neighbour)

    yield None, []

