from dataclasses import dataclass
from enum import Enum

from grid_map import Position

class PathStatus(str, Enum):
    """Represent the outcome of a path-planning attempt."""

    FOUND = "FOUND"
    NO_PATH = "NO_PATH"


@dataclass(slots=True)
class PathResult:
    """Store the path and performance metrics of one A* search."""

    status: PathStatus          # FOUND or NO_PATH
    path: list[Position]        # Positions from start to goal; empty if no path exists.
    path_length: int | None     # Number of moves; None when no path exists.
    expanded_nodes: int         # Nodes expanded during the search, including the goal.
    calculation_time: float     # Planning time in seconds (without rendering).

