import pygame

from grid_map import GridMap, Position
from result import PathResult, PathStatus


class Renderer:
    """Render a grid map and its planned path."""

    BACKGROUND = (235, 238, 242)
    FREE = (255, 255, 255)
    OBSTACLE = (52, 64, 84)
    START = (34, 160, 107)
    GOAL = (224, 82, 82)
    PATH = (129, 180, 239)
    START_GOAL = (139, 92, 246)
    GRID_LINE = (174, 184, 197)
    TEXT = (30, 41, 59)
    PATH_LINE = (37, 78, 133)

    def __init__(self, screen: pygame.Surface) -> None:
        self._screen = screen
        self._font = pygame.font.Font(None, 24)

    @staticmethod
    def _cell_rect(
        position: Position,
        cell_size: int,
        origin: Position,
    ) -> pygame.Rect:
        """
        Convert a grid position into a rectangle in screen coordinates.

        :param position: (x, y) coordinates of a grid cell.
        :param cell_size: Size of one cell in pixels.
        :param origin: Top-left corner of the grid map in screen coordinates.
        """
        x, y = position
        origin_x, origin_y = origin

        # Convert grid coordinates to pixel coordinates.
        return pygame.Rect(
            origin_x + x * cell_size,
            origin_y + y * cell_size,
            cell_size,
            cell_size,
        )

    def draw(self, grid: GridMap, result: PathResult) -> None:

        self._screen.fill(self.BACKGROUND)

        cell_size, origin = self._calculate_layout(grid)

        path = (
            set(result.path)
            if result.status == PathStatus.FOUND
            else set()
        )

        # Draw every cell.
        for y in range(grid.height):
            for x in range(grid.width):

                position = (x, y)

                if position == grid.start == grid.goal:
                    color = self.START_GOAL
                elif position == grid.start:
                    color = self.START
                elif position == grid.goal:
                    color = self.GOAL
                elif position in grid.obstacles:
                    color = self.OBSTACLE
                elif position in path:
                    color = self.PATH
                else:
                    color = self.FREE

                rect = self._cell_rect(
                    position, cell_size, origin
                )

                pygame.draw.rect(
                    self._screen, color, rect
                )

                pygame.draw.rect(
                    self._screen, self.GRID_LINE, rect, 1
                )

        self._draw_path(result, cell_size, origin)
        self._draw_status(result)
        self._draw_legend()

    def _draw_status(self, result: PathResult) -> None:

        if result.status == PathStatus.FOUND:
            message = "Path found"
            length = str(result.path_length)
        else:
            message = "No path found"
            length = "N/A"

        metrics = (
            f"Length: {length} | "
            f"Expanded nodes: {result.expanded_nodes} | "
            f"Time: {result.calculation_time * 1000:.3f} ms"
        )

        status_text = self._font.render(
            message, True, self.TEXT
        )

        metrics_text = self._font.render(
            metrics, True, self.TEXT
        )

        self._screen.blit(status_text, (24, 24))
        self._screen.blit(metrics_text, (24, 48))


    def _draw_legend(self) -> None:

        entries = [
            (self.FREE, "Free"),
            (self.OBSTACLE, "Obstacle"),
            (self.START, "Start"),
            (self.GOAL, "Goal"),
            (self.PATH, "Path"),
            (self.START_GOAL, "Start = Goal"),
        ]

        x = 24
        y = self._screen.get_height() - 40

        for color, label in entries:

            rect = pygame.Rect(x, y, 16, 16)

            pygame.draw.rect(self._screen, color, rect)
            pygame.draw.rect(
                self._screen, self.GRID_LINE, rect, 1
            )

            text = self._font.render(label, True, self.TEXT)
            self._screen.blit(text, (x + 22, y))

            x += 22 + text.get_width() + 16


    def _calculate_layout(
            self, grid: GridMap
    ) -> tuple[int, Position]:

        screen_width, screen_height = self._screen.get_size()

        # Determine the cell size to fit the grid into the window.
        cell_size = min(
            64,
            (screen_width - 48) // grid.width,
            (screen_height - 144) // grid.height,
        )

        if cell_size <= 0:
            raise ValueError("Grid is too large for the window")

        # Center the grid within the available drawing area.
        # Reserve space at the top and bottom for UI elements.
        origin = (
            (screen_width - grid.width * cell_size) // 2,
            72 + (
                    screen_height - 144 - grid.height * cell_size
            ) // 2,
        )

        return cell_size, origin


    @staticmethod
    def _cell_center(
            position: Position,
            cell_size: int,
            origin: Position,
    ) -> Position:

        rect = Renderer._cell_rect(
            position, cell_size, origin
        )

        return rect.center

    def _draw_path(
            self,
            result: PathResult,
            cell_size: int,
            origin: Position,
    ) -> None:

        if (
                result.status != PathStatus.FOUND
                or len(result.path) < 2
        ):
            return

        # Convert grid positions to pixel coordinates.
        points = [
            self._cell_center(position, cell_size, origin)
            for position in result.path
        ]

        pygame.draw.lines(
            self._screen,
            self.PATH_LINE,
            False,
            points,
            max(1, cell_size // 16),
        )
