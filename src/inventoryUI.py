import pygame

class InventoryUI:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.slot_size = 64
        self.padding = 10
        # On initialise la font ici
        self.font = pygame.font.SysFont("Arial", 20, bold=True)
        
        # --- NOUVEAU : Chargement et préparation des images ---
        self.item_images = self._load_and_scale_images()
        
    def _load_and_scale_images(self):
        # Définition de la taille souhaitée pour l'icône (ici un peu plus petit que le slot)
        icon_size = (48, 48) 
        
        images = {}
        try:
            # Charger et redimensionner l'icône du poisson
            img_fish = pygame.image.load("assets/tilesets/fish.png").convert_alpha()
            images["fish"] = pygame.transform.scale(img_fish, icon_size)
            
            # Charger et redimensionner l'icône des graines
            img_seed = pygame.image.load("assets/tilesets/seed.png").convert_alpha()
            images["seed"] = pygame.transform.scale(img_seed, icon_size)
            
            # Charger et redimensionner l'icône du bois
            img_wood = pygame.image.load("assets/tilesets/wood.png").convert_alpha()
            images["wood"] = pygame.transform.scale(img_wood, icon_size)
            
            # Icône générique pour l'outil (si vous n'avez qu'une seule icône d'outil)
            # img_tool = pygame.image.load("assets/images/tool_icon.png").convert_alpha()
            # images["tool"] = pygame.transform.scale(img_tool, icon_size)

        except pygame.error as e:
            print(f"Erreur de chargement d'image pour l'inventaire : {e}")
            # Mettre des images de secours ou laisser vide si l'image manque
            pass 
        return images
        
    def draw(self, screen, inventory_data):
        # Configuration des slots : (Clé dico, Nom affiché, Couleur rond - la couleur ne sert plus pour le rond)
        slots = [
            ("wood", "Bois", (139, 69, 19)),
            ("fish", "Fish", (255, 0, 0)),
            ("tool", "Outil", (169, 169, 169))
        ]
        
        current_x = self.x
        
        for key, label, color in slots:
            # Fond du slot
            rect = pygame.Rect(current_x, self.y, self.slot_size, self.slot_size)
            # Fond légèrement transparent (si vous utilisez le 4ème paramètre d'un tuple couleur)
            pygame.draw.rect(screen, (30, 30, 30), rect, border_radius=8) 
            pygame.draw.rect(screen, (200, 200, 200), rect, 2, border_radius=8)
            
            # Récupération valeur
            value = inventory_data.get(key, 0)
            
            # Affichage contenu
            if value:
                
                # Cas spécial outil (texte)
                if key == "tool" and value is not None:
                    # Ici, si vous avez une icône d'outil, utilisez self.item_images["tool"]
                    txt = self.font.render(value[0], True, (255, 255, 255)) # Couleur blanche pour le texte
                    
                    # Centrer le texte pour l'outil
                    txt_rect = txt.get_rect(center=(current_x + self.slot_size // 2, self.y + self.slot_size // 2))
                    screen.blit(txt, txt_rect)
                    
                # Cas quantité (nombre + image)
                elif isinstance(value, int) and value > 0:
                    
                    # 1. Afficher l'image
                    if key in self.item_images:
                        image_to_draw = self.item_images[key]
                        
                        # Centrer l'icône dans le slot
                        image_rect = image_to_draw.get_rect(center=(current_x + self.slot_size // 2, self.y + self.slot_size // 2))
                        screen.blit(image_to_draw, image_rect)
                    
                    # 2. Affichage de la quantité (en bas à droite)
                    txt = self.font.render(str(value), True, (255, 255, 255))
                    
                    # Positionner la quantité en bas à droite du slot (avec un petit décalage)
                    pos_x_quantity = current_x + self.slot_size - txt.get_width() - 3
                    pos_y_quantity = self.y + self.slot_size - txt.get_height() - 3
                    
                    screen.blit(txt, (pos_x_quantity, pos_y_quantity))

            current_x += self.slot_size + self.padding