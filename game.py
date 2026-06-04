from player import Player
import random


class Game:

    def __init__(self):
        self.players = []
        self.day = 1
        self.winner = None

    def load_players(self):

        with open("players.txt", "r") as f:
            names = f.readlines()

        for name in names:
            self.players.append(Player(name.strip()))

    def assign_roles(self):

        wolves = random.sample(self.players, 2)

        for player in wolves:
            player.role = "Werewolf"

    def night_phase(self):

        print("\n🌙 Night Phase Started")

        victims = [
            p for p in self.players
            if p.alive and p.role != "Werewolf"
        ]

        if not victims:
            return

        victim = random.choice(victims)

        victim.die()

        print(f"Werewolves attacked {victim.name}")

    def day_phase(self):

        print("\n Day Phase")

        alive = [
            p for p in self.players
            if p.alive
        ]

        if not alive:
            return

        voted = random.choice(alive)

        voted.die()

        print(f"Villagers voted out {voted.name}")

    def check_winner(self):

        werewolves = [
            p for p in self.players
            if p.role == "Werewolf" and p.alive
        ]

        villagers = [
            p for p in self.players
            if p.role == "Villager" and p.alive
        ]

        if len(werewolves) == 0:
            self.winner = "Villagers"

        elif len(werewolves) >= len(villagers):
            self.winner = "Werewolves"

    def save_result(self):

        with open("game_result.txt", "w") as f:
            f.write(f"Winner: {self.winner}")

    def run_game(self):

        while not self.winner:

            print(f"\n===== DAY {self.day} =====")

            self.night_phase()
            self.day_phase()

            self.check_winner()

            self.day += 1

        print(f"\n🏆 Winner: {self.winner}")

        self.save_result()