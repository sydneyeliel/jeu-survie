import pygame
from world import World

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
    
    def run(self):
        # Boucle principale
        while self.running:
            self.handle_events()
            self.update()
            self.render()
            self.clock.tick(60)  # 60 FPS
    
    def handle_events(self):
        # Gère les événements (fermeture, etc.)
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
    
    def update(self):
        # Pour l'instant rien, plus tard le player sera ici
        pass
    
    def render(self):
        # Dessine tout
        self.screen.fill((0, 0, 0))  # Fond noir
        self.world.render(self.screen)
        pygame.display.flip()