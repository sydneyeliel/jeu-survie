import pygame
import os
from objects.seed import Seed  # ← AJOUTER CETTE LIGNE
class SeedManager:
    """Gère les graines plantées et leur croissance"""
    
    def __init__(self, world):
        self.world = world
        self.seeds = pygame.sprite.Group()
        
    def can_plant(self, player, tree_manager):
        """Vérifie si le joueur peut planter à sa position actuelle"""
        if player.stats.inventory["seed"] <= 0:
            return False, "Pas de graines !"
        
        player_pos = (player.position.x, player.position.y)
        can_spawn, reason = tree_manager.can_spawn_at_position(player_pos[0], player_pos[1])
        if not can_spawn:
            return False, reason
        # Vérifie collision avec arbres existants
        for tree in tree_manager.get_trees():
            distance = ((tree.rect.centerx - player_pos[0])**2 + 
                       (tree.rect.centery - player_pos[1])**2)**0.5
            if distance < 80:
                return False, "Trop proche d'un arbre !"
        
        # Vérifie collision avec autres graines plantées
        for seed in self.seeds:
            distance = ((seed.world_x - player_pos[0])**2 + 
                       (seed.world_y - player_pos[1])**2)**0.5
            if distance < 80:
                return False, "Trop proche d'une autre graine !"
        
        return True, "OK"
    
    def plant_seed(self, player, tree_manager):
        """Plante une graine à la position du joueur"""
        can_plant, reason = self.can_plant(player, tree_manager)
        
        if not can_plant:
            print(f"⚠️ {reason}")
            return False
        
        # Consommer une graine
        if player.stats.use_seed(1):
            new_seed = Seed(player.position.x, player.position.y)
            self.seeds.add(new_seed)
            self.world.group.add(new_seed)
            # Forcer le layer pour être visible
            self.world.group.change_layer(new_seed, new_seed.rect.bottom)
            print("🌱 Graine plantée !")
            return True
        
        return False
    
    def update(self, dt, tree_manager):
        """Met à jour toutes les graines plantées"""
        for seed in list(self.seeds):
            if seed.update(dt):
                # La graine a poussé → devient un arbre adulte
                tree_manager.spawn_tree(seed.world_x, seed.world_y)
                
                # Retirer la graine
                self.seeds.remove(seed)
                self.world.group.remove(seed)
                print("🌲 Un arbre a poussé !")
    
    def get_seeds(self):
        """Retourne le groupe de graines pour le rendering/layers"""
        return self.seeds
    
    def draw_progress_bars(self, screen):


    
        # Récupérer le rect de la caméra pyscroll
        camera_rect = self.world.map_layer.view_rect

        for seed in self.seeds:
            # Position à l'écran = position monde - offset caméra + demi-écran
            screen_x = seed.world_x - camera_rect.x
            screen_y = seed.world_y - camera_rect.y
        
            # Barre de progression
            bar_width = 60
            bar_height = 8
            bar_x = screen_x - bar_width // 2
            bar_y = screen_y - 40
        
            # Fond
            bg_rect = pygame.Rect(bar_x, bar_y, bar_width, bar_height)
            pygame.draw.rect(screen, (50, 50, 50), bg_rect, border_radius=3)
            pygame.draw.rect(screen, (255, 255, 255), bg_rect, 1)
        
            # Remplissage vert
            progress = seed.get_progress() / 100
            fill_width = progress * bar_width
            fill_rect = pygame.Rect(bar_x, bar_y, fill_width, bar_height)
            pygame.draw.rect(screen, (0, 200, 0), fill_rect, border_radius=3)
