players = {
    "Алихан": 120,
    "Дана": 95,
    "Арман": 150,
    "Айгерім": 80,
    "Нұрлан": 110
}

def add_points(name, points):
    players[name] = players.get(name, 0) + points
    print(f"{name} ойыншысына {points} ұпай қосылды. Барлығы: {players[name]}")
