# Base class
class VideoGameCharacter:
    def __init__(self, name, health, power):
        self.name = name
        self._health = health      # Encapsulated (use underscore)
        self.power = power

    def attack(self):
        print(f"{self.name} attacks with {self.power} power!")

    def get_health(self):
        return self._health

    def take_damage(self, damage):
        self._health -= damage
        print(f"{self.name} takes {damage} damage! Health is now {self._health}")
