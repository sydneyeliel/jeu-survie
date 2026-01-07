import pygame
from ui.statBar import StatBar
from ui.inventoryUI import InventoryUI


class HUD:
    def __init__(self, player_stats, ecology_manager=None):
        self.stats = player_stats
        self.ecology_manager = ecology_manager
        
        # --- CONFIGURATION DES POSITIONS ---
        
        # Position GAUCHE (Pour les barres)
        bar_x = 30
        bar_y = 720 - 120  # Juste 2 barres maintenant
        
        # Position DROITE (Pour l'inventaire)
        inv_x = 1280 - 250 
        inv_y = 720 - 80
        
        # --- INSTANCIATION ---
        
        # BARRE DE VIE (À GAUCHE) - TEXTE ROUGE TRÈS FONCÉ
        self.health_bar = StatBar(
            bar_x, bar_y, 100,
            empty_path="EmptyBar.png",
            fill_path="HealthFill.png",
            icon_path="Heart.png",
            show_text=True,
            text_label="health",
            text_color=(255, 213, 148)  # Rouge très très foncé
        )
        
        # BARRE D'ÉCOLOGIE (À GAUCHE, SOUS LA VIE) - TEXTE VERT FONCÉ
        self.ecology_bar = StatBar(
            bar_x, bar_y + 60, 100,
            empty_path="EmptyBar.png",
            fill_path="EcologyFill.png",
            icon_path="LeafLogo.png",
            show_text=True,
            text_label="ecology",
            text_color=(255, 213, 148)  # Vert foncé
        )
        
        # INVENTAIRE (À DROITE)
        self.inventory = InventoryUI(inv_x, inv_y)
        
        # Font pour le message d'écologie
        self.font = pygame.font.SysFont("Arial", 2, bold=True)

    def update(self):
        self.health_bar.update(self.stats.health)
        
        # Mise à jour de la barre d'écologie
        if self.ecology_manager:
            ecology_score = self.ecology_manager.ecology_score
            self.ecology_bar.update(ecology_score)
        else:
            # Si pas d'ecology_manager, afficher 100% par défaut
            self.ecology_bar.update(100)

    def draw(self, screen):
        self.health_bar.draw(screen)
        self.ecology_bar.draw(screen)    
        self.inventory.draw(screen, self.stats.inventory)