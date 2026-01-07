import pygame
import os

class Item(pygame.sprite.Sprite):
    def __init__(self, x, y, item_type):
        super().__init__()
        self.type = item_type
        
        # Calcul du chemin absolu
        base_dir = os.path.dirname(os.path.dirname(os.path.dirname(__file__)))
        
        # Chargement de l'image selon le type
        if item_type == "wood":
            path = os.path.join(base_dir, "assets", "tilesets", "wood.png")
        elif item_type == "seed":
            path = os.path.join(base_dir, "assets", "tilesets", "seed.png")
        elif item_type == "fish":
            path = os.path.join(base_dir, "assets", "tilesets", "fish.png")
        elif item_type == "fish_cooked":
            path = os.path.join(base_dir, "assets", "tilesets", "fish_cooked.png")
        else:
            # Fallback
            self.image = pygame.Surface((32, 32))
            self.image.fill((255, 0, 255))
            self.rect = self.image.get_rect(center=(x, y))
            return
        raw_image = pygame.image.load(path).convert_alpha()
        self.image = pygame.transform.scale(raw_image, (32, 32))  # taille slot inventaire
        self.rect = self.image.get_rect(center=(x, y))