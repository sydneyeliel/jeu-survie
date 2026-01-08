import pygame
import random
from objects.campfire import Campfire


class CampfireManager:
    def __init__(self):
        # Groupe de feux de camp
        self.campfires = pygame.sprite.Group()
    
    def spawn_campfires(self, world):
        # Spawn d’un feu de camp fixe
        campfire1 = Campfire(1137, 2145)
        self.campfires.add(campfire1)
        world.group.add(campfire1)
    
    def add_wood_to_campfire(self, player):
        # Ajoute du bois si un feu est proche
        for campfire in self.campfires:
            if campfire.is_player_nearby(player.position):
                if campfire.can_add_wood():
                    if player.stats.use_wood(1):
                        campfire.add_wood()
                        return True
                    return False
                return False
        return False

    def add_fish_to_campfire(self, player):
        # Ajoute un poisson cru si un feu est proche
        for campfire in self.campfires:
            if campfire.is_player_nearby(player.position):
                if campfire.can_add_fish():
                    if player.stats.use_fish(1):
                        campfire.add_fish()
                        return True
                    return False
                return False
        return False

    def get_nearby_campfire(self, player):
        # Retourne un feu proche du joueur
        for campfire in self.campfires:
            if campfire.is_player_nearby(player.position):
                return campfire
        return None
    
    def update(self, dt, item_manager):
        # Update des feux + spawn poisson cuit
        for campfire in self.campfires:
            result = campfire.update(dt)
            if result == "fish_cooked":
                offset_x = random.randint(-30, 30)
                offset_y = random.randint(-30, 30)
                item_manager.spawn_item(
                    campfire.world_x + offset_x,
                    campfire.world_y + offset_y,
                    "fish_cooked"
                )
    
    def get_campfires(self):
        # Retourne le groupe de feux
        return self.campfires
