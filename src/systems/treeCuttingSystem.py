import pygame

class TreeCuttingSystem:
    def __init__(self, player):
        # Joueur
        self.player = player
        
        # Détection arbre
        self.is_near_tree = False
        self.nearest_tree = None
        
        # Coupe
        self.is_cutting = False
        self.cut_progress = 0
        self.cut_speed = 50  # % par seconde
        
        # UI
        self.font = pygame.font.SysFont("Arial", 20, bold=True)

    def update(self, dt, trees):
        # Reset détection
        self.is_near_tree = False
        self.nearest_tree = None
        
        # Cherche un arbre proche
        for tree in trees:
            if self.player.rect.colliderect(tree.rect.inflate(40, 40)):
                self.is_near_tree = True
                self.nearest_tree = tree
                break
        
        # Si trop loin → annule la coupe
        if not self.is_near_tree:
            self.is_cutting = False
            self.cut_progress = 0
            return
        
        # Progression
        if self.is_cutting:
            if self.cut_progress < 100:
                self.cut_progress += self.cut_speed * dt
                self.cut_progress = min(self.cut_progress, 100)

    def handle_input(self, event):
        # Touche C
        if event.type == pygame.KEYDOWN and event.key == pygame.K_c:
            
            # Démarrer
            if self.is_near_tree and not self.is_cutting:
                self.is_cutting = True
                self.cut_progress = 0
            
            # Terminer
            elif self.is_cutting and self.cut_progress >= 100:
                self.is_cutting = False
                self.cut_progress = 0
                return "cut_tree"
        
        return None

    def draw(self, screen, y_offset=20):
        # Position UI
        x = 20
        y = y_offset
        
        # Proche d’un arbre
        if self.is_near_tree and not self.is_cutting:
            bg_rect = pygame.Rect(x, y, 40, 40)
            pygame.draw.rect(screen, (0, 0, 0), bg_rect, border_radius=5)
            pygame.draw.rect(screen, (255, 255, 255), bg_rect, 2)
            
            text_surf = self.font.render("C", True, (255, 255, 255))
            text_rect = text_surf.get_rect(center=bg_rect.center)
            screen.blit(text_surf, text_rect)
            
            info_surf = self.font.render("Appuie sur C pour couper", True, (255, 255, 255))
            screen.blit(info_surf, (x + 50, y + 10))
        
        # Coupe en cours
        elif self.is_cutting:
            text_surf = self.font.render("Coupe en cours...", True, (255, 255, 255))
            screen.blit(text_surf, (x, y - 5))
            
            bar_width = 200
            bar_height = 20
            bar_y = y + 20
            
            bar_bg = pygame.Rect(x, bar_y, bar_width, bar_height)
            pygame.draw.rect(screen, (50, 50, 50), bar_bg, border_radius=3)
            pygame.draw.rect(screen, (255, 255, 255), bar_bg, 2)
            
            fill_width = (self.cut_progress / 100) * bar_width
            fill_rect = pygame.Rect(x, bar_y, fill_width, bar_height)
            
            if self.cut_progress >= 100:
                color = (0, 255, 0)
                info_surf = self.font.render("Appuie sur C pour couper !", True, (0, 255, 0))
                screen.blit(info_surf, (x, bar_y + 30))
            else:
                color = (139, 69, 19)
            
            pygame.draw.rect(screen, color, fill_rect, border_radius=3)
            
            pct_surf = self.font.render(f"{int(self.cut_progress)}%", True, (255, 255, 255))
            screen.blit(pct_surf, (x + bar_width + 10, bar_y))
