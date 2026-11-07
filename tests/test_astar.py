import pytest

from astar import AStarPlanner
from grid_map import GridMap
from result import PathStatus


@pytest.mark.parametrize(
    "width, height, start, goal, obstacles, expected_length",
    [
        (5, 5, (0, 0), (4, 4), [], 8),
        (5, 5, (0, 2), (4, 2), [(2, y) for y in range(4)], 8),
        (5, 5, (2, 2), (2, 2), [], 0),
        (7, 1, (0, 0), (6, 0), [], 6),
        (10, 10, (0, 0), (9, 9), [], 18),
    ],
)
def test_astar_finds_shortest_path(
    width, height, start, goal, obstacles, expected_length
):
    grid = GridMap(
        width,
        height,
        start=start,
        goal=goal,
        obstacles=obstacles,
    )

    result = AStarPlanner().plan(grid)

    assert result.status == PathStatus.FOUND
    assert result.path_length == expected_length
    assert len(result.path) == expected_length + 1

    assert result.path[0] == start
    assert result.path[-1] == goal

    assert result.expanded_nodes >= 1
    assert result.calculation_time >= 0

    # Every position must be walkable.
    for position in result.path:
        assert grid.is_walkable(position)

    # Every movement must be horizontal or vertical.
    for a, b in zip(result.path, result.path[1:]):
        distance = abs(a[0] - b[0]) + abs(a[1] - b[1])
        assert distance == 1


def test_astar_no_path():
    grid = GridMap(
        5,
        5,
        start=(0, 0),
        goal=(4, 4),
        obstacles=[(1, 0), (0, 1)],
    )

    result = AStarPlanner().plan(grid)

    assert result.status == PathStatus.NO_PATH
    assert result.path == []
    assert result.path_length is None
    assert result.expanded_nodes >= 1
    assert result.calculation_time >= 0