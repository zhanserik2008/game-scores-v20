from scores import players

def show_leaderboard():
    print("\n--- Үздік ойыншылар рейтингі ---")
    sorted_players = sorted(players.items(), key=lambda x: x[1], reverse=True)
    for rank, (name, score) in enumerate(sorted_players, 1):
        print(f"{rank}. {name}: {score} ұпай")
