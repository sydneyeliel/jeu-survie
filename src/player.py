import pygame
from playerStats import PlayerStats  

class Player(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()

        self.speed = 200
        self.position = pygame.Vector2(x, y)

        # --- SPRITESHEET ---
        self.spritesheet = pygame.image.load("assets/tilesets/player.png").convert_alpha()

        # Dimensions d'un sprite
        self.sprite_width = 32
        self.sprite_height = 32

        # Directions (8 directions)
        self.directions = ["down", "left", "right", "up"]

        # Découpage des frames
        self.frames = {}
        for row, direction in enumerate(self.directions):
            self.frames[direction] = []
            for col in range(3):
                frame = self.spritesheet.subsurface(
                    (col*self.sprite_width, row*self.sprite_height, self.sprite_width, self.sprite_height)
                )
                self.frames[direction].append(frame)

        # Direction et frame initiale
        self.direction = "down"
        self.current_frame = 0
        self.image = self.frames[self.direction][self.current_frame]
        self.rect = self.image.get_rect()
        self.rect.center = (int(self.position.x), int(self.position.y))

        # Inputs
        self.left_pressed = False
        self.right_pressed = False
        self.up_pressed = False
        self.down_pressed = False

        # Timer animation
        self.anim_timer = 0
        self.anim_speed = 0.15

        # --- NOUVEL ATTRIBUT stats ---
        self.stats = PlayerStats()  # <-- IMPORTANT, permet au HUD et aux événements de fonctionner

    def update(self, dt, collision_manager=None):
        # --- CALCUL DU MOUVEMENT ---
        movement = pygame.Vector2(0, 0)
        if self.left_pressed:
            movement.x -= 1
        if self.right_pressed:
            movement.x += 1
        if self.up_pressed:
            movement.y -= 1
        if self.down_pressed:
            movement.y += 1

        if movement.length() != 0:
            movement = movement.normalize() * self.speed * dt

        # 1. AXE X (Horizontal)
        old_x = self.position.x
        self.position.x += movement.x
        self.rect.centerx = int(self.position.x) # On met à jour le rect pour tester
        
        if collision_manager and collision_manager.check_collision(self.rect):
            self.position.x = old_x         # Collision ? On annule X seulement !
            self.rect.centerx = int(self.position.x)

        # 2. AXE Y (Vertical)
        old_y = self.position.y
        self.position.y += movement.y
        self.rect.centery = int(self.position.y) # On met à jour le rect pour tester
        
        if collision_manager and collision_manager.check_collision(self.rect):
            self.position.y = old_y         # Collision ? On annule Y seulement !
            self.rect.centery = int(self.position.y)

        self.direction = self.get_direction_from_vector(movement)

        if movement.length() != 0:
            self.anim_timer += dt
            if self.anim_timer >= self.anim_speed:
                self.anim_timer = 0
                self.current_frame = (self.current_frame + 1) % 3
        else:
            self.current_frame = 0

        self.image = self.frames[self.direction][self.current_frame]

    def get_direction_from_vector(self, movement):
        x = movement.x
        y = movement.y
        if x == 0 and y == 0:
            return self.direction

        # Astuce : On regarde quelle valeur est la plus grande (X ou Y)
        # pour savoir si le joueur regarde plutôt vers le côté ou vers le haut/bas
        if abs(x) > abs(y):
            if x > 0:
                return "right"
            else:
                return "left"
        else:
            if y > 0:
                return "down"
            else:
                return "up"
