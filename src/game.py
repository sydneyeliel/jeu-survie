import pygame
from world import World
from entities.player import Player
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

        # Instancie le jour
        self.player = Player(1600, 1600)

        # Ajoute le joueur au groupe pyscroll
        self.world.add_player(self.player)

    def run(self):
        # Boucle principale
        while self.running:
            dt = self.get_delta_time()
            self.handle_events()
            self.update(dt)
            self.render()
    
    def get_delta_time(self):
        return self.clock.tick(0) / 1000  # Pas de limite FPS, dt en secondes
    

    def handle_events(self):
        # Gère les événements (fermeture, etc.) // plus tard faudra créer un systeme qui gère tous les events du jeu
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
        self.player.update(dt) # met à jour le joueur

    
    def render(self):
        # Met à jour la caméra AVANT de dessiner
        self.world.update_camera(self.player.position.x, self.player.position.y)
        # Dessine tout
        self.world.render(self.screen)
        pygame.display.flip()












        class SurvivalSystem {
        -int health
        +__init__()
        +update(float dt) // tu le feras plus tard
        +eat(int value)
        +take_damage(int amount)
        +is_dead() bool
    }