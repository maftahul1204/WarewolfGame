class Player:
    def __init__(self, name):
        self.name = name
        self.role = "Villager"
        self.alive = True
        self.protected = False

    def die(self):
        self.alive = False

    def protect(self):
        self.protected = True

    def show_info(self):
        print(f"Name: {self.name}")
        print(f"Role: {self.role}")
        print(f"Alive: {self.alive}")