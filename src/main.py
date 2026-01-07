
import pygame
from ui.menu import Menu
from core.game import Game


def main():
    pygame.init()
    screen = pygame.display.set_mode((1280, 720))
    pygame.display.set_caption("Survival Game")

    clock = pygame.time.Clock()
    running = True

    state = "menu"   # menu | game | pause

    menu = Menu(screen)
    game = Game()

    while running:
        dt = clock.tick(60) / 1000
        events = pygame.event.get()

        for event in events:
            if event.type == pygame.QUIT:
                running = False

        # ===== UPDATE =====
        if state == "menu":
            action = menu.update(events)
            if action == "start":
                 menu.index = 0 
                 state = "game"
            elif action == "quit":
                running = False

        elif state == "game":
            action = game.handle_events(events)
            if action == "pause":
                state = "pause"
            elif action == "quit":
                running = False

            game.update(dt)

        elif state == "pause":
            action = menu.update_pause(events)
            if action == "resume":
                menu.index = 0
                state = "game"
            elif action == "quit":
                running = False

        # ===== RENDER =====
        screen.fill((0, 0, 0))

        if state in ("menu", "pause"):
            menu.render(state)
        else:
            game.render(screen)

        pygame.display.flip()

    pygame.quit()


if __name__ == "__main__":
    main()
