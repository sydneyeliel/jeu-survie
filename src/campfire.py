import pygame

class Campfire:
    """
    Classe pour gérer le feu de camp dans le jeu.
    Permet de l'allumer, l'éteindre, et consommer du bois automatiquement.
    """

    def __init__(self, x, y, player):
        # Position du feu dans le monde
        self.position = pygame.Vector2(x, y)

        # Référence au joueur pour accéder à son inventaire (bois)
        self.player = player

        # État du feu (allumé ou éteint)
        self.feu_allume = False

        # Timer pour la consommation automatique du bois
        self.timer = 0  

        # Image du feu (simple carré orange pour l'exemple)
        self.image_feu = pygame.Surface((64, 64))
        self.image_feu.fill((255, 100, 0))  # orange

        # Rectangle de collision / position pour le rendu
        self.rect = self.image_feu.get_rect(center=(x, y))

    def allumer(self):
        """
        Allume le feu si le joueur a au moins 1 bois.
        Consomme 1 bois immédiatement.
        """
        if self.player.stats.inventory["wood"] > 0 and not self.feu_allume:
            self.feu_allume = True
            self.player.stats.inventory["wood"] -= 1  # consommation à l'allumage
            print("Feu allumé ! Bois restant :", self.player.stats.inventory["wood"])
        elif self.player.stats.inventory["wood"] <= 0:
            print("Pas assez de bois pour allumer le feu.")

    def eteindre(self):
        """
        Éteint le feu manuellement.
        """
        if self.feu_allume:
            self.feu_allume = False
            print("Feu éteint !")

    def update(self, dt):
        """
        Appelée à chaque tick du jeu.
        Gère la consommation automatique du bois si le feu est allumé.
        dt : temps écoulé depuis le dernier tick (en secondes)
        """
        if self.feu_allume:
            self.timer += dt  # incrémente le timer
            # Toutes les 5 secondes, consomme 1 bois
            if self.timer >= 5:
                if self.player.stats.inventory["wood"] > 0:
                    self.player.stats.inventory["wood"] -= 1
                    print("Le feu brûle... Bois restant :", self.player.stats.inventory["wood"])
                else:
                    # Plus de bois → feu s'éteint automatiquement
                    self.feu_allume = False
                    print("Le feu s'est éteint par manque de bois !")
                self.timer = 0  # reset du timer

    def draw(self, screen):
        """
        Dessine le feu sur l'écran si il est allumé.
        """
        if self.feu_allume:
            screen.blit(self.image_feu, self.rect)
