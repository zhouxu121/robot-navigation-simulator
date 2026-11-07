from collections.abc import Iterable

Position = tuple[int, int]

class GridMap:
    """Represents a 2D grid map with static obstacles"""
    def __init__(self,
                 width: int,
                 height: int,
                 *,
                 start: Position,
                 goal: Position,
                 obstacles: Iterable[Position] = (),
    ) -> None:

        # Validate map dimensions.
        if type(width) is not int or type(height) is not int:
            raise TypeError("width and height must be integers")

        if width <= 0 or height <= 0:
            raise ValueError("width and height must be positive")

        self._width = width
        self._height = height

        # Validate start and goal positions.
        self._validate_position(start)
        self._validate_position(goal)

        if not self.in_bounds(start):
            raise ValueError("Start position is outside the map")

        if not self.in_bounds(goal):
            raise ValueError("Goal position is outside the map")

        # Store obstacles in an immutable set.
        obstacles_set = set()

        for obstacle in obstacles:
            self._validate_position(obstacle)

            if not self.in_bounds(obstacle):
                raise ValueError("Obstacle position is outside the map")

            obstacles_set.add(obstacle)

        self._obstacles = frozenset(obstacles_set)

        # Start and goal must be walkable
        if start in  self._obstacles:
            raise ValueError("Start position is blocked")

        if goal in self._obstacles:
            raise ValueError("Goal position is blocked")

        self._start = start
        self._goal = goal

    @staticmethod
    def _validate_position(position: Position) -> None:
        """Validate the coordinate format and types"""
        if (
            not isinstance(position, tuple)
            or len(position) != 2
            or any(type(value) is not int for value in position)
        ):
            raise TypeError("Position must be a tuple of two integers")

    @property
    def width(self) -> int:
        return self._width

    @property
    def height(self) -> int:
        return self._height

    @property
    def start(self) -> Position:
        return self._start

    @property
    def goal(self) -> Position:
        return self._goal

    @property
    def obstacles(self) -> frozenset[Position]:
        return self._obstacles

    def in_bounds(self, position: Position) -> bool:
        """Check whether a position is inside the map"""
        self._validate_position(position)

        x, y = position  # unpacking

        return 0 <= x < self._width and 0 <= y < self._height

    def is_walkable(self, position: Position) -> bool:
        """Check whether a position is inside the map and not blocked"""
        return (
            self.in_bounds(position)
            and position not in self._obstacles
        )

    def get_neighbors(self, position: Position) -> list[Position]:
        """Return valid neighbors in right, down, left, up order."""
        if not self.is_walkable(position):
            raise ValueError("Position must be a walkable cell")

        x, y = position

        # Four-directional movement
        candidates = [
            (x + 1, y),
            (x, y + 1),
            (x - 1, y),
            (x, y - 1)
        ]

        return [
            neighbor
            for neighbor in candidates
            if self.is_walkable(neighbor)
        ]