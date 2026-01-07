import pygame
import os
import sys

# Ajouter src/ au path Python
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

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
                
            elif action == "quit":
                running = False

        # ---------- GAME ----------
        elif state == "game" and game:
            action = game.handle_events(events)
            
            if action == "pause":
                menu.index = 0
                menu.update_selection(menu.pause_buttons)
                state = "pause"

            game.update(dt)

            # Vérifier Game Over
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
                state = "game"
                
            elif action == "quit":
                running = False  # Quitter complètement le jeu

        # ---------- GAME OVER ----------
        elif state == "gameover":
            action = menu.update_gameover(events)
            
            if action == "restart":
                game = Game(audio)
                state = "game"
                
            elif action == "menu":
                menu.index = 0
                menu.update_selection(menu.main_buttons)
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