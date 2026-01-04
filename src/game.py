import pygame
import pytmx
from world import World
from player import Player
from hud import HUD
from fishing import FishingSystem
from treeCutting import TreeCuttingSystem
from Enemy import Enemy
from systems.itemManager import ItemManager
from systems.treeManager import TreeManager
from systems.campfireManager import CampfireManager
from systems.seedManager import SeedManager
from systems.ecologyManager import EcologyManager


class Game:
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((1280, 720))
        pygame.display.set_caption("Island Survival - MVP")
        self.clock = pygame.time.Clock()
        self.running = True
        self.debug_mode = False  # Appuie sur D pour toggle

        # Monde (rendu uniquement)
        self.world = World()
        
        # Managers
        self.item_manager = ItemManager(self.world)
        self.tree_manager = TreeManager(self.world)
        self.campfire_manager = CampfireManager()
        self.seed_manager = SeedManager(self.world)
        self.ecology_manager = EcologyManager()
        
        # Player
        self.player = Player(1600, 1600)
        self.world.add_player(self.player)

        # Enemy
        self.enemy = Enemy(1700, 1700, "assets/tilesets/porcupine.png")
        self.world.add_enemy(self.enemy)
        
        # Spawn initial
        self.tree_manager.spawn_trees_random(30)  # On commence avec 30 arbres (optimal)
        self.campfire_manager.spawn_campfires(self.world)

        # Systèmes
        self.fishing = FishingSystem(self.player)
        self.load_fishing_zones()
        
        self.tree_cutting = TreeCuttingSystem(self.player)

        # UI
        self.hud = HUD(self.player.stats, self.ecology_manager)

    def load_fishing_zones(self):
        print("🔍 Chargement des zones de pêche...")
        zones_found = 0
        
        for layer in self.world.tmx_data.visible_layers:
            if isinstance(layer, pytmx.TiledObjectGroup):
                for obj in layer:
                    if (obj.name == "map" or obj.type == "map") and hasattr(obj, "points"):
                        for p in obj.points:
                            x, y = p
                            fishing_rect = pygame.Rect(x - 30, y - 30, 60, 60)
                            self.fishing.add_water_zone(fishing_rect)
                            zones_found += 1
        
        print(f"✓ {zones_found} zones de pêche chargées")

    def run(self):
        while self.running:
            dt = self.clock.tick(60) / 1000
            self.handle_events()
            self.update(dt)
            self.render()

    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False

            # Input pêche
            self.fishing.handle_input(event)
            
            # Input coupe d'arbres
            cut_result = self.tree_cutting.handle_input(event)
            if cut_result == "cut_tree":
                # Couper l'arbre via le manager
                if self.tree_cutting.nearest_tree:
                    self.tree_manager.cut_tree(self.tree_cutting.nearest_tree, self.item_manager)

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_LEFT: self.player.left_pressed = True
                if event.key == pygame.K_RIGHT: self.player.right_pressed = True
                if event.key == pygame.K_UP: self.player.up_pressed = True
                if event.key == pygame.K_DOWN: self.player.down_pressed = True
                
                # Debug pêche
                if event.key == pygame.K_d:
                    self.debug_mode = not self.debug_mode
                    if hasattr(self.fishing, 'debug_mode'):
                        self.fishing.debug_mode = not self.fishing.debug_mode
                
                # Ajouter bois au feu avec Y
                if event.key == pygame.K_y:
                    self.campfire_manager.add_wood_to_campfire(self.player)
                
                # Ajouter poisson au feu avec V
                if event.key == pygame.K_v:
                    self.campfire_manager.add_fish_to_campfire(self.player)
                
                # Planter une graine avec S
                if event.key == pygame.K_s:
                    self.seed_manager.plant_seed(self.player, self.tree_manager)

            if event.type == pygame.KEYUP:
                if event.key == pygame.K_LEFT: self.player.left_pressed = False
                if event.key == pygame.K_RIGHT: self.player.right_pressed = False
                if event.key == pygame.K_UP: self.player.up_pressed = False
                if event.key == pygame.K_DOWN: self.player.down_pressed = False

    def update(self, dt):
        # Entités
        self.enemy.update(dt, self.player, self.world.collision_manager)
        self.player.update(dt, self.world.collision_manager, self.tree_manager.get_trees())
        
        # Managers
        self.tree_manager.update(dt)
        self.campfire_manager.update(dt, self.item_manager)
        self.seed_manager.update(dt, self.tree_manager)
        
        # Mise à jour de l'écologie
        self.ecology_manager.update(self.tree_manager, self.player.stats)
        
        # Caméra et layers (AVANT de ramasser les items)
        self.world.update_camera(self.player.position.x, self.player.position.y)
        self.world.update_sprite_layers(
            self.player, 
            self.tree_manager, 
            self.campfire_manager, 
            self.item_manager,
            self.seed_manager
        )
        
        # Ramasser les items (après avoir mis à jour les layers)
        self.item_manager.update_items_collision(self.player)
        
        # Systèmes
        self.fishing.update(dt)
        self.tree_cutting.update(dt, self.tree_manager.get_trees())
        
        # UI
        self.hud.update()

    def render(self):
        self.world.render(self.screen)

        # Interface coupe d'arbres
        self.tree_cutting.draw(self.screen)
        
        # Interface feu de camp
        nearby_campfire = self.campfire_manager.get_nearby_campfire(self.player)
        if nearby_campfire:
            nearby_campfire.draw_ui(self.screen, is_nearby=True)
        
        # Debug pêche
        if hasattr(self.fishing, 'debug_mode') and self.fishing.debug_mode:
            if hasattr(self.fishing, 'draw_debug'):
                self.fishing.draw_debug(self.screen, self.world.camera_x, self.world.camera_y)

        # Interface pêche
        self.fishing.draw(self.screen)
        
        # Barres de progression des graines
        self.seed_manager.draw_progress_bars(self.screen, self.world.camera_x, self.world.camera_y)
        
        # HUD
        self.hud.draw(self.screen)
        
        # Debug écologie
        if self.debug_mode:
            debug_info = self.ecology_manager.get_debug_info(self.tree_manager, self.player.stats)
            font = pygame.font.Font(None, 24)
            y_offset = 10
            
            debug_lines = [
                f"Écologie: {debug_info['score']}%",
                f"Arbres: {debug_info['trees']}/{debug_info['optimal_trees']}",
                f"Poissons: {debug_info['fish']}",
                f"État: {debug_info['status']}"
            ]
            
            for line in debug_lines:
                text = font.render(line, True, (255, 255, 0))
                self.screen.blit(text, (10, y_offset))
                y_offset += 25

        pygame.display.flip()


if __name__ == "__main__":
    game = Game()
    game.run()
    pygame.quit()