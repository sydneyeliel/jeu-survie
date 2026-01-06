import pygame
from menu import Menu
from game import Game  # Make sure you have this class implemented

def main():
    pygame.init()
    screen = pygame.display.set_mode((1280, 720))
    pygame.display.set_caption("Survival Game")

    clock = pygame.time.Clock()
    running = True
    state = "menu"  # "menu" | "game" | "pause"

    menu = Menu(screen)
    game = Game()  # Your game class

    while running:
        dt = clock.tick(60) / 1000
        events = pygame.event.get()

        for event in events:
            if event.type == pygame.QUIT:
                running = False

        # =====================
        # UPDATE LOGIC
        # =====================
        if state == "menu":
            action = menu.update(events)
            if action == "start":
                game = Game()  # Start new game
                menu.index = 0
                menu.update_selection(menu.main_buttons)
                state = "game"
            elif action == "load":
                # You can implement load logic here later
                pass
            elif action == "quit":
                running = False

        elif state == "game":
            action = game.handle_events(events)  # Your game input
            if action == "pause":
                menu.index = 0
                menu.update_selection(menu.pause_buttons)
                state = "pause"
            elif action == "quit":
                running = False

            game.update(dt)

        elif state == "pause":
            action = menu.update_pause(events)

            if action == "resume":
                menu.index = 0
                menu.update_selection(menu.main_buttons)
                state = "game"

            elif action == "restart":
                game = Game()  # Restart current game
                state = "game"

            elif action == "menu":
                menu.index = 0
                menu.update_selection(menu.main_buttons)
                state = "menu"

        # =====================
        # RENDER
        # =====================
        screen.fill((0, 0, 0))

        if state in ("menu", "pause"):
            menu.render(state)
        else:
            game.render(screen)

        pygame.display.flip()

    pygame.quit()

if __name__ == "__main__":
    main()
