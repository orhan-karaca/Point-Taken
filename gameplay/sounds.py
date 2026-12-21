from pathlib import Path

from ursina import Audio


# --- SOUND EFFECTS.
# go up from gameplay to the game folder to find the sound files.
FOLDER = Path(__file__).parent.parent / "assets" / "sfx"


class Sounds:
    def __init__(self):
        # keep loaded clips by name and track the last voice separately.
        self.clips = {}
        self.voice = None

    # --- PLAYING SOUNDS.
    # load each sound once at 65% volume and reuse it each time it plays.
    def play(self, name):
        if name not in self.clips:
            self.clips[name] = Audio(FOLDER / f"{name}.wav", autoplay=False, volume=.65)
        clip = self.clips[name]
        clip.play()

        # the dialogue panel uses the clip length to time the next line.
        return clip.length

    # --- SPEAKERS.
    # stop the 50/50 and slow time effects and the previous voice before the next line.
    def speak(self, speaker, words):
        self.stop("half")
        self.stop("slow")
        if self.voice:
            self.voice.stop(destroy=False)

        # match the speaker to the filename and play a crowd gasp when either side objects.
        name = speaker.lower()
        if words.startswith("Objection!"):
            self.play("gasp")

        # the player has a separate voice clip for objections.
        if speaker == "You":
            name = "objection" if words == "Objection!" else "player"
        duration = self.play(name)
        self.voice = self.clips[name]
        return duration

    # --- STOPPING SOUNDS.
    # skip sounds that have never played. keep stopped clips ready to use again.
    def stop(self, name):
        if name in self.clips:
            self.clips[name].stop(destroy=False)
