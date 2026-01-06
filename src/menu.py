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

        self.index = 0
        self.update_selection(self.main_buttons)

        # Save input
        self.input_active = False
        self.input_text = ""

        # Save message timer
        self.save_message_timer = 0

    # ---------------------
    # Update selection for buttons
    # ---------------------
    def update_selection(self, buttons):
        for i, btn in enumerate(buttons):
            btn.selected = (i == self.index)

    # ---------------------
    # Update Main Menu
    # ---------------------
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
    # Update Pause Menu
    # ---------------------
    def update_pause(self, events):
        buttons = self.pause_buttons

        # If save input is active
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
                        return "menu"  # return to main menu
        return None

    # ---------------------
    # Update Save Input
    # ---------------------
    def update_input(self, events):
        for event in events:
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_RETURN:
                    save_name = self.input_text.strip()
                    if save_name:
                        path = os.path.join(SAVE_DIR, f"{save_name}.json")
                        with open(path, "w") as f:
                            f.write("{}")  # replace with your game data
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
    # ---------------------
    def render(self, state):
        # Fond sombre + gradient léger
        self.screen.fill((25, 25, 35))

        # Titre
        if state == "menu":
            title = self.title_font.render("SURVIVAL ISLAND", True, (255, 215, 0))
            self.screen.blit(title, title.get_rect(center=(self.width // 2, 180)))
            for btn in self.main_buttons:
                self.draw_button(btn)

        elif state == "pause":
            title = self.title_font.render("PAUSED", True, (255, 80, 80))
            self.screen.blit(title, title.get_rect(center=(self.width // 2, 180)))
            for btn in self.pause_buttons:
                self.draw_button(btn)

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

    # ---------------------
    # Draw Button with style
    # ---------------------
    def draw_button(self, btn):
        # Box
        rect = pygame.Rect(btn.pos[0] - 150, btn.pos[1] - 40, 300, 70)
        color = (255, 80, 80) if btn.selected else (50, 50, 70)
        pygame.draw.rect(self.screen, color, rect, border_radius=12)

        # Text
        font_size = 48 if btn.selected else 36
        font = pygame.font.SysFont("Arial", font_size, bold=True)
        text_surf = font.render(btn.text, True, (255, 255, 255))
        self.screen.blit(text_surf, (rect.centerx - text_surf.get_width() // 2,
                                     rect.centery - text_surf.get_height() // 2))
