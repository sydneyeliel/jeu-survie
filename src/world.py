import pygame
import pytmx
import pyscroll
import os
import random
from tree import Tree
from item import Item
from systems.collisionManager import CollisionManager

class World:
    def __init__(self):
        base = os.path.dirname(os.path.dirname(__file__))
        tmx_file = os.path.join(base, "assets", "maps", "island.tmx")
        self.tmx_data = pytmx.load_pygame(tmx_file)
        map_data = pyscroll.data.TiledMapData(self.tmx_data)

        self.map_layer = pyscroll.BufferedRenderer(map_data, (1280, 720))
        self.group = pyscroll.PyscrollGroup(map_layer=self.map_layer, default_layer=2)

        self.collision_manager = CollisionManager(self.tmx_data)

        self.trees = pygame.sprite.Group()
        self.drops = pygame.sprite.Group()

        center_x = (self.tmx_data.width * self.tmx_data.tilewidth) / 2
        center_y = (self.tmx_data.height * self.tmx_data.tileheight) / 2

        self.camera_x = center_x
        self.camera_y = center_y

        self.spawn_trees_random(50)

    def add_player(self, player):
        self.group.add(player)

    def spawn_trees_random(self, count):
        width = self.tmx_data.width * self.tmx_data.tilewidth
        height = self.tmx_data.height * self.tmx_data.tileheight

        attempts = 0
        placed = 0

        polygon = (
            self.collision_manager.map_polygon
            if self.collision_manager.map_polygon
            else [(0, 0), (width, 0), (width, height), (0, height)]
        )

        while placed < count and attempts < count * 20:
            x = random.randint(64, width - 64)
            y = random.randint(64, height - 64)

            if not self.collision_manager.point_in_polygon((x, y), polygon):
                attempts += 1
                continue

            new_tree = Tree(x, y)
            collision = any(new_tree.rect.colliderect(tree.rect.inflate(10, 10)) for tree in self.trees)

            if not collision:
                self.trees.add(new_tree)
                self.group.add(new_tree)
                placed += 1

            attempts += 1

    def cut_tree(self, tree):
        """Coupe un arbre spécifique"""
        if tree in self.trees:
            # Spawn items
            for i in range(3):
                offset_x = random.randint(-20, 20)
                offset_y = random.randint(-20, 20)
                self.spawn_item(tree.rect.centerx + offset_x, tree.rect.centery + offset_y, "wood")

            for i in range(2):
                offset_x = random.randint(-20, 20)
                offset_y = random.randint(-20, 20)
                self.spawn_item(tree.rect.centerx + offset_x, tree.rect.centery + offset_y, "seed")

            # Retirer l'arbre
            self.trees.remove(tree)
            self.group.remove(tree)
            print("🌲 Arbre coupé !")

    def spawn_item(self, x, y, item_type):
        item = Item(x, y, item_type)
        self.drops.add(item)
        self.group.add(item)
        print(f"✨ Item spawné : {item_type} à ({x}, {y})")

    def update_items_collision(self, player):
        print(f"🔍 Nombre d'items au sol : {len(self.drops)}")
        print(f"🔍 Position joueur : {player.rect.center}")
        
        for item in list(self.drops):
            print(f"   Item {item.type} à {item.rect.center}")
            
            if player.rect.colliderect(item.rect):
                print(f"✅ COLLISION DÉTECTÉE avec {item.type} !")
                
                if item.type == "wood":
                    player.stats.add_wood(1)
                    print(f"🪵 Bois ramassé ! Total : {player.stats.inventory['wood']}")
                elif item.type == "seed":
                    player.stats.add_seed(1)
                    print(f"🌱 Graine ramassée ! Total : {player.stats.inventory['seed']}")
                elif item.type == "fish_cooked":
                    player.stats.add_cooked_fish(1)
                    print(f"🐟 Poisson cuit ramassé !")

                self.drops.remove(item)
                self.group.remove(item)
            else:
                distance = ((player.rect.centerx - item.rect.centerx)**2 + 
                           (player.rect.centery - item.rect.centery)**2)**0.5
                print(f"   ❌ Pas de collision (distance: {distance:.1f}px)")

    def update(self, dt, player):
        self.trees.update(dt)
        self.update_items_collision(player)
        self.update_sprite_layers(player)

    def update_camera(self, player_x, player_y):
        self.camera_x = player_x
        self.camera_y = player_y
        self.map_layer.center((player_x, player_y))

    def render(self, screen):
        self.group.draw(screen)

    def add_enemy(self, enemy):
        self.group.add(enemy)

    def update_sprite_layers(self, player):
        self.group.change_layer(player, player.rect.bottom)
        
        # Les arbres
        for tree in self.trees:
            self.group.change_layer(tree, tree.rect.bottom)

        # Les items au sol
        for item in self.drops:
            self.group.change_layer(item, item.rect.bottom)