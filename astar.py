import heapq
from itertools import count
from time import perf_counter

from grid_map import GridMap, Position
from result import PathResult, PathStatus


class AStarPlanner:
    """Find the shortest path on a grid using the A* algorithm."""

    @staticmethod
    def _heuristic(current: Position, goal: Position) -> int:
        """Estimate the remaining cost using Manhattan distance."""
        # Suitable for four-directional movement with a cost of 1 per step.
        return abs(current[0] - goal[0]) + abs(current[1] - goal[1])

    @staticmethod
    def _reconstruct_path(
        came_from: dict[Position, Position],
        current: Position,
    ) -> list[Position]:
        """Follow parent links backward, then return the path in forward order."""

        path = [current]

        while current in came_from:
            current = came_from[current]
            path.append(current)

        path.reverse()
        return path

    def plan(self, grid: GridMap) -> PathResult:
        """Run A* and return the path, status, and search metrics."""

        start_time = perf_counter()  # Record start time

        start = grid.start
        goal = grid.goal

        # Priority queue: (f, h, order, position, g)
        open_set = []           # Candidate nodes waiting to be processed
        order = count()    # Generate a counter

        h_start = self._heuristic(start, goal)

        # At the start, g = 0, so f = g + h = h.
        heapq.heappush(
            open_set,
            (h_start, h_start, next(order), start, 0),
        )

        # Track the best known parent and cost for each discovered position.
        came_from: dict[Position, Position] = {}   # Save the predecessor node for path reconstruction.
        g_score: dict[Position, int] = {start: 0}  # Save the lowest known path cost for each node.
        closed_set: set[Position] = set()          # Save the nodes that have been expanded.

        expanded_nodes = 0

        while open_set:
            # Pop the position with the smallest priority tuple.
            _, _, _, current, queued_g = heapq.heappop(open_set)

            # Skip outdated or already processed entries.
            if current in closed_set:
                continue

            if queued_g != g_score[current]:
                continue

            # Count each expanded node once, including the goal node.
            closed_set.add(current)
            expanded_nodes += 1

            if current == goal:
                path = self._reconstruct_path(came_from, current)

                return PathResult(
                    status=PathStatus.FOUND,
                    path=path,
                    path_length=len(path) - 1,      # Moves = positions - 1
                    expanded_nodes=expanded_nodes,
                    calculation_time=perf_counter() - start_time,
                )

            # GridMap provides valid, traversable neighboring positions.
            for neighbor in grid.get_neighbors(current):

                if neighbor in closed_set:
                    continue

                # Every horizontal or vertical move costs one unit.
                tentative_g = g_score[current] + 1

                # Update only when this route is cheaper than the known one.
                if tentative_g < g_score.get(neighbor, float("inf")):

                    came_from[neighbor] = current
                    g_score[neighbor] = tentative_g

                    h = self._heuristic(neighbor, goal)
                    f = tentative_g + h

                    # Add the improved route; stale entries are skipped later.
                    heapq.heappush(
                        open_set,
                        (f, h, next(order), neighbor, tentative_g),
                    )

        # The queue is empty: no collision-free path reaches the goal.
        return PathResult(
            status=PathStatus.NO_PATH,
            path=[],
            path_length=None,
            expanded_nodes=expanded_nodes,
            calculation_time=perf_counter() - start_time,
        )