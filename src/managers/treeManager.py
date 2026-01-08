import pygame
import random
from objects.tree import Tree


class TreeManager:
    def __init__(self, world):
        # Référence au monde
        self.world = world
        # Groupe des arbres
        self.trees = pygame.sprite.Group()
    
    def spawn_trees_random(self, count):
        """Génère des arbres aléatoirement dans la zone autorisée"""
        
        width = self.world.tmx_data.width * self.world.tmx_data.tilewidth
        height = self.world.tmx_data.height * self.world.tmx_data.tileheight

        attempts = 0
        placed = 0

        # Zone de plantation
        planting_zone = (
            self.world.collision_manager.tree_zone_polygon
            if self.world.collision_manager.tree_zone_polygon
            else self.world.collision_manager.map_polygon
        )
        
        if not planting_zone:
            planting_zone = [(0, 0), (width, 0), (width, height), (0, height)]

        while placed < count and attempts < count * 20:
            x = random.randint(64, width - 64)
            y = random.randint(64, height - 64)

            # Doit être dans la zone de plantation
            if not self.world.collision_manager.point_in_polygon((x, y), planting_zone):
                attempts += 1
                continue
            
            # Ne doit pas être dans la zone interdite
            if self.world.collision_manager.campfire_zone_polygon:
                if self.world.collision_manager.point_in_polygon((x, y), self.world.collision_manager.campfire_zone_polygon):
                    attempts += 1
                    continue

            # Collision avec autres arbres
            new_tree = Tree(x, y)
            collision = any(new_tree.rect.colliderect(tree.rect.inflate(10, 10)) for tree in self.trees)

            if not collision:
                self.trees.add(new_tree)
                self.world.group.add(new_tree)
                placed += 1

            attempts += 1
    
    def can_spawn_at_position(self, x, y):
        """Vérifie si un arbre peut pousser ici"""
        
        # Zone de plantation
        planting_zone = (
            self.world.collision_manager.tree_zone_polygon
            if self.world.collision_manager.tree_zone_polygon
            else self.world.collision_manager.map_polygon
        )
        
        if planting_zone:
            if not self.world.collision_manager.point_in_polygon((x, y), planting_zone):
                return False, None
        
        # Zone interdite
        if self.world.collision_manager.campfire_zone_polygon:
            if self.world.collision_manager.point_in_polygon((x, y), self.world.collision_manager.campfire_zone_polygon):
                return False, None
        
        return True, None
            
    def spawn_tree(self, x, y):
        """Fait apparaître un arbre adulte"""
        
        can_spawn, _ = self.can_spawn_at_position(x, y)
        if not can_spawn:
            return False
        
        new_tree = Tree(x, y)
        self.trees.add(new_tree)
        self.world.group.add(new_tree)
        self.world.group.change_layer(new_tree, new_tree.rect.bottom)
        return True

    def cut_tree(self, tree, item_manager):
        """Coupe un arbre et génère des ressources"""
        
        if tree in self.trees:
            # Bois
            for _ in range(3):
                offset_x = random.randint(-20, 20)
                offset_y = random.randint(-20, 20)
                item_manager.spawn_item(tree.rect.centerx + offset_x,
                                        tree.rect.centery + offset_y,
                                        "wood")

            # Graines
            for _ in range(2):
                offset_x = random.randint(-20, 20)
                offset_y = random.randint(-20, 20)
                item_manager.spawn_item(tree.rect.centerx + offset_x,
                                        tree.rect.centery + offset_y,
                                        "seed")

            # Retire l’arbre
            self.trees.remove(tree)
            self.world.group.remove(tree)
    
    def update(self, dt):
        """Update des arbres"""
        self.trees.update(dt)
    
    def get_trees(self):
        """Retourne les arbres"""
        return self.trees
