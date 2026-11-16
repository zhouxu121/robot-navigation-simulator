import pytest

from astar import AStarPlanner
from result import PathStatus
from scenarios import ScenarioRepository


@pytest.mark.parametrize(
    "scenario_id, expected_length",
    [
        ("TC-01", 8),
        ("TC-02", 8),
        ("TC-03", None),
        ("TC-04", 0),
        ("TC-05", 6),
        ("TC-06", 18),
    ],
)
def test_predefined_scenarios(scenario_id, expected_length):
    scenario = ScenarioRepository.get(scenario_id)
    grid = scenario.create_grid()

    result = AStarPlanner().plan(grid)

    assert result.path_length == expected_length

    if expected_length is None:
        assert result.status == PathStatus.NO_PATH
        assert result.path == []
    else:
        assert result.status == PathStatus.FOUND
        assert result.path[0] == grid.start
        assert result.path[-1] == grid.goal


def test_list_all_scenarios():
    scenarios = ScenarioRepository.list_all()

    assert len(scenarios) == 6
    assert {s.scenario_id for s in scenarios} == {
        f"TC-{i:02d}" for i in range(1, 7)
    }


def test_unknown_scenario():
    with pytest.raises(ValueError, match="Unknown scenario"):
        ScenarioRepository.get("TC-99")


def test_create_grid_returns_new_instance():
    scenario = ScenarioRepository.get("TC-01")

    grid1 = scenario.create_grid()
    grid2 = scenario.create_grid()

    assert grid1 is not grid2
    assert grid1.start == grid2.start
    assert grid1.goal == grid2.goal
