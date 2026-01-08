class EcologyManager:
    """Gère le score écologique de l'île"""

    def __init__(self):
        # Score global
        self.ecology_score = 100
        self.max_score = 100
        
        # Arbres (65%)
        self.tree_weight = 0.65
        self.optimal_tree_count = 30
        self.min_tree_count = 2
        
        # Poissons (35%)
        self.fish_weight = 0.35
        
        # Nouveau système :
        # 0 à 10 poissons = aucun impact
        # 10 à 20 poissons = impact progressif
        # 20+ poissons = impact max
        self.fish_safe_limit = 10
        self.fish_critical_limit = 20
        
    def calculate_ecology(self, tree_count, fish_inventory):
        # Score arbres
        if tree_count >= self.optimal_tree_count:
            tree_score = 100
        elif tree_count <= self.min_tree_count:
            tree_score = 0
        else:
            tree_score = ((tree_count - self.min_tree_count) /
                         (self.optimal_tree_count - self.min_tree_count)) * 100
        
        # Total poissons (crus + cuits)
        total_fish = fish_inventory.get("fish", 0) + fish_inventory.get("fish_cooked", 0)
        
        # Score poissons
        if total_fish <= self.fish_safe_limit:
            fish_score = 100
        elif total_fish >= self.fish_critical_limit:
            fish_score = 0
        else:
            # Interpolation linéaire entre safe_limit et critical_limit
            ratio = (total_fish - self.fish_safe_limit) / (self.fish_critical_limit - self.fish_safe_limit)
            fish_score = 100 - (ratio * 100)
        
        # Score global
        self.ecology_score = (tree_score * self.tree_weight) + (fish_score * self.fish_weight)
        self.ecology_score = max(0, min(100, self.ecology_score))
        
        return self.ecology_score
    
    def update(self, tree_manager, player_stats):
        # Met à jour le score
        tree_count = len(tree_manager.get_trees())
        fish_inventory = player_stats.inventory
        return self.calculate_ecology(tree_count, fish_inventory)
    
    def is_critical(self):
        return self.ecology_score < 20
    
    def is_game_over(self):
        return self.ecology_score <= 0
