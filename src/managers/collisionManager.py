import pygame
import pytmx

class CollisionManager:
    """Gère les collisions du joueur :
       - Polygone 'map' (limite de la carte)
       - Rectangles de collision (arbres, rochers, etc.)
       - Feux de camp (camp_fire)
       - Zone de plantation des arbres (tree_zone)
       - Zone interdite pour arbres (campfire_zone)
    """

    def __init__(self, tmx_data):
        self.map_polygon = None
        self.collision_rects = []  # Objets génériques
        self.fire_rects = []       # Feux de camp
        self.tree_zone_polygon = None  # Zone de plantation
        self.campfire_zone_polygon = None  # Zone interdite
        self.load_collision_data(tmx_data)

    # ============================================================
    # CHARGEMENT DES COLLISIONS DEPUIS TILED
    # ============================================================

    def load_collision_data(self, tmx_data):
        """Charge :
           - le polygone de boundary 'map'
           - les rectangles de collision (tree_rect / collision_object)
           - les feux de camp (fire_rect / collision_object dans layer 'camp_fire')
           - la zone de plantation des arbres (tree_zone)
           - la zone interdite pour arbres (campfire_zone)
        """

        for layer in tmx_data.visible_layers:
            if isinstance(layer, pytmx.TiledObjectGroup):
                for obj in layer:

                    # ---------- POLYGONE MAP ----------
                    if (obj.name == "map" or obj.type == "map") and hasattr(obj, "points"):
                        self.map_polygon = [(p[0], p[1]) for p in obj.points]
                        print(f"✓ Polygone MAP chargé : {len(self.map_polygon)} points")
                    
                    # ---------- ZONE DE PLANTATION ARBRES ----------
                    if (obj.name == "tree_zone" or obj.type == "tree_zone") and hasattr(obj, "points"):
                        self.tree_zone_polygon = [(p[0], p[1]) for p in obj.points]
                        print(f"✓ Zone de plantation chargée : {len(self.tree_zone_polygon)} points")
                    
                    # ---------- ZONE INTERDITE (CAMPFIRE) ----------
                    if (obj.name == "campfire_zone" or obj.type == "campfire_zone") and hasattr(obj, "points"):
                        self.campfire_zone_polygon = [(p[0], p[1]) for p in obj.points]
                        print(f"✓ Zone interdite (campfire) chargée : {len(self.campfire_zone_polygon)} points")
                    
                    # ---------- COLLISION ARBRES / OBJETS ----------
                    if obj.name == "tree_rect" or obj.type == "collision_object":
                        rect = pygame.Rect(obj.x, obj.y, obj.width, obj.height)
                        self.collision_rects.append(rect)

                    # ---------- COLLISION FEUX DE CAMP ----------
                    if layer.name == "camp_fire" and (obj.name == "fire_rect" or obj.type == "collision_object"):
                        rect = pygame.Rect(obj.x, obj.y, obj.width, obj.height)
                        self.fire_rects.append(rect)

        print(f"✓ {len(self.collision_rects)} objets de collision chargés")
        print(f"✓ {len(self.fire_rects)} feux de camp chargés")

    # ============================================================
    # DÉTECTION DE COLLISION
    # ============================================================

    def check_collision(self, rect):
        """Retourne True si le joueur :
           - sort du polygone 'map'
           - touche un obstacle rectangle (objet ou feu de camp)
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

        # ---------- COLLISION AVEC LES FEUX DE CAMP ----------
        for r in self.fire_rects:
            if rect.colliderect(r):
                return True

        return False

    def check_fire_collision(self, rect):
        """Retourne True si le joueur touche un feu de camp"""
        for r in self.fire_rects:
            if rect.colliderect(r):
                return True
        return False

    # ============================================================
    # POINT DANS POLYGONE (ray casting)
    # ============================================================

    def point_in_polygon(self, point, polygon):
        """Ray casting algorithm pour savoir si un point est dans un polygone"""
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