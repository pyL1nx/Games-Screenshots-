import os
import urllib.parse

BASE_DIR = "Images"
EXTENSIONS = (".png", ".jpg", ".jpeg", ".webp")

if not os.path.isdir(BASE_DIR):
    BASE_DIR = "."

ignore_dirs = {".git", ".github", "__pycache__"}

game_folders = sorted([
    d for d in os.listdir(BASE_DIR)
    if os.path.isdir(os.path.join(BASE_DIR, d)) and d not in ignore_dirs
])

def clean_title(name: str) -> str:
    title = name.replace("-", " ").replace("_", " ")
    words = []
    for w in title.split():
        if w.lower() in {"of", "the", "and"} and words:
            words.append(w.lower())
        else:
            words.append(w[0].upper() + w[1:] if len(w) > 1 else w.upper())
    return " ".join(words).replace(" : ", ": ").replace("'S", "'s")

total_images = 0
gallery_data = []
for folder in game_folders:
    folder_path = os.path.join(BASE_DIR, folder)
    images = sorted([
        f for f in os.listdir(folder_path)
        if f.lower().endswith(EXTENSIONS)
    ])
    if images:
        total_images += len(images)
        gallery_data.append((folder, clean_title(folder), images))

repo_url = "https://github.com/pyL1nx/Games-Screenshots-.git"

lines = [
    '<div align="center">',
    "",
    "# Aesthetic Game Wallpapers",
    "Curated, HUD-less virtual photography and desktop wallpapers captured in-game.",
    "",
    f'![Wallpapers](https://img.shields.io/badge/Wallpapers-{total_images}-8b5cf6?style=for-the-badge) '
    f'![Games](https://img.shields.io/badge/Games-{len(gallery_data)}-0ea5e9?style=for-the-badge) '
    '![Resolution](https://img.shields.io/badge/Resolution-1080p-10b981?style=for-the-badge)',
    "",
    "</div>",
    "",
    "## Quick Clone",
    "```bash",
    f"git clone --depth 1 {repo_url}",
    "```",
    "",
    "## Jump to Game",
    "",
]

# Clean vertical bulleted list with image counts
for folder, title, images in gallery_data:
    anchor = title.lower().replace(" ", "-").replace(":", "").replace("'", "")
    lines.append(f"- [{title}](#{anchor}) ({len(images)})")

lines.append("")
lines.append("---")
lines.append("")

for folder, title, images in gallery_data:
    lines.append(f"## {title}")
    lines.append("")

    if len(images) == 2:
        width = "48%"
    elif len(images) == 1:
        width = "70%"
    else:
        width = "31%"

    lines.append('<p align="left">')
    for img in images:
        rel_path = f"{BASE_DIR}/{folder}/{img}" if BASE_DIR != "." else f"{folder}/{img}"
        encoded = urllib.parse.quote(rel_path)
        lines.append(
            f'  <a href="{encoded}">'
            f'<img src="{encoded}" width="{width}" alt="{img}" />'
            f'</a>&nbsp;'
        )
    lines.append("</p>")
    lines.append("")
    lines.append("<br>")
    lines.append("")
    lines.append("---")
    lines.append("")

with open("README.md", "w", encoding="utf-8") as f:
    f.write("\n".join(lines))

print(f"Generated README.md with {total_images} wallpapers across {len(gallery_data)} games.")
