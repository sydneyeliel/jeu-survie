import pygame
import pytmx
from world import World
from player import Player
from hud import HUD
from fishing import FishingSystem
from treeCutting import TreeCuttingSystem
from enemy import Enemy
from systems.itemManager import ItemManager
from systems.treeManager import TreeManager
from systems.campfireManager import CampfireManager
from systems.seedManager import SeedManager
from systems.ecologyManager import EcologyManager

# Import de la classe Audio
from audio import Audio


class Game:
    def __init__(self, audio):
        self.audio = audio
        self.audio.play_music("coc.mp3", volume=0.5)
        pygame.init()
        pygame.mixer.init()  # initialisation audio
        self.screen = pygame.display.set_mode((1280, 720))
        pygame.display.set_caption("Island Survival - MVP")
        self.clock = pygame.time.Clock()
        self.running = True
        self.debug_mode = False

        # ===== AUDIO =====
        self.audio = Audio("sounds")  # dossier sounds
        self.audio.play_music("sounds/game_music.mp3")  # musique de fond du jeu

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
        self.tree_manager.spawn_trees_random(4)
        self.campfire_manager.spawn_campfires(self.world)

        # Systèmes
        self.fishing = FishingSystem(self.player)
        self.load_fishing_zones()
        
        self.tree_cutting = TreeCuttingSystem(self.player)

        # UI
        self.hud = HUD(self.player.stats, self.ecology_manager)
        
        # Font pour les prompts d'interaction
        self.interaction_font = pygame.font.SysFont("Arial", 20, bold=True)

    def load_fishing_zones(self):
        print(" Chargement des zones de pêche...")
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
            events = pygame.event.get()
            result = self.handle_events(events)
            
            if result == "quit":
                self.running = False
            elif result == "pause":
                print(" Pause demandée")
            
            self.update(dt)
            self.render(self.screen)

    def handle_events(self, events):
        for event in events:
            if event.type == pygame.QUIT:
                return "quit"

            if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
                return "pause"

            # Input pêche
            self.fishing.handle_input(event)
            
            # Input coupe d'arbres
            cut_result = self.tree_cutting.handle_input(event)
            if cut_result == "cut_tree":
                if self.tree_cutting.nearest_tree:
                    self.tree_manager.cut_tree(self.tree_cutting.nearest_tree, self.item_manager)

            if event.type == pygame.KEYDOWN:
                moved = False
                if event.key == pygame.K_LEFT:
                    self.player.left_pressed = True
                    moved = True
                if event.key == pygame.K_RIGHT:
                    self.player.right_pressed = True
                    moved = True
                if event.key == pygame.K_UP:
                    self.player.up_pressed = True
                    moved = True
                if event.key == pygame.K_DOWN:
                    self.player.down_pressed = True
                    moved = True
                
                # Jouer son pas si déplacement
                if moved:
                    self.audio.play_sfx("footstep")
                
                # Debug pêche
                if event.key == pygame.K_d:
                    self.debug_mode = not self.debug_mode
                    if hasattr(self.fishing, 'debug_mode'):
                        self.fishing.debug_mode = not self.fishing.debug_mode
                
                # Ajouter bois au feu avec Y
                if event.key == pygame.K_y:
                    self.campfire_manager.add_wood_to_campfire(self.player)
                    self.audio.play_sfx("fire")  # optionnel : son feu
                
                # Ajouter poisson au feu avec V
                if event.key == pygame.K_v:
                    self.campfire_manager.add_fish_to_campfire(self.player)
                    self.audio.play_sfx("fish_cooked")  # optionnel : son cuisson
                
                # Planter une graine avec S
                if event.key == pygame.K_s:
                    self.seed_manager.plant_seed(self.player, self.tree_manager)

                # Manger du poisson cuit avec E
                if event.key == pygame.K_e:
                    if self.player.stats.inventory['fish_cooked'] > 0:
                        old_health = self.player.stats.health
                        self.player.stats.inventory['fish_cooked'] -= 1
                        self.player.stats.health = min(self.player.stats.health + 20, self.player.stats.max_health)
                        health_gained = self.player.stats.health - old_health
                        print(f" Poisson cuit mangé ! +{health_gained:.0f} PV (PV: {self.player.stats.health:.0f}/{self.player.stats.max_health})")
                        self.audio.play_sfx("fish_cooked")  # optionnel : son manger
                    else:
                        print(" Pas de poisson cuit à manger !")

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
        
        # Caméra et layers
        self.world.update_camera(self.player.position.x, self.player.position.y)
        self.world.update_sprite_layers(
            self.player, 
            self.tree_manager, 
            self.campfire_manager, 
            self.item_manager,
            self.seed_manager
        )
        
        # Ramasser les items
        self.item_manager.update_items_collision(self.player)
        
        # Systèmes
        self.fishing.update(dt)
        self.tree_cutting.update(dt, self.tree_manager.get_trees())
        
        # UI
        self.hud.update()

    def draw_interaction_prompt(self, key, text, x, y):
        """Dessine un prompt d'interaction (carré + texte)"""
        # Carré avec la touche
        bg_rect = pygame.Rect(x, y, 40, 40)
        pygame.draw.rect(self.screen, (0, 0, 0), bg_rect, border_radius=5)
        pygame.draw.rect(self.screen, (255, 255, 255), bg_rect, 2)
        
        text_surf = self.interaction_font.render(key, True, (255, 255, 255))
        text_rect = text_surf.get_rect(center=bg_rect.center)
        self.screen.blit(text_surf, text_rect)
        
        # Texte d'info
        info_surf = self.interaction_font.render(text, True, (255, 255, 255))
        self.screen.blit(info_surf, (x + 50, y + 10))

    def render(self, screen):
        self.world.render(self.screen)

        #  Gestion des prompts d'interaction empilés
        prompt_y_offset = 20  # Position de départ
        prompt_spacing = 50   # Espacement entre chaque prompt
        
        #  Interface pêche
        if self.fishing.is_fishing:
            self.fishing.draw(self.screen)
            prompt_y_offset += 80
        elif self.fishing.is_near_water:
            self.draw_interaction_prompt("F", "Appuie sur F pour pecher", 20, prompt_y_offset)
            prompt_y_offset += prompt_spacing
        
        #  Interface coupe d'arbres (gère automatiquement prompt ou barre)
        if self.tree_cutting.is_near_tree or self.tree_cutting.is_cutting:
            self.tree_cutting.draw(self.screen, y_offset=prompt_y_offset)
            if self.tree_cutting.is_cutting:
                prompt_y_offset += 80
            else:
                prompt_y_offset += 50
        
        # Interface feu de camp
        nearby_campfire = self.campfire_manager.get_nearby_campfire(self.player)
        if nearby_campfire:
            nearby_campfire.draw_ui(self.screen, is_nearby=True)
        
        # Debug pêche
        if hasattr(self.fishing, 'debug_mode') and self.fishing.debug_mode:
            if hasattr(self.fishing, 'draw_debug'):
                self.fishing.draw_debug(self.screen, self.world.camera_x, self.world.camera_y)
        
        # Barres de progression des graines
        self.seed_manager.draw_progress_bars(self.screen)
        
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
