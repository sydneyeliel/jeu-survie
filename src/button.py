import pygame

class Button:
    def __init__(self, text, center, size=(420, 70)):
        self.text = text
        self.rect = pygame.Rect(0, 0, *size)
        self.rect.center = center

        self.font = pygame.font.SysFont("Arial", 48)
        self.selected = False

    def draw(self, screen):
        bg_color = (40, 40, 40)
        border_color = (160, 160, 160)
        text_color = (255, 255, 255)

        if self.selected:
            bg_color = (200, 60, 60)
            border_color = (255, 255, 255)

        pygame.draw.rect(screen, bg_color, self.rect, border_radius=16)
        pygame.draw.rect(screen, border_color, self.rect, 3, border_radius=16)

        text_surf = self.font.render(self.text, True, text_color)
        text_rect = text_surf.get_rect(center=self.rect.center)
        screen.blit(text_surf, text_rect)
