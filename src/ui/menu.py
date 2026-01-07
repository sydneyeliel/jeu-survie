import pygame
import os
from button import Button

SAVE_DIR = os.path.join(os.path.dirname(__file__), "saves")
if not os.path.exists(SAVE_DIR):
    os.makedirs(SAVE_DIR)

class Menu:
    def __init__(self, screen, audio):
        self.screen = screen
        self.audio = audio
        self.options = ["Jouer", "Quitter"]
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

        # ---------- LOAD GAME ----------
        self.menu_mode = "main"  # "main" | "load"
        self.load_saves = []
        self.load_index = 0
        self.load_scroll = 0
        self.visible_slots = 6
        self.slot_height = 60
        self.load_back_button = Button("Back", (self.width//2 - 250, 0))  # sera repositionné

        # ---------- PAUSE / SAVE ----------
        self.index = 0
        self.save_index = 0
        self.pause_mode = "menu"  # "menu" | "save"
        self.save_input = ""
        self.max_save_chars = 10

        self.update_selection(self.main_buttons)

    # ---------- UTILS ----------
    def update_selection(self, buttons):
        for i, btn in enumerate(buttons):
            btn.selected = (i == self.index)

    def draw_title(self, text, color):
        title = self.title_font.render(text, True, color)
        self.screen.blit(title, title.get_rect(center=(self.width // 2, 180)))

    # ---------- REFRESH SAVES ----------
    def refresh_saves(self):
        if not os.path.exists(SAVE_DIR):
            self.load_saves = []
            return
        self.load_saves = sorted(
            [f.replace(".json","") for f in os.listdir(SAVE_DIR) if f.endswith(".json")]
        )
        self.load_index = 0
        self.load_scroll = 0

    # ---------- UPDATE ----------

        self.title_font = pygame.font.SysFont("arial", 72, bold=True)
        self.font = pygame.font.SysFont("arial", 36)

    def update(self, events):
        if self.menu_mode == "main":
            return self.update_main_menu(events)
        else:
            return self.update_load_menu(events)

    # ---------- MAIN MENU ----------
    def update_main_menu(self, events):
        for event in events:
            if event.type == pygame.KEYDOWN:

                if event.key == pygame.K_UP:
                    self.index = (self.index - 1) % len(self.options)
                    self.audio.play_sfx("move")

                elif event.key == pygame.K_DOWN:
                    self.index = (self.index + 1) % len(self.options)
                    self.audio.play_sfx("move")

                elif event.key == pygame.K_RETURN:
                    self.audio.play_sfx("select")
                    if self.index == 0:
                        return "start"
                    else:
                        return "quit"

                    self.index = (self.index - 1) % len(self.main_buttons)
                    self.update_selection(self.main_buttons)
                elif event.key == pygame.K_DOWN:
                    self.index = (self.index + 1) % len(self.main_buttons)
                    self.update_selection(self.main_buttons)
                elif event.key == pygame.K_RETURN:
                    if self.index == 0:
                        return "start"
                    elif self.index == 1:  # LOAD GAME
                        self.menu_mode = "load"
                        self.refresh_saves()
                    elif self.index == 2:
                        return "quit"
        return None

    # ---------- LOAD MENU ----------
    def update_load_menu(self, events):
        if not self.load_saves:
            for event in events:
                if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
                    self.menu_mode = "main"
            return None

        for event in events:
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_UP:
                    if self.load_index == -1:
                        self.load_index = len(self.load_saves)-1
                    else:
                        self.load_index = max(-1, self.load_index - 1)
                elif event.key == pygame.K_DOWN:
                    if self.load_index < len(self.load_saves)-1:
                        self.load_index += 1
                    else:
                        self.load_index = -1  # Back
                elif event.key == pygame.K_RETURN:
                    if self.load_index == -1:
                        self.menu_mode = "main"
                        return None
                    else:
                        return ("load", self.load_saves[self.load_index])
                elif event.key == pygame.K_ESCAPE:
                    self.menu_mode = "main"

        # Scroll automatique
        if self.load_index >= 0:
            if self.load_index < self.load_scroll:
                self.load_scroll = self.load_index
            elif self.load_index >= self.load_scroll + self.visible_slots:
                self.load_scroll = self.load_index - self.visible_slots + 1

        return None

    # ---------- PAUSE ----------
    def update_pause(self, events):
        if self.pause_mode == "menu":
            return self.update_pause_menu(events)
        else:
            return self.update_save_menu(events)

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

    # ---------- SAVE MENU ----------
    def update_save_menu(self, events):
        for event in events:
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_LEFT:
                    self.save_index = 0
                elif event.key == pygame.K_RIGHT:
                    self.save_index = 1
                elif event.key == pygame.K_BACKSPACE:
                    self.save_input = self.save_input[:-1]
                elif event.key == pygame.K_RETURN:
                    if self.save_index == 0:
                        self.pause_mode = "menu"
                    elif self.save_index == 1:
                        if not self.save_input.strip():
                            return None
                        save_name = self.save_input
                        self.save_input = ""
                        return ("save", save_name)
                else:
                    if len(self.save_input) < self.max_save_chars and event.unicode.isprintable():
                        self.save_input += event.unicode
        return None

    # ---------- GAME OVER ----------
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

    # ---------- RENDER ----------
    def render(self, state):
        self.screen.fill((25,25,35))

        if state == "menu":
            if self.menu_mode == "main":
                self.draw_title("SURVIVAL ISLAND", (255,215,0))
                for btn in self.main_buttons:
                    btn.draw(self.screen)
            else:
                self.draw_load_menu()

        elif state == "pause":
            if self.pause_mode == "menu":
                self.draw_title("PAUSED", (255,80,80))
                for btn in self.pause_buttons:
                    btn.draw(self.screen)
            else:
                self.draw_save_menu()

        elif state == "gameover":
            self.draw_title("GAME OVER", (255,0,0))
            for btn in self.gameover_buttons:
                btn.draw(self.screen)

    # ---------- DRAW SAVE MENU ----------
    def draw_save_menu(self):
        self.draw_title("SAVE GAME", (0,200,255))

        label = self.font.render("Enter Save Name:", True, (220,220,220))
        self.screen.blit(label, (self.width//2 - 250, 300))

        box = pygame.Rect(self.width//2 - 200, 350, 400, 60)
        pygame.draw.rect(self.screen, (255,255,255), box, 2)

        txt = self.font.render(self.save_input, True, (255,255,255))
        self.screen.blit(txt, (box.x+10, box.y+10))

        for i, btn in enumerate(self.save_buttons):
            btn.selected = (i == self.save_index)
            btn.disabled = (btn.text=="Save" and not self.save_input.strip())
            btn.draw(self.screen)

    def draw_load_menu(self):
        self.draw_title("LOAD GAME", (0,200,255))

        # Position du tableau
        table_start_y = 250
        table_start_x = self.width//2 - 250
        table_width = 500
        table_height = self.visible_slots * self.slot_height  # 6 lignes visibles

        # Fond tableau
        pygame.draw.rect(self.screen, (40,40,60), (table_start_x, table_start_y, table_width, table_height), border_radius=8)

        # Dessin des lignes de sauvegarde
        for i in range(self.visible_slots):
            save_idx = self.load_scroll + i
            if save_idx >= len(self.load_saves):
                break
            y = table_start_y + i*self.slot_height
            rect = pygame.Rect(table_start_x, y, table_width, self.slot_height)
            selected = (save_idx == self.load_index)
            color = (255,80,80) if selected else (50,50,70)
            pygame.draw.rect(self.screen, color, rect, border_radius=4)

            txt = self.font.render(self.load_saves[save_idx], True, (255,255,255))
            self.screen.blit(txt, (rect.x+20, rect.y+10))

        # Barre de scroll à droite
        if len(self.load_saves) > self.visible_slots:
            bar_x = table_start_x + table_width + 10
            bar_y = table_start_y
            bar_width = 12
            bar_height = int(table_height * self.visible_slots / len(self.load_saves))
            scroll_y = bar_y + int(table_height * self.load_scroll / len(self.load_saves))
            pygame.draw.rect(self.screen, (180,180,180), (bar_x, bar_y, bar_width, table_height), border_radius=6)
            pygame.draw.rect(self.screen, (255,200,50), (bar_x, scroll_y, bar_width, bar_height), border_radius=6)

        # Bouton Back **en bas à gauche de l'écran**, en dehors du tableau
        back_x = table_start_x
        back_y = table_start_y + table_height + 50  # espace en dessous du tableau
        self.load_back_button.pos = (back_x, back_y)
        self.load_back_button.selected = (self.load_index == -1)
        self.load_back_button.draw(self.screen)
    def draw(self):
        self.screen.fill((0, 0, 0))

        title = self.title_font.render("SURVIVAL ISLAND", True, (255, 255, 255))
        self.screen.blit(title, (640 - title.get_width() // 2, 150))

        for i, text in enumerate(self.options):
            color = (255, 0, 0) if i == self.index else (255, 255, 255)
            label = self.font.render(text, True, color)
            self.screen.blit(label, (640 - label.get_width() // 2, 320 + i * 60))

        pygame.display.flip()
