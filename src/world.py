import pygame
import pytmx
import pyscroll
import os

class World:
    def __init__(self):
        # Trouve le chemin vers island.tmx
        BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        tmx_file = os.path.join(BASE_DIR, "assets", "maps", "island.tmx")
        
        # Charge la carte TMX avec pytmx
        self.tmx_data = pytmx.load_pygame(tmx_file)
        
        # Crée le map_data pour pyscroll
        map_data = pyscroll.data.TiledMapData(self.tmx_data)
        
        # Crée le renderer (gère l'affichage et le scrolling)
        self.map_layer = pyscroll.BufferedRenderer(
            map_data,
            (1280, 720)  # Taille de ton écran
        )
        
        # Centre la caméra au milieu de la carte au départ
        center_x = (self.tmx_data.width * self.tmx_data.tilewidth) / 2
        center_y = (self.tmx_data.height * self.tmx_data.tileheight) / 2
        self.map_layer.center((center_x, center_y))
    
    def render(self, screen):
        # Dessine la carte sur l'écran
        self.map_layer.draw(screen, screen.get_rect())