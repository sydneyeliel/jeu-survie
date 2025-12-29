import pygame
from world import World
from player import Player
from systems.collisionManager import CollisionManager
from Enemy import Enemy  # <--- 1. NOUVEAU : On importe la classe Enemy
# --- 1. IMPORT DU HUD ---
from hud import HUD

class Game:
    def __init__(self):
        self.screen = pygame.display.set_mode((1280, 720))
        pygame.display.set_caption("Island Survival - MVP")
        self.clock = pygame.time.Clock()
        self.running = True
        
        # Monde & Joueur
        self.world = World()
        self.player = Player(1600, 1600)
        self.world.add_player(self.player)
        self.collision_manager = CollisionManager(self.world.tmx_data)
        # --- 2. CRÉATION DE L'ENNEMI ---
        # On le place un peu à côté du joueur (1600, 1600) pour le voir direct
        self.enemy = Enemy(
    1700,
    1700,
    "assets/tilesets/porcupine.png"   # ← chemin vers spritesheet
)
 # <--- NOUVEAU
        # Ajout au monde (grâce à la nouvelle fonction)
        self.world.add_enemy(self.enemy)
        # --- 2. INITIALISATION DU HUD ---
        # On le crée ici et on lui donne les stats du joueur
        self.hud = HUD(self.player.stats)

    def run(self):
        while self.running:
            dt = self.get_delta_time()
            self.handle_events()
            self.update(dt)
            self.render()
    
    def get_delta_time(self):
        return self.clock.tick(60) / 1000

    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
            
            if event.type == pygame.KEYDOWN:
                # Mouvements
                if event.key == pygame.K_LEFT: self.player.left_pressed = True
                if event.key == pygame.K_RIGHT: self.player.right_pressed = True
                if event.key == pygame.K_UP: self.player.up_pressed = True
                if event.key == pygame.K_DOWN: self.player.down_pressed = True
                
                # --- COMMANDES DE TEST (H, J, K) ---
                if event.key == pygame.K_h: # H = Mal
                    self.player.stats.take_damage(10)
                if event.key == pygame.K_j: # J = Fatigue
                    self.player.stats.use_energy(10)
                if event.key == pygame.K_k: # K = Bois
                    self.player.stats.add_wood(1)

            if event.type == pygame.KEYUP:
                if event.key == pygame.K_LEFT: self.player.left_pressed = False
                if event.key == pygame.K_RIGHT: self.player.right_pressed = False
                if event.key == pygame.K_UP: self.player.up_pressed = False
                if event.key == pygame.K_DOWN: self.player.down_pressed = False

    def update(self, dt):
        self.player.update(dt, self.collision_manager)
        self.enemy.update(dt, self.player, self.collision_manager) # <--- NOUVEAU
        # --- 3. MISE A JOUR DU HUD ---
        self.hud.update()

    def render(self):
        self.world.update_camera(self.player.position.x, self.player.position.y)
        self.world.render(self.screen)
        
        # --- 4. DESSIN DU HUD (EN DERNIER) ---
        self.hud.draw(self.screen)
        
        pygame.display.flip()