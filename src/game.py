import pygame
from world import World
from player import Player
from systems.collisionManager import CollisionManager
class Game:
    def __init__(self):
        # Crée la fenêtre
        self.screen = pygame.display.set_mode((1280, 720))
        pygame.display.set_caption("Island Survival - MVP")
        
        # Clock pour gérer les FPS
        self.clock = pygame.time.Clock()
        
        # Variable de boucle
        self.running = True
        
        # Charge le monde
        self.world = World()

        # Instancie le joueur
        self.player = Player(1600, 1600)

        # Ajoute le joueur au groupe pyscroll
        self.world.add_player(self.player)

        # ===== Initialise le collision manager =====
        self.collision_manager = CollisionManager(self.world.tmx_data)

    def run(self):
        # Boucle principale
        while self.running:
            dt = self.get_delta_time()
            self.handle_events()
            self.update(dt)
            self.render()
    
    def get_delta_time(self):
        return self.clock.tick(60) / 1000  # 60 FPS, dt en secondes
    

    def handle_events(self):
        # Gère les événements (fermeture, etc.)
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_LEFT:
                    self.player.left_pressed = True
                if event.key == pygame.K_RIGHT:
                    self.player.right_pressed = True
                if event.key == pygame.K_UP:
                    self.player.up_pressed = True
                if event.key == pygame.K_DOWN:
                    self.player.down_pressed = True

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
        # Met à jour le joueur en passant le collision_manager
        self.player.update(dt, self.collision_manager)

    
    def render(self):
        # Met à jour la caméra AVANT de dessiner
        self.world.update_camera(self.player.position.x, self.player.position.y)
        
        # Dessine tout
        self.world.render(self.screen)
        
        pygame.display.flip()