from ursina import *
import random

app = Ursina()

window.title = "Werewolf 3D Simulator"
window.borderless = False
window.fullscreen = False



ground = Entity(
    model='plane',
    scale=50,
    texture='white_cube',
    texture_scale=(50, 50),
    collider='box'
)


with open("players.txt", "r") as file:
    names = [line.strip() for line in file if line.strip()]


players = []

cols = 5

for i, name in enumerate(names):

    x = (i % cols) * 3 - 6
    z = (i // cols) * 3

    player = Entity(
        model='cube',
        color=color.azure,
        scale=1,
        position=(x, 0.5, z)
    )

    player.player_name = name
    player.role = "Villager"
    player.alive = True

    Text(
        text=name,
        parent=player,
        y=1.5,
        scale=8
    )

    players.append(player)



wolves = random.sample(players, 2)

for wolf in wolves:
    wolf.role = "Werewolf"
    wolf.color = color.red

print("\n===== ROLES =====")

for p in players:
    print(p.player_name, "->", p.role)



camera.position = (0, 15, -20)
camera.rotation_x = 35


def kill_random():

    villagers = [
        p for p in players
        if p.alive and p.role != "Werewolf"
    ]

    if not villagers:
        print("All villagers dead!")
        return

    victim = random.choice(villagers)

    victim.alive = False
    victim.color = color.black

    print(f"Werewolf killed {victim.player_name}")


def input(key):

    if key == "space":
        kill_random()



app.run()