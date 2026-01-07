import pygame
import random
from objects.campfire import Campfire


class CampfireManager:
    def __init__(self):
        self.campfires = pygame.sprite.Group()
    
    def spawn_campfires(self, world):
        campfire1 = Campfire(1137, 2145)
        self.campfires.add(campfire1)
        world.group.add(campfire1)
    
    def add_wood_to_campfire(self, player):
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
    
    def update(self, dt, item_manager):
        for campfire in self.campfires:
            result = campfire.update(dt)
            if result == "fish_cooked":
                offset_x = random.randint(-30, 30)
                offset_y = random.randint(-30, 30)
                item_manager.spawn_item(campfire.world_x + offset_x, campfire.world_y + offset_y, "fish_cooked")
                print("✨ Un poisson cuit est apparu !")
    
    def get_campfires(self):
        """Retourne le groupe de feux de camp pour le rendering/layers"""
        return self.campfires