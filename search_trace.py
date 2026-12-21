from collections.abc import Mapping
from dataclasses import dataclass, field
from types import MappingProxyType

from grid_map import Position


@dataclass(frozen=True, slots=True)
class SearchStep:
    """Read-only snapshot of A* after one node has been processed."""

    step_index: int  # Search step number (0 = initial state).
    current: Position | None  # Most recently processed node.
    open_nodes: frozenset[Position]  # Nodes waiting to be processed.
    closed_nodes: frozenset[Position]  # Nodes already processed.
    g_scores: Mapping[Position, int]  # Best known costs from the start node.
    h_scores: Mapping[Position, int]  # Estimated costs to the goal node.
    # Total estimated costs (g + h).
    f_scores: Mapping[Position, int] = field(init=False)    # Computed in __post_init__ rather than passed to the constructor.

    def __post_init__(self) -> None:
        object.__setattr__(
            self, "open_nodes", frozenset(self.open_nodes)
        )
        object.__setattr__(
            self, "closed_nodes", frozenset(self.closed_nodes)
        )

        g = dict(self.g_scores)
        h = dict(self.h_scores)

        if g.keys() != h.keys():
            raise ValueError(
                "g_scores and h_scores must contain the same nodes"
            )

        object.__setattr__(self, "g_scores", MappingProxyType(g))
        object.__setattr__(self, "h_scores", MappingProxyType(h))

        f = {position: g[position] + h[position] for position in g}

        object.__setattr__(self, "f_scores", MappingProxyType(f))