import random
from collections import deque

from astar import AStarPlanner
from grid_map import GridMap
from result import PathStatus


def bfs_shortest_distance(grid: GridMap) -> int | None:
    queue = deque([(grid.start, 0)])
    visited = {grid.start}

    while queue:
        current, distance = queue.popleft()

        if current == grid.goal:
            return distance

        for neighbor in grid.get_neighbors(current):
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append((neighbor, distance + 1))

    return None


def test_astar_matches_bfs_on_random_maps():
    rng = random.Random(42)
    planner = AStarPlanner()

    for _ in range(50):
        start = (0, 0)
        goal = (5, 5)

        obstacles = [
            (x, y)
            for y in range(6)
            for x in range(6)
            if (x, y) not in (start, goal)
            and rng.random() < 0.3
        ]

        grid = GridMap(
            6, 6,
            start=start,
            goal=goal,
            obstacles=obstacles,
        )

        expected = bfs_shortest_distance(grid)
        result = planner.plan(grid)

        assert result.path_length == expected

        if expected is None:
            assert result.status == PathStatus.NO_PATH
            assert result.path == []
        else:
            assert result.status == PathStatus.FOUND
            assert result.path[0] == start
            assert result.path[-1] == goal

            for position in result.path:
                assert grid.is_walkable(position)

            for a, b in zip(result.path, result.path[1:]):
                assert abs(a[0] - b[0]) + abs(a[1] - b[1]) == 1


def test_start_equals_goal_metrics():
    grid = GridMap(
        3, 3,
        start=(1, 1),
        goal=(1, 1),
    )

    result = AStarPlanner().plan(grid)

    assert result.status == PathStatus.FOUND
    assert result.path == [(1, 1)]
    assert result.path_length == 0
    assert result.expanded_nodes == 1


def test_isolated_start_metrics():
    grid = GridMap(
        3, 3,
        start=(0, 0),
        goal=(2, 2),
        obstacles={(1, 0), (0, 1)},
    )

    result = AStarPlanner().plan(grid)

    assert result.status == PathStatus.NO_PATH
    assert result.expanded_nodes == 1


def test_repeated_planning():
    grid = GridMap(
        5, 5,
        start=(0, 0),
        goal=(4, 4),
        obstacles={(1, 0), (1, 1)},
    )

    planner = AStarPlanner()

    first = planner.plan(grid)
    second = planner.plan(grid)

    assert first.status == second.status
    assert first.path == second.path
    assert first.expanded_nodes == second.expanded_nodes
