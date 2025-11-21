import pygame
import pytmx
import pyscroll
import os

class World:
    def __init__(self):
        BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        tmx_file = os.path.join(BASE_DIR, "assets", "maps", "island.tmx")
        self.tmx_data = pytmx.load_pygame(tmx_file)
        map_data = pyscroll.data.TiledMapData(self.tmx_data)
        
        self.map_layer = pyscroll.BufferedRenderer(
            map_data,
            (1280, 720)
        )
        
        # Crée un groupe pour gérer les sprites avec scrolling
        self.group = pyscroll.PyscrollGroup(
            map_layer=self.map_layer,
            default_layer=2  # Layer où le joueur apparaît
        )
        
        center_x = (self.tmx_data.width * self.tmx_data.tilewidth) / 2
        center_y = (self.tmx_data.height * self.tmx_data.tileheight) / 2
        self.map_layer.center((center_x, center_y))

        # Position de la caméra (en coordonnées monde)
        self.camera_x = center_x
        self.camera_y = center_y
    
        # Taille de la deadzone (en pixels)
        self.deadzone_width = 300   # Zone de 400px de large
        self.deadzone_height = 200  # Zone de 300px de haut

        #self.walls = []
        #for obj in self.tmx_data.objects:
         #   if obj.name == "collision":

    
    def add_player(self, player):
        # Ajoute le joueur au groupe pyscroll
        self.group.add(player)
    
    def update_camera(self, player_x, player_y):
        # Calcule les limites de la deadzone
        screen_center_x = 1280 / 2  # 640
        screen_center_y = 720 / 2   # 360
    
        deadzone_left = self.camera_x - self.deadzone_width / 2
        deadzone_right = self.camera_x + self.deadzone_width / 2
        deadzone_top = self.camera_y - self.deadzone_height / 2
        deadzone_bottom = self.camera_y + self.deadzone_height / 2
    
        # Bouge la caméra seulement si le joueur sort de la deadzone
        if player_x < deadzone_left:
            self.camera_x = player_x + self.deadzone_width / 2
        elif player_x > deadzone_right:
            self.camera_x = player_x - self.deadzone_width / 2
    
        if player_y < deadzone_top:
            self.camera_y = player_y + self.deadzone_height / 2
        elif player_y > deadzone_bottom:
            self.camera_y = player_y - self.deadzone_height / 2
    
        # Centre la caméra sur la nouvelle position
        self.map_layer.center((self.camera_x, self.camera_y))
    
    def render(self, screen):
        # Dessine la carte ET les sprites (dont le joueur)
        self.group.draw(screen)