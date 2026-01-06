import pygame
import os

from menu import Menu
from game import Game


def main():
    pygame.init()

    # Fenêtre principale (menu + jeu)
    screen = pygame.display.set_mode((1280, 720))
    pygame.display.set_caption("Island Survival - MVP")

    clock = pygame.time.Clock()
    running = True

    # États possibles
    state = "menu"  # "menu" | "game" | "pause" | "gameover"

    # Instances
    menu = Menu(screen)
    game = None

    while running:
        dt = clock.tick(60) / 1000
        events = pygame.event.get()

        for event in events:
            if event.type == pygame.QUIT:
                running = False

        # =====================
        # UPDATE LOGIC
        # =====================

        # ---------- MENU ----------
        if state == "menu":
            action = menu.update(events)

            if action == "start":
                game = Game()
                menu.index = 0
                menu.update_selection(menu.main_buttons)
                state = "game"

            elif action == "load":
                # Load Game sera implémenté plus tard
                pass

            elif action == "quit":
                running = False

        # ---------- GAME ----------
        elif state == "game":
            action = game.handle_events(events)

            if action == "pause":
                menu.index = 0
                menu.pause_mode = "menu"
                menu.update_selection(menu.pause_buttons)
                state = "pause"

            game.update(dt)

            # ----- GAME OVER CHECK -----
            current_ecology = game.ecology_manager.get_debug_info(
                game.tree_manager,
                game.player.stats
            )["score"]

            if game.player.stats.health <= 0 or current_ecology <= 0:
                menu.index = 0
                menu.update_selection(menu.gameover_buttons)
                state = "gameover"

        # ---------- PAUSE ----------
        elif state == "pause":
            action = menu.update_pause(events)

            if action == "resume":
                menu.pause_mode = "menu"
                state = "game"

            elif action == "restart":
                menu.pause_mode = "menu"
                game = Game()
                state = "game"

            elif action == "menu":
                menu.pause_mode = "menu"
                menu.index = 0
                menu.update_selection(menu.main_buttons)
                state = "menu"

            elif isinstance(action, tuple) and action[0] == "save":
                save_name = action[1]

                save_dir = os.path.join(os.path.dirname(__file__), "saves")
                if not os.path.exists(save_dir):
                    os.makedirs(save_dir)

                save_path = os.path.join(save_dir, f"{save_name}.json")
                with open(save_path, "w") as f:
                    f.write("{}")

        # ---------- GAME OVER ----------
        elif state == "gameover":
            action = menu.update_gameover(events)

            if action == "restart":
                game = Game()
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
