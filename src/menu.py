import pygame


class Menu:
    def __init__(self, screen):
        self.screen = screen
        self.index = 0

        self.font_title = pygame.font.SysFont("arial", 72, bold=True)
        self.font_menu = pygame.font.SysFont("arial", 36)

        self.main_options = ["Start", "Quit"]
        self.pause_options = ["Resume", "Quit"]

    # -------------------------

    def update(self, events):
        for event in events:
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_UP:
                    self.index = (self.index - 1) % len(self.main_options)
                if event.key == pygame.K_DOWN:
                    self.index = (self.index + 1) % len(self.main_options)
                if event.key == pygame.K_RETURN:
                    return "start" if self.index == 0 else "quit"
        return None

    # -------------------------

    def update_pause(self, events):
        for event in events:
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_UP:
                    self.index = (self.index - 1) % len(self.pause_options)
                if event.key == pygame.K_DOWN:
                    self.index = (self.index + 1) % len(self.pause_options)
                if event.key == pygame.K_RETURN:
                    return "resume" if self.index == 0 else "quit"
        return None

    # -------------------------

    def render(self, state):
        self.screen.fill((0, 0, 0))

        title = self.font_title.render("SURVIVAL GAME", True, (255, 255, 255))
        self.screen.blit(title, (640 - title.get_width() // 2, 160))

        options = self.main_options if state == "menu" else self.pause_options

        for i, text in enumerate(options):
            selected = i == self.index
            color = (255, 0, 0) if selected else (255, 255, 255)
            scale = 1.2 if selected else 1.0

            font = pygame.font.SysFont("arial", int(36 * scale))
            label = font.render(text, True, color)

            x = 640 - label.get_width() // 2
            y = 320 + i * 60
            self.screen.blit(label, (x, y))
