import pygame
import math
import random
from systems.animationSystem import AnimationSystem


# ============================
#  CONFIG ANIMATIONS ENNEMI
# ============================

SPRITE_WIDTH = 32
SPRITE_HEIGHT = 32

frame_config = {
    # Colonne 0 = right
    "walk_right": [
        (0,   0, SPRITE_WIDTH, SPRITE_HEIGHT),
        (0,  32, SPRITE_WIDTH, SPRITE_HEIGHT),
        (0,  64, SPRITE_WIDTH, SPRITE_HEIGHT),
        (0,  96, SPRITE_WIDTH, SPRITE_HEIGHT),
    ],

    # Colonne 1 = down
    "walk_down": [
        (32,   0, SPRITE_WIDTH, SPRITE_HEIGHT),
        (32,  32, SPRITE_WIDTH, SPRITE_HEIGHT),
        (32,  64, SPRITE_WIDTH, SPRITE_HEIGHT),
        (32,  96, SPRITE_WIDTH, SPRITE_HEIGHT),
    ],

    # Colonne 2 = up
    "walk_up": [
        (64,   0, SPRITE_WIDTH, SPRITE_HEIGHT),
        (64,  32, SPRITE_WIDTH, SPRITE_HEIGHT),
        (64,  64, SPRITE_WIDTH, SPRITE_HEIGHT),
        (64,  96, SPRITE_WIDTH, SPRITE_HEIGHT),
    ],

    # Colonne 3 = left
    "walk_left": [
        (96,   0, SPRITE_WIDTH, SPRITE_HEIGHT),
        (96,  32, SPRITE_WIDTH, SPRITE_HEIGHT),
        (96,  64, SPRITE_WIDTH, SPRITE_HEIGHT),
        (96,  96, SPRITE_WIDTH, SPRITE_HEIGHT),
    ],
}



class Enemy(pygame.sprite.Sprite):
    def __init__(self, x, y, spritesheet_path):
        super().__init__()

        # STATS
        self.speed = 80
        self.max_hp = 50
        self.hp = self.max_hp
        
        # ATTAQUE
        self.attack_damage = 5
        self.attack_cooldown = 1.0  # 1 seconde entre chaque attaque
        self.attack_timer = 0
        self.attack_range = 25  # Distance pour attaquer

        # PÉRIMÈTRE
        self.detection_radius = 180
        self.home_position = pygame.Vector2(x, y)
        self.wander_radius = 120

        # POSITION
        self.position = pygame.Vector2(x, y)

        # HITBOX
        self.hitbox = pygame.Rect(0, 0, 20, 14)
        self.hitbox.center = self.position

        # OFFSET VISUEL
        self.sprite_offset = pygame.Vector2(0, -10)

        # ANIMATION SYSTEM
        self.animation = AnimationSystem(spritesheet_path, frame_config)

        # ÉTAT
        self.direction = "down"
        self.state = "walk"
        self.is_moving = False  # Pour gérer l'animation idle

        # WANDER
        self.wander_target = None
        self.wander_timer = 0
        self.wander_delay = 2.0

        # IMAGE INITIALE
        self.animation.play("walk_down")
        self.image = self.animation.get_current_frame()
        self.rect = self.image.get_rect(
            midbottom=self.hitbox.midbottom + self.sprite_offset
        )

    # UPDATE
    def update(self, dt, player, collision_manager):
        # Met à jour le cooldown d'attaque
        if self.attack_timer > 0:
            self.attack_timer -= dt
        
        player_pos = player.position
        distance_to_player = self.position.distance_to(player_pos)

        # IA
        if distance_to_player <= self.detection_radius:
            direction_vec = player_pos - self.position
            self.update_direction(direction_vec)
            
            # Attaque si assez proche
            if distance_to_player <= self.attack_range:
                self.try_attack(player)
                self.is_moving = False  # Arrête de bouger quand il attaque
            else:
                # Se déplace vers le joueur seulement s'il est loin
                self.move(direction_vec, dt, collision_manager)
                self.is_moving = True
        else:
            self.wander(dt, collision_manager)

        # ANIMATION
        self.update_animation(dt)
    
    # ATTAQUE
    def try_attack(self, player):
        """Tente d'attaquer le joueur si le cooldown est terminé"""
        if self.attack_timer <= 0:
            player.stats.take_damage(self.attack_damage)
            self.attack_timer = self.attack_cooldown
            print(f" L'ennemi attaque ! Dégâts: {self.attack_damage} | PV joueur: {player.stats.health}/{player.stats.max_health}")

    # ERRANCE
    def wander(self, dt, collision_manager):
        self.wander_timer += dt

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
            self.is_moving = False
            return

        self.update_direction(direction_vec)
        self.move(direction_vec, dt, collision_manager)
        self.is_moving = True

    # DIRECTION VISUELLE
    def update_direction(self, direction_vec):
        if abs(direction_vec.x) > abs(direction_vec.y):
            self.direction = "right" if direction_vec.x > 0 else "left"
        else:
            self.direction = "down" if direction_vec.y > 0 else "up"

    # ANIMATION SYSTEM
    def update_animation(self, dt):
        anim_name = f"walk_{self.direction}"
        
        if self.is_moving:
            self.animation.play(anim_name)
            self.animation.update(dt)
        else:
            # Reste sur la dernière frame quand immobile
            self.animation.play(anim_name)
            # On ne met pas current_frame = 0, on garde la dernière frame

        self.image = self.animation.get_current_frame()
        self.rect = self.image.get_rect(
            midbottom=self.hitbox.midbottom + self.sprite_offset
        )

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

        pygame.draw.rect(surface, (120, 0, 0), (bar_x, bar_y, bar_width, bar_height))
        pygame.draw.rect(surface, (0, 200, 0), (bar_x, bar_y, fill_width, bar_height))

    # DÉGÂTS
    def take_damage(self, amount):
        self.hp -= amount
        if self.hp < 0:
            self.hp = 0