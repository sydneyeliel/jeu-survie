import pygame

class Player(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        
        self.speed = 300
        self.position = pygame.Vector2(x, y)
        
        # Crée l'image du sprite
        self.image = pygame.Surface((32, 32))
        self.image.fill((255, 0, 0))
        
        self.rect = self.image.get_rect()
        self.rect.center = self.position
        
        # Flags de direction
        self.left_pressed = False
        self.right_pressed = False
        self.up_pressed = False
        self.down_pressed = False
    
    def update(self, dt, collision_manager=None):
        movement = pygame.Vector2(0, 0)
        velocity = self.speed * dt
        
        if self.down_pressed:
            movement.y += velocity
        if self.up_pressed:
            movement.y -= velocity
        if self.right_pressed:
            movement.x += velocity
        if self.left_pressed:
            movement.x -= velocity
        
        if movement.x == 0 and movement.y == 0:
            return
        
        # Normalisation diagonale
        if movement.x != 0 and movement.y != 0:
            movement.x *= 0.7071
            movement.y *= 0.7071
        
        # ===== Collision en X =====
        old_x = self.position.x
        self.position.x += movement.x
        self.rect.centerx = self.position.x
        
        if collision_manager:
            collision_x = collision_manager.check_collision(self.rect)
            if collision_x:
                self.position.x = old_x
                self.rect.centerx = self.position.x
        
        # ===== Collision en Y =====
        old_y = self.position.y
        self.position.y += movement.y
        self.rect.centery = self.position.y
        
        if collision_manager:
            collision_y = collision_manager.check_collision(self.rect)
            if collision_y:
                self.position.y = old_y
                self.rect.centery = self.position.y
