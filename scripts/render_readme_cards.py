from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
CARDS = ROOT / "cards"
ASSET = ROOT / "assets" / "avatar.jpg"

def make_ascii_portrait():
    image = Image.open(ASSET).convert("L")
    image.thumbnail((64, 64))
    chars = " .:-=+*#%@"
    width, height = image.size
    rows = []
    for y in range(height):
        row = []
        for x in range(width):
            shade = image.getpixel((x, y))
            row.append(chars[min(len(chars)-1, shade * len(chars) // 256)])
        rows.append("".join(row))
    texts = []
    for index, row in enumerate(rows):
        safe = row.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
        texts.append(f'<text x="0" y="{14 + index*10}">{safe}</text>')
    svg = (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="640" height="{height*10+28}" '
        f'viewBox="0 0 640 {height*10+28}"><rect width="100%" height="100%" fill="#fbf7ed"/>'
        f'<g font-family="monospace" font-size="10" fill="#282521" xml:space="preserve">'
        + "".join(texts) + '</g></svg>'
    )
    (CARDS / "portrait.svg").write_text(svg, encoding="utf-8")

if __name__ == "__main__":
    CARDS.mkdir(exist_ok=True)
    make_ascii_portrait()
    print("Generated cards/portrait.svg")
