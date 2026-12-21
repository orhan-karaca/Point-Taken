from random import Random

from PIL import Image, ImageChops, ImageDraw
from ursina import Entity, Texture, camera, mouse, time, window

from gameplay.debate import Debate, TARGET
from gameplay.progress import record_win
from gameplay.sounds import Sounds
from .buttons import draw_buttons
from .admin import Admin
from .aids import Aids
from .transcript import font, opening, portrait, transcript, wrap_words


# --- PAPER GRADIENT.
# both edges fade to the same colour at the bottom.
def paper():
    size = (725, 1440)

    def edge(colours):
        strip = Image.new("RGB", (1, len(colours)))
        for y, colour in enumerate(colours):
            strip.paste(colour, (0, y, 1, y + 1))
        return strip.resize(size, box=(0, .5, 1, len(colours) - .5))

    left = edge(["#251916", "#1c1516", "#1b1619", "#201a20", "#29212a", "#342a36"])
    right = edge(["#121014", "#131115", "#181519", "#1f1a20", "#29212a", "#342a36"])
    horizontal = Image.linear_gradient("L").rotate(90).resize(size)
    surface = Image.composite(right, left, horizontal)

    # a fixed seed keeps the grain from changing every time the menu opens.
    noise = Random(42).randbytes(surface.width * surface.height)
    grain = Image.frombytes("L", size, noise).point(lambda value: 126 + value // 52)
    return ImageChops.add(surface, grain.convert("RGB"), offset=-128)


# --- CROWD FAVOR.
# green goes up from zero. red goes down.
def favor_bar(score):
    image = Image.new("RGBA", (64, 400))
    draw = ImageDraw.Draw(image)
    outline = "#221a21"
    bounds = (0, 0, 63, 399)
    draw.rounded_rectangle(bounds, 32, "#eee3ce")
    silhouette = image.getchannel("A")
    step = 180 // TARGET
    edge = 180 if score > 0 else 220
    end = edge - score * step
    fill = "#16ae77" if score > 0 else "#df4949"
    draw.rectangle((0, min(edge, end), 63, max(edge, end)), fill)
    draw.rounded_rectangle(bounds, 32, outline=outline, width=4)
    for i in range(1, TARGET):
        for y in (180 - i * step, 220 + i * step):
            draw.line((0, y, 63, y), outline, 4)
    draw.rectangle((0, 180, 63, 220), outline)
    label = f"{score:+d}" if score else "0"
    draw.text((32, 199), label, "#fff6df", font=font("segoeuib.ttf", 26), anchor="mm")
    image.putalpha(silhouette)
    return image


# --- RIGHT PANEL.
# all panel positions use a height of 1440 pixels.
class Panel(Entity):
    def __init__(self, opponent, menu):
        super().__init__(parent=camera.ui, model="quad", origin=(.5, 0))
        self.menu = menu
        self.admin = Admin(self, menu.change_rival)
        self.aids = Aids(self)
        self.meter = Entity(parent=camera.ui, model="quad", x=window.left.x + 80 / 1440,
                            scale=(64 / 1440, 400 / 1440))
        self.sounds = Sounds()
        self.portraits = {}
        self.scale_x = 725 / 1440
        self.paper = menu.sheet
        self.speaker = Entity(parent=self, model="quad", x=-1.27, y=.36,
                              scale=(350/725, 350/1440), enabled=False)
        self.start(opponent)

    def start(self, opponent):
        self.game = Debate(opponent)
        self.speaker.enabled = False
        self.draw_title()
        self.enabled = self.meter.enabled = True
        self.update_meter()
        self.pending = opening(self.game)
        self.lines = []
        self.wait = 0
        self.scroll = 1
        self.drag = None
        self.progress = 0
        self.seconds = 10
        self.elapsed = 0
        self.background = self.sheet
        self.faces = {}
        self.limit = 0
        self.highlight(None)
        self.place()

    # --- DEBATE TOPIC.
    # keep the topic separate so it stays put when the player scrolls.
    def draw_title(self):
        self.topic = self.game.script.MOTION
        self.sheet = self.paper.copy()
        draw = ImageDraw.Draw(self.sheet)
        face = font("segoeuib.ttf", 42)
        y = 34
        for line in wrap_words(self.topic, face, 633):
            draw.text((46, y), line, "#fff4dc", face, anchor="lt")
            y += 54
        draw.line((46, y + 8, 679, y + 8), "#755e65", 3)
        self.header = y + 36

    def refresh_lines(self):
        if self.topic != self.game.script.MOTION:
            self.draw_title()
        self.show_portrait(portrait(*self.lines[-1]))
        self.idle_time = 0
        self.speaker.enabled = True
        self.scroll = 1
        self.drag = None
        self.text_image, starts = transcript(self.lines, compact=self.game.phase == "reply")

        # start with a whole message if it fits.
        bottom = 530 if self.game.phase == "reply" else 1024
        first = max(0, self.text_image.height - bottom + self.header)
        self.limit = next((y for y in starts if y >= first), first)
        self.visible_height = self.text_image.height - self.limit
        self.top = bottom - self.visible_height
        self.show_lines()

    # --- SCROLLING.
    def show_lines(self):
        self.background = self.sheet.copy()
        offset = round(self.scroll * self.limit)
        view = self.text_image.crop((0, offset, 725, offset + self.visible_height))
        self.background.paste(view, (0, self.top), view)
        if self.limit:
            self.bar_x = 675
            length = max(46, round(self.visible_height**2 / self.text_image.height))
            self.travel = max(1, self.visible_height - length)
            self.thumb = self.top + round(self.scroll * self.travel)
            draw = ImageDraw.Draw(self.background)
            draw.line((self.bar_x, self.top, self.bar_x, self.top + self.visible_height), "#7b644f", 4)
            draw.line((self.bar_x, self.thumb, self.bar_x, self.thumb + length), "#c8bcac", 7)
        self.faces = {}
        self.highlight(None)

    def scroll_to(self, fraction):
        position = max(0, min(1, fraction))
        if position != self.scroll:
            self.scroll = position
            self.show_lines()

    # --- PLAYER CHOICES.
    def update_meter(self):
        self.meter.texture = Texture(favor_bar(self.game.score))

    # the player gets a fresh ten seconds to type an objection.
    def choose(self, key):
        if self.busy or self.aids.card.enabled:
            return
        if key in ("restart", "menu"):
            self.sounds.stop(self.game.phase)
        if key == "menu":
            self.enabled = self.meter.enabled = False
            self.menu.show_menu()
            return
        old_score = self.game.score
        self.pending = self.game.decide(key)
        if self.game.phase == "win" and self.pending:
            record_win(self.game.opponent)
        if key in ("next", "restart"):
            self.lines = []
            self.pending = opening(self.game)
        if self.game.score != old_score:
            self.update_meter()
            if key != "restart":
                self.sounds.play("favor_up" if self.game.score > old_score else "favor_down")
        if self.pending:
            self.seconds = 10 if self.game.phase in ("listen", "type") else 0
            self.elapsed = 0
            self.say_next()
        elif key == "submit" and self.game.retry:
            self.faces.clear()
            self.highlight(None)
        elif key == "replies":
            self.refresh_lines()

    # --- DIALOGUE.
    # wait two seconds after the voice clip ends.
    @property
    def busy(self):
        return bool(self.pending) or self.wait > 0

    def say_next(self):
        line = self.pending.pop(0)
        self.lines.append(line)
        self.wait = self.sounds.speak(*line) + 2
        self.refresh_lines()

    # --- PORTRAIT REACTIONS.
    # switch expressions when the speaker finishes.
    def show_portrait(self, path):
        if path not in self.portraits:
            with Image.open(path) as picture:
                self.portraits[path] = Texture(picture.convert("RGBA"))
        if self.speaker.texture is not self.portraits[path]:
            self.speaker.texture = self.portraits[path]

    def rest_portrait(self):
        name, words = self.lines[-1]
        if name == "Moderator":
            if self.game.phase == "ruling" and ("You", "Let it stand.") in self.lines:
                self.show_portrait(portrait("You", "Let it stand."))
            return
        if words == "Let it stand." or (name == "You" and words == "Objection!"):
            return
        self.idle_time += time.dt
        pose = "skeptical" if name == self.game.opponent and words.startswith("Objection!") else "smile"
        if self.idle_time % 4 > 3.84:
            pose = "blink"
        self.show_portrait(portrait(name, words).with_name(pose + ".png"))

    def text_input(self, key):
        if self.admin.enabled or self.aids.card.enabled:
            return
        if not self.busy and self.game.phase == "type" and key.isprintable():
            self.game.entry += key
            self.faces.clear()
            self.highlight(self.hover_key)

    # --- MOUSE WHEEL AND SCROLLBAR.
    def input(self, key):
        if key == "f1":
            self.drag = None
            if self.aids.dragging:
                self.aids.reset_slider()
                self.aids.show(self.game)
            self.admin.toggle()
            return
        if self.admin.enabled:
            if key == "left mouse down":
                self.admin.click()
            return
        if key == "left mouse up":
            self.drag = None
        if self.progress < 1:
            return
        x, y = self.pointer()
        if self.aids.card.enabled:
            if key == "left mouse down" and -105 <= x <= -20 and 400 <= y <= 490:
                self.aids.card.enabled = False
                self.sounds.stop("hint")
            return
        if not self.busy and self.game.phase == "type" and key in ("backspace", "backspace hold"):
            self.game.entry = self.game.entry[:-1]
            self.faces.clear()
            self.highlight(self.hover_key)
        if self.game.phase == "type" and key == "enter":
            self.choose("submit")
            return
        if key == "left mouse up" and self.aids.dragging:
            self.aids.slide(self.game, x, y)
            aid = self.aids.dragging if self.aids.distance >= 112 else None
            self.aids.reset_slider()
            if aid and self.game.use_aid(aid):
                self.sounds.play(aid)
                if aid == "hint":
                    self.aids.hint(self.game)
                self.faces.clear()
                self.highlight(None)
            else:
                self.aids.show(self.game)
            return
        if key == "left mouse down":
            self.aids.grab(self.game, x, y)
            action = self.button_at(x, y)
            if action:
                self.choose(action)
                return
        if not self.limit:
            return
        if not 0 <= x < 725:
            return
        if key in ("scroll up", "scroll down"):
            distance = 98 if key == "scroll down" else -98
            self.scroll_to(self.scroll + distance / self.limit)
        elif key == "left mouse down" and abs(x - self.bar_x) <= 10:
            if self.thumb <= y <= self.thumb + self.visible_height - self.travel:
                self.drag = y - self.thumb

    # --- BUTTON HOVER.
    # reuse the button image until the text or timer changes.
    def highlight(self, key):
        if self.busy:
            self.aids.reset_slider()
            self.aids.enabled = False
        elif not self.faces:
            self.aids.show(self.game)
        if key not in self.faces:
            image = self.background.copy()
            self.areas = draw_buttons(image, key, self.seconds, self.game, self.busy)
            self.faces[key] = Texture(image, filtering="nearest")
        self.hover_key = key
        self.texture = self.faces[key]

    def button_at(self, x, y):
        for key, (left, top, shape) in self.areas.items():
            dx, dy = x - left, y - top
            if 0 <= dx < shape.width and 0 <= dy < shape.height:
                if shape.getpixel((dx, dy)) >= 128:
                    return key
        return None

    # --- SLIDE IN.
    def place(self):
        t = self.progress
        visible = round(725 * t * t * (3 - 2*t))
        self.x = window.right.x + (725 - visible) / 1440
        camera.orthographic_lens.setFilmOffset(visible / 1440 * camera.fov * .35, 0)

    def pointer(self):
        # measure the mouse position from the top left of the panel.
        return round((mouse.x - self.x) * 1440) + 725, round((.5 - mouse.y) * 1440)

    def update(self):
        if self.admin.enabled or self.aids.card.enabled:
            return
        if self.lines and self.wait <= 2:
            self.rest_portrait()
        if self.progress < 1:
            # limit the first step so a slow start won’t skip the slide.
            self.progress = min(1, self.progress + min(time.dt, .05) / .55)
            self.place()
        elif self.busy:
            self.wait -= time.dt
            if self.wait <= 0:
                if self.pending:
                    self.say_next()
                else:
                    if self.game.phase in ("win", "lose", "draw"):
                        self.sounds.play(self.game.phase)
                    self.faces.clear()
                    self.highlight(None)
        elif self.seconds > 0:
            # keep fractions of a second for the next tick.
            self.elapsed += time.dt * (0.5 if self.game.slow else 1)
            if self.elapsed >= 1:
                ticks = int(self.elapsed)
                self.elapsed -= ticks
                self.seconds = max(0, self.seconds - ticks)
                if self.seconds == 0:
                    self.choose("timeout")
                    return
                self.faces.clear()
                self.highlight(self.hover_key)

        x, y = self.pointer()
        if self.aids.dragging:
            self.aids.slide(self.game, x, y)
        if self.drag is not None:
            self.scroll_to((y - self.top - self.drag) / self.travel)
        key = self.button_at(x, y)
        if key != self.hover_key:
            self.highlight(key)
