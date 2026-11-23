import pytest

from app import AppController
from result import PathStatus


def test_initial_scenario():

    app = AppController()

    assert app.scenario.scenario_id == "TC-02"
    assert app.result.status == PathStatus.FOUND
    assert app.result.path_length == 8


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
def test_load_scenario(scenario_id, expected_length):

    app = AppController()
    app.load_scenario(scenario_id)

    assert app.scenario.scenario_id == scenario_id
    assert app.grid.width == app.scenario.width
    assert app.grid.height == app.scenario.height
    assert app.result.path_length == expected_length

    if expected_length is None:
        assert app.result.status == PathStatus.NO_PATH
        assert app.result.path == []
    else:
        assert app.result.status == PathStatus.FOUND
        assert app.result.path[0] == app.grid.start
        assert app.result.path[-1] == app.grid.goal


def test_switch_scenario():

    app = AppController("TC-02")

    old_grid = app.grid
    old_result = app.result

    app.load_scenario("TC-03")

    assert app.grid is not old_grid
    assert app.result is not old_result
    assert app.result.status == PathStatus.NO_PATH

    app.load_scenario("TC-04")

    assert app.result.status == PathStatus.FOUND
    assert app.result.path_length == 0


def test_invalid_scenario_preserves_state():

    app = AppController("TC-02")

    old_scenario = app.scenario
    old_grid = app.grid
    old_result = app.result

    with pytest.raises(ValueError):
        app.load_scenario("TC-99")

    assert app.scenario is old_scenario
    assert app.grid is old_grid
    assert app.result is old_result
