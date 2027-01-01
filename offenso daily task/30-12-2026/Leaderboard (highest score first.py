players = [("kiran", 1450), ("divya", 2100), ("rohit", 1890)]
players.sort(key=lambda player: player[1], reverse=True)
print(players)