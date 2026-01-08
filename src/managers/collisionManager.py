import pygame
import pytmx

class CollisionManager:
    """Gère les collisions :
       - Polygone de la map
       - Objets solides
       - Feux de camp
       - Zones spéciales (plantation / interdite)
    """

    def __init__(self, tmx_data):
        self.map_polygon = None
        self.collision_rects = []
        self.fire_rects = []
        self.tree_zone_polygon = None
        self.campfire_zone_polygon = None
        self.load_collision_data(tmx_data)

    # ============================
    # CHARGEMENT DES DONNÉES
    # ============================

    def load_collision_data(self, tmx_data):
        """Charge les polygones et rectangles depuis Tiled"""

        for layer in tmx_data.visible_layers:
            if isinstance(layer, pytmx.TiledObjectGroup):
                for obj in layer:

                    # Polygone de la map
                    if (obj.name == "map" or obj.type == "map") and hasattr(obj, "points"):
                        self.map_polygon = [(p[0], p[1]) for p in obj.points]

                    # Zone de plantation
                    if (obj.name == "tree_zone" or obj.type == "tree_zone") and hasattr(obj, "points"):
                        self.tree_zone_polygon = [(p[0], p[1]) for p in obj.points]

                    # Zone interdite autour des feux
                    if (obj.name == "campfire_zone" or obj.type == "campfire_zone") and hasattr(obj, "points"):
                        self.campfire_zone_polygon = [(p[0], p[1]) for p in obj.points]

                    # Objets solides
                    if obj.name == "tree_rect" or obj.type == "collision_object":
                        rect = pygame.Rect(obj.x, obj.y, obj.width, obj.height)
                        self.collision_rects.append(rect)

                    # Feux de camp
                    if layer.name == "camp_fire" and (obj.name == "fire_rect" or obj.type == "collision_object"):
                        rect = pygame.Rect(obj.x, obj.y, obj.width, obj.height)
                        self.fire_rects.append(rect)

    # ============================
    # COLLISIONS
    # ============================

    def check_collision(self, rect):
        """Retourne True si collision avec :
           - bord de map
           - objets
           - feux de camp
        """

        # Bord de map
        if self.map_polygon:
            corners = [
                (rect.left, rect.top),
                (rect.right, rect.top),
                (rect.left, rect.bottom),
                (rect.right, rect.bottom)
            ]
            for c in corners:
                if not self.point_in_polygon(c, self.map_polygon):
                    return True

        # Objets
        for r in self.collision_rects:
            if rect.colliderect(r):
                return True

        # Feux de camp
        for r in self.fire_rects:
            if rect.colliderect(r):
                return True

        return False

    def check_fire_collision(self, rect):
        """Collision avec un feu de camp"""
        for r in self.fire_rects:
            if rect.colliderect(r):
                return True
        return False

    # ============================
    # POINT DANS POLYGONE
    # ============================

    def point_in_polygon(self, point, polygon):
        """Test simple pour savoir si un point est dans un polygone"""
        x, y = point
        inside = False

        p1x, p1y = polygon[0]
        n = len(polygon)

        for i in range(1, n + 1):
            p2x, p2y = polygon[i % n]

            if y > min(p1y, p2y):
                if y <= max(p1y, p2y):
                    if x <= max(p1x, p2x):
                        if p1y != p2y:
                            xinters = (y - p1y) * (p2x - p1x) / (p2y - p1y) + p1x
                        if p1x == p2x or x <= xinters:
                            inside = not inside

            p1x, p1y = p2x, p2y

        return inside
