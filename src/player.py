import pygame
from playerStats import PlayerStats
from animationSystem import AnimationSystem


# ==================== CONFIG ANIMATIONS ====================
# Ton spritesheet player : 3 colonnes × 4 lignes (3 frames par direction)
# Ligne 0 = down, Ligne 1 = left, Ligne 2 = right, Ligne 3 = up

SPRITE_WIDTH = 32
SPRITE_HEIGHT = 32

frame_config = {
    # Ligne 0 (down) : y=0, x varie
    "walk_down": [
        (0, 0, SPRITE_WIDTH, SPRITE_HEIGHT),
        (32, 0, SPRITE_WIDTH, SPRITE_HEIGHT),
        (64, 0, SPRITE_WIDTH, SPRITE_HEIGHT)
    ],
    
    # Ligne 1 (left) : y=32, x varie
    "walk_left": [
        (0, 32, SPRITE_WIDTH, SPRITE_HEIGHT),
        (32, 32, SPRITE_WIDTH, SPRITE_HEIGHT),
        (64, 32, SPRITE_WIDTH, SPRITE_HEIGHT)
    ],
    
    # Ligne 2 (right) : y=64, x varie
    "walk_right": [
        (0, 64, SPRITE_WIDTH, SPRITE_HEIGHT),
        (32, 64, SPRITE_WIDTH, SPRITE_HEIGHT),
        (64, 64, SPRITE_WIDTH, SPRITE_HEIGHT)
    ],
    
    # Ligne 3 (up) : y=96, x varie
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
            print("✅ AnimationSystem Player chargé")
        except Exception as e:
            print(f"❌ ERREUR AnimationSystem Player : {e}")
            self.animation = None
            self.image = pygame.Surface((32, 32))
            self.image.fill((0, 255, 0))  # Vert = fallback

        # DIRECTION & ÉTAT
        self.direction = "down"
        self.is_moving = False

        # INPUTS (touches pressées)
        self.left_pressed = False
        self.right_pressed = False
        self.up_pressed = False
        self.down_pressed = False

        # IMAGE & RECT
        if self.animation:
            self.image = self.animation.get_current_frame()
        
        self.rect = self.image.get_rect()
        self.rect.center = (int(self.position.x), int(self.position.y))

        # STATS DU JOUEUR (santé, énergie, inventaire)
        self.stats = PlayerStats()

    # ==================== UPDATE PRINCIPAL ====================
    def update(self, dt, collision_manager=None):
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
        self._move_with_collision(movement, collision_manager)

        # Animation
        self.update_animation(dt)

    # ==================== DÉPLACEMENT + COLLISION ====================
    def _move_with_collision(self, movement, collision_manager):
        """Déplacement avec séparation des axes X et Y"""
        
        # AXE X (horizontal)
        old_x = self.position.x
        self.position.x += movement.x
        self.rect.centerx = int(self.position.x)
        
        if collision_manager and collision_manager.check_collision(self.rect):
            self.position.x = old_x  # Collision → annuler X
            self.rect.centerx = int(self.position.x)

        # AXE Y (vertical)
        old_y = self.position.y
        self.position.y += movement.y
        self.rect.centery = int(self.position.y)
        
        if collision_manager and collision_manager.check_collision(self.rect):
            self.position.y = old_y  # Collision → annuler Y
            self.rect.centery = int(self.position.y)

    # ==================== ANIMATION ====================
    def update_animation(self, dt):
        """Gère l'animation selon l'état du joueur"""
        if not self.animation:
            return
        
        anim_name = f"walk_{self.direction}"
        
        # Animer UNIQUEMENT si le joueur bouge
        if self.is_moving:
            self.animation.play(anim_name)
            self.animation.update(dt)  # Avance les frames
        else:
            # Idle : garde la première frame de la direction actuelle
            self.animation.play(anim_name)
            self.animation.current_frame = 0  # Force la frame 0 (idle)
        
        # Récupérer l'image
        self.image = self.animation.get_current_frame()
        self.rect = self.image.get_rect(center=self.rect.center)

    # ==================== DIRECTION ====================
    def get_direction_from_vector(self, movement):
        """Détermine la direction (up/down/left/right) selon le vecteur de mouvement"""
        x = movement.x
        y = movement.y
        
        if x == 0 and y == 0:
            return self.direction  # Pas de mouvement → garde la direction actuelle

        # Priorité à l'axe le plus fort
        if abs(x) > abs(y):
            return "right" if x > 0 else "left"
        else:
            return "down" if y > 0 else "up"