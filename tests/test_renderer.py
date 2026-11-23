import pygame
import pytest

from astar import AStarPlanner
from renderer import Renderer
from scenarios import ScenarioRepository


@pytest.fixture
def surface():
    pygame.font.init()

    yield pygame.Surface((760, 620))

    pygame.font.quit()


def test_cell_rect():
    rect = Renderer._cell_rect(
        (2, 1), 40, (10, 20)
    )

    assert rect.topleft == (90, 60)
    assert rect.size == (40, 40)


def test_cell_center():
    center = Renderer._cell_center(
        (2, 1), 40, (10, 20)
    )

    assert center == (110, 80)


@pytest.mark.parametrize(
    "scenario_id, expected_size, expected_origin",
    [
        ("TC-01", 64, (220, 150)),
        ("TC-02", 64, (220, 150)),
        ("TC-03", 64, (220, 150)),
        ("TC-04", 64, (220, 150)),
        ("TC-05", 64, (156, 278)),
        ("TC-06", 47, (145, 75)),
    ],
)
def test_calculate_layout(
    surface, scenario_id, expected_size, expected_origin
):
    renderer = Renderer(surface)
    grid = ScenarioRepository.get(scenario_id).create_grid()

    cell_size, origin = renderer._calculate_layout(grid)

    assert cell_size == expected_size
    assert origin == expected_origin


@pytest.mark.parametrize(
    "scenario",
    ScenarioRepository.list_all(),
    ids=lambda scenario: scenario.scenario_id,
)
def test_draw_scenario(surface, scenario):

    grid = scenario.create_grid()
    result = AStarPlanner().plan(grid)

    renderer = Renderer(surface)
    renderer.draw(grid, result)

    cell_size, origin = renderer._calculate_layout(grid)

    # Check the rendered color of every cell.
    for y in range(grid.height):
        for x in range(grid.width):

            position = (x, y)

            rect = renderer._cell_rect(
                position, cell_size, origin
            )

            if position == grid.start == grid.goal:
                expected = Renderer.START_GOAL
            elif position == grid.start:
                expected = Renderer.START
            elif position == grid.goal:
                expected = Renderer.GOAL
            elif position in grid.obstacles:
                expected = Renderer.OBSTACLE
            elif position in result.path:
                expected = Renderer.PATH
            else:
                expected = Renderer.FREE

            pixel = surface.get_at(
                (rect.x + 3, rect.y + 3)
            )

            assert tuple(pixel)[:3] == expected

    # Verify that the path line was drawn.
    if len(result.path) >= 2:
        center = renderer._cell_center(
            result.path[0], cell_size, origin
        )

        pixel = surface.get_at(center)

        assert tuple(pixel)[:3] == Renderer.PATH_LINE
