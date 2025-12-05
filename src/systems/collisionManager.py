import pygame
import pytmx

class CollisionManager:
    """Gère les collisions du joueur :
       - Polygone 'map' (limite de la carte)
       - Rectangles de collision (arbres, rochers, etc.)
    """

    def __init__(self, tmx_data):
        self.map_polygon = None
        self.collision_rects = []
        self.load_collision_data(tmx_data)

    # ============================================================
    # CHARGEMENT DES COLLISIONS DEPUIS TILED
    # ============================================================

    def load_collision_data(self, tmx_data):
        """Charge :
           - le polygone de boundary 'map'
           - les rectangles de collision (tree_rect / collision_object)
        """

        for layer in tmx_data.visible_layers:
            if isinstance(layer, pytmx.TiledObjectGroup):
                for obj in layer:

                    # ---------- POLYGONE MAP ----------
                    if (obj.name == "map" or obj.type == "map") and hasattr(obj, "points"):
                        self.map_polygon = [(p[0], p[1]) for p in obj.points]
                        print(f"✓ Polygone MAP chargé : {len(self.map_polygon)} points")
                    
                    # ---------- COLLISION ARBRES / OBJETS ----------
                    if obj.name == "tree_rect" or obj.type == "collision_object":
                        rect = pygame.Rect(obj.x, obj.y, obj.width, obj.height)
                        self.collision_rects.append(rect)

        print(f"✓ {len(self.collision_rects)} objets de collision chargés")

    # ============================================================
    # DÉTECTION DE COLLISION
    # ============================================================

    def check_collision(self, rect):
        """Retourne True si le joueur :
           - sort du polygone 'map'
           - touche un obstacle rectangle
        """

        # ---------- COLLISION BOUNDARY POLYGONE ----------
        if self.map_polygon:
            corners = [
                (rect.left, rect.top),
                (rect.right, rect.top),
                (rect.left, rect.bottom),
                (rect.right, rect.bottom)
            ]

            for c in corners:
                if not self.point_in_polygon(c, self.map_polygon):
                    return True  # sortie de la map

        # ---------- COLLISION AVEC LES OBJETS ----------
        for r in self.collision_rects:
            if rect.colliderect(r):
                return True

        return False

    # ============================================================
    # POINT DANS POLYGONE (ray casting)
    # ============================================================

    def point_in_polygon(self, point, polygon):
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
