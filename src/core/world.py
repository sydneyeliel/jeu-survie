import pygame
import pytmx
import pyscroll
import os
from managers.collisionManager import CollisionManager


class World:
    def __init__(self):
        base = os.path.dirname(os.path.dirname(os.path.dirname(__file__)))
        tmx_file = os.path.join(base, "assets", "maps", "island.tmx")
        self.tmx_data = pytmx.load_pygame(tmx_file)
        map_data = pyscroll.data.TiledMapData(self.tmx_data)

        self.map_layer = pyscroll.BufferedRenderer(map_data, (1280, 720))
        self.group = pyscroll.PyscrollGroup(map_layer=self.map_layer, default_layer=2)

        self.collision_manager = CollisionManager(self.tmx_data)

        center_x = (self.tmx_data.width * self.tmx_data.tilewidth) / 2
        center_y = (self.tmx_data.height * self.tmx_data.tileheight) / 2

        self.camera_x = center_x
        self.camera_y = center_y

    def add_player(self, player):
        self.group.add(player)

    def add_enemy(self, enemy):
        self.group.add(enemy)

    def update_camera(self, player_x, player_y):
        self.camera_x = player_x
        self.camera_y = player_y
        self.map_layer.center((player_x, player_y))

    def render(self, screen):
        self.group.draw(screen)

    def update_sprite_layers(self, player, tree_manager, campfire_manager, item_manager, seed_manager):
        self.group.change_layer(player, player.rect.bottom)
        
        for tree in tree_manager.get_trees():
            self.group.change_layer(tree, tree.rect.bottom)
        
        for campfire in campfire_manager.get_campfires():
            self.group.change_layer(campfire, campfire.rect.bottom)

        for item in item_manager.get_drops():
            # Vérifier que l'item est toujours dans le groupe avant de changer son layer
            if item in self.group.sprites():
                self.group.change_layer(item, item.rect.bottom)

        for seed in seed_manager.get_seeds():
            if seed in self.group.sprites():
                self.group.change_layer(seed, seed.rect.bottom)