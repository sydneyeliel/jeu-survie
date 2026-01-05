import pygame

class Menu:
    def __init__(self, screen):
        self.screen = screen
        self.width, self.height = screen.get_size()
        # Polices compatibles système
        self.font = pygame.font.SysFont("Arial", 60)
        self.title_font = pygame.font.SysFont("Arial", 80)

        # Options
        self.main_options = ["Start", "Save", "Quit"]
        self.pause_options = ["Resume", "Restart", "Save", "Quit"]
        self.index = 0  # option sélectionnée

    # ---------------------
    # RENDER MENU
    # ---------------------
    def render(self, state):
        self.screen.fill((0, 0, 0))  # fond noir

        # Titre
        if state == "menu":
            title_text = self.title_font.render("SURVIVAL ISLAND", True, (255, 255, 255))
        elif state == "pause":
            title_text = self.title_font.render("PAUSED", True, (255, 0, 0))
        else:
            title_text = self.title_font.render("", True, (255, 255, 255))

        title_rect = title_text.get_rect(center=(self.width // 2, 150))
        self.screen.blit(title_text, title_rect)

        # Options
        options = self.main_options if state == "menu" else self.pause_options
        for i, option in enumerate(options):
            color = (255, 0, 0) if i == self.index else (255, 255, 255)
            option_text = self.font.render(option, True, color)
            option_rect = option_text.get_rect(center=(self.width // 2, 300 + i * 80))
            self.screen.blit(option_text, option_rect)

    # ---------------------
    # UPDATE MENU PRINCIPAL
    # ---------------------
    def update(self, events):
        for event in events:
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_UP:
                    self.index = (self.index - 1) % len(self.main_options)
                if event.key == pygame.K_DOWN:
                    self.index = (self.index + 1) % len(self.main_options)
                if event.key == pygame.K_RETURN:
                    if self.index == 0:
                        return "start"
                    elif self.index == 1:
                        return "save"
                    elif self.index == 2:
                        return "quit"
        return None

    # ---------------------
    # UPDATE MENU PAUSE
    # ---------------------
    def update_pause(self, events):
        for event in events:
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_UP:
                    self.index = (self.index - 1) % len(self.pause_options)
                if event.key == pygame.K_DOWN:
                    self.index = (self.index + 1) % len(self.pause_options)
                if event.key == pygame.K_RETURN:
                    if self.index == 0:
                        return "resume"
                    elif self.index == 1:
                        return "restart"
                    elif self.index == 2:
                        return "save"
                    elif self.index == 3:
                        return "quit"
        return None
