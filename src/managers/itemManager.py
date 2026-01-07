import pygame
import random
from objects.item import Item


class ItemManager:
    def __init__(self, world):
        self.world = world
        self.drops = pygame.sprite.Group()
    
    def spawn_item(self, x, y, item_type):
        item = Item(x, y, item_type)
        self.drops.add(item)
        self.world.group.add(item)  # Ajouter au groupe Pyscroll
        return item
    
    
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
                self.world.group.remove(item)  # Retirer du groupe Pyscroll
    
    def get_drops(self):
        """Retourne le groupe de drops pour le rendering/layers"""
        return self.drops