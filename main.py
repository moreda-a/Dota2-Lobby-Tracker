import tkinter as tk
from PIL import Image, ImageTk
import json
import os
import subprocess
from hero_data import hero_boxes

# --- Constants ---
MAX_SELECTION = 10
WINNER_COUNT = 5
PLAYER_FILE = "players.txt"

# --- Load players from file ---
def load_players():
    if not os.path.exists(PLAYER_FILE):
        return []
    with open(PLAYER_FILE, "r", encoding="utf-8") as f:
        return [line.strip() for line in f if line.strip()]

def add_player_to_file(name):
    with open(PLAYER_FILE, "a", encoding="utf-8") as f:
        f.write(name + "\n")

players = load_players()

# --- Load game data ---
try:
    with open("game_data.json", "r") as f:
        game_data = json.load(f)
except FileNotFoundError:
    game_data = {"games": []}

selected_pairs = []
selected_player = None
image_path = "image.png"
original_image = Image.open(image_path)
original_width, original_height = original_image.size

# --- GUI ---
root = tk.Tk()
root.title("Dota 2 Game Tracker")
root.geometry("1600x900")
root.configure(bg="#f0f0f0")

# COLUMN 1: Controls + Selection
left_panel = tk.Frame(root, width=250, bg="#f0f0f0")
left_panel.pack(side="left", fill="y", padx=10, pady=10)

tk.Label(left_panel, text="🎮 Game Controls", font=("Arial", 12, "bold"), bg="#f0f0f0").pack(pady=(0, 10))

def save_game():
    if len(selected_pairs) != MAX_SELECTION:
        status_label.config(text="❌ Select 5 winners and 5 losers.")
        return
    game = {
        "winners": selected_pairs[:WINNER_COUNT],
        "losers": selected_pairs[WINNER_COUNT:]
    }
    game_data["games"].append(game)
    with open("game_data.json", "w") as f:
        json.dump(game_data, f, indent=2)
    with open("lastgame_game_data.json", "w") as f:
        json.dump(game, f, indent=2)
    clear_selection()
    status_label.config(text="✅ Game saved!")

def clear_selection():
    selected_pairs.clear()
    update_labels()
    status_label.config(text="🧹 Selection cleared.")

def erase_data():
    global game_data
    if os.path.exists("game_data.json"):
        os.remove("game_data.json")
    game_data = {"games": []}
    status_label.config(text="🗑️ All game data erased.")

def export_csv():
    try:
        subprocess.run(["python", "create_csv.py"], check=True)
        status_label.config(text="📊 CSV files created!")
    except Exception as e:
        status_label.config(text=f"❌ CSV Error: {e}")

tk.Button(left_panel, text="💾 Save Game", command=save_game).pack(pady=5, fill="x")
tk.Button(left_panel, text="🧹 Clear Selection", command=clear_selection).pack(pady=5, fill="x")
tk.Button(left_panel, text="🗑️ Erase All Data", command=erase_data).pack(pady=5, fill="x")
tk.Button(left_panel, text="📊 Export CSV", command=export_csv).pack(pady=5, fill="x")

def update_csv():
    try:
        subprocess.run(["python", "update_csv.py"], check=True)
        status_label.config(text="📈 CSV updated with last game!")
    except Exception as e:
        status_label.config(text=f"❌ Update Error: {e}")

tk.Button(left_panel, text="🆕 Update CSV", command=update_csv).pack(pady=5, fill="x")

status_label = tk.Label(left_panel, text="", fg="green", wraplength=200, bg="#f0f0f0")
status_label.pack(pady=10)

winner_label = tk.Label(left_panel, text="Winners:\n", justify="left", font=("Arial", 10), fg="green", bg="#f0f0f0")
winner_label.pack(pady=(10, 5), anchor="w")

loser_label = tk.Label(left_panel, text="Losers:\n", justify="left", font=("Arial", 10), fg="red", bg="#f0f0f0")
loser_label.pack(pady=(0, 10), anchor="w")

# COLUMN 2: Player Buttons + Add Entry
middle_panel = tk.Frame(root, width=300, bg="#f0f0f0")
middle_panel.pack(side="left", fill="y", pady=10)

