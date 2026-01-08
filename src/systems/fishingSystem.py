import pygame
import os

class FishingSystem:
    def __init__(self, player):
        # Joueur
        self.player = player
        
        # Zones d'eau
        self.water_zones = []
        self.is_near_water = False
        
        # Pêche
        self.is_fishing = False
        self.bar_progress = 0
        self.catch_speed = 40
        
        # UI
        self.font = pygame.font.SysFont("Arial", 20, bold=True)
        
        # Image du poisson
        try:
            current_dir = os.path.dirname(os.path.abspath(__file__))
            project_dir = os.path.dirname(current_dir)
            fish_path = os.path.join(project_dir, "assets", "images", "fish.png")

            self.fish_image = pygame.image.load(fish_path).convert_alpha()
            self.fish_image = pygame.transform.scale(self.fish_image, (72, 72))

        except Exception:
            size = 120
            radius = 55
            self.fish_image = pygame.Surface((size, size), pygame.SRCALPHA)
            pygame.draw.circle(self.fish_image, (0, 150, 255), (size//2, size//2), radius)
            pygame.draw.circle(self.fish_image, (255, 255, 255), (size//2, size//2), radius, 4)

    def add_water_zone(self, rect):
        # Ajoute une zone d'eau
        self.water_zones.append(rect)

    def update(self, dt):
        # Zone de détection autour du joueur
        check_rect = pygame.Rect(
            self.player.position.x - 36,
            self.player.position.y - 36,
            72,
            72
        )
        
        # Détection eau
        self.is_near_water = any(check_rect.colliderect(zone) for zone in self.water_zones)

        # Si trop loin → annule la pêche
        if not self.is_near_water:
            self.is_fishing = False
            self.bar_progress = 0
            return

        # Progression de la pêche
        if self.is_fishing:
            if self.bar_progress < 100:
                self.bar_progress += self.catch_speed * dt
                self.bar_progress = min(self.bar_progress, 100)

    def handle_input(self, event):
        # Input F
        if event.type == pygame.KEYDOWN and event.key == pygame.K_f:

            # Commencer la pêche
            if self.is_near_water and not self.is_fishing:
                self.is_fishing = True
                self.bar_progress = 0

            # Attraper le poisson
            elif self.is_fishing and self.bar_progress >= 100:
                if hasattr(self.player, 'stats'):
                    if hasattr(self.player.stats, 'add_fish'):
                        self.player.stats.add_fish(1)
                    elif hasattr(self.player.stats, 'inventory'):
                        self.player.stats.inventory['fish'] = (
                            self.player.stats.inventory.get('fish', 0) + 1
                        )

                self.is_fishing = False
                self.bar_progress = 0

    def draw(self, screen):
        # Position UI
        x = 20
        y = 20
        
        # Affiche "F" si proche de l'eau
        if self.is_near_water and not self.is_fishing:
            bg_rect = pygame.Rect(x, y, 40, 40)
            pygame.draw.rect(screen, (0, 0, 0), bg_rect, border_radius=5)
            pygame.draw.rect(screen, (255, 255, 255), bg_rect, 2)
            
            text_surf = self.font.render("F", True, (255, 255, 255))
            text_rect = text_surf.get_rect(center=bg_rect.center)
            screen.blit(text_surf, text_rect)
            
            info_surf = self.font.render("Appuie sur F pour pecher", True, (255, 255, 255))
            screen.blit(info_surf, (x + 50, y + 10))

        # Barre de pêche
        elif self.is_fishing:
            text_surf = self.font.render("Peche en cours...", True, (255, 255, 255))
            screen.blit(text_surf, (x, y - 5))
            
            bar_width = 200
            bar_height = 20
            bar_y = y + 20
            
            bar_bg = pygame.Rect(x, bar_y, bar_width, bar_height)
            pygame.draw.rect(screen, (50, 50, 50), bar_bg, border_radius=3)
            pygame.draw.rect(screen, (255, 255, 255), bar_bg, 2)

            fill_width = (self.bar_progress / 100) * bar_width
            fill_rect = pygame.Rect(x, bar_y, fill_width, bar_height)
            
            color = (0, 200, 255)
            if self.bar_progress >= 100:
                color = (0, 255, 0)
                info_surf = self.font.render("Appuie sur F pour attraper !", True, (0, 255, 0))
                screen.blit(info_surf, (x, bar_y + 30))
            
            pygame.draw.rect(screen, color, fill_rect, border_radius=3)
            
            pct_surf = self.font.render(f"{int(self.bar_progress)}%", True, (255, 255, 255))
            screen.blit(pct_surf, (x + bar_width + 10, bar_y))
