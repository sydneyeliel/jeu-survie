import pygame
import os
from button import Button

# Dossier des sauvegardes
SAVE_DIR = os.path.join(os.path.dirname(__file__), "saves")
if not os.path.exists(SAVE_DIR):
    os.makedirs(SAVE_DIR)


class Menu:
    def __init__(self, screen):
        self.screen = screen
        self.width, self.height = screen.get_size()

        self.title_font = pygame.font.SysFont("Arial", 80, bold=True)
        self.font = pygame.font.SysFont("Arial", 40)

        # ---------- MAIN MENU ----------
        self.main_buttons = [
            Button("Start", (self.width // 2, 320)),
            Button("Load Game", (self.width // 2, 400)),
            Button("Quit", (self.width // 2, 480))
        ]

        # ---------- PAUSE MENU ----------
        self.pause_buttons = [
            Button("Resume", (self.width // 2, 300)),
            Button("Save", (self.width // 2, 380)),
            Button("Restart", (self.width // 2, 460)),
            Button("Main Menu", (self.width // 2, 540))
        ]

        # ---------- SAVE MENU ----------
        self.save_buttons = [
            Button("Back", (self.width // 2 - 150, 520)),
            Button("Save", (self.width // 2 + 150, 520))
        ]

        # ---------- GAME OVER ----------
        self.gameover_buttons = [
            Button("Restart", (self.width // 2, 360)),
            Button("Main Menu", (self.width // 2, 440))
        ]

        self.index = 0
        self.save_index = 0
        self.pause_mode = "menu"  # "menu" | "save"

        self.save_input = ""
        self.max_save_chars = 10

        self.update_selection(self.main_buttons)

    # --------------------------------------------------
    def update_selection(self, buttons):
        for i, btn in enumerate(buttons):
            btn.selected = (i == self.index)

    # ==================================================
    # MAIN MENU
    def update(self, events):
        for event in events:
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_UP:
                    self.index = (self.index - 1) % len(self.main_buttons)
                    self.update_selection(self.main_buttons)
                elif event.key == pygame.K_DOWN:
                    self.index = (self.index + 1) % len(self.main_buttons)
                    self.update_selection(self.main_buttons)
                elif event.key == pygame.K_RETURN:
                    return ["start", "load", "quit"][self.index]
        return None

    # ==================================================
    # PAUSE MENU (ROUTER)
    def update_pause(self, events):
        if self.pause_mode == "menu":
            return self.update_pause_menu(events)
        else:
            return self.update_save_menu(events)

    # --------------------------------------------------
    def update_pause_menu(self, events):
        for event in events:
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_UP:
                    self.index = (self.index - 1) % len(self.pause_buttons)
                    self.update_selection(self.pause_buttons)
                elif event.key == pygame.K_DOWN:
                    self.index = (self.index + 1) % len(self.pause_buttons)
                    self.update_selection(self.pause_buttons)
                elif event.key == pygame.K_RETURN:
                    if self.index == 0:
                        return "resume"
                    elif self.index == 1:
                        self.pause_mode = "save"
                        self.save_input = ""
                        self.save_index = 0
                    elif self.index == 2:
                        return "restart"
                    elif self.index == 3:
                        return "menu"
        return None

    # --------------------------------------------------
    def update_save_menu(self, events):
        for event in events:
            if event.type == pygame.KEYDOWN:

                # Navigation entre Back / Save
                if event.key == pygame.K_LEFT:
                    self.save_index = 0

                elif event.key == pygame.K_RIGHT:
                    self.save_index = 1

                # Suppression caractère
                elif event.key == pygame.K_BACKSPACE:
                    self.save_input = self.save_input[:-1]

                # Validation
                elif event.key == pygame.K_RETURN:

                    # Bouton BACK
                    if self.save_index == 0:
                        self.pause_mode = "menu"

                    # Bouton SAVE
                    elif self.save_index == 1:
                        # Empêche sauvegarde si vide
                        if not self.save_input.strip():
                            return None

                        save_name = self.save_input
                        self.save_input = ""   # ← LA LIGNE QUI MANQUAIT
                        return ("save", save_name)

                # Saisie texte
                else:
                    if (
                        len(self.save_input) < self.max_save_chars
                        and event.unicode.isprintable()
                    ):
                        self.save_input += event.unicode

        return None


    # ==================================================
    # GAME OVER
    def update_gameover(self, events):
        for event in events:
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_UP:
                    self.index = (self.index - 1) % len(self.gameover_buttons)
                    self.update_selection(self.gameover_buttons)
                elif event.key == pygame.K_DOWN:
                    self.index = (self.index + 1) % len(self.gameover_buttons)
                    self.update_selection(self.gameover_buttons)
                elif event.key == pygame.K_RETURN:
                    return ["restart", "menu"][self.index]
        return None

    # ==================================================
    # RENDER
    def render(self, state):
        self.screen.fill((25, 25, 35))

        if state == "menu":
            self.draw_title("SURVIVAL ISLAND", (255, 215, 0))
            for btn in self.main_buttons:
                btn.draw(self.screen)

        elif state == "pause":
            if self.pause_mode == "menu":
                self.draw_title("PAUSED", (255, 80, 80))
                for btn in self.pause_buttons:
                    btn.draw(self.screen)
            else:
                self.draw_save_menu()

        elif state == "gameover":
            self.draw_title("GAME OVER", (255, 0, 0))
            for btn in self.gameover_buttons:
                btn.draw(self.screen)

    # --------------------------------------------------
    def draw_title(self, text, color):
        title = self.title_font.render(text, True, color)
        self.screen.blit(title, title.get_rect(center=(self.width // 2, 180)))

    # --------------------------------------------------
    def draw_save_menu(self):
        self.draw_title("SAVE GAME", (0, 200, 255))

        label = self.font.render("Enter Save Name:", True, (220, 220, 220))
        self.screen.blit(label, (self.width // 2 - 250, 300))

        box = pygame.Rect(self.width // 2 - 200, 350, 400, 60)
        pygame.draw.rect(self.screen, (255, 255, 255), box, 2)

        txt = self.font.render(self.save_input, True, (255, 255, 255))
        self.screen.blit(txt, (box.x + 10, box.y + 10))

        for i, btn in enumerate(self.save_buttons):
            btn.selected = (i == self.save_index)
            btn.disabled = (btn.text == "Save" and not self.save_input.strip())
            btn.draw(self.screen)
