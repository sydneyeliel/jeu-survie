import pygame
import os

class Campfire(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        
        self.world_x = x
        self.world_y = y
        
        # Système de bois
        self.wood_count = 0
        self.max_wood = 10
        self.burn_time_per_wood = 20.0
        self.current_burn_timer = 0.0
        
        # Système de cuisson
        self.cooking_fish = 0
        self.max_cooking_fish = 5
        self.cook_time_per_fish = 15.0
        self.current_cook_timer = 0.0
        
        # Zone d'interaction
        self.interaction_radius = 100

        base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

        # Sprites feu
        fire_path = os.path.join(base_dir, "assets", "tilesets", "fire.png")
        self.fire_img = pygame.image.load(fire_path).convert_alpha()
        self.fire_frames = self._split_frames(self.fire_img, 5)

        off_path = os.path.join(base_dir, "assets", "tilesets", "off.png")
        self.off_img = pygame.image.load(off_path).convert_alpha()
        self.off_frames = self._split_frames(self.off_img, 5)

        # Icônes pour l'UI
        wood_icon_path = os.path.join(base_dir, "assets", "tilesets", "wood.png")
        fish_icon_path = os.path.join(base_dir, "assets", "tilesets", "fish.png")
        self.wood_icon = pygame.transform.scale(pygame.image.load(wood_icon_path).convert_alpha(), (28, 28))
        self.fish_icon = pygame.transform.scale(pygame.image.load(fish_icon_path).convert_alpha(), (28, 28))

        # Animation
        self.frame_timer = 0
        self.frame_duration = 0.15
        self.current_frame = 0

        self.image = self.off_frames[self.current_frame]
        self.rect = self.image.get_rect(center=(x, y))
        
        self.font = pygame.font.SysFont("Arial", 18, bold=True)

    def _split_frames(self, image, num_frames):
        frame_width = image.get_width() // num_frames
        frame_height = image.get_height()
        frames = []
        for i in range(num_frames):
            rect = pygame.Rect(i * frame_width, 0, frame_width, frame_height)
            frames.append(image.subsurface(rect))
        return frames

    @property
    def is_on(self):
        return self.wood_count > 0

    def is_player_nearby(self, player_pos):
        distance = ((self.world_x - player_pos.x) ** 2 + (self.world_y - player_pos.y) ** 2) ** 0.5
        return distance <= self.interaction_radius

    def can_add_wood(self):
        return self.wood_count < self.max_wood

    def can_add_fish(self):
        return self.is_on and self.cooking_fish < self.max_cooking_fish

    def add_wood(self):
        if self.wood_count < self.max_wood:
            self.wood_count += 1
            if self.wood_count == 1:
                self.current_burn_timer = self.burn_time_per_wood
            print(f"🔥 Bois ajouté ! ({self.wood_count}/{self.max_wood})")
            return True
        return False

    def add_fish(self):
        if self.can_add_fish():
            self.cooking_fish += 1
            if self.cooking_fish == 1:
                self.current_cook_timer = self.cook_time_per_fish
            print(f"🐟 Poisson mis à cuire ! ({self.cooking_fish}/{self.max_cooking_fish})")
            return True
        return False

    def update(self, dt):
        # Animation
        self.frame_timer += dt
        if self.frame_timer >= self.frame_duration:
            self.current_frame += 1
            
            if self.is_on:
                self.current_frame %= len(self.fire_frames)
                self.image = self.fire_frames[self.current_frame]
            else:
                self.current_frame %= len(self.off_frames)
                self.image = self.off_frames[self.current_frame]
            
            self.frame_timer = 0

        # Combustion du bois
        if self.wood_count > 0:
            self.current_burn_timer -= dt
            
            if self.current_burn_timer <= 0:
                self.wood_count -= 1
                print(f"🔥 Un bois consumé ! Reste : {self.wood_count}/{self.max_wood}")
                
                if self.wood_count > 0:
                    self.current_burn_timer = self.burn_time_per_wood
                else:
                    self.current_burn_timer = 0
                    print("🔥 Feu éteint !")

        # Cuisson du poisson (seulement si feu allumé)
        if self.cooking_fish > 0 and self.is_on:
            self.current_cook_timer -= dt
            
            if self.current_cook_timer <= 0:
                self.cooking_fish -= 1
                print(f"🐟 Poisson cuit ! Reste à cuire : {self.cooking_fish}/{self.max_cooking_fish}")
                
                if self.cooking_fish > 0:
                    self.current_cook_timer = self.cook_time_per_fish
                else:
                    self.current_cook_timer = 0
                
                return "fish_cooked"
        
        return None

    def draw_ui(self, screen, is_nearby):
        """Dessine l'interface fixe en haut à gauche (seulement si joueur proche)"""
        if not is_nearby:
            return
        
        x = 20
        y = 20  # En dessous de l'interface de pêche
        bar_width = 200
        bar_height = 20
        
        # === BARRE DE BOIS (ROUGE) ===
        
        # Touche Y
        key_bg = pygame.Rect(x, y, 35, 35)
        pygame.draw.rect(screen, (50, 50, 50), key_bg, border_radius=5)
        pygame.draw.rect(screen, (255, 255, 255), key_bg, 2, border_radius=5)
        key_text = self.font.render("Y", True, (255, 255, 255))
        key_rect = key_text.get_rect(center=key_bg.center)
        screen.blit(key_text, key_rect)
        
        # Icône bois
        icon_x = x + 45
        screen.blit(self.wood_icon, (icon_x, y + 3))
        
        # Barre bois
        bar_x = icon_x + 35
        bar_bg = pygame.Rect(bar_x, y + 7, bar_width, bar_height)
        pygame.draw.rect(screen, (50, 50, 50), bar_bg, border_radius=3)
        pygame.draw.rect(screen, (255, 255, 255), bar_bg, 2, border_radius=3)
        
        # Remplissage bois (de gauche à droite)
        if self.wood_count > 0:
            wood_ratio = self.wood_count / self.max_wood
            fill_width = wood_ratio * bar_width
            fill_rect = pygame.Rect(bar_x, y + 7, fill_width, bar_height)
            pygame.draw.rect(screen, (255, 100, 0), fill_rect, border_radius=3)
        
        # Texte compteur
        wood_text = self.font.render(f"{self.wood_count}/{self.max_wood}", True, (255, 255, 255))
        screen.blit(wood_text, (bar_x + bar_width + 10, y + 9))
        
        # Petite barre de progression du bois actuel (sous la barre)
        if self.wood_count > 0:
            progress_y = y + 7 + bar_height + 2
            progress_height = 4
            progress_bg = pygame.Rect(bar_x, progress_y, bar_width, progress_height)
            pygame.draw.rect(screen, (30, 30, 30), progress_bg)
            
            progress = self.current_burn_timer / self.burn_time_per_wood
            progress_fill = pygame.Rect(bar_x, progress_y, progress * bar_width, progress_height)
            pygame.draw.rect(screen, (255, 150, 0), progress_fill)
        
        # === BARRE DE POISSON (BLEUE) ===
        
        fish_y = y + 45
        
        # Touche C
        key_bg_c = pygame.Rect(x, fish_y, 35, 35)
        pygame.draw.rect(screen, (50, 50, 50), key_bg_c, border_radius=5)
        
        if not self.is_on:
            # Feu éteint : bouton grisé
            pygame.draw.rect(screen, (100, 100, 100), key_bg_c, 2, border_radius=5)
            key_text_c = self.font.render("C", True, (150, 150, 150))
        else:
            pygame.draw.rect(screen, (255, 255, 255), key_bg_c, 2, border_radius=5)
            key_text_c = self.font.render("C", True, (255, 255, 255))
        
        key_rect_c = key_text_c.get_rect(center=key_bg_c.center)
        screen.blit(key_text_c, key_rect_c)
        
        # Icône poisson
        fish_icon_x = x + 45
        screen.blit(self.fish_icon, (fish_icon_x, fish_y + 3))
        
        # Barre poisson
        fish_bar_x = fish_icon_x + 35
        fish_bar_bg = pygame.Rect(fish_bar_x, fish_y + 7, bar_width, bar_height)
        pygame.draw.rect(screen, (50, 50, 50), fish_bar_bg, border_radius=3)
        
        if not self.is_on:
            pygame.draw.rect(screen, (100, 100, 100), fish_bar_bg, 2, border_radius=3)
        else:
            pygame.draw.rect(screen, (255, 255, 255), fish_bar_bg, 2, border_radius=3)
        
        # Remplissage poisson (de gauche à droite)
        if self.cooking_fish > 0:
            fish_ratio = self.cooking_fish / self.max_cooking_fish
            fill_width = fish_ratio * bar_width
            fill_rect = pygame.Rect(fish_bar_x, fish_y + 7, fill_width, bar_height)
            pygame.draw.rect(screen, (0, 150, 255), fill_rect, border_radius=3)
        
        # Texte compteur
        fish_text = self.font.render(f"{self.cooking_fish}/{self.max_cooking_fish}", True, (255, 255, 255))
        screen.blit(fish_text, (fish_bar_x + bar_width + 10, fish_y + 9))
        
        # Petite barre de progression cuisson (de gauche à droite)
        if self.cooking_fish > 0:
            cook_progress_y = fish_y + 7 + bar_height + 2
            cook_progress_height = 4
            cook_progress_bg = pygame.Rect(fish_bar_x, cook_progress_y, bar_width, cook_progress_height)
            pygame.draw.rect(screen, (30, 30, 30), cook_progress_bg)
            
            if self.is_on:
                # Cuisson en cours : barre qui se remplit de gauche à droite
                # INVERSE : timer diminue mais barre augmente
                cook_progress = 1 - (self.current_cook_timer / self.cook_time_per_fish)
                cook_fill_width = cook_progress * bar_width
                cook_progress_fill = pygame.Rect(fish_bar_x, cook_progress_y, cook_fill_width, cook_progress_height)
                pygame.draw.rect(screen, (0, 200, 255), cook_progress_fill)
            else:
                # Feu éteint : barre grise figée
                cook_progress = 1 - (self.current_cook_timer / self.cook_time_per_fish)
                cook_fill_width = cook_progress * bar_width
                cook_progress_fill = pygame.Rect(fish_bar_x, cook_progress_y, cook_fill_width, cook_progress_height)
                pygame.draw.rect(screen, (100, 100, 100), cook_progress_fill)