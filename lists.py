games = ["Spider-Man 2", "GTA V", "Minecraft"]

print(games[1])

games[1] = "Wolverine"

print(games)

games.append("Red Dead Redemption 2")

print(games)

games.remove("Wolverine")

print(games)


print(f"There are {len(games)} games in the list.")


index = 0 

while index < len(games):
    print(index)
    index += 1