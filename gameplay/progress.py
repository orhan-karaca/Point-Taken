from pathlib import Path


# --- DEBATE ORDER.
# the save file stores the name of the last opponent unlocked.
ORDER = ("Macy", "Theo", "Chase")
SAVE = Path(__file__).resolve().parents[1] / "saves" / "progress.txt"


# --- LOADING PROGRESS.
def unlocked():
    # include the saved opponent and everyone before them in the debate order.
    if SAVE.is_file():
        name = SAVE.read_text(encoding="utf-8").strip()
        if name in ORDER:
            return ORDER[:ORDER.index(name) + 1]

    # start with only macy if the save is missing or the name is unknown.
    return ORDER[:1]


# --- UNLOCKING THE NEXT OPPONENT.
def record_win(opponent):
    # only a win against the last unlocked opponent can advance the player. stop at chase.
    current = unlocked()
    if opponent == current[-1] and len(current) < len(ORDER):
        # create the saves folder if needed. the number already unlocked is the next opponent’s index.
        SAVE.parent.mkdir(exist_ok=True)
        SAVE.write_text(ORDER[len(current)], encoding="utf-8")
