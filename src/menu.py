import pygame
import os

# Chemin absolu vers le dossier saves
SAVE_DIR = os.path.join(os.path.dirname(__file__), "saves")
if not os.path.exists(SAVE_DIR):
    os.makedirs(SAVE_DIR)

class Menu:
    def __init__(self, screen):
        self.screen = screen
        self.width, self.height = screen.get_size()
        self.font = pygame.font.SysFont("Arial", 50)
        self.title_font = pygame.font.SysFont("Arial", 80)

        self.main_options = ["Start", "Load Game", "Quit"]
        self.pause_options = ["Resume", "Restart", "Save", "Quit"]
        self.index = 0

        # Load menu
        self.load_options = []
        self.load_index = 0
        self.in_load_menu = False

        # Save input
        self.input_active = False
        self.input_text = ""

        # Message sauvegarde
        self.save_message_timer = 0

    # ---------------------
    # RENDER MENU
    # ---------------------
    def render(self, state):
        self.screen.fill((0, 0, 0))
        if state == "menu":
            title = self.title_font.render("SURVIVAL ISLAND", True, (255, 255, 255))
            if self.in_load_menu:
                title = self.title_font.render("LOAD GAME", True, (255, 255, 0))
        elif state == "pause":
            title = self.title_font.render("PAUSED", True, (255, 0, 0))
        else:
            title = self.title_font.render("", True, (255, 255, 255))

        title_rect = title.get_rect(center=(self.width // 2, 150))
        self.screen.blit(title, title_rect)

        # Champ texte pour le save
        if self.input_active:
            input_box = pygame.Rect(self.width // 2 - 200, 350, 400, 70)
            pygame.draw.rect(self.screen, (255, 255, 255), input_box, 3)
            txt_surface = self.font.render(self.input_text, True, (255, 255, 255))
            self.screen.blit(txt_surface, (input_box.x + 10, input_box.y + 10))
        # Menu load
        elif self.in_load_menu:
            for i, option in enumerate(self.load_options):
                color = (255, 0, 0) if i == self.load_index else (255, 255, 255)
                text = self.font.render(option, True, color)
                rect = text.get_rect(center=(self.width // 2, 300 + i * 60))
                self.screen.blit(text, rect)
        # Menu principal ou pause
        else:
            options = self.main_options if state == "menu" else self.pause_options
            for i, option in enumerate(options):
                color = (255, 0, 0) if i == self.index else (255, 255, 255)
                text = self.font.render(option, True, color)
                rect = text.get_rect(center=(self.width // 2, 300 + i * 60))
                self.screen.blit(text, rect)

        # Afficher le message de sauvegarde
        if self.save_message_timer > 0:
            msg = self.font.render("Sauvegarde enregistrée !", True, (0, 255, 0))
            self.screen.blit(msg, (self.width // 2 - 200, 500))

    # ---------------------
    # UPDATE MENU PRINCIPAL
    # ---------------------
    def update(self, events):
        if self.in_load_menu:
            return self.update_load(events)
        if self.input_active:
            return self.update_input(events)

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
                        self.load_options = [f[:-5] for f in os.listdir(SAVE_DIR) if f.endswith(".json")]
                        if not self.load_options:
                            print("Aucune sauvegarde trouvée !")
                            return None
                        self.in_load_menu = True
                        self.load_index = 0
                        return None
                    elif self.index == 2:
                        return "quit"
        return None

    # ---------------------
    # UPDATE MENU PAUSE
    # ---------------------
    def update_pause(self, events):
        if self.input_active:
            return self.update_input(events)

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
                        self.input_active = True
                        self.input_text = ""
                        return None
                    elif self.index == 3:
                        return "quit"
        return None

    # ---------------------
    # UPDATE MENU LOAD GAME
    # ---------------------
    def update_load(self, events):
        for event in events:
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_UP:
                    self.load_index = (self.load_index - 1) % len(self.load_options)
                if event.key == pygame.K_DOWN:
                    self.load_index = (self.load_index + 1) % len(self.load_options)
                if event.key == pygame.K_RETURN:
                    save_name = self.load_options[self.load_index]
                    self.in_load_menu = False
                    return ("load", save_name)
                if event.key == pygame.K_ESCAPE:
                    self.in_load_menu = False
        return None

    # ---------------------
    # UPDATE INPUT TEXT
    # ---------------------
    def update_input(self, events):
        for event in events:
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_RETURN:
                    save_name = self.input_text.strip()
                    self.input_active = False
                    return ("save", save_name)
                elif event.key == pygame.K_BACKSPACE:
                    self.input_text = self.input_text[:-1]
                else:
                    if len(self.input_text) < 20:
                        self.input_text += event.unicode
        return None
