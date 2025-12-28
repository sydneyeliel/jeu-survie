
class PlayerStats:
    def __init__(self, max_health=100, max_energy=100):
        # --- STATS DE SURVIE ---
        self.max_health = float(max_health)
        self.health = float(max_health)
        
        self.max_energy = float(max_energy)
        self.energy = float(max_energy)

        # --- INVENTAIRE (3 SLOTS UNIQUEMENT) ---
        # C'est un dictionnaire, c'est super rapide à utiliser
        self.inventory = {
            "wood": 0,      # Nombre de bois
            "fish": 0,      # Nombre de poissons
            "seed" : 0,      # Nombre de graines
            "tool": None    # Nom de l'outil (ex: "Hache") ou None
        }

    # --- GESTION DE LA VIE ---
    def heal(self, amount):
        """Soigne le joueur sans dépasser le max."""
        self.health += amount
        if self.health > self.max_health:
            self.health = self.max_health

    def take_damage(self, amount):
        """Blesse le joueur sans descendre sous 0."""
        self.health -= amount
        if self.health < 0:
            self.health = 0

    # --- GESTION DE L'ÉNERGIE ---
    def use_energy(self, amount):
        """
        Tente d'utiliser de l'énergie.
        Renvoie True si c'est réussi (assez d'énergie), False sinon.
        """
        if self.energy >= amount:
            self.energy -= amount
            return True
        return False

    def regen_energy(self, amount):
        """Regénère l'énergie (pour l'update)."""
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
    
    def use_seed(self, amount=1):
        if self.inventory["seed"] >= amount:
            self.inventory["seed"] -= amount
            return True
        return False
    
    

    def add_seed(self, amount=1):
        self.inventory["seed"] += amount

    def add_fish(self, amount=1):
        self.inventory["fish"] += amount

    def set_tool(self, tool_name):
        self.inventory["tool"] = tool_name

    def eat_fish(self):
        """Mange 1 poisson : -1 poisson, +20 PV, +10 Énergie"""
        if self.inventory["fish"] > 0:
            self.inventory["fish"] -= 1
            self.heal(20)       # Valeur de soin
            self.regen_energy(10) # Valeur d'énergie gagnée
            print("Miam ! Poisson mangé.")
            return True
        return False
    
