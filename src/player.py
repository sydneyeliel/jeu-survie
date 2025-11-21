import pygame

class Player(pygame.sprite.Sprite):  # ← Hérite de Sprite
    def __init__(self, x, y):
        super().__init__()  # ← Appelle le constructeur de Sprite
        
        self.speed = 300
        self.position = pygame.Vector2(x, y)
        
        # Crée l'image du sprite (rectangle rouge)
        self.image = pygame.Surface((32, 32))
        self.image.fill((255, 0, 0))  # Rouge
        
        # Rect pour la position
        self.rect = self.image.get_rect()
        self.rect.center = self.position
        
        # Flags de direction
        self.left_pressed = False
        self.right_pressed = False
        self.up_pressed = False
        self.down_pressed = False
    
    def update(self, dt):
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
        
        if movement.x != 0 and movement.y != 0:
            movement.x *= 0.7071
            movement.y *= 0.7071
        
        self.position += movement
        self.rect.center = self.position  # ← Met à jour le rect

        