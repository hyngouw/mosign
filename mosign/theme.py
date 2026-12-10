"""Colors and fonts. Colors are BGR tuples because OpenCV uses BGR."""

from functools import lru_cache
from pathlib import Path

from PIL import ImageFont

FONT_DIR = Path(__file__).resolve().parent / "assets" / "fonts"
# Put these files in mosign/assets/fonts/ (see the README there). Anything missing
# falls back to the system fonts below, so the app always runs.
BODY_FILES = {False: ["Outfit-Regular.ttf"], True: ["Outfit-Bold.ttf", "Outfit-SemiBold.ttf"]}
BRAND_FILES = ["MadimiOne-Regular.ttf"]


def bgr(hex_color):
    h = hex_color.lstrip("#")
    r, g, b = int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16)
    return (b, g, r)


# Mosign palette: primary #FEC35A, secondary #FF9933, contrast #010000, neutral #FBF9EF.
# The control window is soft butter with white buttons and cards.
BG = bgr("#FCE6BC")           # window background (soft butter, same as the gesture guide)
PANEL = bgr("#FFFFFF")        # cards and buttons
PANEL_ALT = bgr("#F4EEDB")    # tiles and rows inside cards
BORDER = bgr("#D9CBA4")
NEUTRAL = bgr("#FBF9EF")      # neutral
GREEN_SOFT = bgr("#FBF9EF")   # (name kept) light chip fill, dimmed hand, tracks
GREEN = bgr("#010000")        # (name kept) contrast: accent text, dark chips
GREEN_DARK = bgr("#010000")   # (name kept) contrast: outlines, toast
SECONDARY = bgr("#FF9933")    # status dots, hover
TEXT = bgr("#010000")         # main text: contrast
MUTED = bgr("#4A4236")        # secondary text
YELLOW = bgr("#FEC35A")       # primary
YELLOW_HOVER = bgr("#FF9933")  # primary button under the mouse (secondary)
YELLOW_SOFT = bgr("#FFF1D0")  # soft tint of the primary
YELLOW_DARK = bgr("#010000")  # text on yellow-soft
WHITE = (255, 255, 255)
SHADOW = bgr("#010000")

_BOLD_FONTS = [
    "/System/Library/Fonts/Supplemental/Arial Rounded Bold.ttf",   # macOS
    "/Library/Fonts/Arial Rounded Bold.ttf",
    "/System/Library/Fonts/Supplemental/Arial Bold.ttf",
    "C:/Windows/Fonts/seguisb.ttf",                                # Windows
    "C:/Windows/Fonts/arialbd.ttf",
    "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",        # Linux
]
_REGULAR_FONTS = [
    "/System/Library/Fonts/Helvetica.ttc",
    "/System/Library/Fonts/Supplemental/Arial.ttf",
    "C:/Windows/Fonts/segoeui.ttf",
    "C:/Windows/Fonts/arial.ttf",
    "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
]


def _bundled(names, size):
    for name in names:
        try:
            return ImageFont.truetype(str(FONT_DIR / name), size)
        except OSError:
            continue
    return None


@lru_cache(maxsize=64)
def font(size, bold=False):
    """Madimi One for the wordmark (bold="brand"), Outfit for everything else, then system fonts."""
    brand = bold == "brand"
    found = _bundled(BRAND_FILES if brand else BODY_FILES[bool(bold)], size)
    if found is not None:
        return found
    for path in _BOLD_FONTS if bold else _REGULAR_FONTS:
        try:
            return ImageFont.truetype(path, size)
        except OSError:
            continue
    try:
        return ImageFont.load_default(size=size)  # Pillow >= 10.1
    except TypeError:
        return ImageFont.load_default()
