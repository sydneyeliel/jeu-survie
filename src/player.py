import pygame
# 1. IMPORT IMPORTANT
from playerStats import PlayerStats

class Player(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        
        self.speed = 300
        self.position = pygame.Vector2(x, y)
        
        # Image (Carré rouge par défaut)
        self.image = pygame.Surface((32, 32))
        self.image.fill((255, 0, 0))
        
        self.rect = self.image.get_rect()
        self.rect.center = self.position
        
        # Touches
        self.left_pressed = False
        self.right_pressed = False
        self.up_pressed = False
        self.down_pressed = False

        # 2. INITIALISATION DES STATS (C'est ça qui manquait !)
        self.stats = PlayerStats(max_health=100, max_energy=100)

    def update(self, dt, collision_manager=None):
        # Regen passive d'énergie
        self.stats.regen_energy(5 * dt)

        # Mouvement
        movement = pygame.Vector2(0, 0)
        velocity = self.speed * dt
        
        if self.down_pressed: movement.y += velocity
        if self.up_pressed: movement.y -= velocity
        if self.right_pressed: movement.x += velocity
        if self.left_pressed: movement.x -= velocity
        
        if movement.length() == 0:
            return
        
        # Normalisation
        if movement.x != 0 and movement.y != 0:
            movement = movement.normalize() * velocity
        
        # --- Collisions X ---
        old_x = self.position.x
        self.position.x += movement.x
        self.rect.centerx = self.position.x
        
        if collision_manager and collision_manager.check_collision(self.rect):
            self.position.x = old_x
            self.rect.centerx = self.position.x
        
        # --- Collisions Y ---
        old_y = self.position.y
        self.position.y += movement.y
        self.rect.centery = self.position.y
        
        if collision_manager and collision_manager.check_collision(self.rect):
            self.position.y = old_y
            self.rect.centery = self.position.y