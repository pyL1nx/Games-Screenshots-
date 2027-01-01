import re
import urllib.parse
from pathlib import Path

BASE_DIR = Path("Images") if Path("Images").is_dir() else Path(".")
EXTENSIONS = {".png", ".jpg", ".jpeg", ".webp"}
IGNORE_DIRS = {".git", ".github", "__pycache__"}
REPO_URL = "https://github.com/pyL1nx/Games-Screenshots-.git"

# Set your B&W hero banner path here (relative to repo root)
BANNER_PATH = Path("Images/Expedition 33/YOUR_BW_IMAGE.jpg")


def clean_title(name: str) -> str:
    minor_words = {"of", "the", "and", "in", "on", "to"}
    words = name.replace("-", " ").replace("_", " ").split()
    formatted = [
        w.lower() if (w.lower() in minor_words and i > 0) else (w[0].upper() + w[1:])
        for i, w in enumerate(words)
    ]
    return " ".join(formatted).replace(" : ", ": ").replace("'S", "'s")


def github_anchor(title: str) -> str:
    # Matches GitHub's exact heading anchor generation
    anchor = title.lower().strip()
    anchor = re.sub(r"[^\w\s-]", "", anchor)
    return re.sub(r"\s+", "-", anchor)


game_folders = sorted(
    d for d in BASE_DIR.iterdir()
    if d.is_dir() and d.name not in IGNORE_DIRS
)

gallery_data = []
total_images = 0

for folder in game_folders:
    images = sorted(
        f for f in folder.iterdir()
        if f.is_file() and f.suffix.lower() in EXTENSIONS
    )
    if images:
        total_images += len(images)
        gallery_data.append((folder, clean_title(folder.name), images))

lines = [
    '<a id="top"></a>',
    '<div align="center">',
    "",
]

if BANNER_PATH.is_file():
    encoded_banner = urllib.parse.quote(BANNER_PATH.as_posix())
    lines.extend([
        f'<img src="{encoded_banner}" width="100%" alt="Banner"/>',
        "",
    ])

lines.extend([
    "# Aesthetic Game Screenshots",
    "Curated, HUD-less virtual photography, captured in-game.",
    "",
    f'![Images](https://img.shields.io/badge/Images-{total_images}-161b22?style=flat-square&labelColor=0d1117) '
    f'![Games](https://img.shields.io/badge/Games-{len(gallery_data)}-161b22?style=flat-square&labelColor=0d1117) '
    '![Resolution](https://img.shields.io/badge/Resolution-1080p+-161b22?style=flat-square&labelColor=0d1117)',
    "",
    "</div>",
    "",
    "## Quick Clone",
    "```bash",
    f"git clone --depth 1 {REPO_URL}",
    "```",
    "",
    "## Jump to Game",
    "",
])

for _, title, _ in gallery_data:
    lines.append(f"- [{title}](#{github_anchor(title)})")

lines.extend(["", "---", ""])

for folder, title, images in gallery_data:
    lines.extend([f"## {title}", ""])

    cols = 2 if len(images) == 2 else (1 if len(images) == 1 else 3)
    img_width = 420 if cols == 2 else (600 if cols == 1 else 280)

    lines.append("| " + " | ".join([""] * cols) + " |")
    lines.append("| " + " | ".join([":---:"] * cols) + " |")

    for i in range(0, len(images), cols):
        row = images[i:i + cols]
        cells = []
        for img in row:
            encoded = urllib.parse.quote(img.as_posix())
            cells.append(
                f'<a href="{encoded}">'
                f'<img src="{encoded}" width="{img_width}" alt="{img.name}"/>'
                f'</a>'
            )
        cells.extend([""] * (cols - len(cells)))
        lines.append("| " + " | ".join(cells) + " |")

    lines.extend([
        "",
        '<p align="right"><a href="#top">↑ Back to top</a></p>',
        "",
    ])

Path("README.md").write_text("\n".join(lines), encoding="utf-8")
print(f"Generated README.md with {total_images} images across {len(gallery_data)} games.")
