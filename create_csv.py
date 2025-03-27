import json
import csv
from collections import defaultdict
from hero_data import hero_boxes

# Load player list
with open("players.txt", "r", encoding="utf-8") as f:
    all_players = [line.strip() for line in f if line.strip()]

# Load game data
try:
    with open("game_data.json", "r") as f:
        data = json.load(f)
except FileNotFoundError:
    data = {"games": []}

# --- Player Stats ---
player_stats = {p: {"games": 0, "wins": 0} for p in all_players}

for game in data["games"]:
    for p in game["winners"] + game["losers"]:
        if p["player"] not in player_stats:
            player_stats[p["player"]] = {"games": 0, "wins": 0}
        player_stats[p["player"]]["games"] += 1
    for p in game["winners"]:
        player_stats[p["player"]]["wins"] += 1

with open("player_stats.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["Player", "Games Played", "Wins"])
    for player in sorted(player_stats):
        writer.writerow([player, player_stats[player]["games"], player_stats[player]["wins"]])

# --- Hero Stats ---
all_heroes = sorted(hero_boxes.keys())
hero_stats = {h: {"games": 0, "wins": 0} for h in all_heroes}

for game in data["games"]:
    for p in game["winners"] + game["losers"]:
        if p["hero"] not in hero_stats:
            hero_stats[p["hero"]] = {"games": 0, "wins": 0}
        hero_stats[p["hero"]]["games"] += 1
    for p in game["winners"]:
        hero_stats[p["hero"]]["wins"] += 1

with open("hero_stats.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["Hero", "Games Played", "Wins"])
    for hero in all_heroes:
        writer.writerow([hero, hero_stats[hero]["games"], hero_stats[hero]["wins"]])
