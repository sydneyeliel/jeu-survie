import pygame


class Menu:
    def __init__(self, screen, audio):
        self.screen = screen
        self.audio = audio
        self.options = ["Jouer", "Quitter"]
        self.index = 0

        self.title_font = pygame.font.SysFont("arial", 72, bold=True)
        self.font = pygame.font.SysFont("arial", 36)

    def update(self, events):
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

        return None

    def draw(self):
        self.screen.fill((0, 0, 0))

        title = self.title_font.render("SURVIVAL ISLAND", True, (255, 255, 255))
        self.screen.blit(title, (640 - title.get_width() // 2, 150))

        for i, text in enumerate(self.options):
            color = (255, 0, 0) if i == self.index else (255, 255, 255)
            label = self.font.render(text, True, color)
            self.screen.blit(label, (640 - label.get_width() // 2, 320 + i * 60))

        pygame.display.flip()
