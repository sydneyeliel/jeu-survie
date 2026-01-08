import pygame
import random
from objects.item import Item


class ItemManager:
    def __init__(self, world):
        # Référence au monde
        self.world = world
        # Groupe des items au sol
        self.drops = pygame.sprite.Group()
    
    def spawn_item(self, x, y, item_type):
        # Crée un item au sol
        item = Item(x, y, item_type)
        self.drops.add(item)
        self.world.group.add(item)
        return item
    
    def update_items_collision(self, player):
        # Ramassage des items
        for item in list(self.drops):
            if player.rect.colliderect(item.rect):
                
                if item.type == "wood":
                    player.stats.add_wood(1)
                elif item.type == "seed":
                    player.stats.add_seed(1)
                elif item.type == "fish_cooked":
                    player.stats.add_cooked_fish(1)
                
                # Retire l’item
                self.drops.remove(item)
                self.world.group.remove(item)
    
    def get_drops(self):
        # Retourne les items au sol
        return self.drops
