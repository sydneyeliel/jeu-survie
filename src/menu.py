import pygame
import os
from button import Button

# Directory for saves
SAVE_DIR = os.path.join(os.path.dirname(__file__), "saves")
if not os.path.exists(SAVE_DIR):
    os.makedirs(SAVE_DIR)

class Menu:
    def __init__(self, screen):
        self.screen = screen
        self.width, self.height = screen.get_size()

        self.title_font = pygame.font.SysFont("Arial", 80, bold=True)
        self.font = pygame.font.SysFont("Arial", 50)

        # ----- Main Menu Buttons -----
        self.main_buttons = [
            Button("Start", (self.width // 2, 320)),
            Button("Load Game", (self.width // 2, 400)),
            Button("Quit", (self.width // 2, 480))
        ]

        # ----- Pause Menu Buttons -----
        self.pause_buttons = [
            Button("Resume", (self.width // 2, 300)),
            Button("Save", (self.width // 2, 380)),
            Button("Restart", (self.width // 2, 460)),
            Button("Main Menu", (self.width // 2, 540))
        ]

        # ----- Game Over Buttons -----
        self.gameover_buttons = [
            Button("Restart", (self.width // 2, 360)),
            Button("Main Menu", (self.width // 2, 440))
        ]

        self.index = 0
        self.gameover_index = 0
        self.update_selection(self.main_buttons)
        self.update_selection(self.gameover_buttons)

        # Save input
        self.input_active = False
        self.input_text = ""
        self.save_message_timer = 0

    # ---------------------
    def update_selection(self, buttons):
        for i, btn in enumerate(buttons):
            if hasattr(btn, "selected"):
                btn.selected = (i == self.index)

    # ---------------------
    # Main Menu
    def update(self, events):
        buttons = self.main_buttons
        for event in events:
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_UP:
                    self.index = (self.index - 1) % len(buttons)
                    self.update_selection(buttons)
                elif event.key == pygame.K_DOWN:
                    self.index = (self.index + 1) % len(buttons)
                    self.update_selection(buttons)
                elif event.key == pygame.K_RETURN:
                    if self.index == 0:
                        return "start"
                    elif self.index == 1:
                        return "load"
                    elif self.index == 2:
                        return "quit"
        return None

    # ---------------------
    # Pause Menu
    def update_pause(self, events):
        buttons = self.pause_buttons

        # Save input
        if self.input_active:
            return self.update_input(events)

        for event in events:
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_UP:
                    self.index = (self.index - 1) % len(buttons)
                    self.update_selection(buttons)
                elif event.key == pygame.K_DOWN:
                    self.index = (self.index + 1) % len(buttons)
                    self.update_selection(buttons)
                elif event.key == pygame.K_RETURN:
                    if self.index == 0:
                        return "resume"
                    elif self.index == 1:
                        self.input_active = True
                        self.input_text = ""
                        return None
                    elif self.index == 2:
                        return "restart"
                    elif self.index == 3:
                        return "menu"
        return None

    # ---------------------
    # Game Over Menu
    def update_gameover(self, events):
        buttons = self.gameover_buttons
        for event in events:
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_UP:
                    self.gameover_index = (self.gameover_index - 1) % len(buttons)
                    for i, btn in enumerate(buttons):
                        btn.selected = (i == self.gameover_index)
                elif event.key == pygame.K_DOWN:
                    self.gameover_index = (self.gameover_index + 1) % len(buttons)
                    for i, btn in enumerate(buttons):
                        btn.selected = (i == self.gameover_index)
                elif event.key == pygame.K_RETURN:
                    if self.gameover_index == 0:
                        return "restart"
                    elif self.gameover_index == 1:
                        return "menu"
        return None

    # ---------------------
    # Save input
    def update_input(self, events):
        for event in events:
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_RETURN:
                    save_name = self.input_text.strip()
                    if save_name:
                        path = os.path.join(SAVE_DIR, f"{save_name}.json")
                        with open(path, "w") as f:
                            f.write("{}")
                        self.save_message_timer = 120
                    self.input_active = False
                    return None
                elif event.key == pygame.K_BACKSPACE:
                    self.input_text = self.input_text[:-1]
                else:
                    if len(self.input_text) < 20:
                        self.input_text += event.unicode
        return None

    # ---------------------
    # Render
    def render(self, state):
        self.screen.fill((25, 25, 35))  # fond sombre

        if state == "menu":
            title = self.title_font.render("SURVIVAL ISLAND", True, (255, 215, 0))
            self.screen.blit(title, title.get_rect(center=(self.width // 2, 180)))
            for btn in self.main_buttons:
                btn.draw(self.screen)

        elif state == "pause":
            title = self.title_font.render("PAUSED", True, (255, 80, 80))
            self.screen.blit(title, title.get_rect(center=(self.width // 2, 180)))
            for btn in self.pause_buttons:
                btn.draw(self.screen)

        elif state == "gameover":
            title = self.title_font.render("GAME OVER", True, (255, 0, 0))
            self.screen.blit(title, title.get_rect(center=(self.width // 2, 180)))
            for btn in self.gameover_buttons:
                btn.draw(self.screen)

        # Input box for saving
        if self.input_active:
            box = pygame.Rect(self.width // 2 - 200, 350, 400, 70)
            pygame.draw.rect(self.screen, (255, 255, 255), box, 3)
            txt_surf = self.font.render(self.input_text, True, (255, 255, 255))
            self.screen.blit(txt_surf, (box.x + 10, box.y + 10))

        # Display save message
        if self.save_message_timer > 0:
            msg = self.font.render("Game Saved!", True, (0, 255, 0))
            self.screen.blit(msg, (self.width // 2 - 150, 600))
            self.save_message_timer -= 1
    