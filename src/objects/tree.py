import pygame
import os
from systems.animationSystem import AnimationSystem

class Tree(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        
        #  Configuration de l'animation
        base_dir = os.path.dirname(os.path.dirname(os.path.dirname(__file__)))
        spritesheet_path = os.path.join(base_dir, "assets", "tilesets", "tree1.png")
        
        # Configuration des 8 frames (128x128 chacune, sur une ligne)
        frame_config = {
            "idle": [
                (i * 128, 0, 128, 128)  # (x, y, width, height) pour chaque frame
                for i in range(8)
            ]
        }
        
        # Créer le système d'animation
        self.animation = AnimationSystem(
            spritesheet_path,
            frame_config,
            animation_speed=0.2
        )
        
        # Lancer l'animation
        self.animation.play("idle")
        
        # Image et rect
        self.image = self.animation.get_current_frame()
        self.rect = self.image.get_rect(midbottom=(x, y))
        
        #  Hitbox du tronc (collision plus précise)
        self.trunk_width = 25
        self.trunk_height = 25
        self.trunk_rect = pygame.Rect(
            self.rect.centerx - self.trunk_width // 2,
            self.rect.bottom - self.trunk_height,
            self.trunk_width,
            self.trunk_height
        )
    
    def update(self, dt):
        #  Met à jour l'animation
        self.animation.update(dt)
        self.image = self.animation.get_current_frame()
        
        #  Garde la hitbox synchronisée
        self.trunk_rect = pygame.Rect(
            self.rect.centerx - self.trunk_width // 2,
            self.rect.bottom - self.trunk_height,
            self.trunk_width,
            self.trunk_height
        )