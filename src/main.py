import pygame
from menu import Menu
from game import Game  # Ton game.py existant

def main():
    pygame.init()
    screen = pygame.display.set_mode((1280, 720))
    pygame.display.set_caption("Island Survival - MVP")

    clock = pygame.time.Clock()
    running = True
    state = "menu"  # "menu" | "game" | "pause" | "gameover"

    menu = Menu(screen)
    game = Game()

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
                game = Game()  # Nouvelle partie
                menu.index = 0
                menu.update_selection(menu.main_buttons)
                state = "game"
            elif action == "load":
                # Implémenter load si besoin
                pass
            elif action == "quit":
                running = False

        elif state == "game":
            action = game.handle_events(events)
            if action == "pause":
                menu.index = 0
                menu.update_selection(menu.pause_buttons)
                state = "pause"

            game.update(dt)

            # ===== Check Game Over =====
            current_ecology = game.ecology_manager.get_debug_info(game.tree_manager, game.player.stats)['score']
            if game.player.stats.health <= 0 or current_ecology <= 0:
                menu.gameover_index = 0
                menu.update_selection(menu.gameover_buttons)
                state = "gameover"

        elif state == "pause":
            action = menu.update_pause(events)
            if action == "resume":
                menu.index = 0
                menu.update_selection(menu.main_buttons)
                state = "game"
            elif action == "restart":
                game = Game()  # Nouvelle partie
                state = "game"
            elif action == "menu":
                menu.index = 0
                menu.update_selection(menu.main_buttons)
                state = "menu"

        elif state == "gameover":
            action = menu.update_gameover(events)
            if action == "restart":
                game = Game()  # Nouvelle partie
                state = "game"
            elif action == "menu":
                menu.index = 0
                menu.update_selection(menu.main_buttons)
                state = "menu"

        # =====================
        # RENDER
        # =====================
        screen.fill((0, 0, 0))

        if state in ("menu", "pause", "gameover"):
            menu.render(state)
        else:
            game.render(screen)

        pygame.display.flip()

    pygame.quit()


if __name__ == "__main__":
    main()
