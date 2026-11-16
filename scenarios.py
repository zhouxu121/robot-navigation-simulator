from dataclasses import dataclass

from grid_map import GridMap, Position


@dataclass(frozen=True, slots=True)
class Scenario:
    """Store the configuration of a predefined test scenario."""
    scenario_id: str
    name: str
    width: int
    height: int
    start: Position
    goal: Position
    obstacles: frozenset[Position] = frozenset()

    def create_grid(self) -> GridMap:
        """Create a new GridMap instance from this Scenario."""
        return GridMap(
            self.width,
            self.height,
            start=self.start,
            goal=self.goal,
            obstacles=self.obstacles,
        )


class ScenarioRepository:
    """Provide access to predefined test scenarios."""

    # Predefined scenarios used for testing and evaluation
    _scenarios: dict[str, Scenario] = {
        "TC-01": Scenario(
            "TC-01", "Empty Map",
            5, 5, (0, 0), (4, 4),
        ),
        "TC-02": Scenario(
            "TC-02", "Obstacle Wall",
            5, 5, (0, 2), (4, 2),
            # Vertical wall at x = 2, with a gap at y =4.
            frozenset((2, y) for y in range(4)),
        ),
        "TC-03": Scenario(
            "TC-03", "No Path",
            5, 5, (0, 0), (4, 4),
            # Block both possible moves from the start.
            frozenset({(1, 0), (0, 1)}),
        ),
        "TC-04": Scenario(
            "TC-04", "Start Equals Goal",
            5, 5, (2, 2), (2, 2),
        ),
        "TC-05": Scenario(
            "TC-05", "Straight Corridor",
            7, 1, (0, 0), (6, 0),
        ),
        "TC-06": Scenario(
            "TC-06", "Large Empty Map",
            10, 10, (0, 0), (9, 9),
        ),
    }

    @classmethod
    def get(cls, scenario_id: str) -> Scenario:
        """Return a scenario by ID.

        Raises:
            ValueError: If scenario does not exist.
        """
        try:
            return cls._scenarios[scenario_id]
        except KeyError:
            raise ValueError(
                f"Unknown scenario: {scenario_id}"
            ) from None

    @classmethod
    def list_all(cls) -> tuple[Scenario, ...]:
        """Return all predefined scenarios as a tuple."""
        return tuple(cls._scenarios.values())
