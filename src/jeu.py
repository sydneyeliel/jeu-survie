# Jeu survie sur une ile

import pygame
import pytmx
import pyscroll

class Jeu:  
    def __init__(self):
        # Fenêtre du jeu
        self.screen = pygame.display.set_mode((1080, 720))
        pygame.display.set_caption("Survie sur une île")

        # Chargement de l'image de fond
        self.background = pygame.image.load() 

    def run(self):
        # Maintenir la fenêtre ouverte
        running = True
        while running:
            # Afficher le fond
            self.screen.blit(self.background, (0, 0))
            pygame.display.flip()

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False

        pygame.quit()
