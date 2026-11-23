import pygame

from astar import AStarPlanner
from renderer import Renderer
from scenarios import ScenarioRepository


def main() -> None:

    pygame.init()

    try:
        screen = pygame.display.set_mode((760, 620))

        pygame.display.set_caption(
            "Robot Navigation Simulator"
        )

        clock = pygame.time.Clock()

        # Load a predefined scenario.
        scenario = ScenarioRepository.get("TC-02")
        grid = scenario.create_grid()

        # Calculate the path once.
        result = AStarPlanner().plan(grid)

        renderer = Renderer(screen)

        running = True

        while running:

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False

            if not running:
                break

            renderer.draw(grid, result)

            pygame.display.flip()

            clock.tick(60)

    finally:
        pygame.quit()


if __name__ == "__main__":
    main()
