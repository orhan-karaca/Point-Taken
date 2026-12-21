from pathlib import Path

from panda3d.core import loadPrcFileData
from ursina import Ursina, application, camera, color, destroy, window

from models import chase_model, macy_model, room, theo_model
from main_menu.menu import Menu


# --- GAME WINDOW.
def main():
    # keep the asset search out of the local python environment.
    application.asset_folder = Path(__file__).resolve().parent / "assets"
    loadPrcFileData("", "framebuffer-multisample 1\nmultisamples 4")
    app = Ursina(title="Point Taken", fullscreen=True, borderless=True, development_mode=False)
    window.input_entity.enabled = False
    window.color = color.hex("#e6f1ef")
    camera.orthographic = True
    camera.fov = 10.1
    camera.position = (3, 12.53, -18)
    camera.rotation = (31.72, -9.46, 0)
    rival = room.build(macy_model)
    window.update_aspect_ratio()

    # --- OPPONENTS.
    # only the student at the left desk changes.
    models = {"Macy": macy_model, "Theo": theo_model, "Chase": chase_model}

    def change_rival(name):
        for child in list(rival.children):
            destroy(child)
        models[name].build(rival)

    Menu(change_rival)
    app.run()


if __name__ == "__main__":
    main()
