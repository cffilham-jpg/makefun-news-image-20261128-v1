"""Render a flat, type-led daily news sheet from the supplied brief only."""

from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent
PAPER = "#F7F4ED"
INK = "#182A32"
ACCENT = "#C94D30"
FONT = Path("/usr/share/fonts/truetype/dejavu")


def font(size, bold=False):
    return ImageFont.truetype(str(FONT / ("DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf")), size)


def text_line(image, text, xy, size, width, bold=False, color=INK):
    """Set one line at its specified type size; fit long labels horizontally."""
    face = font(size, bold)
    box = face.getbbox(text)
    layer = Image.new("RGBA", (box[2] + 4, size + 12))
    ImageDraw.Draw(layer).text((0, -box[1]), text, font=face, fill=color)
    if layer.width > width:
        layer = layer.resize((width, layer.height), Image.Resampling.LANCZOS)
    image.paste(layer, xy, layer)


def icon(draw, kind, x, y):
    """Small geometric symbols use only the two ink colors."""
    a, b = INK, ACCENT
    if kind == "ballot":
        draw.rectangle((x, y + 10, x + 23, y + 29), outline=a, width=2)
        draw.line((x + 5, y + 16, x + 18, y + 16), fill=a, width=2)
        draw.polygon([(x + 8, y), (x + 23, y + 4), (x + 19, y + 17), (x + 4, y + 13)], fill=b)
    elif kind == "school":
        draw.polygon([(x, y + 11), (x + 14, y), (x + 28, y + 11)], fill=b)
        draw.rectangle((x + 3, y + 12, x + 25, y + 29), outline=a, width=2)
        draw.rectangle((x + 12, y + 19, x + 17, y + 29), fill=a)
    elif kind == "cross":
        draw.rectangle((x + 10, y + 2, x + 18, y + 28), fill=b)
        draw.rectangle((x + 1, y + 11, x + 27, y + 19), fill=b)
    elif kind == "ship":
        draw.polygon([(x, y + 17), (x + 29, y + 17), (x + 23, y + 28), (x + 7, y + 28)], fill=a)
        draw.rectangle((x + 9, y + 6, x + 23, y + 16), fill=b)
    elif kind == "court":
        draw.polygon([(x, y + 8), (x + 14, y), (x + 28, y + 8)], fill=b)
        for dx in (4, 13, 22):
            draw.line((x + dx, y + 11, x + dx, y + 25), fill=a, width=3)
        draw.line((x, y + 29, x + 28, y + 29), fill=a, width=3)
    elif kind == "rain":
        draw.ellipse((x, y, x + 27, y + 15), fill=a)
        for dx in (4, 14, 24):
            draw.line((x + dx, y + 19, x + dx - 3, y + 29), fill=b, width=3)
    elif kind == "satellite":
        draw.rectangle((x + 10, y + 9, x + 19, y + 20), fill=b)
        draw.rectangle((x, y + 10, x + 6, y + 19), fill=a)
        draw.rectangle((x + 23, y + 10, x + 29, y + 19), fill=a)
        draw.line((x + 15, y + 7, x + 22, y), fill=b, width=2)
    elif kind == "flag":
        draw.line((x + 2, y, x + 2, y + 29), fill=a, width=3)
        for row in range(3):
            for col in range(4):
                draw.rectangle((x + 5 + col * 6, y + row * 6, x + 10 + col * 6, y + 5 + row * 6), fill=a if (row + col) % 2 else b)
    elif kind == "air":
        draw.line((x, y + 4, x + 29, y + 4), fill=a, width=3)
        draw.line((x + 15, y + 4, x + 15, y + 13), fill=a, width=2)
        draw.ellipse((x + 7, y + 11, x + 27, y + 24), fill=b)
        draw.line((x + 8, y + 19, x, y + 13), fill=a, width=3)
        draw.line((x + 9, y + 29, x + 27, y + 29), fill=a, width=2)
    else:
        draw.line((x + 2, y + 4, x + 27, y + 25), fill=a, width=3)
        draw.line((x + 27, y + 4, x + 2, y + 25), fill=a, width=3)
        draw.rectangle((x + 10, y + 10, x + 19, y + 19), fill=b)


STORIES = [
    ("DRONES", "Russia downs 1,246", "drone"),
    ("TAIWAN", "KMT edges win", "ballot"),
    ("VICTORIA", "Labor ousted", "ballot"),
    ("SPAIN", "Sunday vote", "ballot"),
    ("MYANMAR", "30+ killed", "school"),
    ("ISRAEL", "Netanyahu's offer", "ballot"),
    ("GAZA", "2 guards killed", "cross"),
    ("BLOCKADE", "US stops ship", "ship"),
    ("KENYA", "Cult conviction", "court"),
    ("PERU", "8 die in crash", "air"),
    ("FLOODS", "Peru, Ecuador", "rain"),
    ("SPACE", "1M AI satellites OK", "satellite"),
    ("QATAR F1", "Russell on pole; Antonelli 2nd, Norris 3rd", "flag"),
]


def render():
    image = Image.new("RGB", (1024, 1024), PAPER)
    d = ImageDraw.Draw(image)
    d.rectangle((0, 0, 1023, 8), fill=ACCENT)
    text_line(image, "THE WORLD IN ONE DAY", (28, 22), 39, 968, True)
    text_line(image, "Saturday, 28 November 2026", (28, 70), 44, 968, True, ACCENT)
    d.line((28, 124, 996, 124), fill=INK, width=3)

    text_line(image, "BLAST BESIDE SCHOOL", (28, 139), 72, 968, True)
    text_line(image, "KILLS 10 IN KUNAR", (28, 215), 72, 727, True)
    text_line(image, "Mining explosives depot blew up in Asadabad;", (28, 299), 33, 752)
    text_line(image, "about 110 wounded", (28, 341), 33, 732)

    # A school and mining-depot crates, with a symbolic burst and no victims.
    d.polygon([(795, 273), (879, 227), (963, 273)], fill=ACCENT)
    d.rectangle((807, 273, 952, 365), fill=PAPER, outline=INK, width=4)
    for wx in (823, 900):
        d.rectangle((wx, 287, wx + 29, 310), fill=INK)
    d.rectangle((865, 317, 892, 365), fill=INK)
    for bx, by in ((936, 300), (915, 341), (956, 341)):
        d.rectangle((bx, by, bx + 36, by + 36), fill=PAPER, outline=INK, width=3)
        d.line((bx + 3, by + 9, bx + 33, by + 9), fill=INK, width=3)
        d.line((bx + 18, by + 3, bx + 18, by + 33), fill=ACCENT, width=5)
    d.line((28, 392, 996, 392), fill=INK, width=3)

    # Four rows of three; the final motorsport card spans the page.
    for i, (headline, summary, symbol) in enumerate(STORIES):
        row, col = divmod(i, 3)
        x, y = 28 + col * 328, 407 + row * 120
        width = 312 if i < 12 else 968
        icon(d, symbol, x, y + 3)
        text_line(image, headline, (x + 39, y), 50, width - 43, True)
        text_line(image, summary, (x, y + 58), 42, width - 9)
        if row < 4:
            d.line((x, y + 108, x + width - 12, y + 108), fill=INK, width=1)

    image.save(ROOT / "entry.png", optimize=True)
    print(f"Rendered entry.png: {image.size}, {(ROOT / 'entry.png').stat().st_size:,} bytes")


if __name__ == "__main__":
    render()
