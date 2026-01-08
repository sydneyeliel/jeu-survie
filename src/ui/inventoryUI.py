import pygame
import os

class InventoryUI:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.slot_size = 64
        self.padding = 0
        self.font = pygame.font.SysFont("Arial", 20, bold=True)

        base_dir = os.path.dirname(os.path.dirname(os.path.dirname(__file__)))
        self.icons = {
            "wood": pygame.transform.scale(pygame.image.load(os.path.join(base_dir, "assets", "tilesets", "wood.png")).convert_alpha(), (40, 40)),
            "fish": pygame.transform.scale(pygame.image.load(os.path.join(base_dir, "assets", "tilesets", "fish.png")).convert_alpha(), (40, 40)),
            "fish_cooked": pygame.transform.scale(pygame.image.load(os.path.join(base_dir, "assets", "tilesets", "fish_cooked.png")).convert_alpha(), (40, 40)),
            "seed": pygame.transform.scale(pygame.image.load(os.path.join(base_dir, "assets", "tilesets", "seed.png")).convert_alpha(), (40, 40))
        }

        self.slot_bg_color = (45, 55, 65)
        self.slot_border_color = (180, 190, 200)

    def draw(self, screen, inventory_data):
        slots = [
            ("wood", "Bois"),
            ("fish", "Poisson"),
            ("fish_cooked", "Poisson Cuit"),
            ("seed", "Graines")
        ]
        current_x = self.x -30
        for key, label in slots:
            rect = pygame.Rect(current_x, self.y, self.slot_size, self.slot_size)
            pygame.draw.rect(screen, self.slot_bg_color, rect, border_radius=8)
            pygame.draw.rect(screen, self.slot_border_color, rect, 2, border_radius=8)

            icon = self.icons[key]
            icon_rect = icon.get_rect(center=(current_x + self.slot_size//2, self.y + self.slot_size//2))
            screen.blit(icon, icon_rect)

            txt = self.font.render(str(inventory_data.get(key, 0)), True, (255, 255, 255))
            screen.blit(txt, (current_x + 42, self.y + 42))
            current_x += self.slot_size + self.padding