import os
import urllib.parse

# Change this to "." if your game folders are in the root instead of inside "images/"
BASE_DIR = "images"
EXTENSIONS = (".png", ".jpg", ".jpeg", ".webp")
COLS = 3

if not os.path.isdir(BASE_DIR):
    BASE_DIR = "."

ignore_dirs = {".git", ".github", "__pycache__"}

game_folders = sorted([
    d for d in os.listdir(BASE_DIR)
    if os.path.isdir(os.path.join(BASE_DIR, d)) and d not in ignore_dirs
])

lines = [
    "# Aesthetic Game Wallpapers",
    "",
    "Curated, HUD-less virtual photography and desktop wallpapers captured in-game.",
    "",
    "## Quick Clone",
    "```bash",
    "git clone --depth 1 [https://github.com/pyL1nx/Games-Screenshots-.git](https://github.com/pyL1nx/Games-Screenshots-.git)",
    "```",
    "",
    "## Jump to Game",
]

for folder in game_folders:
    title = folder.replace("-", " ").replace("_", " ").title()
    anchor = title.lower().replace(" ", "-").replace(":", "")
    lines.append(f"- [{title}](#{anchor})")

lines.append("")

for folder in game_folders:
    folder_path = os.path.join(BASE_DIR, folder)
    images = sorted([
        f for f in os.listdir(folder_path)
        if f.lower().endswith(EXTENSIONS)
    ])
    if not images:
        continue

    title = folder.replace("-", " ").replace("_", " ").title()
    lines.append(f"## {title}")
    lines.append("")
    lines.append("| " + " | ".join([""] * COLS) + " |")
    lines.append("| " + " | ".join([":---:"] * COLS) + " |")

    for i in range(0, len(images), COLS):
        row = images[i:i + COLS]
        cells = []
        for img in row:
            rel_path = f"{BASE_DIR}/{folder}/{img}" if BASE_DIR != "." else f"{folder}/{img}"
            encoded_path = urllib.parse.quote(rel_path)
            cells.append(f'<a href="{encoded_path}"><img src="{encoded_path}" width="280" alt="{img}"/></a>')
        while len(cells) < COLS:
            cells.append("")
        lines.append("| " + " | ".join(cells) + " |")

    lines.append("")

with open("README.md", "w", encoding="utf-8") as f:
    f.write("\n".join(lines))

print("README.md updated successfully.")
