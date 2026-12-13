# Dota 2 lobby tracker

A Python desktop app for recording five-on-five matches. Select the player and hero for each position, then export games played and wins by player and by hero.

## Start the app

Use a separate working copy to try the tracker with the included data. Saving a match updates the local JSON files, and exporting rewrites the CSV reports.

With Python 3 and Tkinter available, run these commands from the project directory in a POSIX shell.

```bash
python3 -m venv .venv
. .venv/bin/activate
python -m pip install Pillow
python main.py
```

## Record a match

1. Select the five winning player–hero pairs first, followed by the five losing pairs. The order determines the teams.
2. Choose **Save Game** to append the result to `game_data.json`. The latest match is also written to `lastgame_game_data.json`.
3. Use **Export CSV** to rebuild both reports from the full history. **Update CSV** applies the latest game to existing totals. Applying the same result twice can double-count it.

The [interface](main.py) uses [hero coordinates](hero_data.py) to interpret clicks. The [full export](create_csv.py) and [incremental update](update_csv.py) are separate scripts.
