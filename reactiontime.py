import math

players = []


def calculate_mean(players):
    if players:
        return sum(player["score"] for player in players) / len(players)
    return None


player_num = int(input("How many players: "))

for i in range(player_num):
    player_name = input("Enter the name of the player: ")
    score = int(input("Enter the player's score: "))

    new_player = {
        "name": player_name,
        "score": score,
    }
    players.append(new_player)

print(players)

mean = calculate_mean(players)

if mean is not None:
    print(f"Mean score: {mean:.2f}")

    results = 0
    for player in players:
        xi = player["score"]
        results += (xi - mean) ** 2

    variance = results / len(players)  # Population variance
    standard_deviation = math.sqrt(variance)

    print(f"Standard deviation: {standard_deviation:.2f}")
else:
    print("No players entered, so no mean or standard deviation to calculate.")