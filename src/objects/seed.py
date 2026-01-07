import pygame
import os

class Seed(pygame.sprite.Sprite):
    """Représente une graine plantée en train de pousser"""
    
    # Charge l'icône une seule fois (variable de classe)
    seed_icon = None
    
    @classmethod
    def load_icon(cls):
        """Charge l'icône de graine"""
        if cls.seed_icon is None:
            base_dir = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
            seed_path = os.path.join(base_dir, "assets", "tilesets", "seed.png")
            cls.seed_icon = pygame.image.load(seed_path).convert_alpha()
            cls.seed_icon = pygame.transform.scale(cls.seed_icon, (24, 24))
    
    def __init__(self, x, y):
        super().__init__()
        self.load_icon()
        
        self.world_x = x
        self.world_y = y
        self.growth_timer = 0
        self.growth_duration = 10.0  # 10 secondes pour pousser
        
        # Image et rect pour Pyscroll
        self.image = self.seed_icon.copy()
        self.rect = self.image.get_rect(center=(x, y))
        
    def update(self, dt):
        """Met à jour la croissance. Retourne True si l'arbre est prêt."""
        self.growth_timer += dt
        return self.growth_timer >= self.growth_duration
    
    def get_progress(self):
        """Retourne le pourcentage de croissance (0-100)"""
        return min((self.growth_timer / self.growth_duration) * 100, 100)