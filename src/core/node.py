from dataclasses import dataclass, field


@dataclass(eq=False)
class Node:
    row: int
    col: int
    is_wall: bool = False
    is_start: bool = False
    is_end: bool = False
    distance: float = float("inf")
    previous: "Node | None" = None
    neighbours: list["Node"] = field(default_factory=list)

    def reset(self) -> None:
        self.distance = float("inf")
        self.previous = None
