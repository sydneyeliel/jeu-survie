import pygame

class InventoryUI:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.slot_size = 64
        self.padding = 10
        # On initialise la font ici pour ne pas la recharger à chaque frame
        self.font = pygame.font.SysFont("Arial", 20, bold=True)
        
    def draw(self, screen, inventory_data):
        # Configuration des slots : (Clé dico, Nom affiché, Couleur rond)
        slots = [
            ("wood", "Bois", (139, 69, 19)),
            ("fish", "Fish", (0, 191, 255)),
            ("tool", "Outil", (169, 169, 169))
        ]
        
        current_x = self.x
        
        for key, label, color in slots:
            # Fond du slot
            rect = pygame.Rect(current_x, self.y, self.slot_size, self.slot_size)
            pygame.draw.rect(screen, (30, 30, 30, 180), rect, border_radius=8)
            pygame.draw.rect(screen, (200, 200, 200), rect, 2, border_radius=8)
            
            # Récupération valeur
            value = inventory_data.get(key, 0)
            
            # Affichage contenu
            if value:
                # Cas spécial outil (texte)
                if key == "tool" and value is not None:
                    txt = self.font.render(value[0], True, color)
                    screen.blit(txt, (current_x + 20, self.y + 20))
                
                # Cas quantité (nombre + rond couleur)
                elif isinstance(value, int) and value > 0:
                    txt = self.font.render(str(value), True, (255, 255, 255))
                    screen.blit(txt, (current_x + 35, self.y + 35))
                    pygame.draw.circle(screen, color, (current_x + 32, self.y + 32), 8)

            current_x += self.slot_size + self.padding