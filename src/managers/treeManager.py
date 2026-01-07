import pygame
import random
from objects.tree import Tree


class TreeManager:
    def __init__(self, world):
        self.world = world
        self.trees = pygame.sprite.Group()
    
    def spawn_trees_random(self, count):
        """Génère des arbres aléatoirement DANS tree_zone MAIS PAS dans campfire_zone"""
        width = self.world.tmx_data.width * self.world.tmx_data.tilewidth
        height = self.world.tmx_data.height * self.world.tmx_data.tileheight

        attempts = 0
        placed = 0

        # Utiliser la zone de plantation si elle existe, sinon fallback sur map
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

            # Vérifier si le point est dans la zone de plantation
            if not self.world.collision_manager.point_in_polygon((x, y), planting_zone):
                attempts += 1
                continue
            
            # ← NOUVEAU : Vérifier qu'on n'est PAS dans la zone interdite
            if self.world.collision_manager.campfire_zone_polygon:
                if self.world.collision_manager.point_in_polygon((x, y), self.world.collision_manager.campfire_zone_polygon):
                    attempts += 1
                    continue

            new_tree = Tree(x, y)
            collision = any(new_tree.rect.colliderect(tree.rect.inflate(10, 10)) for tree in self.trees)

            if not collision:
                self.trees.add(new_tree)
                self.world.group.add(new_tree)
                placed += 1

            attempts += 1
    
    def can_spawn_at_position(self, x, y):
        """🔥 Vérifie si on peut faire pousser un arbre à cette position
        - DOIT être dans tree_zone
        - NE DOIT PAS être dans campfire_zone
        """
        # Vérifier si la position est dans la zone de plantation
        planting_zone = (
            self.world.collision_manager.tree_zone_polygon
            if self.world.collision_manager.tree_zone_polygon
            else self.world.collision_manager.map_polygon
        )
        
        if planting_zone:
            if not self.world.collision_manager.point_in_polygon((x, y), planting_zone):
                return False, "Hors de la zone de plantation !"
        
        # ← NOUVEAU : Vérifier qu'on n'est PAS dans la zone interdite
        if self.world.collision_manager.campfire_zone_polygon:
            if self.world.collision_manager.point_in_polygon((x, y), self.world.collision_manager.campfire_zone_polygon):
                return False, "Zone interdite (près du feu) !"
        
        return True, "OK"
            
    def spawn_tree(self, x, y):
        """Fait apparaître un arbre adulte à une position précise"""
        # Vérifier si la position est valide
        can_spawn, reason = self.can_spawn_at_position(x, y)
        if not can_spawn:
            print(f"⚠️ Impossible de faire pousser l'arbre : {reason}")
            return False
        
        new_tree = Tree(x, y)
        self.trees.add(new_tree)
        self.world.group.add(new_tree)
        self.world.group.change_layer(new_tree, new_tree.rect.bottom)
        return True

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
        return self.trees
