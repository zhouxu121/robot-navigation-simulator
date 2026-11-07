from dataclasses import dataclass
from enum import Enum

from grid_map import Position

class PathStatus(str, Enum):
    FOUND = "FOUND"
    NO_PATH = "NO_PATH"


@dataclass(slots=True)
class PathResult:
    status: PathStatus
    path: list[Position]
    path_length: int | None
    expanded_nodes: int
    calculation_time: float

