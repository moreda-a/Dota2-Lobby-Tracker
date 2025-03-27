import os
import json
import csv
from collections import defaultdict
from hero_data import hero_boxes


# File paths
last_game_path = "lastgame_game_data.json"
player_file = "players.txt"
player_csv = "player_stats.csv"
hero_csv = "hero_stats.csv"

# Load last game
try:
    with open(last_game_path, "r") as f:
        last_game = json.load(f)
except FileNotFoundError:
    print("❌ No last game file found.")
    exit()

# Load all players
if os.path.exists(player_file):
    with open(player_file, "r", encoding="utf-8") as f:
        all_players = [line.strip() for line in f if line.strip()]
else:
    all_players = []

# --- Update Player Stats CSV ---
player_stats = {}
if os.path.exists(player_csv):
    with open(player_csv, "r", newline="") as f:
        reader = csv.DictReader(f)
        for row in reader:
            player_stats[row["Player"]] = {
                "games": int(row["Games Played"]),
                "wins": int(row["Wins"])
            }

for p in last_game["winners"] + last_game["losers"]:
    name = p["player"]
    if name not in player_stats:
        player_stats[name] = {"games": 0, "wins": 0}
    player_stats[name]["games"] += 1
for p in last_game["winners"]:
    player_stats[p["player"]]["wins"] += 1

for p in all_players:
    if p not in player_stats:
        player_stats[p] = {"games": 0, "wins": 0}

with open(player_csv, "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["Player", "Games Played", "Wins"])
    for name in sorted(player_stats):
        row = [name, player_stats[name]["games"], player_stats[name]["wins"]]
        writer.writerow(row)

# --- Update Hero Stats CSV ---
all_heroes = sorted(hero_boxes.keys())
hero_stats = {}
if os.path.exists(hero_csv):
    with open(hero_csv, "r", newline="") as f:
        reader = csv.DictReader(f)
        for row in reader:
            hero_stats[row["Hero"]] = {
                "games": int(row["Games Played"]),
                "wins": int(row["Wins"])
            }

for p in last_game["winners"] + last_game["losers"]:
    h = p["hero"]
    if h not in hero_stats:
        hero_stats[h] = {"games": 0, "wins": 0}
    hero_stats[h]["games"] += 1
for p in last_game["winners"]:
    hero_stats[p["hero"]]["wins"] += 1

for h in all_heroes:
    if h not in hero_stats:
        hero_stats[h] = {"games": 0, "wins": 0}

with open(hero_csv, "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["Hero", "Games Played", "Wins"])
    for h in all_heroes:
        writer.writerow([h, hero_stats[h]["games"], hero_stats[h]["wins"]])
