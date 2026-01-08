class PlayerStats:
    def __init__(self, max_health=100, max_energy=100):
        # Stats de survie
        self.max_health = float(max_health)
        self.health = float(max_health)

        self.max_ecology = float(max_energy)
        self.ecology = float(max_energy)

        # Inventaire
        self.inventory = {
            "wood": 0,
            "fish": 0,           # Poisson cru
            "fish_cooked": 0,    # Poisson cuit
            "seed": 0
        }

    # Vie
    def heal(self, amount):
        self.health += amount
        if self.health > self.max_health:
            self.health = self.max_health

    def take_damage(self, amount):
        self.health -= amount
        if self.health < 0:
            self.health = 0

    # Bois
    def add_wood(self, amount=1):
        self.inventory["wood"] += amount

    def use_wood(self, amount=1):
        if self.inventory["wood"] >= amount:
            self.inventory["wood"] -= amount
            return True
        return False
    
    # Graines
    def add_seed(self, amount=1):
        self.inventory["seed"] += amount
    
    def use_seed(self, amount=1):
        if self.inventory["seed"] >= amount:
            self.inventory["seed"] -= amount
            return True
        return False

    # Poisson cru
    def add_fish(self, amount=1):
        self.inventory["fish"] += amount
    
    def use_fish(self, amount=1):
        if self.inventory["fish"] >= amount:
            self.inventory["fish"] -= amount
            return True
        return False

    # Poisson cuit
    def add_cooked_fish(self, amount=1):
        self.inventory["fish_cooked"] += amount

    def eat_fish(self):
        # Mange un poisson cuit
        if self.inventory["fish_cooked"] > 0:
            self.inventory["fish_cooked"] -= 1
            self.heal(20)
            self.regen_energy(10)
            return True
        return False
