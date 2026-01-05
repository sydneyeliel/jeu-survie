import pygame
from menu import Menu
from game import Game
import sys  # pour exit()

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

        # Quit global si clic sur la croix
        for event in events:
            if event.type == pygame.QUIT:
                running = False

        # ===== UPDATE =====
        if state == "menu":
            action = menu.update(events)
            if action == "start":
                game = Game()
                state = "game"
            elif action == "save":
                print("Sauvegarde (à implémenter)")
            elif action == "quit":
                running = False  # QUIT ferme tout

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
                state = "game"
            elif action == "restart":
                game = Game()
                state = "game"
            elif action == "save":
                print("Sauvegarde (à implémenter)")
            elif action == "quit":
                running = False  # QUIT ferme tout immédiatement

        # ===== RENDER =====
        screen.fill((0, 0, 0))
        if state in ("menu", "pause"):
            menu.render(state)
        else:
            game.render(screen)

        pygame.display.flip()

    # ===== QUIT =====
    pygame.quit()
    sys.exit()  # quitte complètement le programme

if __name__ == "__main__":
    main()
