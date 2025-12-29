import pygame
import pytmx
from world import World
from player import Player
from systems.collisionManager import CollisionManager
from Enemy import Enemy
from hud import HUD
from fishing import FishingSystem
from hud import HUD
from campfire import Campfire  # Import de notre feu de camp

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
        
        # Ennemi
        self.enemy = Enemy(1700, 1700)
        self.world.add_enemy(self.enemy)
        
        # HUD
        self.hud = HUD(self.player.stats)

        # --- SYSTÈME DE PÊCHE ---
        self.fishing = FishingSystem(self.player)
        
        # Chargement automatique des zones de pêche depuis Tiled
        self.load_fishing_zones()

    def load_fishing_zones(self):
        """Charge les zones de pêche depuis l'objet 'map' dans Tiled
        UTILISE LA MÊME LOGIQUE QUE CollisionManager
        """
        print("🔍 Chargement des zones de pêche...")
        print("=" * 60)
        zones_found = 0

        # ✅ COPIE EXACTE DE LA LOGIQUE DU CollisionManager
        for layer in self.world.tmx_data.visible_layers:
            if isinstance(layer, pytmx.TiledObjectGroup):
                for obj in layer:
                    
                    # ✅ EXACTEMENT COMME CollisionManager
                    if (obj.name == "map" or obj.type == "map") and hasattr(obj, "points"):
                        print(f"  ✓ Objet 'map' trouvé : {len(obj.points)} points")
                        
                        # ✅ MÊME FORMAT : [(p[0], p[1]) for p in obj.points]
                        # MAIS on crée des rectangles autour de chaque point
                        for i, p in enumerate(obj.points):
                            x = p[0]
                            y = p[1]
                            
                            # Créer un rectangle de détection (30px de rayon)
                            fishing_rect = pygame.Rect(x - 30, y - 30, 60, 60)
                            self.fishing.add_water_zone(fishing_rect)
                            zones_found += 1
                            
                            # Debug : Afficher les 5 premiers points
                            if i < 5:
                                print(f"    Point {i}: ({x:6.1f}, {y:6.1f}) → Zone {fishing_rect}")
                        
                        # On s'arrête après avoir trouvé le polygone "map"
                        break

        print("=" * 60)
        print(f"✓ {zones_found} zones de pêche chargées")
        print()

        # SÉCURITÉ : Si aucune zone n'est trouvée
        if zones_found == 0:
            print("⚠️  ATTENTION : Aucune zone 'map' trouvée dans Tiled.")
            print("   Création d'une zone de test...")
            
            # Zone de test au spawn du joueur
            test_zone = pygame.Rect(1500, 1500, 300, 300)
            self.fishing.add_water_zone(test_zone)
            print(f"   ✓ Zone de test créée à (1500, 1500) - 300x300px")
            print()

        # --- HUD ---
        self.hud = HUD(self.player.stats)

        # --- Feu de camp ---
        # On lui passe le joueur pour accéder à l'inventaire
        self.campfire = Campfire(600, 400, self.player)

    def run(self):
        """Boucle principale du jeu"""
        while self.running:
            dt = self.clock.tick(60) / 1000  # delta time en secondes
            self.handle_events()
            self.update(dt)
            self.render()
    
    def get_delta_time(self):
        """Calcule le delta time (temps écoulé entre deux frames)"""
        return self.clock.tick(60) / 1000

    def handle_events(self):
        """Gestion des événements (clavier, souris, fermeture)"""
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
            
            # Input pour le système de pêche
            self.fishing.handle_input(event)

            # Inputs du joueur
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_LEFT:
                    self.player.left_pressed = True
                if event.key == pygame.K_RIGHT:
                    self.player.right_pressed = True
                if event.key == pygame.K_UP:
                    self.player.up_pressed = True
                if event.key == pygame.K_DOWN:
                    self.player.down_pressed = True
                
                # Touches de debug
                if event.key == pygame.K_h:
                    self.player.stats.take_damage(10)
                if event.key == pygame.K_j:
                    self.player.stats.use_energy(10)
                if event.key == pygame.K_k:
                    self.player.stats.add_wood(1)
                
                # Toggle debug des zones de pêche avec D
                if event.key == pygame.K_d:
                    self.fishing.debug_mode = not self.fishing.debug_mode
                    if self.fishing.debug_mode:
                        print("🐛 Mode debug ACTIVÉ - Appuie sur D pour désactiver")
                    else:
                        print("🐛 Mode debug DÉSACTIVÉ")

            if event.type == pygame.KEYUP:
                if event.key == pygame.K_LEFT:
                    self.player.left_pressed = False
                if event.key == pygame.K_RIGHT:
                    self.player.right_pressed = False
                if event.key == pygame.K_UP:
                    self.player.up_pressed = False
                if event.key == pygame.K_DOWN:
                    self.player.down_pressed = False

    def update(self, dt):
        """Met à jour la logique du jeu"""
        self.player.update(dt, self.collision_manager)
        self.enemy.update(dt, self.player, self.collision_manager)
        self.fishing.update(dt)
        self.hud.update()

    def render(self):
        """Affiche tous les éléments à l'écran"""
        self.world.update_camera(self.player.position.x, self.player.position.y)

        # --- Rendu de la carte et des sprites ---
        self.world.render(self.screen)
        
        # DEBUG : Dessiner les zones de pêche si activé (touche D)
        if self.fishing.debug_mode:
            self.fishing.draw_debug(self.screen, self.world.camera_x, self.world.camera_y)
        
        # Dessiner le système de pêche (indicateur "F" ou barre)
        self.fishing.draw(self.screen)
        
        # Dessiner le HUD
        self.hud.draw(self.screen)
        
        pygame.display.flip()

