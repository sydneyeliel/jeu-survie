import pygame
import pytmx
from world import World
from player import Player
from hud import HUD
from fishing import FishingSystem
from treeCutting import TreeCuttingSystem
from Enemy import Enemy
class Game:
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((1280, 720))
        pygame.display.set_caption("Island Survival - MVP")
        self.clock = pygame.time.Clock()
        self.running = True

        self.world = World()
        self.player = Player(1600, 1600)
        self.world.add_player(self.player)

        self.hud = HUD(self.player.stats)
        # 🔥 NOUVEAU : Système de plantation
        #self.sapling_system = SaplingSystem(self.player, self.world)
        # Système de pêche
        self.fishing = FishingSystem(self.player)
        self.load_fishing_zones()
        
        # Système de coupe d'arbres
        self.tree_cutting = TreeCuttingSystem(self.player)

                # --- 2. CRÉATION DE L'ENNEMI ---
        # On le place un peu à côté du joueur (1600, 1600) pour le voir direct
        self.enemy = Enemy(
            1700,
            1700,
            "assets/tilesets/porcupine.png"   # ← chemin vers spritesheet
        )
                # Ajout au monde (grâce à la nouvelle fonction)
        self.world.add_enemy(self.enemy)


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
                # Couper l'arbre le plus proche
                if self.tree_cutting.nearest_tree:
                    self.world.cut_tree(self.tree_cutting.nearest_tree)

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_LEFT: self.player.left_pressed = True
                if event.key == pygame.K_RIGHT: self.player.right_pressed = True
                if event.key == pygame.K_UP: self.player.up_pressed = True
                if event.key == pygame.K_DOWN: self.player.down_pressed = True
                # Debug pêche
                if event.key == pygame.K_d:
                    if hasattr(self.fishing, 'debug_mode'):
                        self.fishing.debug_mode = not self.fishing.debug_mode
                                # Ajouter bois au feu avec Y
                if event.key == pygame.K_y:
                    self.world.add_wood_to_campfire(self.player)
                
                # Ajouter poisson au feu avec V
                if event.key == pygame.K_v:
                    self.world.add_fish_to_campfire(self.player)


            if event.type == pygame.KEYUP:
                if event.key == pygame.K_LEFT: self.player.left_pressed = False
                if event.key == pygame.K_RIGHT: self.player.right_pressed = False
                if event.key == pygame.K_UP: self.player.up_pressed = False
                if event.key == pygame.K_DOWN: self.player.down_pressed = False

    def update(self, dt):
        self.enemy.update(dt, self.player, self.world.collision_manager)
        self.player.update(dt, self.world.collision_manager, self.world.trees)
        self.world.update(dt, self.player)
        self.world.update_camera(self.player.position.x, self.player.position.y)
        self.fishing.update(dt)
        self.tree_cutting.update(dt, self.world.trees)
        self.hud.update()

    def render(self):
        self.world.render(self.screen)

        # Interface coupe d'arbres (en haut à gauche)
        self.tree_cutting.draw(self.screen)
        # Interface feu de camp (en dessous)
        nearby_campfire = self.world.get_nearby_campfire(self.player)
        if nearby_campfire:
            nearby_campfire.draw_ui(self.screen, is_nearby=True)
        # Debug pêche
        if hasattr(self.fishing, 'debug_mode') and self.fishing.debug_mode:
            if hasattr(self.fishing, 'draw_debug'):
                self.fishing.draw_debug(self.screen, self.world.camera_x, self.world.camera_y)

        # Interface pêche
        self.fishing.draw(self.screen)
        # HUD
        self.hud.draw(self.screen)

        pygame.display.flip()


if __name__ == "__main__":
    game = Game()
    game.run()
    pygame.quit()