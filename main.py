import pygame

from app import AppController
from renderer import Renderer

# Window dimensions and maximum frame rate.
WINDOW_SIZE = (760, 620)
FPS = 60

# Map number keys to predefined test scenarios.
SCENARIO_KEYS = {
    pygame.K_1: "TC-01",
    pygame.K_2: "TC-02",
    pygame.K_3: "TC-03",
    pygame.K_4: "TC-04",
    pygame.K_5: "TC-05",
    pygame.K_6: "TC-06",
}


def update_caption(app: AppController) -> None:
    """Update the window title to show the active scenario."""
    pygame.display.set_caption(
        f"Robot Navigation Simulator | "
        f"{app.scenario.scenario_id} - "
        f"{app.scenario.name} | Keys: 1-6"
    )


def main() -> None:
    """Initialize the application and run the Pygame event loop."""
    pygame.init()

    try:
        screen = pygame.display.set_mode(WINDOW_SIZE)
        clock = pygame.time.Clock()

        # Set up the initial scenario and renderer.
        app = AppController("TC-02")
        renderer = Renderer(screen)

        update_caption(app)
        running = True

        while running:

            # Handle user input.
            for event in pygame.event.get():

                if event.type == pygame.QUIT:
                    running = False
                    break

                elif event.type == pygame.KEYDOWN:

                    if event.key == pygame.K_ESCAPE:
                        running = False
                        break

                    elif event.key in SCENARIO_KEYS:

                        scenario_id = SCENARIO_KEYS[event.key]
                        app.load_scenario(scenario_id)    # Load the selected scenario and recalculate its path.
                        update_caption(app)

            # Exit the main loop if a quit event was received.
            if not running:
                break

            # Render the current application state.
            renderer.draw(app.grid, app.result)

            # Update the display and limit the frame rate.
            pygame.display.flip()
            clock.tick(FPS)

    finally:
        pygame.quit()   # Release Pygame resources.


if __name__ == "__main__":
    main()
