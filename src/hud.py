import pygame
# --- IMPORTS DES AUTRES FICHIERS ---
from statBar import StatBar
from inventoryUI import InventoryUI

class HUD:
    def __init__(self, player_stats):
        self.stats = player_stats
        
        # --- CONFIGURATION DES POSITIONS ---
        
        # 1. Position GAUCHE (Pour les barres)
        bar_x = 30
        bar_y = 720 - 120  # Hauteur de base pour la vie
        
        # 2. Position DROITE (Pour l'inventaire)
        # 1280 (largeur écran) - 250 (largeur approx de l'inventaire)
        inv_x = 1280 - 250 
        inv_y = 720 - 80   # Un peu plus bas pour être aligné avec le bas de l'écran
        
        # --- INSTANCIATION ---
        
        # BARRE DE VIE (À GAUCHE)
        self.health_bar = StatBar(
            bar_x, bar_y, 100,
            empty_path="EmptyBar.png",
            fill_path="HealthFill.png",
            icon_path="Heart.png"
        )
        
        # BARRE D'ÉNERGIE (À GAUCHE, SOUS LA VIE)
        self.energy_bar = StatBar(
            bar_x, bar_y + 60, 100,
            empty_path="EmptyBar.png",
            fill_path="EnergyFill.png",
            icon_path="LightingBolt.png"
        )
        
        # INVENTAIRE (À DROITE)
        self.inventory = InventoryUI(inv_x, inv_y)

    def update(self):
        self.health_bar.update(self.stats.health)
        self.energy_bar.update(self.stats.energy)

    def draw(self, screen):
        self.health_bar.draw(screen)
        self.energy_bar.draw(screen)
        self.inventory.draw(screen, self.stats.inventory)