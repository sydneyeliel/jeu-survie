import pygame
from button import Button


class Menu:
    def __init__(self, screen, audio):
        self.screen = screen
        self.audio = audio
        self.width, self.height = screen.get_size()

        self.title_font = pygame.font.SysFont("Arial", 80, bold=True)
        self.font = pygame.font.SysFont("Arial", 40)

        # ---------- MAIN MENU ----------
        self.main_buttons = [
            Button("Start", (self.width // 2, 320)),
            Button("Quit", (self.width // 2, 400))
        ]

        # ---------- PAUSE MENU ----------
        self.pause_buttons = [
            Button("Resume", (self.width // 2, 320)),
            Button("Quit", (self.width // 2, 400))
        ]

        # ---------- GAME OVER ----------
        self.gameover_buttons = [
            Button("Restart", (self.width // 2, 360)),
            Button("Main Menu", (self.width // 2, 440))
        ]

        # ---------- INDEX ----------
        self.index = 0

        self.update_selection(self.main_buttons)

    # ---------- UTILS ----------
    def update_selection(self, buttons):
        for i, btn in enumerate(buttons):
            btn.selected = (i == self.index)

    def draw_title(self, text, color):
        title = self.title_font.render(text, True, color)
        self.screen.blit(title, title.get_rect(center=(self.width // 2, 180)))

    # ---------- UPDATE ----------
    def update(self, events):
        return self.update_main_menu(events)

    # ---------- MAIN MENU ----------
    def update_main_menu(self, events):
        for event in events:
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_UP:
                    self.index = (self.index - 1) % len(self.main_buttons)
                    self.update_selection(self.main_buttons)
                elif event.key == pygame.K_DOWN:
                    self.index = (self.index + 1) % len(self.main_buttons)
                    self.update_selection(self.main_buttons)
                elif event.key == pygame.K_RETURN:
                    if self.index == 0:       # Start
                        return "start"
                    elif self.index == 1:     # Quit
                        return "quit"
        return None

    # ---------- PAUSE ----------
    def update_pause(self, events):
        for event in events:
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_UP:
                    self.index = (self.index - 1) % len(self.pause_buttons)
                    self.update_selection(self.pause_buttons)
                elif event.key == pygame.K_DOWN:
                    self.index = (self.index + 1) % len(self.pause_buttons)
                    self.update_selection(self.pause_buttons)
                elif event.key == pygame.K_RETURN:
                    if self.index == 0:       # Resume
                        return "resume"
                    elif self.index == 1:     # Quit
                        return "quit"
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
        self.screen.fill((25, 25, 35))

        if state == "menu":
            self.draw_title("SURVIVAL ISLAND", (255, 215, 0))
            for btn in self.main_buttons:
                btn.draw(self.screen)

        elif state == "pause":
            self.draw_title("PAUSED", (255, 80, 80))
            for btn in self.pause_buttons:
                btn.draw(self.screen)

        elif state == "gameover":
            self.draw_title("GAME OVER", (255, 0, 0))
            for btn in self.gameover_buttons:
                btn.draw(self.screen)