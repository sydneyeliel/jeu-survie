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


class Game:
    def __init__(self):
        # ===== WORLD & SYSTEMS =====
        self.world = World()

        # Managers
        self.item_manager = ItemManager(self.world)
        self.tree_manager = TreeManager(self.world)
        self.campfire_manager = CampfireManager()
        self.seed_manager = SeedManager(self.world)

        # Player
        self.player = Player(1600, 1600)
        self.world.add_player(self.player)

        # Enemy
        self.enemy = Enemy(1700, 1700, "assets/tilesets/porcupine.png")
        self.world.add_enemy(self.enemy)

        # Spawn initial
        self.tree_manager.spawn_trees_random(50)
        self.campfire_manager.spawn_campfires(self.world)

        # Systems
        self.fishing = FishingSystem(self.player)
        self.load_fishing_zones()
        self.tree_cutting = TreeCuttingSystem(self.player)

        # UI
        self.hud = HUD(self.player.stats)

    # --------------------------------------------------
    # FISHING ZONES
    # --------------------------------------------------

    def load_fishing_zones(self):
        for layer in self.world.tmx_data.visible_layers:
            if isinstance(layer, pytmx.TiledObjectGroup):
                for obj in layer:
                    if (obj.name == "map" or obj.type == "map") and hasattr(obj, "points"):
                        for p in obj.points:
                            x, y = p
                            rect = pygame.Rect(x - 30, y - 30, 60, 60)
                            self.fishing.add_water_zone(rect)

    # --------------------------------------------------
    # EVENTS
    # --------------------------------------------------

    def handle_events(self, events):
        """
        Retourne :
        - "pause" si ESC
        - "quit" si fermeture fenêtre
        - None sinon
        """
        for event in events:
            if event.type == pygame.QUIT:
                return "quit"

            # ===== PAUSE =====
            if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
                return "pause"

            # ===== FISHING =====
            self.fishing.handle_input(event)

            # ===== TREE CUTTING =====
            cut_result = self.tree_cutting.handle_input(event)
            if cut_result == "cut_tree":
                if self.tree_cutting.nearest_tree:
                    self.tree_manager.cut_tree(
                        self.tree_cutting.nearest_tree,
                        self.item_manager
                    )

            # ===== PLAYER INPUT =====
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_LEFT:
                    self.player.left_pressed = True
                if event.key == pygame.K_RIGHT:
                    self.player.right_pressed = True
                if event.key == pygame.K_UP:
                    self.player.up_pressed = True
                if event.key == pygame.K_DOWN:
                    self.player.down_pressed = True

                # Debug fishing
                if event.key == pygame.K_d:
                    if hasattr(self.fishing, "debug_mode"):
                        self.fishing.debug_mode = not self.fishing.debug_mode

                # Campfire
                if event.key == pygame.K_y:
                    self.campfire_manager.add_wood_to_campfire(self.player)

                if event.key == pygame.K_v:
                    self.campfire_manager.add_fish_to_campfire(self.player)

                # Seeds
                if event.key == pygame.K_s:
                    self.seed_manager.plant_seed(self.player, self.tree_manager)

            if event.type == pygame.KEYUP:
                if event.key == pygame.K_LEFT:
                    self.player.left_pressed = False
                if event.key == pygame.K_RIGHT:
                    self.player.right_pressed = False
                if event.key == pygame.K_UP:
                    self.player.up_pressed = False
                if event.key == pygame.K_DOWN:
                    self.player.down_pressed = False

        return None

    # --------------------------------------------------
    # UPDATE
    # --------------------------------------------------

    def update(self, dt):
        # Entities
        self.enemy.update(dt, self.player, self.world.collision_manager)
        self.player.update(
            dt,
            self.world.collision_manager,
            self.tree_manager.get_trees()
        )

        # Managers
        self.tree_manager.update(dt)
        self.seed_manager.update(dt, self.tree_manager)
        self.campfire_manager.update(dt, self.item_manager)

        # Camera & layers
        self.world.update_camera(
            self.player.position.x,
            self.player.position.y
        )

        self.world.update_sprite_layers(
            self.player,
            self.tree_manager,
            self.campfire_manager,
            self.item_manager,
            self.seed_manager
        )

        # Items pickup
        self.item_manager.update_items_collision(self.player)

        # Systems
        self.fishing.update(dt)
        self.tree_cutting.update(dt, self.tree_manager.get_trees())

        # UI
        self.hud.update()

    # --------------------------------------------------
    # RENDER
    # --------------------------------------------------

    def render(self, screen):
        self.world.render(screen)

        # Tree cutting UI
        self.tree_cutting.draw(screen)

        # Campfire UI
        nearby_campfire = self.campfire_manager.get_nearby_campfire(self.player)
        if nearby_campfire:
            nearby_campfire.draw_ui(screen, is_nearby=True)

        # Seed progress bars
        self.seed_manager.draw_progress_bars(
            screen,
            self.world.camera_x,
            self.world.camera_y
        )

        # Fishing debug
        if hasattr(self.fishing, "debug_mode") and self.fishing.debug_mode:
            if hasattr(self.fishing, "draw_debug"):
                self.fishing.draw_debug(
                    screen,
                    self.world.camera_x,
                    self.world.camera_y
                )

        # Fishing UI
        self.fishing.draw(screen)

        # HUD
        self.hud.draw(screen)

