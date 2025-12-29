import pygame
import pytmx
from fishing import FishingSystem
from world import World
from player import Player
from systems.collisionManager import CollisionManager
from Enemy import Enemy  # Import de la classe Enemy
from hud import HUD
from campfire import Campfire  # Import du feu de camp

class Game:
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((1280, 720))
        pygame.display.set_caption("Island Survival - MVP")
        self.clock = pygame.time.Clock()
        self.running = True

        # --- Monde & joueur ---
        self.world = World()
        self.player = Player(1600, 1600)
        self.world.add_player(self.player)
        self.collision_manager = CollisionManager(self.world.tmx_data)

        # --- Ennemi ---
        # Placement proche du joueur pour le voir immédiatement
        self.enemy = Enemy(1700, 1700, "assets/tilesets/porcupine.png")
        self.world.add_enemy(self.enemy)

        # --- HUD ---
        self.hud = HUD(self.player.stats)

        # --- Système de pêche ---
        self.fishing = FishingSystem(self.player)
        # Chargement automatique des zones de pêche depuis Tiled
        self.load_fishing_zones()

        # --- Feu de camp ---
        self.campfire = Campfire(600, 400, self.player)

    def load_fishing_zones(self):
        """Charge les zones de pêche depuis l'objet 'map' dans Tiled"""
        print("🔍 Chargement des zones de pêche...")
        print("=" * 60)
        zones_found = 0

        for layer in self.world.tmx_data.visible_layers:
            if isinstance(layer, pytmx.TiledObjectGroup):
                for obj in layer:
                    if (obj.name == "map" or obj.type == "map") and hasattr(obj, "points"):
                        print(f"  ✓ Objet 'map' trouvé : {len(obj.points)} points")
                        for i, p in enumerate(obj.points):
                            x, y = p
                            # Créer un rectangle de détection (30px de rayon)
                            fishing_rect = pygame.Rect(x - 30, y - 30, 60, 60)
                            self.fishing.add_water_zone(fishing_rect)
                            zones_found += 1
                            if i < 5:  # debug
                                print(f"    Point {i}: ({x:6.1f}, {y:6.1f}) → Zone {fishing_rect}")
                        break  # On s'arrête après avoir trouvé le polygone "map"

        print("=" * 60)
        print(f"✓ {zones_found} zones de pêche chargées")
        if zones_found == 0:
            print("⚠️  ATTENTION : Aucune zone 'map' trouvée dans Tiled.")
            print("   Création d'une zone de test...")
            test_zone = pygame.Rect(1500, 1500, 300, 300)
            self.fishing.add_water_zone(test_zone)
            print(f"   ✓ Zone de test créée à (1500, 1500) - 300x300px")
        print()

    def run(self):
        """Boucle principale du jeu"""
        while self.running:
            dt = self.clock.tick(60) / 1000  # Delta time en secondes
            self.handle_events()
            self.update(dt)
            self.render()

    def handle_events(self):
        """Gestion des événements (clavier, souris, fermeture)"""
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False

            # Input pour le système de pêche
            self.fishing.handle_input(event)

            # Inputs du joueur
            if event.type in [pygame.KEYDOWN, pygame.KEYUP]:
                is_pressed = event.type == pygame.KEYDOWN
                if event.key == pygame.K_LEFT:
                    self.player.left_pressed = is_pressed
                if event.key == pygame.K_RIGHT:
                    self.player.right_pressed = is_pressed
                if event.key == pygame.K_UP:
                    self.player.up_pressed = is_pressed
                if event.key == pygame.K_DOWN:
                    self.player.down_pressed = is_pressed

                # Touches de debug (uniquement au KEYDOWN)
                if is_pressed:
                    if event.key == pygame.K_h:
                        self.player.stats.take_damage(10)
                    if event.key == pygame.K_j:
                        self.player.stats.use_energy(10)
                    if event.key == pygame.K_k:
                        self.player.stats.add_wood(1)
                    if event.key == pygame.K_d:
                        self.fishing.debug_mode = not self.fishing.debug_mode
                        status = "ACTIVÉ" if self.fishing.debug_mode else "DÉSACTIVÉ"
                        print(f"🐛 Mode debug {status} - Appuie sur D pour changer")

    def update(self, dt):
        """Met à jour la logique du jeu"""
        self.player.update(dt, self.collision_manager)
        self.enemy.update(dt, self.player, self.collision_manager)
        self.fishing.update(dt)
        self.hud.update()

    def render(self):
        """Affiche tous les éléments à l'écran"""
        self.world.update_camera(self.player.position.x, self.player.position.y)
        self.world.render(self.screen)

        # DEBUG : Dessiner les zones de pêche si activé
        if self.fishing.debug_mode:
            self.fishing.draw_debug(self.screen, self.world.camera_x, self.world.camera_y)

        # Dessiner le système de pêche (indicateur "F" ou barre)
        self.fishing.draw(self.screen)

        # Dessiner le HUD
        self.hud.draw(self.screen)

        pygame.display.flip()
