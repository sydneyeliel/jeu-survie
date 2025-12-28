import pygame
import os

class FishingSystem:
    def __init__(self, player):
        self.player = player
        self.water_zones = []
        self.is_near_water = False
        
        self.is_fishing = False
        self.bar_progress = 0
        self.catch_speed = 40
        
        self.font = pygame.font.SysFont("Arial", 20, bold=True)
        self.debug_mode = False
        
        # Chargement de l'image du poisson
        try:
            current_dir = os.path.dirname(os.path.abspath(__file__))  # src/
            project_dir = os.path.dirname(current_dir)                # racine projet/
            fish_path = os.path.join(project_dir, "assets", "images", "fish.png")

            print(f"🔍 Chargement image : {fish_path}")

            self.fish_image = pygame.image.load(fish_path).convert_alpha()
            self.fish_image = pygame.transform.scale(self.fish_image, (72, 72))
            print("✓ Image poisson chargée !")

        except Exception as e:
            print(f"❌ Erreur : {e}")
            print(f"   Chemin : {fish_path}")

            # Image fallback : ROND BLEU CIEL AGRANDI
            size = 120      # ← taille totale
            radius = 55     # ← rayon du rond bleu

            self.fish_image = pygame.Surface((size, size), pygame.SRCALPHA)

            # Rond bleu ciel
            pygame.draw.circle(self.fish_image, (0, 150, 255), (size//2, size//2), radius)

            # Contour blanc
            pygame.draw.circle(self.fish_image, (255, 255, 255), (size//2, size//2), radius, 4)

            print("   → Image fallback : ROND BLEU CIEL AGRANDI")

    def add_water_zone(self, rect):
        self.water_zones.append(rect)

    def update(self, dt):
        check_rect = pygame.Rect(
            self.player.position.x - 16 - 20,
            self.player.position.y - 16 - 20,
            32 + 40,
            32 + 40
        )
        
        self.is_near_water = any(check_rect.colliderect(zone) for zone in self.water_zones)

        if not self.is_near_water:
            if self.is_fishing:
                print("🚶 Trop loin de l'eau")
            self.is_fishing = False
            self.bar_progress = 0
            return

        if self.is_fishing:
            if self.bar_progress < 100:
                self.bar_progress += self.catch_speed * dt
                self.bar_progress = min(self.bar_progress, 100)

    def handle_input(self, event):
        if event.type == pygame.KEYDOWN and event.key == pygame.K_f:

            if self.is_near_water and not self.is_fishing:
                self.is_fishing = True
                self.bar_progress = 0
                print("🎣 Ligne lancée...")

            elif self.is_fishing and self.bar_progress >= 100:
                print("🐟 Poisson attrapé !")

                if hasattr(self.player, 'stats'):
                    if hasattr(self.player.stats, 'add_fish'):
                        self.player.stats.add_fish(1)
                    elif hasattr(self.player.stats, 'inventory'):
                        self.player.stats.inventory['fish'] = self.player.stats.inventory.get('fish', 0) + 1
                        print(f"📦 Poissons : {self.player.stats.inventory.get('fish', 0)}")

                self.is_fishing = False
                self.bar_progress = 0

    def draw(self, screen):
        x = 20
        y = 20
        
        if self.is_near_water and not self.is_fishing:
            bg_rect = pygame.Rect(x, y, 40, 40)
            pygame.draw.rect(screen, (0, 0, 0), bg_rect, border_radius=5)
            pygame.draw.rect(screen, (255, 255, 255), bg_rect, 2)
            
            text_surf = self.font.render("F", True, (255, 255, 255))
            text_rect = text_surf.get_rect(center=bg_rect.center)
            screen.blit(text_surf, text_rect)
            
            info_surf = self.font.render("Appuie sur F pour pecher", True, (255, 255, 255))
            screen.blit(info_surf, (x + 50, y + 10))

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

    def draw_debug(self, screen, camera_x, camera_y):
        screen_center_x = 640
        screen_center_y = 360
        
        zones_drawn = 0
        
        for zone in self.water_zones:
            screen_x = screen_center_x + (zone.x - camera_x)
            screen_y = screen_center_y + (zone.y - camera_y)
            
            debug_rect = pygame.Rect(screen_x, screen_y, zone.width, zone.height)
            
            if -100 < screen_x < 1380 and -100 < screen_y < 820:
                pygame.draw.rect(screen, (255, 0, 0), debug_rect, 2)
                zones_drawn += 1
        
        check_rect = pygame.Rect(
            self.player.position.x - 16 - 20,
            self.player.position.y - 16 - 20,
            32 + 40,
            32 + 40
        )
        
        check_screen_x = screen_center_x + (check_rect.x - camera_x)
        check_screen_y = screen_center_y + (check_rect.y - camera_y)
        
        fish_rect = self.fish_image.get_rect(
            center=(check_screen_x + check_rect.width // 2, 
                    check_screen_y + check_rect.height // 2)
        )
        
        if self.is_near_water:
            border_rect = fish_rect.inflate(8, 8)
            pygame.draw.rect(screen, (255, 0, 0), border_rect, 3)
        
        screen.blit(self.fish_image, fish_rect)
        
        debug_y = 10
        info_bg = pygame.Rect(5, 5, 400, 120)
        s = pygame.Surface((info_bg.width, info_bg.height))
        s.set_alpha(180)
        s.fill((0, 0, 0))
        screen.blit(s, (info_bg.x, info_bg.y))
        
        texts = [
            (f"Zones: {zones_drawn}/{len(self.water_zones)}", (255, 255, 0)),
            (f"Player: ({int(self.player.position.x)}, {int(self.player.position.y)})", (255, 255, 0)),
            (f"Detection: {'OUI' if self.is_near_water else 'NON'}", (0, 255, 0) if self.is_near_water else (255, 100, 100)),
            (f"Peche: {'EN COURS' if self.is_fishing else 'Inactive'}", (0, 200, 255) if self.is_fishing else (150, 150, 150)),
            ("D = masquer debug", (200, 200, 200))
        ]
        
        for text, color in texts:
            surf = self.font.render(text, True, color)
            screen.blit(surf, (10, debug_y))
            debug_y += 23
