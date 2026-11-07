import heapq
from itertools import count
from time import perf_counter

from grid_map import GridMap, Position
from result import PathResult, PathStatus


class AStarPlanner:

    @staticmethod
    def _heuristic(current: Position, goal: Position) -> int:
        return abs(current[0] - goal[0]) + abs(current[1] - goal[1])

    @staticmethod
    def _reconstruct_path(
        came_from: dict[Position, Position],
        current: Position,
    ) -> list[Position]:

        path = [current]

        while current in came_from:
            current = came_from[current]
            path.append(current)

        path.reverse()
        return path

    def plan(self, grid: GridMap) -> PathResult:

        start_time = perf_counter()

        start = grid.start
        goal = grid.goal

        # Priority queue: (f, h, order, position, g)
        open_set = []
        order = count()

        h_start = self._heuristic(start, goal)

        heapq.heappush(
            open_set,
            (h_start, h_start, next(order), start, 0),
        )

        came_from: dict[Position, Position] = {}
        g_score: dict[Position, int] = {start: 0}
        closed_set: set[Position] = set()

        expanded_nodes = 0

        while open_set:

            _, _, _, current, queued_g = heapq.heappop(open_set)

            # Skip outdated or already processed entries.
            if current in closed_set:
                continue

            if queued_g != g_score[current]:
                continue

            closed_set.add(current)
            expanded_nodes += 1

            if current == goal:
                path = self._reconstruct_path(came_from, current)

                return PathResult(
                    status=PathStatus.FOUND,
                    path=path,
                    path_length=len(path) - 1,
                    expanded_nodes=expanded_nodes,
                    calculation_time=perf_counter() - start_time,
                )

            for neighbor in grid.get_neighbors(current):

                if neighbor in closed_set:
                    continue

                tentative_g = g_score[current] + 1

                if tentative_g < g_score.get(neighbor, float("inf")):

                    came_from[neighbor] = current
                    g_score[neighbor] = tentative_g

                    h = self._heuristic(neighbor, goal)
                    f = tentative_g + h

                    heapq.heappush(
                        open_set,
                        (f, h, next(order), neighbor, tentative_g),
                    )

        return PathResult(
            status=PathStatus.NO_PATH,
            path=[],
            path_length=None,
            expanded_nodes=expanded_nodes,
            calculation_time=perf_counter() - start_time,
        )