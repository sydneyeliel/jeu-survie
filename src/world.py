import pygame
import pytmx
import pyscroll
import os
import random
from tree import Tree
from item import Item
from campfire import Campfire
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
        self.campfires = pygame.sprite.Group()

        center_x = (self.tmx_data.width * self.tmx_data.tilewidth) / 2
        center_y = (self.tmx_data.height * self.tmx_data.tileheight) / 2

        self.camera_x = center_x
        self.camera_y = center_y

        self.spawn_trees_random(50)
        self.spawn_campfires()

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

    def spawn_campfires(self):
        campfire1 = Campfire(1137, 2145)
        self.campfires.add(campfire1)
        self.group.add(campfire1)

    def cut_tree(self, tree):
        """Coupe un arbre spécifique (utilisé par le système de coupe progressif)"""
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

    def cut_tree_near_player(self, player):
        """Ancienne méthode (coupe instantanée, gardée si tu en as besoin ailleurs)"""
        for tree in self.trees:
            if player.rect.colliderect(tree.rect.inflate(20, 20)):
                for i in range(3):
                    offset_x = random.randint(-20, 20)
                    offset_y = random.randint(-20, 20)
                    self.spawn_item(tree.rect.centerx + offset_x, tree.rect.centery + offset_y, "wood")

                for i in range(2):
                    offset_x = random.randint(-20, 20)
                    offset_y = random.randint(-20, 20)
                    self.spawn_item(tree.rect.centerx + offset_x, tree.rect.centery + offset_y, "seed")

                self.trees.remove(tree)
                self.group.remove(tree)
                break

    def add_wood_to_campfire(self, player):
        """Ajoute du bois au feu de camp"""
        for campfire in self.campfires:
            if campfire.is_player_nearby(player.position):
                if campfire.can_add_wood():
                    if player.stats.use_wood(1):
                        campfire.add_wood()
                        print(f"📦 Bois restant : {player.stats.inventory['wood']}")
                        return True
                    else:
                        print("⚠️ Pas de bois dans l'inventaire !")
                        return False
                else:
                    print("🔥 Le feu est plein !")
                    return False

        print("⚠️ Aucun feu de camp à proximité")
        return False

    def add_fish_to_campfire(self, player):
        """Ajoute un poisson à cuire"""
        for campfire in self.campfires:
            if campfire.is_player_nearby(player.position):
                if campfire.can_add_fish():
                    if player.stats.use_fish(1):
                        campfire.add_fish()
                        print(f"🐟 Poisson restant : {player.stats.inventory['fish']}")
                        return True
                    else:
                        print("⚠️ Pas de poisson cru dans l'inventaire !")
                        return False
                else:
                    if not campfire.is_on:
                        print("🔥 Le feu est éteint !")
                    else:
                        print("🐟 Trop de poissons en cuisson !")
                    return False

        print("⚠️ Aucun feu de camp à proximité")
        return False

    def get_nearby_campfire(self, player):
        for campfire in self.campfires:
            if campfire.is_player_nearby(player.position):
                return campfire
        return None

    def spawn_item(self, x, y, item_type):
        item = Item(x, y, item_type)
        self.drops.add(item)
        self.group.add(item)

    def update_items_collision(self, player):
        for item in list(self.drops):
            if player.rect.colliderect(item.rect):
                if item.type == "wood":
                    player.stats.add_wood(1)
                elif item.type == "seed":
                    player.stats.add_seed(1)
                elif item.type == "fish_cooked":
                    player.stats.add_cooked_fish(1)

                self.drops.remove(item)
                self.group.remove(item)

    def update(self, dt, player):
        self.trees.update(dt)

        # Update campfires et spawn poisson cuit
        for campfire in self.campfires:
            result = campfire.update(dt)
            if result == "fish_cooked":
                offset_x = random.randint(-30, 30)
                offset_y = random.randint(-30, 30)
                self.spawn_item(campfire.world_x + offset_x, campfire.world_y + offset_y, "fish_cooked")
                print("✨ Un poisson cuit est apparu !")

        self.update_items_collision(player)
        self.update_sprite_layers(player)

    def update_camera(self, player_x, player_y):
        self.camera_x = player_x
        self.camera_y = player_y
        self.map_layer.center((player_x, player_y))

    def render(self, screen):
        self.group.draw(screen)

    def add_enemy(self, enemy):
        # On ajoute l'ennemi au même groupe que le joueur et la map
        self.group.add(enemy)

    def update_sprite_layers(self, player):
        self.group.change_layer(player, player.rect.bottom)
        # Les arbres
        for tree in self.trees:
            self.group.change_layer(tree, tree.rect.bottom)
        # Les feux de camp
        for campfire in self.campfires:
            self.group.change_layer(campfire, campfire.rect.bottom)

        # 🔥 NOUVEAU : Les items au sol
        for item in self.drops:
            self.group.change_layer(item, item.rect.bottom)