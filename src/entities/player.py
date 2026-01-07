import pygame
from entities.playerStats import PlayerStats
from systems.animationSystem import AnimationSystem


# ==================== CONFIG ANIMATIONS ====================
SPRITE_WIDTH = 32
SPRITE_HEIGHT = 32

frame_config = {
    "walk_down": [
        (0, 0, SPRITE_WIDTH, SPRITE_HEIGHT),
        (32, 0, SPRITE_WIDTH, SPRITE_HEIGHT),
        (64, 0, SPRITE_WIDTH, SPRITE_HEIGHT)
    ],
    "walk_left": [
        (0, 32, SPRITE_WIDTH, SPRITE_HEIGHT),
        (32, 32, SPRITE_WIDTH, SPRITE_HEIGHT),
        (64, 32, SPRITE_WIDTH, SPRITE_HEIGHT)
    ],
    "walk_right": [
        (0, 64, SPRITE_WIDTH, SPRITE_HEIGHT),
        (32, 64, SPRITE_WIDTH, SPRITE_HEIGHT),
        (64, 64, SPRITE_WIDTH, SPRITE_HEIGHT)
    ],
    "walk_up": [
        (0, 96, SPRITE_WIDTH, SPRITE_HEIGHT),
        (32, 96, SPRITE_WIDTH, SPRITE_HEIGHT),
        (64, 96, SPRITE_WIDTH, SPRITE_HEIGHT)
    ],
}


class Player(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()

        # STATS DE DÉPLACEMENT
        self.speed = 200
        self.position = pygame.Vector2(x, y)

        # ANIMATION SYSTEM
        try:
            self.animation = AnimationSystem("assets/tilesets/player.png", frame_config, animation_speed=0.15)
            print(" AnimationSystem Player chargé")
        except Exception as e:
            print(f" ERREUR AnimationSystem Player : {e}")
            self.animation = None
            self.image = pygame.Surface((32, 32))
            self.image.fill((0, 255, 0))

        # DIRECTION & ÉTAT
        self.direction = "down"
        self.is_moving = False

        # INPUTS
        self.left_pressed = False
        self.right_pressed = False
        self.up_pressed = False
        self.down_pressed = False

        # IMAGE & RECT
        if self.animation:
            self.image = self.animation.get_current_frame()
        
        self.rect = self.image.get_rect()
        self.rect.center = (int(self.position.x), int(self.position.y))

        #  HITBOX COLLISION (pieds du joueur)
        hitbox_width = 8
        hitbox_height = 8
        self.hitbox = pygame.Rect(
            self.rect.centerx - hitbox_width // 2,
            self.rect.bottom - hitbox_height,
            hitbox_width,
            hitbox_height
        )

        # STATS
        self.stats = PlayerStats()

    # ==================== UPDATE PRINCIPAL ====================
    def update(self, dt, collision_manager=None, tree_group=None):  # ← AJOUTE tree_group ici
        # Calcul du vecteur de mouvement
        movement = pygame.Vector2(0, 0)
        
        if self.left_pressed:
            movement.x -= 1
        if self.right_pressed:
            movement.x += 1
        if self.up_pressed:
            movement.y -= 1
        if self.down_pressed:
            movement.y += 1

        # Normalisation + vitesse
        if movement.length() != 0:
            movement = movement.normalize() * self.speed * dt
            self.is_moving = True
        else:
            self.is_moving = False

        # Déterminer la direction visuelle
        self.direction = self.get_direction_from_vector(movement)

        # Déplacement avec collision
        self._move_with_collision(movement, collision_manager, tree_group)

        # Animation
        self.update_animation(dt)

    # ==================== DÉPLACEMENT + COLLISION ====================
    def _move_with_collision(self, movement, collision_manager, tree_group):
        """Déplacement avec collision des arbres et du terrain"""
        
        old_position = self.position.copy()
        self.position += movement
        self.rect.center = (int(self.position.x), int(self.position.y))
        
        #  Met à jour la hitbox
        hitbox_width = 8
        hitbox_height = 8
        self.hitbox = pygame.Rect(
            self.rect.centerx - hitbox_width // 2,
            self.rect.bottom - hitbox_height,
            hitbox_width,
            hitbox_height
        )

        collision = False
        
        # Collision avec le terrain
        if collision_manager and collision_manager.check_collision(self.hitbox):
            collision = True

        #  Collision avec les arbres
        if tree_group:
            for tree in tree_group:
                collision_rect = tree.trunk_rect if hasattr(tree, 'trunk_rect') else tree.rect
                if self.hitbox.colliderect(collision_rect):
                    collision = True
                    break

        # Annuler le mouvement si collision
        if collision:
            self.position = old_position
            self.rect.center = (int(self.position.x), int(self.position.y))
            # Recalcule la hitbox
            self.hitbox = pygame.Rect(
                self.rect.centerx - hitbox_width // 2,
                self.rect.bottom - hitbox_height,
                hitbox_width,
                hitbox_height
            )

    # ==================== ANIMATION ====================
    def update_animation(self, dt):
        """Gère l'animation selon l'état du joueur"""
        if not self.animation:
            return
        
        anim_name = f"walk_{self.direction}"
        
        if self.is_moving:
            self.animation.play(anim_name)
            self.animation.update(dt)
        else:
            self.animation.play(anim_name)
            self.animation.current_frame = 0
        
        self.image = self.animation.get_current_frame()
        self.rect = self.image.get_rect(center=self.rect.center)

    # ==================== DIRECTION ====================
    def get_direction_from_vector(self, movement):
        """Détermine la direction selon le vecteur de mouvement"""
        x = movement.x
        y = movement.y
        
        if x == 0 and y == 0:
            return self.direction

        if abs(x) > abs(y):
            return "right" if x > 0 else "left"
        else:
            return "down" if y > 0 else "up"