import pygame
import os

class StatBar:
    def __init__(self, x, y, max_value, empty_path, fill_path, icon_path=None):
        self.x = x
        self.y = y
        self.max_value = max_value
        self.current_value = max_value
        
        # --- CONFIGURATION DE LA TAILLE VOULUE ---
        # Modifie ces valeurs si tu veux plus gros/plus petit
        self.BAR_SIZE = (250, 40)  # Largeur, Hauteur de la barre
        self.ICON_SIZE = (45, 45)  # Taille carré de l'icone
        
        # --- CHEMINS ---
        current_dir = os.path.dirname(os.path.abspath(__file__))
        base_path = os.path.join(current_dir, "..", "assets", "images")
        
        print(f"--- Chargement UI depuis : {base_path}")

        try:
            # 1. Chargement
            full_empty = os.path.join(base_path, empty_path)
            raw_empty = pygame.image.load(full_empty).convert_alpha()
            
            full_fill = os.path.join(base_path, fill_path)
            raw_fill = pygame.image.load(full_fill).convert_alpha()
            
            # --- REDIMENSIONNEMENT (C'est ici la magie) ---
            self.empty_img = pygame.transform.scale(raw_empty, self.BAR_SIZE)
            self.fill_img = pygame.transform.scale(raw_fill, self.BAR_SIZE)
            
            # 3. L'icône (Si elle existe)
            if icon_path:
                full_icon = os.path.join(base_path, icon_path)
                raw_icon = pygame.image.load(full_icon).convert_alpha()
                # On redimensionne aussi l'icône
                self.icon_img = pygame.transform.scale(raw_icon, self.ICON_SIZE)
            else:
                self.icon_img = None
                
            # On met à jour les dimensions utilisées pour le calcul
            self.w = self.BAR_SIZE[0]
            self.h = self.BAR_SIZE[1]
            
        except Exception as e:
            print(f"⚠️ ERREUR UI : {e}")
            # Fallback
            self.empty_img = pygame.Surface(self.BAR_SIZE); self.empty_img.fill((50, 50, 50))
            self.fill_img = pygame.Surface(self.BAR_SIZE); self.fill_img.fill((200, 0, 0))
            self.icon_img = None
            self.w, self.h = self.BAR_SIZE

    def update(self, value):
        self.current_value = max(0, min(value, self.max_value))

    def draw(self, screen):
        # 1. Fond
        screen.blit(self.empty_img, (self.x, self.y))
        
        # 2. Remplissage (Cropping sur l'image redimensionnée)
        ratio = self.current_value / self.max_value
        visible_width = int(self.w * ratio)
        
        if visible_width > 0:
            area = pygame.Rect(0, 0, visible_width, self.h)
            screen.blit(self.fill_img, (self.x, self.y), area)
            
        # 3. Icône
        if self.icon_img:
            # Centrage vertical
            icon_y = self.y + (self.h // 2) - (self.icon_img.get_height() // 2)
            # On la met un peu à gauche (chevauchement)
            icon_x = self.x - 20 
            screen.blit(self.icon_img, (icon_x, icon_y))