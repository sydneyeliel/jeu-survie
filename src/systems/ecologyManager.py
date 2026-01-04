class EcologyManager:
    """
    Gère l'impact écologique du joueur sur l'île.
    Score de 0 (mort de l'île) à 100 (équilibre parfait).
    """
    
    def __init__(self):
        # Score écologique (0-100)
        self.ecology_score = 100
        self.max_score = 100
        
        # --- CONFIGURATION DES IMPACTS ---
        
        # Arbres (représentent 65% de l'écologie)
        self.tree_weight = 0.65
        self.optimal_tree_count = 30  # Nombre idéal d'arbres
        self.min_tree_count = 2       # En dessous = game over
        
        # Poissons (représentent 35% de l'écologie)
        self.fish_weight = 0.35
        self.fish_danger_threshold = 20   # À partir de 20 poissons = impact commence
        self.fish_critical_threshold = 40  # À 40 poissons = impact max (0%)
        
    def calculate_ecology(self, tree_count, fish_inventory):
        """
        Calcule le score écologique basé sur :
        - Nombre d'arbres sur la map
        - Nombre de poissons dans l'inventaire (crus + cuits)
        """
        
        # --- 1. IMPACT DES ARBRES (65%) ---
        if tree_count >= self.optimal_tree_count:
            tree_score = 100  # Parfait
        elif tree_count <= self.min_tree_count:
            tree_score = 0    # Critique
        else:
            # Interpolation linéaire entre min et optimal
            tree_score = ((tree_count - self.min_tree_count) / 
                         (self.optimal_tree_count - self.min_tree_count)) * 100
        
        # --- 2. IMPACT DE LA PÊCHE (35%) ---
        total_fish = fish_inventory.get("fish", 0) + fish_inventory.get("fish_cooked", 0)
        
        if total_fish < self.fish_danger_threshold:
            fish_score = 100  # Pas d'impact
        elif total_fish >= self.fish_critical_threshold:
            fish_score = 0    # Impact max
        else:
            # Interpolation linéaire entre danger et critique
            fish_score = 100 - ((total_fish - self.fish_danger_threshold) / 
                               (self.fish_critical_threshold - self.fish_danger_threshold)) * 100
        
        # --- 3. SCORE GLOBAL (pondéré) ---
        self.ecology_score = (tree_score * self.tree_weight) + (fish_score * self.fish_weight)
        self.ecology_score = max(0, min(100, self.ecology_score))  # Clamp entre 0-100
        
        return self.ecology_score
    
    def update(self, tree_manager, player_stats):
        """
        Met à jour le score écologique.
        À appeler chaque frame ou périodiquement.
        """
        tree_count = len(tree_manager.get_trees())
        fish_inventory = player_stats.inventory
        
        return self.calculate_ecology(tree_count, fish_inventory)
    
    def is_critical(self):
        """Retourne True si l'écologie est en état critique (< 20%)"""
        return self.ecology_score < 20
    
    def is_game_over(self):
        """Retourne True si l'île est morte (écologie = 0)"""
        return self.ecology_score <= 0
    
    def get_status_message(self):
        """Retourne un message selon l'état écologique"""
        if self.ecology_score >= 80:
            return "🌿 Écosystème florissant"
        elif self.ecology_score >= 60:
            return "🌱 Écosystème stable"
        elif self.ecology_score >= 40:
            return "⚠️ Écosystème fragilisé"
        elif self.ecology_score >= 20:
            return "🔥 Écosystème en danger"
        else:
            return "💀 Écosystème mourant"
    
    def get_debug_info(self, tree_manager, player_stats):
        """Retourne des infos de debug"""
        tree_count = len(tree_manager.get_trees())
        total_fish = (player_stats.inventory.get("fish", 0) + 
                     player_stats.inventory.get("fish_cooked", 0))
        
        return {
            "score": round(self.ecology_score, 1),
            "trees": tree_count,
            "optimal_trees": self.optimal_tree_count,
            "fish": total_fish,
            "status": self.get_status_message()
        }