tk.Label(middle_panel, text="Select Player", font=("Arial", 12, "bold"), bg="#f0f0f0").pack()

player_frame = tk.Frame(middle_panel, bg="#f0f0f0")
player_frame.pack(pady=5)

selected_player_label = tk.Label(middle_panel, text="No Player Selected", fg="blue", bg="#f0f0f0")
selected_player_label.pack(pady=5)

def set_player(player):
    global selected_player
    selected_player = player
    selected_player_label.config(text=f"Selected: {player}")

player_buttons = []
def refresh_player_buttons():
    for btn in player_buttons:
        btn.destroy()
    player_buttons.clear()
    for i, name in enumerate(players):
        col = i % 2
        row = i // 2
        btn = tk.Button(player_frame, text=name, width=15, command=lambda n=name: set_player(n))
        btn.grid(row=row, column=col, padx=2, pady=2)
        player_buttons.append(btn)

def add_new_player():
    name = new_player_entry.get().strip()
    if name and name not in players:
        players.append(name)
        add_player_to_file(name)
        refresh_player_buttons()
        new_player_entry.delete(0, tk.END)
        status_label.config(text=f"✅ Player '{name}' added.")

new_player_entry = tk.Entry(middle_panel, width=25)
new_player_entry.pack(pady=(10, 2))
tk.Button(middle_panel, text="➕ Add Player", command=add_new_player).pack()

refresh_player_buttons()

# COLUMN 3: Canvas with Image
canvas_frame = tk.Frame(root, bg="#f0f0f0")
canvas_frame.pack(side="left", fill="both", expand=True)

canvas = tk.Canvas(canvas_frame, bg="#f0f0f0", highlightthickness=0)
canvas.pack(fill="both", expand=True)

def update_labels():
    winners = selected_pairs[:WINNER_COUNT]
    losers = selected_pairs[WINNER_COUNT:]
    winner_text = "Winners:\n" + "\n".join([f"{p['player']} - {p['hero']}" for p in winners])
    loser_text = "Losers:\n" + "\n".join([f"{p['player']} - {p['hero']}" for p in losers])
    winner_label.config(text=winner_text)
    loser_label.config(text=loser_text)

def get_scaled_coords(x, y):
    w = canvas.winfo_width()
    return int(x * w / original_width), int(y * w / original_width)

def get_hero_at(x, y):
    for hero, (x1, y1, x2, y2) in hero_boxes.items():
        sx1, sy1 = get_scaled_coords(x1, y1)
        sx2, sy2 = get_scaled_coords(x2, y2)
        if sx1 <= x <= sx2 and sy1 <= y <= sy2:
            return hero
    return None

def on_click(event):
    if len(selected_pairs) >= MAX_SELECTION:
        return
    hero = get_hero_at(event.x, event.y)
    if not hero or not selected_player:
        return
    if hero in [p['hero'] for p in selected_pairs]:
        status_label.config(text=f"⚠️ {hero} already selected.")
        return
    if selected_player in [p['player'] for p in selected_pairs]:
        status_label.config(text=f"⚠️ {selected_player} already used.")
        return
    selected_pairs.append({"player": selected_player, "hero": hero})
    update_labels()

def on_motion(event):
    canvas.delete("hover")
    hero = get_hero_at(event.x, event.y)
    if hero:
        x1, y1, x2, y2 = hero_boxes[hero]
        sx1, sy1 = get_scaled_coords(x1, y1)
        sx2, sy2 = get_scaled_coords(x2, y2)
        canvas.create_rectangle(sx1, sy1, sx2, sy2, outline="yellow", width=2, tags="hover")

def update_canvas(event=None):
    w = canvas.winfo_width()
    h = int(original_height * w / original_width)
    image = original_image.resize((w, h))
    photo = ImageTk.PhotoImage(image)
    canvas.image = photo
    canvas.delete("all")
    canvas.create_image(0, 0, anchor=tk.NW, image=photo)

canvas.bind("<Button-1>", on_click)
canvas.bind("<Motion>", on_motion)
canvas.bind("<Configure>", update_canvas)

root.mainloop()
