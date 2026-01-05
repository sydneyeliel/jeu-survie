import pygame


class Menu:
    def __init__(self, screen):
        self.screen = screen

        # Index séparés pour éviter les bugs
        self.main_index = 0
        self.pause_index = 0

        self.font_title = pygame.font.SysFont("arial", 72, bold=True)
        self.font_menu = pygame.font.SysFont("arial", 36)

        self.main_options = ["Start", "Quit"]
        self.pause_options = ["Resume", "Quit"]

    # =========================
    # MENU PRINCIPAL
    # =========================
    def update(self, events):
        for event in events:
            if event.type == pygame.KEYDOWN:

                if event.key == pygame.K_UP:
                    self.main_index = (self.main_index - 1) % len(self.main_options)

                elif event.key == pygame.K_DOWN:
                    self.main_index = (self.main_index + 1) % len(self.main_options)

                elif event.key in (pygame.K_RETURN, pygame.K_KP_ENTER):
                    return "start" if self.main_index == 0 else "quit"

        return None

    # =========================
    # MENU PAUSE
    # =========================
    def update_pause(self, events):
        for event in events:
            if event.type == pygame.KEYDOWN:

                if event.key == pygame.K_UP:
                    self.pause_index = (self.pause_index - 1) % len(self.pause_options)

                elif event.key == pygame.K_DOWN:
                    self.pause_index = (self.pause_index + 1) % len(self.pause_options)

                elif event.key in (pygame.K_RETURN, pygame.K_KP_ENTER):
                    return "resume" if self.pause_index == 0 else "quit"

        return None

    # =========================
    # RENDER
    # =========================
    def render(self, state):
        self.screen.fill((0, 0, 0))

        # ----- Titre -----
        title = self.font_title.render("SURVIVAL GAME", True, (255, 255, 255))
        self.screen.blit(title, (640 - title.get_width() // 2, 150))

        if state == "menu":
            options = self.main_options
            index = self.main_index
        else:
            options = self.pause_options
            index = self.pause_index

        # ----- Options -----
        for i, text in enumerate(options):
            selected = i == index
            color = (255, 80, 80) if selected else (255, 255, 255)
            size = 42 if selected else 36

            font = pygame.font.SysFont("arial", size)
            label = font.render(text, True, color)

            x = 640 - label.get_width() // 2
            y = 320 + i * 70
            self.screen.blit(label, (x, y))
