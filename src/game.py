import pygame
from world import World
from player import Player
from systems.collisionManager import CollisionManager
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

        # --- HUD ---
        self.hud = HUD(self.player.stats)

        # --- Feu de camp ---
        # On lui passe le joueur pour accéder à l'inventaire
        self.campfire = Campfire(600, 400, self.player)

    def run(self):
        while self.running:
            dt = self.clock.tick(60) / 1000  # delta time en secondes
            self.handle_events()
            self.update(dt)
            self.render()

    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False

            if event.type == pygame.KEYDOWN:
                # --- Déplacements ---
                if event.key == pygame.K_LEFT: self.player.left_pressed = True
                if event.key == pygame.K_RIGHT: self.player.right_pressed = True
                if event.key == pygame.K_UP: self.player.up_pressed = True
                if event.key == pygame.K_DOWN: self.player.down_pressed = True

                # --- Commandes de test ---
                if event.key == pygame.K_h: self.player.stats.take_damage(10)
                if event.key == pygame.K_j: self.player.stats.use_energy(10)
                if event.key == pygame.K_k: self.player.stats.add_wood(1)

                # --- Allumer / éteindre le feu ---
                if event.key == pygame.K_f:
                    if self.campfire.feu_allume:
                        self.campfire.eteindre()
                    else:
                        self.campfire.allumer()

            if event.type == pygame.KEYUP:
                if event.key == pygame.K_LEFT: self.player.left_pressed = False
                if event.key == pygame.K_RIGHT: self.player.right_pressed = False
                if event.key == pygame.K_UP: self.player.up_pressed = False
                if event.key == pygame.K_DOWN: self.player.down_pressed = False

    def update(self, dt):
        # --- Mise à jour du joueur ---
        self.player.update(dt, self.collision_manager)

        # --- Mise à jour du feu ---
        self.campfire.update(dt)

        # --- Mise à jour du HUD ---
        self.hud.update()

    def render(self):
        # --- Mise à jour de la caméra ---
        self.world.update_camera(self.player.position.x, self.player.position.y)

        # --- Rendu de la carte et des sprites ---
        self.world.render(self.screen)

        # --- Dessin du feu ---
        self.campfire.draw(self.screen)

        # --- Dessin du HUD ---
        self.hud.draw(self.screen)

        # --- Actualisation de l'écran ---
        pygame.display.flip()