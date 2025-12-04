import pygame
import pytmx

class CollisionManager:
    """Gère la zone de jeu (polygone 'map'). Le joueur ne peut PAS sortir."""

    def __init__(self, tmx_data):
        self.map_polygon = None
        self.load_map_polygon(tmx_data)

    def load_map_polygon(self, tmx_data):
        """Charge un unique polygone appelé 'map' dans Tiled."""
        for layer in tmx_data.visible_layers:
            if isinstance(layer, pytmx.TiledObjectGroup):
                for obj in layer:

                    # On accepte name="map" ou type="map"
                    if obj.name == "map" or obj.type == "map":
                        if hasattr(obj, "points") and obj.points:
                            self.map_polygon = [(p[0], p[1]) for p in obj.points]
                            print(f"✓ Polygone MAP chargé : {len(self.map_polygon)} points")
                            return
        
        print("❌ Aucun polygone 'map' trouvé dans Tiled !")

    # ============================================================
    # COLLISION : empêcher le joueur de sortir du polygone map
    # ============================================================

    def check_collision(self, rect):
        """Retourne True si le rect sort du polygone 'map'."""
        if self.map_polygon is None:
            return False  # aucune map → pas de limite

        # Tous les coins doivent être DANS le polygone
        corners = [
            (rect.left, rect.top),
            (rect.right, rect.top),
            (rect.left, rect.bottom),
            (rect.right, rect.bottom)
        ]

        for c in corners:
            if not self.point_in_polygon(c, self.map_polygon):
                return True  # 🟥 collision = sortie de la map

        return False  # 🟩 OK, le joueur est dedans

    # ============================================================
    # Test point vs polygone
    # ============================================================

    def point_in_polygon(self, point, polygon):
        """Test ray-casting."""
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
