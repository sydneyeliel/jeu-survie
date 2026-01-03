import pygame
import os

class Item(pygame.sprite.Sprite):
    def __init__(self, x, y, item_type):
        super().__init__()
        base = os.path.dirname(os.path.dirname(__file__))

        path = os.path.join(base, "assets", "tilesets", f"{item_type}.png")
        self.image = pygame.image.load(path).convert_alpha()
        self.image = pygame.transform.scale(self.image, (32, 32))  # taille slot inventaire

        self.rect = self.image.get_rect(center=(x, y))
        self.type = item_type
