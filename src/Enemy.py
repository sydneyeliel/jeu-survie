import pygame
import math
import random


class Enemy(pygame.sprite.Sprite):
    def __init__(self, x, y, spritesheet_path):
        super().__init__()

        # STATS
        self.speed = 80
        self.max_hp = 50
        self.hp = self.max_hp

        # PÉRIMÈTRE
        self.detection_radius = 180     # distance pour suivre le joueur
        self.home_position = pygame.Vector2(x, y)  # centre du périmètre
        self.wander_radius = 120        # zone d’errance

        # POSITION LOGIQUE
        self.position = pygame.Vector2(x, y)

        # HITBOX
        self.hitbox = pygame.Rect(0, 0, 20, 14)
        self.hitbox.center = self.position

        
        # OFFSET VISUEL
        
        self.sprite_offset = pygame.Vector2(0, -10)

        # SPRITESHEET
        self.sheet = pygame.image.load(spritesheet_path).convert_alpha()

        self.FRAME_SIZE = 32
        self.COLUMNS = 3
        self.ROWS = 4

        self.animations = self.load_animations()

        # ANIMATION / ÉTAT
        self.direction = "down"
        self.state = "idle"  # idle / walk

        self.frame_index = 0
        self.anim_timer = 0
        self.anim_speed = 0.15

        # WANDER
        self.wander_target = None
        self.wander_timer = 0
        self.wander_delay = 2.0  # secondes avant nouveau point

        # IMAGE INITIALE
        self.image = self.animations[self.direction][0]
        self.rect = self.image.get_rect(
            midbottom=self.hitbox.midbottom + self.sprite_offset
        )

    # SPRITESHEET  FRAMES
    def load_animations(self):
        animations = {"down": [], "left": [], "right": [], "up": []}
        directions = ["down", "left", "right", "up"]

        for row, direction in enumerate(directions):
            for col in range(self.COLUMNS):
                frame = self.sheet.subsurface(
                    pygame.Rect(
                        col * self.FRAME_SIZE,
                        row * self.FRAME_SIZE,
                        self.FRAME_SIZE,
                        self.FRAME_SIZE
                    )
                )
                animations[direction].append(frame)

        return animations

    # UPDATE
    def update(self, dt, player, collision_manager):
        player_pos = player.position
        distance_to_player = self.position.distance_to(player_pos)

        # LOGIQUE IA
        if distance_to_player <= self.detection_radius:
            # Le joueur est dans le périmètre → poursuite
            direction_vec = player_pos - self.position
            self.state = "walk"
            self.update_direction(direction_vec)
            self.move(direction_vec, dt, collision_manager)

        else:
            # Le joueur est sorti → errance
            self.wander(dt, collision_manager)

        # ANIMATION
        self.update_animation(dt)

        self.image = self.animations[self.direction][self.frame_index]
        self.rect = self.image.get_rect(
            midbottom=self.hitbox.midbottom + self.sprite_offset
        )

    # ERRANCE (WANDER)
    def wander(self, dt, collision_manager):
        self.wander_timer += dt

        # Choisir une nouvelle destination
        if self.wander_target is None or self.wander_timer >= self.wander_delay:
            angle = random.uniform(0, math.pi * 2)
            radius = random.uniform(20, self.wander_radius)

            self.wander_target = self.home_position + pygame.Vector2(
                math.cos(angle) * radius,
                math.sin(angle) * radius
            )
            self.wander_timer = 0

        direction_vec = self.wander_target - self.position
        if direction_vec.length() < 4:
            self.state = "idle"
            return

        self.state = "walk"
        self.update_direction(direction_vec)
        self.move(direction_vec, dt, collision_manager)

    # DIRECTION VISUELLE
    def update_direction(self, direction_vec):
        if abs(direction_vec.x) > abs(direction_vec.y):
            self.direction = "right" if direction_vec.x > 0 else "left"
        else:
            self.direction = "down" if direction_vec.y > 0 else "up"

    # ANIMATION
    def update_animation(self, dt):
        if self.state == "walk":
            self.anim_timer += dt
            if self.anim_timer >= self.anim_speed:
                self.anim_timer = 0
                self.frame_index = (self.frame_index + 1) % self.COLUMNS
        else:
            self.frame_index = 0

    # DÉPLACEMENT + COLLISION
    def move(self, direction_vec, dt, collision_manager):
        if direction_vec.length() == 0:
            return

        direction = direction_vec.normalize()
        velocity = direction * self.speed * dt

        self.hitbox.x += velocity.x
        if collision_manager.check_collision(self.hitbox):
            self.hitbox.x -= velocity.x

        self.hitbox.y += velocity.y
        if collision_manager.check_collision(self.hitbox):
            self.hitbox.y -= velocity.y

        self.position = pygame.Vector2(self.hitbox.center)

    # BARRE DE VIE 
    def draw_health_bar(self, surface):
        bar_width = 26
        bar_height = 4

        health_ratio = self.hp / self.max_hp
        fill_width = int(bar_width * health_ratio)

        bar_x = self.rect.centerx - bar_width // 2
        bar_y = self.rect.top - 8

        # Fond (rouge foncé)
        pygame.draw.rect(
            surface,
            (120, 0, 0),
            (bar_x, bar_y, bar_width, bar_height)
        )

        # Vie 
        pygame.draw.rect(
            surface,
            (0, 200, 0),
            (bar_x, bar_y, fill_width, bar_height)
        )

    # DÉGÂTS
    def take_damage(self, amount):
        self.hp -= amount
        if self.hp < 0:
            self.hp = 0
