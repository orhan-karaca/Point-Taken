from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

PORTRAITS = Path(__file__).parent.parent / "assets" / "portraits"


# --- FONTS.
# use the default font if the windows font is missing.
def font(filename, size):
    try:
        return ImageFont.truetype(filename, size)
    except OSError:
        return ImageFont.load_default(size)


# --- OPENING LINES.
# only the first round needs the introduction.
def opening(game):
    lines = []
    if game.round_number == 1:
        lines.append(("Moderator", " ".join(game.script.CONTEXT)))
        if game.opponent == "Chase":
            lines.append(("Chase", game.script.CHASE_LINE))
        lines.append(("Moderator", game.script.MOTION))
    question, claim = game.current_round[:2]
    lines.append(("Moderator", question))
    lines.append((game.opponent, claim))
    return lines


# --- WORD WRAPPING.
def wrap_words(text, face, width):
    rows = []
    line = ""
    for word in text.split():
        candidate = line + " " + word if line else word
        if line and face.getlength(candidate) > width:
            rows.append(line)
            line = word
        else:
            line = candidate
        # split a word only if it’s wider than the whole line.
        while len(line) > 1 and face.getlength(line) > width:
            cut = 1
            while cut < len(line) and face.getlength(line[:cut + 1]) <= width:
                cut += 1
            rows.append(line[:cut])
            line = line[cut:]
    if line:
        rows.append(line)
    return rows


# --- SPEAKER PORTRAITS.
# the small and large portraits start with the same expression.
def portrait(name, words):
    folder = "player" if name == "You" else name.lower()
    pose = "talk"
    if name == "Moderator":
        pose = "neutral"
    elif words.startswith("Objection!"):
        pose = "object"
    elif name == "You" and words == "Let it stand.":
        pose = "pass"
    return PORTRAITS / folder / f"{pose}.png"


# --- SPEAKERS AND TEXT.
# only the latest speaker’s name is gold.
def transcript(lines, compact=False):
    heading = font("segoeuib.ttf", 32)
    body = font("consola.ttf", 34)
    step = 42 if compact else 48
    gap = 57
    blocks = []
    y = 4
    for name, words in lines:
        rows = wrap_words(f"“{words}”", body, 530)
        blocks.append((name, words, rows, y))
        y += 82 + len(rows) * step + gap

    image = Image.new("RGBA", (725, y - gap + 4))
    draw = ImageDraw.Draw(image)
    for index, (name, words, rows, y) in enumerate(blocks):
        active = index == len(blocks) - 1
        with Image.open(portrait(name, words)) as picture:
            icon = picture.convert("RGBA").resize((73, 73), Image.Resampling.LANCZOS)
            image.alpha_composite(icon, (46, y))
        draw.text((135, y + 37), name, "#ffad12" if active else "#c8bcac", heading, anchor="lm")
        y += 100
        if active:
            bottom = y + (len(rows) - 1) * step + 12
            draw.line((82, y - 12, 82, bottom), "#9e764b", 4)
        for line in rows:
            draw.text((135, y), line, "#f8eddd" if active else "#d3c7bb", body, anchor="lm")
            y += step
    return image, [top - 4 for _, _, _, top in blocks]
