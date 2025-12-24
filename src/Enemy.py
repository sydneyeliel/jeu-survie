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

    def update(self, dt, player):
        self.attack_timer += dt

        direction = player.position - self.position
        distance = direction.length()

        if distance > self.detection_radius:
            return

        if distance <= self.attack_range:
            self.try_attack(player)
            return

        if distance > 0:
            direction = direction.normalize()
            self.position += direction * self.speed * dt
            self.rect.center = self.position

    def try_attack(self, player):
        if self.attack_timer >= self.attack_cooldown:
            print("⚔️ Ennemi attaque le joueur")
            player.stats.take_damage(10)
            self.attack_timer = 0
