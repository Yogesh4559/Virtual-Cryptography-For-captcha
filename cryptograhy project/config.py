from dataclasses import dataclass
import os

@dataclass
class CAPTCHAConfig:
    length: int = 5
    width: int = 220
    height: int = 80
    font_size: int = 44
    font_path: str = ""  # leave empty -> will try system defaults
    text_charset: str = "ABCDEFGHJKLMNPQRSTUVWXYZ23456789"  # no confusing chars
    noise_lines: int = 2
    noise_dots: int = 180
    blur_radius: float = 0.0
    threshold: int = 150
    block_w: int = 2
    block_h: int = 2
    bg_color: tuple = (255, 255, 255)
    fg_color: tuple = (0, 0, 0)

# Output folder (creates "output" next to these files)
OUT_DIR = os.path.join(os.path.dirname(__file__), "output")
