
import pygame
import os
from ui.menu import Menu
from core.game import Game
from audio import Audio

def main():
    pygame.init()
    screen = pygame.display.set_mode((1280, 720))
    pygame.display.set_caption("Island Survival")

    clock = pygame.time.Clock()
    running = True
    state = "menu"  # "menu" | "game" | "pause" | "gameover"

    # --- Audio ---
    audio = Audio("assets/sounds")
    # Charger les sons si nécessaire
    # audio.load_sound("move", "move.wav")
    # audio.load_sound("select", "select.wav")
    # audio.load_sound("footstep", "footstep.wav")

    # Jouer la musique du menu
    # audio.play_music("menu_music.mp3", volume=0.5)

    # --- Menu ---
    menu = Menu(screen, audio)
    game = None

    while running:
        dt = clock.tick(60) / 1000
        events = pygame.event.get()

        for event in events:
            if event.type == pygame.QUIT:
                running = False

        # ---------- MENU ----------
        if state == "menu":
            action = menu.update(events)
            if action == "start":
                game = Game(audio)
                state = "game"
            elif isinstance(action, tuple) and action[0] == "load":
                save_name = action[1]
                print(f"Selected save: {save_name}")
                # plus tard : game.load(save_name)
            elif action == "quit":
                running = False

        # ---------- GAME ----------
        elif state == "game" and game:
            action = game.handle_events(events)
            if action == "pause":
                menu.pause_mode = "menu"
                state = "pause"
            game.update(dt)

            # Vérifier Game Over
            current_ecology = game.ecology_manager.get_debug_info(
                game.tree_manager, game.player.stats
            )["score"]

            if game.player.stats.health <= 0 or current_ecology <= 0:
                state = "gameover"

        # ---------- PAUSE ----------
        elif state == "pause":
            action = menu.update_pause(events)
            if action == "resume":
                state = "game"
            elif action == "restart":
                game = Game(audio)
                state = "game"
            elif action == "menu":
                menu.index = 0
                state = "menu"
            elif isinstance(action, tuple) and action[0] == "save":
                save_name = action[1]
                save_dir = os.path.join(os.path.dirname(__file__), "saves")
                os.makedirs(save_dir, exist_ok=True)
                save_path = os.path.join(save_dir, f"{save_name}.json")
                with open(save_path, "w") as f:
                    f.write("{}")

        # ---------- GAME OVER ----------
        elif state == "gameover":
            action = menu.update_gameover(events)
            if action == "restart":
                game = Game(audio)
                state = "game"
            elif action == "menu":
                menu.index = 0
                state = "menu"

        # ---------- RENDER ----------
        screen.fill((0, 0, 0))
        if state in ("menu", "pause", "gameover"):
            menu.render(state)
        elif state == "game" and game:
            game.render(screen)

        pygame.display.flip()

    pygame.quit()


if __name__ == "__main__":
    main()
