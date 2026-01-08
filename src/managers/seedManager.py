import pygame
from objects.seed import Seed

class SeedManager:
    """Gère les graines plantées et leur croissance"""
    
    def __init__(self, world):
        # Référence au monde
        self.world = world
        # Graines plantées
        self.seeds = pygame.sprite.Group()
        
    def can_plant(self, player, tree_manager):
        """Vérifie si le joueur peut planter ici"""
        
        # Pas de graines
        if player.stats.inventory["seed"] <= 0:
            return False, None
        
        player_pos = (player.position.x, player.position.y)
        
        # Vérifie zone autorisée
        can_spawn, reason = tree_manager.can_spawn_at_position(player_pos[0], player_pos[1])
        if not can_spawn:
            return False, None
        
        # Trop proche d’un arbre
        for tree in tree_manager.get_trees():
            distance = ((tree.rect.centerx - player_pos[0])**2 +
                        (tree.rect.centery - player_pos[1])**2)**0.5
            if distance < 80:
                return False, None
        
        # Trop proche d’une autre graine
        for seed in self.seeds:
            distance = ((seed.world_x - player_pos[0])**2 +
                        (seed.world_y - player_pos[1])**2)**0.5
            if distance < 80:
                return False, None
        
        return True, None
    
    def plant_seed(self, player, tree_manager):
        """Plante une graine"""
        can_plant, _ = self.can_plant(player, tree_manager)
        
        if not can_plant:
            return False
        
        # Consomme une graine
        if player.stats.use_seed(1):
            new_seed = Seed(player.position.x, player.position.y)
            self.seeds.add(new_seed)
            self.world.group.add(new_seed)
            self.world.group.change_layer(new_seed, new_seed.rect.bottom)
            return True
        
        return False
    
    def update(self, dt, tree_manager):
        """Met à jour la croissance des graines"""
        for seed in list(self.seeds):
            if seed.update(dt):
                # Devient un arbre
                tree_manager.spawn_tree(seed.world_x, seed.world_y)
                self.seeds.remove(seed)
                self.world.group.remove(seed)
    
    def get_seeds(self):
        """Retourne les graines"""
        return self.seeds
    
    def draw_progress_bars(self, screen):
        """Affiche les barres de progression"""
        
        camera_rect = self.world.map_layer.view_rect

        for seed in self.seeds:
            screen_x = seed.world_x - camera_rect.x
            screen_y = seed.world_y - camera_rect.y
        
            bar_width = 60
            bar_height = 8
            bar_x = screen_x - bar_width // 2
            bar_y = screen_y - 40
        
            # Fond
            bg_rect = pygame.Rect(bar_x, bar_y, bar_width, bar_height)
            pygame.draw.rect(screen, (50, 50, 50), bg_rect, border_radius=3)
            pygame.draw.rect(screen, (255, 255, 255), bg_rect, 1)
        
            # Remplissage
            progress = seed.get_progress() / 100
            fill_width = progress * bar_width
            fill_rect = pygame.Rect(bar_x, bar_y, fill_width, bar_height)
            pygame.draw.rect(screen, (0, 200, 0), fill_rect, border_radius=3)
