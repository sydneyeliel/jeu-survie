import pygame
# 1. IMPORT IMPORTANT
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
        self.directions = [
            "down", "left", "right", "up",
            "down_right", "down_left", "up_right", "up_left"
        ]

        # Découpage des frames
        self.frames = {}
        for row, direction in enumerate(self.directions):
            self.frames[direction] = []
            for col in range(3):  # 3 frames par direction
                frame = self.spritesheet.subsurface(
                    (col*self.sprite_width, row*self.sprite_height, self.sprite_width, self.sprite_height)
                )
                self.frames[direction].append(frame)

        # Direction et frame initiale
        self.direction = "down"
        self.current_frame = 0
        self.image = self.frames[self.direction][self.current_frame]

        # Rect basé sur l’image
        self.rect = self.image.get_rect()
        self.rect.center = (int(self.position.x), int(self.position.y))

        # Inputs
        self.left_pressed = False
        self.right_pressed = False
        self.up_pressed = False
        self.down_pressed = False

        # Timer animation
        self.anim_timer = 0
        self.anim_speed = 0.15  # temps entre frames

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

        # Normalisation diagonale
        if movement.length() != 0:
            movement = movement.normalize() * self.speed * dt

        # ===== COLLISIONS =====
        old_position = self.position.copy()
        self.position += movement
        self.rect.center = (int(self.position.x), int(self.position.y))

        if collision_manager:
            if collision_manager.check_collision(self.rect):
                # Annule le mouvement si collision
                self.position = old_position
                self.rect.center = (int(self.position.x), int(self.position.y))

        # --- DIRECTION ET ANIMATION ---
        self.direction = self.get_direction_from_vector(movement)

        if movement.length() != 0:
            self.anim_timer += dt
            if self.anim_timer >= self.anim_speed:
                self.anim_timer = 0
                self.current_frame = (self.current_frame + 1) % 3  # 3 frames par direction
        else:
            self.current_frame = 0  # idle

        # Met à jour l’image
        self.image = self.frames[self.direction][self.current_frame]

    def get_direction_from_vector(self, movement):
        x = movement.x
        y = movement.y

        # Idle → garde dernière direction
        if x == 0 and y == 0:
            return self.direction

        # Diagonales d'abord
        if x > 0 and y > 0:
            return "down_right"
        elif x < 0 and y > 0:
            return "down_left"
        elif x > 0 and y < 0:
            return "up_right"
        elif x < 0 and y < 0:
            return "up_left"

        # Axes simples
        if x > 0:
            return "right"
        elif x < 0:
            return "left"
        elif y > 0:
            return "down"
        elif y < 0:
            return "up"

        return self.direction
