from astar import AStarPlanner
from grid_map import GridMap
from result import PathResult
from scenarios import Scenario, ScenarioRepository


class AppController:
    """Manage the current scenario and planning result."""

    def __init__(
        self, scenario_id: str = "TC-02"
    ) -> None:

        self._planner = AStarPlanner()
        self._scenario: Scenario
        self._grid: GridMap
        self._result: PathResult

        self.load_scenario(scenario_id)

    @property
    def scenario(self) -> Scenario:
        return self._scenario

    @property
    def grid(self) -> GridMap:
        return self._grid

    @property
    def result(self) -> PathResult:
        return self._result

    def load_scenario(self, scenario_id: str) -> None:
        """Load a scenario and calculate its path."""

        scenario = ScenarioRepository.get(scenario_id)
        grid = scenario.create_grid()
        result = self._planner.plan(grid)

        # Update the application state only after all operations succeed.
        self._scenario = scenario
        self._grid = grid
        self._result = result