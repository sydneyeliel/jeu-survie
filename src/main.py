import pygame
import os
from menu import Menu
from game import Game
from audio import Audio

def main():
    pygame.init()
    screen = pygame.display.set_mode((1280, 720))
    pygame.display.set_caption("Island Survival")

    audio = Audio("assets/sounds")

    # Charger sons
    #audio.load_sound("move", "move.wav")
    #audio.load_sound("select", "select.wav")
    #audio.load_sound("footstep", "footstep.wav")

    # Musique menu
    #audio.play_music("coc.mp3", volume=0.5,)

    menu = Menu(screen, audio)
    clock = pygame.time.Clock()
    running = True
    state = "menu"  # "menu" | "game" | "pause" | "gameover"

    menu = Menu(screen)
    game = None

    while running:
        clock.tick(60)
        events = pygame.event.get()

        for event in events:
            if event.type == pygame.QUIT:
                running = False

        # ---------- MENU ----------
        if state == "menu":
            action = menu.update(events)
            if action == "start":
                game = Game()
                menu.index = 0
                menu.update_selection(menu.main_buttons)
                state = "game"

            elif isinstance(action, tuple) and action[0] == "load":
                save_name = action[1]
                print(f"Selected save: {save_name}")
                # plus tard : game.load(save_name)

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

            # Game over check
            current_ecology = game.ecology_manager.get_debug_info(
                game.tree_manager, game.player.stats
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
        action = menu.update(events)
        menu.draw()

        if action == "start":
            audio.stop_music()
            game = Game(audio)
            game.run()
            audio.play_music("menu_music.mp3")

        elif action == "quit":
            running = False

        # ---------- RENDER ----------
        screen.fill((0, 0, 0))
        if state in ("menu", "pause", "gameover"):
            menu.render(state)
        else:
            game.render(screen)

        pygame.display.flip()

    pygame.quit()


if __name__ == "__main__":
    main()
