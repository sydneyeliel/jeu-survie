import pygame
import pytmx
import random
import math
from core.world import World
from entities.player import Player
from ui.hud import HUD
from systems.fishingSystem import FishingSystem
from systems.treeCuttingSystem import TreeCuttingSystem
from entities.enemy import Enemy
from managers.itemManager import ItemManager
from managers.treeManager import TreeManager
from managers.campfireManager import CampfireManager
from managers.seedManager import SeedManager
from managers.ecologyManager import EcologyManager


class Game:
    def __init__(self, audio):
        # Init pygame
        pygame.init()
        pygame.mixer.init()

        # Fenêtre
        self.screen = pygame.display.set_mode((1280, 720))
        pygame.display.set_caption("Island Survival - MVP")
        self.clock = pygame.time.Clock()
        self.running = True

        # Audio
        self.audio = audio
        self.audio.play_music("coc.mp3", volume=0.5)

        # Monde
        self.world = World()

        # Managers
        self.item_manager = ItemManager(self.world)
        self.tree_manager = TreeManager(self.world)
        self.campfire_manager = CampfireManager()
        self.seed_manager = SeedManager(self.world)
        self.ecology_manager = EcologyManager()

        # Joueur
        self.player = Player(1600, 1600)
        self.world.add_player(self.player)

        # Ennemis
        self.enemies = pygame.sprite.Group()
        enemy_positions = self.generate_enemy_positions(
            self.player.position.x,
            self.player.position.y,
            count=4,
            min_dist_player=250,
            min_dist_enemy=150,
            max_dist=400
        )
        for x, y in enemy_positions:
            enemy = Enemy(x, y, "assets/tilesets/porcupine.png")
            self.enemies.add(enemy)
            self.world.add_enemy(enemy)

        # Spawn initial
        self.tree_manager.spawn_trees_random(4)
        self.campfire_manager.spawn_campfires(self.world)

        # Systèmes
        self.fishing = FishingSystem(self.player)
        self.load_fishing_zones()
        self.tree_cutting = TreeCuttingSystem(self.player)

        # UI
        self.hud = HUD(self.player.stats, self.ecology_manager)
        self.interaction_font = pygame.font.SysFont("Arial", 20, bold=True)

    # Génère des positions d’ennemis autour du joueur
    def generate_enemy_positions(self, player_x, player_y, count=4, min_dist_player=250, min_dist_enemy=150, max_dist=400):
        positions = []
        attempts = 0

        while len(positions) < count and attempts < 500:
            angle = random.uniform(0, 2 * math.pi)
            radius = random.uniform(min_dist_player, max_dist)
            x = player_x + radius * math.cos(angle)
            y = player_y + radius * math.sin(angle)

            # Vérifie la distance avec les autres ennemis
            if all(math.hypot(x - ex, y - ey) >= min_dist_enemy for ex, ey in positions):
                positions.append((x, y))

            attempts += 1

        return positions

    # Charge les zones de pêche depuis la map
    def load_fishing_zones(self):
        for layer in self.world.tmx_data.visible_layers:
            if isinstance(layer, pytmx.TiledObjectGroup):
                for obj in layer:
                    if (obj.name == "map" or obj.type == "map") and hasattr(obj, "points"):
                        for p in obj.points:
                            x, y = p
                            fishing_rect = pygame.Rect(x - 30, y - 30, 60, 60)
                            self.fishing.add_water_zone(fishing_rect)

    # Boucle principale
    def run(self):
        while self.running:
            dt = self.clock.tick(60) / 1000
            events = pygame.event.get()

            result = self.handle_events(events)
            if result == "quit":
                self.running = False

            self.update(dt)
            self.render(self.screen)

    # Gestion des inputs
    def handle_events(self, events):
        for event in events:

            # Quitter
            if event.type == pygame.QUIT:
                return "quit"

            # Pêche
            self.fishing.handle_input(event)

            # Coupe d’arbres
            cut_result = self.tree_cutting.handle_input(event)
            if cut_result == "cut_tree" and self.tree_cutting.nearest_tree:
                self.tree_manager.cut_tree(self.tree_cutting.nearest_tree, self.item_manager)

            # Déplacements
            if event.type == pygame.KEYDOWN:
                moved = False
                if event.key == pygame.K_LEFT: self.player.left_pressed = True; moved = True
                if event.key == pygame.K_RIGHT: self.player.right_pressed = True; moved = True
                if event.key == pygame.K_UP: self.player.up_pressed = True; moved = True
                if event.key == pygame.K_DOWN: self.player.down_pressed = True; moved = True
                if moved:
                    self.audio.play_sfx("footstep")

                # Feu de camp
                if event.key == pygame.K_y:
                    self.campfire_manager.add_wood_to_campfire(self.player)
                    self.audio.play_sfx("fire")

                if event.key == pygame.K_v:
                    self.campfire_manager.add_fish_to_campfire(self.player)
                    self.audio.play_sfx("fish_cooked")

                # Planter une graine
                if event.key == pygame.K_s:
                    self.seed_manager.plant_seed(self.player, self.tree_manager)

                # Manger poisson cuit
                if event.key == pygame.K_e:
                    if self.player.stats.inventory['fish_cooked'] > 0:
                        self.player.stats.inventory['fish_cooked'] -= 1
                        self.player.stats.health = min(self.player.stats.health + 20, self.player.stats.max_health)
                        self.audio.play_sfx("fish_cooked")

            # Relâcher touches
            if event.type == pygame.KEYUP:
                if event.key == pygame.K_LEFT: self.player.left_pressed = False
                if event.key == pygame.K_RIGHT: self.player.right_pressed = False
                if event.key == pygame.K_UP: self.player.up_pressed = False
                if event.key == pygame.K_DOWN: self.player.down_pressed = False

    # Update logique du jeu
    def update(self, dt):
        # Ennemis
        for enemy in self.enemies:
            enemy.update(dt, self.player, self.world.collision_manager)

        # Joueur
        self.player.update(dt, self.world.collision_manager, self.tree_manager.get_trees())

        # Managers
        self.tree_manager.update(dt)
        self.campfire_manager.update(dt, self.item_manager)
        self.seed_manager.update(dt, self.tree_manager)
        self.ecology_manager.update(self.tree_manager, self.player.stats)

        # Caméra
        self.world.update_camera(self.player.position.x, self.player.position.y)

        # Layers
        self.world.update_sprite_layers(
            self.player,
            self.tree_manager,
            self.campfire_manager,
            self.item_manager,
            self.seed_manager
        )

        # Items
        self.item_manager.update_items_collision(self.player)

        # Systèmes
        self.fishing.update(dt)
        self.tree_cutting.update(dt, self.tree_manager.get_trees())

        # HUD
        self.hud.update()

    # Affiche une petite fenêtre d’interaction
    def draw_interaction_prompt(self, key, text, x, y):
        bg_rect = pygame.Rect(x, y, 40, 40)
        pygame.draw.rect(self.screen, (0, 0, 0), bg_rect, border_radius=5)
        pygame.draw.rect(self.screen, (255, 255, 255), bg_rect, 2)

        text_surf = self.interaction_font.render(key, True, (255, 255, 255))
        text_rect = text_surf.get_rect(center=bg_rect.center)
        self.screen.blit(text_surf, text_rect)

        info_surf = self.interaction_font.render(text, True, (255, 255, 255))
        self.screen.blit(info_surf, (x + 50, y + 10))

    # Rendu visuel
    def render(self, screen):
        # Monde
        self.world.render(self.screen)

        prompt_y_offset = 20
        prompt_spacing = 50

        # Pêche
        if self.fishing.is_fishing:
            self.fishing.draw(self.screen)
            prompt_y_offset += 80
        elif self.fishing.is_near_water:
            self.draw_interaction_prompt("F", "Appuie sur F pour pecher", 20, prompt_y_offset)
            prompt_y_offset += prompt_spacing

        # Coupe d’arbres
        if self.tree_cutting.is_near_tree or self.tree_cutting.is_cutting:
            self.tree_cutting.draw(self.screen, y_offset=prompt_y_offset)
            prompt_y_offset += 80 if self.tree_cutting.is_cutting else 50

        # Feu de camp
        nearby_campfire = self.campfire_manager.get_nearby_campfire(self.player)
        if nearby_campfire:
            nearby_campfire.draw_ui(self.screen, is_nearby=True)

        # Graines
        self.seed_manager.draw_progress_bars(self.screen)

        # HUD
        self.hud.draw(self.screen)

        # Ennemis
        for enemy in self.enemies:
            self.screen.blit(enemy.image, enemy.rect)
            enemy.draw_health_bar(self.screen)

        pygame.display.flip()
