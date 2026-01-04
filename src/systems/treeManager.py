import pygame
import random
from tree import Tree


class TreeManager:
    def __init__(self, world):
        self.world = world
        self.trees = pygame.sprite.Group()
    
    def spawn_trees_random(self, count):
        width = self.world.tmx_data.width * self.world.tmx_data.tilewidth
        height = self.world.tmx_data.height * self.world.tmx_data.tileheight

        attempts = 0
        placed = 0

        polygon = (
            self.world.collision_manager.map_polygon
            if self.world.collision_manager.map_polygon
            else [(0, 0), (width, 0), (width, height), (0, height)]
        )

        while placed < count and attempts < count * 20:
            x = random.randint(64, width - 64)
            y = random.randint(64, height - 64)

            if not self.world.collision_manager.point_in_polygon((x, y), polygon):
                attempts += 1
                continue

            new_tree = Tree(x, y)
            collision = any(new_tree.rect.colliderect(tree.rect.inflate(10, 10)) for tree in self.trees)

            if not collision:
                self.trees.add(new_tree)
                self.world.group.add(new_tree)
                placed += 1

            attempts += 1
            
    def spawn_tree(self, x, y):
        """🔥 NOUVEAU : Fait apparaître un arbre adulte à une position précise"""
        new_tree = Tree(x, y)
        self.trees.add(new_tree)
        self.world.group.add(new_tree)
        # Forcer le layer pour être visible
        self.world.group.change_layer(new_tree, new_tree.rect.bottom)


    def cut_tree(self, tree, item_manager):
        if tree in self.trees:
            for i in range(3):
                offset_x = random.randint(-20, 20)
                offset_y = random.randint(-20, 20)
                item_manager.spawn_item(tree.rect.centerx + offset_x, tree.rect.centery + offset_y, "wood")

            for i in range(2):
                offset_x = random.randint(-20, 20)
                offset_y = random.randint(-20, 20)
                item_manager.spawn_item(tree.rect.centerx + offset_x, tree.rect.centery + offset_y, "seed")

            self.trees.remove(tree)
            self.world.group.remove(tree)
            print("🌲 Arbre coupé !")
    
    def update(self, dt):
        self.trees.update(dt)
    
    def get_trees(self):
        """Retourne le groupe d'arbres pour le rendering/layers"""
        return self.trees