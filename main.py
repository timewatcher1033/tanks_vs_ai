"""Entry point: python main.py"""

import arcade

from game import constants as C
from game.config import CFG
from game.menu_view import MenuView
from game.settings import Settings


def main():
    arcade.enable_timings()  # needed for arcade.get_fps()
    window = arcade.Window(
        CFG.window.width, CFG.window.height, C.SCREEN_TITLE,
        fullscreen=CFG.window.fullscreen, resizable=True,
        update_rate=C.UPDATE_RATE, vsync=True, center_window=True,
    )
    window.set_minimum_size(960, 540)
    if CFG.window.start_maximized and not CFG.window.fullscreen:
        window.maximize()
    window.show_view(MenuView(Settings()))
    arcade.run()


if __name__ == "__main__":
    try:
        main()
    except Exception:
        # Without a console (run.bat uses pythonw) errors would vanish, so save them to crash.log.
        import traceback
        from game.config import base_dir
        (base_dir() / "crash.log").write_text(traceback.format_exc(), encoding="utf-8")
        raise
