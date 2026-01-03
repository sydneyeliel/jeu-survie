import pygame
import os

class Tree(pygame.sprite.Sprite):
    frames = []

    @classmethod
    def load_frames(cls):
        if cls.frames:
            return  # déjà chargé

        base = os.path.dirname(os.path.dirname(__file__))
        path = os.path.join(base, "assets", "tilesets", "tree1.png")
        sheet = pygame.image.load(path).convert_alpha()

        frame_width = 128   # largeur d'une frame dans ton PNG
        frame_height = 128  # hauteur d'une frame dans ton PNG
        desired_height = 128  # hauteur finale sur la map
        scale_factor = desired_height / frame_height
        scaled_width = int(frame_width * scale_factor)
        scaled_height = desired_height

        for i in range(8):
            frame = sheet.subsurface(pygame.Rect(i*frame_width, 0, frame_width, frame_height))
            frame = pygame.transform.scale(frame, (scaled_width, scaled_height))
            cls.frames.append(frame)
    
    def __init__(self, x, y):
        super().__init__()
        self.load_frames()
        self.frames_index = 0
        self.image = self.frames[self.frames_index]
        self.rect = self.image.get_rect(midbottom=(x, y))
        self.animation_timer = 0
        
        # 🔥 NOUVEAU : Hitbox du tronc (plus petite)
        # Ajuste width/height selon la taille réelle de ton tronc
        self.trunk_width = 25  # À ajuster selon ton sprite
        self.trunk_height = 25
        self.trunk_rect = pygame.Rect(
            self.rect.centerx - self.trunk_width // 2,
            self.rect.bottom - self.trunk_height,
            self.trunk_width,
            self.trunk_height
        )
    
    def update(self, dt):
        # Animation
        self.animation_timer += dt
        if self.animation_timer >= 0.2:
            self.frames_index = (self.frames_index + 1) % len(self.frames)
            self.image = self.frames[self.frames_index]
            self.animation_timer = 0
            
            # 🔥 Garde la hitbox synchronisée si l'arbre bouge

            self.trunk_rect = pygame.Rect(
                self.rect.centerx - self.trunk_width // 2,
                self.rect.bottom - self.trunk_height,
                self.trunk_width,
                self.trunk_height
                )
