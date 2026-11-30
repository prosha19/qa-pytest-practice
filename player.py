class Player:
    def __init__(self, hp=100):
        self.hp = hp
        self.inventory = []

    def take_damage(self, amount):
        if amount < 0:
            raise ValueError("damage cannot be negative")
        self.hp = max(0, self.hp - amount)

    def add_item(self, item):
        self.inventory.append(item)

    def is_dead(self):
        return self.hp == 0