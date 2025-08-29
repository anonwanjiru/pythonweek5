class Superhero(VideoGameCharacter):
    def __init__(self, name, health, power, superpower):
        super().__init__(name, health, power)
        self.superpower = superpower

    def attack(self):
        print(f"{self.name} uses their superpower: {self.superpower} 💥")

    def heal(self):
        self._health += 20
        print(f"{self.name} heals using their superpower! Health is now {self._health}")
