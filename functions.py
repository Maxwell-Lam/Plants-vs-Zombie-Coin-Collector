import pygetwindow as gw
import pyautogui
from pathlib import Path
import secrets
import string
import time

barOffset = 120

def random_filename(length=10):
    chars = string.ascii_lowercase + string.digits
    return ''.join(secrets.choice(chars) for _ in range(length))


def get_window_bounds(title_contains: str):
    windows = gw.getWindowsWithTitle(title_contains)
    if not windows:
        raise RuntimeError("Window not found")

    w = windows[0]
    return {
        "left": w.left,
        "top": w.top + barOffset,
        "width": w.width,
        "height": w.height - barOffset
    }

def screenshot_from_bounds(bounds):
    """
    bounds = {
        'left': int,
        'top': int,
        'width': int,
        'height': int
    }
    """
    output_path = Path("images") / f"{random_filename()}.png"
    output_path = Path(output_path)
    output_path.parent.mkdir(parents=True, exist_ok=True)

    image = pyautogui.screenshot(region=(
        bounds["left"],
        bounds["top"],
        bounds["width"],
        bounds["height"]
    ))

    image.save(output_path)

from pathlib import Path
import shutil

def clear_directory(path):
    """
    Deletes all files and subdirectories inside `path`.
    The directory itself is preserved.
    """
    path = Path(path)

    if not path.exists():
        return

    for item in path.iterdir():
        if item.is_file() or item.is_symlink():
            item.unlink()
        elif item.is_dir():
            shutil.rmtree(item)


import mss
import numpy as np
from PIL import Image

def capture_window(bounds):
    with mss.mss() as sct:
        screenshot = sct.grab(bounds)
        img = np.array(screenshot)  # BGRA
        img = img[:, :, :3]          # Drop alpha channel (BGR)
        img = img[:, :, ::-1]        # BGR → RGB
        return Image.fromarray(img)
