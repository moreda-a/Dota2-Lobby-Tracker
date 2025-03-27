# generate_hero_boxes.py

def generate_hero_boxes(category_offsets, box_size, spacing, last_row_offsets, hero_layout, hero_names):
    box_width, box_height = box_size
    x_spacing, y_spacing = spacing
    all_boxes = {}

    for category, rows in hero_layout.items():
        x0, y0 = category_offsets[category]
        names = hero_names[category]
        hero_index = 0

        for row_idx, hero_count in enumerate(rows):
            if row_idx == len(rows) - 1 and hero_count < 8:
                row_x0 = last_row_offsets.get(category, x0)
            else:
                row_x0 = x0

            for col in range(hero_count):
                if hero_index >= len(names):
                    break
                hero = names[hero_index]
                x1 = row_x0 + col * (box_width + x_spacing)
                y1 = y0 + row_idx * (box_height + y_spacing)
                x2 = x1 + box_width
                y2 = y1 + box_height
                all_boxes[hero] = (x1, y1, x2, y2)
                hero_index += 1

    return all_boxes


# --- PARAMETERS YOU CAN CUSTOMIZE ---
category_offsets = {
    'Strength': (23, 77),
    'Intelligence': (1118, 77),
    'Agility': (23, 642),
    'Universal': (1118, 642),
}

box_size = (123.3, 84)
spacing = (12.5, 12)

last_row_offsets = {
    'Strength': 360,
    'Intelligence': 1525,
    'Agility': 430,
    'Universal': 1185,
}

hero_layout = {
    'Strength': [8, 8, 8, 8, 3],
    'Intelligence': [8, 8, 8, 8, 2],
    'Agility': [8, 8, 8, 8, 2],
    'Universal': [8, 8, 7],
}

hero_names = {
    'Strength': [
        "Alchemist", "Axe", "Bristleback", "Centaur Warrunner", "Chaos Knight", "Clockwerk", "Dawnbreaker", "Doom",
        "Dragon Knight", "Earth Spirit", "Earthshaker", "Elder Titan", "Huskar", "Kunkka", "Legion Commander", "Lifestealer",
        "Lycan", "Mars", "Night Stalker", "Ogre Magi", "Omniknight", "Phoenix", "Primal Beast", "Pudge",
        "Slardar", "Spirit Breaker", "Sven", "Tidehunter", "Timbersaw", "Tiny", "Treant Protector", "Tusk",
       "Underlord", "Undying", "Wraith King"
    ],
    'Intelligence': [
        "Ancient Apparition", "Chen", "Crystal Maiden", "Dark Seer", "Dark Willow", "Disruptor", "Enchantress", "Grimstroke",
        "Invoker", "Jakiro", "Keeper of the Light", "Leshrac", "Lich", "Lina", "Lion", "Muerta",
        "Necrophos", "Oracle", "Outworld Destroyer", "Puck", "Pugna", "Queen of Pain", "Ringmaster", "Rubick",
        "Shadow Demon", "Shadow Shaman", "Silencer", "Skywrath Mage", "Storm Spirit", "Tinker", "Warlock", "Winter Wyvern",
        "Witch Doctor", "Zeus"
    ],
    'Agility': [
        "Anti-Mage", "Bloodseeker", "Bounty Hunter", "Broodmother", "Clinkz", "Drow Ranger", "Ember Spirit", "Faceless Void",
        "Gyrocopter", "Hoodwink", "Juggernaut", "Kez", "Lone Druid", "Luna", "Medusa", "Meepo",
        "Mirana", "Monkey King", "Morphling", "Naga Siren", "Phantom Assassin", "Phantom Lancer", "Razor", "Riki",
        "Shadow Fiend", "Slark", "Sniper", "Templar Assassin", "Terrorblade", "Troll Warlord", "Ursa", "Vengeful Spirit",
        "Viper", "Weaver"
    ],
    'Universal': [
        "Abaddon", "Arc Warden", "Bane", "Batrider", "Beastmaster", "Brewmaster", "Dazzle", "Death Prophet",
        "Enigma", "Io", "Magnus", "Marci", "Nature's Prophet", "Nyx Assassin", "Pangolier", "Sand King",
        "Snapfire", "Spectre", "Techies", "Venomancer", "Visage", "Void Spirit", "Windranger"
    ]
}

if __name__ == "__main__":
    boxes = generate_hero_boxes(category_offsets, box_size, spacing, last_row_offsets, hero_layout, hero_names)
    with open("hero_data.py", "w") as f:
        f.write("hero_boxes = {")
        for hero, coords in boxes.items():
            f.write(f"    {repr(hero)}: {coords},")
        f.write("}")
    print("✅ hero_data.py has been generated.")
