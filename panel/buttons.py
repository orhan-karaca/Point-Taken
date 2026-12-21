from pathlib import Path

from PIL import Image, ImageDraw, ImageOps

from .transcript import font, wrap_words

# --- CLOCK IMAGE.
CLOCK = Path(__file__).parent.parent / "assets" / "objection_mini_clock.png"


# --- BUTTON SHAPE.
# draw the shape larger first so the corners look smooth when scaled down.
def rounded_mask(width, height, radius):
    mask = Image.new("L", (width * 4, height * 4))
    ImageDraw.Draw(mask).rounded_rectangle((0, 0, mask.width - 1, mask.height - 1), radius * 4, fill=255)
    return mask.resize((width, height))


# --- BUTTON SIZE.
# replies need room for three lines.
def draw_buttons(panel, hover, seconds, game, busy=False):
    if busy:
        return {}
    draw = ImageDraw.Draw(panel)
    height = 160 if game.phase == "reply" else 100
    shape = rounded_mask(633, height, 25)
    areas = {}

    # --- BUTTON COLOURS AND LABELS.
    # the button grows on hover, but its click area stays the same.
    def button(key, y, label, primary=True):
        if primary:
            top, bottom, border, ink = "#fed373", "#f5a935", "#ffe3a0", "#221910"
        else:
            top, bottom, border, ink = "#473a46", "#352c38", "#675360", "#f8eddd"
        areas[key] = (46, y, shape)
        left, upper = 46, y
        outline = shape
        if hover == key:
            left, upper = 32, y - 5
            outline = rounded_mask(661, height + 10, 28)
            if primary:
                top, bottom, border = "#ffe8a4", "#ffc451", "#fff5d6"
            else:
                top, bottom, border = "#715770", "#534052", "#c697be"
        panel.paste(border, (left, upper), outline)
        inside = outline.resize((outline.width - 4, outline.height - 4))
        gradient = Image.linear_gradient("L").resize(inside.size)
        face = ImageOps.colorize(gradient, top, bottom)
        panel.paste(face, (left + 2, upper + 2), inside)
        if label:
            label_font = font("segoeuib.ttf", 37 if hover == key else 36)
            draw.text((85, y + 52), label, ink, font=label_font, anchor="lm")

    # --- PLAYER REPLIES.
    if game.phase == "reply":
        heading = font("segoeuib.ttf", 32)
        body = font("consola.ttf", 30)
        draw.text((46, 570), "Choose the strongest reply.", "#f8eddd", font=heading, anchor="lm")
        for index, (text, _) in enumerate(game.current_round[4]):
            y = 620 + 182 * index
            # leave the other two replies where they were after 50/50.
            if index in game.eliminated:
                draw.rounded_rectangle((46, y, 678, y + 159), 25, outline="#493542", width=2)
                draw.line((341, y + 80, 383, y + 80), "#7b644f", width=4)
                continue
            button(f"reply{index}", y, None, primary=False)
            draw.text((87, y + 80), str(index + 1), "#ffca70", font=heading, anchor="mm")
            lines = wrap_words(text, body, 530)
            top = y + 80 - (len(lines) - 1) * 37 // 2
            for row, line in enumerate(lines):
                draw.text((125, top + row * 37), line, "#f8eddd", font=body, anchor="lm")
        return areas

    # --- CONTINUING THE DEBATE.
    if game.phase in ("ruling", "result", "win", "lose", "draw"):
        outcomes = {"win": "Debate won!", "lose": "Debate lost.", "draw": "Debate drawn."}
        label = outcomes.get(game.phase, f"Crowd favor   {game.score:+d}")
        draw.text((46, 1120), label, "#f8eddd", font=font("segoeuib.ttf", 36))
        if game.phase == "ruling":
            button("replies", 1205, "Your turn")
        elif game.phase == "result":
            button("next", 1205, "Next round")
        else:
            button("restart", 1205, "Play again")
            button("menu", 1320, "Main menu", primary=False)
        return areas

    # --- OBJECTION BUTTON.
    typing = game.phase == "type"
    action = "submit" if typing else "object"
    label = "Submit objection" if typing else "Objection!"
    button(action, 1081, label)

    # --- LET IT STAND BUTTON.
    if typing:
        panel.paste("#473a46", (46, 1205), shape)
        prompt = "Unknown name. Try again." if game.retry else "Type the fallacy here"
        text = game.entry[-30:] + "|" if game.entry else prompt
        draw.text((70, 1255), text, "#f8eddd", font=font("consola.ttf", 32), anchor="lm")
    else:
        button("stand", 1205, "Let it stand", primary=False)

    # --- CLOCK BADGE.
    badge = rounded_mask(124, 53, 27)
    panel.paste("#30232a", (530, 1105), badge)

    with Image.open(CLOCK) as clock:
        icon = clock.resize((36, 36), Image.Resampling.LANCZOS)
        panel.paste(icon, (540, 1113), icon)

    # --- TIME LABEL.
    draw.text((613, 1133), f"{seconds}s", "#f8eddd", font=font("consolab.ttf", 30), anchor="mm")
    return areas
