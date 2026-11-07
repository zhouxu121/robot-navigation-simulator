import pytest

from grid_map import GridMap


def test_map_dimensions():
    grid = GridMap(5, 7, start=(0, 0), goal=(4, 6))

    assert grid.width == 5
    assert grid.height == 7


def test_map_properties():
    obstacles = {(1, 1), (2, 2)}

    grid = GridMap(
        5, 5,
        start=(0, 0),
        goal=(4, 4),
        obstacles=obstacles,
    )

    assert grid.start == (0, 0)
    assert grid.goal == (4, 4)
    assert grid.obstacles == obstacles


def test_read_only_properties():
    grid = GridMap(5, 5, start=(0, 0), goal=(4, 4))

    with pytest.raises(AttributeError):
        grid.width = 10

    with pytest.raises(AttributeError):
        grid.height = 10

    with pytest.raises(AttributeError):
        grid.start = (1, 1)


@pytest.mark.parametrize(
    "width, height",
    [
        (0, 5),
        (5, 0),
        (-1, 5),
        (5, -1),
    ],
)
def test_invalid_dimensions(width, height):
    with pytest.raises(ValueError):
        GridMap(width, height, start=(0, 0), goal=(0, 0))


@pytest.mark.parametrize(
    "width, height",
    [
        (2.5, 5),
        (5, "10"),
        (True, 5),
    ],
)
def test_invalid_dimension_types(width, height):
    with pytest.raises(TypeError):
        GridMap(width, height, start=(0, 0), goal=(0, 0))


def test_invalid_start():
    with pytest.raises(ValueError):
        GridMap(5, 5, start=(5, 0), goal=(4, 4))


def test_invalid_goal():
    with pytest.raises(ValueError):
        GridMap(5, 5, start=(0, 0), goal=(5, 5))


def test_invalid_obstacle():
    with pytest.raises(ValueError):
        GridMap(
            5, 5,
            start=(0, 0),
            goal=(4, 4),
            obstacles={(6, 2)},
        )


def test_blocked_start():
    with pytest.raises(ValueError):
        GridMap(
            5, 5,
            start=(0, 0),
            goal=(4, 4),
            obstacles={(0, 0)},
        )


def test_blocked_goal():
    with pytest.raises(ValueError):
        GridMap(
            5, 5,
            start=(0, 0),
            goal=(4, 4),
            obstacles={(4, 4)},
        )


def test_same_start_and_goal():
    grid = GridMap(5, 5, start=(2, 2), goal=(2, 2))

    assert grid.start == grid.goal


def test_in_bounds():
    grid = GridMap(5, 5, start=(0, 0), goal=(4, 4))

    assert grid.in_bounds((4, 4))
    assert not grid.in_bounds((5, 0))
    assert not grid.in_bounds((-1, 2))


def test_is_walkable():
    grid = GridMap(
        5, 5,
        start=(0, 0),
        goal=(4, 4),
        obstacles={(1, 0)},
    )

    assert grid.is_walkable((0, 0))
    assert not grid.is_walkable((1, 0))
    assert not grid.is_walkable((5, 5))


def test_neighbors():
    grid = GridMap(
        5, 5,
        start=(0, 0),
        goal=(4, 4),
        obstacles={(1, 0), (1, 1)},
    )

    assert grid.get_neighbors((0, 0)) == [(0, 1)]


def test_neighbors_center():
    grid = GridMap(5, 5, start=(0, 0), goal=(4, 4))

    assert grid.get_neighbors((2, 2)) == [
        (3, 2),
        (2, 3),
        (1, 2),
        (2, 1),
    ]


def test_invalid_neighbor_position():
    grid = GridMap(
        5, 5,
        start=(0, 0),
        goal=(4, 4),
        obstacles={(1, 1)},
    )

    with pytest.raises(ValueError):
        grid.get_neighbors((1, 1))


def test_obstacles_are_immutable():
    grid = GridMap(
        5, 5,
        start=(0, 0),
        goal=(4, 4),
        obstacles={(1, 1)},
    )

    with pytest.raises(AttributeError):
        grid.obstacles.add((2, 2))
