import pygame

class Button:
    def __init__(self, text, pos):
        self.text = text
        self.pos = pos  # (x, y)
        self.selected = False

        # On peut préparer un rect pour plus tard (utile pour collisions)
        self.font = pygame.font.SysFont("Arial", 36)
        self.text_surf = self.font.render(self.text, True, (255, 255, 255))
        self.rect = self.text_surf.get_rect(center=self.pos)

    def draw(self, screen):
        # Box autour du texte
        rect = pygame.Rect(self.pos[0] - 150, self.pos[1] - 40, 300, 70)
        color = (255, 80, 80) if self.selected else (50, 50, 70)
        pygame.draw.rect(screen, color, rect, border_radius=12)

        # Texte
        font_size = 48 if self.selected else 36
        font = pygame.font.SysFont("Arial", font_size, bold=True)
        text_surf = font.render(self.text, True, (255, 255, 255))
        screen.blit(text_surf, (rect.centerx - text_surf.get_width() // 2,
                                rect.centery - text_surf.get_height() // 2))
