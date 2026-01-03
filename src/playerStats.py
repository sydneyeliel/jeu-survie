class PlayerStats:
    def __init__(self, max_health=100, max_energy=100):
        # --- STATS DE SURVIE ---
        self.max_health = float(max_health)
        self.health = float(max_health)
        
        self.max_energy = float(max_energy)
        self.energy = float(max_energy)

        # --- INVENTAIRE (4 SLOTS) ---
        self.inventory = {
            "wood": 0,
            "fish": 0,           # Poisson CRU
            "fish_cooked": 0,    # Poisson CUIT
            "seed": 0,
            "tool": None
        }

    # --- GESTION DE LA VIE ---
    def heal(self, amount):
        self.health += amount
        if self.health > self.max_health:
            self.health = self.max_health

    def take_damage(self, amount):
        self.health -= amount
        if self.health < 0:
            self.health = 0

    # --- GESTION DE L'ÉNERGIE ---
    def use_energy(self, amount):
        if self.energy >= amount:
            self.energy -= amount
            return True
        return False

    def regen_energy(self, amount):
        self.energy += amount
        if self.energy > self.max_energy:
            self.energy = self.max_energy

    # --- GESTION INVENTAIRE ---
    def add_wood(self, amount=1):
        self.inventory["wood"] += amount

    def use_wood(self, amount=1):
        if self.inventory["wood"] >= amount:
            self.inventory["wood"] -= amount
            return True
        return False
    
    def add_seed(self, amount=1):
        self.inventory["seed"] += amount
    
    def use_seed(self, amount=1):
        if self.inventory["seed"] >= amount:
            self.inventory["seed"] -= amount
            return True
        return False

    def add_fish(self, amount=1):
        """Ajoute du poisson CRU"""
        self.inventory["fish"] += amount
    
    def use_fish(self, amount=1):
        """Utilise du poisson CRU"""
        if self.inventory["fish"] >= amount:
            self.inventory["fish"] -= amount
            return True
        return False

    def add_cooked_fish(self, amount=1):
        """Ajoute du poisson CUIT"""
        self.inventory["fish_cooked"] += amount

    def set_tool(self, tool_name):
        self.inventory["tool"] = tool_name

    def eat_fish(self):
        """Mange 1 poisson cuit : +20 PV, +10 Énergie"""
        if self.inventory["fish_cooked"] > 0:
            self.inventory["fish_cooked"] -= 1
            self.heal(20)
            self.regen_energy(10)
            print("Miam ! Poisson cuit mangé.")
            return True
        return False