import pygame

class Enemy(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()

        self.speed = 120
        self.detection_radius = 200
        self.attack_range = 32
        self.attack_cooldown = 1.0
        self.attack_timer = 0

        self.position = pygame.Vector2(x, y)

        self.image = pygame.Surface((32, 32))
        self.image.fill((200, 0, 0))  # rouge
        self.rect = self.image.get_rect(center=self.position)

    def update(self, dt, player, collision_manager): # <--- Ajout de collision_manager
        self.attack_timer += dt

        # 1. Calcul du vecteur vers le joueur
        direction_vector = player.position - self.position
        distance = direction_vector.length()
        # print(distance)
        # Si le joueur est trop loin, le loup ne bouge pas (pour l'instant)
        if distance > self.detection_radius:
            return

        # Si le loup est collé au joueur, il arrête de bouger (évite la vibration)
        if distance < 1:
            return

        # 2. Préparation du mouvement
        if distance > 0:
            # On normalise pour avoir une direction pure (longueur 1)
            direction_vector = direction_vector.normalize()
            
            # On calcule la vitesse de déplacement pour cette frame
            velocity = direction_vector * self.speed * dt

            # 3. APPLICATION DU MOUVEMENT + COLLISIONS (La physique !)
            
            # --- AXE X ---
            old_x = self.position.x          # 1. On sauvegarde
            self.position.x += velocity.x    # 2. On avance
            self.rect.centerx = self.position.x # 3. On met à jour le rect
            
            # 4. On vérifie la collision
            if collision_manager.check_collision(self.rect):
                self.position.x = old_x      # Oups, collision ! On annule.
                self.rect.centerx = old_x

            # --- AXE Y ---
            old_y = self.position.y          # 1. On sauvegarde
            self.position.y += velocity.y    # 2. On avance
            self.rect.centery = self.position.y # 3. On met à jour le rect
            
            # 4. On vérifie la collision
            if collision_manager.check_collision(self.rect):
                self.position.y = old_y      # Oups, collision ! On annule.
                self.rect.centery = old_y

            # 5. Attaque (On verra ça juste après, mais je laisse ton code)
            if distance <= self.attack_range:
                self.try_attack(player)

    def try_attack(self, player):
        if self.attack_timer >= self.attack_cooldown:
            print("⚔️ Ennemi attaque le joueur")
            player.stats.take_damage(10)
            self.attack_timer = 0
